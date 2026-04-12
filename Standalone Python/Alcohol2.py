"""
Python model 'Alcohol2.py'
Translated using PySD
"""

from pathlib import Path
import numpy as np
import xarray as xr

from pysd.py_backend.functions import if_then_else, step
from pysd.py_backend.statefuls import DelayFixed, Integ
from pysd.py_backend.data import TabData
from pysd import Component

__pysd_version__ = "3.14.3"

__data = {"scope": None, "time": lambda: 0}

_root = Path(__file__).parent


_subscript_dict = {"BCBehavior": ["BC", "NBC"], "Women": ["Non", "Preg"]}

component = Component()

#######################################################################
#                          CONTROL VARIABLES                          #
#######################################################################

_control_vars = {
    "initial_time": lambda: 2016,
    "final_time": lambda: 2019,
    "time_step": lambda: 0.0625,
    "saveper": lambda: 1,
}


def _init_outer_references(data):
    for key in data:
        __data[key] = data[key]


@component.add(name="Time")
def time():
    """
    Current time of the model.
    """
    return __data["time"]()


@component.add(
    name="FINAL TIME",
    units="Year",
    limits=(2019.0, 2030.0, 1.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def final_time():
    """
    The final time for the simulation.
    """
    return __data["time"].final_time()


@component.add(
    name="INITIAL TIME", units="Year", comp_type="Constant", comp_subtype="Normal"
)
def initial_time():
    """
    The initial time for the simulation.
    """
    return __data["time"].initial_time()


@component.add(
    name="SAVEPER",
    units="Year",
    limits=(0.0, np.nan),
    comp_type="Constant",
    comp_subtype="Normal",
)
def saveper():
    """
    The frequency with which output is stored.
    """
    return __data["time"].saveper()


@component.add(
    name="TIME STEP",
    units="Year",
    limits=(0.0, np.nan),
    comp_type="Constant",
    comp_subtype="Normal",
)
def time_step():
    """
    The time step for the simulation.
    """
    return __data["time"].time_step()


#######################################################################
#                           MODEL VARIABLES                           #
#######################################################################


@component.add(
    name="MN10 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn10_data"},
)
def mn10_data():
    return _data_mn10_data(time())


_data_mn10_data = TabData("MN10 Data", "mn10_data", {}, "raw")


@component.add(
    name="MN11 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn11_data"},
)
def mn11_data():
    return _data_mn11_data(time())


_data_mn11_data = TabData("MN11 Data", "mn11_data", {}, "raw")


@component.add(
    name="MN12 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn12_data"},
)
def mn12_data():
    return _data_mn12_data(time())


_data_mn12_data = TabData("MN12 Data", "mn12_data", {}, "raw")


@component.add(
    name="MN13 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn13_data"},
)
def mn13_data():
    return _data_mn13_data(time())


_data_mn13_data = TabData("MN13 Data", "mn13_data", {}, "raw")


@component.add(
    name="MN14 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn14_data"},
)
def mn14_data():
    return _data_mn14_data(time())


_data_mn14_data = TabData("MN14 Data", "mn14_data", {}, "raw")


@component.add(
    name="MN15 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn15_data"},
)
def mn15_data():
    return _data_mn15_data(time())


_data_mn15_data = TabData("MN15 Data", "mn15_data", {}, "raw")


@component.add(
    name="MN16 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn16_data"},
)
def mn16_data():
    return _data_mn16_data(time())


_data_mn16_data = TabData("MN16 Data", "mn16_data", {}, "raw")


@component.add(
    name="MN17 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn17_data"},
)
def mn17_data():
    return _data_mn17_data(time())


_data_mn17_data = TabData("MN17 Data", "mn17_data", {}, "raw")


@component.add(
    name="MN18 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn18_data"},
)
def mn18_data():
    return _data_mn18_data(time())


_data_mn18_data = TabData("MN18 Data", "mn18_data", {}, "raw")


@component.add(
    name="MN19 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn19_data"},
)
def mn19_data():
    return _data_mn19_data(time())


_data_mn19_data = TabData("MN19 Data", "mn19_data", {}, "raw")


@component.add(
    name="MN2 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn2_data"},
)
def mn2_data():
    return _data_mn2_data(time())


_data_mn2_data = TabData("MN2 Data", "mn2_data", {}, "raw")


@component.add(
    name="MN20 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn20_data"},
)
def mn20_data():
    return _data_mn20_data(time())


_data_mn20_data = TabData("MN20 Data", "mn20_data", {}, "raw")


@component.add(
    name="MN21 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn21_data"},
)
def mn21_data():
    return _data_mn21_data(time())


_data_mn21_data = TabData("MN21 Data", "mn21_data", {}, "raw")


@component.add(
    name="MN22 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn22_data"},
)
def mn22_data():
    return _data_mn22_data(time())


_data_mn22_data = TabData("MN22 Data", "mn22_data", {}, "raw")


@component.add(
    name="MN23 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn23_data"},
)
def mn23_data():
    return _data_mn23_data(time())


_data_mn23_data = TabData("MN23 Data", "mn23_data", {}, "raw")


@component.add(
    name="MN24 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn24_data"},
)
def mn24_data():
    return _data_mn24_data(time())


_data_mn24_data = TabData("MN24 Data", "mn24_data", {}, "raw")


@component.add(
    name="MN25 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn25_data"},
)
def mn25_data():
    return _data_mn25_data(time())


_data_mn25_data = TabData("MN25 Data", "mn25_data", {}, "raw")


@component.add(
    name="MN26 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn26_data"},
)
def mn26_data():
    return _data_mn26_data(time())


_data_mn26_data = TabData("MN26 Data", "mn26_data", {}, "raw")


@component.add(
    name="MN27 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn27_data"},
)
def mn27_data():
    return _data_mn27_data(time())


_data_mn27_data = TabData("MN27 Data", "mn27_data", {}, "raw")


@component.add(
    name="MN28 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn28_data"},
)
def mn28_data():
    return _data_mn28_data(time())


_data_mn28_data = TabData("MN28 Data", "mn28_data", {}, "raw")


@component.add(
    name="MN29 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn29_data"},
)
def mn29_data():
    return _data_mn29_data(time())


_data_mn29_data = TabData("MN29 Data", "mn29_data", {}, "raw")


@component.add(
    name="MN3 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn3_data"},
)
def mn3_data():
    return _data_mn3_data(time())


_data_mn3_data = TabData("MN3 Data", "mn3_data", {}, "raw")


@component.add(
    name="MN5 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn5_data"},
)
def mn5_data():
    return _data_mn5_data(time())


_data_mn5_data = TabData("MN5 Data", "mn5_data", {}, "raw")


@component.add(
    name="MN6 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn6_data"},
)
def mn6_data():
    return _data_mn6_data(time())


_data_mn6_data = TabData("MN6 Data", "mn6_data", {}, "raw")


@component.add(
    name="MN7 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn7_data"},
)
def mn7_data():
    return _data_mn7_data(time())


_data_mn7_data = TabData("MN7 Data", "mn7_data", {}, "raw")


@component.add(
    name="MN8 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn8_data"},
)
def mn8_data():
    return _data_mn8_data(time())


_data_mn8_data = TabData("MN8 Data", "mn8_data", {}, "raw")


@component.add(
    name="MN9 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn9_data"},
)
def mn9_data():
    return _data_mn9_data(time())


_data_mn9_data = TabData("MN9 Data", "mn9_data", {}, "raw")


@component.add(
    name="MN1 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn1_data"},
)
def mn1_data():
    return _data_mn1_data(time())


_data_mn1_data = TabData("MN1 Data", "mn1_data", {}, "raw")


@component.add(
    name="MN31 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn31_data"},
)
def mn31_data():
    return _data_mn31_data(time())


_data_mn31_data = TabData("MN31 Data", "mn31_data", {}, "raw")


@component.add(
    name="MN32 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn32_data"},
)
def mn32_data():
    return _data_mn32_data(time())


_data_mn32_data = TabData("MN32 Data", "mn32_data", {}, "raw")


@component.add(
    name="MN4 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn4_data"},
)
def mn4_data():
    return _data_mn4_data(time())


_data_mn4_data = TabData("MN4 Data", "mn4_data", {}, "raw")


@component.add(
    name="MN30 Data",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_mn30_data"},
)
def mn30_data():
    return _data_mn30_data(time())


_data_mn30_data = TabData("MN30 Data", "mn30_data", {}, "raw")


@component.add(
    name="NRD Preg to Sober NRD Preg with Delay",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={"_delayfixed_nrd_preg_to_sober_nrd_preg_with_delay": 1},
    other_deps={
        "_delayfixed_nrd_preg_to_sober_nrd_preg_with_delay": {
            "initial": {
                "nrd_preg_getting_pregnant_inflow": 1,
                "fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_with_delay": 1,
                "nrd_preg_time_spent_in_drinking_stock": 1,
            },
            "step": {
                "nrd_preg_getting_pregnant_inflow": 1,
                "fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_with_delay": 1,
                "nrd_preg_to_sober_nrd_preg_with_delay_initial_correction": 1,
                "time": 1,
            },
        }
    },
)
def nrd_preg_to_sober_nrd_preg_with_delay():
    return _delayfixed_nrd_preg_to_sober_nrd_preg_with_delay()


