---
title: Tô màu và tính độc lập từ phổ
source: content/D3-graph-theory/10-graphs-and-matrices/06-gmx-bounds.md
source_hash: "a0efd451"
translator: agent
reviewed_by: ""
---

Sắc số và số độc lập khó tính, nhưng các trị riêng thì dễ tính và chặn được cả hai. Mục này kết thúc bằng một dạng phổ của định lý Turán.

## Một cận trên cho sắc số

Thuật toán tham lam tô màu mọi đồ thị bằng $\Delta + 1$ màu. H. S. Wilf đã thay $\Delta$ bởi $\lambda_1$, số không bao giờ lớn hơn [@wilf1967].

::: theorem thm:gmx-wilf (Cận Wilf) {lean="none: needs the Rayleigh quotient for the largest eigenvalue and critical subgraphs; the proof is long"}
Mọi đồ thị $G$ thỏa $\chi(G) \le 1 + \lambda_1(G)$.
:::

::: proof
Theo định lý Szekeres và Wilf (@thm:vcol-szekeres-wilf), $\chi(G) \le 1 + \max_H \delta(H)$, lấy trên các đồ thị con cảm sinh $H$ của $G$. Với mỗi $H$ như vậy, bậc nhỏ nhất không vượt quá bậc trung bình, và bậc trung bình không vượt quá $\lambda_1(H)$ theo @thm:gmx-degree-bounds. Theo @thm:gmx-interlacing với $i = 1$, $\lambda_1(H) \le \lambda_1(G)$.
:::

Với $K_n$ và với các chu trình lẻ cận này đúng bằng: $\lambda_1 = n - 1$ và $\lambda_1 = 2$. Với hình sao $K_{1,n-1}$ nó cho $1 + \sqrt{n - 1}$, tốt hơn nhiều so với $\Delta + 1 = n$, nhưng vẫn còn xa $\chi = 2$.

## Các cận dưới

Một cách tô bằng $k$ màu chia $V$ thành $k$ tập độc lập. A. J. Hoffman đã chỉ ra rằng các trị riêng giới hạn mức hiệu quả của việc chia này [@hoffman1970].

::: theorem thm:gmx-hoffman (Cận Hoffman) {lean="none: rests on the interlacing of eigenvalues, which is not in Mathlib"}
Mọi đồ thị $G$ có ít nhất một cạnh thỏa
$$ \chi(G) \ge 1 - \frac{\lambda_1}{\lambda_n} . $$
:::

::: proof
Vì $\operatorname{tr} A = 0$ và $A \ne 0$, nên $\lambda_n < 0$. Theo @eq:gmx-perron-chain, $\lambda_1$ có một vectơ riêng đơn vị $\mathbf{x}$ với $x_v \ge 0$ với mọi $v$. Cho $V_1, \dots, V_k$ là các lớp màu của một cách tô bằng $k = \chi(G)$ màu. Đặt $S$ là ma trận $n \times k$ có cột $j$ bằng $\mathbf{x}$ trên $V_j$ và bằng 0 ở chỗ khác. Bỏ các cột không; còn lại $k' \le k$ cột. Chúng có giá rời nhau, nên $S^{\mathsf T}S$ là một ma trận đường chéo $E$ với các phần tử dương. Ma trận $Q = SE^{-1/2}$ có các cột trực chuẩn, và $C = Q^{\mathsf T}AQ$ là ma trận đối xứng cỡ $k'$.

