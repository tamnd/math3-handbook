---
title: "Ghi chú"
source: content/D15-randomized-algorithms/01-min-cut-contraction/notes.md
source_hash: "da8bb350"
translator: agent
reviewed_by: ""
---

## Lịch sử

D. R. Karger trình bày thuật toán co cạnh tại Hội nghị ACM-SIAM về Thuật toán Rời rạc vào tháng 1 năm 1993 [@karger1993]. Cùng bài báo đó chặn số lát cắt nhỏ nhất và số lát cắt gần nhỏ nhất bằng các biến cố của thuật toán, và nó cho một phiên bản song song. Vào tháng 5 năm 1993, Karger và C. Stein trình bày thuật toán đệ quy của Mục 1.6 tại Hội nghị ACM về Lý thuyết Tính toán. Bài báo tạp chí năm 1996 của họ kết hợp hai bài báo hội nghị [@kargerstein1996]. Bài báo này cho biết rằng Lomonosov đã phát triển một số ý tưởng giống như vậy một cách độc lập, cho các câu hỏi về độ tin cậy của mạng.

Trước khi có phép co cạnh, lát cắt nhỏ nhất của một đồ thị được tìm bằng các luồng, như trong Mục 1.2, hoặc bằng phương pháp năm 1992 của Nagamochi và Ibaraki [@nagamochiibaraki1992]. Phương pháp đó tìm các cạnh có thể co mà không làm thay đổi lát cắt nhỏ nhất. M. Stoer và F. Wagner đưa ra một thuật toán tất định đơn giản cùng loại năm 1997 [@stoerwagner1997]. Nó làm việc theo từng pha, và mỗi pha xếp thứ tự các đỉnh bằng một phép tìm kiếm và không dùng luồng. Thuật toán năm 2000 của Karger với các phép xếp cây [@karger2000] là kết quả của Mục 1.8.

## Đi tiếp từ đây

Chương 2 bỏ bi vào hộp và chứng minh các cận Chernoff mà @exr:mcut-sampling cần. Nó cũng chứng minh mẹo trung vị, dạng khuếch đại cho sai số hai phía. Các chương sau của cuốn sách này dùng hai loại thuật toán của Mục 1.2 từ đầu đến cuối. Cuốn C7 về tối ưu tổ hợp trình bày lát cắt nhỏ nhất toàn cục và định lý Karger ở Mục 4.8 của nó, từ góc độ của tối ưu hóa.

## Sách khác

[@motwaniraghavan1995, Chapter 1] và [@mitzenmacherupfal2017, Chapter 1] chứng minh @thm:mcut-karger từ sớm, như một ví dụ về việc phân tích một thuật toán ngẫu nhiên hóa. Bài báo [@kargerstein1996] cho các chứng minh đầy đủ của cận về số lát cắt gần nhỏ nhất và của việc phân tích phép đệ quy. [@karger1999] bắt đầu từ phép đếm các lát cắt gần nhỏ nhất và lấy mẫu các cạnh, như trong @exr:mcut-sampling.

Mathlib có các đồ thị đơn, `SimpleGraph`, và các đa đồ thị có các cạnh thuộc một kiểu cho trước, `Graph`, trong đó cho phép có khuyên. Nó có các đồ thị đơn $k$-liên thông cạnh, `SimpleGraph.IsEdgeConnected`, cùng với cận về bậc `SimpleGraph.IsEdgeConnected.le_degree`, tức là nhận xét thứ hai của Mục 1.4. Các bước ngẫu nhiên có thể viết bằng `PMF` và `PMF.bind`, và $1 + x \le e^x$ là `Real.add_one_le_exp` [@mathlib2026]. Tại commit mà cuốn sách này dùng, các thư mục về đồ thị của Mathlib không có phép co một cạnh. @exr:mcut-lean-product chứng minh công thức tích của @thm:mcut-karger bằng `Finset.prod_Icc_succ_top`.
