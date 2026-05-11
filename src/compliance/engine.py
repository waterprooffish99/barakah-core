from __future__ import annotations

from collections.abc import Mapping
from enum import StrEnum
from typing import Any

from src.common.exceptions import ShariahViolationError


class HaramMCC(StrEnum):
    CASINOS = "7995"
    LIQUOR_STORES = "5921"
    BREWERIES = "2082"
    TOBACCO_STORES = "5993"
    ADULT_ENTERTAINMENT = "7829"
    INTEREST_BASED_BANKS = "6012"


PROHIBITED_TERMS = {
    "interest_rate",
    "riba",
    "apr",
    "fixed_yield",
}


class ShariahEngine:
    def __init__(self) -> None:
        self._haram_mccs = {mcc.value for mcc in HaramMCC}

    def validate_halal_merchant(self, mcc: str) -> None:
        normalized = str(mcc).strip()
        if normalized in self._haram_mccs:
            raise ShariahViolationError(f"HARAM_MCC_BLOCKED:{normalized}")

    def screen_transaction_payload(self, payload: Mapping[str, Any] | dict[str, Any]) -> None:
        self._scan_for_riba_terms(payload)

        mcc_value = payload.get("mcc")
        if mcc_value is not None:
            self.validate_halal_merchant(str(mcc_value))

    def _scan_for_riba_terms(self, value: Any) -> None:
        if isinstance(value, Mapping):
            for key, nested_value in value.items():
                lowered_key = str(key).lower()
                for term in PROHIBITED_TERMS:
                    if term in lowered_key:
                        raise ShariahViolationError(f"RIBA_TERM_DETECTED:{term}")

                self._scan_for_riba_terms(nested_value)
            return

        if isinstance(value, list | tuple | set):
            for item in value:
                self._scan_for_riba_terms(item)
            return

        lowered_value = str(value).lower()
        for term in PROHIBITED_TERMS:
            if term in lowered_value:
                raise ShariahViolationError(f"RIBA_TERM_DETECTED:{term}")
