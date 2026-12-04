import oracledb
dsn="ora-geoslrn-kb1live.is.ed.ac.uk:1842/GLRNLIVE_PRMY.is.ed.ac.uk"



def fetch_greenspace_carbon_metrics():
    """Queries Oracle, joining greenspace metadata with calculated carbon stock results."""
    dsn="ora-geoslrn-kb1live.is.ed.ac.uk:1842/GLRNLIVE_PRMY.is.ed.ac.uk"

    credentials = open("/home/s2948916/credentials.txt").read().strip()
    conn = oracledb.connect(credentials)
    c = conn.cursor()

    sql = """
        SELECT
            cgs.FID,
            cgs.SITE_FUNCTION,
            cgs.SITE_NAME,
            cgs.CARBON_MEAN,
            cgs.CARBON_SUM,
            cgs.C_Q,
            cgs.C_QUART
        FROM CGS_CARBON_QUARTILE cgs
    
    """

    try:
        c.execute(sql)
        columns = [col[0].lower() for col in c.description]
        return [dict(zip(columns, row)) for row in c.fetchall()]
    except Exception as e:
        print(f"Error in fetch_greenspace_carbon_metrics: {e}")
        return []
    finally:
        c.close()
        conn.close()

def fetch_environmental_deprivation():
    """
    Queries environmental deprivation scores, canopy percentages,
    walking distance, and deprivation classes linked to data zones.
    """
    credentials = open("/home/s2948916/credentials.txt").read().strip()
    conn = oracledb.connect(credentials)
    c = conn.cursor()

    sql = """
        SELECT
            cgs.ZONE_CODE,
            cgs.ED_QUART,
        FROM CGS_ED_QUARTILE cgs
        SELECT
            e.ZONE_CODE,
            e.CANOPY_PCT,
            e.INDEX_SCORE,
            e.DEP_CLASS,
            e.WALK_M
        FROM CGS_ENVDEP_RESULT e
        LEFT JOIN CGS_ENVDEP_RESULT e
            ON cgs.zone_code = e.zone_code
        ORDER BY z.zone_code
    """

    try:
        c.execute(sql)
        columns = [col[0].lower() for col in c.description]
        return [dict(zip(columns, row)) for row in c.fetchall()]
    except Exception as e:
        print(f"Error in fetch_environmental_deprivation: {e}")
        return []
    finally:
        c.close()
        conn.close()


print(fetch_greenspace_carbon_metrics()[:3])
  

