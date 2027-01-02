---
title: "Ghi chú"
source: content/A11-algebraic-groups/01-affine-group-schemes/notes.md
source_hash: "4540673b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cartier định nghĩa một nhóm đại số là một hàm tử biểu diễn được từ các đại số giao hoán đến các nhóm tại hội nghị Brussels năm 1962 [@cartier1962]. Trong cùng bài giảng đó, ông mô tả đối ngẫu mà đối ngẫu Cartier là trường hợp hữu hạn của nó. Andruskiewitsch và Ferrer Santos mô tả cả hai điểm này [@andruskiewitsch2009, Section 3.2]. Trong một chú thích, Cartier thông báo rằng một lược đồ nhóm kiểu hữu hạn trong đặc số $0$ là rút gọn [@milne2015a, Aside 3.45]. Ông chỉ gợi ý chứng minh; [@milne2015a, Aside 3.44] phác thảo chứng minh qua vành phân bậc tại $e$ mà Mục 1.6 đi theo.

Ngôn ngữ hàm tử trở thành khung chuẩn qua xêmina của Demazure và Grothendieck từ năm 1962 đến năm 1964, được xuất bản năm 1970 [@demazuregrothendieck1970], và qua cuốn sách của Demazure và Gabriel năm 1970 [@demazuregabriel1970]. Trong cả hai, một lược đồ nhóm không nhất thiết trơn.

## Mathlib

Trong Mathlib [@mathlib2026], một đại số Hopf là `HopfAlgebra`, phạm trù các đại số Hopf giao hoán là `CommHopfAlgCat`, và `AlgebraicGeometry.hopfSpec` gửi một đại số Hopf giao hoán đến lược đồ nhóm của nó. Các đại số Hopf của một đại số nhóm và của các đa thức Laurent là `MonoidAlgebra.instHopfAlgebra` và `LaurentPolynomial.instHopfAlgebra`. Mathlib không có đại số Lie của lược đồ nhóm, không có hạt nhân Frobenius và không có đối ngẫu Cartier.

## Sách khác

[@milne2017] xem các nhóm đại số là các lược đồ nhóm kiểu hữu hạn trên một trường, và bản sơ bộ [@milne2015a] của sách đó là miễn phí; sách trình bày đối ngẫu Cartier trong Chương 13 và các thương trong Chương 7. [@demazuregabriel1970] dùng ngôn ngữ hàm tử của chương này, và [@demazuregrothendieck1970] là tập đầu tiên của SGA 3, về các lược đồ nhóm trên một lược đồ cơ sở.
