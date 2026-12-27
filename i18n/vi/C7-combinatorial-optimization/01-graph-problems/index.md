---
title: "Các bài toán đồ thị và thế nào là một thuật toán tốt"
source: content/C7-combinatorial-optimization/01-graph-problems/index.md
source_hash: "82dacc37"
translator: agent
reviewed_by: ""
---

@fig:gopt-opening cho thấy tám thị trấn và mười hai con đường. Đi từ A đến G theo lối nào thì ngắn nhất? Những con đường nào nối tất cả các thị trấn với chi phí ít nhất? Chuyến đi nào ghé mỗi thị trấn đúng một lần, quay về nhà và ngắn nhất? Bạn có thể bắt đầu với một cây bút chì, vì mỗi câu hỏi chỉ có hữu hạn ứng viên.

::: figure fig:gopt-opening {fig=c7-gopt-opening width=0.8}
Tám thị trấn và mười hai con đường. Con số ở mỗi con đường là độ dài của nó tính bằng kilômét. Hình được vẽ trên một lưới, và mỗi độ dài là tổng của khoảng cách ngang và khoảng cách dọc giữa hai đầu của con đường.
:::

Cái khó nằm ở số ứng viên. Với tám thị trấn có 2520 chuyến đi vòng, và với ba mươi thị trấn thì có hơn $10^{30}$. Không máy tính nào thử hết được chúng. Với một số câu hỏi có một phương pháp nhanh hơn nhiều, với những câu hỏi khác thì chưa ai biết phương pháp nào như vậy, và nhìn trên bản đồ thì hai loại trông giống nhau.

Mục 1.1 đặt năm câu hỏi về bản đồ. Mục 1.2 đưa chúng về một dạng chung, và Mục 1.3 nói thế nào là một thuật toán tốt. Trong Mục 1.4, câu trả lời “không” có được một chứng chỉ. Mục 1.5 biến giá trị của nghiệm tốt nhất thành chính nghiệm đó. Mục 1.6 hỏi một câu trả lời gần với câu trả lời tốt nhất đến mức nào khi ta không biết câu trả lời tốt nhất. Mục 1.7 giải một bài toán bằng một thủ tục dành cho bài toán khác. Mục 1.8 tiến gần đến giá trị tốt nhất bao nhiêu tùy ý, với một bài toán cụ thể. Mục 1.9 giao năm câu hỏi cho một chương trình.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một câu hỏi dưới dạng một tập nền, một họ các tập chấp nhận được và các chi phí, nói kích thước của nó là gì, và kiểm thử một thuật toán bằng cách so với tìm kiếm vét cạn trên các thể hiện nhỏ;
- phân biệt thuật toán đa thức với thuật toán đa thức mạnh, và theo dõi độ dài của các số trong một lần chạy;
- đưa ra một chứng chỉ ngắn cho câu trả lời “không” của một bài toán cặp ghép hai phía và của một hệ bất đẳng thức;
- tìm một nghiệm tối ưu khi một thủ tục chỉ cho giá trị tối ưu, và chuyển nghiệm từ bài toán này sang bài toán khác theo cả hai chiều;
- chứng minh rằng một phủ đỉnh lấy từ một cặp ghép tối đại có kích thước nhiều nhất gấp đôi kích thước nhỏ nhất;
- đạt tới giá trị tốt nhất của bài toán cái túi với sai lệch không quá một số phần trăm chọn trước.

## Kiến thức cần có

Bạn cần đường đi ngắn nhất, cây khung nhỏ nhất và cặp ghép từ D1 (@alg:dijkstra, @alg:kruskal, @def:matching). Từ D12, bạn cần [[polynomial-time|thời gian đa thức]] (@def:npc-class-p), các lớp NP và coNP với các chứng chỉ của chúng (@def:npc-verifier, @def:npc-class-np), và bài toán cái túi (@def:dyp-knapsack). Định thức và quy tắc Cramer đến từ A1 (@cor:cramer), còn bổ đề Farkas đến từ C4 (@cor:cvxs-farkas-inequalities).
