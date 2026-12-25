# SPDX-FileCopyrightText: 2020 Maja Massarini
# SPDX-License-Identifier: MIT

from __future__ import annotations
from knx_stack import Msg, Short
from knx_stack.encode.usb_hid.report_body.usb_protocol_header import (
    header_length,
)
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import knx_stack


def encode(state: knx_stack.State, msg: knx_stack.Msg) -> knx_stack.Msg:
    """Encode the USB HID USB protocol header body length field into raw message bytes.

    Calculates and prepends the two-byte body length (excluding the four-byte
    fixed header fields) to the message, then delegates to the header_length encoder.
    """
    length = len(msg) - 4
    body_length = Short(value=length)
    new_msg = Msg([body_length.MSB, body_length.LSB] + msg)
    final_msg = header_length.encode(state, new_msg)
    return final_msg
