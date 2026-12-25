---
title: "Ghi chú"
source: content/F9-forcing/08-easton/notes.md
source_hash: "232d3ab4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1905, Julius König chứng minh rằng với mỗi dãy tăng $\kappa_0 < \kappa_1 < \kappa_2 < \dots$ gồm các bản số khác $0$, mỗi số tự nhiên ứng với một bản số, tổng của dãy nhỏ hơn tích của dãy [@konig1905]. Ngày nay bất đẳng thức tổng quát mang tên ông, và luật độ đồng cuối được suy ra từ bất đẳng thức đó. Công thức truy hồi cho các lũy thừa có cơ số là một bản số kế tiếp nằm trong một bài báo của Felix Hausdorff năm 1904 [@hausdorff1904].

Sau công trình của Cohen, Robert Solovay nghiên cứu xem $2^{\aleph_0}$ có thể là những bản số nào [@solovay1965]. Ông cũng cho trước giá trị của hữu hạn lũy thừa trong số các lũy thừa $2^{\aleph_n}$ cùng một lúc [@kanamori2008]. Sau đó William Easton xét mọi bản số chính quy cùng một lúc. Luận án năm 1964 của ông tại Princeton được công bố vào năm 1970 [@easton1970]. Tích với các giá đặc biệt của nó và bổ đề của Mục 8.4 đến từ công trình này.

Định lý Easton để ngỏ trường hợp các bản số kỳ dị. Jack Silver công bố định lý của mình trong kỷ yếu của đại hội toán học ở Vancouver năm 1974 [@silver1975]. James Baumgartner và Karel Prikry tìm ra chứng minh sơ cấp mà chúng tôi dùng, và chứng minh đó được công bố năm 1976 [@baumgartnerprikry1976]. Menachem Magidor bắt đầu từ các bản số lớn và chỉ ra trong hai bài báo năm 1977 rằng SCH có thể sai tại $\aleph_\omega$, và rằng $\aleph_\omega$ có thể là bản số đầu tiên mà tại đó GCH không đúng [@magidor1977; @magidor1977a]. Saharon Shelah phát triển lý thuyết về các độ đồng cuối có thể có, và cuốn sách năm 1994 của ông có chặn $\aleph_{\omega_4}$ [@shelah1994].

## Đi tiếp từ đây

Mục 9.5 và Mục 9.6 cưỡng bức với một dãy các poset, trong đó mỗi poset có thể phụ thuộc vào các bộ lọc đứng trước. Thứ tự sai của Mục 8.3 là một dãy thuộc loại này có hai bước. Mục 10.8 nói về các bản số lớn đứng sau việc SCH không đúng. Các tập dừng và bổ đề Fodor trở lại trong Chương 10 khi xét các bản số đo được.

## Sách khác

Cuốn sách [@kunen2011, Chapter V] có định lý Easton cho một tập các bản số, cùng với bổ đề và tích. Cuốn sách [@jech2003, Chapter 15] có định lý cho một lớp. Chương 5 của cuốn sách đó tính các lũy thừa khi có SCH, và Chương 8 của nó có định lý Silver.

Mathlib có bất đẳng thức König dưới tên `Cardinal.sum_lt_prod` và luật độ đồng cuối dưới tên `Cardinal.lt_cof_ord_power` [@mathlib2026]. Thư viện này chưa có forcing, nên định lý Easton chưa có trong thư viện này.
