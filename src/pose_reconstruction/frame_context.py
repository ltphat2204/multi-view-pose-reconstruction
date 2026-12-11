"""Frame clock provenance; no geometry or annotation normalization."""
import csv
from .sources import load_json
import math
from decimal import Decimal, InvalidOperation
from pathlib import Path

TUTORIAL = 'https://docs.ego-exo4d-data.org/tutorials/pose/'
MAPPING = 'timesync data rows [timesync_start_idx + 1:timesync_end_idx], zero-based, excluding header; sequential take frames from 0'
IMAGE_SPACES = {'video': 'original_video', 'annotation': 'undistorted_annotation', 'alignment_validated': False}


def frame_context(dataset, take, camera, frame):
    selected = dataset._selected_frame(take, camera, frame)
    metadata = selected['metadata']
    try:
        start, end = metadata['timesync_start_idx'], metadata['timesync_end_idx']
        if any(isinstance(x, bool) or not isinstance(x, int) for x in (start, end)) or not 0 <= start < end:
            raise ValueError('invalid synchronization indices')
        capture_path = dataset.root / 'captures.json'
        capture_stat = capture_path.stat()
        capture_key = (capture_stat.st_mtime_ns, capture_stat.st_size)
        cached_captures = getattr(dataset, '_capture_catalog', None)
        if cached_captures is None or cached_captures[0] != capture_key:
            cached_captures = (capture_key, load_json(capture_path))
            dataset._capture_catalog = cached_captures
        captures = cached_captures[1]
        matches = [c for c in captures if c['capture_uid'] == metadata['capture_uid']]
        if len(matches) != 1:
            raise ValueError('missing or conflicting capture_uid')
        source = (Path(matches[0]['root_dir']) / 'timesync.csv').as_posix()
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError(f'takes.json/captures.json: {take}: {error}') from error
    timestamp = {'available': False, 'value': None, 'reason': None, 'units': 'nanoseconds', 'reference_clock': None,
                 'source': source, 'source_row': None, 'source_column': None, 'mapping_convention': MAPPING, 'evidence': TUTORIAL}
    if frame >= end - start - 1:
        timestamp['reason'] = 'Frame excluded by documented synchronization end boundary; no capture time extrapolated'
    else:
        row_index = start + 1 + frame
        # Retain only this take's mapped rows; invalidate when the source changes.
        path = dataset.root / source
        stat = path.stat()
        cache_key = (source, stat.st_mtime_ns, stat.st_size, start, end)
        cache = getattr(dataset, '_timesync_rows', {})
        if cache_key not in cache:
            from itertools import islice
            with path.open(newline='') as stream:
                reader = csv.DictReader(stream)
                columns = [c for c in (reader.fieldnames or []) if c.endswith('_214-1_capture_timestamp_ns')]
                if len(columns) != 1:
                    raise ValueError(f'{source}: expected one Aria RGB capture timestamp column, found {columns}')
                cache = {cache_key: (columns[0], list(islice(reader, start + 1, end)))}
            dataset._timesync_rows = cache
        column, rows = cache[cache_key]
        timestamp.update(source_row=row_index, source_column=column, reference_clock=column.split('_214-1_')[0] + ' capture clock')
        offset = row_index - start - 1
        row = rows[offset] if offset < len(rows) else None
        if row is None:
            raise ValueError(f'{source}: missing synchronization data row {row_index} for {take} frame {frame}')
        value = row.get(column)
        if value is None:
            raise ValueError(f'{source}: data row {row_index}: missing {column}')
        if not value.strip():
            timestamp['reason'] = 'Capture timestamp cell is empty'
        else:
            try:
                number = Decimal(value)
                if not number.is_finite() or number != number.to_integral_value():
                    raise ValueError('expected finite integral nanoseconds')
                timestamp.update(available=True, value=int(number))
            except (InvalidOperation, ValueError) as error:
                raise ValueError(f'{source}: data row {row_index}, {column}: invalid timestamp {value!r}') from error
    fps = dataset.config.get('fps')
    relative = frame / fps if isinstance(fps, (int, float)) and not isinstance(fps, bool) and math.isfinite(fps) and fps > 0 else None
    return {'take_uid': selected['selection']['take_uid'], 'camera': camera, 'frame_number': frame,
            'video_relative_time_seconds': relative, 'video_time_source': 'configuration fps; playback time only',
            'capture_timestamp': timestamp, 'image_spaces': dict(IMAGE_SPACES)}
