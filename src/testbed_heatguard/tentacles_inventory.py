from octoprobe.usb_tentacle.usb_constants import HwVersion
from octoprobe.util_baseclasses import TentaclesCollector

from testbed_heatguard.constants import TESTBED_NAME

from . import tentacle_specs

TENTACLES_INVENTORY = (
    TentaclesCollector(testbed_name=TESTBED_NAME)
    .add_testbed_instance(
        testbed_instance="ch_hans_1",
        tentacles=[
            (
                # HeatGuart v0.3
                "de6528b3cb68-3836",
                HwVersion.V06,
                "v1.0-micropython",
                tentacle_specs.MCU_HEADGUARD,
                True,
            ),
            (
                # HeatGuart v0.3
                "de6528b3cb64-6938",
                HwVersion.V06,
                "v1.0-zephyr",
                tentacle_specs.MCU_HEADGUARD,
                True,
            ),
            (
                # HeatGuart v0.3
                "de655035873b-7721",
                HwVersion.V07,
                "v1.0-micropython",
                tentacle_specs.MCU_HEADGUARD,
                True,
            ),
            (
                # Demo Teqable
                # HeatGuart v0.1
                "de6528b3cb4a-4b35",
                HwVersion.V06,
                "v1.0-micropython",
                tentacle_specs.MCU_HEADGUARD,
                True,
            ),
        ],
    )
    .add_testbed_instance(
        testbed_instance="ch_chriesibaum_1",
        tentacles=[
            (
                # HeatGuart v0.3
                "de65c8308f3f-7536",
                HwVersion.V09,
                "v1.0-micropython",
                tentacle_specs.MCU_HEADGUARD,
                True,
            ),
            (
                # HeatGuart v0.3
                "de65c8308f14-7336",
                HwVersion.V09,
                "v1.0-zephyr",
                tentacle_specs.MCU_HEADGUARD,
                True,
            ),
        ],
    )
    .add_testbed_instance(
        testbed_instance="de_eder_1",
        tentacles=[
            (
                # HeatGuart v0.3
                "de6550358761-1a21",
                HwVersion.V07,
                "v1.0-micropython",
                tentacle_specs.MCU_HEADGUARD,
                True,
            ),
        ],
    )
    .add_testbed_instance(
        testbed_instance="nl_jan_1",
        tentacles=[
            (
                # HeatGuart v0.3
                "de6550358721-4621",
                HwVersion.V07,
                "v1.0-micropython",
                tentacle_specs.MCU_HEADGUARD,
                True,
            ),
        ],
    )
).inventory
