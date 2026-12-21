---
title: Tóm tắt
source: content/D4-probabilistic-method/01-first-moment/summary.md
source_hash: "5556c097"
translator: agent
reviewed_by: ""
---

- Phương pháp mômen bậc nhất: với một số đếm $X$ các biến cố, $\mathbb{E} X = \sum_i \mathbb{P}(A_i)$ mà không cần tính độc lập, $\mathbb{P}(X > 0) \le \mathbb{E} X$, và $X$ nhận giá trị ở cả hai phía của trung bình của nó.
- Erdős: một giải đấu trên $n$ đấu thủ có tính chất $S_k$ tồn tại khi $\binom{n}{k} (1 - 2^{-k})^{n-k} < 1$, nói riêng khi $n \ge 2k^2 2^k$. Tính chất $S_2$ cần 7 đấu thủ, và $Q_7$ có tính chất này.
- Số Ramsey: $k! > (k/e)^k$ làm chặt cận của Erdős thành $R(k,k) > (1 + o(1)) k 2^{k/2}/(e\sqrt 2)$.
- Tính chất B: một siêu đồ thị $k$-đều có ít hơn $2^{k-1}$ cạnh thì có một cách tô màu không có cạnh đơn sắc nào, nên $m(k) \ge 2^{k-1}$. Các cạnh ngẫu nhiên cho $m(k) < k^2 2^k$, và mặt phẳng Fano cho $m(3) = 7$.
- Bollobás: số cặp $(A_i, B_i)$ có kích thước $a$ và $b$ với $A_i \cap B_j = \emptyset$ đúng khi $i = j$ không vượt quá $\binom{a+b}{a}$, nhờ một thứ tự ngẫu nhiên, và lập luận này cũng chứng minh chặn Caro-Wei.
- Tô màu theo danh sách: $K_{n,n}$ là $k$-chọn được khi $n < 2^{k-1}$, và không $k$-chọn được khi $n \ge m(k)$. Vậy $\operatorname{ch}(K_{n,n}) = (1 + o(1)) \log_2 n$.
- Erdős: mọi tập gồm $n$ số nguyên khác không đều có một tập con không chứa tổng với nhiều hơn $n/3$ phần tử, nhờ một số nhân ngẫu nhiên modulo một số nguyên tố. Hằng số $1/3$ là tốt nhất có thể.
- Szele: có một giải đấu có ít nhất $n!/2^{n-1}$ đường đi Hamilton. Một số đếm có thể có trung bình lớn mà vẫn bằng không với xác suất gần 1, nên muốn số đếm dương ta cần mômen bậc hai.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S_k$ | tính chất của một giải đấu rằng mọi $k$ đấu thủ đều bị một đấu thủ khác thắng | @sec:fmm-opening |
| $Q_p$ | giải đấu thặng dư bậc hai trên các thặng dư modulo một số nguyên tố $p$ | @sec:fmm-opening |
| $m(k)$ | số cạnh nhỏ nhất của một siêu đồ thị $k$-đều không có tính chất B | @sec:fmm-property-b |
