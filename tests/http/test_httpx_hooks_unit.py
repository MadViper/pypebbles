from dataclasses import dataclass, field

import pytest
from httpx2 import Request, Response

from pypebbles.http.drivers.httpx.hooks import (
    AfterResponseHook,
    BeforeRequestHook,
    SignPayloadWith,
)
from pypebbles.http.drivers.httpx.transport import Httpx
from pypebbles.security import Signature


@dataclass
class Journal[ContextT]:
    events: list[str] = field(default_factory=list)

    def on_get(self, context: ContextT) -> None:
        _ = context
        self.events.append("get")

    def on_post(self, context: ContextT) -> None:
        _ = context
        self.events.append("post")

    def on_patch(self, context: ContextT) -> None:
        _ = context
        self.events.append("patch")

    def on_delete(self, context: ContextT) -> None:
        _ = context
        self.events.append("delete")


@dataclass(frozen=True)
class FixedAuthority:
    signed: list[str] = field(default_factory=list)

    def sign(self, message: str) -> Signature:
        self.signed.append(message)

        return Signature(name="X-Signature", value="signed")

    def verify(self, message: str, signature: Signature) -> bool:
        return signature == self.sign(message)


@pytest.mark.parametrize("method", ["GET", "POST", "PATCH", "DELETE"])
def test_should_dispatch_a_request_to_the_handler_for_its_method(method: str) -> None:
    journal = Journal[Request]()

    BeforeRequestHook(journal)(Request(method, "https://example.test/"))

    assert journal.events == [method.lower()]


@pytest.mark.parametrize("method", ["GET", "POST", "PATCH", "DELETE"])
def test_should_dispatch_a_response_to_the_handler_for_its_method(method: str) -> None:
    journal = Journal[Response]()
    response = Response(200, request=Request(method, "https://example.test/"))

    AfterResponseHook(journal)(response)

    assert journal.events == [method.lower()]


def test_should_ignore_methods_without_a_handler() -> None:
    journal = Journal[Request]()
    after = Journal[Response]()

    BeforeRequestHook(journal)(Request("PUT", "https://example.test/"))
    AfterResponseHook(after)(
        Response(200, request=Request("PUT", "https://example.test/"))
    )

    assert journal.events == []
    assert after.events == []


def test_should_sign_the_body_of_a_post() -> None:
    authority = FixedAuthority()
    request = Request("POST", "https://example.test/", content=b'{"a": 1}')

    SignPayloadWith(authority).on_post(request)

    assert authority.signed == ['{"a": 1}']
    assert request.headers["X-Signature"] == "signed"


def test_should_parse_a_response() -> None:
    parsed = Httpx.parse(Response(201, content=b"created"))

    assert parsed.status == 201
    assert parsed.content == b"created"
