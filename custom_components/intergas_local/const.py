DOMAIN = "intergas_local"
DEFAULT_SCAN_INTERVAL = 120

ERROR_CODES = {
    0: "-",
    1: "defrost_failed",
    2: "low_pressure",
    3: "high_pressure",
    4: "compressor_outside_op_range",
    5: "exhaust_temp_too_high",
    6: "condensor_temp_too_high",
    7: "outdoorunit_specific_auto_restart",
    8: "outdoorunit_specific_locked",
    9: "outdoorunit_control_guard",
    10: "water_flow_too_low",
    11: "water_flow_too_low_defrost",
    12: "condensor_gas_too_low",
    13: "no_outdoor_sensor",
    14: "pumpdown_failed",
    15: "dsh_too_low",
    16: "ssh_too_low",
    17: "ssh_too_high",
    18: "cooling_mode_temps",
    19: "condensor_liquid_sensor",
    20: "xtp_device_water_inlet",
    21: "xtp_device_water_outlet",
    22: "xtp_device_refrigerant_liquid",
    23: "xtp_device_refrigerant_gas",
    24: "large_toutdoor_drop",
    25: "defrost_failed_watertemp_low",
    26: "defrost_failed_refrigerant",
    27: "condensor_temp_too_high_odu",
    28: "active_defrost_prohibited",
    29: "compressor_starts_too_often",
    30: "abnormal_compressor_stop",
    31: "protection_defrost_too_often",
    32: "water_temp_too_low",
    33: "unexpected_4way_valve_pos_odu",
    34: "unexpected_4way_valve_pos_idu",
    35: "cooling_refrigerant_liquid_low",
    36: "4way_valve_fault",
    128: "ac_bus_voltage_high",
    129: "ac_bus_voltage_low",
    130: "dc_bus_overvoltage",
    131: "compressor_overcurrent_hardware",
    132: "compressor_overcurrent_firmware",
    133: "ac_input_overcurrent_hardware",
    134: "ac_input_overcurrent_firmware",
    135: "compressor_current_overload",
    136: "phase_loss_loss_of_synchronism",
    137: "ipm_temp_protection",
    138: "outdoor_dc_fan_fault",
    139: "suction_temp_sensor_error",
    140: "odu_discharge_temp_sensor_error",
    141: "odu_coil_temp_sensor_error",
    142: "ambient_temp_sensor_error",
    143: "discharge_temp_high_error",
    144: "condensing_temp_high_error",
    145: "odu_idu_communication_error",
    146: "dc_bus_undervoltage",
    147: "fault_odu_onboard_eeprom_fault",
    148: "fault_odu_refrigerant_liquid_temperature",
    149: "fault_odu_refrigerant_gas_temperature",
    150: "fault_odu_water_outlet_temperature",
    151: "fault_odu_water_inlet_temperature",
    152: "fault_odu_gas_leakage_sensor",
    153: "fault_odu_lp_switch",
    154: "fault_odu_hp_switch",
    155: "fault_odu_water_pressure_switch",
    156: "fault_odu_water_flow_sensor",
    157: "fault_odu_mcu_eeprom_error",
    158: "fault_odu_system_reset_error",
    159: "fault_odu_ac_input_current_protection",
    160: "fault_odu_suction_low_protection",
    161: "fault_odu_ambient_protection",
    162: "fault_odu_water_inlet_protection",
    163: "fault_odu_water_outlet_protection",
    164: "fault_odu_ac_refrigerant_gas_protection",
    165: "fault_odu_ac_refrigerant_liquid_protection",
    166: "fault_odu_identification_plate_fault",
    255: "no_error",
    65535: "unconnected",
}

HEAT_PUMP_MODES = {
    0: "Dhw",
    1: "Heating",
    2: "Cooling",
    253: "Pumpdown",
    254: "Off",
    255: "Undefined",
}

WORKING_MODES = {
    0: "Cooling",
    1: "Heating",
    2: "Defrosting",
    3: "Pumpdown",
    255: "Undefined",
}

