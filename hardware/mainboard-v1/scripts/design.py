"""JCPInk mainboard V1: parts and nets, the single source for the schematic and the board.

Panel + PMIC section follows EPDiy V7 (vendor/epdiy-hardware-versions/epdiy-v7, CC-BY-SA-4.0)
and the GPIO map in vendor/epdiy/src/board/epd_board_v7.c, so stock `epd_board_v7` firmware runs.
Pin types: power_in / power_out only on supply pins; everything else passive or bidirectional.
"""

PARTS = []


def ic(ref, value, sym, fp, lcsc, pins, side="F", note=""):
    """pins: list of (number, name, type, net, side L/R); net None = no connect."""
    PARTS.append(dict(ref=ref, value=value, sym=sym, fp=fp, lcsc=lcsc, pins=pins, side=side, note=note))


def two(ref, value, sym, fp, lcsc, n1, n2, side="F"):
    t = "passive"
    PARTS.append(dict(ref=ref, value=value, sym=sym, fp=fp, lcsc=lcsc, side=side,
                      pins=[("1", "1", t, n1, "T"), ("2", "2", t, n2, "B")]))


# Passive library: value -> (footprint, LCSC). All JLC Basic unless noted.
R0402 = {"22": "C25092", "4.7k": "C25900", "5.1k": "C25905", "10k": "C25744", "12k": "C25752",
         "15k": "C25756", "47k": "C25792", "51k": "C25794", "100k": "C25741", "220k": "C25767",
         "1M": "C26083"}
R0603 = {"390": "C23151", "13k": "C22797", "43k": "C23172", "10k": "C25804"}
CAPS = {"100n": ("C_0402_1005Metric", "C1525"), "1u": ("C_0402_1005Metric", "C52923"),
        "10n/50V": ("C_0402_1005Metric", "C15195"), "4.7u/10V": ("C_0402_1005Metric", "C23733"),
        "100n/50V": ("C_0603_1608Metric", "C14663"), "10u/10V": ("C_0603_1608Metric", "C19702"),
        "1u/50V": ("C_0805_2012Metric", "C28323"), "2.2u/50V": ("C_0805_2012Metric", "C377773"),
        "4.7u/25V": ("C_0805_2012Metric", "C1779"), "10u/25V": ("C_0805_2012Metric", "C15850"),
        "22u/25V": ("C_0805_2012Metric", "C45783")}

_n = {"R": 0, "C": 0}


def R(val, a, b, size="0402"):
    _n["R"] += 1
    lib = R0402 if size == "0402" else R0603
    two(f"R{_n['R']}", val, "R", f"R_{size}_{'1005' if size == '0402' else '1608'}Metric", lib[val], a, b)


def C(val, a, b="GND"):
    _n["C"] += 1
    fp, lcsc = CAPS[val]
    two(f"C{_n['C']}", val.replace("u", "µ"), "C", fp, lcsc, a, b)


P, B, PI, PO, NC = "passive", "bidirectional", "power_in", "power_out", "no_connect"

# ---------------- MCU ----------------
ESP = [  # (pin, name, net)
    ("1", "GND", "GND"), ("2", "3V3", "3V3"), ("3", "EN", "EN"), ("4", "IO4", "CKH"), ("5", "IO5", "D0"),
    ("6", "IO6", "D1"), ("7", "IO7", "D2"), ("8", "IO15", "D3"), ("9", "IO16", "D4"), ("10", "IO17", "D5"),
    ("11", "IO18", "D6"), ("12", "IO8", "D7"), ("13", "IO19/USB_D-", "USB_DN"), ("14", "IO20/USB_D+", "USB_DP"),
    ("15", "IO3", "FL_PWM_C"), ("16", "IO46", "FL_PWM_W"), ("17", "IO9", "D8"), ("18", "IO10", "D9"),
    ("19", "IO11", "D10"), ("20", "IO12", "D11"), ("21", "IO13", "D12"), ("22", "IO14", "D13"),
    ("23", "IO21", "D14"), ("24", "IO47", "D15"), ("25", "IO48", "CKV"), ("26", "IO45", "STV"),
    ("27", "IO0/BOOT", "KEY_PWR"), ("28", "IO35", None), ("29", "IO36", None), ("30", "IO37", None),
    ("31", "IO38", "EXP_INT"), ("32", "IO39", "SDA"), ("33", "IO40", "SCL"), ("34", "IO41", "STH"),
    ("35", "IO42", "LEH"), ("36", "RXD0/IO44", "SD_CMD"), ("37", "TXD0/IO43", "SD_CLK"), ("38", "IO2", "SD_D0"),
    ("39", "IO1", "IMU_INT1"), ("40", "GND", "GND"), ("41", "EP", "GND")]
