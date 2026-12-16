"""使用归档的登记摘录复核阶段 04，并重算市级和分区统计。"""
import csv
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

STAGE = Path(__file__).resolve().parents[1]
SOURCES = STAGE.parent / "03-数据搜集"


def read_csv(path, names=None):
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file, strict=True)
        assert reader.fieldnames and len(reader.fieldnames) == len(set(reader.fieldnames)), path
        if names:
            assert reader.fieldnames == names, path
        rows = list(reader)
        assert all(None not in row and None not in row.values() for row in rows), path
        return rows


def write_csv(name, fields, rows):
    with (STAGE / name).open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(fields)
        writer.writerows(rows)


def index(rows, key):
    result = {row[key]: row for row in rows}
    assert len(result) == len(rows) and "" not in result, key
    return result


def share(count, total):
    return format(Decimal(count) / Decimal(total), ".6f")


def main():
    source_ids = index(read_csv(SOURCES / "00-来源登记表.csv"), "source_id")
    city_map = index(read_csv(SOURCES / "02-安徽16市地理分区对照表.csv"), "所属城市名称")
    coverage = index(read_csv(STAGE / "16市登记覆盖审核.csv"), "city_name")
    raw_file = STAGE / "01-原始数据/P01-佛教场所登记查询摘录.json"
    raw = json.loads(raw_file.read_text(encoding="utf-8"))
    assert len(raw) == len(city_map) == len(coverage) == 16
    assert set(city_map) == set(coverage) == {name + "市" for name, _, _, _ in raw}
    expected = {}
    for city, area, total, records in raw:
        city += "市"
        assert coverage[city]["registry_area_code"] == area
        assert total == len(records) == int(coverage[city]["registry_unique_retrieved"]) == int(coverage[city]["registry_total"])
        for registry_id, name, religion in records:
            assert registry_id.isascii() and registry_id.isdecimal() and len(registry_id) == 19
            assert registry_id not in expected and name.strip() and religion == "佛教"
            expected[registry_id] = (name, city)
    assert len(expected) == 1335

    headers = ["登记名称", "所属城市名称", "登记ID", "地理分区"]
    roster = read_csv(STAGE / "02-清洗数据/安徽16市佛教场所登记名单.csv", headers)
    registry = index(roster, "登记ID")
    assert {key: (r["登记名称"], r["所属城市名称"]) for key, r in registry.items()} == expected
    assert all(city_map[r["所属城市名称"]]["地理分区"] == r["地理分区"] for r in roster)
    pinyin = [city_map[r["所属城市名称"]]["城市拼音"].lower() for r in roster]
    assert pinyin == sorted(pinyin)
    assert all(row["地理依据编号"] in source_ids for row in city_map.values())

    city_counts = Counter(r["所属城市名称"] for r in roster)
    region_counts = Counter(r["地理分区"] for r in roster)
    region_cities = Counter(r["地理分区"] for r in city_map.values())
    regions = ["皖北平原", "江淮丘陵", "皖西大别山区", "沿江平原", "皖南山区"]
    assert set(region_counts) == set(region_cities) == set(regions)
    assert sum(city_counts.values()) == sum(region_counts.values()) == len(roster)
    assert sum(region_cities.values()) == 16

    ledger = index(read_csv(STAGE / "03-基础主表/逐寺核验底表.csv"), "temple_id")
    matches = index(read_csv(STAGE / "05-关联资源表/逐寺登记比对.csv"), "temple_id")
    evidence = read_csv(STAGE / "05-关联资源表/逐寺证据关联表.csv")
    assert set(matches) == set(ledger)
    for key, row in matches.items():
        assert row["city_name"] == ledger[key]["city_name"]
        if row["registry_id"]:
            assert expected[row["registry_id"]] == (row["registry_name"], row["city_name"]), key
    evidence_keys = {(r["temple_id"], r["evidence_type"], r["source_id"]) for r in evidence}
    assert len(evidence_keys) == len(evidence)
    assert all(key in ledger and source in source_ids for key, _, source in evidence_keys)

    write_csv("登记派生统计-按城市.csv",
              ["city_code", "city_name", "region_name", "registry_count", "province_share"],
              ((coverage[city]["city_code"], city, city_map[city]["地理分区"], city_counts[city],
                share(city_counts[city], len(roster)))
               for city in sorted(city_map, key=lambda name: city_map[name]["城市拼音"].lower())))
    write_csv("登记派生统计-按地理分区.csv",
              ["region_name", "city_count", "registry_count", "province_share"],
              ((region, region_cities[region], region_counts[region], share(region_counts[region], len(roster)))
               for region in regions))
    print(f"阶段 04 复核通过：{len(roster)} 条登记，{len(city_map)} 市，{len(regions)} 个分区。")
    print(f"独立历史工作资料：{len(ledger)} 个候选或排除对象，{len(evidence)} 条证据，"
          f"{sum(bool(r['registry_id']) for r in matches.values())} 条登记名称命中。")


if __name__ == "__main__":
    main()
