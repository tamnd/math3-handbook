---
title: "Ghi chú"
source: content/A9-lie-algebras/04-killing-form/notes.md
source_hash: "132da481"
translator: agent
reviewed_by: ""
---

## Lịch sử

Killing nghiên cứu phương trình đặc trưng của $\operatorname{ad} x$ và các bất biến mà các hệ số của nó cho [@killing1888]. Khi $L = [L, L]$, hệ số thứ hai là $-\tfrac12\kappa(x, x)$ (@exr:kill-char-poly). Luận án năm 1894 của Cartan đưa ra các chứng minh đầy đủ cho phân loại các đại số đơn của Killing. Nó dùng dạng toàn phương này cho hai tiêu chuẩn của chương này [@cartan1894]. Về sau Cartan cũng phân loại các dạng thực [@hawkins2000].

## Đi tiếp từ đây

Chương 5 dùng dạng vết của các môđun khác để dựng phần tử Casimir và để chứng minh định lý Weyl. Chương 6 thu hẹp $\kappa$ lên một đại số con Cartan và có được không gian euclid của các nghiệm.

Trong Mathlib [@mathlib2026] các dạng này là `LieModule.traceForm` và `killingForm`. Định lý `LieModule.isNilpotent_derivedSeries_of_traceForm_eq_zero` gần với @thm:kill-cartan-solvable. Nó giả thiết rằng toàn bộ dạng vết bằng $0$, và nó kết luận rằng $[L, L]$ tác động bằng các ánh xạ lũy linh. @cor:kill-solvable-killing là `LieAlgebra.isSolvable_of_killingForm_apply_lie_eq_zero`. Lớp `LieAlgebra.IsKilling` nói rằng $\kappa$ không suy biến, và @thm:kill-cartan-semisimple là `LieAlgebra.hasTrivialRadical_iff_isKilling`. @thm:kill-derivations-inner là `LieDerivation.IsKilling.exists_eq_ad`. @prop:kill-sl-n và @prop:kill-solvable-converse chưa có trong Mathlib.

## Sách khác

[@humphreys1972, Chapter II] chứng minh các kết quả của các Mục 4.4 đến 4.7 trong các Mục 4 và 5 của nó, với cùng bổ đề vết. [@erdmannwildon2006, Chapter 9] trình bày các tiêu chuẩn Cartan trên $\mathbb{C}$ bằng phép liên hợp phức, như trong @exr:kill-trace-lemma. [@jacobson1962, Chapter III] làm việc trên một trường bất kỳ có đặc số $0$.
