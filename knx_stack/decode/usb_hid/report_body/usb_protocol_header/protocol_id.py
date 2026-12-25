# SPDX-FileCopyrightText: 2020 Maja Massarini
# SPDX-License-Identifier: MIT

from __future__ import annotations
from collections.abc import Iterable
from typing import TYPE_CHECKING, NamedTuple
from knx_stack.definition.usb_hid import ProtocolId
from knx_stack.decode.cemi import emi_id
from knx_stack.decode.usb_hid.report_body.usb_protocol_header.bus_access_server_feature import (
    service_identifier,
)

if TYPE_CHECKING:
    import knx_stack


def decode(state: knx_stack.State, msg: knx_stack.Msg) -> Iterable[NamedTuple]:
    """Decode the USB HID USB protocol header protocol identifier field from raw message bytes.

    Reads the protocol ID byte and routes to either the cEMI EMI ID decoder for
    KNX tunnel frames or the bus access server feature service identifier decoder.
    """
    head, body = msg.octect()
    result: Iterable[NamedTuple] = []
    if head.value == ProtocolId.KNXTunnel:
        result = emi_id.decode(state, body)
    elif head.value == ProtocolId.BusAccessServerFeatureService:
        result = service_identifier.decode(state, body)
    return result
