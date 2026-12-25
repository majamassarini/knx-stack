# SPDX-FileCopyrightText: 2026 Maja Massarini
# SPDX-License-Identifier: MIT

from __future__ import annotations
import socket

from knx_stack import Octect, Short
from knx_stack.definition.knxnet_ip import (
    Msg as NetMsg,
    Services,
    HEADER_SIZE_10,
)
from knx_stack.encode.knxnet_ip import header
from knx_stack.encode.knxnet_ip.core import hpai
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import knx_stack


def encode(
    state: knx_stack.State,
    msg: knx_stack.knxnet_ip.core.disconnect.req.Msg,
) -> knx_stack.Msg:
    """
    >>> import knx_stack
    >>> state = knx_stack.knxnet_ip.State(knx_stack.Medium.knxnet_ip, None, None)
    >>> state.communication_channel_id = 5
    >>> disconnect_request = knx_stack.knxnet_ip.core.disconnect.req.Msg(addr_control_endpoint='127.0.0.1',
    ...                                                                  port_control_endpoint=1234)
    >>> bus_msg = knx_stack.encode_msg(state, disconnect_request)
    >>> bus_msg
    061002090010050008017F00000104D2
    """
    ip_control_endpoint = socket.inet_aton(msg.addr_control_endpoint)
    hpai_control_endpoint = hpai.create(
        ip_control_endpoint, msg.port_control_endpoint
    )
    new_msg = NetMsg(Short(value=Services.DISCONNECT_REQUEST.value).octects)
    new_msg += NetMsg(Short(value=(2 + hpai.LENGTH + HEADER_SIZE_10)).octects)
    new_msg += NetMsg(
        [Octect(value=state.communication_channel_id), Octect(value=0)]  # type: ignore[attr-defined]
    )
    new_msg += hpai_control_endpoint
    final_msg = header.encode(state, new_msg)
    return final_msg
