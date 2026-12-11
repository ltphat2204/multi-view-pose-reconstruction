"""Shared read-only source operations for access and preparation."""
import hashlib
import json
from pathlib import Path


def load_json(path):
    """Reject repeated keys before any source content can be overwritten."""
    path = Path(path)
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f'duplicate object key {key!r}')
            result[key] = value
        return result
    try:
        return json.loads(path.read_text(), object_pairs_hook=unique_object)
    except (ValueError, UnicodeError) as error:
        raise ValueError(f'{path.as_posix()}: malformed JSON: {error}') from error


def annotation_source(selection, kind):
    return f"annotations/ego_pose/{selection['split']}/{kind}/annotation/{selection['take_uid']}.json"


def file_sha256(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()
