---
title: "Tóm tắt"
source: content/C7-combinatorial-optimization/01-graph-problems/summary.md
source_hash: "51f915d1"
translator: agent
reviewed_by: ""
---

- Một thể hiện của một bài toán tối ưu tổ hợp có một tập nền hữu hạn, một họ các tập chấp nhận được do một quy tắc xác định, và các chi phí (@def:gopt-problem). Họ này có thể rỗng, và các chi phí có thể âm.
- Trong một thuật toán đa thức mạnh, số bước không phụ thuộc vào kích thước của các chi phí, và mọi số đều ngắn (@def:gopt-strongly-polynomial). Phép khử là một thuật toán như vậy, vì mỗi phần tử là thương của hai định thức con (@thm:gopt-gauss).
- Một câu hỏi có đặc trưng tốt nếu cả “có” và “không” đều có chứng chỉ ngắn (@def:gopt-good-characterization). Một hệ hữu tỉ $Ax \le b$ hoặc có một nghiệm ngắn, hoặc có một vectơ Farkas ngắn (@prop:gopt-lp-certificate).
- Một thủ tục cho giá trị tối ưu cho ta một nghiệm tối ưu với $\lvert E \rvert + 1$ lần gọi: lần lượt tăng từng chi phí thêm 1, và giữ lần tăng nếu giá trị không đổi (@thm:gopt-self-reduction).
- Một tỉ số so sánh câu trả lời với giá trị tối ưu trên mọi thể hiện (@def:gopt-ratio). Các đầu mút của một cặp ghép tối đại là một phủ đỉnh với tỉ số 2 (@thm:gopt-vertex-cover-two).
- Một bài toán nới lỏng cho phép nhiều hơn và không tốn hơn, nên giá trị của nó chặn giá trị tối ưu (@def:gopt-relaxation).
- Cặp ghép có trọng số lớn nhất và cặp ghép hoàn hảo có chi phí nhỏ nhất chuyển được qua lại với nhau (@prop:gopt-matching-transform). Hành trình khép kín ngắn nhất chính là lộ trình ngắn nhất của bao đóng mêtric (@prop:gopt-metric-closure).
- Bài toán cái túi có một sơ đồ xấp xỉ hoàn toàn đa thức với $O(n^3/\varepsilon)$ bước số học, nhờ các giá trị làm tròn và một bảng theo giá trị (@def:gopt-fptas, @thm:gopt-knapsack-fptas).
- Tìm kiếm vét cạn (@alg:gopt-brute-force) là trọng tài cho các thuật toán nhanh trên các thể hiện nhỏ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{opt}$ | giá trị tối ưu của một thể hiện | @sec:gopt-instance |
| $c(F)$ | tổng các chi phí $c(e)$ của các phần tử $e$ của $F$ | @sec:gopt-instance |
| $\delta(U)$ | tập các cạnh có đúng một đầu trong $U$ | @sec:gopt-instance |
| $\nu(G)$ | kích thước lớn nhất của một cặp ghép của $G$ | @sec:gopt-characterization |
| $\beta(G)$ | kích thước nhỏ nhất của một phủ đỉnh của $G$ | @sec:gopt-characterization |
| $d(u, v)$ | chi phí nhỏ nhất của một đường đi từ $u$ đến $v$ | @sec:gopt-transform |
| $L(i, p)$ | trọng lượng nhỏ nhất của một tập lấy từ $i$ đồ vật đầu tiên có giá trị $p$ | @sec:gopt-knapsack |
