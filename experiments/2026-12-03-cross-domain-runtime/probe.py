"""Independently execute narrow implementations of the two IETF scenarios."""

import json
import platform
from importlib.metadata import version

from jsonpatch import apply_patch
from jsonpointer import resolve_pointer
from werkzeug.test import Client
from werkzeug.wrappers import Request, Response


def json_checks():
    original = {"a~1b": [4, 8], "a/b": [3, 9]}
    path = "/a~01b/0"
    patched = apply_patch(original, [{"op": "add", "path": path, "value": 17}])
    assert resolve_pointer(original, path) == 4
    assert resolve_pointer(original, "/a~1b/0") == 3
    assert patched == {"a~1b": [17, 4, 8], "a/b": [3, 9]}
    assert original == {"a~1b": [4, 8], "a/b": [3, 9]}
    return {
        "distinct_key_control": resolve_pointer(original, "/a~1b/0"),
        "patched": patched,
        "literal_key_index_1": patched["a~1b"][1],
    }


@Request.application
def get_representation(request):
    response = Response("fixed public example\n", mimetype="text/plain")
    response.set_etag("v7", weak=True)
    return response.make_conditional(request)


def http_checks():
    client = Client(get_representation, Response)
    rows = []
    for tag, status in [(None, 200), ('"v7"', 304), ('W/"v7"', 304), ('"v8"', 200)]:
        headers = {} if tag is None else {"If-None-Match": tag}
        response = client.get("/representation", headers=headers)
        assert response.status_code == status
        assert response.headers["ETag"] == 'W/"v7"'
        assert response.get_data() == (b"" if status == 304 else b"fixed public example\n")
        rows.append({
            "if_none_match": tag,
            "status": response.status_code,
            "etag": response.headers["ETag"],
            "body_bytes": len(response.get_data()),
        })
    return rows


if __name__ == "__main__":
    print(json.dumps({
        "python": platform.python_version(),
        "packages": {name: version(name) for name in ("jsonpatch", "jsonpointer", "Werkzeug", "MarkupSafe")},
        "json_patch": json_checks(),
        "http_get": http_checks(),
    }, indent=2))
