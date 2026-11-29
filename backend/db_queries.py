import json
from pyproj import Transformer
from database import db_manager

_BNG_TO_WGS84 = Transformer.from_crs("EPSG:27700", "EPSG:4326", always_xy=True)


def fetch_greenspace_carbon_metrics():
    """Queries Oracle, joining greenspace metadata with calculated carbon stock results."""
    connection = db_manager.get_connection()
    cursor = connection.cursor()

    sql = """
        SELECT
            gs.greenspace_id,
            gs.site_name,
            gs.site_type,
            COALESCE(carbon.carbon_stock_kg_carbon, 0) AS carbon_stock_kg_carbon
        FROM cgs_greenspace gs
        LEFT JOIN cgs_site_carbon carbon
            ON gs.greenspace_id = carbon.greenspace_id
        ORDER BY gs.greenspace_id
    """

    try:
        cursor.execute(sql)
        columns = [col[0].lower() for col in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    except Exception as e:
        print(f"Error in fetch_greenspace_carbon_metrics: {e}")
        return []
    finally:
        cursor.close()
        db_manager.release_connection(connection)


def fetch_greenspaces_geojson():
    """Queries Oracle Spatial, converting SDO_GEOMETRY polygons into standard GeoJSON for Leaflet."""
    connection = db_manager.get_connection()
    cursor = connection.cursor()

    sql = """
        SELECT
            g.greenspace_id,
            g.site_name,
            g.site_type,
            g.area_m2,
            COALESCE(c.carbon_stock_kg_carbon, 0) AS carbon_stock_kg_carbon,
            SDO_UTIL.TO_GEOJSON(g.geom) AS geojson_geom
        FROM cgs_greenspace g
        LEFT JOIN cgs_site_carbon c
            ON g.greenspace_id = c.greenspace_id
    """

    try:
        cursor.execute(sql)
        columns = [col[0].lower() for col in cursor.description]

        features = []
        for row in cursor.fetchall():
            row_dict = dict(zip(columns, row))
            geom_str = row_dict.pop("geojson_geom", None)

            if geom_str:
                geom_json = json.loads(geom_str)
                features.append({
                    "type": "Feature",
                    "geometry": geom_json,
                    "properties": row_dict,
                })

        return {"type": "FeatureCollection", "features": features}
    except Exception as e:
        print(f"Error in fetch_greenspaces_geojson: {e}")
        return {"type": "FeatureCollection", "features": []}
    finally:
        cursor.close()
        db_manager.release_connection(connection)


def fetch_environmental_deprivation():
    """
    Queries environmental deprivation scores, canopy percentages,
    walking distance, and deprivation classes linked to data zones.
    """
    connection = db_manager.get_connection()
    cursor = connection.cursor()

    sql = """
        SELECT
            z.zone_code,
            z.zone_name,
            e.canopy_pct,
            e.walk_m,
            e.index_score,
            e.dep_class
        FROM cgs_data_zone z
        LEFT JOIN cgs_envdep_result e
            ON z.zone_code = e.zone_code
        ORDER BY z.zone_code
    """

    try:
        cursor.execute(sql)
        columns = [col[0].lower() for col in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    except Exception as e:
        print(f"Error in fetch_environmental_deprivation: {e}")
        return []
    finally:
        cursor.close()
        db_manager.release_connection(connection)


def fetch_deprivation_zones_geojson():
    """
    Queries Data Zone geometries and environmental deprivation metrics from Oracle
    and returns a GeoJSON FeatureCollection for Leaflet.
    (Update 'z.geom' if your geometry column has a different name in cgs_data_zone.)
    """
    connection = db_manager.get_connection()
    cursor = connection.cursor()

    sql = """
        SELECT
            z.zone_code,
            z.zone_name,
            e.canopy_pct,
            e.walk_m,
            e.index_score,
            e.dep_class,
            SDO_UTIL.TO_GEOJSON(z.geom) AS geojson_geom
        FROM cgs_data_zone z
        LEFT JOIN cgs_envdep_result e
            ON z.zone_code = e.zone_code
    """

    try:
        cursor.execute(sql)
        columns = [col[0].lower() for col in cursor.description]

        features = []
        for row in cursor.fetchall():
            row_dict = dict(zip(columns, row))
            geom_str = row_dict.pop("geojson_geom", None)

            if geom_str:
                features.append({
                    "type": "Feature",
                    "geometry": json.loads(geom_str),
                    "properties": row_dict,
                })

        return {"type": "FeatureCollection", "features": features}
    except Exception as e:
        print(f"Error in fetch_deprivation_zones_geojson: {e}")
        return {"type": "FeatureCollection", "features": []}
    finally:
        cursor.close()
        db_manager.release_connection(connection)


def fetch_field_plots_with_carbon():
    """
    Queries ground-truth field plot coordinates, radius,
    and allometric field carbon results.
    """
    connection = db_manager.get_connection()
    cursor = connection.cursor()

    sql = """
        SELECT
            p.plot_id,
            p.greenspace_id,
            p.x_coord,
            p.y_coord,
            p.crs_name,
            p.radius_m,
            c.carbon_kg_c
        FROM cgs_field_plot p
        LEFT JOIN cgs_plot_carbon c
            ON p.plot_id = c.plot_id
        ORDER BY p.plot_id
    """

    try:
        cursor.execute(sql)
        columns = [col[0].lower() for col in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    except Exception as e:
        print(f"Error in fetch_field_plots_with_carbon: {e}")
        return []
    finally:
        cursor.close()
        db_manager.release_connection(connection)


def fetch_ground_plots_geojson():
    """Converts ground-truth plot rows (EPSG:27700 X/Y) into a WGS84 GeoJSON FeatureCollection."""
    rows = fetch_field_plots_with_carbon()
    features = []

    for r in rows:
        x = r.get("x_coord")
        y = r.get("y_coord")
        if x is not None and y is not None:
            lon, lat = _BNG_TO_WGS84.transform(float(x), float(y))
            props = {k: v for k, v in r.items() if k not in {"x_coord", "y_coord"}}
            props["x_coord"] = x
            props["y_coord"] = y
            features.append({
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [lon, lat],
                },
                "properties": props,
            })

    return {"type": "FeatureCollection", "features": features}
