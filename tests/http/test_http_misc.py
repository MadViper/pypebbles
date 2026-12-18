from dataclasses import dataclass, field

from pypebbles import JsonDict
from pypebbles.http import HttpMethod, HttpRequest, HttpResponse, status
from pypebbles.http.domain import HttpDispatcher
from pypebbles.http.domain.hooks import NoHook
from pypebbles.http.security import SignPayloadWith
from pypebbles.security import Signature


@dataclass
class Recorder:
    delivered: list[HttpMethod] = field(default_factory=list)

    def deliver(self, request: HttpRequest, using: HttpMethod) -> HttpResponse:
        _ = request
        self.delivered.append(using)

        return HttpResponse(status=status.HTTP_200_OK)


@dataclass(frozen=True)
class FixedAuthority:
    def sign(self, message: str) -> Signature:
        return Signature(name="X-Sign", value=f"sig:{message}")

    def verify(self, message: str, signature: Signature) -> bool:
        return signature == self.sign(message)


def test_should_dispatch_every_http_method() -> None:
    transport = Recorder()
    dispatcher = HttpDispatcher(HttpRequest(), transport)

    dispatcher.post()
    dispatcher.get()
    dispatcher.patch()
    dispatcher.delete()
    dispatcher.put()

    assert transport.delivered == [
        HttpMethod.post,
        HttpMethod.get,
        HttpMethod.patch,
        HttpMethod.delete,
        HttpMethod.put,
    ]


def test_should_not_change_the_request_with_no_hook() -> None:
    request = HttpRequest()

    assert NoHook().before(HttpMethod.get, request) is request


def test_should_sign_json_posts() -> None:
    request = HttpRequest().with_json(JsonDict().with_a(a=1))

    signed = SignPayloadWith[object](FixedAuthority()).before(HttpMethod.post, request)

    assert signed.headers["X-Sign"] == 'sig:{"a": 1}'


def test_should_not_sign_other_methods_or_empty_bodies() -> None:
    hook = SignPayloadWith[object](FixedAuthority())
    with_json = HttpRequest().with_json(JsonDict().with_a(a=1))
    empty = HttpRequest()

    assert hook.before(HttpMethod.get, with_json) is with_json
    assert hook.before(HttpMethod.post, empty) is empty


def test_should_expose_http_status_codes() -> None:
    assert status.HTTP_201_CREATED == 201
    assert status.HTTP_404_NOT_FOUND == 404
    assert status.HTTP_500_INTERNAL_SERVER_ERROR == 500
