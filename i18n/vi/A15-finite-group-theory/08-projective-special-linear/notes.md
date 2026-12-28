---
title: "Ghi chú"
source: content/A15-finite-group-theory/08-projective-special-linear/notes.md
source_hash: "e3e9052c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Galois nghiên cứu các nhóm $\mathrm{PSL}_2(p)$ khi xét các phương trình của phép chia các hàm elliptic. Trong lá thư cuối cùng của ông, ngày 29 tháng 5 năm 1832, ông nói rằng một phương trình bậc $p + 1$ chỉ có thể được thay bằng một phương trình bậc $p$ khi $p = 5, 7, 11$ [@galois1846]. Với mỗi trường hợp, ông đưa ra một cách ghép $p + 1$ điểm thành các cặp. Với $p = 11$, đó là sáu cặp đỉnh đối nhau của khối hai mươi mặt đều trong @ex:pslq-eleven. Dickson nhận xét rằng Galois phát biểu định lý mà không chứng minh, và ông nêu tên một số chứng minh về sau [@dickson1901, § 262].

Jordan trình bày các nhóm tuyến tính trên trường $\mathbb{F}_p$ trong cuốn sách năm 1870 của ông [@jordan1870]. Năm 1893, Moore công bố rằng các nhóm $\mathrm{PSL}_2(q)$ là nhóm đơn, và cũng trong bài báo ấy ông phân loại các trường hữu hạn [@moore1893]. Dickson mở rộng điều này cho mọi $n$ và $q$. Cuốn sách năm 1901 của ông có tính đơn của $\mathrm{PSL}_n(q)$, danh sách các nhóm con của $\mathrm{PSL}_2(q)$ và nhiều đẳng cấu [@dickson1901]. Chứng minh ngắn của tính đơn trong Mục 8.4 có nguồn gốc từ một bài ngắn của Iwasawa năm 1941 [@iwasawa1941].

Khoảng năm 1899, Schottenfels chứng minh rằng có hai nhóm đơn cấp 20160 không đẳng cấu với nhau [@schottenfels1899]. Trong hai bài báo năm 1955, Artin so sánh cấp của các nhóm đơn đã biết khi ấy [@artin1955; @artin1955b]. Các đẳng cấu và các tự đẳng cấu của các nhóm $\mathrm{PSL}_n$ trên mọi trường do Schreier và van der Waerden tìm ra năm 1928 [@schreierwaerden1928]. Phân tích trong Mục 8.5 mang tên Bruhat, người nghiên cứu nó cho các nhóm Lie năm 1956 [@bruhat1956].

Chúng tôi chưa đọc hết các công trình này. Để viết chương này, chúng tôi chỉ mở lá thư [@galois1846] và cuốn sách [@dickson1901]. Những điều chúng tôi nói về các công trình khác dựa vào các bản ghi trong danh mục thư viện, các bài điểm sách và điểm bài báo, và những gì các tác giả khác viết về chúng.

## Đi tiếp từ đây

Chương 9 nghiên cứu các nhóm ma trận bảo toàn một dạng, và chứng minh $A_8 \cong \mathrm{PSL}_4(2)$. Trong Chương 11, nhóm $\mathrm{PSL}_3(4)$ là điểm bắt đầu của một cách dựng ba nhóm Mathieu. Cũng ở đó, các nhóm $\mathrm{PSL}_n(q)$ có chỗ của mình trong danh sách mọi nhóm đơn hữu hạn. Trong G6, nhóm cấp 168 lại xuất hiện, lần này là nhóm đối xứng của đường bậc bốn Klein. Đây là một đường cong bậc 4, và các điểm phức của nó tạo thành một mặt có ba lỗ. Trong A11, phân tích Bruhat là một công cụ cho các nhóm đại số trên một trường bất kỳ, và các nhóm con $B$ và $U$ có tên gọi tổng quát của chúng. A26 nghiên cứu các đặc trưng của $\mathrm{GL}_n(q)$.

## Sách khác

[@grove2002] là một cuốn sách về mọi nhóm cổ điển ở mức độ của cuốn sách này. [@rotman1995, Chapters 8 and 9] trình bày tính đơn và mối liên hệ với các nhóm Mathieu. [@aschbacher2000, Chapters 4 and 7] có các nhóm tuyến tính với các phép co dịch của chúng, rồi đến các không gian có dạng. [@huppert1967, Chapter II] có một chứng minh đầy đủ của danh sách Dickson. [@wilson2009, Chapter 3] là một tổng quan về cấu trúc của mọi nhóm cổ điển.

Mathlib có bổ đề Iwasawa dưới tên `MulAction.IwasawaStructure`, các ma trận $1 + cE_{ij}$ dưới tên `Matrix.transvection`, và tính đơn khi $n = 2$ trên các trường có ít nhất bốn phần tử dưới tên `Matrix.ProjectiveSpecialLinearGroup.rank_two_simple` [@mathlib2026]. Chúng tôi không tìm thấy trường hợp $n \ge 3$ ở đó.