NOTIFICATION_CODES = {
    0: "PARAMETER_OUT_OF_BOUNDS",
    1: "LOW_PRESSURE",
    2: "NO_PRESSURE",
    7: "INVALID_MODBUS_ADDRESS_ODU",
    8: "XTP_FAULT_HP_OFF",
    9: "HEATPUMP_SELECT_PHASE",
    10: "HEATPUMP_REMOTE_OF",
    11: "HEATPUMP_FAILED",
    12: "KWH_METER",
    13: "CONDENSOR_OVERHEAT",
    14: "ROOMTHERM_FAILED",
    15: "CRANKHEATER",
    16: "WATER_TEMP_SENSORS",
    18: "EEPROM_BROKEN",
    19: "BMM_BROKEN",
    20: "NO_FLOW_DHW_CIRCUIT",
    21: "NO_FLOW_CH_CIRCUIT",
    22: "FLOW_CONTROL_DISABLED",
    23: "COMMISSIONING_LOW_FLOW",
    24: "FLOW_SENSOR_INSTALL_ERROR",
    26: "RTC_TIME_INVALID",
    27: "RTC_CLOCK",
    28: "SERVICE_NOTIFICATION",
    29: "SUPPLY_SENSOR_REQUIRED",
    30: "ON_OFF_BOILER_MISSING_T43",
    31: "_UNKNOWN",
    32: "DEFROST_TIMEOUT",
    33: "DEFROST_MONITOR_TIMEOUT",
    34: "HEATPUMP_SELFTEST_FAILED",
    37: "SENSOR_HP_RETURN",
    38: "SENSOR_HP_SUPPLY",
    39: "SENSOR_SYSTEM_SUPPLY",
    40: "SENSOR_OUTDOOR",
    41: "SENSOR_CONDENSOR_REF_LIQ",
    42: "SENSOR_CONDENSOR_REF_GAS",
    43: "SENSOR_AUX_1",
    44: "SENSOR_AUX_2",
    46: "SENSOR_BOILER_RETURN",
    47: "SENSOR_BOILER_SUPPLY",
    48: "BOILER_FLOW_TOO_HIGH",
    49: "BOILER_FLOW_TOO_LOW",
    50: "BOILER_FLOW_REVERSED",
    51: "BOILER_FAULT",
    52: "BOILER_OPENTHERM_FAULT",
    53: "BOILER_BOILER_SETTING_MAX",
    54: "BOILER_NO_CH_REPONSE",
    55: "BOILER_NOTIFICATION",
    56: "BOILER_TEMP_TOO_HIGH",
    57: "BOILER_MAX_TEMP_TOO_LOW",
    58: "CH_TEMP_PROTECTION_ACTIVE",
    60: "THERMOSTAT_VERSION",
    61: "THERMOSTAT_AUTODETECT_FLOW_FAULT",
    70: "INDOOR_UNIT_ERROR",
    71: "HP_WATER_FLOW_TOO_LOW",
    72: "HP_WATER_FLOW_TOO_LOW_DEFROST",
    73: "REFRIDGERANT_LOW",
    74: "HP_DEFROST_STOP_LOW_WATER_TEMP",
    75: "COMPRESSOR_RUNTIME_TOO_SHORT",
    80: "WIFI_NO_COMMUNICATION",
    81: "SENSOR_HP_SUPPLY_CAL_OUT_OF_BOUND",
    82: "SENSOR_SYSTEM_SUPPLY_CAL_OUT_OF_BOUND",
    83: "OUTDOOR_TEMP_REQUIRED_MISSING",
    84: "BOOTLOADER_STAGE1_UPDATE_FAILED",
    85: "ODU_NOT_CAPABLE_OF_COOLING",
    86: "SYSTEM_NOT_CAPABLE_OF_COOLING",
    90: "DHW_SENSOR_CONFIG_ERROR",
    91: "DHW_SENSOR_READ_ERROR",
    92: "DHW_SWITCH_CONFIG_ERROR",
    93: "DHW_VALVE_CONFIG_ERROR",
    94: "LEGIONELLA_PREVENTION_FAILED",
    95: "THREE_WAY_VALVE_FAULT",
    96: "DHW_NO_TEMP_INCREASE",
    100: "BOOTLOADER_STAGE2_UPDATE_INVALID",
    101: "BOOTLOADER_STAGE2_UPDATE_FAILED",
    102: "BOOTLOADER_STAGE2_UPDATE_REVERTED",
    103: "BOOTLOADER_STAGE2_UPDATE_MISSING_DEPS",
    104: "BOOTLOADER_STAGE2_UPDATE_UNKNOWN_ERROR",
    110: "MAIN_APP_UPDATE_INVALID",
    111: "MAIN_APP_UPDATE_FAILED",
    112: "MAIN_APP_UPDATE_REVERTED",
    113: "MAIN_APP_UPDATE_MISSING_DEPS",
    114: "MAIN_APP_UPDATE_UNKNOWN_ERROR",
    120: "UI_UPDATE_INVALID",
    121: "UI_UPDATE_FAILED",
    122: "UI_UPDATE_REVERTED",
    123: "UI_UPDATE_MISSING_DEPS",
    124: "UI_UPDATE_UNKNOWN_ERROR",
    130: "KEYSTORE_UPDATE_INVALID",
    131: "KEYSTORE_UPDATE_FAILED",
    132: "KEYSTORE_UPDATE_REVERTED",
    133: "KEYSTORE_UPDATE_MISSING_DEPS",
    134: "KEYSTORE_UPDATE_UNKNOWN_ERROR",
    140: "FILESYSTEM_UPDATE_INVALID",
    141: "FILESYSTEM_UPDATE_FAILED",
    142: "FILESYSTEM_UPDATE_REVERTED",
    143: "FILESYSTEM_UPDATE_MISSING_DEPS",
    144: "FILESYSTEM_UPDATE_UNKNOWN_ERROR",
    150: "KEYSTORE_BACKUP_FAILED",
    151: "INVALID_HARDWARE_UPDATE_BLOCKED",
    255: "-",
}

