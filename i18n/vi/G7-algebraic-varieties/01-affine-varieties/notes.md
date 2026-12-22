---
title: "Ghi chú"
source: content/G7-algebraic-varieties/01-affine-varieties/notes.md
source_hash: "36ed4ab1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hilbert chứng minh định lý về các không điểm năm 1893 như một công cụ cho lý thuyết các bất biến [@hilbert1893]. Rabinowitsch suy ra dạng mạnh của nó từ dạng yếu trong một bài báo dài một trang, với một biến thêm vào [@rabinowitsch1930]. Chính biến đó làm cho $D(f)$ thành một đa tạp afin trong @prop:avar-principal. Lasker phân tích các iđêan đa thức thành các iđêan nguyên sơ năm 1905 [@lasker1905], và Noether suy ra các phân tích như vậy từ điều kiện dây chuyền năm 1921 [@noether1921].

Năm 1944 Zariski đặt một tôpô lên tập các định giá của một trường các hàm đại số và chứng minh rằng không gian này là tựa compact [@zariski1944]. Tôpô trên các đa tạp được cho bởi các tập không điểm mang tên ông.

Motzkin và Taussky chứng minh năm 1955 rằng đa tạp các cặp ma trận giao hoán là bất khả quy [@motzkintaussky1955]. Đó là @exr:avar-commuting. Ax chứng minh định lý của @exr:avar-ax bằng cách đưa về các trường hữu hạn [@ax1969].

## Đi tiếp từ đây

Chương 2 thêm các điểm ở vô cực và chứng minh cùng một từ điển cho các đa tạp xạ ảnh. Chương 3 định nghĩa các hàm trên các tập mở không phải là tập mở chính, và các ánh xạ được cho bởi các phân thức. Các Chương 4 và 5 bàn về số chiều và các không gian tiếp xúc. Mục cuối của Chương 12 trở lại với các điểm đóng của phổ, và nói các hàm lũy linh thêm vào điều gì.

Trong Mathlib [@mathlib2026], `MvPolynomial.zeroLocus` và `MvPolynomial.vanishingIdeal` là các ánh xạ $V$ và $I$ cho các đa thức. Định lý không điểm mạnh là `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`, và phần 3 của @thm:avar-dictionary với $X = \mathbb{A}^n$ là `MvPolynomial.isMaximal_iff_eq_vanishingIdeal_singleton`. Các điểm đóng của một không gian tôpô là `closedPoints`.

## Sách khác

[@shafarevich2013, Chapter I] bàn về các tập đóng và các ánh xạ đa thức trong Mục 2 và các tập bất khả quy trong Mục 3. [@reid1988, Chapter II] là một khóa học đầu tiên ngắn gọn với cùng từ điển này. [@harris1992, Lectures 1 and 2] cho rất nhiều ví dụ, phần lớn là xạ ảnh. [@mumford1999] bắt đầu từ các đa tạp với các tập đóng bất khả quy và đi tiếp đến các lược đồ.
