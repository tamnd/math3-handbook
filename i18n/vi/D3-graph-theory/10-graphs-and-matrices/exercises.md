---
title: "Bài tập"
source: content/D3-graph-theory/10-graphs-and-matrices/exercises.md
source_hash: "fe1407c4"
translator: agent
reviewed_by: ""
---

::: exercise exr:gmx-star-spectrum {level=1 compute=true}
Tìm phổ và phổ Laplace của hình sao $K_{1,3}$ bằng tay. Kiểm tra cả hai bằng `Eigenvalues` trong `examples/D3/spectral`.
:::

::: exercise exr:gmx-kite-trees {level=1 compute=true}
Cho $G$ là $K_4$ bớt một cạnh. Tìm $\tau(G)$ dưới dạng $\det L_v$, và một lần nữa từ phổ Laplace $0, 2, 4, 4$. Kiểm tra số đó bằng `TreeCount`.
:::

::: exercise exr:gmx-tutte-c4 {level=1}
Viết ma trận Tutte của chu trình $1, 2, 3, 4$ và tính định thức của nó. Những đơn thức nào đến từ hai cặp ghép hoàn hảo?
:::

::: exercise exr:gmx-complete-bipartite-trees {level=2}
Chứng tỏ rằng phổ Laplace của $K_{p,q}$ gồm $0$, $q$ với bội $p - 1$, $p$ với bội $q - 1$, và $p + q$. Suy ra $\tau(K_{p,q}) = p^{q-1}q^{p-1}$.
:::

::: exercise exr:gmx-star-lambda {level=2}
Chứng tỏ rằng $\lambda_1(K_{1,n-1}) = \sqrt{n - 1}$. Sau đó chứng tỏ rằng $\lambda_1(G) \ge \sqrt{\Delta(G)}$ với mọi đồ thị $G$, bằng một vectơ thử trong @thm:rayleigh.
:::

::: exercise exr:gmx-petersen-trees {level=2 compute=true}
Tìm phổ Laplace của đồ thị Petersen từ phổ của nó, và chứng tỏ rằng nó có 2000 cây khung. Kiểm tra số đó bằng `TreeCount`.
:::

::: exercise exr:gmx-cube-ratio {level=2}
Dùng @thm:gmx-ratio-bound để chứng tỏ $\alpha(Q_d) \le 2^{d-1}$, và tìm một tập độc lập có cỡ này. @thm:gmx-hoffman cho kết quả gì với $Q_d$?
:::

::: exercise exr:gmx-complement-laplacian {level=2}
Chứng tỏ rằng $L(\bar G) = nI - J - L(G)$, và các trị riêng Laplace của $\bar G$ là $0$ và các số $n - \mu_i$ với $i = 2, \dots, n$. Dùng điều này để chứng tỏ $\tau(K_n - e) = (n - 2)n^{n-3}$.
:::

::: exercise exr:gmx-lagrange {level=3}
Áp dụng @thm:gmx-cauchy-binet cho ma trận $2 \times m$ là $M$ với các hàng $(a_1, \dots, a_m)$ và $(b_1, \dots, b_m)$, và $N = M^{\mathsf T}$. Suy ra đồng nhất thức Lagrange
$$ \Big( \sum_i a_i^2 \Big) \Big( \sum_i b_i^2 \Big) - \Big( \sum_i a_ib_i \Big)^2 = \sum_{i < j} (a_ib_j - a_jb_i)^2 , $$
và suy ra bất đẳng thức Cauchy-Schwarz.
:::

::: exercise exr:gmx-complete-digraph-circuits {level=3 compute=true}
Cho $K_n^{*}$ là đồ thị có hướng trên $n$ đỉnh với cả hai cung giữa mỗi hai đỉnh. Chứng tỏ rằng $\operatorname{ec}(K_n^{*}) = n^{n-2}\big((n-2)!\big)^n$. Kiểm tra các trường hợp $n = 3$ và $n = 4$ bằng `EulerCircuits`.
:::