LOCKOUT_CODES = {
    1: "CH_PUMP",
    2: "DHW_PUMP",
    3: "CONDENSOR_OVERHEAT",
    9: "ERROR_DEVICE",
    10: "DEFROST_WATER_TEMP_LOW",
    18: "HEATPUMP_TYPE_UNCONFIGURED",
    19: "BMM_ILLIGAL_SERIAL",
    20: "STORAGEHANDLER_SYNC",
    22: "FIRMWARE_COMPATIBILITY",
    23: "XTP_DEVICE_INTERNAL_FAULT",
    24: "XTP_DEVICE_CONFIG_FAULT",
    25: "XTP_COMMUNICATION_FAULT",
    26: "XTP_START_FAULT",
    31: "ERROR_UNKNOWN",
    37: "SENSOR_HP_RETURN",
    38: "SENSOR_HP_SUPPLY",
    39: "SENSOR_SYSTEM_SUPPLY",
    40: "SENSOR_OUTDOOR",
    41: "SENSOR_OUTDOOR_NOT_CONNECTED",
    42: "SENSOR_CONDENSOR_REF_GAS",
    46: "SENSOR_BOILER_RETURN",
    47: "SENSOR_BOILER_SUPPLY",
    50: "CODE_THERMOSTAT_HEATPUMP",
    51: "CODE_THERMOSTAT_BOILER",
    254: "BYPASS_MODE_ACTIVE",
    255: "-",
}

HEAT_DEMAND_STATUS = {
    0: "opentherm",
    15: "boiler_ext",
    24: "frost",
    37: "ch_rf",
    51: "dhw_int",
    85: "sensortest",
    86: "commissioning",
    87: "crankheating",
    88: "commissioning_waiting",
    102: "ch",
    103: "ch_wait",
    104: "defrosting",
    105: "defrosting_wait",
    106: "defrosting_wait_flow",
    107: "ch_blocked_by_sgready",
    108: "ch_wait_dhw_active",
    109: "ch_concrete_drying",
    117: "starting_cooling",
    118: "cooling",
    119: "cooling_wait",
    120: "cooling_blocked_by_sgready",
    121: "cooling_waiting_for_flow",
    122: "cooling_condense_protection",
    123: "cooling_floor_thermostat_off",
    126: "standby",
    127: "off",
    153: "postrun_boiler",
    170: "service",
    171: "heatpump_selftest",
    189: "postrun_cooling",
    204: "dhw",
    205: "dhw_hreco",
    206: "dhw_legionella_prevention",
    207: "dhw_wait",
    230: "starting_ch",
    231: "postrun_ch",
    240: "boiler_int",
    255: "heatup",
}