ic("U1", "ESP32-S3-WROOM-1-N16R8", "ESP32-S3-WROOM-1", "ESP32-S3-WROOM-1", "C2913202",
   [(n, nm, PI if nm in ("3V3",) else (PI if net == "GND" else (NC if net is None else B)), net,
     "L" if int(n) <= 20 else "R") for n, nm, net in ESP], side="B")
C("22u/25V", "3V3"); C("10u/10V", "3V3"); C("100n", "3V3"); C("100n", "3V3")
R("10k", "3V3", "EN"); C("1u", "EN")                          # EN RC reset (Espressif: 10k + 1 µF)
R("10k", "3V3", "KEY_PWR")                                     # GPIO0 strap high; power key pulls low

# ---------------- USB-C + ESD ----------------
ic("J1", "USB-C mid-mount", "USB_C_16P", "USB_C_HCTL_HC-TYPE-C-16P-CB1.6", "C2894902", [
    ("A4", "VBUS", PI, "VBUS", "L"), ("B4", "VBUS", PI, "VBUS", "L"), ("A5", "CC1", P, "CC1", "L"),
    ("B5", "CC2", P, "CC2", "L"), ("A6", "D+", P, "USB_DP", "R"), ("B6", "D+", P, "USB_DP", "R"),
    ("A7", "D-", P, "USB_DN", "R"), ("B7", "D-", P, "USB_DN", "R"), ("A8", "SBU1", NC, None, "R"),
    ("B8", "SBU2", NC, None, "R"), ("A1", "GND", P, "GND", "L"), ("B1", "GND", P, "GND", "L"),
    ("SH", "SHIELD", P, "GND", "L")], side="B")
R("5.1k", "CC1", "GND"); R("5.1k", "CC2", "GND")
ic("U9", "USBLC6-2SC6", "USBLC6-2SC6", "SOT-23-6", "C7519", [
    ("1", "I/O1", P, "USB_DP", "L"), ("6", "I/O1", P, "USB_DP", "R"), ("3", "I/O2", P, "USB_DN", "L"),
    ("4", "I/O2", P, "USB_DN", "R"), ("5", "VBUS", PI, "VBUS", "R"), ("2", "GND", PI, "GND", "L")])

# ---------------- Charger, battery, fuel gauge, 3V3 ----------------
ic("U4", "BQ25185DLHR", "BQ25185", "TI_WSON-10_DLH_2x2mm_P0.4mm", "C19725033", [
    ("10", "IN", PI, "VBUS", "L"), ("4", "~{CE}", P, "GND", "L"), ("6", "TS/MR", P, "CHG_TS", "L"),
    ("7", "ILIM/VSET", P, "CHG_ILIM", "L"), ("8", "ISET", P, "CHG_ISET", "L"), ("5", "GND", PI, "GND", "L"),
    ("11", "EP", PI, "GND", "L"), ("1", "SYS", PO, "VSYS", "R"), ("2", "BAT", P, "VBAT", "R"),
    ("9", "STAT1", "open_collector", "CHG_STAT1", "R"), ("3", "STAT2", "open_collector", "CHG_STAT2", "R")])
C("10u/25V", "VBUS")
R("10k", "CHG_TS", "GND")                 # no cell NTC: fixed 10k = 25 °C (datasheet 6.3.9)
R("13k", "CHG_ILIM", "GND", "0603")       # ILIM 1.1 A, VBATREG 4.2 V (table 6-1)
R("390", "CHG_ISET", "GND", "0603")       # ICHG = 300 AΩ / 390 Ω = 0.77 A ≈ 0.5 C of 1500 mAh
C("22u/25V", "VSYS"); C("10u/25V", "VSYS"); C("10u/25V", "VBAT")
R("10k", "3V3", "CHG_STAT1"); R("10k", "3V3", "CHG_STAT2")
R("100k", "VBUS", "VBUS_DET"); R("220k", "VBUS_DET", "GND")   # 5 V -> 3.4 V into the 5 V-tolerant PCA9535
ic("BT1", "4025130 cell pads", "BAT_PADS", "BAT_PADS_2x4mm", "", [
    ("1", "+", P, "VBAT", "T"), ("2", "-", P, "GND", "B")], side="B")

