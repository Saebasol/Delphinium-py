from datetime import datetime

import pytest

from delphinium.client import Delphinium


@pytest.mark.asyncio
async def test_info(client: Delphinium):
    info = await client.get_info(19504)
    assert info.id == 19504
    assert isinstance(info.date, datetime)