_delayfixed_nrd_preg_to_sober_nrd_preg_with_delay = DelayFixed(
    lambda: (
        nrd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        * fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_with_delay()
        + if_then_else(
            time() <= 2019,
            lambda: nrd_preg_to_sober_nrd_preg_with_delay_initial_correction(),
            lambda: xr.DataArray(
                0, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
            ),
        )
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: nrd_preg_time_spent_in_drinking_stock(),
    lambda: (
        nrd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        * fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_with_delay()
    ).expand_dims({"Women": ["Preg"]}, 0),
    time_step,
    "_delayfixed_nrd_preg_to_sober_nrd_preg_with_delay",
)


@component.add(
    name="NRD Preg to Sober NRD Preg Immediately",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={"_delayfixed_nrd_preg_to_sober_nrd_preg_immediately": 1},
    other_deps={
        "_delayfixed_nrd_preg_to_sober_nrd_preg_immediately": {
            "initial": {
                "nrd_preg_getting_pregnant_inflow": 1,
                "fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_immediately": 1,
            },
            "step": {
                "nrd_preg_getting_pregnant_inflow": 1,
                "fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_immediately": 1,
                "nrd_preg_to_sober_nrd_preg_immediately_initial_correction": 1,
                "time": 1,
            },
        }
    },
)
def nrd_preg_to_sober_nrd_preg_immediately():
    return _delayfixed_nrd_preg_to_sober_nrd_preg_immediately()


_delayfixed_nrd_preg_to_sober_nrd_preg_immediately = DelayFixed(
    lambda: (
        nrd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        * fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_immediately()
        + if_then_else(
            time() <= 2019,
            lambda: nrd_preg_to_sober_nrd_preg_immediately_initial_correction(),
            lambda: xr.DataArray(
                0, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
            ),
        )
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: 0,
    lambda: (
        nrd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        * fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_immediately()
    ).expand_dims({"Women": ["Preg"]}, 0),
    time_step,
    "_delayfixed_nrd_preg_to_sober_nrd_preg_immediately",
)


@component.add(
    name="NRD Preg to Sober NRD Preg with Delay Initial Correction",
    units="People/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def nrd_preg_to_sober_nrd_preg_with_delay_initial_correction():
    return xr.DataArray(
        [4.72352, 21.2746],
        {"BCBehavior": _subscript_dict["BCBehavior"]},
        ["BCBehavior"],
    )


@component.add(
    name="ND Non to NRD Non Uncertainty",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def nd_non_to_nrd_non_uncertainty():
    return xr.DataArray(
        0, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )


@component.add(
    name="ND Non to RD Non",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "nd": 1,
        "nd_to_rd_fractional_rate": 1,
        "nd_non_to_rd_non_uncertainty": 1,
    },
)
def nd_non_to_rd_non():
    return (
        nd().loc["Non", :].reset_coords(drop=True)
        * nd_to_rd_fractional_rate()
        * (1 + nd_non_to_rd_non_uncertainty())
    ).expand_dims({"Women": ["Non"]}, 0)


@component.add(
    name="ND Non to RD Non Uncertainty",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def nd_non_to_rd_non_uncertainty():
    return xr.DataArray(
        0, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )


@component.add(
    name="NRD Aging and Moving In Uncertainty",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def nrd_aging_and_moving_in_uncertainty():
    return xr.DataArray(
        0, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )


@component.add(
    name="ND Aging or Moving Out Uncertainty",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def nd_aging_or_moving_out_uncertainty():
    return xr.DataArray(
        [0.0, 0.5], {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )


@component.add(
    name="Sober NRD Aging or Moving Out Uncertainty",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_nrd_aging_or_moving_out_uncertainty():
    return xr.DataArray(
        [0.5, 0.331858], {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )


@component.add(
    name="ND Aging or Moving In Uncertainty",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def nd_aging_or_moving_in_uncertainty():
    return xr.DataArray(
        [0.306411, 1.0], {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )


@component.add(
    name="NRD Preg to Sober NRD Preg Immediately Initial Correction",
    units="People/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def nrd_preg_to_sober_nrd_preg_immediately_initial_correction():
    return xr.DataArray(
        0, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )


@component.add(
    name="AUD Non to NRD Non Inflow NBC to BC Fraction",
    units="Dmnl",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_non_to_nrd_non_inflow_nbc_to_bc_fraction_percent_change": 2,
        "time": 2,
        "switch_for_increasing_birth_control_use_while_reducing_drinking_policy": 1,
    },
)
def aud_non_to_nrd_non_inflow_nbc_to_bc_fraction():
    """
    STEP (0.5, 2020) - STEP (0.5, 2021)
    """
    return (
        step(
            __data["time"],
            aud_non_to_nrd_non_inflow_nbc_to_bc_fraction_percent_change(),
            2020,
        )
        - step(
            __data["time"],
            aud_non_to_nrd_non_inflow_nbc_to_bc_fraction_percent_change(),
            2021,
        )
    ) * switch_for_increasing_birth_control_use_while_reducing_drinking_policy()


@component.add(
    name="AUD Non to NRD Non Inflow NBC to BC Fraction Percent Change",
    units="Dmnl",
    limits=(0.0, 100.0, 5.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_non_to_nrd_non_inflow_nbc_to_bc_fraction_percent_change():
    return 0


@component.add(
    name="RD Non to NRD Non Inflow NBC to BC Fraction Percent Change",
    units="Dmnl",
    limits=(0.0, 100.0, 5.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_non_to_nrd_non_inflow_nbc_to_bc_fraction_percent_change():
    return 0


@component.add(
    name="RD Non to NRD Non Inflow NBC to BC Fraction",
    units="Dmnl",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd_non_to_nrd_non_inflow_nbc_to_bc_fraction_percent_change": 2,
        "time": 2,
        "switch_for_increasing_birth_control_use_while_reducing_drinking_policy": 1,
    },
)
def rd_non_to_nrd_non_inflow_nbc_to_bc_fraction():
    """
    STEP (0.5, 2020) - STEP (0.5, 2021)
    """
    return (
        step(
            __data["time"],
            rd_non_to_nrd_non_inflow_nbc_to_bc_fraction_percent_change(),
            2020,
        )
        - step(
            __data["time"],
            rd_non_to_nrd_non_inflow_nbc_to_bc_fraction_percent_change(),
            2021,
        )
    ) * switch_for_increasing_birth_control_use_while_reducing_drinking_policy()


@component.add(
    name="RD Non Getting Pregnant Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"rd": 1, "rd_pregnancy_fraction_data": 1},
)
def rd_non_getting_pregnant_outflow():
    return (
        rd().loc["Non", :].reset_coords(drop=True) * rd_pregnancy_fraction_data()
    ).expand_dims({"Women": ["Non"]}, 0)


@component.add(
    name="Sober AUD Non Getting Pregnant Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_aud": 2, "sober_aud_pregnancy_fraction_data": 2},
)
def sober_aud_non_getting_pregnant_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(sober_aud().loc["Non", "BC"]) * float(
        sober_aud_pregnancy_fraction_data().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(sober_aud().loc["Non", "NBC"]) * float(
        sober_aud_pregnancy_fraction_data().loc["NBC"]
    )
    return value


@component.add(
    name="AUD Non Getting Pregnant Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"aud": 2, "aud_pregnancy_fraction_data": 2},
)
def aud_non_getting_pregnant_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(aud().loc["Non", "BC"]) * float(
        aud_pregnancy_fraction_data().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(aud().loc["Non", "NBC"]) * float(
        aud_pregnancy_fraction_data().loc["NBC"]
    )
    return value


@component.add(
    name="Sober RD Non Getting Pregnant Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_rd": 1, "sober_rd_pregnancy_fraction_data": 1},
)
def sober_rd_non_getting_pregnant_outflow():
    return (
        sober_rd().loc["Non", :].reset_coords(drop=True)
        * sober_rd_pregnancy_fraction_data()
    ).expand_dims({"Women": ["Non"]}, 0)


@component.add(
    name="AUD Non to Sober AUD Non Inflow NBC to BC Fraction Percent Change",
    units="Dmnl",
    limits=(0.0, 100.0, 5.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_non_to_sober_aud_non_inflow_nbc_to_bc_fraction_percent_change():
    return 0


@component.add(
    name="RD Non to Sober RD Non Inflow NBC to BC Fraction Percent Change",
    units="Dmnl",
    limits=(0.0, 100.0, 5.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_non_to_sober_rd_non_inflow_nbc_to_bc_fraction_percent_change():
    return 0


@component.add(
    name="AUD Non to NRD Non Drinking Policy",
    units="1/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_non_to_nrd_non_drinking_policy_percent_change": 2,
        "time": 2,
        "switch_for_reducing_drinking_policy": 1,
    },
)
def aud_non_to_nrd_non_drinking_policy():
    """
    STEP (1, 2020) - STEP (1, 2021)
    """
    return (
        step(__data["time"], aud_non_to_nrd_non_drinking_policy_percent_change(), 2020)
        - step(
            __data["time"], aud_non_to_nrd_non_drinking_policy_percent_change(), 2021
        )
    ) * switch_for_reducing_drinking_policy()


@component.add(
    name="AUD Non to NRD Non Drinking Policy Percent Change",
    units="1/Year",
    limits=(0.0, 100.0, 5.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_non_to_nrd_non_drinking_policy_percent_change():
    return 0


@component.add(
    name="AUD Increasing Birth Control Policy",
    units="1/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_increasing_birth_control_policy_percent_change": 2,
        "time": 2,
        "switch_for_increasing_birth_control_use_policy": 1,
    },
)
def aud_increasing_birth_control_policy():
    """
    STEP ( 1, 2020) - STEP( 1 , 2021 )
    """
    return (
        step(__data["time"], aud_increasing_birth_control_policy_percent_change(), 2020)
        - step(
            __data["time"], aud_increasing_birth_control_policy_percent_change(), 2021
        )
    ) * switch_for_increasing_birth_control_use_policy()


@component.add(
    name="AUD Increasing Birth Control Policy Percent Change",
    units="1/Year",
    limits=(0.0, 100.0, 5.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_increasing_birth_control_policy_percent_change():
    return 0


@component.add(
    name="RD Increasing Birth Control Policy",
    units="1/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd_increasing_birth_control_policy_percent_change": 2,
        "time": 2,
        "switch_for_increasing_birth_control_use_policy": 1,
    },
)
def rd_increasing_birth_control_policy():
    """
    STEP ( 1, 2020) - STEP( 1 , 2021 )
    """
    return (
        step(__data["time"], rd_increasing_birth_control_policy_percent_change(), 2020)
        - step(
            __data["time"], rd_increasing_birth_control_policy_percent_change(), 2021
        )
    ) * switch_for_increasing_birth_control_use_policy()


@component.add(
    name="RD Increasing Birth Control Policy Percent Change",
    units="1/Year",
    limits=(0.0, 100.0, 5.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_increasing_birth_control_policy_percent_change():
    return 0


@component.add(
    name="RD Non to Sober RD Non Inflow NBC to BC Fraction",
    units="Dmnl",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd_non_to_sober_rd_non_inflow_nbc_to_bc_fraction_percent_change": 2,
        "time": 2,
        "switch_for_increasing_birth_control_use_while_reducing_drinking_policy": 1,
    },
)
def rd_non_to_sober_rd_non_inflow_nbc_to_bc_fraction():
    """
    STEP (0.5, 2020) - STEP (0.5, 2021)
    """
    return (
        step(
            __data["time"],
            rd_non_to_sober_rd_non_inflow_nbc_to_bc_fraction_percent_change(),
            2020,
        )
        - step(
            __data["time"],
            rd_non_to_sober_rd_non_inflow_nbc_to_bc_fraction_percent_change(),
            2021,
        )
    ) * switch_for_increasing_birth_control_use_while_reducing_drinking_policy()


@component.add(
    name="AUD Non to Sober AUD Non Inflow NBC to BC Fraction",
    units="Dmnl",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_non_to_sober_aud_non_inflow_nbc_to_bc_fraction_percent_change": 2,
        "time": 2,
        "switch_for_increasing_birth_control_use_while_reducing_drinking_policy": 1,
    },
)
def aud_non_to_sober_aud_non_inflow_nbc_to_bc_fraction():
    """
    STEP (0.5, 2020) - STEP (0.5, 2021)
    """
    return (
        step(
            __data["time"],
            aud_non_to_sober_aud_non_inflow_nbc_to_bc_fraction_percent_change(),
            2020,
        )
        - step(
            __data["time"],
            aud_non_to_sober_aud_non_inflow_nbc_to_bc_fraction_percent_change(),
            2021,
        )
    ) * switch_for_increasing_birth_control_use_while_reducing_drinking_policy()


@component.add(
    name="RD to NRD Drinking Policy Percent Change",
    units="1/Year",
    limits=(0.0, 100.0, 5.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_to_nrd_drinking_policy_percent_change():
    return 0


@component.add(
    name="AUD to Sober AUD Drinking Policy",
    units="1/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_to_sober_aud_drinking_policy_percent_change": 2,
        "time": 2,
        "switch_for_reducing_drinking_policy": 1,
    },
)
def aud_to_sober_aud_drinking_policy():
    """
    (STEP (AUD to Sober AUD Drinking Policy Percent Change/100, 2020) - STEP (AUD to Sober AUD Drinking Policy Percent Change /100, 2021))*Switch for Reducing Drinking Policy
    """
    return (
        step(__data["time"], aud_to_sober_aud_drinking_policy_percent_change(), 2020)
        - step(__data["time"], aud_to_sober_aud_drinking_policy_percent_change(), 2021)
    ) * switch_for_reducing_drinking_policy()


@component.add(
    name="AUD to Sober AUD Drinking Policy Percent Change",
    units="1/Year",
    limits=(0.0, 100.0, 5.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_to_sober_aud_drinking_policy_percent_change():
    return 0


@component.add(
    name="RD to NRD Drinking Policy",
    units="1/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd_to_nrd_drinking_policy_percent_change": 2,
        "time": 2,
        "switch_for_reducing_drinking_policy": 1,
    },
)
def rd_to_nrd_drinking_policy():
    """
    STEP (1, 2020) - STEP (1, 2021)
    """
    return (
        step(__data["time"], rd_to_nrd_drinking_policy_percent_change(), 2020)
        - step(__data["time"], rd_to_nrd_drinking_policy_percent_change(), 2021)
    ) * switch_for_reducing_drinking_policy()


@component.add(
    name="RD to Sober RD Drinking Policy",
    units="1/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd_to_sober_rd_drinking_policy_percent_change": 2,
        "time": 2,
        "switch_for_reducing_drinking_policy": 1,
    },
)
def rd_to_sober_rd_drinking_policy():
    """
    STEP (1, 2020) - STEP (1, 2021)
    """
    return (
        step(__data["time"], rd_to_sober_rd_drinking_policy_percent_change(), 2020)
        - step(__data["time"], rd_to_sober_rd_drinking_policy_percent_change(), 2021)
    ) * switch_for_reducing_drinking_policy()


@component.add(
    name="RD to Sober RD Drinking Policy Percent Change",
    units="1/Year",
    limits=(0.0, 100.0, 5.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_to_sober_rd_drinking_policy_percent_change():
    return 0


@component.add(
    name="RD Non to NRD Non Fraction Policy",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"rd_non_to_nrd_non_fraction": 1, "rd_to_nrd_drinking_policy": 1},
)
def rd_non_to_nrd_non_fraction_policy():
    return xr.DataArray(
        float(rd_non_to_nrd_non_fraction().loc["NBC"]) + rd_to_nrd_drinking_policy(),
        {"BCBehavior": _subscript_dict["BCBehavior"]},
        ["BCBehavior"],
    )


@component.add(
    name="Switch for Reducing Drinking Policy",
    units="Dmnl",
    limits=(0.0, 1.0, 1.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def switch_for_reducing_drinking_policy():
    return 1


@component.add(
    name="Switch for Increasing Birth Control Use Policy",
    units="Dmnl",
    limits=(0.0, 1.0, 1.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def switch_for_increasing_birth_control_use_policy():
    return 1


@component.add(
    name="Switch for Increasing Birth Control Use while Reducing Drinking Policy",
    units="Dmnl",
    limits=(0.0, 1.0, 1.0),
    comp_type="Constant",
    comp_subtype="Normal",
)
def switch_for_increasing_birth_control_use_while_reducing_drinking_policy():
    return 1


@component.add(
    name="RD Non to NRD Non Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd": 2,
        "rd_non_to_nrd_non_fraction": 2,
        "rd_to_nrd_drinking_policy": 1,
    },
)
def rd_non_to_nrd_non_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(rd().loc["Non", "BC"]) * float(
        rd_non_to_nrd_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(rd().loc["Non", "NBC"]) * (
        float(rd_non_to_nrd_non_fraction().loc["NBC"]) + rd_to_nrd_drinking_policy()
    )
    return value


@component.add(
    name="AUD Non to NRD Non Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud": 2,
        "aud_non_to_nrd_non_fraction": 2,
        "aud_non_to_nrd_non_drinking_policy": 1,
    },
)
def aud_non_to_nrd_non_outflow():
    """
    AUD[Non,NBC]*AUD Non to NRD Non Fraction[NBC] * ( 1 + AUD Non to NRD Non Drinking Policy )
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(aud().loc["Non", "BC"]) * float(
        aud_non_to_nrd_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(aud().loc["Non", "NBC"]) * (
        float(aud_non_to_nrd_non_fraction().loc["NBC"])
        + aud_non_to_nrd_non_drinking_policy()
    )
    return value


@component.add(
    name="AUD Non to NRD Non Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_non_to_nrd_non_outflow": 3,
        "aud_non_to_nrd_non_inflow_nbc_to_bc_fraction": 2,
    },
)
def aud_non_to_nrd_non_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(aud_non_to_nrd_non_outflow().loc["Non", "BC"])
        + float(aud_non_to_nrd_non_outflow().loc["Non", "NBC"])
        * aud_non_to_nrd_non_inflow_nbc_to_bc_fraction()
    )
    value.loc[["Non"], ["NBC"]] = float(
        aud_non_to_nrd_non_outflow().loc["Non", "NBC"]
    ) * (1 - aud_non_to_nrd_non_inflow_nbc_to_bc_fraction())
    return value


@component.add(
    name="AUD Non to AUD Non Fraction Policy",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_non_to_nrd_non_fraction": 1,
        "aud_non_to_nrd_non_drinking_policy": 1,
    },
)
def aud_non_to_aud_non_fraction_policy():
    return xr.DataArray(
        float(aud_non_to_nrd_non_fraction().loc["NBC"])
        + aud_non_to_nrd_non_drinking_policy(),
        {"BCBehavior": _subscript_dict["BCBehavior"]},
        ["BCBehavior"],
    )


@component.add(
    name="RD Non to NRD Non Total",
    units="People/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"rd_non_to_nrd_non_outflow": 2},
)
def rd_non_to_nrd_non_total():
    return float(rd_non_to_nrd_non_outflow().loc["Non", "BC"]) + float(
        rd_non_to_nrd_non_outflow().loc["Non", "NBC"]
    )


@component.add(
    name="RD Non to NRD Non Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd_non_to_nrd_non_outflow": 3,
        "rd_non_to_nrd_non_inflow_nbc_to_bc_fraction": 2,
    },
)
def rd_non_to_nrd_non_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(rd_non_to_nrd_non_outflow().loc["Non", "BC"])
        + float(rd_non_to_nrd_non_outflow().loc["Non", "NBC"])
        * rd_non_to_nrd_non_inflow_nbc_to_bc_fraction()
    )
    value.loc[["Non"], ["NBC"]] = float(
        rd_non_to_nrd_non_outflow().loc["Non", "NBC"]
    ) * (1 - rd_non_to_nrd_non_inflow_nbc_to_bc_fraction())
    return value


@component.add(
    name="AUD Non to Sober AUD Non Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_non_to_sober_aud_non_outflow": 3,
        "aud_non_to_sober_aud_non_inflow_nbc_to_bc_fraction": 2,
    },
)
def aud_non_to_sober_aud_non_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(aud_non_to_sober_aud_non_outflow().loc["Non", "BC"])
        + float(aud_non_to_sober_aud_non_outflow().loc["Non", "NBC"])
        * aud_non_to_sober_aud_non_inflow_nbc_to_bc_fraction()
    )
    value.loc[["Non"], ["NBC"]] = float(
        aud_non_to_sober_aud_non_outflow().loc["Non", "NBC"]
    ) * (1 - aud_non_to_sober_aud_non_inflow_nbc_to_bc_fraction())
    return value


@component.add(
    name="RD Non to Sober RD Non Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd_non_to_sober_rd_non_outflow": 3,
        "rd_non_to_sober_rd_non_inflow_nbc_to_bc_fraction": 2,
    },
)
def rd_non_to_sober_rd_non_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(rd_non_to_sober_rd_non_outflow().loc["Non", "BC"])
        + float(rd_non_to_sober_rd_non_outflow().loc["Non", "NBC"])
        * rd_non_to_sober_rd_non_inflow_nbc_to_bc_fraction()
    )
    value.loc[["Non"], ["NBC"]] = float(
        rd_non_to_sober_rd_non_outflow().loc["Non", "NBC"]
    ) * (1 - rd_non_to_sober_rd_non_inflow_nbc_to_bc_fraction())
    return value


@component.add(
    name="Sober AUD Non to RD Non Total",
    units="People/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_aud_non_to_rd_non": 2},
)
def sober_aud_non_to_rd_non_total():
    return float(sober_aud_non_to_rd_non().loc["Non", "BC"]) + float(
        sober_aud_non_to_rd_non().loc["Non", "NBC"]
    )


@component.add(
    name="RD Non after Giving Birth Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd_preg_giving_birth_outflow": 3,
        "rd_miscarriage": 2,
        "rd_nbc_to_bc_fraction_after_giving_birth": 2,
    },
)
def rd_non_after_giving_birth_inflow():
    """
    RD Preg Giving Birth Outflow[Preg,BC] + RD Miscarriage[Preg,BC] + RD Preg Giving Birth Outflow[Preg,NBC] * RD NBC to BC Fraction after Giving Birth * ( 1+ POLICY TEST RD )
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(rd_preg_giving_birth_outflow().loc["Preg", "BC"])
        + float(rd_miscarriage().loc["Preg", "BC"])
        + float(rd_preg_giving_birth_outflow().loc["Preg", "NBC"])
        * rd_nbc_to_bc_fraction_after_giving_birth()
    )
    value.loc[["Non"], ["NBC"]] = float(
        rd_preg_giving_birth_outflow().loc["Preg", "NBC"]
    ) * (1 - rd_nbc_to_bc_fraction_after_giving_birth()) + float(
        rd_miscarriage().loc["Preg", "NBC"]
    )
    return value


@component.add(
    name="AUD NBC to BC Fraction Policy",
    units="1/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"aud_nbc_to_bc_fraction": 1, "aud_increasing_birth_control_policy": 1},
)
def aud_nbc_to_bc_fraction_policy():
    return aud_nbc_to_bc_fraction() + aud_increasing_birth_control_policy()


@component.add(
    name="Sober RD Non to RD Non Total",
    units="People/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_rd_non_to_rd_non": 2},
)
def sober_rd_non_to_rd_non_total():
    return float(sober_rd_non_to_rd_non().loc["Non", "BC"]) + float(
        sober_rd_non_to_rd_non().loc["Non", "NBC"]
    )


@component.add(
    name="RD NBC to BC Fraction Policy",
    units="1/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"rd_nbc_to_bc_fraction": 1, "rd_increasing_birth_control_policy": 1},
)
def rd_nbc_to_bc_fraction_policy():
    return rd_nbc_to_bc_fraction() + rd_increasing_birth_control_policy()


@component.add(
    name="AUD Non Birth Control Use Behavior Change Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud": 2,
        "aud_bc_to_nbc_fraction": 1,
        "aud_increasing_birth_control_policy": 1,
        "aud_nbc_to_bc_fraction": 1,
    },
)
def aud_non_birth_control_use_behavior_change_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(aud().loc["Non", "BC"]) * aud_bc_to_nbc_fraction()
    )
    value.loc[["Non"], ["NBC"]] = float(aud().loc["Non", "NBC"]) * (
        aud_nbc_to_bc_fraction() + aud_increasing_birth_control_policy()
    )
    return value


@component.add(
    name="RD Non Birth Control Use Behavior Change Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd": 2,
        "rd_bc_to_nbc_fraction": 1,
        "rd_increasing_birth_control_policy": 1,
        "rd_nbc_to_bc_fraction": 1,
    },
)
def rd_non_birth_control_use_behavior_change_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(rd().loc["Non", "BC"]) * rd_bc_to_nbc_fraction()
    value.loc[["Non"], ["NBC"]] = float(rd().loc["Non", "NBC"]) * (
        rd_nbc_to_bc_fraction() + rd_increasing_birth_control_policy()
    )
    return value


@component.add(
    name="Sober RD Non to RD Non",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_rd": 2, "sober_rd_non_to_rd_non_fraction": 2},
)
def sober_rd_non_to_rd_non():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(sober_rd().loc["Non", "BC"]) * float(
        sober_rd_non_to_rd_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(sober_rd().loc["Non", "NBC"]) * float(
        sober_rd_non_to_rd_non_fraction().loc["NBC"]
    )
    return value


@component.add(
    name="Sober AUD Non to RD Non",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_aud": 2, "sober_aud_non_to_rd_non_fraction": 2},
)
def sober_aud_non_to_rd_non():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(sober_aud().loc["Non", "BC"]) * float(
        sober_aud_non_to_rd_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(sober_aud().loc["Non", "NBC"]) * float(
        sober_aud_non_to_rd_non_fraction().loc["NBC"]
    )
    return value


@component.add(
    name="RD Non to Sober RD Non Fraction Policy",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd_non_to_sober_rd_non_fraction": 1,
        "rd_to_sober_rd_drinking_policy": 1,
    },
)
def rd_non_to_sober_rd_non_fraction_policy():
    return xr.DataArray(
        float(rd_non_to_sober_rd_non_fraction().loc["NBC"])
        + rd_to_sober_rd_drinking_policy(),
        {"BCBehavior": _subscript_dict["BCBehavior"]},
        ["BCBehavior"],
    )


@component.add(
    name="RD Non to Sober RD Non Total",
    units="People/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"rd_non_to_sober_rd_non_outflow": 2},
)
def rd_non_to_sober_rd_non_total():
    return float(rd_non_to_sober_rd_non_outflow().loc["Non", "BC"]) + float(
        rd_non_to_sober_rd_non_outflow().loc["Non", "NBC"]
    )


@component.add(
    name="AUD Non to Sober AUD Non Total",
    units="People/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"aud_non_to_sober_aud_non_outflow": 2},
)
def aud_non_to_sober_aud_non_total():
    return float(aud_non_to_sober_aud_non_outflow().loc["Non", "BC"]) + float(
        aud_non_to_sober_aud_non_outflow().loc["Non", "NBC"]
    )


@component.add(
    name="RD Non to Sober RD Non Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd": 2,
        "rd_non_to_sober_rd_non_fraction": 2,
        "rd_to_sober_rd_drinking_policy": 1,
    },
)
def rd_non_to_sober_rd_non_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(rd().loc["Non", "BC"]) * float(
        rd_non_to_sober_rd_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(rd().loc["Non", "NBC"]) * (
        float(rd_non_to_sober_rd_non_fraction().loc["NBC"])
        + rd_to_sober_rd_drinking_policy()
    )
    return value


@component.add(
    name="AUD Non to Sober AUD Non Fraction Policy",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_non_to_sober_aud_non_fraction": 1,
        "aud_to_sober_aud_drinking_policy": 1,
    },
)
def aud_non_to_sober_aud_non_fraction_policy():
    return xr.DataArray(
        float(aud_non_to_sober_aud_non_fraction().loc["NBC"])
        + aud_to_sober_aud_drinking_policy(),
        {"BCBehavior": _subscript_dict["BCBehavior"]},
        ["BCBehavior"],
    )


@component.add(
    name="AUD Aging Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_aud_aging_out_proportion"},
)
def aud_aging_out_proportion():
    return _data_aud_aging_out_proportion(time())


_data_aud_aging_out_proportion = TabData(
    "AUD Aging Out Proportion",
    "aud_aging_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="AUD BC to NBC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_bc_to_nbc_fraction():
    return 0.090409


@component.add(
    name="AUD Death Rate",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_aud_death_rate"},
)
def aud_death_rate():
    return _data_aud_death_rate(time())


_data_aud_death_rate = TabData(
    "AUD Death Rate",
    "aud_death_rate",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="AUD Giving Birth Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_aud_giving_birth_fraction_data"},
)
def aud_giving_birth_fraction_data():
    return _data_aud_giving_birth_fraction_data(time())


_data_aud_giving_birth_fraction_data = TabData(
    "AUD Giving Birth Fraction Data",
    "aud_giving_birth_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="AUD Miscarriage Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_aud_miscarriage_fraction_data"},
)
def aud_miscarriage_fraction_data():
    return _data_aud_miscarriage_fraction_data(time())


_data_aud_miscarriage_fraction_data = TabData(
    "AUD Miscarriage Fraction Data",
    "aud_miscarriage_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="AUD Moving In Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_aud_moving_in_proportion"},
)
def aud_moving_in_proportion():
    return _data_aud_moving_in_proportion(time())


_data_aud_moving_in_proportion = TabData(
    "AUD Moving In Proportion",
    "aud_moving_in_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="AUD Moving Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_aud_moving_out_proportion"},
)
def aud_moving_out_proportion():
    return _data_aud_moving_out_proportion(time())


_data_aud_moving_out_proportion = TabData(
    "AUD Moving Out Proportion",
    "aud_moving_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="AUD NBC to BC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_nbc_to_bc_fraction():
    return 0.05


@component.add(
    name="AUD NBC to BC Fraction after Giving Birth",
    units="Dmnl",
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_nbc_to_bc_fraction_after_giving_birth():
    """
    IF THEN ELSE ( Time < 2019, 0.8, 0.9)
    """
    return 0.85


@component.add(
    name="AUD Non after Giving Birth after Treatment Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"aud_preg_giving_birth_after_treatment_outflow": 2},
)
def aud_non_after_giving_birth_after_treatment_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(
        aud_preg_giving_birth_after_treatment_outflow().loc["Preg", "BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(
        aud_preg_giving_birth_after_treatment_outflow().loc["Preg", "NBC"]
    )
    return value


@component.add(
    name="AUD Non after Giving Birth Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_preg_giving_birth_outflow": 3,
        "aud_miscarriage": 2,
        "aud_nbc_to_bc_fraction_after_giving_birth": 2,
    },
)
def aud_non_after_giving_birth_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(aud_preg_giving_birth_outflow().loc["Preg", "BC"])
        + float(aud_miscarriage().loc["Preg", "BC"])
        + float(aud_preg_giving_birth_outflow().loc["Preg", "NBC"])
        * aud_nbc_to_bc_fraction_after_giving_birth()
    )
    value.loc[["Non"], ["NBC"]] = float(
        aud_preg_giving_birth_outflow().loc["Preg", "NBC"]
    ) * (1 - aud_nbc_to_bc_fraction_after_giving_birth()) + float(
        aud_miscarriage().loc["Preg", "NBC"]
    )
    return value


@component.add(
    name="AUD Non Birth Control Use Behavior Change Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"aud_non_birth_control_use_behavior_change_outflow": 2},
)
def aud_non_birth_control_use_behavior_change_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(
        aud_non_birth_control_use_behavior_change_outflow().loc["Non", "NBC"]
    )
    value.loc[["Non"], ["NBC"]] = float(
        aud_non_birth_control_use_behavior_change_outflow().loc["Non", "BC"]
    )
    return value


@component.add(
    name="AUD Non Fraction Returning to Drinking After Birth",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_non_fraction_returning_to_drinking_after_birth():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.606619
    value.loc[["NBC"]] = 0.669151
    return value


@component.add(
    name="AUD Non Time Spent Sober After Giving Birth",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_non_time_spent_sober_after_giving_birth():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.75
    value.loc[["NBC"]] = 0.75
    return value


@component.add(
    name="AUD Non to AUD Tx Non Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud": 1,
        "aud_non_to_aud_tx_non_fraction": 1,
        "aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow": 1,
    },
)
def aud_non_to_aud_tx_non_inflow():
    return (
        aud().loc["Non", :].reset_coords(drop=True) * aud_non_to_aud_tx_non_fraction()
        + aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
    ).expand_dims({"Women": ["Non"]}, 0)


@component.add(
    name="AUD Preg Getting Pregnant Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"aud_non_getting_pregnant_outflow": 2},
)
def aud_preg_getting_pregnant_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = float(
        aud_non_getting_pregnant_outflow().loc["Non", "BC"]
    )
    value.loc[["Preg"], ["NBC"]] = float(
        aud_non_getting_pregnant_outflow().loc["Non", "NBC"]
    )
    return value


@component.add(
    name="AUD Preg Giving Birth after Treatment Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_aud_preg_giving_birth_after_treatment_outflow": 1,
        "_delayfixed_aud_preg_giving_birth_after_treatment_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_aud_preg_giving_birth_after_treatment_outflow": {
            "initial": {
                "aud_tx_preg_to_aud_preg": 1,
                "aud_tx_preg_time_to_give_birth_after_leaving_treatment": 1,
            },
            "step": {"aud_tx_preg_to_aud_preg": 1},
        },
        "_delayfixed_aud_preg_giving_birth_after_treatment_outflow_1": {
            "initial": {
                "aud_tx_preg_to_aud_preg": 1,
                "aud_tx_preg_time_to_give_birth_after_leaving_treatment": 1,
            },
            "step": {"aud_tx_preg_to_aud_preg": 1},
        },
    },
)
def aud_preg_giving_birth_after_treatment_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_aud_preg_giving_birth_after_treatment_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_aud_preg_giving_birth_after_treatment_outflow_1().values
    )
    return value


_delayfixed_aud_preg_giving_birth_after_treatment_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(aud_tx_preg_to_aud_preg().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(aud_tx_preg_time_to_give_birth_after_leaving_treatment().loc["BC"]),
    lambda: xr.DataArray(
        float(aud_tx_preg_to_aud_preg().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_preg_giving_birth_after_treatment_outflow",
)

_delayfixed_aud_preg_giving_birth_after_treatment_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_tx_preg_to_aud_preg().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(aud_tx_preg_time_to_give_birth_after_leaving_treatment().loc["NBC"]),
    lambda: xr.DataArray(
        float(aud_tx_preg_to_aud_preg().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_preg_giving_birth_after_treatment_outflow_1",
)


@component.add(
    name="AUD Preg Giving Birth Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_aud_preg_giving_birth_outflow": 1,
        "_delayfixed_aud_preg_giving_birth_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_aud_preg_giving_birth_outflow": {
            "initial": {
                "aud_preg_getting_pregnant_inflow": 1,
                "aud_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "aud_preg_getting_pregnant_inflow": 1,
                "aud_giving_birth_fraction_data": 1,
            },
        },
        "_delayfixed_aud_preg_giving_birth_outflow_1": {
            "initial": {
                "aud_preg_getting_pregnant_inflow": 1,
                "aud_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "aud_preg_getting_pregnant_inflow": 1,
                "aud_giving_birth_fraction_data": 1,
            },
        },
    },
)
def aud_preg_giving_birth_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = _delayfixed_aud_preg_giving_birth_outflow().values
    value.loc[["Preg"], ["NBC"]] = _delayfixed_aud_preg_giving_birth_outflow_1().values
    return value


_delayfixed_aud_preg_giving_birth_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(aud_giving_birth_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(aud_giving_birth_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_preg_giving_birth_outflow",
)

_delayfixed_aud_preg_giving_birth_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(aud_giving_birth_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(aud_giving_birth_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_preg_giving_birth_outflow_1",
)


@component.add(
    name="AUD Preg Time Spent in Drinking Stock before Transitioning to Sober Stock",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock",
    },
)
def aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock():
    return (
        _data_aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock(
            time()
        )
    )


_data_aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock = (
    TabData(
        "AUD Preg Time Spent in Drinking Stock before Transitioning to Sober Stock",
        "aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock",
        {"BCBehavior": _subscript_dict["BCBehavior"]},
        "interpolate",
    )
)


@component.add(
    name="AUD Preg Time Spent in Drinking Stock before Transitioning to Treatment Stock",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_aud_preg_time_spent_in_drinking_stock_before_transitioning_to_treatment_stock",
    },
)
def aud_preg_time_spent_in_drinking_stock_before_transitioning_to_treatment_stock():
    return _data_aud_preg_time_spent_in_drinking_stock_before_transitioning_to_treatment_stock(
        time()
    )


_data_aud_preg_time_spent_in_drinking_stock_before_transitioning_to_treatment_stock = (
    TabData(
        "AUD Preg Time Spent in Drinking Stock before Transitioning to Treatment Stock",
        "aud_preg_time_spent_in_drinking_stock_before_transitioning_to_treatment_stock",
        {"BCBehavior": _subscript_dict["BCBehavior"]},
        "interpolate",
    )
)


@component.add(
    name="AUD Preg to AUD Tx Preg Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"aud_preg_to_aud_tx_preg_outflow": 2},
)
def aud_preg_to_aud_tx_preg_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = float(
        aud_preg_to_aud_tx_preg_outflow().loc["Preg", "BC"]
    )
    value.loc[["Preg"], ["NBC"]] = float(
        aud_preg_to_aud_tx_preg_outflow().loc["Preg", "NBC"]
    )
    return value


@component.add(
    name="AUD Preg to AUD Tx Preg Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_aud_preg_to_aud_tx_preg_outflow": 1,
        "_delayfixed_aud_preg_to_aud_tx_preg_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_aud_preg_to_aud_tx_preg_outflow": {
            "initial": {
                "aud_preg_getting_pregnant_inflow": 1,
                "fraction_of_aud_pregnant_transitioning_to_aud_tx_pregnant_with_delay": 1,
                "aud_preg_time_spent_in_drinking_stock_before_transitioning_to_treatment_stock": 1,
            },
            "step": {
                "aud_preg_getting_pregnant_inflow": 1,
                "fraction_of_aud_pregnant_transitioning_to_aud_tx_pregnant_with_delay": 1,
            },
        },
        "_delayfixed_aud_preg_to_aud_tx_preg_outflow_1": {
            "initial": {
                "aud_preg_getting_pregnant_inflow": 1,
                "fraction_of_aud_pregnant_transitioning_to_aud_tx_pregnant_with_delay": 1,
                "aud_preg_time_spent_in_drinking_stock_before_transitioning_to_treatment_stock": 1,
            },
            "step": {
                "aud_preg_getting_pregnant_inflow": 1,
                "fraction_of_aud_pregnant_transitioning_to_aud_tx_pregnant_with_delay": 1,
            },
        },
    },
)
def aud_preg_to_aud_tx_preg_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = _delayfixed_aud_preg_to_aud_tx_preg_outflow().values
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_aud_preg_to_aud_tx_preg_outflow_1().values
    )
    return value


_delayfixed_aud_preg_to_aud_tx_preg_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(
            fraction_of_aud_pregnant_transitioning_to_aud_tx_pregnant_with_delay().loc[
                "BC"
            ]
        ),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_preg_time_spent_in_drinking_stock_before_transitioning_to_treatment_stock().loc[
            "BC"
        ]
    ),
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(
            fraction_of_aud_pregnant_transitioning_to_aud_tx_pregnant_with_delay().loc[
                "BC"
            ]
        ),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_preg_to_aud_tx_preg_outflow",
)

_delayfixed_aud_preg_to_aud_tx_preg_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(
            fraction_of_aud_pregnant_transitioning_to_aud_tx_pregnant_with_delay().loc[
                "NBC"
            ]
        ),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_preg_time_spent_in_drinking_stock_before_transitioning_to_treatment_stock().loc[
            "NBC"
        ]
    ),
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(
            fraction_of_aud_pregnant_transitioning_to_aud_tx_pregnant_with_delay().loc[
                "NBC"
            ]
        ),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_preg_to_aud_tx_preg_outflow_1",
)


@component.add(
    name="AUD Preg to Sober AUD Preg Immediately",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_aud_preg_to_sober_aud_preg_immediately": 1,
        "_delayfixed_aud_preg_to_sober_aud_preg_immediately_1": 1,
    },
    other_deps={
        "_delayfixed_aud_preg_to_sober_aud_preg_immediately": {
            "initial": {
                "aud_preg_getting_pregnant_inflow": 1,
                "fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately": 1,
            },
            "step": {
                "aud_preg_getting_pregnant_inflow": 1,
                "fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately": 1,
            },
        },
        "_delayfixed_aud_preg_to_sober_aud_preg_immediately_1": {
            "initial": {
                "aud_preg_getting_pregnant_inflow": 1,
                "fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately": 1,
            },
            "step": {
                "aud_preg_getting_pregnant_inflow": 1,
                "fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately": 1,
            },
        },
    },
)
def aud_preg_to_sober_aud_preg_immediately():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_aud_preg_to_sober_aud_preg_immediately().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_aud_preg_to_sober_aud_preg_immediately_1().values
    )
    return value


_delayfixed_aud_preg_to_sober_aud_preg_immediately = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(
            fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately().loc["BC"]
        ),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: 0,
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(
            fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately().loc["BC"]
        ),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_preg_to_sober_aud_preg_immediately",
)

_delayfixed_aud_preg_to_sober_aud_preg_immediately_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(
            fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately().loc[
                "NBC"
            ]
        ),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: 0,
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(
            fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately().loc[
                "NBC"
            ]
        ),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_preg_to_sober_aud_preg_immediately_1",
)


@component.add(
    name="AUD Preg to Sober AUD Preg with Delay",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_aud_preg_to_sober_aud_preg_with_delay": 1,
        "_delayfixed_aud_preg_to_sober_aud_preg_with_delay_1": 1,
    },
    other_deps={
        "_delayfixed_aud_preg_to_sober_aud_preg_with_delay": {
            "initial": {
                "aud_preg_getting_pregnant_inflow": 1,
                "fraction_of_aud_pregnant_transitioning_to_sober_with_delay": 1,
                "aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock": 1,
            },
            "step": {
                "aud_preg_getting_pregnant_inflow": 1,
                "fraction_of_aud_pregnant_transitioning_to_sober_with_delay": 1,
            },
        },
        "_delayfixed_aud_preg_to_sober_aud_preg_with_delay_1": {
            "initial": {
                "aud_preg_getting_pregnant_inflow": 1,
                "fraction_of_aud_pregnant_transitioning_to_sober_with_delay": 1,
                "aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock": 1,
            },
            "step": {
                "aud_preg_getting_pregnant_inflow": 1,
                "fraction_of_aud_pregnant_transitioning_to_sober_with_delay": 1,
            },
        },
    },
)
def aud_preg_to_sober_aud_preg_with_delay():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_aud_preg_to_sober_aud_preg_with_delay().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_aud_preg_to_sober_aud_preg_with_delay_1().values
    )
    return value


_delayfixed_aud_preg_to_sober_aud_preg_with_delay = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(fraction_of_aud_pregnant_transitioning_to_sober_with_delay().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock().loc[
            "BC"
        ]
    ),
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(fraction_of_aud_pregnant_transitioning_to_sober_with_delay().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_preg_to_sober_aud_preg_with_delay",
)

_delayfixed_aud_preg_to_sober_aud_preg_with_delay_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(
            fraction_of_aud_pregnant_transitioning_to_sober_with_delay().loc["NBC"]
        ),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock().loc[
            "NBC"
        ]
    ),
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(
            fraction_of_aud_pregnant_transitioning_to_sober_with_delay().loc["NBC"]
        ),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_preg_to_sober_aud_preg_with_delay_1",
)


@component.add(
    name="AUD Pregnancy Fraction Data",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_aud_pregnancy_fraction_data"},
)
def aud_pregnancy_fraction_data():
    return _data_aud_pregnancy_fraction_data(time())


_data_aud_pregnancy_fraction_data = TabData(
    "AUD Pregnancy Fraction Data",
    "aud_pregnancy_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="AUD Tx Non Average Time Spent in Tx Before Leaving as Completers",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers",
    },
)
def aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers():
    return _data_aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers(
        time()
    )


_data_aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers = TabData(
    "AUD Tx Non Average Time Spent in Tx Before Leaving as Completers",
    "aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="AUD Tx Non Average Time Spent in Tx Before Leaving as NonCompleters",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_aud_tx_non_average_time_spent_in_tx_before_leaving_as_noncompleters",
    },
)
def aud_tx_non_average_time_spent_in_tx_before_leaving_as_noncompleters():
    return _data_aud_tx_non_average_time_spent_in_tx_before_leaving_as_noncompleters(
        time()
    )


_data_aud_tx_non_average_time_spent_in_tx_before_leaving_as_noncompleters = TabData(
    "AUD Tx Non Average Time Spent in Tx Before Leaving as NonCompleters",
    "aud_tx_non_average_time_spent_in_tx_before_leaving_as_noncompleters",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="AUD Tx Non to AUD Non Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"aud_tx_non_to_aud_non_outflow": 2},
)
def aud_tx_non_to_aud_non_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(aud_tx_non_to_aud_non_outflow().loc["Non", "BC"])
    value.loc[["Non"], ["NBC"]] = float(
        aud_tx_non_to_aud_non_outflow().loc["Non", "NBC"]
    )
    return value


@component.add(
    name="AUD Tx Non to AUD Non Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_aud_tx_non_to_aud_non_outflow": 1,
        "_delayfixed_aud_tx_non_to_aud_non_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_aud_tx_non_to_aud_non_outflow": {
            "initial": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_non_noncompleters_to_aud_non": 1,
                "aud_tx_non_average_time_spent_in_tx_before_leaving_as_noncompleters": 1,
            },
            "step": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_non_noncompleters_to_aud_non": 1,
            },
        },
        "_delayfixed_aud_tx_non_to_aud_non_outflow_1": {
            "initial": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_non_noncompleters_to_aud_non": 1,
                "aud_tx_non_average_time_spent_in_tx_before_leaving_as_noncompleters": 1,
            },
            "step": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_non_noncompleters_to_aud_non": 1,
            },
        },
    },
)
def aud_tx_non_to_aud_non_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = _delayfixed_aud_tx_non_to_aud_non_outflow().values
    value.loc[["Non"], ["NBC"]] = _delayfixed_aud_tx_non_to_aud_non_outflow_1().values
    return value


