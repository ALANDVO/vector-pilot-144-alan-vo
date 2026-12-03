"""
Tests for cadgen.unfold
"""

import math
import pytest
from build123d import Box, Face, Solid, Plane, Vector
from build123d import BuildPart, BuildSketch, Rectangle, extrude


def test_detect_thickness_simple():
    """Test thickness detection on a simple flat plate."""
    from cadgen.unfold import detect_thickness
    
    # Create a flat plate: two parallel faces 2mm apart
    with BuildPart() as part:
        Box(100, 50, 2.0)
    
    thickness = detect_thickness(part.part)
    assert abs(thickness - 2.0) < 1e-6


def test_detect_thickness_cube():
    """Test thickness detection on a cube (has clear thickness = side length)."""
    from cadgen.unfold import detect_thickness
    
    # Cube - has clear thickness = 10
    with BuildPart() as part:
        Box(10, 10, 10)
    
    thickness = detect_thickness(part.part)
    assert abs(thickness - 10.0) < 1e-6


def test_compute_bend_allowance():
    """Test bend allowance formula."""
    from cadgen.unfold import compute_bend_allowance
    
    # 90 deg bend, r_in=2mm, K=0.33, t=2mm
    # BA = θ·(r + K·t) = (π/2) * (2 + 0.33*2) = 1.5708 * 2.66 = 4.178
    ba = compute_bend_allowance(math.pi/2, 2.0, 0.33, 2.0)
    expected = (math.pi/2) * (2.0 + 0.33 * 2.0)
    assert abs(ba - expected) < 1e-6


def test_unfold_flat_plate():
    """Test unfolding a flat plate (no bends)."""
    from cadgen.unfold import unfold
    
    with BuildPart() as part:
        Box(100, 50, 2.0)
    
    result = unfold(part.part, k_factor=0.33, kerf=0.0)
    
    assert result.profile is not None
    assert result.bend_lines == []
    assert result.bends == []
    # Area should be ~5000 mm²
    assert abs(result.profile.area - 5000) < 10


def test_unfold_with_kerf():
    """Test unfolding with kerf offset - just verify it runs without error."""
    from cadgen.unfold import unfold
    
    with BuildPart() as part:
        Box(100, 50, 2.0)
    
    result = unfold(part.part, k_factor=0.33, kerf=0.1)
    
    assert result.profile is not None
    # Kerf applied - just verify it doesn't crash

def test_bend_table():
    """Test bend allowance with bend table."""
    from cadgen.unfold import unfold, compute_bend_allowance
    
    with BuildPart() as part:
        Box(100, 50, 2.0)
    
    # Bend table: (thickness, radius, angle_deg) -> deduction
    bend_table = {
        (2.0, 2.0, 90.0): 3.5,  # custom deduction
    }
    
    result = unfold(part.part, k_factor=0.33, bend_table=bend_table, kerf=0.0)
    
    assert result.profile is not None
    assert result.bend_lines == []
    assert result.bends == []
    # Flat plate - bend table not used but should not crash


def test_detect_bends_no_bends():
    """Test bend detection on flat plate returns empty list."""
    from cadgen.unfold import detect_thickness, detect_bends
    
    with BuildPart() as part:
        Box(100, 50, 2.0)
    
    thickness = detect_thickness(part.part)
    bends = detect_bends(part.part, thickness)
    
    assert bends == []


if __name__ == "__main__":
    pytest.main([__file__, "-v"])




def test_dxf_workflow_with_unfold():
    """Test that dxf export works with unfold results.
    
    Verifies the dxf exporter can process profile and bend_lines
    from an unfold result and produce structured output with shape info.
    """
    from cadgen import unfold, dxf
    from build123d import Box, BuildPart
    
    # Create a flat plate and unfold it
    with BuildPart() as part:
        Box(100, 50, 2.0)
    
    result = unfold.unfold(part.part, k_factor=0.33, kerf=0.15)
    
    # Export as DXF with CUT and BEND layers
    gen = lambda: {"CUT": result.profile, "BEND": result.bend_lines}
    export = dxf(gen)
    output = export()
    
    # Verify output structure
    assert "layers" in output
    assert "shape_count" in output
    assert "shape_info" in output
    assert "CUT" in output["layers"]
    assert "BEND" in output["layers"]
    assert output["shape_count"] == 2
    # Profile (Face) should have area info
    assert "area" in output["shape_info"]["CUT"]
    # Bend lines (list) should have type info
    assert "type" in output["shape_info"]["BEND"]
    assert output["shape_info"]["CUT"]["type"] == "Face"
    assert output["shape_info"]["BEND"]["type"] == "list"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

