import re

inventory_output = """
Item             Version  Part number  Serial number     Description
Chassis                                XH3722451218      Virtual Chassis
Routing Engine 0          BUILTIN      BUILTIN           RE-EX4650-48Y-8C
Routing Engine 1          BUILTIN      BUILTIN           RE-EX4650-48Y-8C
FPC 0            REV 16   650-083242   XH3722451218      JNP48Y8C-CHAS
  CPU                     BUILTIN      BUILTIN           FPC CPU
  PIC 0                   BUILTIN      BUILTIN           48x25G-8x100G
    Xcvr 2       REV 01   740-030658   AA1230AZZ5Z       SFP+-10G-USR
    Xcvr 3       REV 01   740-031980   APG0SAN           SFP+-10G-SR
    Xcvr 4       REV 02   740-013111   H374569           SFP-T
    Xcvr 6       REV 02   740-013111   H373267           SFP-T
    Xcvr 20      REV 02   740-013111   D332685           SFP-T
    Xcvr 22      REV 01   740-013111   8511973           SFP-T
    Xcvr 24      REV 01   740-013111   8267342           SFP-T
    Xcvr 26      REV 02   740-013111   B387357           SFP-T
    Xcvr 27      REV 02   740-013111   N3ACG74           SFP-T
    Xcvr 40      REV 01   740-031980   AA192730U75       SFP+-10G-SR
    Xcvr 42      REV 01   740-031980   AA15373UH0Z       SFP+-10G-SR
    Xcvr 48      REV 01   740-038623   MOC17356230298    QSFP+-40G-CU1M
    Xcvr 49      REV 01   740-038623   APF18330012L5D    QSFP+-40G-CU1M
    Xcvr 51      REV 01   740-067443   1ACP140806A       QSFP+-40G-SR4
    Xcvr 52      REV 01   740-067442   QI4501ZV          QSFP+-40G-SR4
  Power Supply 0 REV 04   740-070749   1GG5B410203       JPSU-650W-AC-AO
  Power Supply 1 REV 04   740-070749   1GG5B410220       JPSU-650W-AC-AO
  Fan Tray 0                                             fan-ctrl-0 0, Front to Back Airflow - AFO
  Fan Tray 1                                             fan-ctrl-0 1, Front to Back Airflow - AFO
  Fan Tray 2                                             fan-ctrl-1 2, Front to Back Airflow - AFO
  Fan Tray 3                                             fan-ctrl-1 3, Front to Back Airflow - AFO
  Fan Tray 4                                             fan-ctrl-2 4, Front to Back Airflow - AFO
FPC 1            REV 16   650-083242   XH3722451292      JNP48Y8C-CHAS
  CPU                     BUILTIN      BUILTIN           FPC CPU
  PIC 0                   BUILTIN      BUILTIN           48x25G-8x100G
    Xcvr 1       REV 01   740-031980   1X3363A01374      SFP+-10G-SR
    Xcvr 6       REV 02   740-013111   G034999           SFP-T
    Xcvr 44      REV 01   740-031980   AA1929305TD       SFP+-10G-SR
    Xcvr 48      REV 01   740-038623   MOC17366231873    QSFP+-40G-CU1M
    Xcvr 49      REV 01   740-038623   MOC16356230206    QSFP+-40G-CU1M
    Xcvr 50      REV 01   740-038623   MOC15476230145    QSFP+-40G-CU1M
    Xcvr 51      REV 01   740-038623   MOC17356230298    QSFP+-40G-CU1M
    Xcvr 52      REV 01   740-067443   1ACP1408066       QSFP+-40G-SR4
    Xcvr 54      REV 01   740-032986   QF3908LC          QSFP+-40G-SR4
  Power Supply 0 REV 04   740-070749   1GG5B410219       JPSU-650W-AC-AO
  Power Supply 1 REV 04   740-070749   1GG5B410222       JPSU-650W-AC-AO
  Fan Tray 0                                             fan-ctrl-0 0, Front to Back Airflow - AFO
  Fan Tray 1                                             fan-ctrl-0 1, Front to Back Airflow - AFO
  Fan Tray 2                                             fan-ctrl-1 2, Front to Back Airflow - AFO
  Fan Tray 3                                             fan-ctrl-1 3, Front to Back Airflow - AFO
  Fan Tray 4                                             fan-ctrl-2 4, Front to Back Airflow - AFO
"""

# Get the optic information
for line in inventory_output.splitlines():
    pattern = r'Xcvr\s+(\d+)'
    match = re.search(pattern, line)
    if match:
        parts = line.split()
        xcvr_num = parts[1]
        part_number = parts[4]
        serial = parts[5]
        # description = " ".join(parts[6:])
        description = parts[6]
        print("Xcvr {0}, {1}, {2}".format(xcvr_num, part_number, description))

print("----------")

# Alternative approach
for line in inventory_output.splitlines():
    parts = line.split()
    if parts and parts[0] == "Xcvr":
        part_number = parts[4]
        serial = parts[5]
        description = parts[6]
        # print("Xcvr {0}, {1}, {2}".format(xcvr_num, part_number, description))
