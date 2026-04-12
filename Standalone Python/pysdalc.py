from __future__ import annotations

import warnings
from pathlib import Path
from typing import Any

import numpy as np
import pysd
import xarray as xr
from pysd.py_backend import model as model_backend
from pysd.py_backend.statefuls import DelayFixed, SMALL_VENSIM


_PATCHES_APPLIED = False


def _to_scalar(value: Any) -> float:
    """Convert arrays or sequences to a representative scalar."""
    if isinstance(value, xr.DataArray):
        return float(value.max())
    if isinstance(value, np.ndarray):
        return float(np.max(value))
    if isinstance(value, (list, tuple)):
        return float(np.max(np.asarray(value)))
    return float(value)


def _patch_delayfixed_initialize() -> None:
    def patched_initialize(self: DelayFixed, init_val=None):  # type: ignore[override]
        delay_time = _to_scalar(self.delay_time_func())
        tstep = _to_scalar(self.tstep())
        order = max(delay_time / tstep, 1)

        if order != int(order):
            warnings.warn(
                f"{self.py_name}\n"
                f"Casting delay order from {order:f} to {round(order + SMALL_VENSIM):d}"
            )

        self.order = round(order + SMALL_VENSIM)
        self.pointer = 0

        init_state_value = self.init_func() if init_val is None else init_val
        self.state = init_state_value
        self.pipe = [init_state_value] * self.order

    DelayFixed.initialize = patched_initialize  # type: ignore[assignment]


def _patch_model_state_and_ddt() -> None:
    def patched_ddt(self):
        values = np.empty(len(self._dynamicstateful_elements), dtype=object)
        for idx, component in enumerate(self._dynamicstateful_elements):
            values[idx] = component.ddt()
        return values

    def state_getter(self):
        values = np.empty(len(self._dynamicstateful_elements), dtype=object)
        for idx, component in enumerate(self._dynamicstateful_elements):
            values[idx] = component.state
        return values

    def state_setter(self, new_value):
        for component, val in zip(self._dynamicstateful_elements, new_value):
            component.update(val)

    model_backend.Model.ddt = patched_ddt  # type: ignore[assignment]
    model_backend.Model.state = property(state_getter, state_setter)


def _ensure_patches_applied() -> None:
    global _PATCHES_APPLIED
    if _PATCHES_APPLIED:
        return

    _patch_delayfixed_initialize()
    _patch_model_state_and_ddt()
    _PATCHES_APPLIED = True


def load_model() -> pysd.py_backend.model.Model:
    """Load the Vensim model with data after applying runtime patches."""
    _ensure_patches_applied()

    root = Path(__file__).resolve().parent
    mdl_path = root / "Alcohol2.mdl"
    data_path = root / "Data.csv"

    return pysd.read_vensim(mdl_path, data_files=data_path)

import matplotlib.pyplot as plt

# def main() -> None:
#     model = load_model()
#     result = model.run()
#     result["NRD[Non,BC]"].plot()
#     plt.grid()
#     print(result.head())


# if __name__ == "__main__":
#     main()


model = load_model()
result = model.run()


# here, you can choose other variable names to plot
ax = result["NRD[Non,BC]"].plot()

ax.set_title("NRD[Non,BC]")
ax.set_xlabel("Time")
ax.set_ylabel("People")

# grid with transparency
ax.grid(True, alpha=0.7)

# drop top/right borders
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

output_path = Path(__file__).resolve().parent / "example.svg"
plt.savefig(output_path)
plt.show()

