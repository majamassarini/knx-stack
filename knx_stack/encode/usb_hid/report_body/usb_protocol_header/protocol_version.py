# SPDX-FileCopyrightText: 2020 Maja Massarini
# SPDX-License-Identifier: MIT

from __future__ import annotations
from knx_stack import Msg, Octect
from knx_stack.encode.usb_hid.report_header import packet_info
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import knx_stack


def encode(state: knx_stack.State, msg: knx_stack.Msg) -> knx_stack.Msg:
    """Encode the USB HID USB protocol header protocol version field into raw message bytes.

    Prepends a zero protocol version byte to the message, then delegates to
    the packet_info encoder.
    """
    header_length = Octect(value=0)
    new_msg = Msg([header_length] + msg)
    final_msg = packet_info.encode(state, new_msg)
    return final_msg
