---
title: "Ghi chú"
source: content/G13-schemes/04-fibre-products/notes.md
source_hash: "ed66b260"
translator: agent
reviewed_by: ""
---

## Lịch sử

Weil khảo sát tích của các đa tạp trừu tượng và phép mở rộng trường bằng một miền phổ dụng, tức là một trường đóng đại số lớn chứa mọi tọa độ [@weil1946]. Grothendieck thay miền này bằng việc đổi cơ sở. Trong tập đầu của bộ *Éléments*, tích thớ có vị trí trung tâm, và một lược đồ trên một cơ sở là đối tượng chính [@grothendieck1960]. Nhờ đó, phép rút gọn modulo $p$ và phép mở rộng trường trở thành hai trường hợp của cùng một phép dựng. Công thức số chiều của @exr:fpr-field-dimension đã có trong bộ *Éléments* của Grothendieck. Sharp trình bày riêng công thức này [@sharp1977].

## Đi tiếp từ đây

Phép đổi cơ sở của chương này là nền cho Phần II. Chương 5 xét tính hữu hạn của một cấu xạ, và Chương 6 dùng đường chéo và các phép nhúng đóng. Chương 8 mô tả các lược đồ con đóng bằng các bó iđêan tựa mạch lạc. Các Chương 10 và 11 nghiên cứu các họ có các thớ trơn, hoặc có các thớ thay đổi mà không có bước nhảy. Khái niệm tổng quát của một hình vuông tích thớ nằm trong Chương 5 của F6, và tích tensor nằm trong Chương 5 của A6.

Trong Mathlib [@mathlib2026], tích thớ là `CategoryTheory.Limits.pullback`, và @lem:fpr-affine là `AlgebraicGeometry.pullbackSpecIso`. Các phép nhúng đóng là `AlgebraicGeometry.IsClosedImmersion`. Các iđêan của cấu trúc rút gọn cảm sinh trên một tập đóng là `AlgebraicGeometry.Scheme.IdealSheafData.vanishingIdeal`, và một lược đồ trên một trường có các phép đổi cơ sở đều rút gọn là `AlgebraicGeometry.GeometricallyReduced`.

## Sách khác

Hartshorne có tích thớ, thớ và phép nhúng trong Chương II, Mục 3 [@hartshorne1977]. Görtz và Wedhorn trình bày tích thớ trong Chương 4, và các tính chất hình học của các lược đồ trên một trường trong Chương 5 [@gortzwedhorn2010]. Vakil có một danh sách dài các ví dụ về tích thớ, và một phần trình bày cẩn thận về ảnh của một cấu xạ [@vakil2025]. Eisenbud và Harris tính nhiều thớ và nhiều giao với bội [@eisenbudharris2000].
