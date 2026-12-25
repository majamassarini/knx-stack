# SPDX-FileCopyrightText: 2020 Maja Massarini
# SPDX-License-Identifier: MIT

from __future__ import annotations
from collections.abc import Iterable
from knx_stack.definition.layer.application.a_property_value_write.con import (
    Msg,
)
from knx_stack.decode.layer.application import a_property_value
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import knx_stack


def decode(state: knx_stack.State, msg: knx_stack.Msg) -> Iterable[Msg]:
    """
    >>> import knx_stack
    >>> asap = knx_stack.ASAP(0)
    >>> address_table = knx_stack.AddressTable(knx_stack.Address(0x102C), [], 255)
    >>> association_table = knx_stack.AssociationTable(address_table, {})
    >>> state = knx_stack.State(knx_stack.Medium.usb_hid, association_table, knx_stack.GroupObjectTable())
    >>> con = knx_stack.decode_msg(state, knx_stack.usb_hid.Msg.make_from_str("01131800080010010300002E0096600000102C0603D7007B1021FF"))
    >>> con
    [PropertyValueWriteCon FF status 0 (object index 0, property id 123, number of elements 1, start index 33 for asap 0)]
    """
    property_values = a_property_value.decode(state, msg)
    property_values_read = [
        Msg(
            asap=property_value.asap,
            object_index=property_value.object_index,
            property_id=property_value.property_id,
            number_of_elements=property_value.number_of_elements,
            start_index=property_value.start_index,
            data=property_value.data,  # type: ignore[arg-type]
            status=state.ldata.status,
        )
        for property_value in property_values
    ]
    return property_values_read