ic("U6", "MAX17048G+T10", "MAX17048", "DFN-8-1EP_2x2mm_P0.5mm_EP0.9x1.3mm", "C2682616", [
    ("3", "VDD", PI, "VBAT", "L"), ("2", "CELL", P, "VBAT", "L"), ("1", "CTG", P, "GND", "L"),
    ("6", "QSTRT", P, "GND", "L"), ("4", "GND", PI, "GND", "L"), ("9", "EP", PI, "GND", "L"),
    ("7", "SCL", B, "SCL", "R"), ("8", "SDA", B, "SDA", "R"), ("5", "~{ALRT}", "open_collector", "FG_ALRT", "R")])
C("100n", "VBAT")
R("100k", "3V3", "FG_ALRT")

ic("U5", "RT9080-33GJ5", "RT9080", "TSOT-23-5", "C841192", [
    ("1", "VIN", PI, "VSYS", "L"), ("3", "EN", P, "VSYS", "L"), ("2", "GND", PI, "GND", "L"),
    ("5", "VOUT", PO, "3V3", "R"), ("4", "NC", NC, None, "R")])
C("1u", "VSYS"); C("1u", "3V3"); C("10u/10V", "3V3")

# ---------------- IO expander (V7 map: port 1 = EPD control, port 0 = ours) ----------------
ic("U3", "PCA9535PW", "PCA9535", "TSSOP-24_4.4x7.8mm_P0.65mm", "C255606", [
    ("24", "VDD", PI, "3V3", "L"), ("22", "SCL", B, "SCL", "L"), ("23", "SDA", B, "SDA", "L"),
    ("1", "~{INT}", "open_collector", "EXP_INT", "L"), ("21", "A0", P, "GND", "L"), ("2", "A1", P, "GND", "L"),
    ("3", "A2", P, "GND", "L"), ("12", "VSS", PI, "GND", "L"),
    ("4", "IO0_0", B, "KEY_UP", "R"), ("5", "IO0_1", B, "KEY_DOWN", "R"), ("6", "IO0_2", B, "KEY_MENU", "R"),
    ("7", "IO0_3", B, "SD_EN", "R"), ("8", "IO0_4", B, "CHG_STAT1", "R"), ("9", "IO0_5", B, "CHG_STAT2", "R"),
    ("10", "IO0_6", B, "VBUS_DET", "R"), ("11", "IO0_7", B, "FG_ALRT", "R"),
    ("13", "IO1_0", B, "EPD_OE", "R"), ("14", "IO1_1", B, "EPD_MODE", "R"), ("15", "IO1_2", NC, None, "R"),
    ("16", "IO1_3", B, "TPS_PWRUP", "R"), ("17", "IO1_4", B, "TPS_VCOM_CTRL", "R"),
    ("18", "IO1_5", B, "TPS_WAKEUP", "R"), ("19", "IO1_6", B, "TPS_PWRGOOD", "R"),
    ("20", "IO1_7", B, "TPS_nINT", "R")])
C("100n", "3V3")
R("4.7k", "3V3", "SDA"); R("4.7k", "3V3", "SCL"); R("10k", "3V3", "EXP_INT")

# ---------------- IMU ----------------
ic("U7", "LIS2DW12TR", "LIS2DW12", "LGA-12_2x2mm_P0.5mm", "C189624", [
    ("9", "VDD", PI, "3V3", "L"), ("10", "VDD_IO", PI, "3V3", "L"), ("2", "CS", P, "3V3", "L"),
    ("3", "SDO/SA0", P, "3V3", "L"), ("6", "GND", PI, "GND", "L"), ("8", "GND", PI, "GND", "L"),
    ("7", "RES", P, "GND", "L"), ("5", "NC", P, "GND", "L"),
    ("1", "SCL", B, "SCL", "R"), ("4", "SDA", B, "SDA", "R"), ("12", "INT1", B, "IMU_INT1", "R"),
    ("11", "INT2", NC, None, "R")])
C("100n", "3V3"); C("1u", "3V3")

