# Changelog

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.1 — work-in-progress checkpoint

- dxf_from_unfold() now includes `bends` key in output dict, matching generator-templates.md specification
- The bends list contains per-bend records with: angle, direction, r_in, allowance, line, flange_lengths, nearest_cut_distance
- All 8 existing tests pass including test_dxf_workflow_with_unfold

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

### unfolded-core
- Initial release with thickness detection, bend detection, flange tree, bend allowance, and Unfolded output

### dxf-workflow
- $dxf skill: flat pattern of bent part workflow
- Enhanced dxf exporter with shape metadata (area, type) for CUT/BEND layers
- End-to-end test: test_dxf_workflow_with_unfold

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### unfold-core improvements
- Bend direction detection (UP/DOWN) from adjacent flange normals
- Flange length calculation per bend record
- Nearest cut/hole distance from bend tangent

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
