# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""v2 feature engineering.

Point-in-time fundamentals snapshots for LLM analysts; later: earnings
surprise features, KPI momentum, cross-sector lead-lag, feature importance
(MDA/MDI/SFI).
"""

from hedge_fund.features.snapshot import (
    FundamentalsSnapshot,
    InsufficientData,
    PeriodFundamentals,
    build_snapshot,
)

__all__ = [
    "FundamentalsSnapshot",
    "InsufficientData",
    "PeriodFundamentals",
    "build_snapshot",
]
