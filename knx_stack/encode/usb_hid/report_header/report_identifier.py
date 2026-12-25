# SPDX-FileCopyrightText: 2020 Maja Massarini
# SPDX-License-Identifier: MIT

from __future__ import annotations
from knx_stack import Msg, Octect
from knx_stack.definition.usb_hid import KNX_DATA_EXCHANGE
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import knx_stack


def encode(state: knx_stack.State, msg: knx_stack.Msg) -> knx_stack.Msg:
    """Encode the USB HID report header report identifier field into raw message bytes.

    Prepends the KNX data exchange report identifier byte to the message,
    producing the final framed USB HID report.
    """
    packet_info = Octect(value=KNX_DATA_EXCHANGE)
    final_msg = Msg([packet_info] + msg)
    return final_msg
