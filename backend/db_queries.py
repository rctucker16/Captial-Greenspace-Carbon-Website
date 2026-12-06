import glob
import json
import os
import oracledb

dsn = "ora-geoslrn-kb1live.is.ed.ac.uk:1842/GLRNLIVE_PRMY.is.ed.ac.uk"
WEBSITE_ROOT = "/home/s2948916/scratch/CGS_Website"


def _serialize_val(val):
    if hasattr(val, "read"):
        return val.read()
    return val


def fetch_greenspace_carbon_metrics(include_geom: bool = False):
    """Queries Oracle for greenspace carbon stock metrics and quartiles."""
    credentials = open("/home/s2948916/credentials.txt").read().strip()
    conn = oracledb.connect(credentials)
    cur = conn.cursor()

    sql = """
        SELECT
            cgs.FID,
            cgs.SITE_FUNCTION,
            cgs.SITE_NAME,
            cgs.CARBON_MEAN,
            cgs.CARBON_SUM,
            cgs.C_Q,
            cgs.C_QUART
        FROM s2210476.CGS_CARBON_QUARTILE cgs
        ORDER BY cgs.FID
    """

    try:
        cur.execute(sql)
        columns = [col[0].lower() for col in cur.description]
        return [
            {k: _serialize_val(v) for k, v in zip(columns, row)}
            for row in cur.fetchall()
        ]
    except Exception as e:
        print(f"Error in fetch_greenspace_carbon_metrics: {e}")
        return []
    finally:
        cur.close()
        conn.close()


def fetch_environmental_deprivation(include_geom: bool = False):
    """
    Queries environmental deprivation scores, canopy percentages,
    walking distance, and deprivation classes linked to data zones.
    """
    credentials = open("/home/s2948916/credentials.txt").read().strip()
    conn = oracledb.connect(credentials)
    cur = conn.cursor()

    sql = """
        SELECT
            cgs.ZONE_CODE,
            cgs.ED_QUART,
            e.CANOPY_PCT,
            e.INDEX_SCORE,
            e.DEP_CLASS,
            e.WALK_M
        FROM s2210476.CGS_ED_QUARTILE cgs
        LEFT JOIN s2210476.CGS_ENVDEP_RESULT e
            ON cgs.ZONE_CODE = e.ZONE_CODE
        ORDER BY cgs.ZONE_CODE
    """

    try:
        cur.execute(sql)
        columns = [col[0].lower() for col in cur.description]
        return [
            {k: _serialize_val(v) for k, v in zip(columns, row)}
            for row in cur.fetchall()
        ]
    except Exception as e:
        print(f"Error in fetch_environmental_deprivation: {e}")
        return []
    finally:
        cur.close()
        conn.close()


def load_geometry_lookup(id_keys: list[str]) -> dict[str, dict]:
    """Scans GeoJSON files under WEBSITE_ROOT and indexes geometries by matching feature properties."""
    lookup: dict[str, dict] = {}
    geojson_paths = glob.glob(
        os.path.join(WEBSITE_ROOT, "**", "*.geojson"), recursive=True
    )
    for path in geojson_paths:
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except Exception:
            continue

        features = data.get("features", []) if isinstance(data, dict) else []
        for feat in features:
            geom = feat.get("geometry")
            props = feat.get("properties") or {}
            if not geom or not isinstance(props, dict):
                continue
            lower_props = {str(k).lower(): v for k, v in props.items()}
            for key in id_keys:
                val = lower_props.get(key.lower())
                if val is not None and str(val).strip() != "":
                    norm_key = str(val).strip().lower()
                    lookup.setdefault(norm_key, geom)
    return lookup


def build_carbon_geojson(rows):
    """Converts carbon metric rows into a GeoJSON FeatureCollection using local polygon geometries."""
    geom_lookup = load_geometry_lookup(["fid", "id", "site_id", "greenspace_id"])
    features = []
    for row in rows:
        props = dict(row)
        geom = props.pop("geojson_geom", None)
        if isinstance(geom, str):
            geom = json.loads(geom)
        if not geom:
            fid_val = props.get("fid")
            if fid_val is not None:
                geom = geom_lookup.get(str(fid_val).strip().lower())
        if geom:
            features.append({
                "type": "Feature",
                "geometry": geom,
                "properties": props,
            })
    return {"type": "FeatureCollection", "features": features}


def build_deprivation_geojson(rows):
    """Converts environmental deprivation rows into a GeoJSON FeatureCollection using local polygon geometries."""
    geom_lookup = load_geometry_lookup(["zone_code", "dz_code", "datazone", "code"])
    features = []
    for row in rows:
        props = dict(row)
        geom = props.pop("geojson_geom", None)
        if isinstance(geom, str):
            geom = json.loads(geom)
        if not geom:
            zone_val = props.get("zone_code")
            if zone_val is not None:
                geom = geom_lookup.get(str(zone_val).strip().lower())
        if geom:
            features.append({
                "type": "Feature",
                "geometry": geom,
                "properties": props,
            })
    return {"type": "FeatureCollection", "features": features}


if __name__ == "__main__":
    print(fetch_greenspace_carbon_metrics()[:3])
  

