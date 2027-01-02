---
title: "Ghi chú"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/notes.md
source_hash: "034dc2dd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn Theory of Lie Groups năm 1946 của Chevalley xem các nhóm Lie là các đa tạp khả vi toàn cục, và định nghĩa một vectơ tiếp xúc tại một điểm là một phép suy dẫn của các hàm tại điểm đó [@chevalley1946]. Tập thứ hai của cuốn sách đó, năm 1951, viết bằng tiếng Pháp, nói về các nhóm đại số [@chevalley1951].

Bài báo năm 1948 của Kolchin về các nhóm ma trận đại số xuất phát từ lý thuyết Galois của các phương trình vi phân tuyến tính [@kolchin1948]. Chương đầu tiên của bài báo đó xét các nhóm ma trận xác định bởi các phương trình đa thức trên một trường đóng đại số có đặc số bất kỳ. Ở đó thành phần đơn vị là một nhóm con chuẩn tắc có chỉ số hữu hạn, như trong @thm:lnag-identity-component.

Bài báo năm 1956 của Borel có tên Groupes linéaires algébriques [@borel1956], và cuốn sách năm 1991 của ông có cùng tên đó bằng tiếng Anh [@borel1991].

## Mathlib

Trong Mathlib [@mathlib2026], các nhóm điểm là `Matrix.GeneralLinearGroup`, `Matrix.SpecialLinearGroup` và `Matrix.symplecticGroup`. Mỗi vành, nói riêng `Matrix n n R`, có móc `Ring.instBracket` với `Ring.lie_def`: `⁅X, Y⁆ = X * Y - Y * X`. Định nghĩa `LieRing.ofAssociativeRing` dựng từ móc đó một vành Lie, và các tệp về đại số Lie của Mathlib dùng định nghĩa này như một instance cục bộ. Các đại số Lie $\mathfrak{sl}_n$, $\mathfrak{sp}_{2m}$ và $\mathfrak{so}$ là `LieAlgebra.SpecialLinear.sl`, `LieAlgebra.Symplectic.sp` và `LieAlgebra.Orthogonal.so`. Mathlib không có nhóm đại số tuyến tính như một đa tạp có luật nhóm, không có thành phần đơn vị của nhóm đó, và không có ánh xạ từ một nhóm như vậy đến đại số Lie của nhóm. Vì vậy thẻ lean của mọi kết quả trong chương này bắt đầu bằng `none:` và nêu lý do.

## Sách khác

[@humphreys1975], [@springer1998] và [@borel1991] xem các nhóm đại số tuyến tính là các đa tạp trên một trường đóng đại số, như chương này. Tiêu chuẩn của @thm:lnag-equivariant là Định lý 5.3.2(iii) của [@springer1998]. [@milne2017] xem các nhóm đại số là các lược đồ nhóm kiểu hữu hạn trên một trường, như Chương 1, và các nhóm trơn trong số đó là các nhóm của chương này.
