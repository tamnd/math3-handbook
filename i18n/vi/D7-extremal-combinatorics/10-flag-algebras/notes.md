---
title: "Ghi chú"
source: content/D7-extremal-combinatorics/10-flag-algebras/notes.md
source_hash: "617b46f2"
translator: agent
reviewed_by: ""
---

## Lịch sử

A. W. Goodman đếm các tam giác đơn sắc năm 1959 [@goodman1959]. Quan hệ giữa số cạnh và số tam giác được nghiên cứu trong nhiều thập kỷ, và đường gấp khúc của Bollobás là một bước trên con đường đó [@bollobas1976].

Razborov đưa ra đại số cờ năm 2007 [@razborov2007]. Năm 2008, ông dùng đại số cờ để tìm mật độ tam giác nhỏ nhất [@razborov2008], và năm 2010, ông chuyển sang các siêu đồ thị 3-đều và các bài toán quy hoạch nửa xác định [@razborov2010]. Sau đó, việc tìm kiếm bằng máy tính trở thành một công cụ chuẩn. Baber và Talbot dùng công cụ này để hỏi một siêu đồ thị có thể nhảy qua những mật độ nào [@babertalbot2011].

## Đi tiếp từ đây

Chương 11 của tập này mô tả giới hạn của các đồ thị dày bằng các hàm hai biến. Trong chương đó, một đồng cấu dương trên $\mathcal{A}^\emptyset$ trở thành một đối tượng cụ thể, và các mẫu ngẫu nhiên lấy từ đối tượng này lại là các đồ thị. C4 giải thích tại sao có thể giải được các bài toán quy hoạch nửa xác định, và làm thế nào một bài toán đối ngẫu cho thấy rằng một cận là tốt nhất với $m$ của cận đó.

## Sách khác

L. Lovász trình bày đại số cờ bên cạnh giới hạn đồ thị trong Chương 16 của [@lovasz2012]. Bài tổng quan của P. Keevash [@keevash2011] trình bày phương pháp này cùng với các phương pháp khác cho các bài toán Turán trên siêu đồ thị. Bài báo đầu tiên [@razborov2007] tổng quát hơn chương này. Bài báo đó làm việc với các cấu trúc thuộc mọi loại, không chỉ với đồ thị.

Mathlib có định lý Mantel dưới dạng trường hợp $r = 2$ của `SimpleGraph.CliqueFree.card_edgeFinset_le`, tức là định lý Turán [@mathlib2026]. Vào tháng 12 năm 2026, chúng tôi không tìm thấy đại số cờ trong Mathlib. Một bước đầu tiên hữu ích sẽ là @lem:flga-chain cho các đồ thị hữu hạn.
