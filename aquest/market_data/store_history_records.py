# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Composite mixin for the persisted history records."""

from __future__ import annotations

from .store_history_backtests import BacktestHistoryMixin
from .store_history_discovery import StrategyDiscoveryHistoryMixin
from .store_history_screen import ScreenHistoryMixin


class HistoryRecordsMixin(BacktestHistoryMixin, StrategyDiscoveryHistoryMixin, ScreenHistoryMixin):
    pass
