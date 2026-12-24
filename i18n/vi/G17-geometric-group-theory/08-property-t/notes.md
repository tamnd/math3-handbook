---
title: "Ghi chú"
source: content/G17-geometric-group-theory/08-property-t/notes.md
source_hash: "83580c1e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kazhdan định nghĩa tính chất này năm 1967 và dùng nó để chứng tỏ rằng nhiều dàn là hữu hạn sinh và có abel hóa hữu hạn [@kazhdan1967]. Bài báo của ông cũng chứa ý tưởng về tính chất tương đối. Năm 1973, nhờ tính chất này, Margulis tìm ra các đồ thị giãn nở tường minh đầu tiên [@margulis1973]. Delorme chứng minh rằng tính chất (T) cho các điểm bất động trên các không gian Hilbert [@delorme1977], còn Guichardet đã chứng minh điều ngược lại trước đó [@guichardet1972]. Watatani tìm ra mối liên hệ với các cây [@watatani1982].

Carter và Keller chứng minh tính sinh bị chặn cho $SL(n, \mathbb{Z})$ với $n \geq 3$ [@carterkeller1983]. Burger tìm ra các hằng số tường minh cho cặp gồm $SL(2, \mathbb{Z})$ và dàn $\mathbb{Z}^2$ [@burger1991], và Shalom kết hợp hai kết quả này thành một chứng minh trực tiếp cho $SL(n, \mathbb{Z})$ [@shalom1999]. Tiêu chuẩn với đồ thị liên kết nằm trong bài báo của Żuk [@zuk2003].

Phương trình của Ozawa xuất hiện dưới dạng bản thảo vào tháng 12 năm 2013 [@ozawa2016], và chẳng bao lâu sau Netzer và Thom giải nó cho $SL(3, \mathbb{Z})$ bằng máy tính [@netzerthom2015]. Mục 8.8 kể phần còn lại của câu chuyện cho đến năm 2026.

## Đi tiếp từ đây

G30 dùng tính chất (T) cho các dàn trong các nhóm Lie có hạng cao, và N51 xét các nhóm compact địa phương, với chúng $S$ là một tập compact. Về các biểu diễn unita của các nhóm compact, xem A8. D1 xét các trị riêng của đồ thị. Chương 9 gặp lại đồ thị $L(X, R)$ tại đỉnh của một phức gồm các tam giác, với một điều kiện khác cho nó.

## Sách khác

Cuốn sách chuẩn là của Bekka, de la Harpe và Valette [@bekka2008]. Cuốn này xét các nhóm compact địa phương và có nhiều ví dụ hơn hẳn. Druţu và Kapovich có một chương nhìn các nhóm như các không gian mêtric [@drutukapovich2018, Chapter 19]. Bài tổng quan [@hoory2006] cho thấy các đồ thị giãn nở có ích cho những việc gì.

Mathlib có các toán tử unita, các toán tử dương và vành nhóm với tên `MonoidAlgebra` [@mathlib2026]. Ta không tìm thấy cả tính chất (T) lẫn các họ đồ thị giãn nở ở đó.
