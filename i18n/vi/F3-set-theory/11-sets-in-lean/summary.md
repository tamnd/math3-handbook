---
title: Tóm tắt
source: content/F3-set-theory/11-sets-in-lean/summary.md
source_hash: "28ec6db9"
translator: agent
reviewed_by: ""
---

- Lean được xây dựng trên các kiểu, không phải trên các tập. Một kiểu là một loại đối tượng, và `Set α` là kiểu các vị từ trên `α`; các phép toán trên tập hợp là các phép toán trên phát biểu.
- Mỗi kiểu nằm trong một vũ trụ `Type u`, và `Type u : Type (u + 1)` (@def:stl-universe-level). Các vũ trụ đóng vai trò của các lớp thực sự của ZFC.
- `Cardinal.{u}` là thương của `Type u` theo tương đương (@prop:stl-cardinal-quotient), và `Ordinal.{u}` là thương của các thứ tự tốt theo đẳng cấu (@prop:stl-ordinal-quotient). Cả hai đều nằm trong `Type (u + 1)`.
- Nghịch lý Burali-Forti trở thành `not_small_ordinal`: `Ordinal.{u}` không tương đương với một kiểu của `Type u` (@prop:stl-not-small).
- Tiên đề chọn là một tiên đề của Lean. Cùng với `propext` và `Quot.sound`, nó là một trong ba tiên đề mà `#print axioms` cho thấy với phần lớn Mathlib, và nó cho luật bài trung.
- Một tiền tập hợp là một cây có các con được đánh chỉ số bởi một kiểu (@def:stl-pre-set). Thương của nó theo đẳng thức ngoại diên, `ZFSet`, là một mô hình của ZFC, và Mathlib chứng minh từng tiên đề (@thm:stl-zfset-axioms).
- Mathlib chứng minh $\kappa \cdot \kappa = \kappa$, định lý König và $2^{\aleph_0} \ne \aleph_\omega$ (@thm:stl-milestone); chứng minh cuối dài bốn dòng.
