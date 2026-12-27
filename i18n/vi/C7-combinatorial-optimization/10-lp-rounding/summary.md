---
title: "Tóm tắt"
source: content/C7-combinatorial-optimization/10-lp-rounding/summary.md
source_hash: "c9f0112a"
translator: agent
reviewed_by: ""
---

- Giá trị $L$ của một bài toán quy hoạch tuyến tính chặn giá trị tối ưu, và mỗi nghiệm chấp nhận được của bài toán đối ngẫu của nó cũng vậy. Một chứng minh của tỉ số $\rho$ so sánh chi phí với một trong các số này (@eq:lpro-pattern).
- Các góc của bài toán quy hoạch cho phủ đỉnh có các thành phần 0, $\frac12$ và 1. Làm tròn lên cho tỉ số 2 (@thm:lpro-half-integral).
- Có một phủ rẻ nhất chứa mọi đỉnh có giá trị 1 và không chứa đỉnh nào có giá trị 0. Vậy chỉ còn lại phần có các giá trị một nửa (@thm:lpro-nemhauser-trotter).
- Thuật toán tham lam cho phủ tập hợp trả nhiều nhất $H_k L$. Các giá của nó chia cho $H_k$ là một nghiệm đối ngẫu chấp nhận được (@thm:lpro-greedy-set-cover).
- Một đồng xu cân đối thì tốt cho các mệnh đề tuyển dài, và bài toán quy hoạch làm đồng xu thì tốt cho các mệnh đề tuyển ngắn. Kết quả tốt hơn trong hai kết quả đạt $\frac34 L$ (@thm:lpro-max-sat).
- Các giá trị kỳ vọng có điều kiện thay đồng xu bằng một phép tính không bao giờ kém trung bình (@prop:lpro-derandomize).
- Phương pháp gốc-đối ngẫu tăng các biến đối ngẫu, mua những gì đã được trả đủ, và bỏ những gì không cần thiết. Với phủ đỉnh, nó cần thời gian tuyến tính (@thm:lpro-vertex-cover), và với đường đi ngắn nhất, nó là thuật toán Dijkstra (@prop:lpro-dijkstra).
- Các hào lớn lên cho một rừng Steiner với tỉ số $2 - \frac2k$ (@thm:lpro-steiner-forest). Chứng minh đếm các bậc trong một rừng (@lem:lpro-degrees).
- Trong một mêtric, các khách hàng trả tiền cho các địa điểm, và các địa điểm có người trả tiền chung không cùng mở. Tỉ số là 3 (@thm:lpro-facility-location).
- Một góc của một bài toán quy hoạch có ít hàng thì có ít phân số. Điều này cho tỉ số 2 với các việc trên các máy (@thm:lpro-scheduling).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L$ | giá trị của bài toán quy hoạch tuyến tính thuộc về một bài toán | @sec:lpro-opening |
| $\operatorname{opt}$ | giá trị tối ưu của một thể hiện, ở đây là chi phí của một nghiệm tốt nhất | @sec:lpro-opening |
| $f$, $k$ | số lớn nhất các tập có một phần tử chung, kích thước lớn nhất của một tập | @sec:lpro-set-cover |
| $H_k$ | số điều hòa $1 + \frac12 + \dots + \frac1k$ | @sec:lpro-set-cover |
| $\mathbb{E}(p)$ | trọng số kỳ vọng của các mệnh đề tuyển đúng với các xác suất $p$ | @sec:lpro-random |
| $\delta(U)$ | tập các cạnh có đúng một đầu mút trong $U$ | @sec:lpro-primal-dual |
| $y_U$ | biến đối ngẫu của lát cắt $\delta(U)$, bề rộng của một hào | @sec:lpro-primal-dual |
| $k$ | trong Mục 10.6: số các đỉnh bắt buộc khác nhau | @sec:lpro-steiner |
| $\alpha_j$, $\beta_{ij}$ | số tiền mà khách hàng $j$ trả, và phần góp của khách hàng này cho địa điểm $i$ | @sec:lpro-facility |
| $T^*$ | số nguyên nhỏ nhất mà bài toán quy hoạch cho các việc có nghiệm | @sec:lpro-corner |
