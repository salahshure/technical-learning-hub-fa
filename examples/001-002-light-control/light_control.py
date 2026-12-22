"""Switch a KNX light on, read its status feedback, then switch it off.

ETS group addresses used in this example:
- 1/1/1: living-room ceiling light, switch command (DPT 1.001)
- 1/1/2: living-room ceiling light, status feedback (DPT 1.001)

Install: pip install xknx
Run only on a KNX/IP installation you are allowed to control.
"""

import asyncio

from xknx import XKNX
from xknx.devices import Light


async def main() -> None:
    async with XKNX() as xknx:
        light = Light(
            xknx,
            name="Living room ceiling light",
            group_address_switch="1/1/1",
            group_address_switch_state="1/1/2",
        )
        xknx.devices.async_add(light)

        await light.set_on()
        await asyncio.sleep(2)
        print(f"Status feedback: {light.state}")

        await light.set_off()
        await asyncio.sleep(2)
        print(f"Status feedback: {light.state}")


if __name__ == "__main__":
    asyncio.run(main())
