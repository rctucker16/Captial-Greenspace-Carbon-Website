import oracledb
dsm="ora-geoslrn-kb1live.is.ed.ac.uk:1842/GLRNLIVE_PRMY.is.ed.ac.uk"

credentials = open("/home/s2948916/credentials.txt").read().strip()
conn = oracledb.connect(credentials)
c = conn.cursor()
c.execute("SELECT * FROM s2210476.CGS_CARBON_QUARTILE")
for row in c:
    print(row[0])
conn.close()