BLOCK_REASON_CODES = {
    0: "none",
    1: "no_demand",
    2: "lockout",
    3: "heatpump_fault",
    4: "cold_start_override",
    5: "overtemperature",
    6: "passive_defrost",
    7: "active_defrost_prohibited",
    8: "sensor_calibration",
    32: "outside_odu_oprange",
    33: "high_watertemp",
    34: "low_outdoortemp",
    35: "sgready",
    36: "boiler_only_op",
    37: "clock_program",
    38: "cop_low",
    39: "no_tod_sensor",
    40: "low_watertemp",
    41: "high_outdoortemp",
    42: "dhw_backup_active",
    43: "dm_control_stop",
    44: "external_power_limit",
    45: "cooling_condense_prot",
    46: "cooling_floor_thermostat",
    255: "unknown",
}
BLOCK_REASON_UNKNOWN = "unknown"
BLOCK_REASON_OPTIONS = list(dict.fromkeys(BLOCK_REASON_CODES.values()))

SYSTEM_STATUS = {
    0: "Monitor lockout",
    1: "Pump Venting",
    2: "Service",
    3: "Defrost",
    4: "Domestic Hot Water (DHW)",
    5: "Roomheating Comfort",
    6: "Roomheating Eco",
    7: "Roomcooling",
    8: "DHW Heatexchanger",
    9: "Floor heating protocol",
    12: "Anti freeze",
    13: "Pump maintenance",
    14: "Idle",
    255: "No task",
}

XTREME_BURNER_STATUS = {
    0: "Startup",
    1: "Interpurge",
    2: "Postpurge",
    4: "Prepurge",
    8: "Ignition",
    16: "Waiting",
    32: "Running",
    64: "Rest",
    128: "Lockout",
}

# Official 16-bit flags of f9f2 (bivalent_service_flags) from Intergas Xtend web-app.
F9F2_BITS = {
    0: "HeatpumpNotAllowed",
    1: "HPFailedBackupActive",
    2: "BoilerNeeded",
    3: "HPCopEfficiencyOkay",
    4: "InitialDelayDone",
    5: "StartWithBoilerImmediatly",
    6: "BackupReqPrev",
    7: "HeatpumpRequested",
    8: "BoilerRequested",
    9: "BoilerActualState",
    10: "BoilerOpenLoopControl",
    11: "BoilerFlameDetected",
    12: "BoilerFlameDurShort",
    13: "LowLoadDetected",
    14: "DefrostActive",
    15: "BlockHpClockProgram",
}

# Known exact values kept for backward compatibility.
F9F2_STATUS = {
    8: "idle",
    136: "heat_pump_demand",
    152: "heat_pump_active",
    412: "heat_pump_boiler_demand",
    2972: "heat_pump_boiler_firing",
    16776: "defrost_boiler_demand",
    16792: "defrost_boiler_demand",
    16796: "defrost_boiler_demand",
    19336: "defrost_boiler_firing",
    19352: "defrost_boiler_firing",
    19356: "defrost_boiler_firing",
}
F9F2_UNKNOWN = "unknown"
F9F2_OPTIONS = [
    "idle",
    "heat_pump_demand",
    "heat_pump_active",
    "heat_pump_low_load",
    "heat_pump_boiler_demand",
    "heat_pump_boiler_firing",
    "boiler_demand",
    "boiler_firing",
    "hp_fault_boiler_demand",
    "hp_fault_boiler_firing",
    "hp_blocked",
    "hp_blocked_boiler_demand",
    "hp_blocked_boiler_firing",
    "clock_block_boiler_demand",
    "clock_block_boiler_firing",
    "cop_low_boiler_demand",
    "cop_low_boiler_firing",
    "defrost",
    "defrost_boiler_demand",
    "defrost_boiler_firing",
    F9F2_UNKNOWN,
]


def decode_f9f2_flags(raw: int) -> list[str]:
    """Return all active official Intergas flag names for f9f2."""
    return [name for bit, name in F9F2_BITS.items() if (raw >> bit) & 1]