_delayfixed_aud_tx_non_to_aud_non_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "BC"])
        * float(fraction_of_aud_tx_non_noncompleters_to_aud_non().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_tx_non_average_time_spent_in_tx_before_leaving_as_noncompleters().loc["BC"]
    ),
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "BC"])
        * float(fraction_of_aud_tx_non_noncompleters_to_aud_non().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_tx_non_to_aud_non_outflow",
)

_delayfixed_aud_tx_non_to_aud_non_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "NBC"])
        * float(fraction_of_aud_tx_non_noncompleters_to_aud_non().loc["NBC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_tx_non_average_time_spent_in_tx_before_leaving_as_noncompleters().loc["NBC"]
    ),
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "NBC"])
        * float(fraction_of_aud_tx_non_noncompleters_to_aud_non().loc["NBC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_tx_non_to_aud_non_outflow_1",
)


@component.add(
    name="AUD Tx Non to NRD Non Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"aud_tx_nonpreg_to_nrd_non_outflow": 2},
)
def aud_tx_non_to_nrd_non_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["NBC"]] = float(
        aud_tx_nonpreg_to_nrd_non_outflow().loc["Non", "NBC"]
    )
    value.loc[["Non"], ["BC"]] = float(
        aud_tx_nonpreg_to_nrd_non_outflow().loc["Non", "BC"]
    )
    return value


@component.add(
    name="AUD Tx Non to RD Non Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"aud_tx_nonpreg_to_rd_non_outflow": 2},
)
def aud_tx_non_to_rd_non_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(
        aud_tx_nonpreg_to_rd_non_outflow().loc["Non", "BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(
        aud_tx_nonpreg_to_rd_non_outflow().loc["Non", "NBC"]
    )
    return value


@component.add(
    name="AUD Tx Non to Sober AUD Non Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"aud_tx_non_to_sober_aud_non_outflow": 2},
)
def aud_tx_non_to_sober_aud_non_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(
        aud_tx_non_to_sober_aud_non_outflow().loc["Non", "BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(
        aud_tx_non_to_sober_aud_non_outflow().loc["Non", "NBC"]
    )
    return value


@component.add(
    name="AUD Tx Non to Sober AUD Non Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_aud_tx_non_to_sober_aud_non_outflow": 1,
        "_delayfixed_aud_tx_non_to_sober_aud_non_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_aud_tx_non_to_sober_aud_non_outflow": {
            "initial": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non": 1,
                "aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers": 1,
            },
            "step": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non": 1,
            },
        },
        "_delayfixed_aud_tx_non_to_sober_aud_non_outflow_1": {
            "initial": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non": 1,
                "aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers": 1,
            },
            "step": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non": 1,
            },
        },
    },
)
def aud_tx_non_to_sober_aud_non_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        _delayfixed_aud_tx_non_to_sober_aud_non_outflow().values
    )
    value.loc[["Non"], ["NBC"]] = (
        _delayfixed_aud_tx_non_to_sober_aud_non_outflow_1().values
    )
    return value


_delayfixed_aud_tx_non_to_sober_aud_non_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "BC"])
        * float(fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers().loc["BC"]
    ),
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "BC"])
        * float(fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_tx_non_to_sober_aud_non_outflow",
)

_delayfixed_aud_tx_non_to_sober_aud_non_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "NBC"])
        * float(fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non().loc["NBC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers().loc["NBC"]
    ),
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "NBC"])
        * float(fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non().loc["NBC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_tx_non_to_sober_aud_non_outflow_1",
)


@component.add(
    name="AUD Tx NonPreg to NRD Non Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_aud_tx_nonpreg_to_nrd_non_outflow": 1,
        "_delayfixed_aud_tx_nonpreg_to_nrd_non_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_aud_tx_nonpreg_to_nrd_non_outflow": {
            "initial": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_nonpreg_completers_to_nrd_non": 1,
                "aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers": 1,
            },
            "step": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_nonpreg_completers_to_nrd_non": 1,
            },
        },
        "_delayfixed_aud_tx_nonpreg_to_nrd_non_outflow_1": {
            "initial": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_nonpreg_completers_to_nrd_non": 1,
                "aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers": 1,
            },
            "step": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_nonpreg_completers_to_nrd_non": 1,
            },
        },
    },
)
def aud_tx_nonpreg_to_nrd_non_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = _delayfixed_aud_tx_nonpreg_to_nrd_non_outflow().values
    value.loc[["Non"], ["NBC"]] = (
        _delayfixed_aud_tx_nonpreg_to_nrd_non_outflow_1().values
    )
    return value


_delayfixed_aud_tx_nonpreg_to_nrd_non_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "BC"])
        * float(fraction_of_aud_tx_nonpreg_completers_to_nrd_non().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers().loc["BC"]
    ),
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "BC"])
        * float(fraction_of_aud_tx_nonpreg_completers_to_nrd_non().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_tx_nonpreg_to_nrd_non_outflow",
)

_delayfixed_aud_tx_nonpreg_to_nrd_non_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "NBC"])
        * float(fraction_of_aud_tx_nonpreg_completers_to_nrd_non().loc["NBC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers().loc["NBC"]
    ),
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "NBC"])
        * float(fraction_of_aud_tx_nonpreg_completers_to_nrd_non().loc["NBC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_tx_nonpreg_to_nrd_non_outflow_1",
)


@component.add(
    name="AUD Tx NonPreg to RD Non Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_aud_tx_nonpreg_to_rd_non_outflow": 1,
        "_delayfixed_aud_tx_nonpreg_to_rd_non_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_aud_tx_nonpreg_to_rd_non_outflow": {
            "initial": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_nonpreg_completers_to_rd_non": 1,
                "aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers": 1,
            },
            "step": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_nonpreg_completers_to_rd_non": 1,
            },
        },
        "_delayfixed_aud_tx_nonpreg_to_rd_non_outflow_1": {
            "initial": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_nonpreg_completers_to_rd_non": 1,
                "aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers": 1,
            },
            "step": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "fraction_of_aud_tx_nonpreg_completers_to_rd_non": 1,
            },
        },
    },
)
def aud_tx_nonpreg_to_rd_non_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = _delayfixed_aud_tx_nonpreg_to_rd_non_outflow().values
    value.loc[["Non"], ["NBC"]] = (
        _delayfixed_aud_tx_nonpreg_to_rd_non_outflow_1().values
    )
    return value


_delayfixed_aud_tx_nonpreg_to_rd_non_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "BC"])
        * float(fraction_of_aud_tx_nonpreg_completers_to_rd_non().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers().loc["BC"]
    ),
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "BC"])
        * float(fraction_of_aud_tx_nonpreg_completers_to_rd_non().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_tx_nonpreg_to_rd_non_outflow",
)

_delayfixed_aud_tx_nonpreg_to_rd_non_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "NBC"])
        * float(fraction_of_aud_tx_nonpreg_completers_to_rd_non().loc["NBC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_tx_non_average_time_spent_in_tx_before_leaving_as_completers().loc["NBC"]
    ),
    lambda: xr.DataArray(
        float(aud_non_to_aud_tx_non_inflow().loc["Non", "NBC"])
        * float(fraction_of_aud_tx_nonpreg_completers_to_rd_non().loc["NBC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_tx_nonpreg_to_rd_non_outflow_1",
)


@component.add(
    name="AUD Tx Preg Leaving Treatment Before Giving Birth Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_aud_tx_preg_leaving_treatment_before_giving_birth_outflow": 1,
        "_delayfixed_aud_tx_preg_leaving_treatment_before_giving_birth_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_aud_tx_preg_leaving_treatment_before_giving_birth_outflow": {
            "initial": {
                "aud_preg_to_aud_tx_preg_inflow": 1,
                "fraction_aud_tx_preg_leaving_before_giving_birth": 1,
                "aud_tx_preg_time_spent_in_treatment_before_leaving_tx_before_giving_birth": 1,
            },
            "step": {
                "aud_preg_to_aud_tx_preg_inflow": 1,
                "fraction_aud_tx_preg_leaving_before_giving_birth": 1,
            },
        },
        "_delayfixed_aud_tx_preg_leaving_treatment_before_giving_birth_outflow_1": {
            "initial": {
                "aud_preg_to_aud_tx_preg_inflow": 1,
                "fraction_aud_tx_preg_leaving_before_giving_birth": 1,
                "aud_tx_preg_time_spent_in_treatment_before_leaving_tx_before_giving_birth": 1,
            },
            "step": {
                "aud_preg_to_aud_tx_preg_inflow": 1,
                "fraction_aud_tx_preg_leaving_before_giving_birth": 1,
            },
        },
    },
)
def aud_tx_preg_leaving_treatment_before_giving_birth_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_aud_tx_preg_leaving_treatment_before_giving_birth_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_aud_tx_preg_leaving_treatment_before_giving_birth_outflow_1().values
    )
    return value


_delayfixed_aud_tx_preg_leaving_treatment_before_giving_birth_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_to_aud_tx_preg_inflow().loc["Preg", "BC"])
        * float(fraction_aud_tx_preg_leaving_before_giving_birth().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_tx_preg_time_spent_in_treatment_before_leaving_tx_before_giving_birth().loc[
            "BC"
        ]
    ),
    lambda: xr.DataArray(
        float(aud_preg_to_aud_tx_preg_inflow().loc["Preg", "BC"])
        * float(fraction_aud_tx_preg_leaving_before_giving_birth().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_tx_preg_leaving_treatment_before_giving_birth_outflow",
)

_delayfixed_aud_tx_preg_leaving_treatment_before_giving_birth_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_to_aud_tx_preg_inflow().loc["Preg", "NBC"])
        * float(fraction_aud_tx_preg_leaving_before_giving_birth().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(
        aud_tx_preg_time_spent_in_treatment_before_leaving_tx_before_giving_birth().loc[
            "NBC"
        ]
    ),
    lambda: xr.DataArray(
        float(aud_preg_to_aud_tx_preg_inflow().loc["Preg", "NBC"])
        * float(fraction_aud_tx_preg_leaving_before_giving_birth().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_tx_preg_leaving_treatment_before_giving_birth_outflow_1",
)


@component.add(
    name="AUD Tx Preg Still in Treatment Giving Birth after Getting Pregnant in AUD Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow": 1,
        "_delayfixed_aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow": {
            "initial": {
                "aud_preg_to_aud_tx_preg_inflow": 1,
                "fraction_aud_tx_preg_giving_birth_while_in_treatment": 1,
                "aud_tx_preg_time_to_give_birth_after_starting_treatment": 1,
            },
            "step": {
                "aud_preg_to_aud_tx_preg_inflow": 1,
                "fraction_aud_tx_preg_giving_birth_while_in_treatment": 1,
            },
        },
        "_delayfixed_aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow_1": {
            "initial": {
                "aud_preg_to_aud_tx_preg_inflow": 1,
                "fraction_aud_tx_preg_giving_birth_while_in_treatment": 1,
                "aud_tx_preg_time_to_give_birth_after_starting_treatment": 1,
            },
            "step": {
                "aud_preg_to_aud_tx_preg_inflow": 1,
                "fraction_aud_tx_preg_giving_birth_while_in_treatment": 1,
            },
        },
    },
)
def aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow_1().values
    )
    return value


_delayfixed_aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_to_aud_tx_preg_inflow().loc["Preg", "BC"])
        * float(fraction_aud_tx_preg_giving_birth_while_in_treatment().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(aud_tx_preg_time_to_give_birth_after_starting_treatment().loc["BC"]),
    lambda: xr.DataArray(
        float(aud_preg_to_aud_tx_preg_inflow().loc["Preg", "BC"])
        * float(fraction_aud_tx_preg_giving_birth_while_in_treatment().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow",
)

_delayfixed_aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_to_aud_tx_preg_inflow().loc["Preg", "NBC"])
        * float(fraction_aud_tx_preg_giving_birth_while_in_treatment().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(aud_tx_preg_time_to_give_birth_after_starting_treatment().loc["NBC"]),
    lambda: xr.DataArray(
        float(aud_preg_to_aud_tx_preg_inflow().loc["Preg", "NBC"])
        * float(fraction_aud_tx_preg_giving_birth_while_in_treatment().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow_1",
)


@component.add(
    name="AUD Tx Preg Time Spent in Treatment Before Leaving Tx Before Giving Birth",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_aud_tx_preg_time_spent_in_treatment_before_leaving_tx_before_giving_birth",
    },
)
def aud_tx_preg_time_spent_in_treatment_before_leaving_tx_before_giving_birth():
    return (
        _data_aud_tx_preg_time_spent_in_treatment_before_leaving_tx_before_giving_birth(
            time()
        )
    )


_data_aud_tx_preg_time_spent_in_treatment_before_leaving_tx_before_giving_birth = (
    TabData(
        "AUD Tx Preg Time Spent in Treatment Before Leaving Tx Before Giving Birth",
        "aud_tx_preg_time_spent_in_treatment_before_leaving_tx_before_giving_birth",
        {"BCBehavior": _subscript_dict["BCBehavior"]},
        "interpolate",
    )
)


@component.add(
    name="AUD Tx Preg Time To Give Birth after Leaving Treatment",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "time_to_give_birth": 2,
        "aud_tx_preg_time_spent_in_treatment_before_leaving_tx_before_giving_birth": 2,
        "aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock": 2,
    },
)
def aud_tx_preg_time_to_give_birth_after_leaving_treatment():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = (
        time_to_give_birth()
        - float(
            aud_tx_preg_time_spent_in_treatment_before_leaving_tx_before_giving_birth().loc[
                "BC"
            ]
        )
        - float(
            aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock().loc[
                "BC"
            ]
        )
    )
    value.loc[["NBC"]] = (
        time_to_give_birth()
        - float(
            aud_tx_preg_time_spent_in_treatment_before_leaving_tx_before_giving_birth().loc[
                "NBC"
            ]
        )
        - float(
            aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock().loc[
                "NBC"
            ]
        )
    )
    return value


@component.add(
    name="AUD Tx Preg Time to Give Birth after Starting Treatment",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "time_to_give_birth": 2,
        "aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock": 2,
    },
)
def aud_tx_preg_time_to_give_birth_after_starting_treatment():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = time_to_give_birth() - float(
        aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock().loc[
            "BC"
        ]
    )
    value.loc[["NBC"]] = time_to_give_birth() - float(
        aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock().loc[
            "NBC"
        ]
    )
    return value


@component.add(
    name="AUD Tx Preg to AUD Preg",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_tx_preg_leaving_treatment_before_giving_birth_outflow": 2,
        "fraction_aud_tx_preg_treatment_non_completion_to_aud_preg": 2,
    },
)
def aud_tx_preg_to_aud_preg():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = float(
        aud_tx_preg_leaving_treatment_before_giving_birth_outflow().loc["Preg", "BC"]
    ) * float(fraction_aud_tx_preg_treatment_non_completion_to_aud_preg().loc["BC"])
    value.loc[["Preg"], ["NBC"]] = float(
        aud_tx_preg_leaving_treatment_before_giving_birth_outflow().loc["Preg", "NBC"]
    ) * float(fraction_aud_tx_preg_treatment_non_completion_to_aud_preg().loc["NBC"])
    return value


@component.add(
    name="AUD Tx Preg to Sober AUD Preg",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_tx_preg_leaving_treatment_before_giving_birth_outflow": 2,
        "fraction_aud_tx_preg_treatment_completion_to_sober_aud_preg": 2,
    },
)
def aud_tx_preg_to_sober_aud_preg():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = float(
        aud_tx_preg_leaving_treatment_before_giving_birth_outflow().loc["Preg", "BC"]
    ) * float(fraction_aud_tx_preg_treatment_completion_to_sober_aud_preg().loc["BC"])
    value.loc[["Preg"], ["NBC"]] = float(
        aud_tx_preg_leaving_treatment_before_giving_birth_outflow().loc["Preg", "NBC"]
    ) * float(fraction_aud_tx_preg_treatment_completion_to_sober_aud_preg().loc["NBC"])
    return value


@component.add(
    name="Average Time to Miscarriage",
    units="Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def average_time_to_miscarriage():
    return 0.1346


@component.add(
    name="Fraction AUD Tx Preg Giving Birth While in Treatment",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"fraction_aud_tx_preg_leaving_before_giving_birth": 2},
)
def fraction_aud_tx_preg_giving_birth_while_in_treatment():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 1 - float(
        fraction_aud_tx_preg_leaving_before_giving_birth().loc["BC"]
    )
    value.loc[["NBC"]] = 1 - float(
        fraction_aud_tx_preg_leaving_before_giving_birth().loc["NBC"]
    )
    return value


@component.add(
    name="Fraction AUD Tx Preg Leaving Before Giving Birth",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_fraction_aud_tx_preg_leaving_before_giving_birth",
    },
)
def fraction_aud_tx_preg_leaving_before_giving_birth():
    return _data_fraction_aud_tx_preg_leaving_before_giving_birth(time())


_data_fraction_aud_tx_preg_leaving_before_giving_birth = TabData(
    "Fraction AUD Tx Preg Leaving Before Giving Birth",
    "fraction_aud_tx_preg_leaving_before_giving_birth",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Fraction AUD Tx Preg Treatment Completion to Sober AUD Preg",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_fraction_aud_tx_preg_treatment_completion_to_sober_aud_preg",
    },
)
def fraction_aud_tx_preg_treatment_completion_to_sober_aud_preg():
    return _data_fraction_aud_tx_preg_treatment_completion_to_sober_aud_preg(time())


_data_fraction_aud_tx_preg_treatment_completion_to_sober_aud_preg = TabData(
    "Fraction AUD Tx Preg Treatment Completion to Sober AUD Preg",
    "fraction_aud_tx_preg_treatment_completion_to_sober_aud_preg",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Fraction AUD Tx Preg Treatment Non Completion to AUD Preg",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"fraction_aud_tx_preg_treatment_completion_to_sober_aud_preg": 2},
)
def fraction_aud_tx_preg_treatment_non_completion_to_aud_preg():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 1 - float(
        fraction_aud_tx_preg_treatment_completion_to_sober_aud_preg().loc["BC"]
    )
    value.loc[["NBC"]] = 1 - float(
        fraction_aud_tx_preg_treatment_completion_to_sober_aud_preg().loc["NBC"]
    )
    return value


@component.add(
    name="Fraction of AUD Preg Transitioning to Sober AUD Preg Immediately",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately",
    },
)
def fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately():
    return _data_fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately(
        time()
    )


_data_fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately = TabData(
    "Fraction of AUD Preg Transitioning to Sober AUD Preg Immediately",
    "fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Fraction of AUD Pregnant Transitioning to AUD Tx Pregnant with Delay",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud_giving_birth_fraction_data": 2,
        "aud_miscarriage_fraction_data": 2,
        "fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately": 2,
        "fraction_of_aud_pregnant_transitioning_to_sober_with_delay": 2,
    },
)
def fraction_of_aud_pregnant_transitioning_to_aud_tx_pregnant_with_delay():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = (
        1
        - float(aud_giving_birth_fraction_data().loc["BC"])
        - float(aud_miscarriage_fraction_data().loc["BC"])
        - float(
            fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately().loc["BC"]
        )
        - float(fraction_of_aud_pregnant_transitioning_to_sober_with_delay().loc["BC"])
    )
    value.loc[["NBC"]] = (
        1
        - float(aud_giving_birth_fraction_data().loc["NBC"])
        - float(aud_miscarriage_fraction_data().loc["NBC"])
        - float(
            fraction_of_aud_preg_transitioning_to_sober_aud_preg_immediately().loc[
                "NBC"
            ]
        )
        - float(fraction_of_aud_pregnant_transitioning_to_sober_with_delay().loc["NBC"])
    )
    return value


@component.add(
    name="Fraction of AUD Pregnant Transitioning to Sober with Delay",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_fraction_of_aud_pregnant_transitioning_to_sober_with_delay",
    },
)
def fraction_of_aud_pregnant_transitioning_to_sober_with_delay():
    return _data_fraction_of_aud_pregnant_transitioning_to_sober_with_delay(time())


_data_fraction_of_aud_pregnant_transitioning_to_sober_with_delay = TabData(
    "Fraction of AUD Pregnant Transitioning to Sober with Delay",
    "fraction_of_aud_pregnant_transitioning_to_sober_with_delay",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Fraction of AUD Tx Non NonCompleters to AUD Non",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "fraction_of_aud_tx_nonpreg_completers_to_nrd_non": 2,
        "fraction_of_aud_tx_nonpreg_completers_to_rd_non": 2,
        "fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non": 2,
    },
)
def fraction_of_aud_tx_non_noncompleters_to_aud_non():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = (
        1
        - float(fraction_of_aud_tx_nonpreg_completers_to_nrd_non().loc["BC"])
        - float(fraction_of_aud_tx_nonpreg_completers_to_rd_non().loc["BC"])
        - float(fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non().loc["BC"])
    )
    value.loc[["NBC"]] = (
        1
        - float(fraction_of_aud_tx_nonpreg_completers_to_nrd_non().loc["NBC"])
        - float(fraction_of_aud_tx_nonpreg_completers_to_rd_non().loc["NBC"])
        - float(fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non().loc["NBC"])
    )
    return value


@component.add(
    name="Fraction of AUD Tx NonPreg Completers to NRD Non",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_fraction_of_aud_tx_nonpreg_completers_to_nrd_non",
    },
)
def fraction_of_aud_tx_nonpreg_completers_to_nrd_non():
    return _data_fraction_of_aud_tx_nonpreg_completers_to_nrd_non(time())


_data_fraction_of_aud_tx_nonpreg_completers_to_nrd_non = TabData(
    "Fraction of AUD Tx NonPreg Completers to NRD Non",
    "fraction_of_aud_tx_nonpreg_completers_to_nrd_non",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Fraction of AUD Tx NonPreg Completers to RD Non",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_fraction_of_aud_tx_nonpreg_completers_to_rd_non",
    },
)
def fraction_of_aud_tx_nonpreg_completers_to_rd_non():
    return _data_fraction_of_aud_tx_nonpreg_completers_to_rd_non(time())


_data_fraction_of_aud_tx_nonpreg_completers_to_rd_non = TabData(
    "Fraction of AUD Tx NonPreg Completers to RD Non",
    "fraction_of_aud_tx_nonpreg_completers_to_rd_non",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Fraction of AUD Tx NonPreg Completers to Sober AUD Non",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non",
    },
)
def fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non():
    return _data_fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non(time())


_data_fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non = TabData(
    "Fraction of AUD Tx NonPreg Completers to Sober AUD Non",
    "fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Fraction of NRD Preg Transitioning to Sober NRD Preg Immediately",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_immediately",
    },
)
def fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_immediately():
    return _data_fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_immediately(
        time()
    )


_data_fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_immediately = TabData(
    "Fraction of NRD Preg Transitioning to Sober NRD Preg Immediately",
    "fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_immediately",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Fraction of NRD Preg Transitioning to Sober NRD Preg with Delay",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "nrd_giving_birth_fraction_data": 2,
        "nrd_miscarriage_fraction_data": 2,
        "fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_immediately": 2,
    },
)
def fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_with_delay():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = (
        1
        - float(nrd_giving_birth_fraction_data().loc["BC"])
        - float(nrd_miscarriage_fraction_data().loc["BC"])
        - float(
            fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_immediately().loc["BC"]
        )
    )
    value.loc[["NBC"]] = (
        1
        - float(nrd_giving_birth_fraction_data().loc["NBC"])
        - float(nrd_miscarriage_fraction_data().loc["NBC"])
        - float(
            fraction_of_nrd_preg_transitioning_to_sober_nrd_preg_immediately().loc[
                "NBC"
            ]
        )
    )
    return value


@component.add(
    name="Fraction of RD Pregnant Transitioning to NRD Pregnant with Delay",
    units="1",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "fraction_of_rd_pregnant_transitioning_to_sober_with_delay": 2,
        "rd_giving_birth_fraction_data": 2,
        "rd_miscarriage_fraction_data": 2,
    },
)
def fraction_of_rd_pregnant_transitioning_to_nrd_pregnant_with_delay():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = (
        1
        - float(fraction_of_rd_pregnant_transitioning_to_sober_with_delay().loc["BC"])
        - float(rd_giving_birth_fraction_data().loc["BC"])
        - float(rd_miscarriage_fraction_data().loc["BC"])
    )
    value.loc[["NBC"]] = (
        1
        - float(fraction_of_rd_pregnant_transitioning_to_sober_with_delay().loc["NBC"])
        - float(rd_giving_birth_fraction_data().loc["NBC"])
        - float(rd_miscarriage_fraction_data().loc["NBC"])
    )
    return value