::: exercise exr:gmx-find-matching {level=3}
Tìm một cặp ghép hoàn hảo bằng @alg:gmx-tutte-test: đi qua các cạnh một lần, và xóa một cạnh khi đồ thị không có cạnh đó vẫn qua được phép thử. Chứng tỏ rằng, khi mọi phép thử đều trả lời đúng, các cạnh còn lại tạo thành một cặp ghép hoàn hảo. Chặn xác suất sai bởi $mn/q$.
:::

::: exercise exr:gmx-odd-cycle-bounds {level=3}
Cho $n$ lẻ. Tính cận Hoffman và cận tỉ số cho $C_n$, và so sánh chúng với $\chi(C_n) = 3$ và $\alpha(C_n) = (n - 1)/2$.
:::

::: exercise exr:gmx-three-eigenvalues {level=3}
1. Chứng tỏ rằng một đồ thị liên thông có đúng hai trị riêng phân biệt là đồ thị đầy đủ.
2. Cho $G$ liên thông và $k$-chính quy với đúng ba trị riêng phân biệt $k$, $\theta$ và $\eta$. Chứng tỏ rằng $(A - \theta I)(A - \eta I) = \frac{(k - \theta)(k - \eta)}{n} J$, và suy ra $G$ có đường kính 2.
:::

::: exercise exr:gmx-kirchhoff {level=4}
Cho $u$ và $v$ là hai đỉnh của một đồ thị liên thông $G$, và cho $G_{uv}$ là đa đồ thị trong đó $u$ và $v$ được gộp thành một đỉnh, với các cạnh giữa chúng bị bỏ đi.

1. Chứng tỏ rằng ma trận $L$ của $G$ sau khi xóa các hàng và các cột của $u$ và $v$ có định thức bằng $\tau(G_{uv})$.
2. Nếu mỗi cạnh là một điện trở 1 ohm, các định luật Kirchhoff [@kirchhoff1847] cho điện trở $\tau(G_{uv})/\tau(G)$ giữa $u$ và $v$. Kiểm tra điều này với hai đỉnh kề nhau của $C_4$ bằng các quy tắc cho điện trở mắc nối tiếp và mắc song song.
:::

::: exercise exr:gmx-kasteleyn-8 {level=4 compute=true}
Tính tích của @thm:gmx-kasteleyn cho bàn cờ $8 \times 8$ bằng một chương trình ngắn, và chứng tỏ rằng nó cho 12,988,816. Bài báo của Kasteleyn [@kasteleyn1961] là nơi đầu tiên thực hiện phép đếm này.
:::

::: exercise exr:gmx-schwartz-degrees {level=4}
Cho $p$ là một đa thức khác không, có bậc nhiều nhất $d_i$ theo biến $x_i$, và chọn mỗi $s_i$ đều từ một tập hữu hạn $S_i$. Sửa chứng minh của @thm:gmx-schwartz-zippel để chứng tỏ $\Pr[p(s_1, \dots, s_m) = 0] \le \sum_i d_i/|S_i|$. Schwartz đã chứng minh một cận kiểu này [@schwartz1980].
:::

::: exercise exr:gmx-wilf-equality {level=4}
Cho $G$ liên thông. Chứng tỏ rằng $\chi(G) = 1 + \lambda_1(G)$ khi và chỉ khi $G$ là đồ thị đầy đủ hoặc một chu trình lẻ [@wilf1967]. Trước hết chứng tỏ rằng một đồ thị con cảm sinh thực sự $H$ của $G$ có $\lambda_1(H) < \lambda_1(G)$, bằng @prop:gmx-perron-graph.
:::

::: exercise exr:gmx-fiedler-paper {level=4}
Các sự kiện sau có trong bài báo của Fiedler [@fiedler1973].

1. Chứng tỏ rằng thêm một cạnh vào $G$ không làm giảm $\mu_2$.
2. Chứng tỏ rằng $\mu_2 \le \frac{n}{n-1}\,\delta(G)$, bằng một vectơ thử trong @eq:gmx-fiedler-min.
3. Suy ra $\mu_2 \le n$, với dấu bằng chỉ xảy ra với $K_n$.
:::
