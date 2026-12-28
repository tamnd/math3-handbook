---
title: "Ghi chú"
source: content/A15-finite-group-theory/09-classical-groups/notes.md
source_hash: "0cf7c1d5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1870, Jordan nghiên cứu các nhóm phép thế tuyến tính trên $\mathbb{F}_p$ [@jordan1870]. Cuốn sách năm 1901 của Dickson trình bày các nhóm cổ điển trên mọi trường hữu hạn, cùng với cấp của chúng và các nhóm thương đơn của chúng [@dickson1901]. Năm 1937, Witt chứng minh định lý của Mục 9.3 cho các dạng toàn phương khi đặc số khác 2 [@witt1937]. Năm 1941, Arf nghiên cứu các dạng toàn phương trong đặc số 2 [@arf1941], và bất biến của ông phân biệt hai loại. Dieudonné nghiên cứu các nhóm cổ điển trên các trường bất kỳ [@dieudonne1948], còn cuốn sách năm 1957 của Artin trình bày hình học symplectic và hình học trực giao [@artin1957].

Bài báo năm 1955 của Chevalley đưa ra một cách dựng chung cho mọi kiểu [@chevalley1955c]. Steinberg công bố các kiểu xoắn của ông năm 1959 [@steinberg1959a]. Tits cũng độc lập tìm ra ${}^3D_4$ và ${}^2E_6$. Tiếp theo là các nhóm của Suzuki và Ree, trong các năm 1960 và 1961. Năm 1964, Tits chứng minh một định lý tổng quát về tính đơn [@tits1964]. Lý thuyết của ông về các building nằm trong [@tits1974].

Chúng tôi chưa đọc hết các công trình này. Để viết chương này, chúng tôi chỉ mở bản đánh máy ở Yale của tập bài giảng [@steinberg2016] và bảng các cấp trong [@konig2009]. Những điều chúng tôi nói về các công trình khác dựa vào các bản ghi trong danh mục thư viện và những gì các tác giả khác viết về chúng.

## Đi tiếp từ đây

Trong Chương 11, bảng của @thm:liet-table là một phần lớn của danh sách mọi nhóm đơn hữu hạn. T5 có lý thuyết về các dạng trên những trường khác, và A9 giải thích các kiểu từ $A_m$ đến $G_2$ đến từ đâu. A26 nghiên cứu các đặc trưng của các nhóm này, và G25 nghiên cứu các building của chúng.

## Sách khác

[@grove2002] trình bày các nhóm cổ điển ở mức độ của cuốn sách này, và [@aschbacher2000, Chapter 7] trình bày các không gian có dạng. [@wilson2009, Chapters 3 and 4] mô tả tất cả các họ. [@malletesterman2011, Part III] suy ra các nhóm hữu hạn từ các nhóm đại số, và [@kleidman1990] nghiên cứu các nhóm con tối đại.

Mathlib định nghĩa `Matrix.symplecticGroup` và `Matrix.unitaryGroup` trên các vành tổng quát [@mathlib2026]. Chúng tôi không tìm thấy ở đó cấp của các nhóm này trên các trường hữu hạn, và cũng không tìm thấy các định lý về tính đơn.
