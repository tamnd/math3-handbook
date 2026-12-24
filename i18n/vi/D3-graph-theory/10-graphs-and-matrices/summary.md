---
title: "Tóm tắt"
source: content/D3-graph-theory/10-graphs-and-matrices/summary.md
source_hash: "c01d3607"
translator: agent
reviewed_by: ""
---

- Phổ của một đồ thị cho biết $n$, $m$ và số tam giác, nhưng không cho biết đồ thị: $K_{1,4}$ và $C_4 + K_1$ là đồng phổ.
- Cauchy-Binet: $\det(MN) = \sum_S \det M_S \det N^S$. Cùng với $L_v = B_v^{\mathsf T}B_v$ nó chứng minh định lý ma trận-cây: $\tau(G)$ bằng mọi phần bù đại số của $L$, và $\tau(G) = \mu_2 \cdots \mu_n/n$. Điều này cho $\tau(K_n) = n^{n-2}$ và $\tau(Q_3) = 384$.
- Với một đồ thị có hướng, $\tau_r(D) = \det L^{+}_r$. BEST: $\operatorname{ec}(D) = \tau_r(D)\prod_v(\deg^{+}(v) - 1)!$ với một $D$ liên thông và cân bằng. Có $(k!)^{k^{n-1}}/k^n$ dãy de Bruijn.
- Tutte: $\det T(G) \ne 0$ khi và chỉ khi $G$ có một cặp ghép hoàn hảo. Cùng với Schwartz-Zippel, các giá trị ngẫu nhiên theo môđun một số nguyên tố $q$ kiểm tra cặp ghép hoàn hảo với sai số nhiều nhất $n/q$. Hạng của $T(G)$ bằng $2\nu(G)$. Kasteleyn đã đếm các cách lát domino của một hình chữ nhật.
- $\bar d \le \lambda_1 \le \Delta$. Với $G$ liên thông, vectơ Perron dương và $\lambda_1$ là trị riêng đơn. Đồ thị hai phía có phổ đối xứng. Số trị riêng phân biệt lớn hơn đường kính. Các đồ thị con cảm sinh đan xen.
- Wilf: $\chi \le 1 + \lambda_1$. Hoffman: $\chi \ge 1 - \lambda_1/\lambda_n$. Cận tỉ số: $\alpha \le n(-\lambda_n)/(k - \lambda_n)$ với $G$ là $k$-chính quy. Với đồ thị Petersen, $\alpha = 4$ và $\chi = 3$.
- Độ liên thông đại số $\mu_2$ dương đúng với các đồ thị liên thông, và $\mu_2 \le \kappa$ với các đồ thị không đầy đủ. Một vectơ Fiedler cho một lát cắt phổ, và bất đẳng thức Cheeger gắn $\mu_2$ với các chỗ thắt cổ chai.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lambda_i$ | trị riêng lớn thứ $i$ của ma trận kề của một đồ thị | @sec:gmx-matrices |
| $\mu_i$ | trị riêng nhỏ thứ $i$ của ma trận Laplace của một đồ thị | @sec:gmx-matrices |
| $\tau(G)$ | số cây khung của một đồ thị | @sec:gmx-matrix-tree |
| $\tau_r(D)$ | số cây có hướng về gốc $r$ của $D$ | @sec:gmx-best |
| $\operatorname{ec}(D)$ | số chu trình Euler của một đồ thị có hướng | @sec:gmx-best |
| $T(G)$ | ma trận Tutte của một đồ thị $G$, với biến $x_{ij}$ tại $(i, j)$ và $-x_{ij}$ tại $(j, i)$ với mỗi cạnh $ij$ | @sec:gmx-tutte-matrix |
