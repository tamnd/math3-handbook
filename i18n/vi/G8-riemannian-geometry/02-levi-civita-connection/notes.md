---
title: "Ghi chú"
source: content/G8-riemannian-geometry/02-levi-civita-connection/notes.md
source_hash: "d45f3923"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1869, Christoffel hỏi khi nào một phép đổi biến đưa một dạng toàn phương theo các vi phân thành một dạng khác [@christoffel1869]. Các ký hiệu mang tên ông xuất hiện ở đó. Ricci dựng một phép tính tensor trên các ký hiệu này, và năm 1900 ông cùng người học trò Levi-Civita viết một bài trình bày về nó [@riccilevicivita1900].

Ý nghĩa hình học xuất hiện năm 1917. Levi-Civita xét một đa tạp nằm trong một không gian Euclid và di chuyển một vectơ dọc theo một đường cong sao cho đạo hàm của nó luôn vuông góc với đa tạp [@levicivita1917]. Đó là bức tranh của @fig:lcc-opening. Ông chứng minh rằng kết quả chỉ phụ thuộc vào mêtric, và ông đọc ra độ cong từ phép vận chuyển quanh một hình bình hành nhỏ. Một năm sau, Weyl lấy phép vận chuyển làm đối tượng ban đầu, và hỏi những phép vận chuyển nào bảo toàn một mêtric sai khác một hệ số [@weyl1918] (@exr:lcc-weyl). Cartan dùng các khung động và các dạng, như trong @thm:lcc-cartan-first, và các liên thông có độ xoắn. Định nghĩa bằng hai quy tắc trong @def:lcc-connection là do Koszul đưa ra khoảng năm 1950. Ambrose và Singer chứng minh định lý của họ về holonomy năm 1953 [@ambrosesinger1953].

## Đi tiếp từ đây

Chương 3 nghiên cứu các đường cong với $D_t c' = 0$, và Chương 4 nghiên cứu tensor $R$ của liên thông Levi-Civita. Chương 5 lấy đạo hàm dọc theo các họ đường cong bằng @eq:lcc-symmetry. Chương 11 tìm liên thông của một không gian đối xứng từ đại số Lie của nó, như trong @prop:lcc-biinvariant. G11 dựng các lớp đặc trưng từ độ cong. C15 dùng @thm:lcc-levi-civita cho các mêtric không xác định dương, theo @rem:lcc-nondegenerate.

## Sách khác

[@lee2018, Chapters 4 and 5] có các liên thông trên phân thớ vectơ, phép vận chuyển và liên thông Levi-Civita. [@docarmo1992, Chapter 2] là một bản trình bày ngắn cho phân thớ tiếp xúc. [@kobayashinomizu1963, Chapters 2 and 3] bắt đầu từ các phân thớ chính và chứng minh đầy đủ định lý của Ambrose và Singer. Hãy cẩn thận với dấu và chỉ số khi bạn so sánh các sách. Có sách lấy chỉ số dưới thứ nhất của $\Gamma$ làm chỉ số của trường, và có sách định nghĩa $R$ với dấu ngược lại.

Mathlib có các liên thông trên phân thớ vectơ dưới tên `CovariantDerivative`, với điều kiện địa phương `IsCovariantDerivativeOn` [@mathlib2026]. Hiệu của hai liên thông là tensor `CovariantDerivative.difference`, như trong @prop:lcc-affine. Thư viện này có `CovariantDerivative.torsion`, và có liên thông Levi-Civita dưới tên `CovariantDerivative.leviCivitaConnection`. Tính duy nhất của nó là `CovariantDerivative.IsLeviCivitaConnection.uniqueness`. Mathlib chưa có phép vận chuyển song song và độ cong của một liên thông.
