# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
# SPDX-FileCopyrightText: 2022-2026 CodeRyo Studio, Chien-Hsun Chang, and contributors
# SPDX-License-Identifier: GPL-2.0-or-later
"""Composable signal strategies."""

from bybit_predict.strategies.base import Strategy
from bybit_predict.strategies.legacy import LegacyRuleBasedStrategy

__all__ = ["LegacyRuleBasedStrategy", "Strategy"]
