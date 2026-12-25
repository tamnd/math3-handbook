---
title: "Bài tập"
source: content/D4-probabilistic-method/12-thresholds/exercises.md
source_hash: "cc02aa34"
translator: agent
reviewed_by: ""
---

::: exercise exr:kkc-two-or-one {level=1}
Cho $\mathcal{F}$ là họ tăng gồm các tập con của $\{1, 2, 3\}$ chứa $\{1, 2\}$ hoặc $\{3\}$. Tìm $\mu_p(\mathcal{F})$ dưới dạng một đa thức, và tìm $p_c(\mathcal{F})$ chính xác đến bốn chữ số thập phân. Tìm phủ rẻ nhất tại mỗi $p$, và tính $q(\mathcal{F})$.
:::

::: exercise exr:kkc-triangles {level=1}
Cho $X$ là tập $6$ cạnh của $K_4$, và cho $\mathcal{F}$ là họ tăng gồm các đồ thị trên $[4]$ có một tam giác. Tìm một phủ có chi phí $1/2$ tại $p = 1/2$, và một phủ có chi phí $1/2$ tại $p = 1/4$ gồm $2$ phần tử. Chứng minh rằng $q(\mathcal{F}) \ge 1/2$.
:::

::: exercise exr:kkc-find-sunflower {level=1}
Tìm một hoa hướng dương có $3$ cánh hoa trong họ $\{1, 2, 8\}$, $\{1, 3, 6\}$, $\{2, 5, 7\}$, $\{2, 6, 7\}$, $\{3, 4, 9\}$, $\{4, 7, 8\}$, $\{4, 8, 9\}$. Nó có phải là hoa hướng dương duy nhất không? @thm:kkc-erdos-rado có buộc một họ gồm $7$ tập kích thước $3$ phải chứa một hoa hướng dương như vậy không?
:::

::: exercise exr:kkc-pm-four {level=1}
Chứng minh rằng độ đo đều trên $3$ cặp ghép hoàn hảo của $K_4$, các phần tử tối tiểu của $\mathcal{F}_3$ trong @ex:kkc-three-families, là $\tau$-trải với $\tau = 1/\sqrt{3}$, và không với $\tau$ nào nhỏ hơn. @prop:kkc-spread-bound cho những cận nào cho $q$ và $q_f$? So sánh chúng với $q = 1/\sqrt{6}$.
:::

::: exercise exr:kkc-rounds-ten {level=1}
Với $\ell = 10$, liệt kê các cận $\ell_0, \ell_1, \dots$ của các vòng trong @sec:kkc-park-pham và tìm $r$. Tính cận $\frac{1}{4} \sum_{i=1}^{r} 2^{-\ell_{i-1}}$ cho $\mathbb{E}[C]$. Với $\rho = 0.1$, so sánh $p' = 1 - (1 - \rho)^r$ với $r \rho$.
:::

::: exercise exr:kkc-cover-cost {level=2}
Cho $\mathcal{F}$ là một họ tăng không tầm thường, và cho $c(p)$ là chi phí nhỏ nhất của một phủ của $\mathcal{F}$ tại $p$. Chứng minh rằng $\mu_p(\mathcal{F}) \le c(p)$ với mỗi $p \in [0, 1]$, và suy ra @thm:kkc-q-le-pc. Chứng minh rằng dấu bằng xảy ra với mỗi $p$ khi $\mathcal{F}$ là họ tăng gồm các tập chứa một tập cố định $A$.
:::

::: exercise exr:kkc-rows-m {level=2}
Cho $m \ge 1$ và $n \ge 2$, và cho $\mathcal{F}$ là họ tăng gồm các tập con của $[m] \times [n]$ giao với mỗi hàng trong $m$ hàng. Chứng minh rằng $1/(2n) \le q(\mathcal{F}) < 1/n$. Đặt $L = \ln(m / \ln 2)$. Chứng minh rằng $p_c(\mathcal{F}) \ge L/(n + L)$. Với $m = n^3$, so sánh $p_c(\mathcal{F}) / q(\mathcal{F})$ với $\ln \ell(\mathcal{F})$.
:::

::: exercise exr:kkc-erdos-rado-most {level=2}
Chứng minh rằng một họ gồm nhiều hơn $w! \, (r - 1)^w$ tập khác nhau, mỗi tập có nhiều nhất $w$ điểm, chứa một hoa hướng dương có $r$ cánh hoa. Hãy thêm các điểm mới vào mỗi tập, khác nhau cho các tập khác nhau, để mọi tập có kích thước $w$.
:::

::: exercise exr:kkc-sunflower-graph {level=2}
Cho $r \ge 2$. Không dùng @thm:kkc-erdos-rado, chứng minh rằng một đồ thị có nhiều hơn $2 (r - 1)^2$ cạnh thì có $r$ cạnh rời nhau từng đôi hoặc $r$ cạnh tại cùng một đỉnh. Chứng minh rằng $K_{r-1, r-1}$ không có cả hai điều đó.
:::