@component.add(
    name="Fraction of RD Pregnant Transitioning to Sober with Delay",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={
        "time": 1,
        "__data__": "_data_fraction_of_rd_pregnant_transitioning_to_sober_with_delay",
    },
)
def fraction_of_rd_pregnant_transitioning_to_sober_with_delay():
    """
    Needs to ues data!
    """
    return _data_fraction_of_rd_pregnant_transitioning_to_sober_with_delay(time())


_data_fraction_of_rd_pregnant_transitioning_to_sober_with_delay = TabData(
    "Fraction of RD Pregnant Transitioning to Sober with Delay",
    "fraction_of_rd_pregnant_transitioning_to_sober_with_delay",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="ND Aging In Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nd_aging_in_proportion"},
)
def nd_aging_in_proportion():
    return _data_nd_aging_in_proportion(time())


_data_nd_aging_in_proportion = TabData(
    "ND Aging In Proportion",
    "nd_aging_in_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="ND Aging Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nd_aging_out_proportion"},
)
def nd_aging_out_proportion():
    return _data_nd_aging_out_proportion(time())


_data_nd_aging_out_proportion = TabData(
    "ND Aging Out Proportion",
    "nd_aging_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="ND BC to NBC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def nd_bc_to_nbc_fraction():
    return 0.0458143


@component.add(
    name="ND Death Rate",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nd_death_rate"},
)
def nd_death_rate():
    return _data_nd_death_rate(time())


_data_nd_death_rate = TabData(
    "ND Death Rate",
    "nd_death_rate",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="ND Giving Birth Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nd_giving_birth_fraction_data"},
)
def nd_giving_birth_fraction_data():
    return _data_nd_giving_birth_fraction_data(time())


_data_nd_giving_birth_fraction_data = TabData(
    "ND Giving Birth Fraction Data",
    "nd_giving_birth_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="ND Miscarriage Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nd_miscarriage_fraction_data"},
)
def nd_miscarriage_fraction_data():
    return _data_nd_miscarriage_fraction_data(time())


_data_nd_miscarriage_fraction_data = TabData(
    "ND Miscarriage Fraction Data",
    "nd_miscarriage_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="ND Moving In Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nd_moving_in_proportion"},
)
def nd_moving_in_proportion():
    return _data_nd_moving_in_proportion(time())


_data_nd_moving_in_proportion = TabData(
    "ND Moving In Proportion",
    "nd_moving_in_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="ND Moving Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nd_moving_out_proportion"},
)
def nd_moving_out_proportion():
    return _data_nd_moving_out_proportion(time())


_data_nd_moving_out_proportion = TabData(
    "ND Moving Out Proportion",
    "nd_moving_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="ND NBC to BC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def nd_nbc_to_bc_fraction():
    return 0.0500703


@component.add(
    name="ND NBC to BC Fraction after Giving Birth",
    units="Dmnl",
    comp_type="Constant",
    comp_subtype="Normal",
)
def nd_nbc_to_bc_fraction_after_giving_birth():
    return 0.85


@component.add(
    name="ND Non after Giving Birth Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "nd_preg_giving_birth_outflow": 3,
        "nd_miscarriage": 2,
        "nd_nbc_to_bc_fraction_after_giving_birth": 2,
    },
)
def nd_non_after_giving_birth_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(nd_preg_giving_birth_outflow().loc["Preg", "BC"])
        + float(nd_miscarriage().loc["Preg", "BC"])
        + float(nd_preg_giving_birth_outflow().loc["Preg", "NBC"])
        * nd_nbc_to_bc_fraction_after_giving_birth()
    )
    value.loc[["Non"], ["NBC"]] = float(
        nd_preg_giving_birth_outflow().loc["Preg", "NBC"]
    ) * (1 - nd_nbc_to_bc_fraction_after_giving_birth()) + float(
        nd_miscarriage().loc["Preg", "NBC"]
    )
    return value


@component.add(
    name="ND Non Birth Control Use Behavior Change Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"nd_non_birth_control_use_behavior_change_outflow": 2},
)
def nd_non_birth_control_use_behavior_change_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(
        nd_non_birth_control_use_behavior_change_outflow().loc["Non", "NBC"]
    )
    value.loc[["Non"], ["NBC"]] = float(
        nd_non_birth_control_use_behavior_change_outflow().loc["Non", "BC"]
    )
    return value


@component.add(
    name="ND Non Birth Control Use Behavior Change Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"nd": 2, "nd_bc_to_nbc_fraction": 1, "nd_nbc_to_bc_fraction": 1},
)
def nd_non_birth_control_use_behavior_change_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(nd().loc["Non", "BC"]) * nd_bc_to_nbc_fraction()
    value.loc[["Non"], ["NBC"]] = (
        float(nd().loc["Non", "NBC"]) * nd_nbc_to_bc_fraction()
    )
    return value


@component.add(
    name="ND Preg Giving Birth Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={"_delayfixed_nd_preg_giving_birth_outflow": 1},
    other_deps={
        "_delayfixed_nd_preg_giving_birth_outflow": {
            "initial": {
                "nd_preg_getting_pregnant_inflow": 1,
                "nd_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "nd_preg_getting_pregnant_inflow": 1,
                "nd_giving_birth_fraction_data": 1,
            },
        }
    },
)
def nd_preg_giving_birth_outflow():
    return _delayfixed_nd_preg_giving_birth_outflow()


_delayfixed_nd_preg_giving_birth_outflow = DelayFixed(
    lambda: (
        nd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        * nd_giving_birth_fraction_data()
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: time_to_give_birth(),
    lambda: (
        nd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        * nd_giving_birth_fraction_data()
    ).expand_dims({"Women": ["Preg"]}, 0),
    time_step,
    "_delayfixed_nd_preg_giving_birth_outflow",
)


@component.add(
    name="ND Pregnancy Fraction Data",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nd_pregnancy_fraction_data"},
)
def nd_pregnancy_fraction_data():
    return _data_nd_pregnancy_fraction_data(time())


_data_nd_pregnancy_fraction_data = TabData(
    "ND Pregnancy Fraction Data",
    "nd_pregnancy_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="ND to NRD Fractional Rate",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nd_to_nrd_fractional_rate"},
)
def nd_to_nrd_fractional_rate():
    return _data_nd_to_nrd_fractional_rate(time())


_data_nd_to_nrd_fractional_rate = TabData(
    "ND to NRD Fractional Rate",
    "nd_to_nrd_fractional_rate",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="ND to RD Fractional Rate",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nd_to_rd_fractional_rate"},
)
def nd_to_rd_fractional_rate():
    return _data_nd_to_rd_fractional_rate(time())


_data_nd_to_rd_fractional_rate = TabData(
    "ND to RD Fractional Rate",
    "nd_to_rd_fractional_rate",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="NRD Aging In Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nrd_aging_in_proportion"},
)
def nrd_aging_in_proportion():
    return _data_nrd_aging_in_proportion(time())


_data_nrd_aging_in_proportion = TabData(
    "NRD Aging In Proportion",
    "nrd_aging_in_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="NRD Aging Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nrd_aging_out_proportion"},
)
def nrd_aging_out_proportion():
    return _data_nrd_aging_out_proportion(time())


_data_nrd_aging_out_proportion = TabData(
    "NRD Aging Out Proportion",
    "nrd_aging_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="NRD BC to NBC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def nrd_bc_to_nbc_fraction():
    return 0.0997859


@component.add(
    name="NRD Death Rate",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nrd_death_rate"},
)
def nrd_death_rate():
    return _data_nrd_death_rate(time())


_data_nrd_death_rate = TabData(
    "NRD Death Rate",
    "nrd_death_rate",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="NRD Giving Birth Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nrd_giving_birth_fraction_data"},
)
def nrd_giving_birth_fraction_data():
    return _data_nrd_giving_birth_fraction_data(time())


_data_nrd_giving_birth_fraction_data = TabData(
    "NRD Giving Birth Fraction Data",
    "nrd_giving_birth_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="NRD Miscarriage Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nrd_miscarriage_fraction_data"},
)
def nrd_miscarriage_fraction_data():
    return _data_nrd_miscarriage_fraction_data(time())


_data_nrd_miscarriage_fraction_data = TabData(
    "NRD Miscarriage Fraction Data",
    "nrd_miscarriage_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="NRD Moving In Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nrd_moving_in_proportion"},
)
def nrd_moving_in_proportion():
    return _data_nrd_moving_in_proportion(time())


_data_nrd_moving_in_proportion = TabData(
    "NRD Moving In Proportion",
    "nrd_moving_in_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="NRD Moving Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nrd_moving_out_proportion"},
)
def nrd_moving_out_proportion():
    return _data_nrd_moving_out_proportion(time())


_data_nrd_moving_out_proportion = TabData(
    "NRD Moving Out Proportion",
    "nrd_moving_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="NRD NBC to BC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def nrd_nbc_to_bc_fraction():
    return 0.137524


@component.add(
    name="NRD NBC to BC Fraction after Giving Birth",
    units="Dmnl",
    comp_type="Constant",
    comp_subtype="Normal",
)
def nrd_nbc_to_bc_fraction_after_giving_birth():
    return 0.785908


@component.add(
    name="NRD Non after Giving Birth after Getting Pregnant in RD Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow": 2},
)
def nrd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(
        nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow().loc["Preg", "BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(
        nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow().loc["Preg", "NBC"]
    )
    return value


@component.add(
    name="NRD Non after Giving Birth Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "nrd_preg_giving_birth_outflow": 3,
        "nrd_miscarriage": 2,
        "nrd_nbc_to_bc_fraction_after_giving_birth": 2,
    },
)
def nrd_non_after_giving_birth_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(nrd_preg_giving_birth_outflow().loc["Preg", "BC"])
        + float(nrd_miscarriage().loc["Preg", "BC"])
        + float(nrd_preg_giving_birth_outflow().loc["Preg", "NBC"])
        * nrd_nbc_to_bc_fraction_after_giving_birth()
    )
    value.loc[["Non"], ["NBC"]] = float(
        nrd_preg_giving_birth_outflow().loc["Preg", "NBC"]
    ) * (1 - nrd_nbc_to_bc_fraction_after_giving_birth()) + float(
        nrd_miscarriage().loc["Preg", "NBC"]
    )
    return value


@component.add(
    name="NRD Non Birth Control Use Behavior Change Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"nrd_non_birth_control_use_behavior_change_outflow": 2},
)
def nrd_non_birth_control_use_behavior_change_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(
        nrd_non_birth_control_use_behavior_change_outflow().loc["Non", "NBC"]
    )
    value.loc[["Non"], ["NBC"]] = float(
        nrd_non_birth_control_use_behavior_change_outflow().loc["Non", "BC"]
    )
    return value


@component.add(
    name="NRD Non Birth Control Use Behavior Change Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"nrd": 2, "nrd_bc_to_nbc_fraction": 1, "nrd_nbc_to_bc_fraction": 1},
)
def nrd_non_birth_control_use_behavior_change_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(nrd().loc["Non", "BC"]) * nrd_bc_to_nbc_fraction()
    )
    value.loc[["Non"], ["NBC"]] = (
        float(nrd().loc["Non", "NBC"]) * nrd_nbc_to_bc_fraction()
    )
    return value


@component.add(
    name="NRD Non Fraction Returning to Drinking After Birth",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def nrd_non_fraction_returning_to_drinking_after_birth():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.449886
    value.loc[["NBC"]] = 0.27
    return value


@component.add(
    name="NRD Non Time Spent Sober After Giving Birth",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def nrd_non_time_spent_sober_after_giving_birth():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.5
    value.loc[["NBC"]] = 0.5
    return value


@component.add(
    name="NRD Preg Giving Birth after Getting Pregnant in RD Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow": 1,
        "_delayfixed_nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow": {
            "initial": {
                "rd_preg_to_nrd_preg_with_delay": 1,
                "rd_preg_time_to_give_birth_after_moving_to_nrd": 1,
            },
            "step": {"rd_preg_to_nrd_preg_with_delay": 1},
        },
        "_delayfixed_nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow_1": {
            "initial": {
                "rd_preg_to_nrd_preg_with_delay": 1,
                "rd_preg_time_to_give_birth_after_moving_to_nrd": 1,
            },
            "step": {"rd_preg_to_nrd_preg_with_delay": 1},
        },
    },
)
def nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow_1().values
    )
    return value


