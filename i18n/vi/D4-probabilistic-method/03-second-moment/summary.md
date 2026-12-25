---
title: Tóm tắt
source: content/D4-probabilistic-method/03-second-moment/summary.md
source_hash: "7c9e4bba"
translator: agent
reviewed_by: ""
---

- Nếu $X \ge 0$ và $\operatorname{Var} X = o((\mathbb{E} X)^2)$ thì $\mathbb{P}(X = 0) \le \operatorname{Var} X / (\mathbb{E} X)^2 \to 0$, và $X / \mathbb{E} X \to 1$ theo xác suất. Với một số đếm các biến cố, $\operatorname{Var} X \le \mu + \Delta$.
- Bất đẳng thức Paley-Zygmund $\mathbb{P}(X > \theta \, \mathbb{E} X) \ge (1 - \theta)^2 (\mathbb{E} X)^2 / \mathbb{E}[X^2]$ dùng được khi phương sai cùng bậc với bình phương của trung bình. Nó cho $\mathbb{P}(F \ge 1) \ge 1/2$ với các điểm bất động của một hoán vị ngẫu nhiên.
- Với mọi $g(N) \to \infty$, với hầu hết mọi $n \le N$, số $\omega(n)$ các ước nguyên tố phân biệt cách $\ln \ln N$ không quá $g(N) \sqrt{\ln \ln N}$ (Hardy và Ramanujan, với chứng minh của Turán). Erdős và Kac chứng minh một luật phân phối chuẩn.
- Một tập $k$ số nguyên trong $[n]$ có các tổng tập con phân biệt thỏa mãn $n \ge (2^{k + 1} - 3)/(3 \sqrt{3k})$, theo bất đẳng thức Chebyshev cho một tổng tập con ngẫu nhiên.
- Ngưỡng cho một bản sao của $K_4$ trong $G(n, p)$ là $n^{-2/3}$.
- Số clique của $G(n, 1/2)$ nhận một trong hai giá trị liên tiếp whp, hoặc $k_0 - 1$ và $k_0$, hoặc $k_0$ và $k_0 + 1$. Ở đây $k_0 = 2 \log_2 n - 2 \log_2 \log_2 n + O(1)$, và với hầu hết $n$, số clique bằng $k_0$ whp.
- Với $K_4$ có thêm một cạnh treo và $p = n^{-a}$, $2/3 < a < 5/7$, số bản sao trung bình dần tới vô cùng, nhưng whp không có bản sao nào.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $i \sim j$ | các chỉ số $i$ và $j$ có thể cho các biến cố phụ thuộc | @sec:smm-opening |
| $\mu$ | tổng các xác suất của các biến cố $A_i$, trung bình của số đếm của chúng | @sec:smm-opening |
| $\Delta$ | tổng của $\mathbb{P}(A_i \cap A_j)$ trên các cặp có thứ tự với $i \sim j$ | @sec:smm-opening |
| $\Omega(n)$ | số ước nguyên tố của $n$, tính cả bội | @sec:smm-hardy-ramanujan |
| $X_H$ | số bản sao của một đồ thị $H$ trong $G(n, p)$ | @sec:smm-k4 |
| $a_H$ | số tự đẳng cấu của một đồ thị $H$ | @sec:smm-k4 |
| $X_k$ | số các clique có $k$ đỉnh trong $G(n, 1/2)$ | @sec:smm-clique |
| $f(k)$ | số trung bình các clique có $k$ đỉnh trong $G(n, 1/2)$ | @sec:smm-clique |
| $k_0$ | $k$ lớn nhất với $f(k)$ ít nhất bằng 1 | @sec:smm-clique |
| $\omega(G)$ | số clique của một đồ thị $G$ | @sec:smm-clique |