::: exercise exr:kkc-fixed-set {level=2}
Cho $g$ là một phủ yếu của một họ tăng không tầm thường $\mathcal{F}$, với chi phí $c$ tại $p$. Chứng minh rằng $\mu_p(\mathcal{F}) \le c$, và suy ra @prop:kkc-fractional. Với họ tăng gồm các tập chứa một tập cố định $A$ có $a \ge 1$ điểm, tính $q$, $q_f$ và $p_c$.
:::

::: exercise exr:kkc-lean-upset {level=2 lean=true}
Trong Lean, cho `kkcFamily` là họ các tập con của `Fin 3` chứa `{0, 1}` hoặc chứa `2`. Chứng minh `IsUpperSet kkcFamily`, và dùng `IsUpperSet.compl` để suy ra rằng phần bù của nó là một tập dưới. Làm tương tự cho họ các tập chứa một phần tử của một `Finset` các tập cho trước.
:::

::: exercise exr:kkc-compute-ratio {level=2 compute=true}
Lấy ngẫu nhiên $50$ họ trên nhiều nhất $8$ điểm. Với mỗi họ, tính $\mu_p$ bằng @alg:kkc-mu-p, $p_c$ bằng @alg:kkc-critical và $q$ bằng @alg:kkc-expectation-threshold. In ra $p_c / (q \ln \ell)$ cho các họ có $\ell \ge 2$. Tỉ số lớn nhất nhỏ hơn $46.2$ bao nhiêu?
:::

::: exercise exr:kkc-fragment-uniform {level=3}
Cho $\mathcal{H}'$, $m$ và $M_t$ như trong @lem:kkc-fragment, với $|X| = N$, nhưng cho $W$ là một tập con ngẫu nhiên đều của $X$ có kích thước $w$, với $w + t \le N$. Chứng minh rằng
$$ \mathbb{E}[M_t] \le \binom{m}{t} \binom{N}{w + t} \Big/ \binom{N}{w} . $$
:::

::: exercise exr:kkc-thirds {level=3}
Chạy chứng minh của @thm:kkc-park-pham với $\rho = 64 p$ và các cận $\ell_i = \lfloor \ell_{i-1}/3 \rfloor$. Chứng minh rằng $p_c(\mathcal{F}) \le 64 \, q(\mathcal{F}) \big( \lfloor \log_3 \ell \rfloor + 1 \big)$. Cận nào tốt hơn khi $\ell$ lớn?
:::

::: exercise exr:kkc-hamilton-path {level=3}
Cho $n \ge 2$, và cho $\mathcal{F}$ là họ tăng gồm các đồ thị trên $[n]$ có một đường đi Hamilton. Chứng minh rằng độ đo đều trên các đường đi Hamilton của $K_n$ là $(2e/n)$-trải, và suy ra $p_c(\mathcal{F}) \le 32 e \big( \lfloor \log_2 (n - 1) \rfloor + 1 \big) / n$.
:::

::: exercise exr:kkc-partite-matching {level=3}
Cho $k \ge 2$ và $n \ge 1$. Cho $V_1, \dots, V_k$ là các tập rời nhau, mỗi tập có $n$ điểm, và cho $X = V_1 \times \dots \times V_k$ là tập các cạnh có thể có, mỗi cạnh có một điểm trong mỗi phần. Cho $\mathcal{F}$ là họ tăng gồm các tập cạnh có một cặp ghép hoàn hảo. Chứng minh rằng $p_c(\mathcal{F}) \le 16 (e/n)^{k-1} \big( \lfloor \log_2 n \rfloor + 1 \big)$.
:::

::: exercise exr:kkc-epsilon {level=4}
Cho $0 < \varepsilon \le 1$, cho $\mathcal{F}$ là một họ tăng không tầm thường, và đặt $p = 16 \, \varepsilon^{-2} q(\mathcal{F}) \big( \lfloor \log_2 \ell \rfloor + 1 \big)$. Chứng minh rằng $\mu_p(\mathcal{F}) \ge 1 - \varepsilon$ khi $p \le 1$. Hãy thay đổi $\rho$ trong chứng minh của @thm:kkc-park-pham.
:::

::: exercise exr:kkc-duality {level=4 source=frankston2021}
Cho $\mathcal{F}$ là một họ tăng không tầm thường không là $p$-nhỏ yếu. Dùng đối ngẫu quy hoạch tuyến tính, chứng minh rằng các phần tử tối tiểu của nó mang một độ đo $(2p)$-trải. Gọi $\tau^*$ là cận dưới đúng của các $\tau$ mà với chúng các phần tử tối tiểu mang một độ đo $\tau$-trải. Suy ra $q_f(\mathcal{F}) \le \tau^* \le 2 q_f(\mathcal{F})$.
:::
