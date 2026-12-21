from datetime import date, datetime
from unittest.mock import AsyncMock

import pytest

from delphinium.client import Delphinium


@pytest.mark.asyncio
async def test_galleryinfo(client: Delphinium):
    galleryinfo = await client.get_galleryinfo(19504)
    assert galleryinfo.tags[0].female
    assert isinstance(galleryinfo.date, datetime)
    assert isinstance(galleryinfo.datepublished, date)


@pytest.mark.asyncio
async def test_galleryinfo_with_nhentaigalleryid(client: Delphinium, monkeypatch):
    data = await client.http.get_galleryinfo(19504)
    data["nhentaigalleryid"] = 467613
    monkeypatch.setattr(client.http, "get_galleryinfo", AsyncMock(return_value=data))

    galleryinfo = await client.get_galleryinfo(19504)

    assert galleryinfo.id == 19504
    assert galleryinfo.nhentaigalleryid == 467613


@pytest.mark.asyncio
async def test_galleryinfo_with_null_nhentaigalleryid(client: Delphinium, monkeypatch):
    data = await client.http.get_galleryinfo(19504)
    data["nhentaigalleryid"] = None
    monkeypatch.setattr(client.http, "get_galleryinfo", AsyncMock(return_value=data))

    galleryinfo = await client.get_galleryinfo(19504)

    assert galleryinfo.id == 19504
    assert galleryinfo.nhentaigalleryid is None
