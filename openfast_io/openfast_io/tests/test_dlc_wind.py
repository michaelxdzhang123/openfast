from pathlib import Path

import pytest

from openfast_io.dlc_wind import DLCWindConfig, generate_dlc14, generate_dlc15, write_uniform_wind_file


def test_generate_dlc14_peak_gust_and_direction_change():
    config = DLCWindConfig(wind_speed=12.0, duration=20.0, dt=1.0, event_start=5.0, event_duration=10.0)

    points = generate_dlc14(config, gust_amplitude=3.0, direction_change=20.0)

    assert points[0].gust_speed == pytest.approx(0.0)
    assert points[10].gust_speed == pytest.approx(3.0)
    assert points[10].wind_dir == pytest.approx(20.0)
    assert points[-1].gust_speed == pytest.approx(0.0)


def test_generate_dlc15_peak_shear_and_writes_uniform_file(tmp_path: Path):
    config = DLCWindConfig(wind_speed=12.0, duration=20.0, dt=1.0, event_start=5.0, event_duration=10.0)

    points = generate_dlc15(config, vertical_shear_amplitude=0.2, horizontal_shear_amplitude=0.1)
    output = tmp_path / "dlc15.wnd"
    write_uniform_wind_file(points, output)

    assert points[10].linear_vertical_shear == pytest.approx(0.2)
    assert points[10].horizontal_shear == pytest.approx(0.1)
    data_lines = [line for line in output.read_text().splitlines() if not line.startswith("!")]
    assert len(data_lines) == 21
    assert len(data_lines[0].split()) == 9
