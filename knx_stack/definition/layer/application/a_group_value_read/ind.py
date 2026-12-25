# SPDX-FileCopyrightText: 2020 Maja Massarini
# SPDX-License-Identifier: MIT

from __future__ import annotations
from typing import TYPE_CHECKING, NamedTuple

if TYPE_CHECKING:
    import knx_stack


class Msg(NamedTuple):
    """GroupValueRead indication message."""

    asap: knx_stack.ASAP
    dpt: knx_stack.datapointtypes.DPT

    def __repr__(self):
        return "GroupValueReadInd ({} for asap {})".format(self.dpt, self.asap)
