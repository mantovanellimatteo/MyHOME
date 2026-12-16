"""Regression tests for gateway registration on Home Assistant 2026.12."""

from copy import deepcopy
from types import SimpleNamespace
import unittest

from homeassistant.helpers.device_registry import _validate_device_info_fields

from custom_components.myhome import gateway


class GatewayMetadataTest(unittest.TestCase):
    def test_gateway_registration_fields(self):
        for manufacturer, expected in (
            (["BTicino"], "BTicino"),
            ("BTicino", "BTicino"),
            (["", " BTicino ", "Other"], "BTicino"),
            ([], None),
            (None, None),
        ):
            with self.subTest(manufacturer=manufacturer):
                data = {
                    gateway.CONF_HOST: "localhost",
                    gateway.CONF_PORT: 20000,
                    gateway.CONF_PASSWORD: "",
                    gateway.CONF_SSDP_LOCATION: None,
                    gateway.CONF_SSDP_ST: None,
                    gateway.CONF_DEVICE_TYPE: None,
                    gateway.CONF_FRIENDLY_NAME: "Gateway",
                    gateway.CONF_MANUFACTURER: manufacturer,
                    gateway.CONF_MANUFACTURER_URL: None,
                    gateway.CONF_NAME: ["MyHomeServer1"],
                    gateway.CONF_FIRMWARE: 123,
                    gateway.CONF_MAC: "00:00:00:00:00:01",
                    gateway.CONF_UDN: None,
                }
                original = deepcopy(data)
                handler = gateway.MyHOMEGatewayHandler(None, SimpleNamespace(data=data))
                fields = _validate_device_info_fields(
                    configuration_url=None,
                    hw_version=None,
                    manufacturer=handler.manufacturer,
                    model=handler.model,
                    model_id=None,
                    serial_number=None,
                    sw_version=handler.firmware,
                )
                self.assertEqual(fields["manufacturer"], expected)
                self.assertEqual(fields["model"], "MyHomeServer1")
                self.assertEqual(fields["sw_version"], "123")
                self.assertEqual(data, original)