# ---------------- microSD + load switch ----------------
ic("U8", "SY6280AAC", "SY6280", "SOT-23-5", "C55136", [
    ("5", "IN", PI, "3V3", "L"), ("4", "EN", P, "SD_EN", "L"), ("3", "ISET", P, "SD_ISET", "L"),
    ("2", "GND", PI, "GND", "L"), ("1", "OUT", PO, "SD_VDD", "R")])
R("15k", "SD_ISET", "GND"); R("100k", "SD_EN", "GND")         # 0.45 A limit; off at reset
C("1u", "3V3"); C("10u/10V", "SD_VDD"); C("100n", "SD_VDD")
ic("J4", "microSD 104031-0811", "MICROSD", "microSD_HC_Molex_104031-0811", "C585350", [
    ("4", "VDD", PI, "SD_VDD", "L"), ("6", "VSS", PI, "GND", "L"), ("SH", "SHIELD", P, "GND", "L"),
    ("9", "DET_A", NC, None, "L"), ("10", "DET_B", NC, None, "L"),
    ("5", "CLK", P, "SD_CLK", "R"), ("3", "CMD", P, "SD_CMD", "R"), ("7", "DAT0", P, "SD_D0", "R"),
    ("8", "DAT1", P, "SD_D1", "R"), ("1", "DAT2", P, "SD_D2", "R"), ("2", "DAT3/CD", P, "SD_D3", "R")])
for n in ("SD_CMD", "SD_D0", "SD_D1", "SD_D2", "SD_D3"):
    R("10k", "SD_VDD", n)

# ---------------- Keys ----------------
ic("SW1", "POWER", "SW_PUSH", "SW_SPST_EVQP7A", "C79167", [("1", "1", P, "KEY_PWR", "L"), ("2", "2", P, "GND", "R")])
ic("SW2", "MENU", "SW_PUSH", "SW_SPST_EVQP7A", "C79167", [("1", "1", P, "KEY_MENU", "L"), ("2", "2", P, "GND", "R")])
ic("SW3", "PAGE_UP", "SW_PUSH", "SW_Push_1P1T_XKB_TS-1187A", "C318884", [("1", "1", P, "KEY_UP", "L"), ("2", "2", P, "GND", "R")])
ic("SW4", "PAGE_DOWN", "SW_PUSH", "SW_Push_1P1T_XKB_TS-1187A", "C318884", [("1", "1", P, "KEY_DOWN", "L"), ("2", "2", P, "GND", "R")])
for n in ("KEY_MENU", "KEY_UP", "KEY_DOWN"):
    R("100k", "3V3", n)

# ---------------- Front light: 2 x RY3730 boost string drivers (v7-kaleido style) ----------------
for u, l, d, ch in (("U10", "L3", "D5", "W"), ("U11", "L4", "D6", "C")):
    ic(u, "RY3730", "RY3730", "SOT-23-6", "C370887", [
        ("6", "IN", PI, "VSYS", "L"), ("4", "CTRL", P, f"FL_PWM_{ch}", "L"), ("2", "GND", PI, "GND", "L"),
        ("1", "SW", P, f"FL{ch}_SW", "R"), ("5", "OVP", P, f"FL{ch}_A", "R"), ("3", "FB", P, f"FL{ch}_K", "R")])
    two(l, "4.7µH", "L", "L_Changjiang_FNR4018S", "C167806", "VSYS", f"FL{ch}_SW")
    two(d, "B5819W", "D_Schottky", "D_SOD-123", "C8598", f"FL{ch}_A", f"FL{ch}_SW")   # pin1 = K
    C("4.7u/25V", "VSYS"); C("1u/50V", f"FL{ch}_A")      # OVP is 35 V: output cap rated 50 V
    R("22", f"FL{ch}_K", "GND")                           # I_LED = 0.25 V / 22 Ω = 11 mA per string
    R("100k", f"FL_PWM_{ch}", "GND")                      # CTRL must not float; off at boot
ic("J3", "FH34SRJ-6S-0.5SH(50)", "FPC_6P", "Hirose_FH34SRJ-6S-0.5SH_1x06-1MP_P0.50mm_Horizontal", "C224194", [
    ("1", "W_A", P, "FLW_A", "L"), ("2", "W_A", P, "FLW_A", "L"), ("3", "C_A", P, "FLC_A", "L"),
    ("4", "C_K", P, "FLC_K", "R"), ("5", "W_K", P, "FLW_K", "R"), ("6", "W_K", P, "FLW_K", "R"),
    ("MP", "MP", P, "GND", "R")])