Mỗi $V_j$ là tập độc lập, nên các phần tử đường chéo của $C$ bằng 0, và $\operatorname{tr} C = 0$. Đặt $\mathbf{w} = E^{1/2}\mathbf{1}$. Khi đó $Q\mathbf{w} = S\mathbf{1} = \mathbf{x}$, nên $C\mathbf{w} = Q^{\mathsf T}A\mathbf{x} = \lambda_1 Q^{\mathsf T}Q\mathbf{w} = \lambda_1\mathbf{w}$. Vậy $\lambda_1$ là một trị riêng của $C$. Với một vectơ đơn vị $\mathbf{y}$, vectơ $Q\mathbf{y}$ cũng là một vectơ đơn vị, và $\mathbf{y}^{\mathsf T}C\mathbf{y} = (Q\mathbf{y})^{\mathsf T}A(Q\mathbf{y}) \ge \lambda_n$ theo @thm:rayleigh. Vậy $k' - 1$ trị riêng còn lại của $C$ đều ít nhất bằng $\lambda_n$, và
$$ 0 = \operatorname{tr} C \ge \lambda_1 + (k' - 1)\lambda_n . $$
Chia cho $-\lambda_n > 0$: $k \ge k' \ge 1 - \lambda_1/\lambda_n$.
:::

Với một đồ thị hai phía $\lambda_n = -\lambda_1$, và cận này bằng 2. Với đồ thị Petersen nó bằng $1 + 3/2$, nên $\chi \ge 3$. Định lý Brooks (@thm:vcol-brooks) cho $\chi \le 3$, nên $\chi = 3$.

Với một đồ thị chính quy, một lập luận ngắn chặn số độc lập. Đây là **cận tỉ số**, cũng của Hoffman.

::: theorem thm:gmx-ratio-bound (Cận tỉ số) {lean="none: needs the Rayleigh quotient on the sorted eigenvalues of a graph; the proof is long"}
Cho $G$ là đồ thị $k$-chính quy trên $n$ đỉnh, có ít nhất một cạnh. Khi đó
$$ \alpha(G) \le \frac{n\,(-\lambda_n)}{k - \lambda_n} . $$ {#eq:gmx-ratio-bound}
:::

::: proof
Cho $S$ là một tập độc lập có $s$ đỉnh, và đặt $\mathbf{x} = \mathbf{1}_S - \frac{s}{n}\mathbf{1}$, trong đó $\mathbf{1}_S$ bằng 1 trên $S$ và bằng 0 ở chỗ khác. Vì $S$ độc lập, $\mathbf{1}_S^{\mathsf T}A\mathbf{1}_S = 0$. Vì $G$ là $k$-chính quy, $A\mathbf{1} = k\mathbf{1}$. Vậy
$$ \mathbf{x}^{\mathsf T}A\mathbf{x} = 0 - 2\frac{s}{n} \cdot ks + \frac{s^2}{n^2} \cdot kn = -\frac{ks^2}{n} , \qquad \mathbf{x}^{\mathsf T}\mathbf{x} = s - \frac{s^2}{n} = \frac{s(n - s)}{n} . $$
Theo @thm:rayleigh, $\mathbf{x}^{\mathsf T}A\mathbf{x} \ge \lambda_n\mathbf{x}^{\mathsf T}\mathbf{x}$. Vậy $-ks \ge \lambda_n(n - s)$, tức là $s(k - \lambda_n) \le -\lambda_n n$.
:::

Đồ thị Petersen có $n = 10$, $k = 3$ và $\lambda_n = -2$. Cận tỉ số cho $\alpha \le 20/5 = 4$, và $\alpha = 4$. Với $C_7$, $\lambda_7 = 2\cos(6\pi/7) \approx -1.80$, và cận $3.32$ cho $\alpha \le 3$, đúng bằng giá trị thật. Vì $\chi \ge n/\alpha$, cận tỉ số cho $\chi \ge 1 - k/\lambda_n$ với một đồ thị chính quy, lại là cận Hoffman.

## Một định lý Turán dạng phổ

Định lý Turán (@thm:tur-turan) chặn số cạnh của một đồ thị không chứa $K_{r+1}$. Wilf đã chứng minh $\lambda_1 \le n\left(1 - \frac1\omega\right)$, trong đó $\omega$ là số clique, bằng định lý Motzkin-Straus (@thm:tur-motzkin-straus) [@wilf1986]. V. Nikiforov đã chứng minh cận mạnh hơn $\lambda_1^2 \le 2m\left(1 - \frac1\omega\right)$ [@nikiforov2002]. Ta phát biểu cả hai không chứng minh. Vì $\lambda_1 \ge 2m/n$, mỗi cận cho $m \le \left(1 - \frac1\omega\right)\frac{n^2}{2}$, chính là cận của định lý Turán.

::: check chk:gmx-bounds
1. Tính cận tỉ số cho khối lập phương $Q_3$, với $\lambda_8 = -3$. Nó có đúng bằng giá trị thật không?
2. Cận Hoffman cho $K_{p,q}$ bằng 2. Cận Wilf cho kết quả gì?
3. Chứng tỏ rằng cận Wilf và cận Hoffman trùng nhau với $K_n$.
:::
