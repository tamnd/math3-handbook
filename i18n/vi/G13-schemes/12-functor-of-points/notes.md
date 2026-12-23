---
title: "Ghi chú"
source: content/G13-schemes/12-functor-of-points/notes.md
source_hash: "24d33251"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1954 của Yoneda nói về các nhóm Ext của các môđun [@yoneda1954]. Mac Lane đặt tên bổ đề theo tên ông. Phần thứ nhất của bộ Éléments định nghĩa các điểm của một lược đồ với giá trị trong một lược đồ khác [@grothendieck1960, Section 3.4]. Phần thứ ba có một mục về các hàm tử biểu diễn được [@grothendieck1961, Chapter 0, Section 8]. Tháng 5 năm 1961, Grothendieck có một bài giảng về các lược đồ Hilbert tại Séminaire Bourbaki [@grothendieck1961b]. Bài giảng dựng các lược đồ từ hàm tử của chúng: lược đồ các thương của một bó mạch lạc, và lược đồ Hilbert là một trường hợp riêng. Hệ quả 5.3 trong bài đó tìm các không gian tiếp xúc của các lược đồ này.

Trong một bài giảng năm 1962, Cartier định nghĩa một nhóm đại số là một hàm tử biểu diễn được từ các đại số giao hoán đến các nhóm [@cartier1962]. Đây là cách nhìn của @sec:fop-groups.

## Đi tiếp từ đây

Bổ đề Yoneda và các phần tử phổ dụng nằm trong F6, Chương 4. Chương 10 của G7 trình bày đa tạp Grassmann trên một trường cùng với các phương trình của nó. Trong tập này, đường tròn khởi đầu là một tập nghiệm. Chương này đã dùng các điểm của Chương 3, các tích thớ của Chương 4, tiêu chuẩn định giá của Chương 6 và tính chất nâng của Chương 10. Tính chất đó là một khẳng định về các hàm tử: với một lược đồ trơn, các điểm nâng được một cách địa phương dọc theo các phép làm dày lũy linh (@thm:smo-lifting).

Đối đồng điều của các bó nằm trong A10, và G14 áp dụng nó cho các lược đồ. Nhờ nó ta có thể tính không gian tiếp xúc của lược đồ Picard. A11 nghiên cứu các lược đồ nhóm afin, G19 lấy các ánh xạ étale làm phủ, G23 trình bày các stack, và X6 trình bày các tập cô đặc.

Trong Mathlib [@mathlib2026], ta không tìm thấy định lý nào tương ứng với @thm:fop-grassmannian, @prop:fop-tangent-grassmannian hay @prop:fop-points-on-line. Tệp `Mathlib/AlgebraicGeometry/Sites/Representability.lean` có định lý tổng quát về các hàm tử biểu diễn được, và `AlgebraicGeometry/Group/Affine.lean` so sánh các lược đồ nhóm afin với các đại số Hopf.

## Sách khác

Chương VI của Eisenbud và Harris là một lời giới thiệu thân thiện về các hàm tử điểm, với các không gian tiếp xúc và các lược đồ Hilbert [@eisenbudharris2000]. Görtz và Wedhorn dùng các hàm tử ngay từ đầu, và Chương 8 của họ chứng minh định lý về các hàm tử biểu diễn được và dựng lược đồ Grassmann [@gortzwedhorn2010]. Mumford giới thiệu các điểm với giá trị trong một lược đồ ở Chương II của The Red Book [@mumford1999]. Vakil có nhiều bài tập về các tính chất phổ dụng và các lược đồ Grassmann [@vakil2025].