# ---------------- EPD PMIC (EPDiy V7 circuit) ----------------
TPS = [("1", "VREF", P, "VREF"), ("2", "~{INT}", "open_collector", "TPS_nINT"), ("3", "VNEG", P, "VNEG"),
       ("4", "VNEG_IN", P, "VNEG_IN"), ("5", "WAKEUP", P, "TPS_WAKEUP"), ("6", "DGND", PI, "GND"),
       ("7", "INT_LDO", P, "INT_LDO"), ("8", "AGND1", PI, "GND"), ("9", "VNEG_DIS", P, "VNEG"),
       ("10", "VIN", PI, "VSYS"), ("11", "NC", NC, None), ("12", "VCOM_CTRL", P, "TPS_VCOM_CTRL"),
       ("13", "NC", NC, None), ("14", "VCOM_DIS", P, "GND"), ("15", "VCOM", P, "VCOM"),
       ("16", "VCOM_PWR", P, "VNEG_IN"), ("17", "SCL", B, "SCL"), ("18", "SDA", B, "SDA"),
       ("19", "VPOS_DIS", P, "VPOS"), ("20", "NC", NC, None), ("21", "PWRUP", P, "TPS_PWRUP"),
       ("22", "PBKG", P, "VNEG_IN"), ("23", "PWR_GOOD", "open_collector", "TPS_PWRGOOD"),
       ("24", "VIN_P", PI, "VSYS"), ("25", "VN_SW", P, "VN_SW"), ("26", "VN", P, "VNEG_IN"),
       ("27", "VEE_IN", P, "VNEG_IN"), ("28", "VEE_DRV", P, "VEE_DRV"), ("29", "VEE_DIS", P, "VGL"),
       ("30", "VEE_D", P, "VEE_D"), ("31", "VEE_FB", P, "VEE_FB"), ("32", "PGND2", PI, "GND"),
       ("33", "VDDH_FB", P, "VDDH_FB"), ("34", "VDDH_D", P, "VDDH_D"), ("35", "VDDH_DIS", P, "VGH"),
       ("36", "VDDH_DRV", P, "VDDH_DRV"), ("37", "VDDH_IN", P, "VB"), ("38", "NC", NC, None),
       ("39", "NC", NC, None), ("40", "VB_SW", P, "VB_SW"), ("41", "PGND1", PI, "GND"), ("42", "VB", P, "VB"),
       ("43", "VPOS_IN", P, "VB"), ("44", "VPOS", P, "VPOS"), ("45", "VIN3P3", PI, "3V3"),
       ("46", "V3P3", PO, "EPD_VDD"), ("47", "TS", P, "TPS_TS"), ("48", "AGND2", PI, "GND"),
       ("49", "EP/PBKG", P, "VNEG_IN")]
ic("U2", "TPS651851RSLR", "TPS651851", "TPS651851RSLR", "C702311",
   [(n, nm, t, net, "L" if int(n) <= 24 else "R") for n, nm, t, net in TPS])
C("4.7u/10V", "VREF"); C("4.7u/10V", "INT_LDO"); C("10u/25V", "VSYS"); C("10u/25V", "VSYS"); C("100n", "3V3")
C("10u/10V", "EPD_VDD")
two("L1", "4.7µH", "L", "L_Changjiang_FNR4018S", "C167806", "VN_SW", "GND")
two("D1", "B5819W", "D_Schottky", "D_SOD-123", "C8598", "VN_SW", "VNEG_IN")
C("4.7u/25V", "VNEG_IN"); C("4.7u/25V", "VNEG_IN"); C("4.7u/25V", "VNEG_IN")
two("L2", "2.2µH", "L", "L_Changjiang_FNR4012S", "C167776", "VSYS", "VB_SW")
two("D2", "B5819W", "D_Schottky", "D_SOD-123", "C8598", "VB", "VB_SW")
C("4.7u/25V", "VB"); C("4.7u/25V", "VB")
C("4.7u/25V", "VPOS"); C("1u/50V", "VPOS"); R("47k", "VPOS", "GND")
C("4.7u/25V", "VNEG"); C("1u/50V", "VNEG"); R("47k", "VNEG", "GND")
C("4.7u/10V", "VCOM"); C("1u", "VCOM"); R("100k", "VCOM", "GND")
C("10n/50V", "VEE_DRV", "VEE_PUMP"); C("100n/50V", "VEE_D")
ic("D3", "BAV99", "BAV99", "SOT-23", "C2500", [("1", "A1", P, "VGL", "L"), ("3", "K1/A2", P, "VEE_PUMP", "R"),
                                               ("2", "K2", P, "VEE_D", "R")])