_delayfixed_nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(rd_preg_to_nrd_preg_with_delay().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(rd_preg_time_to_give_birth_after_moving_to_nrd().loc["BC"]),
    lambda: xr.DataArray(
        float(rd_preg_to_nrd_preg_with_delay().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow",
)

_delayfixed_nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(rd_preg_to_nrd_preg_with_delay().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(rd_preg_time_to_give_birth_after_moving_to_nrd().loc["NBC"]),
    lambda: xr.DataArray(
        float(rd_preg_to_nrd_preg_with_delay().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow_1",
)


@component.add(
    name="NRD Preg Giving Birth Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_nrd_preg_giving_birth_outflow": 1,
        "_delayfixed_nrd_preg_giving_birth_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_nrd_preg_giving_birth_outflow": {
            "initial": {
                "nrd_preg_getting_pregnant_inflow": 1,
                "nrd_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "nrd_preg_getting_pregnant_inflow": 1,
                "nrd_giving_birth_fraction_data": 1,
            },
        },
        "_delayfixed_nrd_preg_giving_birth_outflow_1": {
            "initial": {
                "nrd_preg_getting_pregnant_inflow": 1,
                "nrd_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "nrd_preg_getting_pregnant_inflow": 1,
                "nrd_giving_birth_fraction_data": 1,
            },
        },
    },
)
def nrd_preg_giving_birth_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = _delayfixed_nrd_preg_giving_birth_outflow().values
    value.loc[["Preg"], ["NBC"]] = _delayfixed_nrd_preg_giving_birth_outflow_1().values
    return value


_delayfixed_nrd_preg_giving_birth_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(nrd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(nrd_giving_birth_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(nrd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(nrd_giving_birth_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_nrd_preg_giving_birth_outflow",
)

_delayfixed_nrd_preg_giving_birth_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(nrd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(nrd_giving_birth_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(nrd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(nrd_giving_birth_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_nrd_preg_giving_birth_outflow_1",
)


@component.add(
    name="NRD Preg Time Spent in Drinking Stock",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nrd_preg_time_spent_in_drinking_stock"},
)
def nrd_preg_time_spent_in_drinking_stock():
    return _data_nrd_preg_time_spent_in_drinking_stock(time())


_data_nrd_preg_time_spent_in_drinking_stock = TabData(
    "NRD Preg Time Spent in Drinking Stock",
    "nrd_preg_time_spent_in_drinking_stock",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="NRD Pregnancy Fraction Data",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_nrd_pregnancy_fraction_data"},
)
def nrd_pregnancy_fraction_data():
    return _data_nrd_pregnancy_fraction_data(time())


_data_nrd_pregnancy_fraction_data = TabData(
    "NRD Pregnancy Fraction Data",
    "nrd_pregnancy_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Population Aging In",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_population_aging_in"},
)
def population_aging_in():
    return _data_population_aging_in(time())


_data_population_aging_in = TabData(
    "Population Aging In", "population_aging_in", {}, "interpolate"
)


@component.add(
    name="Population Growth",
    units="Dmnl",
    limits=(-0.5, 0.5, 0.05),
    comp_type="Constant",
    comp_subtype="Normal",
)
def population_growth():
    return 0


@component.add(
    name="Population Migrating In",
    units="People",
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_population_migrating_in"},
)
def population_migrating_in():
    return _data_population_migrating_in(time())


_data_population_migrating_in = TabData(
    "Population Migrating In", "population_migrating_in", {}, "interpolate"
)


@component.add(
    name="RD Aging In Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_rd_aging_in_proportion"},
)
def rd_aging_in_proportion():
    return _data_rd_aging_in_proportion(time())


_data_rd_aging_in_proportion = TabData(
    "RD Aging In Proportion",
    "rd_aging_in_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="RD Aging Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_rd_aging_out_proportion"},
)
def rd_aging_out_proportion():
    return _data_rd_aging_out_proportion(time())


_data_rd_aging_out_proportion = TabData(
    "RD Aging Out Proportion",
    "rd_aging_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="RD BC to NBC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_bc_to_nbc_fraction():
    return 0.0913437


@component.add(
    name="RD Death Rate",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_rd_death_rate"},
)
def rd_death_rate():
    return _data_rd_death_rate(time())


_data_rd_death_rate = TabData(
    "RD Death Rate",
    "rd_death_rate",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="RD Giving Birth Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_rd_giving_birth_fraction_data"},
)
def rd_giving_birth_fraction_data():
    return _data_rd_giving_birth_fraction_data(time())


_data_rd_giving_birth_fraction_data = TabData(
    "RD Giving Birth Fraction Data",
    "rd_giving_birth_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="RD Miscarriage Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_rd_miscarriage_fraction_data"},
)
def rd_miscarriage_fraction_data():
    return _data_rd_miscarriage_fraction_data(time())


_data_rd_miscarriage_fraction_data = TabData(
    "RD Miscarriage Fraction Data",
    "rd_miscarriage_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="RD Moving In Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_rd_moving_in_proportion"},
)
def rd_moving_in_proportion():
    return _data_rd_moving_in_proportion(time())


_data_rd_moving_in_proportion = TabData(
    "RD Moving In Proportion",
    "rd_moving_in_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="RD Moving Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_rd_moving_out_proportion"},
)
def rd_moving_out_proportion():
    return _data_rd_moving_out_proportion(time())


_data_rd_moving_out_proportion = TabData(
    "RD Moving Out Proportion",
    "rd_moving_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="RD NBC to BC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_nbc_to_bc_fraction():
    return 0.05


@component.add(
    name="RD NBC to BC Fraction after Giving Birth",
    units="Dmnl",
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_nbc_to_bc_fraction_after_giving_birth():
    """
    IF THEN ELSE( Time<2019 , 0.8 , 0.9 )
    """
    return 0.7


@component.add(
    name="RD Non Birth Control Use Behavior Change Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"rd_non_birth_control_use_behavior_change_outflow": 2},
)
def rd_non_birth_control_use_behavior_change_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(
        rd_non_birth_control_use_behavior_change_outflow().loc["Non", "NBC"]
    )
    value.loc[["Non"], ["NBC"]] = float(
        rd_non_birth_control_use_behavior_change_outflow().loc["Non", "BC"]
    )
    return value


@component.add(
    name="RD Non Fraction Returning to Drinking After Birth",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_non_fraction_returning_to_drinking_after_birth():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.5
    value.loc[["NBC"]] = 0.428946
    return value


@component.add(
    name="RD Non Time Spent Sober After Giving Birth",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_non_time_spent_sober_after_giving_birth():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.75
    value.loc[["NBC"]] = 0.75
    return value


@component.add(
    name="RD Preg Getting Pregnant Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"rd_non_getting_pregnant_outflow": 2},
)
def rd_preg_getting_pregnant_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = float(
        rd_non_getting_pregnant_outflow().loc["Non", "BC"]
    )
    value.loc[["Preg"], ["NBC"]] = float(
        rd_non_getting_pregnant_outflow().loc["Non", "NBC"]
    )
    return value


@component.add(
    name="RD Preg Giving Birth Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_rd_preg_giving_birth_outflow": 1,
        "_delayfixed_rd_preg_giving_birth_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_rd_preg_giving_birth_outflow": {
            "initial": {
                "rd_preg_getting_pregnant_inflow": 1,
                "rd_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "rd_preg_getting_pregnant_inflow": 1,
                "rd_giving_birth_fraction_data": 1,
            },
        },
        "_delayfixed_rd_preg_giving_birth_outflow_1": {
            "initial": {
                "rd_preg_getting_pregnant_inflow": 1,
                "rd_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "rd_preg_getting_pregnant_inflow": 1,
                "rd_giving_birth_fraction_data": 1,
            },
        },
    },
)
def rd_preg_giving_birth_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = _delayfixed_rd_preg_giving_birth_outflow().values
    value.loc[["Preg"], ["NBC"]] = _delayfixed_rd_preg_giving_birth_outflow_1().values
    return value


_delayfixed_rd_preg_giving_birth_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(rd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(rd_giving_birth_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(rd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(rd_giving_birth_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_rd_preg_giving_birth_outflow",
)

_delayfixed_rd_preg_giving_birth_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(rd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(rd_giving_birth_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(rd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(rd_giving_birth_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_rd_preg_giving_birth_outflow_1",
)


@component.add(
    name="RD Preg Time Spent in Drinking Stock",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_rd_preg_time_spent_in_drinking_stock"},
)
def rd_preg_time_spent_in_drinking_stock():
    return _data_rd_preg_time_spent_in_drinking_stock(time())


_data_rd_preg_time_spent_in_drinking_stock = TabData(
    "RD Preg Time Spent in Drinking Stock",
    "rd_preg_time_spent_in_drinking_stock",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="RD Preg Time To Give Birth after Moving to NRD",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"time_to_give_birth": 2, "rd_preg_time_spent_in_drinking_stock": 2},
)
def rd_preg_time_to_give_birth_after_moving_to_nrd():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = time_to_give_birth() - float(
        rd_preg_time_spent_in_drinking_stock().loc["BC"]
    )
    value.loc[["NBC"]] = time_to_give_birth() - float(
        rd_preg_time_spent_in_drinking_stock().loc["NBC"]
    )
    return value


@component.add(
    name="RD Preg to NRD Preg with Delay",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_rd_preg_to_nrd_preg_with_delay": 1,
        "_delayfixed_rd_preg_to_nrd_preg_with_delay_1": 1,
    },
    other_deps={
        "_delayfixed_rd_preg_to_nrd_preg_with_delay": {
            "initial": {
                "rd_preg_getting_pregnant_inflow": 1,
                "fraction_of_rd_pregnant_transitioning_to_nrd_pregnant_with_delay": 1,
                "rd_preg_time_spent_in_drinking_stock": 1,
            },
            "step": {
                "rd_preg_getting_pregnant_inflow": 1,
                "fraction_of_rd_pregnant_transitioning_to_nrd_pregnant_with_delay": 1,
            },
        },
        "_delayfixed_rd_preg_to_nrd_preg_with_delay_1": {
            "initial": {
                "rd_preg_getting_pregnant_inflow": 1,
                "fraction_of_rd_pregnant_transitioning_to_nrd_pregnant_with_delay": 1,
                "rd_preg_time_spent_in_drinking_stock": 1,
            },
            "step": {
                "rd_preg_getting_pregnant_inflow": 1,
                "fraction_of_rd_pregnant_transitioning_to_nrd_pregnant_with_delay": 1,
            },
        },
    },
)
def rd_preg_to_nrd_preg_with_delay():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = _delayfixed_rd_preg_to_nrd_preg_with_delay().values
    value.loc[["Preg"], ["NBC"]] = _delayfixed_rd_preg_to_nrd_preg_with_delay_1().values
    return value


_delayfixed_rd_preg_to_nrd_preg_with_delay = DelayFixed(
    lambda: xr.DataArray(
        float(rd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(
            fraction_of_rd_pregnant_transitioning_to_nrd_pregnant_with_delay().loc["BC"]
        ),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(rd_preg_time_spent_in_drinking_stock().loc["BC"]),
    lambda: xr.DataArray(
        float(rd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(
            fraction_of_rd_pregnant_transitioning_to_nrd_pregnant_with_delay().loc["BC"]
        ),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_rd_preg_to_nrd_preg_with_delay",
)

_delayfixed_rd_preg_to_nrd_preg_with_delay_1 = DelayFixed(
    lambda: xr.DataArray(
        float(rd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(
            fraction_of_rd_pregnant_transitioning_to_nrd_pregnant_with_delay().loc[
                "NBC"
            ]
        ),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(rd_preg_time_spent_in_drinking_stock().loc["NBC"]),
    lambda: xr.DataArray(
        float(rd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(
            fraction_of_rd_pregnant_transitioning_to_nrd_pregnant_with_delay().loc[
                "NBC"
            ]
        ),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_rd_preg_to_nrd_preg_with_delay_1",
)


@component.add(
    name="RD Pregnancy Fraction Data",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_rd_pregnancy_fraction_data"},
)
def rd_pregnancy_fraction_data():
    return _data_rd_pregnancy_fraction_data(time())


_data_rd_pregnancy_fraction_data = TabData(
    "RD Pregnancy Fraction Data",
    "rd_pregnancy_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober AUD Aging Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_aud_aging_out_proportion"},
)
def sober_aud_aging_out_proportion():
    return _data_sober_aud_aging_out_proportion(time())


_data_sober_aud_aging_out_proportion = TabData(
    "Sober AUD Aging Out Proportion",
    "sober_aud_aging_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober AUD BC to NBC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_aud_bc_to_nbc_fraction():
    return 0.0848614


@component.add(
    name="Sober AUD Death Rate",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_aud_death_rate"},
)
def sober_aud_death_rate():
    return _data_sober_aud_death_rate(time())


_data_sober_aud_death_rate = TabData(
    "Sober AUD Death Rate",
    "sober_aud_death_rate",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober AUD Giving Birth Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_aud_giving_birth_fraction_data"},
)
def sober_aud_giving_birth_fraction_data():
    return _data_sober_aud_giving_birth_fraction_data(time())


_data_sober_aud_giving_birth_fraction_data = TabData(
    "Sober AUD Giving Birth Fraction Data",
    "sober_aud_giving_birth_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober AUD Miscarriage Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_aud_miscarriage_fraction_data"},
)
def sober_aud_miscarriage_fraction_data():
    return _data_sober_aud_miscarriage_fraction_data(time())


_data_sober_aud_miscarriage_fraction_data = TabData(
    "Sober AUD Miscarriage Fraction Data",
    "sober_aud_miscarriage_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober AUD Moving In Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_aud_moving_in_proportion"},
)
def sober_aud_moving_in_proportion():
    return _data_sober_aud_moving_in_proportion(time())


_data_sober_aud_moving_in_proportion = TabData(
    "Sober AUD Moving In Proportion",
    "sober_aud_moving_in_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober AUD Moving Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_aud_moving_out_proportion"},
)
def sober_aud_moving_out_proportion():
    return _data_sober_aud_moving_out_proportion(time())


_data_sober_aud_moving_out_proportion = TabData(
    "Sober AUD Moving Out Proportion",
    "sober_aud_moving_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober AUD NBC to BC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_aud_nbc_to_bc_fraction():
    return 0.2


@component.add(
    name="Sober AUD NBC to BC Fraction after Giving Birth",
    units="Dmnl",
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_aud_nbc_to_bc_fraction_after_giving_birth():
    return 0.726385


@component.add(
    name="Sober AUD Non after Giving Birth after Getting Pregnant in AUD Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow": 3,
        "sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow": 3,
        "aud_nbc_to_bc_fraction_after_giving_birth": 2,
    },
)
def sober_aud_non_after_giving_birth_after_getting_pregnant_in_aud_inflow():
    """
    birth control can be added here
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(
            sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow().loc[
                "Preg", "BC"
            ]
        )
        + float(
            sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow().loc[
                "Preg", "BC"
            ]
        )
        + aud_nbc_to_bc_fraction_after_giving_birth()
        * (
            float(
                sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow().loc[
                    "Preg", "NBC"
                ]
            )
            + float(
                sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow().loc[
                    "Preg", "NBC"
                ]
            )
        )
    )
    value.loc[["Non"], ["NBC"]] = (1 - aud_nbc_to_bc_fraction_after_giving_birth()) * (
        float(
            sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow().loc[
                "Preg", "NBC"
            ]
        )
        + float(
            sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow().loc[
                "Preg", "NBC"
            ]
        )
    )
    return value


@component.add(
    name="Sober AUD Non after Giving Birth after Treatment Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_aud_preg_giving_birth_after_treatment_outflow": 2},
)
def sober_aud_non_after_giving_birth_after_treatment_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(
        sober_aud_preg_giving_birth_after_treatment_outflow().loc["Preg", "BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(
        sober_aud_preg_giving_birth_after_treatment_outflow().loc["Preg", "NBC"]
    )
    return value


@component.add(
    name="Sober AUD Non after Giving Birth Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "sober_aud_preg_giving_birth_outflow": 3,
        "sober_aud_miscarriage": 2,
        "sober_aud_nbc_to_bc_fraction_after_giving_birth": 2,
    },
)
def sober_aud_non_after_giving_birth_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(sober_aud_preg_giving_birth_outflow().loc["Preg", "BC"])
        + float(sober_aud_miscarriage().loc["Preg", "BC"])
        + float(sober_aud_preg_giving_birth_outflow().loc["Preg", "NBC"])
        * sober_aud_nbc_to_bc_fraction_after_giving_birth()
    )
    value.loc[["Non"], ["NBC"]] = float(
        sober_aud_preg_giving_birth_outflow().loc["Preg", "NBC"]
    ) * (1 - sober_aud_nbc_to_bc_fraction_after_giving_birth()) + float(
        sober_aud_miscarriage().loc["Preg", "NBC"]
    )
    return value


@component.add(
    name="Sober AUD Non Birth Control Use Behavior Change Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_aud_non_birth_control_use_behavior_change_outflow": 2},
)
def sober_aud_non_birth_control_use_behavior_change_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(
        sober_aud_non_birth_control_use_behavior_change_outflow().loc["Non", "NBC"]
    )
    value.loc[["Non"], ["NBC"]] = float(
        sober_aud_non_birth_control_use_behavior_change_outflow().loc["Non", "BC"]
    )
    return value


@component.add(
    name="Sober AUD Non Birth Control Use Behavior Change Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "sober_aud": 2,
        "sober_aud_bc_to_nbc_fraction": 1,
        "sober_aud_nbc_to_bc_fraction": 1,
    },
)
def sober_aud_non_birth_control_use_behavior_change_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(sober_aud().loc["Non", "BC"]) * sober_aud_bc_to_nbc_fraction()
    )
    value.loc[["Non"], ["NBC"]] = (
        float(sober_aud().loc["Non", "NBC"]) * sober_aud_nbc_to_bc_fraction()
    )
    return value


@component.add(
    name="Sober AUD Non to AUD Non after Giving Birth",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_aud_non_to_aud_non_after_giving_birth": 1,
        "_delayfixed_sober_aud_non_to_aud_non_after_giving_birth_1": 1,
    },
    other_deps={
        "_delayfixed_sober_aud_non_to_aud_non_after_giving_birth": {
            "initial": {
                "sober_aud_non_after_giving_birth_after_getting_pregnant_in_aud_inflow": 1,
                "aud_non_fraction_returning_to_drinking_after_birth": 1,
                "aud_non_time_spent_sober_after_giving_birth": 1,
            },
            "step": {
                "sober_aud_non_after_giving_birth_after_getting_pregnant_in_aud_inflow": 1,
                "aud_non_fraction_returning_to_drinking_after_birth": 1,
            },
        },
        "_delayfixed_sober_aud_non_to_aud_non_after_giving_birth_1": {
            "initial": {
                "sober_aud_non_after_giving_birth_after_getting_pregnant_in_aud_inflow": 1,
                "aud_non_fraction_returning_to_drinking_after_birth": 1,
                "aud_non_time_spent_sober_after_giving_birth": 1,
            },
            "step": {
                "sober_aud_non_after_giving_birth_after_getting_pregnant_in_aud_inflow": 1,
                "aud_non_fraction_returning_to_drinking_after_birth": 1,
            },
        },
    },
)
def sober_aud_non_to_aud_non_after_giving_birth():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        _delayfixed_sober_aud_non_to_aud_non_after_giving_birth().values
    )
    value.loc[["Non"], ["NBC"]] = (
        _delayfixed_sober_aud_non_to_aud_non_after_giving_birth_1().values
    )
    return value


_delayfixed_sober_aud_non_to_aud_non_after_giving_birth = DelayFixed(
    lambda: xr.DataArray(
        float(
            sober_aud_non_after_giving_birth_after_getting_pregnant_in_aud_inflow().loc[
                "Non", "BC"
            ]
        )
        * float(aud_non_fraction_returning_to_drinking_after_birth().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(aud_non_time_spent_sober_after_giving_birth().loc["BC"]),
    lambda: xr.DataArray(
        float(
            sober_aud_non_after_giving_birth_after_getting_pregnant_in_aud_inflow().loc[
                "Non", "BC"
            ]
        )
        * float(aud_non_fraction_returning_to_drinking_after_birth().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_aud_non_to_aud_non_after_giving_birth",
)

_delayfixed_sober_aud_non_to_aud_non_after_giving_birth_1 = DelayFixed(
    lambda: xr.DataArray(
        float(
            sober_aud_non_after_giving_birth_after_getting_pregnant_in_aud_inflow().loc[
                "Non", "NBC"
            ]
        )
        * float(aud_non_fraction_returning_to_drinking_after_birth().loc["NBC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(aud_non_time_spent_sober_after_giving_birth().loc["NBC"]),
    lambda: xr.DataArray(
        float(
            sober_aud_non_after_giving_birth_after_getting_pregnant_in_aud_inflow().loc[
                "Non", "NBC"
            ]
        )
        * float(aud_non_fraction_returning_to_drinking_after_birth().loc["NBC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_aud_non_to_aud_non_after_giving_birth_1",
)


@component.add(
    name="Sober AUD Non to NRD Non",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_aud": 2, "sober_aud_non_to_nrd_non_fraction": 2},
)
def sober_aud_non_to_nrd_non():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(sober_aud().loc["Non", "BC"]) * float(
        sober_aud_non_to_nrd_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(sober_aud().loc["Non", "NBC"]) * float(
        sober_aud_non_to_nrd_non_fraction().loc["NBC"]
    )
    return value


@component.add(
    name="Sober AUD Preg Getting Pregnant Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_aud_non_getting_pregnant_outflow": 2},
)
def sober_aud_preg_getting_pregnant_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = float(
        sober_aud_non_getting_pregnant_outflow().loc["Non", "BC"]
    )
    value.loc[["Preg"], ["NBC"]] = float(
        sober_aud_non_getting_pregnant_outflow().loc["Non", "NBC"]
    )
    return value


@component.add(
    name="Sober AUD Preg Giving Birth after Getting Pregnant in AUD and Transitioning to Sober Immediately Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow": 1,
        "_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow": {
            "initial": {
                "aud_preg_to_sober_aud_preg_immediately": 1,
                "time_to_give_birth": 1,
            },
            "step": {"aud_preg_to_sober_aud_preg_immediately": 1},
        },
        "_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow_1": {
            "initial": {
                "aud_preg_to_sober_aud_preg_immediately": 1,
                "time_to_give_birth": 1,
            },
            "step": {"aud_preg_to_sober_aud_preg_immediately": 1},
        },
    },
)
def sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow_1().values
    )
    return value


_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_to_sober_aud_preg_immediately().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(aud_preg_to_sober_aud_preg_immediately().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow",
)

_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_to_sober_aud_preg_immediately().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(aud_preg_to_sober_aud_preg_immediately().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow_1",
)


@component.add(
    name="Sober AUD Preg Giving Birth after Getting Pregnant in AUD and Transitioning to Sober with Delay Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow": 1,
        "_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow": {
            "initial": {
                "aud_preg_to_sober_aud_preg_with_delay": 1,
                "sober_aud_time_to_give_birth_after_getting_sober": 1,
            },
            "step": {"aud_preg_to_sober_aud_preg_with_delay": 1},
        },
        "_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow_1": {
            "initial": {
                "aud_preg_to_sober_aud_preg_with_delay": 1,
                "sober_aud_time_to_give_birth_after_getting_sober": 1,
            },
            "step": {"aud_preg_to_sober_aud_preg_with_delay": 1},
        },
    },
)
def sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow_1().values
    )
    return value


_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_to_sober_aud_preg_with_delay().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(sober_aud_time_to_give_birth_after_getting_sober().loc["BC"]),
    lambda: xr.DataArray(
        float(aud_preg_to_sober_aud_preg_with_delay().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow",
)

_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_to_sober_aud_preg_with_delay().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(sober_aud_time_to_give_birth_after_getting_sober().loc["NBC"]),
    lambda: xr.DataArray(
        float(aud_preg_to_sober_aud_preg_with_delay().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow_1",
)


@component.add(
    name="Sober AUD Preg Giving Birth after Treatment Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_aud_preg_giving_birth_after_treatment_outflow": 1,
        "_delayfixed_sober_aud_preg_giving_birth_after_treatment_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_sober_aud_preg_giving_birth_after_treatment_outflow": {
            "initial": {
                "aud_tx_preg_to_sober_aud_preg": 1,
                "aud_tx_preg_time_to_give_birth_after_leaving_treatment": 1,
            },
            "step": {"aud_tx_preg_to_sober_aud_preg": 1},
        },
        "_delayfixed_sober_aud_preg_giving_birth_after_treatment_outflow_1": {
            "initial": {
                "aud_tx_preg_to_sober_aud_preg": 1,
                "aud_tx_preg_time_to_give_birth_after_leaving_treatment": 1,
            },
            "step": {"aud_tx_preg_to_sober_aud_preg": 1},
        },
    },
)
def sober_aud_preg_giving_birth_after_treatment_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_sober_aud_preg_giving_birth_after_treatment_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_sober_aud_preg_giving_birth_after_treatment_outflow_1().values
    )
    return value


_delayfixed_sober_aud_preg_giving_birth_after_treatment_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(aud_tx_preg_to_sober_aud_preg().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(aud_tx_preg_time_to_give_birth_after_leaving_treatment().loc["BC"]),
    lambda: xr.DataArray(
        float(aud_tx_preg_to_sober_aud_preg().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_aud_preg_giving_birth_after_treatment_outflow",
)

_delayfixed_sober_aud_preg_giving_birth_after_treatment_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_tx_preg_to_sober_aud_preg().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(aud_tx_preg_time_to_give_birth_after_leaving_treatment().loc["NBC"]),
    lambda: xr.DataArray(
        float(aud_tx_preg_to_sober_aud_preg().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_aud_preg_giving_birth_after_treatment_outflow_1",
)


@component.add(
    name="Sober AUD Preg Giving Birth Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_aud_preg_giving_birth_outflow": 1,
        "_delayfixed_sober_aud_preg_giving_birth_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_sober_aud_preg_giving_birth_outflow": {
            "initial": {
                "sober_aud_preg_getting_pregnant_inflow": 1,
                "sober_aud_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "sober_aud_preg_getting_pregnant_inflow": 1,
                "sober_aud_giving_birth_fraction_data": 1,
            },
        },
        "_delayfixed_sober_aud_preg_giving_birth_outflow_1": {
            "initial": {
                "sober_aud_preg_getting_pregnant_inflow": 1,
                "sober_aud_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "sober_aud_preg_getting_pregnant_inflow": 1,
                "sober_aud_giving_birth_fraction_data": 1,
            },
        },
    },
)
def sober_aud_preg_giving_birth_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_sober_aud_preg_giving_birth_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_sober_aud_preg_giving_birth_outflow_1().values
    )
    return value


_delayfixed_sober_aud_preg_giving_birth_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(sober_aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(sober_aud_giving_birth_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(sober_aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(sober_aud_giving_birth_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_aud_preg_giving_birth_outflow",
)

_delayfixed_sober_aud_preg_giving_birth_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(sober_aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(sober_aud_giving_birth_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(sober_aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(sober_aud_giving_birth_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_aud_preg_giving_birth_outflow_1",
)


@component.add(
    name="Sober AUD Pregnancy Fraction Data",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_aud_pregnancy_fraction_data"},
)
def sober_aud_pregnancy_fraction_data():
    return _data_sober_aud_pregnancy_fraction_data(time())


_data_sober_aud_pregnancy_fraction_data = TabData(
    "Sober AUD Pregnancy Fraction Data",
    "sober_aud_pregnancy_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober AUD Time to Give Birth after Getting Sober",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "time_to_give_birth": 2,
        "aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock": 2,
    },
)
def sober_aud_time_to_give_birth_after_getting_sober():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = time_to_give_birth() - float(
        aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock().loc[
            "BC"
        ]
    )
    value.loc[["NBC"]] = time_to_give_birth() - float(
        aud_preg_time_spent_in_drinking_stock_before_transitioning_to_sober_stock().loc[
            "NBC"
        ]
    )
    return value


@component.add(
    name="Sober NRD Aging Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_nrd_aging_out_proportion"},
)
def sober_nrd_aging_out_proportion():
    return _data_sober_nrd_aging_out_proportion(time())


_data_sober_nrd_aging_out_proportion = TabData(
    "Sober NRD Aging Out Proportion",
    "sober_nrd_aging_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober NRD BC to NBC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_nrd_bc_to_nbc_fraction():
    return 0.0719808


@component.add(
    name="Sober NRD Death Rate",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_nrd_death_rate"},
)
def sober_nrd_death_rate():
    return _data_sober_nrd_death_rate(time())


_data_sober_nrd_death_rate = TabData(
    "Sober NRD Death Rate",
    "sober_nrd_death_rate",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober NRD Giving Birth Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_nrd_giving_birth_fraction_data"},
)
def sober_nrd_giving_birth_fraction_data():
    return _data_sober_nrd_giving_birth_fraction_data(time())


_data_sober_nrd_giving_birth_fraction_data = TabData(
    "Sober NRD Giving Birth Fraction Data",
    "sober_nrd_giving_birth_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober NRD Miscarriage Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_nrd_miscarriage_fraction_data"},
)
def sober_nrd_miscarriage_fraction_data():
    return _data_sober_nrd_miscarriage_fraction_data(time())


_data_sober_nrd_miscarriage_fraction_data = TabData(
    "Sober NRD Miscarriage Fraction Data",
    "sober_nrd_miscarriage_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober NRD Moving In Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_nrd_moving_in_proportion"},
)
def sober_nrd_moving_in_proportion():
    return _data_sober_nrd_moving_in_proportion(time())


_data_sober_nrd_moving_in_proportion = TabData(
    "Sober NRD Moving In Proportion",
    "sober_nrd_moving_in_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober NRD Moving Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_nrd_moving_out_proportion"},
)
def sober_nrd_moving_out_proportion():
    return _data_sober_nrd_moving_out_proportion(time())


_data_sober_nrd_moving_out_proportion = TabData(
    "Sober NRD Moving Out Proportion",
    "sober_nrd_moving_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober NRD NBC to BC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_nrd_nbc_to_bc_fraction():
    return 0.173735


@component.add(
    name="Sober NRD NBC to BC Fraction after Giving Birth",
    units="Dmnl",
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_nrd_nbc_to_bc_fraction_after_giving_birth():
    return 0.85


@component.add(
    name="Sober NRD Non after Giving Birth after Getting Pregnant in NRD Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow": 3,
        "sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow": 3,
        "nrd_nbc_to_bc_fraction_after_giving_birth": 2,
    },
)
def sober_nrd_non_after_giving_birth_after_getting_pregnant_in_nrd_inflow():
    """
    Sober NRD Preg Giving Birth after Getting Pregnant in NRD Outflow[Preg,NBC]*(1-NRD Non Fraction Returning to Drinking After Birth[NBC])
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(
            sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow().loc[
                "Preg", "BC"
            ]
        )
        + float(
            sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow().loc[
                "Preg", "BC"
            ]
        )
        + (
            float(
                sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow().loc[
                    "Preg", "NBC"
                ]
            )
            + float(
                sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow().loc[
                    "Preg", "NBC"
                ]
            )
        )
        * nrd_nbc_to_bc_fraction_after_giving_birth()
    )
    value.loc[["Non"], ["NBC"]] = (
        float(
            sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow().loc[
                "Preg", "NBC"
            ]
        )
        + float(
            sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow().loc[
                "Preg", "NBC"
            ]
        )
    ) * (1 - nrd_nbc_to_bc_fraction_after_giving_birth())
    return value


@component.add(
    name="Sober NRD Non Birth Control Use Behavior Change Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_nrd_non_birth_control_use_behavior_change_outflow": 2},
)
def sober_nrd_non_birth_control_use_behavior_change_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(
        sober_nrd_non_birth_control_use_behavior_change_outflow().loc["Non", "NBC"]
    )
    value.loc[["Non"], ["NBC"]] = float(
        sober_nrd_non_birth_control_use_behavior_change_outflow().loc["Non", "BC"]
    )
    return value


@component.add(
    name="Sober NRD Non Birth Control Use Behavior Change Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "sober_nrd": 2,
        "sober_nrd_bc_to_nbc_fraction": 1,
        "sober_nrd_nbc_to_bc_fraction": 1,
    },
)
def sober_nrd_non_birth_control_use_behavior_change_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(sober_nrd().loc["Non", "BC"]) * sober_nrd_bc_to_nbc_fraction()
    )
    value.loc[["Non"], ["NBC"]] = (
        float(sober_nrd().loc["Non", "NBC"]) * sober_nrd_nbc_to_bc_fraction()
    )
    return value


@component.add(
    name="Sober NRD Non to NRD Non after Giving Birth",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_nrd_non_to_nrd_non_after_giving_birth": 1,
        "_delayfixed_sober_nrd_non_to_nrd_non_after_giving_birth_1": 1,
    },
    other_deps={
        "_delayfixed_sober_nrd_non_to_nrd_non_after_giving_birth": {
            "initial": {
                "sober_nrd_non_after_giving_birth_after_getting_pregnant_in_nrd_inflow": 1,
                "nrd_non_fraction_returning_to_drinking_after_birth": 1,
                "nrd_non_time_spent_sober_after_giving_birth": 1,
            },
            "step": {
                "sober_nrd_non_after_giving_birth_after_getting_pregnant_in_nrd_inflow": 1,
                "nrd_non_fraction_returning_to_drinking_after_birth": 1,
            },
        },
        "_delayfixed_sober_nrd_non_to_nrd_non_after_giving_birth_1": {
            "initial": {
                "sober_nrd_non_after_giving_birth_after_getting_pregnant_in_nrd_inflow": 1,
                "nrd_non_fraction_returning_to_drinking_after_birth": 1,
                "nrd_non_time_spent_sober_after_giving_birth": 1,
            },
            "step": {
                "sober_nrd_non_after_giving_birth_after_getting_pregnant_in_nrd_inflow": 1,
                "nrd_non_fraction_returning_to_drinking_after_birth": 1,
            },
        },
    },
)
def sober_nrd_non_to_nrd_non_after_giving_birth():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        _delayfixed_sober_nrd_non_to_nrd_non_after_giving_birth().values
    )
    value.loc[["Non"], ["NBC"]] = (
        _delayfixed_sober_nrd_non_to_nrd_non_after_giving_birth_1().values
    )
    return value


_delayfixed_sober_nrd_non_to_nrd_non_after_giving_birth = DelayFixed(
    lambda: xr.DataArray(
        float(
            sober_nrd_non_after_giving_birth_after_getting_pregnant_in_nrd_inflow().loc[
                "Non", "BC"
            ]
        )
        * float(nrd_non_fraction_returning_to_drinking_after_birth().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(nrd_non_time_spent_sober_after_giving_birth().loc["BC"]),
    lambda: xr.DataArray(
        float(
            sober_nrd_non_after_giving_birth_after_getting_pregnant_in_nrd_inflow().loc[
                "Non", "BC"
            ]
        )
        * float(nrd_non_fraction_returning_to_drinking_after_birth().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_nrd_non_to_nrd_non_after_giving_birth",
)

_delayfixed_sober_nrd_non_to_nrd_non_after_giving_birth_1 = DelayFixed(
    lambda: xr.DataArray(
        float(
            sober_nrd_non_after_giving_birth_after_getting_pregnant_in_nrd_inflow().loc[
                "Non", "NBC"
            ]
        )
        * float(nrd_non_fraction_returning_to_drinking_after_birth().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(nrd_non_time_spent_sober_after_giving_birth().loc["NBC"]),
    lambda: xr.DataArray(
        float(
            sober_nrd_non_after_giving_birth_after_getting_pregnant_in_nrd_inflow().loc[
                "Non", "NBC"
            ]
        )
        * float(nrd_non_fraction_returning_to_drinking_after_birth().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_nrd_non_to_nrd_non_after_giving_birth_1",
)


@component.add(
    name="Sober NRD Preg Getting Pregnant Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_nrd_non_getting_pregnant_outflow": 2},
)
def sober_nrd_preg_getting_pregnant_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = float(
        sober_nrd_non_getting_pregnant_outflow().loc["Non", "BC"]
    )
    value.loc[["Preg"], ["NBC"]] = float(
        sober_nrd_non_getting_pregnant_outflow().loc["Non", "NBC"]
    )
    return value


@component.add(
    name="Sober NRD Preg Giving Birth after Getting Pregnant in NRD and Transitioning to Sober Immediately Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow": 1,
        "_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow": {
            "initial": {
                "nrd_preg_to_sober_nrd_preg_immediately": 1,
                "time_to_give_birth": 1,
            },
            "step": {"nrd_preg_to_sober_nrd_preg_immediately": 1},
        },
        "_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow_1": {
            "initial": {
                "nrd_preg_to_sober_nrd_preg_immediately": 1,
                "time_to_give_birth": 1,
            },
            "step": {"nrd_preg_to_sober_nrd_preg_immediately": 1},
        },
    },
)
def sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow_1().values
    )
    return value


_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(nrd_preg_to_sober_nrd_preg_immediately().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(nrd_preg_to_sober_nrd_preg_immediately().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow",
)

_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(nrd_preg_to_sober_nrd_preg_immediately().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(nrd_preg_to_sober_nrd_preg_immediately().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow_1",
)


@component.add(
    name="Sober NRD Preg Giving Birth after Getting Pregnant in NRD and Transitioning to Sober with Delay Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow": 1,
        "_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow": {
            "initial": {
                "nrd_preg_to_sober_nrd_preg_with_delay": 1,
                "sober_nrd_time_to_give_birth_after_getting_sober": 1,
            },
            "step": {"nrd_preg_to_sober_nrd_preg_with_delay": 1},
        },
        "_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow_1": {
            "initial": {
                "nrd_preg_to_sober_nrd_preg_with_delay": 1,
                "sober_nrd_time_to_give_birth_after_getting_sober": 1,
            },
            "step": {"nrd_preg_to_sober_nrd_preg_with_delay": 1},
        },
    },
)
def sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow_1().values
    )
    return value


_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(nrd_preg_to_sober_nrd_preg_with_delay().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(sober_nrd_time_to_give_birth_after_getting_sober().loc["BC"]),
    lambda: xr.DataArray(
        float(nrd_preg_to_sober_nrd_preg_with_delay().loc["Preg", "BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow",
)

_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(nrd_preg_to_sober_nrd_preg_with_delay().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(sober_nrd_time_to_give_birth_after_getting_sober().loc["NBC"]),
    lambda: xr.DataArray(
        float(nrd_preg_to_sober_nrd_preg_with_delay().loc["Preg", "NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow_1",
)


@component.add(
    name="Sober NRD Preg Giving Birth Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_nrd_preg_giving_birth_outflow": 1,
        "_delayfixed_sober_nrd_preg_giving_birth_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_sober_nrd_preg_giving_birth_outflow": {
            "initial": {
                "sober_nrd_preg_getting_pregnant_inflow": 1,
                "sober_nrd_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "sober_nrd_preg_getting_pregnant_inflow": 1,
                "sober_nrd_giving_birth_fraction_data": 1,
            },
        },
        "_delayfixed_sober_nrd_preg_giving_birth_outflow_1": {
            "initial": {
                "sober_nrd_preg_getting_pregnant_inflow": 1,
                "sober_nrd_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "sober_nrd_preg_getting_pregnant_inflow": 1,
                "sober_nrd_giving_birth_fraction_data": 1,
            },
        },
    },
)
def sober_nrd_preg_giving_birth_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_sober_nrd_preg_giving_birth_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_sober_nrd_preg_giving_birth_outflow_1().values
    )
    return value


_delayfixed_sober_nrd_preg_giving_birth_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(sober_nrd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(sober_nrd_giving_birth_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(sober_nrd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(sober_nrd_giving_birth_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_nrd_preg_giving_birth_outflow",
)

_delayfixed_sober_nrd_preg_giving_birth_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(sober_nrd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(sober_nrd_giving_birth_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(sober_nrd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(sober_nrd_giving_birth_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_nrd_preg_giving_birth_outflow_1",
)


@component.add(
    name="Sober NRD Pregnancy Fraction Data",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_nrd_pregnancy_fraction_data"},
)
def sober_nrd_pregnancy_fraction_data():
    return _data_sober_nrd_pregnancy_fraction_data(time())


_data_sober_nrd_pregnancy_fraction_data = TabData(
    "Sober NRD Pregnancy Fraction Data",
    "sober_nrd_pregnancy_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober NRD Time to Give Birth after Getting Sober",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"time_to_give_birth": 2, "nrd_preg_time_spent_in_drinking_stock": 2},
)
def sober_nrd_time_to_give_birth_after_getting_sober():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = time_to_give_birth() - float(
        nrd_preg_time_spent_in_drinking_stock().loc["BC"]
    )
    value.loc[["NBC"]] = time_to_give_birth() - float(
        nrd_preg_time_spent_in_drinking_stock().loc["NBC"]
    )
    return value


@component.add(
    name="Sober RD Aging Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_rd_aging_out_proportion"},
)
def sober_rd_aging_out_proportion():
    return _data_sober_rd_aging_out_proportion(time())


_data_sober_rd_aging_out_proportion = TabData(
    "Sober RD Aging Out Proportion",
    "sober_rd_aging_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober RD BC to NBC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_rd_bc_to_nbc_fraction():
    return 0.15


@component.add(
    name="Sober RD Death Rate",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_rd_death_rate"},
)
def sober_rd_death_rate():
    return _data_sober_rd_death_rate(time())


_data_sober_rd_death_rate = TabData(
    "Sober RD Death Rate",
    "sober_rd_death_rate",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober RD Giving Birth Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_rd_giving_birth_fraction_data"},
)
def sober_rd_giving_birth_fraction_data():
    return _data_sober_rd_giving_birth_fraction_data(time())


_data_sober_rd_giving_birth_fraction_data = TabData(
    "Sober RD Giving Birth Fraction Data",
    "sober_rd_giving_birth_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober RD Miscarriage Fraction Data",
    units="Dmnl",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_rd_miscarriage_fraction_data"},
)
def sober_rd_miscarriage_fraction_data():
    return _data_sober_rd_miscarriage_fraction_data(time())


_data_sober_rd_miscarriage_fraction_data = TabData(
    "Sober RD Miscarriage Fraction Data",
    "sober_rd_miscarriage_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober RD Moving In Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_rd_moving_in_proportion"},
)
def sober_rd_moving_in_proportion():
    return _data_sober_rd_moving_in_proportion(time())


_data_sober_rd_moving_in_proportion = TabData(
    "Sober RD Moving In Proportion",
    "sober_rd_moving_in_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober RD Moving Out Proportion",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_rd_moving_out_proportion"},
)
def sober_rd_moving_out_proportion():
    return _data_sober_rd_moving_out_proportion(time())


_data_sober_rd_moving_out_proportion = TabData(
    "Sober RD Moving Out Proportion",
    "sober_rd_moving_out_proportion",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober RD NBC to BC Fraction",
    units="1/Year",
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_rd_nbc_to_bc_fraction():
    return 0.133951


@component.add(
    name="Sober RD NBC to BC Fraction after Giving Birth",
    units="Dmnl",
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_rd_nbc_to_bc_fraction_after_giving_birth():
    return 0.85


@component.add(
    name="Sober RD Non after Giving Birth after Getting Pregnant in RD Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow": 3,
        "fraction_of_rd_pregnant_transitioning_to_sober_with_delay": 3,
        "rd_nbc_to_bc_fraction_after_giving_birth": 2,
    },
)
def sober_rd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(
            sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow().loc[
                "Preg", "BC"
            ]
        )
        * (
            1
            - float(
                fraction_of_rd_pregnant_transitioning_to_sober_with_delay().loc["BC"]
            )
        )
        + float(
            sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow().loc[
                "Preg", "NBC"
            ]
        )
        * (
            1
            - float(
                fraction_of_rd_pregnant_transitioning_to_sober_with_delay().loc["NBC"]
            )
        )
        * rd_nbc_to_bc_fraction_after_giving_birth()
    )
    value.loc[["Non"], ["NBC"]] = (
        float(
            sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow().loc[
                "Preg", "NBC"
            ]
        )
        * (
            1
            - float(
                fraction_of_rd_pregnant_transitioning_to_sober_with_delay().loc["NBC"]
            )
        )
        * (1 - rd_nbc_to_bc_fraction_after_giving_birth())
    )
    return value


@component.add(
    name="Sober RD Non after Giving Birth Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "sober_rd_preg_giving_birth_outflow": 3,
        "sober_rd_miscarriage": 2,
        "sober_rd_nbc_to_bc_fraction_after_giving_birth": 2,
    },
)
def sober_rd_non_after_giving_birth_inflow():
    """
    RD Preg Giving Birth Outflow[Preg,BC]+RD Miscarriage[Preg,BC]+RD Preg Giving Birth Outflow[Preg,NBC]*RD BCBehavior Change RD Preg Giving Birth Outflow[Preg,NBC]*(1-RD BCBehavior Change)+RD Miscarriage[Preg,NBC]
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(sober_rd_preg_giving_birth_outflow().loc["Preg", "BC"])
        + float(sober_rd_miscarriage().loc["Preg", "BC"])
        + float(sober_rd_preg_giving_birth_outflow().loc["Preg", "NBC"])
        * sober_rd_nbc_to_bc_fraction_after_giving_birth()
    )
    value.loc[["Non"], ["NBC"]] = float(
        sober_rd_preg_giving_birth_outflow().loc["Preg", "NBC"]
    ) * (1 - sober_rd_nbc_to_bc_fraction_after_giving_birth()) + float(
        sober_rd_miscarriage().loc["Preg", "NBC"]
    )
    return value


@component.add(
    name="Sober RD Non Birth Control Use Behavior Change Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_rd_non_birth_control_use_behavior_change_outflow": 2},
)
def sober_rd_non_birth_control_use_behavior_change_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(
        sober_rd_non_birth_control_use_behavior_change_outflow().loc["Non", "NBC"]
    )
    value.loc[["Non"], ["NBC"]] = float(
        sober_rd_non_birth_control_use_behavior_change_outflow().loc["Non", "BC"]
    )
    return value


@component.add(
    name="Sober RD Non Birth Control Use Behavior Change Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "sober_rd": 2,
        "sober_rd_bc_to_nbc_fraction": 1,
        "sober_rd_nbc_to_bc_fraction": 1,
    },
)
def sober_rd_non_birth_control_use_behavior_change_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(sober_rd().loc["Non", "BC"]) * sober_rd_bc_to_nbc_fraction()
    )
    value.loc[["Non"], ["NBC"]] = (
        float(sober_rd().loc["Non", "NBC"]) * sober_rd_nbc_to_bc_fraction()
    )
    return value


@component.add(
    name="Sober RD Non to NRD Non",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_rd": 2, "sober_rd_non_to_nrd_non_fraction": 2},
)
def sober_rd_non_to_nrd_non():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(sober_rd().loc["Non", "BC"]) * float(
        sober_rd_non_to_nrd_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(sober_rd().loc["Non", "NBC"]) * float(
        sober_rd_non_to_nrd_non_fraction().loc["NBC"]
    )
    return value


@component.add(
    name="Sober RD Preg Getting Pregnant Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_rd_non_getting_pregnant_outflow": 2},
)
def sober_rd_preg_getting_pregnant_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = float(
        sober_rd_non_getting_pregnant_outflow().loc["Non", "BC"]
    )
    value.loc[["Preg"], ["NBC"]] = float(
        sober_rd_non_getting_pregnant_outflow().loc["Non", "NBC"]
    )
    return value


@component.add(
    name="Sober RD Preg Giving Birth after Getting Pregnant in RD Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow": 1,
        "_delayfixed_sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow": {
            "initial": {
                "rd_preg_to_sober_rd_preg_with_delay": 1,
                "sober_rd_time_to_give_birth_after_getting_sober": 1,
            },
            "step": {"rd_preg_to_sober_rd_preg_with_delay": 1},
        },
        "_delayfixed_sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow_1": {
            "initial": {
                "rd_preg_to_sober_rd_preg_with_delay": 1,
                "sober_rd_time_to_give_birth_after_getting_sober": 1,
            },
            "step": {"rd_preg_to_sober_rd_preg_with_delay": 1},
        },
    },
)
def sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow_1().values
    )
    return value


_delayfixed_sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow = (
    DelayFixed(
        lambda: xr.DataArray(
            float(rd_preg_to_sober_rd_preg_with_delay().loc["Preg", "BC"]),
            {"Women": ["Preg"], "BCBehavior": ["BC"]},
            ["Women", "BCBehavior"],
        ),
        lambda: float(sober_rd_time_to_give_birth_after_getting_sober().loc["BC"]),
        lambda: xr.DataArray(
            float(rd_preg_to_sober_rd_preg_with_delay().loc["Preg", "BC"]),
            {"Women": ["Preg"], "BCBehavior": ["BC"]},
            ["Women", "BCBehavior"],
        ),
        time_step,
        "_delayfixed_sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow",
    )
)

_delayfixed_sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow_1 = (
    DelayFixed(
        lambda: xr.DataArray(
            float(rd_preg_to_sober_rd_preg_with_delay().loc["Preg", "NBC"]),
            {"Women": ["Preg"], "BCBehavior": ["NBC"]},
            ["Women", "BCBehavior"],
        ),
        lambda: float(sober_rd_time_to_give_birth_after_getting_sober().loc["NBC"]),
        lambda: xr.DataArray(
            float(rd_preg_to_sober_rd_preg_with_delay().loc["Preg", "NBC"]),
            {"Women": ["Preg"], "BCBehavior": ["NBC"]},
            ["Women", "BCBehavior"],
        ),
        time_step,
        "_delayfixed_sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow_1",
    )
)


@component.add(
    name="Sober RD Preg Giving Birth Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_rd_preg_giving_birth_outflow": 1,
        "_delayfixed_sober_rd_preg_giving_birth_outflow_1": 1,
    },
    other_deps={
        "_delayfixed_sober_rd_preg_giving_birth_outflow": {
            "initial": {
                "sober_rd_preg_getting_pregnant_inflow": 1,
                "sober_rd_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "sober_rd_preg_getting_pregnant_inflow": 1,
                "sober_rd_giving_birth_fraction_data": 1,
            },
        },
        "_delayfixed_sober_rd_preg_giving_birth_outflow_1": {
            "initial": {
                "sober_rd_preg_getting_pregnant_inflow": 1,
                "sober_rd_giving_birth_fraction_data": 1,
                "time_to_give_birth": 1,
            },
            "step": {
                "sober_rd_preg_getting_pregnant_inflow": 1,
                "sober_rd_giving_birth_fraction_data": 1,
            },
        },
    },
)
def sober_rd_preg_giving_birth_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_sober_rd_preg_giving_birth_outflow().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_sober_rd_preg_giving_birth_outflow_1().values
    )
    return value


_delayfixed_sober_rd_preg_giving_birth_outflow = DelayFixed(
    lambda: xr.DataArray(
        float(sober_rd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(sober_rd_giving_birth_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(sober_rd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(sober_rd_giving_birth_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_rd_preg_giving_birth_outflow",
)

_delayfixed_sober_rd_preg_giving_birth_outflow_1 = DelayFixed(
    lambda: xr.DataArray(
        float(sober_rd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(sober_rd_giving_birth_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: time_to_give_birth(),
    lambda: xr.DataArray(
        float(sober_rd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(sober_rd_giving_birth_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_rd_preg_giving_birth_outflow_1",
)


@component.add(
    name="Sober RD Pregnancy Fraction Data",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_sober_rd_pregnancy_fraction_data"},
)
def sober_rd_pregnancy_fraction_data():
    return _data_sober_rd_pregnancy_fraction_data(time())


_data_sober_rd_pregnancy_fraction_data = TabData(
    "Sober RD Pregnancy Fraction Data",
    "sober_rd_pregnancy_fraction_data",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="Sober RD Time to Give Birth after Getting Sober",
    units="Year",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"time_to_give_birth": 1, "rd_preg_time_spent_in_drinking_stock": 1},
)
def sober_rd_time_to_give_birth_after_getting_sober():
    return time_to_give_birth() - rd_preg_time_spent_in_drinking_stock()


@component.add(
    name="Sum Fraction of NonPreg Completers",
    units="1",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sum_fraction_of_nonpreg_completers_by_subs": 2},
)
def sum_fraction_of_nonpreg_completers():
    return float(sum_fraction_of_nonpreg_completers_by_subs().loc["BC"]) + float(
        sum_fraction_of_nonpreg_completers_by_subs().loc["NBC"]
    )


@component.add(
    name="Sum Fraction of NonPreg Completers by Subs",
    units="1",
    subscripts=["BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "fraction_of_aud_tx_nonpreg_completers_to_nrd_non": 2,
        "fraction_of_aud_tx_nonpreg_completers_to_rd_non": 2,
        "fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non": 2,
    },
)
def sum_fraction_of_nonpreg_completers_by_subs():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = (
        float(fraction_of_aud_tx_nonpreg_completers_to_nrd_non().loc["BC"])
        + float(fraction_of_aud_tx_nonpreg_completers_to_rd_non().loc["BC"])
        + float(fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non().loc["BC"])
    )
    value.loc[["NBC"]] = (
        float(fraction_of_aud_tx_nonpreg_completers_to_nrd_non().loc["NBC"])
        + float(fraction_of_aud_tx_nonpreg_completers_to_rd_non().loc["NBC"])
        + float(fraction_of_aud_tx_nonpreg_completers_to_sober_aud_non().loc["NBC"])
    )
    return value


@component.add(
    name="Time to Give Birth", units="Year", comp_type="Constant", comp_subtype="Normal"
)
def time_to_give_birth():
    return 0.75


@component.add(
    name="Sober NRD Aging or Moving Out",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "sober_nrd": 1,
        "sober_nrd_death_rate": 1,
        "sober_nrd_aging_out_proportion": 1,
        "sober_nrd_moving_out_proportion": 1,
        "sober_nrd_aging_or_moving_out_uncertainty": 1,
    },
)
def sober_nrd_aging_or_moving_out():
    return (
        sober_nrd().loc["Non", :].reset_coords(drop=True)
        * (
            sober_nrd_aging_out_proportion()
            + sober_nrd_death_rate()
            + sober_nrd_moving_out_proportion()
        )
        * (1 + sober_nrd_aging_or_moving_out_uncertainty())
    ).expand_dims({"Women": ["Non"]}, 0)


@component.add(
    name="ND Non to NRD Non",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "nd": 1,
        "nd_to_nrd_fractional_rate": 1,
        "nd_non_to_nrd_non_uncertainty": 1,
    },
)
def nd_non_to_nrd_non():
    return (
        nd().loc["Non", :].reset_coords(drop=True)
        * nd_to_nrd_fractional_rate()
        * (1 + nd_non_to_nrd_non_uncertainty())
    ).expand_dims({"Women": ["Non"]}, 0)


@component.add(
    name="AUD",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_aud": 1, "_integ_aud_1": 1},
    other_deps={
        "_integ_aud": {
            "initial": {"initial_aud": 1},
            "step": {
                "aud_aging_and_moving_in": 1,
                "aud_aging_out": 1,
                "aud_non_after_giving_birth_after_treatment_inflow": 1,
                "aud_non_after_giving_birth_inflow": 1,
                "aud_non_birth_control_use_behavior_change_inflow": 1,
                "aud_non_birth_control_use_behavior_change_outflow": 1,
                "aud_non_getting_pregnant_outflow": 1,
                "aud_non_to_nrd_non_outflow": 1,
                "aud_non_to_rd_non": 1,
                "aud_non_to_sober_aud_non_outflow": 1,
                "aud_tx_non_to_aud_non_inflow": 1,
                "rd_non_to_aud_non": 1,
                "sober_aud_non_to_aud_non": 1,
                "sober_aud_non_to_aud_non_after_giving_birth": 1,
            },
        },
        "_integ_aud_1": {
            "initial": {"initial_aud": 1},
            "step": {
                "aud_miscarriage": 1,
                "aud_preg_getting_pregnant_inflow": 1,
                "aud_preg_giving_birth_after_treatment_outflow": 1,
                "aud_preg_giving_birth_outflow": 1,
                "aud_preg_to_aud_tx_preg_outflow": 1,
                "aud_preg_to_sober_aud_preg_immediately": 1,
                "aud_preg_to_sober_aud_preg_with_delay": 1,
                "aud_tx_preg_to_aud_preg": 1,
            },
        },
    },
)
def aud():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], :] = _integ_aud().values
    value.loc[["Preg"], :] = _integ_aud_1().values
    return value


_integ_aud = Integ(
    lambda: (
        aud_aging_and_moving_in().loc["Non", :].reset_coords(drop=True)
        - aud_aging_out().loc["Non", :].reset_coords(drop=True)
        + aud_non_after_giving_birth_after_treatment_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        + aud_non_after_giving_birth_inflow().loc["Non", :].reset_coords(drop=True)
        + aud_non_birth_control_use_behavior_change_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        - aud_non_birth_control_use_behavior_change_outflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        - aud_non_getting_pregnant_outflow().loc["Non", :].reset_coords(drop=True)
        - aud_non_to_nrd_non_outflow().loc["Non", :].reset_coords(drop=True)
        - aud_non_to_rd_non().loc["Non", :].reset_coords(drop=True)
        - aud_non_to_sober_aud_non_outflow().loc["Non", :].reset_coords(drop=True)
        + aud_tx_non_to_aud_non_inflow().loc["Non", :].reset_coords(drop=True)
        + rd_non_to_aud_non().loc["Non", :].reset_coords(drop=True)
        + sober_aud_non_to_aud_non().loc["Non", :].reset_coords(drop=True)
        + sober_aud_non_to_aud_non_after_giving_birth()
        .loc["Non", :]
        .reset_coords(drop=True)
    ).expand_dims({"Women": ["Non"]}, 0),
    lambda: initial_aud()
    .loc["Non", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Non"]}, 0),
    "_integ_aud",
)

_integ_aud_1 = Integ(
    lambda: (
        -aud_miscarriage().loc["Preg", :].reset_coords(drop=True)
        + aud_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        - aud_preg_giving_birth_after_treatment_outflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - aud_preg_giving_birth_outflow().loc["Preg", :].reset_coords(drop=True)
        - aud_preg_to_aud_tx_preg_outflow().loc["Preg", :].reset_coords(drop=True)
        - aud_preg_to_sober_aud_preg_immediately()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - aud_preg_to_sober_aud_preg_with_delay().loc["Preg", :].reset_coords(drop=True)
        + aud_tx_preg_to_aud_preg().loc["Preg", :].reset_coords(drop=True)
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: initial_aud()
    .loc["Preg", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Preg"]}, 0),
    "_integ_aud_1",
)


@component.add(
    name="RD",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_rd": 1, "_integ_rd_1": 1},
    other_deps={
        "_integ_rd": {
            "initial": {"initial_rd": 1},
            "step": {
                "aud_non_to_rd_non": 1,
                "aud_tx_non_to_rd_non_inflow": 1,
                "nd_non_to_rd_non": 1,
                "nrd_non_to_rd_non": 1,
                "rd_aging_and_moving_in": 1,
                "rd_aging_out": 1,
                "rd_non_after_giving_birth_inflow": 1,
                "rd_non_birth_control_use_behavior_change_inflow": 1,
                "rd_non_birth_control_use_behavior_change_outflow": 1,
                "rd_non_getting_pregnant_outflow": 1,
                "rd_non_to_aud_non": 1,
                "rd_non_to_nrd_non_outflow": 1,
                "rd_non_to_sober_rd_non_outflow": 1,
                "sober_aud_non_to_rd_non": 1,
                "sober_rd_non_to_rd_non": 1,
                "sober_rd_non_to_rd_non_after_giving_birth": 1,
            },
        },
        "_integ_rd_1": {
            "initial": {"initial_rd": 1},
            "step": {
                "rd_miscarriage": 1,
                "rd_preg_getting_pregnant_inflow": 1,
                "rd_preg_giving_birth_outflow": 1,
                "rd_preg_to_nrd_preg_with_delay": 1,
                "rd_preg_to_sober_rd_preg_with_delay": 1,
            },
        },
    },
)
def rd():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], :] = _integ_rd().values
    value.loc[["Preg"], :] = _integ_rd_1().values
    return value


_integ_rd = Integ(
    lambda: (
        aud_non_to_rd_non().loc["Non", :].reset_coords(drop=True)
        + aud_tx_non_to_rd_non_inflow().loc["Non", :].reset_coords(drop=True)
        + nd_non_to_rd_non().loc["Non", :].reset_coords(drop=True)
        + nrd_non_to_rd_non().loc["Non", :].reset_coords(drop=True)
        + rd_aging_and_moving_in().loc["Non", :].reset_coords(drop=True)
        - rd_aging_out().loc["Non", :].reset_coords(drop=True)
        + rd_non_after_giving_birth_inflow().loc["Non", :].reset_coords(drop=True)
        + rd_non_birth_control_use_behavior_change_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        - rd_non_birth_control_use_behavior_change_outflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        - rd_non_getting_pregnant_outflow().loc["Non", :].reset_coords(drop=True)
        - rd_non_to_aud_non().loc["Non", :].reset_coords(drop=True)
        - rd_non_to_nrd_non_outflow().loc["Non", :].reset_coords(drop=True)
        - rd_non_to_sober_rd_non_outflow().loc["Non", :].reset_coords(drop=True)
        + sober_aud_non_to_rd_non().loc["Non", :].reset_coords(drop=True)
        + sober_rd_non_to_rd_non().loc["Non", :].reset_coords(drop=True)
        + sober_rd_non_to_rd_non_after_giving_birth()
        .loc["Non", :]
        .reset_coords(drop=True)
    ).expand_dims({"Women": ["Non"]}, 0),
    lambda: initial_rd()
    .loc["Non", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Non"]}, 0),
    "_integ_rd",
)

_integ_rd_1 = Integ(
    lambda: (
        -rd_miscarriage().loc["Preg", :].reset_coords(drop=True)
        + rd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        - rd_preg_giving_birth_outflow().loc["Preg", :].reset_coords(drop=True)
        - rd_preg_to_nrd_preg_with_delay().loc["Preg", :].reset_coords(drop=True)
        - rd_preg_to_sober_rd_preg_with_delay().loc["Preg", :].reset_coords(drop=True)
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: initial_rd()
    .loc["Preg", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Preg"]}, 0),
    "_integ_rd_1",
)


@component.add(
    name="NRD",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_nrd": 1, "_integ_nrd_1": 1},
    other_deps={
        "_integ_nrd": {
            "initial": {"initial_nrd": 1},
            "step": {
                "aud_non_to_nrd_non_inflow": 1,
                "aud_tx_non_to_nrd_non_inflow": 1,
                "nd_non_to_nrd_non": 1,
                "nrd_aging_and_moving_in": 1,
                "nrd_aging_out": 1,
                "nrd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow": 1,
                "nrd_non_after_giving_birth_inflow": 1,
                "nrd_non_birth_control_use_behavior_change_inflow": 1,
                "nrd_non_birth_control_use_behavior_change_outflow": 1,
                "nrd_non_getting_pregnant_outflow": 1,
                "nrd_non_to_rd_non": 1,
                "nrd_non_to_sober_nrd_non": 1,
                "rd_non_to_nrd_non_inflow": 1,
                "sober_aud_non_to_nrd_non": 1,
                "sober_nrd_non_to_nrd_non": 1,
                "sober_nrd_non_to_nrd_non_after_giving_birth": 1,
                "sober_rd_non_to_nrd_non": 1,
            },
        },
        "_integ_nrd_1": {
            "initial": {"initial_nrd": 1},
            "step": {
                "nrd_miscarriage": 1,
                "nrd_preg_getting_pregnant_inflow": 1,
                "nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow": 1,
                "nrd_preg_giving_birth_outflow": 1,
                "nrd_preg_to_sober_nrd_preg_immediately": 1,
                "nrd_preg_to_sober_nrd_preg_with_delay": 1,
                "rd_preg_to_nrd_preg_with_delay": 1,
            },
        },
    },
)
def nrd():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], :] = _integ_nrd().values
    value.loc[["Preg"], :] = _integ_nrd_1().values
    return value


_integ_nrd = Integ(
    lambda: (
        aud_non_to_nrd_non_inflow().loc["Non", :].reset_coords(drop=True)
        + aud_tx_non_to_nrd_non_inflow().loc["Non", :].reset_coords(drop=True)
        + nd_non_to_nrd_non().loc["Non", :].reset_coords(drop=True)
        + nrd_aging_and_moving_in().loc["Non", :].reset_coords(drop=True)
        - nrd_aging_out().loc["Non", :].reset_coords(drop=True)
        + nrd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        + nrd_non_after_giving_birth_inflow().loc["Non", :].reset_coords(drop=True)
        + nrd_non_birth_control_use_behavior_change_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        - nrd_non_birth_control_use_behavior_change_outflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        - nrd_non_getting_pregnant_outflow().loc["Non", :].reset_coords(drop=True)
        - nrd_non_to_rd_non().loc["Non", :].reset_coords(drop=True)
        - nrd_non_to_sober_nrd_non().loc["Non", :].reset_coords(drop=True)
        + rd_non_to_nrd_non_inflow().loc["Non", :].reset_coords(drop=True)
        + sober_aud_non_to_nrd_non().loc["Non", :].reset_coords(drop=True)
        + sober_nrd_non_to_nrd_non().loc["Non", :].reset_coords(drop=True)
        + sober_nrd_non_to_nrd_non_after_giving_birth()
        .loc["Non", :]
        .reset_coords(drop=True)
        + sober_rd_non_to_nrd_non().loc["Non", :].reset_coords(drop=True)
    ).expand_dims({"Women": ["Non"]}, 0),
    lambda: initial_nrd()
    .loc["Non", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Non"]}, 0),
    "_integ_nrd",
)

_integ_nrd_1 = Integ(
    lambda: (
        -nrd_miscarriage().loc["Preg", :].reset_coords(drop=True)
        + nrd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        - nrd_preg_giving_birth_after_getting_pregnant_in_rd_outflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - nrd_preg_giving_birth_outflow().loc["Preg", :].reset_coords(drop=True)
        - nrd_preg_to_sober_nrd_preg_immediately()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - nrd_preg_to_sober_nrd_preg_with_delay().loc["Preg", :].reset_coords(drop=True)
        + rd_preg_to_nrd_preg_with_delay().loc["Preg", :].reset_coords(drop=True)
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: initial_nrd()
    .loc["Preg", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Preg"]}, 0),
    "_integ_nrd_1",
)


@component.add(
    name="Sober AUD",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_sober_aud": 1, "_integ_sober_aud_1": 1},
    other_deps={
        "_integ_sober_aud": {
            "initial": {"initial_sober_aud": 1},
            "step": {
                "aud_non_to_sober_aud_non_inflow": 1,
                "aud_tx_non_to_sober_aud_non_inflow": 1,
                "sober_aud_aging_and_moving_in": 1,
                "sober_aud_aging_or_moving_out": 1,
                "sober_aud_non_after_giving_birth_after_getting_pregnant_in_aud_inflow": 1,
                "sober_aud_non_after_giving_birth_after_treatment_inflow": 1,
                "sober_aud_non_after_giving_birth_inflow": 1,
                "sober_aud_non_birth_control_use_behavior_change_inflow": 1,
                "sober_aud_non_birth_control_use_behavior_change_outflow": 1,
                "sober_aud_non_getting_pregnant_outflow": 1,
                "sober_aud_non_to_aud_non": 1,
                "sober_aud_non_to_aud_non_after_giving_birth": 1,
                "sober_aud_non_to_nrd_non": 1,
                "sober_aud_non_to_rd_non": 1,
            },
        },
        "_integ_sober_aud_1": {
            "initial": {"initial_sober_aud": 1},
            "step": {
                "aud_preg_to_sober_aud_preg_immediately": 1,
                "aud_preg_to_sober_aud_preg_with_delay": 1,
                "aud_tx_preg_to_sober_aud_preg": 1,
                "sober_aud_miscarriage": 1,
                "sober_aud_preg_getting_pregnant_inflow": 1,
                "sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow": 1,
                "sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow": 1,
                "sober_aud_preg_giving_birth_after_treatment_outflow": 1,
                "sober_aud_preg_giving_birth_outflow": 1,
            },
        },
    },
)
def sober_aud():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], :] = _integ_sober_aud().values
    value.loc[["Preg"], :] = _integ_sober_aud_1().values
    return value


_integ_sober_aud = Integ(
    lambda: (
        aud_non_to_sober_aud_non_inflow().loc["Non", :].reset_coords(drop=True)
        + aud_tx_non_to_sober_aud_non_inflow().loc["Non", :].reset_coords(drop=True)
        + sober_aud_aging_and_moving_in().loc["Non", :].reset_coords(drop=True)
        - sober_aud_aging_or_moving_out().loc["Non", :].reset_coords(drop=True)
        + sober_aud_non_after_giving_birth_after_getting_pregnant_in_aud_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        + sober_aud_non_after_giving_birth_after_treatment_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        + sober_aud_non_after_giving_birth_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        + sober_aud_non_birth_control_use_behavior_change_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        - sober_aud_non_birth_control_use_behavior_change_outflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        - sober_aud_non_getting_pregnant_outflow().loc["Non", :].reset_coords(drop=True)
        - sober_aud_non_to_aud_non().loc["Non", :].reset_coords(drop=True)
        - sober_aud_non_to_aud_non_after_giving_birth()
        .loc["Non", :]
        .reset_coords(drop=True)
        - sober_aud_non_to_nrd_non().loc["Non", :].reset_coords(drop=True)
        - sober_aud_non_to_rd_non().loc["Non", :].reset_coords(drop=True)
    ).expand_dims({"Women": ["Non"]}, 0),
    lambda: initial_sober_aud()
    .loc["Non", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Non"]}, 0),
    "_integ_sober_aud",
)

_integ_sober_aud_1 = Integ(
    lambda: (
        aud_preg_to_sober_aud_preg_immediately().loc["Preg", :].reset_coords(drop=True)
        + aud_preg_to_sober_aud_preg_with_delay().loc["Preg", :].reset_coords(drop=True)
        + aud_tx_preg_to_sober_aud_preg().loc["Preg", :].reset_coords(drop=True)
        - sober_aud_miscarriage().loc["Preg", :].reset_coords(drop=True)
        + sober_aud_preg_getting_pregnant_inflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_immediately_outflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - sober_aud_preg_giving_birth_after_getting_pregnant_in_aud_and_transitioning_to_sober_with_delay_outflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - sober_aud_preg_giving_birth_after_treatment_outflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - sober_aud_preg_giving_birth_outflow().loc["Preg", :].reset_coords(drop=True)
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: initial_sober_aud()
    .loc["Preg", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Preg"]}, 0),
    "_integ_sober_aud_1",
)


@component.add(
    name="Sober RD",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_sober_rd": 1, "_integ_sober_rd_1": 1},
    other_deps={
        "_integ_sober_rd": {
            "initial": {"initial_sober_rd": 1},
            "step": {
                "rd_non_to_sober_rd_non_inflow": 1,
                "sober_rd_aging_and_moving_in": 1,
                "sober_rd_aging_or_moving_out": 1,
                "sober_rd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow": 1,
                "sober_rd_non_after_giving_birth_inflow": 1,
                "sober_rd_non_birth_control_use_behavior_change_inflow": 1,
                "sober_rd_non_birth_control_use_behavior_change_outflow": 1,
                "sober_rd_non_getting_pregnant_outflow": 1,
                "sober_rd_non_to_nrd_non": 1,
                "sober_rd_non_to_rd_non": 1,
                "sober_rd_non_to_rd_non_after_giving_birth": 1,
            },
        },
        "_integ_sober_rd_1": {
            "initial": {"initial_sober_rd": 1},
            "step": {
                "rd_preg_to_sober_rd_preg_with_delay": 1,
                "sober_rd_miscarriage": 1,
                "sober_rd_preg_getting_pregnant_inflow": 1,
                "sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow": 1,
                "sober_rd_preg_giving_birth_outflow": 1,
            },
        },
    },
)
def sober_rd():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], :] = _integ_sober_rd().values
    value.loc[["Preg"], :] = _integ_sober_rd_1().values
    return value


_integ_sober_rd = Integ(
    lambda: (
        rd_non_to_sober_rd_non_inflow().loc["Non", :].reset_coords(drop=True)
        + sober_rd_aging_and_moving_in().loc["Non", :].reset_coords(drop=True)
        - sober_rd_aging_or_moving_out().loc["Non", :].reset_coords(drop=True)
        + sober_rd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        + sober_rd_non_after_giving_birth_inflow().loc["Non", :].reset_coords(drop=True)
        + sober_rd_non_birth_control_use_behavior_change_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        - sober_rd_non_birth_control_use_behavior_change_outflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        - sober_rd_non_getting_pregnant_outflow().loc["Non", :].reset_coords(drop=True)
        - sober_rd_non_to_nrd_non().loc["Non", :].reset_coords(drop=True)
        - sober_rd_non_to_rd_non().loc["Non", :].reset_coords(drop=True)
        - sober_rd_non_to_rd_non_after_giving_birth()
        .loc["Non", :]
        .reset_coords(drop=True)
    ).expand_dims({"Women": ["Non"]}, 0),
    lambda: initial_sober_rd()
    .loc["Non", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Non"]}, 0),
    "_integ_sober_rd",
)

_integ_sober_rd_1 = Integ(
    lambda: (
        rd_preg_to_sober_rd_preg_with_delay().loc["Preg", :].reset_coords(drop=True)
        - sober_rd_miscarriage().loc["Preg", :].reset_coords(drop=True)
        + sober_rd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        - sober_rd_preg_giving_birth_after_getting_pregnant_in_rd_outflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - sober_rd_preg_giving_birth_outflow().loc["Preg", :].reset_coords(drop=True)
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: initial_sober_rd()
    .loc["Preg", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Preg"]}, 0),
    "_integ_sober_rd_1",
)


@component.add(
    name="AUD Non to Sober AUD Non Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud": 2,
        "aud_non_to_sober_aud_non_fraction": 2,
        "aud_to_sober_aud_drinking_policy": 1,
    },
)
def aud_non_to_sober_aud_non_outflow():
    """
    AUD[Non,NBC] * (AUD Non to Sober AUD Non Fraction[NBC] + AUD to Sober AUD Drinking Policy)
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(aud().loc["Non", "BC"]) * float(
        aud_non_to_sober_aud_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(aud().loc["Non", "NBC"]) * (
        float(aud_non_to_sober_aud_non_fraction().loc["NBC"])
        + aud_to_sober_aud_drinking_policy()
    )
    return value


@component.add(
    name="AUD Aging Out",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "aud": 2,
        "aud_death_rate": 2,
        "aud_moving_out_proportion": 2,
        "aud_aging_out_proportion": 2,
    },
)
def aud_aging_out():
    """
    AUD[Non]*AUD Aging Out Fraction Data
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["NBC"]] = float(aud().loc["Non", "NBC"]) * (
        float(aud_aging_out_proportion().loc["NBC"])
        + float(aud_death_rate().loc["NBC"])
        + float(aud_moving_out_proportion().loc["NBC"])
    )
    value.loc[["Non"], ["BC"]] = float(aud().loc["Non", "BC"]) * (
        float(aud_aging_out_proportion().loc["BC"])
        + float(aud_death_rate().loc["BC"])
        + float(aud_moving_out_proportion().loc["BC"])
    )
    return value


@component.add(
    name="AUD in Treatment",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_aud_in_treatment": 1, "_integ_aud_in_treatment_1": 1},
    other_deps={
        "_integ_aud_in_treatment": {
            "initial": {"initial_aud_in_treatment": 1},
            "step": {
                "aud_non_to_aud_tx_non_inflow": 1,
                "aud_tx_non_to_aud_non_outflow": 1,
                "aud_tx_nonpreg_to_nrd_non_outflow": 1,
                "aud_tx_nonpreg_to_rd_non_outflow": 1,
                "aud_tx_non_to_sober_aud_non_outflow": 1,
            },
        },
        "_integ_aud_in_treatment_1": {
            "initial": {"initial_aud_in_treatment": 1},
            "step": {
                "aud_preg_to_aud_tx_preg_inflow": 1,
                "aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow": 1,
                "aud_tx_preg_leaving_treatment_before_giving_birth_outflow": 1,
            },
        },
    },
)
def aud_in_treatment():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], :] = _integ_aud_in_treatment().values
    value.loc[["Preg"], :] = _integ_aud_in_treatment_1().values
    return value


_integ_aud_in_treatment = Integ(
    lambda: (
        aud_non_to_aud_tx_non_inflow().loc["Non", :].reset_coords(drop=True)
        - aud_tx_non_to_aud_non_outflow().loc["Non", :].reset_coords(drop=True)
        - aud_tx_nonpreg_to_nrd_non_outflow().loc["Non", :].reset_coords(drop=True)
        - aud_tx_nonpreg_to_rd_non_outflow().loc["Non", :].reset_coords(drop=True)
        - aud_tx_non_to_sober_aud_non_outflow().loc["Non", :].reset_coords(drop=True)
    ).expand_dims({"Women": ["Non"]}, 0),
    lambda: initial_aud_in_treatment()
    .loc["Non", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Non"]}, 0),
    "_integ_aud_in_treatment",
)

_integ_aud_in_treatment_1 = Integ(
    lambda: (
        aud_preg_to_aud_tx_preg_inflow().loc["Preg", :].reset_coords(drop=True)
        - aud_tx_preg_still_in_treatment_giving_birth_after_getting_pregnant_in_aud_outflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - aud_tx_preg_leaving_treatment_before_giving_birth_outflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: initial_aud_in_treatment()
    .loc["Preg", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Preg"]}, 0),
    "_integ_aud_in_treatment_1",
)


@component.add(
    name="AUD Non to AUD Tx Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Data",
    comp_subtype="Normal",
    depends_on={"time": 1, "__data__": "_data_aud_non_to_aud_tx_non_fraction"},
)
def aud_non_to_aud_tx_non_fraction():
    return _data_aud_non_to_aud_tx_non_fraction(time())


_data_aud_non_to_aud_tx_non_fraction = TabData(
    "AUD Non to AUD Tx Non Fraction",
    "aud_non_to_aud_tx_non_fraction",
    {"BCBehavior": _subscript_dict["BCBehavior"]},
    "interpolate",
)


@component.add(
    name="AUD Non to NRD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_non_to_nrd_non_fraction():
    """
    Rate of AUD remising to NRD
    """
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.05
    value.loc[["NBC"]] = 0.05
    return value


@component.add(
    name="AUD Non to RD Non",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"aud": 2, "aud_non_to_rd_non_fraction": 2},
)
def aud_non_to_rd_non():
    """
    AUD natural remising to RD
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(aud().loc["Non", "BC"]) * float(
        aud_non_to_rd_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(aud().loc["Non", "NBC"]) * float(
        aud_non_to_rd_non_fraction().loc["NBC"]
    )
    return value


@component.add(
    name="AUD Non to RD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_non_to_rd_non_fraction():
    """
    Rate of AUD remising to RD
    """
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.0142815
    value.loc[["NBC"]] = 0.037838
    return value


@component.add(
    name="AUD Non to Sober AUD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def aud_non_to_sober_aud_non_fraction():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.015
    value.loc[["NBC"]] = 0.015
    return value


@component.add(
    name="Initial AUD",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def initial_aud():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = 753.392
    value.loc[["Non"], ["NBC"]] = 277.145
    value.loc[["Preg"], ["BC"]] = 5.83966
    value.loc[["Preg"], ["NBC"]] = 28.3914
    return value


@component.add(
    name="Initial AUD in Treatment",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def initial_aud_in_treatment():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = 22.7499
    value.loc[["Non"], ["NBC"]] = 8.9745
    value.loc[["Preg"], ["BC"]] = 1.1425
    value.loc[["Preg"], ["NBC"]] = 5.50451
    return value


@component.add(
    name="Initial NRD",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def initial_nrd():
    """
    49016
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = 4401.99
    value.loc[["Non"], ["NBC"]] = 1309.6
    value.loc[["Preg"], ["BC"]] = 19.5544
    value.loc[["Preg"], ["NBC"]] = 90.498
    return value


@component.add(
    name="Initial RD",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def initial_rd():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = 1815.61
    value.loc[["Non"], ["NBC"]] = 521.448
    value.loc[["Preg"], ["BC"]] = 3.69922
    value.loc[["Preg"], ["NBC"]] = 19.5799
    return value


@component.add(
    name="Initial Sober AUD",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def initial_sober_aud():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = 29.0329
    value.loc[["Non"], ["NBC"]] = 16.9709
    value.loc[["Preg"], ["BC"]] = 11.4596
    value.loc[["Preg"], ["NBC"]] = 44.309
    return value


@component.add(
    name="Initial Sober NRD",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def initial_sober_nrd():
    """
    5335
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = 464.526
    value.loc[["Non"], ["NBC"]] = 270.595
    value.loc[["Preg"], ["BC"]] = 95.5216
    value.loc[["Preg"], ["NBC"]] = 444.86
    return value


@component.add(
    name="Initial Sober RD",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def initial_sober_rd():
    """
    4932
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = 95.293
    value.loc[["Non"], ["NBC"]] = 50.7775
    value.loc[["Preg"], ["BC"]] = 29.2384
    value.loc[["Preg"], ["NBC"]] = 149.653
    return value


@component.add(
    name="ND",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_nd": 1, "_integ_nd_1": 1},
    other_deps={
        "_integ_nd": {
            "initial": {"initial_nd": 1},
            "step": {
                "nd_non_after_giving_birth_inflow": 1,
                "nd_aging_or_moving_in": 1,
                "nd_non_to_nrd_non": 1,
                "nd_non_to_rd_non": 1,
                "nd_aging_or_moving_out": 1,
                "nd_non_getting_pregnant_outflow": 1,
                "nd_non_birth_control_use_behavior_change_inflow": 1,
                "nd_non_birth_control_use_behavior_change_outflow": 1,
            },
        },
        "_integ_nd_1": {
            "initial": {"initial_nd": 1},
            "step": {
                "nd_preg_getting_pregnant_inflow": 1,
                "nd_preg_giving_birth_outflow": 1,
                "nd_miscarriage": 1,
            },
        },
    },
)
def nd():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], :] = _integ_nd().values
    value.loc[["Preg"], :] = _integ_nd_1().values
    return value


_integ_nd = Integ(
    lambda: (
        nd_non_after_giving_birth_inflow().loc["Non", :].reset_coords(drop=True)
        + nd_aging_or_moving_in().loc["Non", :].reset_coords(drop=True)
        - nd_non_to_nrd_non().loc["Non", :].reset_coords(drop=True)
        - nd_non_to_rd_non().loc["Non", :].reset_coords(drop=True)
        - nd_aging_or_moving_out().loc["Non", :].reset_coords(drop=True)
        - nd_non_getting_pregnant_outflow().loc["Non", :].reset_coords(drop=True)
        + nd_non_birth_control_use_behavior_change_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        - nd_non_birth_control_use_behavior_change_outflow()
        .loc["Non", :]
        .reset_coords(drop=True)
    ).expand_dims({"Women": ["Non"]}, 0),
    lambda: initial_nd()
    .loc["Non", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Non"]}, 0),
    "_integ_nd",
)

_integ_nd_1 = Integ(
    lambda: (
        nd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        - nd_preg_giving_birth_outflow().loc["Preg", :].reset_coords(drop=True)
        - nd_miscarriage().loc["Preg", :].reset_coords(drop=True)
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: initial_nd()
    .loc["Preg", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Preg"]}, 0),
    "_integ_nd_1",
)


@component.add(
    name="ND Non Getting Pregnant Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"nd": 1, "nd_pregnancy_fraction_data": 1},
)
def nd_non_getting_pregnant_outflow():
    """
    ND Outflow Getting Pregnant or Giving Birth
    """
    return (
        nd().loc["Non", :].reset_coords(drop=True) * nd_pregnancy_fraction_data()
    ).expand_dims({"Women": ["Non"]}, 0)


@component.add(
    name="NRD Non to RD Non",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"nrd": 2, "nrd_non_to_rd_non_fraction": 2},
)
def nrd_non_to_rd_non():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(nrd().loc["Non", "BC"]) * float(
        nrd_non_to_rd_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(nrd().loc["Non", "NBC"]) * float(
        nrd_non_to_rd_non_fraction().loc["NBC"]
    )
    return value


@component.add(
    name="NRD Non to RD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def nrd_non_to_rd_non_fraction():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.07
    value.loc[["NBC"]] = 0.07
    return value


@component.add(
    name="NRD Non to Sober NRD Non",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"nrd": 2, "nrd_non_to_sober_nrd_non_fraction": 2},
)
def nrd_non_to_sober_nrd_non():
    """
    NRD Outflow[Non]*Preg NRD to Preg Sober NRD Fraction Data+NRD[Preg]/NRD Avg Time to Sober NRD Preg
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(nrd().loc["Non", "BC"]) * float(
        nrd_non_to_sober_nrd_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(nrd().loc["Non", "NBC"]) * float(
        nrd_non_to_sober_nrd_non_fraction().loc["NBC"]
    )
    return value


@component.add(
    name="NRD Non to Sober NRD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def nrd_non_to_sober_nrd_non_fraction():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.0491085
    value.loc[["NBC"]] = 0.0422001
    return value


@component.add(
    name="RD Non to AUD Non",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"rd": 2, "rd_non_to_aud_non_fraction": 2},
)
def rd_non_to_aud_non():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(rd().loc["Non", "BC"]) * float(
        rd_non_to_aud_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(rd().loc["Non", "NBC"]) * float(
        rd_non_to_aud_non_fraction().loc["NBC"]
    )
    return value


@component.add(
    name="RD Non to AUD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_non_to_aud_non_fraction():
    """
    Rate of RD to AUD
    """
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.0301826
    value.loc[["NBC"]] = 0.0912588
    return value


@component.add(
    name="RD Non to NRD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_non_to_nrd_non_fraction():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.2
    value.loc[["NBC"]] = 0.2
    return value


@component.add(
    name="RD Non to Sober RD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def rd_non_to_sober_rd_non_fraction():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.0257856
    value.loc[["NBC"]] = 0.0233075
    return value


@component.add(
    name="RD Preg to Sober RD Preg with Delay",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_rd_preg_to_sober_rd_preg_with_delay": 1,
        "_delayfixed_rd_preg_to_sober_rd_preg_with_delay_1": 1,
    },
    other_deps={
        "_delayfixed_rd_preg_to_sober_rd_preg_with_delay": {
            "initial": {
                "rd_preg_getting_pregnant_inflow": 1,
                "fraction_of_rd_pregnant_transitioning_to_sober_with_delay": 1,
                "rd_preg_time_spent_in_drinking_stock": 1,
            },
            "step": {
                "rd_preg_getting_pregnant_inflow": 1,
                "fraction_of_rd_pregnant_transitioning_to_sober_with_delay": 1,
            },
        },
        "_delayfixed_rd_preg_to_sober_rd_preg_with_delay_1": {
            "initial": {
                "rd_preg_getting_pregnant_inflow": 1,
                "fraction_of_rd_pregnant_transitioning_to_sober_with_delay": 1,
                "rd_preg_time_spent_in_drinking_stock": 1,
            },
            "step": {
                "rd_preg_getting_pregnant_inflow": 1,
                "fraction_of_rd_pregnant_transitioning_to_sober_with_delay": 1,
            },
        },
    },
)
def rd_preg_to_sober_rd_preg_with_delay():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = (
        _delayfixed_rd_preg_to_sober_rd_preg_with_delay().values
    )
    value.loc[["Preg"], ["NBC"]] = (
        _delayfixed_rd_preg_to_sober_rd_preg_with_delay_1().values
    )
    return value


_delayfixed_rd_preg_to_sober_rd_preg_with_delay = DelayFixed(
    lambda: xr.DataArray(
        float(rd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(fraction_of_rd_pregnant_transitioning_to_sober_with_delay().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(rd_preg_time_spent_in_drinking_stock().loc["BC"]),
    lambda: xr.DataArray(
        float(rd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(fraction_of_rd_pregnant_transitioning_to_sober_with_delay().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_rd_preg_to_sober_rd_preg_with_delay",
)

_delayfixed_rd_preg_to_sober_rd_preg_with_delay_1 = DelayFixed(
    lambda: xr.DataArray(
        float(rd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(fraction_of_rd_pregnant_transitioning_to_sober_with_delay().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(rd_preg_time_spent_in_drinking_stock().loc["NBC"]),
    lambda: xr.DataArray(
        float(rd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(fraction_of_rd_pregnant_transitioning_to_sober_with_delay().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_rd_preg_to_sober_rd_preg_with_delay_1",
)


@component.add(
    name="Sober AUD Non to AUD Non",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_aud": 2, "sober_aud_non_to_aud_non_fraction": 2},
)
def sober_aud_non_to_aud_non():
    """
    Sober AUD relapsing to AUD
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(sober_aud().loc["Non", "BC"]) * float(
        sober_aud_non_to_aud_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(sober_aud().loc["Non", "NBC"]) * float(
        sober_aud_non_to_aud_non_fraction().loc["NBC"]
    )
    return value


@component.add(
    name="Sober AUD Non to AUD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_aud_non_to_aud_non_fraction():
    """
    IF THEN ELSE(Time<2019 :OR: Time>2020, 0, 0.3) 0.01*(1+Effect of Policy on Relapse)
    """
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.162285
    value.loc[["NBC"]] = 0.3
    return value


@component.add(
    name="Sober AUD Non to NRD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_aud_non_to_nrd_non_fraction():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.09
    value.loc[["NBC"]] = 0.09
    return value


@component.add(
    name="Sober AUD Non to RD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_aud_non_to_rd_non_fraction():
    """
    Rate of sober former AUD remising to RD
    """
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.02
    value.loc[["NBC"]] = 0.07
    return value


@component.add(
    name="Sober NRD",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_sober_nrd": 1, "_integ_sober_nrd_1": 1},
    other_deps={
        "_integ_sober_nrd": {
            "initial": {"initial_sober_nrd": 1},
            "step": {
                "sober_nrd_non_after_giving_birth_inflow": 1,
                "nrd_non_to_sober_nrd_non": 1,
                "sober_nrd_aging_and_moving_in": 1,
                "sober_nrd_aging_or_moving_out": 1,
                "sober_nrd_non_to_nrd_non": 1,
                "sober_nrd_non_getting_pregnant_outflow": 1,
                "sober_nrd_non_to_nrd_non_after_giving_birth": 1,
                "sober_nrd_non_after_giving_birth_after_getting_pregnant_in_nrd_inflow": 1,
                "sober_nrd_non_birth_control_use_behavior_change_inflow": 1,
                "sober_nrd_non_birth_control_use_behavior_change_outflow": 1,
            },
        },
        "_integ_sober_nrd_1": {
            "initial": {"initial_sober_nrd": 1},
            "step": {
                "nrd_preg_to_sober_nrd_preg_immediately": 1,
                "nrd_preg_to_sober_nrd_preg_with_delay": 1,
                "sober_nrd_preg_getting_pregnant_inflow": 1,
                "sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow": 1,
                "sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow": 1,
                "sober_nrd_preg_giving_birth_outflow": 1,
                "sober_nrd_miscarriage": 1,
            },
        },
    },
)
def sober_nrd():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], :] = _integ_sober_nrd().values
    value.loc[["Preg"], :] = _integ_sober_nrd_1().values
    return value


_integ_sober_nrd = Integ(
    lambda: (
        sober_nrd_non_after_giving_birth_inflow().loc["Non", :].reset_coords(drop=True)
        + nrd_non_to_sober_nrd_non().loc["Non", :].reset_coords(drop=True)
        + sober_nrd_aging_and_moving_in().loc["Non", :].reset_coords(drop=True)
        - sober_nrd_aging_or_moving_out().loc["Non", :].reset_coords(drop=True)
        - sober_nrd_non_to_nrd_non().loc["Non", :].reset_coords(drop=True)
        - sober_nrd_non_getting_pregnant_outflow().loc["Non", :].reset_coords(drop=True)
        - sober_nrd_non_to_nrd_non_after_giving_birth()
        .loc["Non", :]
        .reset_coords(drop=True)
        + sober_nrd_non_after_giving_birth_after_getting_pregnant_in_nrd_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        + sober_nrd_non_birth_control_use_behavior_change_inflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        - sober_nrd_non_birth_control_use_behavior_change_outflow()
        .loc["Non", :]
        .reset_coords(drop=True)
    ).expand_dims({"Women": ["Non"]}, 0),
    lambda: initial_sober_nrd()
    .loc["Non", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Non"]}, 0),
    "_integ_sober_nrd",
)

_integ_sober_nrd_1 = Integ(
    lambda: (
        nrd_preg_to_sober_nrd_preg_immediately().loc["Preg", :].reset_coords(drop=True)
        + nrd_preg_to_sober_nrd_preg_with_delay().loc["Preg", :].reset_coords(drop=True)
        + sober_nrd_preg_getting_pregnant_inflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_immediately_outflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - sober_nrd_preg_giving_birth_after_getting_pregnant_in_nrd_and_transitioning_to_sober_with_delay_outflow()
        .loc["Preg", :]
        .reset_coords(drop=True)
        - sober_nrd_preg_giving_birth_outflow().loc["Preg", :].reset_coords(drop=True)
        - sober_nrd_miscarriage().loc["Preg", :].reset_coords(drop=True)
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: initial_sober_nrd()
    .loc["Preg", :]
    .reset_coords(drop=True)
    .expand_dims({"Women": ["Preg"]}, 0),
    "_integ_sober_nrd_1",
)


@component.add(
    name="Sober NRD Non to NRD Non",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_nrd": 2, "sober_nrd_non_to_nrd_non_fraction": 2},
)
def sober_nrd_non_to_nrd_non():
    """
    Sober NRD[Women]*Sober NRD to NRD Fraction[Women] DELAY3(Sober NRD Inflow[Non]*Sober NRD to NRD Fraction[Non],Sober NRD Avg Time to NRD)+Sober NRD[Non]/Sober NRD to NRD Adj Time
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(sober_nrd().loc["Non", "BC"]) * float(
        sober_nrd_non_to_nrd_non_fraction().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(sober_nrd().loc["Non", "NBC"]) * float(
        sober_nrd_non_to_nrd_non_fraction().loc["NBC"]
    )
    return value


@component.add(
    name="Sober NRD Non to NRD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_nrd_non_to_nrd_non_fraction():
    """
    Rate of NRD starting to drink again
    """
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.25
    value.loc[["NBC"]] = 0.156772
    return value


@component.add(
    name="Sober RD Aging or Moving Out",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "sober_rd": 2,
        "sober_rd_death_rate": 2,
        "sober_rd_aging_out_proportion": 2,
        "sober_rd_moving_out_proportion": 2,
    },
)
def sober_rd_aging_or_moving_out():
    """
    Sober RD[Non]*Sober RD Aging Out Fraction Data
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["NBC"]] = float(sober_rd().loc["Non", "NBC"]) * (
        float(sober_rd_aging_out_proportion().loc["NBC"])
        + float(sober_rd_death_rate().loc["NBC"])
        + float(sober_rd_moving_out_proportion().loc["NBC"])
    )
    value.loc[["Non"], ["BC"]] = float(sober_rd().loc["Non", "BC"]) * (
        float(sober_rd_aging_out_proportion().loc["BC"])
        + float(sober_rd_death_rate().loc["BC"])
        + float(sober_rd_moving_out_proportion().loc["BC"])
    )
    return value


@component.add(
    name="Sober RD Non to NRD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_rd_non_to_nrd_non_fraction():
    """
    Rate of sober RD to NRD
    """
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.2
    value.loc[["NBC"]] = 0.2
    return value


@component.add(
    name="Sober RD Non to RD Non after Giving Birth",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_rd_non_to_rd_non_after_giving_birth": 1,
        "_delayfixed_sober_rd_non_to_rd_non_after_giving_birth_1": 1,
    },
    other_deps={
        "_delayfixed_sober_rd_non_to_rd_non_after_giving_birth": {
            "initial": {
                "sober_rd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow": 1,
                "rd_non_fraction_returning_to_drinking_after_birth": 1,
                "rd_non_time_spent_sober_after_giving_birth": 1,
            },
            "step": {
                "sober_rd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow": 1,
                "rd_non_fraction_returning_to_drinking_after_birth": 1,
            },
        },
        "_delayfixed_sober_rd_non_to_rd_non_after_giving_birth_1": {
            "initial": {
                "sober_rd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow": 1,
                "rd_non_fraction_returning_to_drinking_after_birth": 1,
                "rd_non_time_spent_sober_after_giving_birth": 1,
            },
            "step": {
                "sober_rd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow": 1,
                "rd_non_fraction_returning_to_drinking_after_birth": 1,
            },
        },
    },
)
def sober_rd_non_to_rd_non_after_giving_birth():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        _delayfixed_sober_rd_non_to_rd_non_after_giving_birth().values
    )
    value.loc[["Non"], ["NBC"]] = (
        _delayfixed_sober_rd_non_to_rd_non_after_giving_birth_1().values
    )
    return value


_delayfixed_sober_rd_non_to_rd_non_after_giving_birth = DelayFixed(
    lambda: xr.DataArray(
        float(
            sober_rd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow().loc[
                "Non", "BC"
            ]
        )
        * float(rd_non_fraction_returning_to_drinking_after_birth().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(rd_non_time_spent_sober_after_giving_birth().loc["BC"]),
    lambda: xr.DataArray(
        float(
            sober_rd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow().loc[
                "Non", "BC"
            ]
        )
        * float(rd_non_fraction_returning_to_drinking_after_birth().loc["BC"]),
        {"Women": ["Non"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_rd_non_to_rd_non_after_giving_birth",
)

_delayfixed_sober_rd_non_to_rd_non_after_giving_birth_1 = DelayFixed(
    lambda: xr.DataArray(
        float(
            sober_rd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow().loc[
                "Non", "NBC"
            ]
        )
        * float(rd_non_fraction_returning_to_drinking_after_birth().loc["NBC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: float(rd_non_time_spent_sober_after_giving_birth().loc["NBC"]),
    lambda: xr.DataArray(
        float(
            sober_rd_non_after_giving_birth_after_getting_pregnant_in_rd_inflow().loc[
                "Non", "NBC"
            ]
        )
        * float(rd_non_fraction_returning_to_drinking_after_birth().loc["NBC"]),
        {"Women": ["Non"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_rd_non_to_rd_non_after_giving_birth_1",
)


@component.add(
    name="Sober RD Non to RD Non Fraction",
    units="1/Year",
    subscripts=["BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def sober_rd_non_to_rd_non_fraction():
    value = xr.DataArray(
        np.nan, {"BCBehavior": _subscript_dict["BCBehavior"]}, ["BCBehavior"]
    )
    value.loc[["BC"]] = 0.158948
    value.loc[["NBC"]] = 0.2
    return value


@component.add(
    name="Initial ND",
    units="People",
    subscripts=["Women", "BCBehavior"],
    comp_type="Constant",
    comp_subtype="Normal",
)
def initial_nd():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = 1177.19
    value.loc[["Non"], ["NBC"]] = 253.416
    value.loc[["Preg"], ["BC"]] = 24.2556
    value.loc[["Preg"], ["NBC"]] = 125.202
    return value


@component.add(
    name="ND Aging or Moving In",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "population_aging_in": 1,
        "nd_aging_in_proportion": 1,
        "nd_moving_in_proportion": 1,
        "population_migrating_in": 1,
        "nd_aging_or_moving_in_uncertainty": 1,
    },
)
def nd_aging_or_moving_in():
    return (
        (
            population_aging_in() * nd_aging_in_proportion()
            + population_migrating_in() * nd_moving_in_proportion()
        )
        * (1 + nd_aging_or_moving_in_uncertainty())
    ).expand_dims({"Women": ["Non"]}, 0)


@component.add(
    name="NRD Aging and Moving In",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "population_aging_in": 1,
        "nrd_aging_in_proportion": 1,
        "population_migrating_in": 1,
        "nrd_moving_in_proportion": 1,
        "nrd_aging_and_moving_in_uncertainty": 1,
    },
)
def nrd_aging_and_moving_in():
    return (
        (
            population_aging_in() * nrd_aging_in_proportion()
            + population_migrating_in() * nrd_moving_in_proportion()
        )
        * (1 + nrd_aging_and_moving_in_uncertainty())
    ).expand_dims({"Women": ["Non"]}, 0)


@component.add(
    name="ND Aging or Moving Out",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "nd": 1,
        "nd_death_rate": 1,
        "nd_aging_out_proportion": 1,
        "nd_moving_out_proportion": 1,
        "nd_aging_or_moving_out_uncertainty": 1,
    },
)
def nd_aging_or_moving_out():
    """
    ND[Non]*ND Aging Out Fraction Data
    """
    return (
        nd().loc["Non", :].reset_coords(drop=True)
        * (nd_aging_out_proportion() + nd_death_rate() + nd_moving_out_proportion())
        * (1 - nd_aging_or_moving_out_uncertainty())
    ).expand_dims({"Women": ["Non"]}, 0)


@component.add(
    name="NRD Non Getting Pregnant Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"nrd": 1, "nrd_pregnancy_fraction_data": 1},
)
def nrd_non_getting_pregnant_outflow():
    return (
        nrd().loc["Non", :].reset_coords(drop=True) * nrd_pregnancy_fraction_data()
    ).expand_dims({"Women": ["Non"]}, 0)


@component.add(
    name="AUD Aging and Moving In",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"population_migrating_in": 2, "aud_moving_in_proportion": 2},
)
def aud_aging_and_moving_in():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["NBC"]] = population_migrating_in() * float(
        aud_moving_in_proportion().loc["NBC"]
    )
    value.loc[["Non"], ["BC"]] = population_migrating_in() * float(
        aud_moving_in_proportion().loc["BC"]
    )
    return value


@component.add(
    name="AUD Miscarriage",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={"_delayfixed_aud_miscarriage": 1, "_delayfixed_aud_miscarriage_1": 1},
    other_deps={
        "_delayfixed_aud_miscarriage": {
            "initial": {
                "aud_preg_getting_pregnant_inflow": 1,
                "aud_miscarriage_fraction_data": 1,
                "average_time_to_miscarriage": 1,
            },
            "step": {
                "aud_preg_getting_pregnant_inflow": 1,
                "aud_miscarriage_fraction_data": 1,
            },
        },
        "_delayfixed_aud_miscarriage_1": {
            "initial": {
                "aud_preg_getting_pregnant_inflow": 1,
                "aud_miscarriage_fraction_data": 1,
                "average_time_to_miscarriage": 1,
            },
            "step": {
                "aud_preg_getting_pregnant_inflow": 1,
                "aud_miscarriage_fraction_data": 1,
            },
        },
    },
)
def aud_miscarriage():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = _delayfixed_aud_miscarriage().values
    value.loc[["Preg"], ["NBC"]] = _delayfixed_aud_miscarriage_1().values
    return value


_delayfixed_aud_miscarriage = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(aud_miscarriage_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: average_time_to_miscarriage(),
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(aud_miscarriage_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_miscarriage",
)

_delayfixed_aud_miscarriage_1 = DelayFixed(
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(aud_miscarriage_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: average_time_to_miscarriage(),
    lambda: xr.DataArray(
        float(aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(aud_miscarriage_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_aud_miscarriage_1",
)


@component.add(
    name="ND Miscarriage",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={"_delayfixed_nd_miscarriage": 1},
    other_deps={
        "_delayfixed_nd_miscarriage": {
            "initial": {
                "nd_preg_getting_pregnant_inflow": 1,
                "nd_miscarriage_fraction_data": 1,
                "average_time_to_miscarriage": 1,
            },
            "step": {
                "nd_preg_getting_pregnant_inflow": 1,
                "nd_miscarriage_fraction_data": 1,
            },
        }
    },
)
def nd_miscarriage():
    return _delayfixed_nd_miscarriage()


_delayfixed_nd_miscarriage = DelayFixed(
    lambda: (
        nd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        * nd_miscarriage_fraction_data()
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: average_time_to_miscarriage(),
    lambda: (
        nd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        * nd_miscarriage_fraction_data()
    ).expand_dims({"Women": ["Preg"]}, 0),
    time_step,
    "_delayfixed_nd_miscarriage",
)


@component.add(
    name="ND Preg Getting Pregnant Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"nd_non_getting_pregnant_outflow": 1},
)
def nd_preg_getting_pregnant_inflow():
    """
    Preg BC: ND Outflow[Non,BC]+ND Outflow[Non,NBC]*ND BCBehavior Change Preg NBC: ND Outflow[Non,NBC]*(1-ND BCBehavior Change)
    """
    return (
        nd_non_getting_pregnant_outflow()
        .loc["Non", :]
        .reset_coords(drop=True)
        .expand_dims({"Women": ["Preg"]}, 0)
    )


@component.add(
    name="NRD Aging Out",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "nrd": 2,
        "nrd_moving_out_proportion": 2,
        "nrd_death_rate": 2,
        "nrd_aging_out_proportion": 2,
    },
)
def nrd_aging_out():
    """
    NRD[Non]*NRD Aging Out Fraction Data
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["NBC"]] = float(nrd().loc["Non", "NBC"]) * (
        float(nrd_aging_out_proportion().loc["NBC"])
        + float(nrd_death_rate().loc["NBC"])
        + float(nrd_moving_out_proportion().loc["NBC"])
    )
    value.loc[["Non"], ["BC"]] = float(nrd().loc["Non", "BC"]) * (
        float(nrd_aging_out_proportion().loc["BC"])
        + float(nrd_death_rate().loc["BC"])
        + float(nrd_moving_out_proportion().loc["BC"])
    )
    return value


@component.add(
    name="NRD Miscarriage",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={"_delayfixed_nrd_miscarriage": 1},
    other_deps={
        "_delayfixed_nrd_miscarriage": {
            "initial": {
                "nrd_preg_getting_pregnant_inflow": 1,
                "nrd_miscarriage_fraction_data": 1,
                "average_time_to_miscarriage": 1,
            },
            "step": {
                "nrd_preg_getting_pregnant_inflow": 1,
                "nrd_miscarriage_fraction_data": 1,
            },
        }
    },
)
def nrd_miscarriage():
    return _delayfixed_nrd_miscarriage()


_delayfixed_nrd_miscarriage = DelayFixed(
    lambda: (
        nrd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        * nrd_miscarriage_fraction_data()
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: average_time_to_miscarriage(),
    lambda: (
        nrd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        * nrd_miscarriage_fraction_data()
    ).expand_dims({"Women": ["Preg"]}, 0),
    time_step,
    "_delayfixed_nrd_miscarriage",
)


@component.add(
    name="NRD Preg Getting Pregnant Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"nrd_non_getting_pregnant_outflow": 2},
)
def nrd_preg_getting_pregnant_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = float(
        nrd_non_getting_pregnant_outflow().loc["Non", "BC"]
    )
    value.loc[["Preg"], ["NBC"]] = float(
        nrd_non_getting_pregnant_outflow().loc["Non", "NBC"]
    )
    return value


@component.add(
    name="RD Aging and Moving In",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "population_aging_in": 2,
        "rd_aging_in_proportion": 2,
        "rd_moving_in_proportion": 2,
        "population_migrating_in": 2,
    },
)
def rd_aging_and_moving_in():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["NBC"]] = population_aging_in() * float(
        rd_aging_in_proportion().loc["NBC"]
    ) + population_migrating_in() * float(rd_moving_in_proportion().loc["NBC"])
    value.loc[["Non"], ["BC"]] = population_aging_in() * float(
        rd_aging_in_proportion().loc["BC"]
    ) + population_migrating_in() * float(rd_moving_in_proportion().loc["BC"])
    return value


@component.add(
    name="RD Aging Out",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "rd": 2,
        "rd_moving_out_proportion": 2,
        "rd_aging_out_proportion": 2,
        "rd_death_rate": 2,
    },
)
def rd_aging_out():
    """
    RD[Non] * RD Aging Out Fraction Data
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["NBC"]] = float(rd().loc["Non", "NBC"]) * (
        float(rd_aging_out_proportion().loc["NBC"])
        + float(rd_death_rate().loc["NBC"])
        + float(rd_moving_out_proportion().loc["NBC"])
    )
    value.loc[["Non"], ["BC"]] = float(rd().loc["Non", "NBC"]) * (
        float(rd_aging_out_proportion().loc["NBC"])
        + float(rd_death_rate().loc["NBC"])
        + float(rd_moving_out_proportion().loc["NBC"])
    )
    return value


@component.add(
    name="RD Miscarriage",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={"_delayfixed_rd_miscarriage": 1},
    other_deps={
        "_delayfixed_rd_miscarriage": {
            "initial": {
                "rd_preg_getting_pregnant_inflow": 1,
                "rd_miscarriage_fraction_data": 1,
                "average_time_to_miscarriage": 1,
            },
            "step": {
                "rd_preg_getting_pregnant_inflow": 1,
                "rd_miscarriage_fraction_data": 1,
            },
        }
    },
)
def rd_miscarriage():
    return _delayfixed_rd_miscarriage()


_delayfixed_rd_miscarriage = DelayFixed(
    lambda: (
        rd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        * rd_miscarriage_fraction_data()
    ).expand_dims({"Women": ["Preg"]}, 0),
    lambda: average_time_to_miscarriage(),
    lambda: (
        rd_preg_getting_pregnant_inflow().loc["Preg", :].reset_coords(drop=True)
        * rd_miscarriage_fraction_data()
    ).expand_dims({"Women": ["Preg"]}, 0),
    time_step,
    "_delayfixed_rd_miscarriage",
)


@component.add(
    name="Sober AUD Aging and Moving In",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"population_migrating_in": 2, "sober_aud_moving_in_proportion": 2},
)
def sober_aud_aging_and_moving_in():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["NBC"]] = population_migrating_in() * float(
        sober_aud_moving_in_proportion().loc["NBC"]
    )
    value.loc[["Non"], ["BC"]] = population_migrating_in() * float(
        sober_aud_moving_in_proportion().loc["BC"]
    )
    return value


@component.add(
    name="Sober AUD Aging or Moving Out",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "sober_aud": 2,
        "sober_aud_aging_out_proportion": 2,
        "sober_aud_moving_out_proportion": 2,
        "sober_aud_death_rate": 2,
    },
)
def sober_aud_aging_or_moving_out():
    """
    Sober AUD[Non]*Sober AUD Aging Out Fraction Data
    """
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["NBC"]] = float(sober_aud().loc["Non", "NBC"]) * (
        float(sober_aud_aging_out_proportion().loc["NBC"])
        + float(sober_aud_death_rate().loc["NBC"])
        + float(sober_aud_moving_out_proportion().loc["NBC"])
    )
    value.loc[["Non"], ["BC"]] = float(sober_aud().loc["Non", "BC"]) * (
        float(sober_aud_aging_out_proportion().loc["BC"])
        + float(sober_aud_death_rate().loc["BC"])
        + float(sober_aud_moving_out_proportion().loc["BC"])
    )
    return value


@component.add(
    name="Sober AUD Miscarriage",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_aud_miscarriage": 1,
        "_delayfixed_sober_aud_miscarriage_1": 1,
    },
    other_deps={
        "_delayfixed_sober_aud_miscarriage": {
            "initial": {
                "sober_aud_preg_getting_pregnant_inflow": 1,
                "sober_aud_miscarriage_fraction_data": 1,
                "average_time_to_miscarriage": 1,
            },
            "step": {
                "sober_aud_preg_getting_pregnant_inflow": 1,
                "sober_aud_miscarriage_fraction_data": 1,
            },
        },
        "_delayfixed_sober_aud_miscarriage_1": {
            "initial": {
                "sober_aud_preg_getting_pregnant_inflow": 1,
                "sober_aud_miscarriage_fraction_data": 1,
                "average_time_to_miscarriage": 1,
            },
            "step": {
                "sober_aud_preg_getting_pregnant_inflow": 1,
                "sober_aud_miscarriage_fraction_data": 1,
            },
        },
    },
)
def sober_aud_miscarriage():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = _delayfixed_sober_aud_miscarriage().values
    value.loc[["Preg"], ["NBC"]] = _delayfixed_sober_aud_miscarriage_1().values
    return value


_delayfixed_sober_aud_miscarriage = DelayFixed(
    lambda: xr.DataArray(
        float(sober_aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(sober_aud_miscarriage_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: average_time_to_miscarriage(),
    lambda: xr.DataArray(
        float(sober_aud_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(sober_aud_miscarriage_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_aud_miscarriage",
)

_delayfixed_sober_aud_miscarriage_1 = DelayFixed(
    lambda: xr.DataArray(
        float(sober_aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(sober_aud_miscarriage_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: average_time_to_miscarriage(),
    lambda: xr.DataArray(
        float(sober_aud_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(sober_aud_miscarriage_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_aud_miscarriage_1",
)


@component.add(
    name="Sober NRD Aging and Moving In",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"population_migrating_in": 2, "sober_nrd_moving_in_proportion": 2},
)
def sober_nrd_aging_and_moving_in():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["NBC"]] = population_migrating_in() * float(
        sober_nrd_moving_in_proportion().loc["NBC"]
    )
    value.loc[["Non"], ["BC"]] = population_migrating_in() * float(
        sober_nrd_moving_in_proportion().loc["BC"]
    )
    return value


@component.add(
    name="Sober NRD Miscarriage",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_nrd_miscarriage": 1,
        "_delayfixed_sober_nrd_miscarriage_1": 1,
    },
    other_deps={
        "_delayfixed_sober_nrd_miscarriage": {
            "initial": {
                "sober_nrd_preg_getting_pregnant_inflow": 1,
                "sober_nrd_miscarriage_fraction_data": 1,
                "average_time_to_miscarriage": 1,
            },
            "step": {
                "sober_nrd_preg_getting_pregnant_inflow": 1,
                "sober_nrd_miscarriage_fraction_data": 1,
            },
        },
        "_delayfixed_sober_nrd_miscarriage_1": {
            "initial": {
                "sober_nrd_preg_getting_pregnant_inflow": 1,
                "sober_nrd_miscarriage_fraction_data": 1,
                "average_time_to_miscarriage": 1,
            },
            "step": {
                "sober_nrd_preg_getting_pregnant_inflow": 1,
                "sober_nrd_miscarriage_fraction_data": 1,
            },
        },
    },
)
def sober_nrd_miscarriage():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = _delayfixed_sober_nrd_miscarriage().values
    value.loc[["Preg"], ["NBC"]] = _delayfixed_sober_nrd_miscarriage_1().values
    return value


_delayfixed_sober_nrd_miscarriage = DelayFixed(
    lambda: xr.DataArray(
        float(sober_nrd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(sober_nrd_miscarriage_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: average_time_to_miscarriage(),
    lambda: xr.DataArray(
        float(sober_nrd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(sober_nrd_miscarriage_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_nrd_miscarriage",
)

_delayfixed_sober_nrd_miscarriage_1 = DelayFixed(
    lambda: xr.DataArray(
        float(sober_nrd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(sober_nrd_miscarriage_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: average_time_to_miscarriage(),
    lambda: xr.DataArray(
        float(sober_nrd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(sober_nrd_miscarriage_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_nrd_miscarriage_1",
)


@component.add(
    name="Sober NRD Non after Giving Birth Inflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "sober_nrd_preg_giving_birth_outflow": 3,
        "sober_nrd_miscarriage": 2,
        "sober_nrd_nbc_to_bc_fraction_after_giving_birth": 2,
    },
)
def sober_nrd_non_after_giving_birth_inflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = (
        float(sober_nrd_preg_giving_birth_outflow().loc["Preg", "BC"])
        + float(sober_nrd_miscarriage().loc["Preg", "BC"])
        + float(sober_nrd_preg_giving_birth_outflow().loc["Preg", "NBC"])
        * sober_nrd_nbc_to_bc_fraction_after_giving_birth()
    )
    value.loc[["Non"], ["NBC"]] = float(
        sober_nrd_preg_giving_birth_outflow().loc["Preg", "NBC"]
    ) * (1 - sober_nrd_nbc_to_bc_fraction_after_giving_birth()) + float(
        sober_nrd_miscarriage().loc["Preg", "NBC"]
    )
    return value


@component.add(
    name="Sober NRD Non Getting Pregnant Outflow",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"sober_nrd": 2, "sober_nrd_pregnancy_fraction_data": 2},
)
def sober_nrd_non_getting_pregnant_outflow():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["BC"]] = float(sober_nrd().loc["Non", "BC"]) * float(
        sober_nrd_pregnancy_fraction_data().loc["BC"]
    )
    value.loc[["Non"], ["NBC"]] = float(sober_nrd().loc["Non", "NBC"]) * float(
        sober_nrd_pregnancy_fraction_data().loc["NBC"]
    )
    return value


@component.add(
    name="Sober RD Aging and Moving In",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"population_migrating_in": 2, "sober_rd_moving_in_proportion": 2},
)
def sober_rd_aging_and_moving_in():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Non"], ["NBC"]] = population_migrating_in() * float(
        sober_rd_moving_in_proportion().loc["NBC"]
    )
    value.loc[["Non"], ["BC"]] = population_migrating_in() * float(
        sober_rd_moving_in_proportion().loc["BC"]
    )
    return value


@component.add(
    name="Sober RD Miscarriage",
    units="People/Year",
    subscripts=["Women", "BCBehavior"],
    comp_type="Stateful",
    comp_subtype="DelayFixed",
    depends_on={
        "_delayfixed_sober_rd_miscarriage": 1,
        "_delayfixed_sober_rd_miscarriage_1": 1,
    },
    other_deps={
        "_delayfixed_sober_rd_miscarriage": {
            "initial": {
                "sober_rd_preg_getting_pregnant_inflow": 1,
                "sober_rd_miscarriage_fraction_data": 1,
                "average_time_to_miscarriage": 1,
            },
            "step": {
                "sober_rd_preg_getting_pregnant_inflow": 1,
                "sober_rd_miscarriage_fraction_data": 1,
            },
        },
        "_delayfixed_sober_rd_miscarriage_1": {
            "initial": {
                "sober_rd_preg_getting_pregnant_inflow": 1,
                "sober_rd_miscarriage_fraction_data": 1,
                "average_time_to_miscarriage": 1,
            },
            "step": {
                "sober_rd_preg_getting_pregnant_inflow": 1,
                "sober_rd_miscarriage_fraction_data": 1,
            },
        },
    },
)
def sober_rd_miscarriage():
    value = xr.DataArray(
        np.nan,
        {
            "Women": _subscript_dict["Women"],
            "BCBehavior": _subscript_dict["BCBehavior"],
        },
        ["Women", "BCBehavior"],
    )
    value.loc[["Preg"], ["BC"]] = _delayfixed_sober_rd_miscarriage().values
    value.loc[["Preg"], ["NBC"]] = _delayfixed_sober_rd_miscarriage_1().values
    return value


_delayfixed_sober_rd_miscarriage = DelayFixed(
    lambda: xr.DataArray(
        float(sober_rd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(sober_rd_miscarriage_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: average_time_to_miscarriage(),
    lambda: xr.DataArray(
        float(sober_rd_preg_getting_pregnant_inflow().loc["Preg", "BC"])
        * float(sober_rd_miscarriage_fraction_data().loc["BC"]),
        {"Women": ["Preg"], "BCBehavior": ["BC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_rd_miscarriage",
)

_delayfixed_sober_rd_miscarriage_1 = DelayFixed(
    lambda: xr.DataArray(
        float(sober_rd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(sober_rd_miscarriage_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    lambda: average_time_to_miscarriage(),
    lambda: xr.DataArray(
        float(sober_rd_preg_getting_pregnant_inflow().loc["Preg", "NBC"])
        * float(sober_rd_miscarriage_fraction_data().loc["NBC"]),
        {"Women": ["Preg"], "BCBehavior": ["NBC"]},
        ["Women", "BCBehavior"],
    ),
    time_step,
    "_delayfixed_sober_rd_miscarriage_1",
)