def decode_f9f2_status(raw: int) -> str:
    """Decode f9f2 bitmask into a Home Assistant ENUM state."""
    if raw in F9F2_STATUS:
        return F9F2_STATUS[raw]

    hp_not_allowed = bool(raw & (1 << 0))
    hp_failed_backup = bool(raw & (1 << 1))
    cop_ok = bool(raw & (1 << 3))
    delay_done = bool(raw & (1 << 4))
    hp_req = bool(raw & (1 << 7))
    boiler_req = bool(raw & (1 << 8))
    boiler_firing = bool(raw & (1 << 9)) or bool(raw & (1 << 11))
    low_load = bool(raw & (1 << 13))
    defrost = bool(raw & (1 << 14))
    hp_clock_blocked = bool(raw & (1 << 15))

    if defrost:
        if boiler_firing:
            return "defrost_boiler_firing"
        if boiler_req:
            return "defrost_boiler_demand"
        return "defrost"

    if hp_failed_backup:
        return "hp_fault_boiler_firing" if boiler_firing else "hp_fault_boiler_demand"

    if hp_clock_blocked:
        return "clock_block_boiler_firing" if boiler_firing else "clock_block_boiler_demand"

    if hp_not_allowed:
        if boiler_firing:
            return "hp_blocked_boiler_firing"
        if boiler_req:
            return "hp_blocked_boiler_demand"
        return "hp_blocked"

    if not cop_ok and (boiler_firing or boiler_req):
        return "cop_low_boiler_firing" if boiler_firing else "cop_low_boiler_demand"

    if hp_req and boiler_firing:
        return "heat_pump_boiler_firing"
    if hp_req and boiler_req:
        return "heat_pump_boiler_demand"
    if boiler_firing:
        return "boiler_firing"
    if boiler_req:
        return "boiler_demand"
    if hp_req and low_load:
        return "heat_pump_low_load"
    if hp_req and delay_done:
        return "heat_pump_active"
    if hp_req:
        return "heat_pump_demand"

    return "idle"


# Official f9f2 bits used by Intergas Xtend web-app (10.d1132c55.js / app.da72efe7.js):
HEAT_PUMP_DEMAND_MASK = 1 << 7  # HeatpumpRequested
BOILER_DEMAND_MASK = 1 << 8     # BoilerRequested

API_CODES = [
    "4133",
    "47e0",
    "503e",
    "5041",
    "5077",
    "5088",
    "50b5",  # gas_meter_ch_previous_day (m³, divisor 100)
    "50f2",
    "623c",
    "625b",
    "6280",
    "629c",
    "62d1",
    "62e7",
    "63b3",
    "63df",
    "63f0",
    "6505",
    "6578",
    "6579",
    "65a7",
    "65b0",
    "65c1",
    "65d9",
    "6a53",
    "6a8e",
    "6ac5",
    "6c26",
    "6c33",
    "6c53",
    "6c66",
    "6c8a",
    "6ceb",
    "6cfb",
    "7160",
    "71a7",
    "7191",
    "7767",
    "777d",
    "77dd",
    "7921",
    "7940",
    "79b3",
    "7e2c",
    "7e51",
    "7e7a",
    "7ed3",
    "7fec",
    "8434",
    "844c",
    "848e",
    "84d1",
    "8e00",
    "8e18",
    "8e1e",
    "8e37",
    "8e7f",
    "8e8f",
    "8ecb",
    "8ecc",
    "8edb",
    "8ef9",
    "99a2",  # gas_meter_ch_today (m³, divisor 100)
    "f9f2",
]


def build_resource_url(host: str) -> str:
    value = (host or "").strip()
    if not value:
        raise ValueError("Host is required")
    if "//" not in value:
        value = f"http://{value}"
    value = value.rstrip("/")
    codes = ",".join(dict.fromkeys(API_CODES))
    return f"{value}/api/stats/values?fields={codes}"


def build_device_infos(entry_id: str, host: str | None) -> tuple[dict, dict, dict]:
    """Build the (api, xtend, xtreme) device_info dicts shared by all platforms."""
    device_info = {
        "identifiers": {(DOMAIN, entry_id)},
        "name": "Intergas API",
        "manufacturer": "Intergas",
        "model": "Local",
    }
    if host:
        device_info["connections"] = {("ip", host)}

    xtend_device_info = {
        "identifiers": {(DOMAIN, f"{entry_id}_xtend")},
        "name": "Intergas Xtend",
        "manufacturer": "Intergas",
        "model": "Xtend"
    }

    xtreme_device_info = {
        "identifiers": {(DOMAIN, f"{entry_id}_xtreme")},
        "name": "Intergas Xtreme",
        "manufacturer": "Intergas",
        "model": "Xtreme"
    }

    return device_info, xtend_device_info, xtreme_device_info