C("2.2u/50V", "VGL"); C("1u/50V", "VGL"); R("47k", "VGL", "GND")
R("1M", "VGL", "VEE_FB"); R("51k", "VEE_FB", "GND")            # V7: 52.3k (not Basic): VGL ≈ -20.5 V
C("10n/50V", "VDDH_DRV", "VDDH_PUMP"); C("100n/50V", "VDDH_D")
ic("D4", "BAV99", "BAV99", "SOT-23", "C2500", [("1", "A1", P, "VDDH_D", "L"), ("3", "K1/A2", P, "VDDH_PUMP", "R"),
                                               ("2", "K2", P, "VGH", "R")])
C("2.2u/50V", "VGH"); C("1u/50V", "VGH"); R("47k", "VGH", "GND")
R("1M", "VGH", "VDDH_FB"); R("47k", "VDDH_FB", "GND")          # V7: 47.5k (not Basic): VGH ≈ +22.3 V
R("43k", "TPS_TS", "GND", "0603"); R("10k", "TPS_TS", "GND", "0603")   # V7 NTC slot, fixed 25 °C
R("10k", "3V3", "TPS_nINT"); R("10k", "3V3", "TPS_PWRGOOD")

# ---------------- Panel connector (ED078KC1 / EPDiy V7 40-pin map) ----------------
EPD = {1: "VGL", 2: None, 3: "VGH", 4: None, 5: "EPD_VDD", 6: "EPD_MODE", 7: "CKV", 8: "STV", 9: "GND",
       10: "VCOM", 11: "EPD_VDD", 12: "GND", 13: "CKH", 22: "GND", 31: "STH", 32: "LEH", 33: "EPD_OE",
       34: "EPD_VDD", 35: None, 36: "VPOS", 37: None, 38: "VNEG", 39: None, 40: None}
EPD.update({14 + i: f"D{i}" for i in range(8)})
EPD.update({23 + i: f"D{8 + i}" for i in range(8)})
EPD_NAMES = {1: "VGL", 3: "VGH", 5: "VDD", 6: "MODE", 7: "CKV", 8: "SPV", 9: "VSS", 10: "VCOM", 11: "VDD",
             12: "VSS", 13: "XCL", 22: "VSS", 31: "XSTL", 32: "XLE", 33: "XOE", 34: "TEST", 36: "VPOS",
             38: "VNEG", 40: "BORDER"}
ic("J2", "FH12-40S-0.5SH(55)", "FPC_40P", "Hirose_FH12-40S-0.5SH_1x40-1MP_P0.50mm_Horizontal", "C202114",
   [(str(i), EPD_NAMES.get(i) or EPD[i] or "NC", NC if EPD[i] is None else P, EPD[i], "L" if i <= 20 else "R")
    for i in range(1, 41)]
   + [("MP", "MP", P, "GND", "R")])

# ---------------- Test pads (not in BOM) ----------------
for i, net in enumerate(("VGH", "VGL", "VPOS", "VNEG", "VCOM", "3V3", "VSYS", "GND", "EN",
                         "FLW_A", "FLW_K", "FLC_A", "FLC_K"), 1):
    ic(f"TP{i}", net, "TP", "TestPoint_Pad_D1.0mm", "", [("1", "1", P, net, "B")])

FLAGS = ["GND", "VBUS", "VBAT"]      # PWR_FLAG: nets fed by connectors / pads


def nets():
    out = {}
    for p in PARTS:
        for n, nm, t, net, s in p["pins"]:
            if net:
                out.setdefault(net, []).append((p["ref"], n))
    return out


if __name__ == "__main__":
    ns = nets()
    single = {k: v for k, v in ns.items() if len(v) < 2}
    assert not single, single                 # every net needs two ends
    refs = [p["ref"] for p in PARTS]
    assert len(refs) == len(set(refs))
    print(len(PARTS), "parts,", len(ns), "nets")
