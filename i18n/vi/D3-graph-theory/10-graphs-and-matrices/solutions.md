---
title: "Lời giải"
source: content/D3-graph-theory/10-graphs-and-matrices/solutions.md
source_hash: "31a87662"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gmx-matrices
1. $\sum \lambda_i^2 = 8 = 2m$, nên $m = 4$. $\sum \lambda_i^3 = 8 - 8 = 0$, nên không có tam giác nào.
2. $L = nI - J$. Nó biến $\mathbf{1}$ thành $\mathbf{0}$ và biến mỗi vectơ trực giao với $\mathbf{1}$ thành $n$ lần chính nó. Vậy phổ gồm $0$ một lần và $n$ với bội $n - 1$.
3. Mỗi cạnh cùng hai đầu mút của nó là $K_2$, với các trị riêng $1$ và $-1$. Ma trận kề là ma trận khối đường chéo, nên phổ là $1, 1, -1, -1$.
:::

::: answer chk:gmx-matrix-tree
1. $\tau = (1 \cdot 1 \cdot 4)/4 = 1$.
2. Nếu $G$ không liên thông, 0 là trị riêng của $L$ ít nhất hai lần theo @thm:laplacian-components. Vậy $\mu_2 = 0$, và tích bằng 0.
3. $L_5$ là ma trận $4 \times 4$ với $2$ trên đường chéo và $-1$ ngay cạnh đường chéo. Khai triển theo hàng đầu tiên cho các định thức $2, 3, 4, 5$ với các cỡ $1, 2, 3, 4$. Vậy $\tau(C_5) = 5$: xóa một cạnh bất kỳ trong năm cạnh.
:::

::: answer chk:gmx-best
1. Các cung đi ra khỏi các đỉnh $v \ne r$ tạo thành cây có hướng về gốc duy nhất, nên $\tau_r = 1$, và @eq:gmx-best cho $1 \cdot (0!)^n = 1$. Chu trình chính là chu trình Euler duy nhất.
2. Tập rỗng là cây có hướng về gốc duy nhất, và $\operatorname{ec} = 1 \cdot 1! = 1$: hai thứ tự của các khuyên là phép xoay vòng của nhau.
3. Cho $a, b$ đi từ 1 tới 2 và $c, d$ đi từ 2 tới 1. Một cây có hướng về gốc 1 là $\{c\}$ hoặc $\{d\}$, nên $\tau_1 = 2$. Mọi bậc ra bằng 2, nên $\operatorname{ec} = 2$. Các chu trình là $a, c, b, d$ và $a, d, b, c$.
:::

::: answer chk:gmx-tutte-matrix
1. $\det T = \det T^{\mathsf T} = \det(-T) = (-1)^n \det T$. Với $n$ lẻ điều này cho $\det T = -\det T$, nên $\det T = 0$.
2. Cặp ghép hoàn hảo duy nhất của $P_4$ là $\{12, 34\}$. Theo chứng minh của @thm:gmx-tutte-matrix, $\det T = (x_{12}x_{34})^2$.
3. $f(3) = f(2) + f(1) = 3$. Trong @thm:gmx-kasteleyn với $m = 2$ và $n = 3$, các thừa số là $1 + 4\cos^2(\pi/4) = 3$ và $1 + 4\cos^2(\pi/2) = 1$, với tích bằng 3.
:::

::: answer chk:gmx-eigenvalues
1. Đúng các đồ thị không có cạnh: nếu $m > 0$, thì $\lambda_1 \ge 2m/n > 0$ theo @thm:gmx-degree-bounds.
2. Theo @thm:gmx-diameter, đường kính nhiều nhất là 2. Đồ thị Petersen và $K_{p,q}$ với $p + q \ge 3$ đạt được nó.
3. Phổ không đối xứng qua 0: nó chứa $2$ nhưng không chứa $-2$. Theo @thm:gmx-bipartite-symmetric, $C_5$ không phải là hai phía.
:::

::: answer chk:gmx-bounds
1. Cận bằng $8 \cdot 3/(3 + 3) = 4$. Bốn từ của $\{0, 1\}^3$ có số chữ số 1 chẵn là độc lập, nên cận này đúng bằng.
2. Cận Wilf cho $\chi \le 1 + \sqrt{pq}$, lớn hơn 2 rất nhiều khi $p$ và $q$ lớn.
3. Với $K_n$, $\lambda_1 = n - 1$ và $\lambda_n = -1$. Cận Wilf cho $1 + (n - 1) = n$, và cận Hoffman cho $1 + (n - 1) = n$. Vậy cả hai đều đúng bằng.
:::

::: answer chk:gmx-algebraic-connectivity
1. Phổ là $0, 1, 1, 4$, nên $\mu_2 = 1$. Tâm tách hình sao, nên $\kappa = 1$, và @thm:gmx-fiedler xảy ra dấu bằng.
2. Cho $X$ là $n/2$ đỉnh đầu tiên. Có một cạnh rời khỏi $X$, nên $h(P_n) \le 1/(n/2) = 2/n$. Nửa đầu của @thm:gmx-cheeger nói rằng $\mu_2 \le 4/n$, trong khi $\mu_2(P_n)$ xấp xỉ $\pi^2/n^2$, nhỏ hơn nhiều.
3. $K_n$ không có tập tách nào, và chứng minh cần một tập như vậy. Thật vậy $\mu_2(K_n) = n > n - 1 = \kappa(K_n)$.
:::

## Bài tập

::: solution exr:gmx-star-spectrum
Theo @prop:gmx-spectra-examples với $p = 1$ và $q = 3$, phổ là $\sqrt3, 0, 0, -\sqrt3$. Với ma trận Laplace, một vectơ bằng 0 tại tâm và có tổng bằng 0 trên các lá thỏa $L\mathbf{x} = \mathbf{x}$, vì mỗi lá có bậc 1 và tâm thấy tổng bằng 0. Điều này cho trị riêng 1 hai lần. Vết của $L$ bằng 6, nên trị riêng cuối cùng là $6 - 0 - 1 - 1 = 4$.
:::

::: solution exr:gmx-kite-trees
Cho cạnh bị thiếu là $34$. Các bậc là $3, 3, 2, 2$, và $L_4$ có các hàng $(3, -1, -1)$, $(-1, 3, -1)$ và $(-1, -1, 2)$. Định thức của nó là $3 \cdot 5 - 1 \cdot 3 - 1 \cdot 4 = 8$. Từ phổ, $\tau = (2 \cdot 4 \cdot 4)/4 = 8$.
:::

::: solution exr:gmx-tutte-c4
Ma trận có các hàng $(0, x_{12}, 0, x_{14})$, $(-x_{12}, 0, x_{23}, 0)$, $(0, -x_{23}, 0, x_{34})$ và $(-x_{14}, 0, -x_{34}, 0)$. Định thức của nó là
$$ (x_{12}x_{34} + x_{14}x_{23})^2 = x_{12}^2x_{34}^2 + 2x_{12}x_{23}x_{34}x_{14} + x_{14}^2x_{23}^2 . $$
Các cặp ghép $\{12, 34\}$ và $\{14, 23\}$ cho số hạng đầu và số hạng cuối. Số hạng giữa đến từ hai hoán vị chạy vòng quanh chu trình, mỗi hoán vị theo một chiều.
:::

::: solution exr:gmx-complete-bipartite-trees
Cho phía $P$ có $p$ đỉnh bậc $q$. Cho $\mathbf{x}$ bằng 0 trên phía kia $Q$, với tổng bằng 0 trên $P$. Một đỉnh của $P$ không có đỉnh kề nào trong $P$, và một đỉnh của $Q$ thấy tổng bằng 0. Vậy $L\mathbf{x} = q\mathbf{x}$, trên một không gian có số chiều $p - 1$. Tương tự $p$ có bội $q - 1$. Với $\mu_1 = 0$ và vết bằng $2pq$, trị riêng cuối cùng là $2pq - q(p - 1) - p(q - 1) = p + q$. Theo @thm:gmx-laplacian-eigenvalues-trees, $\tau = q^{p-1}p^{q-1}(p + q)/(p + q)$.
:::

::: solution exr:gmx-star-lambda
Hình sao là $K_{1,n-1}$, nên $\lambda_1 = \sqrt{n - 1}$ theo @prop:gmx-spectra-examples. Với một đồ thị $G$, cho $v$ có bậc $\Delta$, và cho $\mathbf{x}$ bằng $\sqrt\Delta$ tại $v$, bằng 1 tại các đỉnh kề của $v$, và bằng 0 ở chỗ khác. Các cạnh tại $v$ cho $\mathbf{x}^{\mathsf T}A\mathbf{x} \ge 2\Delta\sqrt\Delta$, và các cạnh khác thêm các số hạng không âm. Vì $\mathbf{x}^{\mathsf T}\mathbf{x} = 2\Delta$, @thm:rayleigh cho $\lambda_1 \ge R(\mathbf{x}) \ge \sqrt\Delta$.
:::

::: solution exr:gmx-petersen-trees
Đồ thị là 3-chính quy, nên $\mu_i = 3 - \lambda_i$: $0$ một lần, $2$ năm lần và $5$ bốn lần. Khi đó $\tau = 2^5 \cdot 5^4/10 = 2000$.
:::

::: solution exr:gmx-cube-ratio
$Q_d$ có $n = 2^d$, $k = d$ và $\lambda_n = -d$, nên cận bằng $2^d d/(2d) = 2^{d-1}$. Các từ có số chữ số 1 chẵn tạo thành một tập độc lập có cỡ này, vì một đỉnh kề khác ở đúng một vị trí. Cận Hoffman cho $1 - d/(-d) = 2$, đúng bằng giá trị thật.
:::

::: solution exr:gmx-complement-laplacian
Phần bù có $A(\bar G) = J - I - A$ và $D(\bar G) = (n - 1)I - D$, nên $L(\bar G) = nI - J - L$. Lấy một cơ sở trực chuẩn gồm các vectơ riêng của $L$ với $\mathbf{q}_1 = \mathbf{1}/\sqrt n$. Với $i \ge 2$, $J\mathbf{q}_i = \mathbf{0}$ và $L(\bar G)\mathbf{q}_i = (n - \mu_i)\mathbf{q}_i$, và $L(\bar G)\mathbf{1} = \mathbf{0}$. Bây giờ $K_n - e$ là phần bù của một cạnh cùng $n - 2$ đỉnh cô lập. Đồ thị đó có phổ Laplace gồm $0$ với bội $n - 1$, và $2$. Vậy $K_n - e$ có $0$, $n$ với bội $n - 2$, và $n - 2$, và $\tau = n^{n-2}(n - 2)/n$.
:::

::: solution exr:gmx-lagrange
$MM^{\mathsf T}$ có các hàng $(\sum a_i^2, \sum a_ib_i)$ và $(\sum a_ib_i, \sum b_i^2)$, nên định thức của nó là vế trái. Với $S = \{i, j\}$ có $i < j$, $\det M_S = a_ib_j - a_jb_i$ và $N^S = M_S^{\mathsf T}$. Vậy mỗi số hạng của @eq:gmx-cauchy-binet là $(a_ib_j - a_jb_i)^2$. Vế phải không âm, và đó là bất đẳng thức Cauchy-Schwarz $(\sum a_ib_i)^2 \le \sum a_i^2 \sum b_i^2$.
:::

::: solution exr:gmx-complete-digraph-circuits
Mỗi đỉnh có bậc ra $n - 1$, điều này cho thừa số $((n - 2)!)^n$. Mỗi cây khung của $K_n$ có đúng một cách định hướng các cạnh về $r$, nên các cây có hướng về gốc $r$ tương ứng với các cây khung của $K_n$, và $\tau_r = n^{n-2}$ theo công thức Cayley. Vậy $\operatorname{ec}(K_3^{*}) = 3$ và $\operatorname{ec}(K_4^{*}) = 16 \cdot 2^4 = 256$.
:::

::: solution exr:gmx-find-matching
Một câu trả lời có luôn đúng, nên đồ thị hiện tại luôn có một cặp ghép hoàn hảo. Cho $e$ là một cạnh còn lại ở cuối. Khi $e$ được thử, đồ thị không có $e$ không có cặp ghép hoàn hảo, và đồ thị cuối cùng không có $e$ còn nhỏ hơn, nên nó cũng không có. Vậy mọi cạnh của đồ thị cuối cùng nằm trong mọi cặp ghép hoàn hảo của nó, và đồ thị cuối cùng là một cặp ghép hoàn hảo. Với một phép thử đầu tiên cho $G$ có $m + 1$ phép thử, mỗi phép sai với xác suất nhiều nhất $n/q$, nên cận hợp cho khoảng $mn/q$.
:::

::: solution exr:gmx-odd-cycle-bounds
Theo @prop:gmx-spectra-examples, $\lambda_1 = 2$ và $\lambda_n = 2\cos(\pi(n - 1)/n) = -2\cos(\pi/n)$. Cận Hoffman là $1 + 1/\cos(\pi/n)$, lớn hơn 2, nên $\chi \ge 3$, và cận này đúng bằng. Cận tỉ số là $n\cos(\pi/n)/(1 + \cos(\pi/n))$, nhỏ hơn $n/2$. Vì $n$ lẻ và $\alpha$ là số nguyên, $\alpha \le (n - 1)/2$, đúng bằng giá trị thật.
:::

::: solution exr:gmx-three-eigenvalues
1. Theo @thm:gmx-diameter đường kính nhiều nhất là 1, nên hai đỉnh bất kỳ đều kề nhau.
2. Đặt $p(x) = (x - \theta)(x - \eta)$. Ở đây $\lambda_1 = k$, với vectơ riêng $\mathbf{1}$, và nó là trị riêng đơn theo @prop:gmx-perron-graph. Vậy các vectơ riêng trực giao với $\mathbf{1}$ có trị riêng $\theta$ hoặc $\eta$, và $p(A)$ biến chúng thành $\mathbf{0}$. Ngoài ra $p(A)\mathbf{1} = p(k)\mathbf{1}$. Ma trận $\frac{p(k)}{n}J$ tác động như vậy trên cơ sở này, nên hai ma trận bằng nhau. Với hai đỉnh $u \ne v$ không kề nhau, phần tử $(u, v)$ cho $(A^2)_{uv} = p(k)/n > 0$, nên $u$ và $v$ có một đỉnh kề chung. Đồ thị không đầy đủ, vì $K_n$ có hai trị riêng phân biệt. Vậy đường kính của nó bằng 2.
:::

::: solution exr:gmx-kirchhoff
1. Cho $z$ là đỉnh được gộp. Các đỉnh khác giữ nguyên bậc, vì các cạnh của chúng tới $u$ và $v$ trở thành các cạnh tới $z$, và các cạnh giữa chúng không đổi. Vậy ma trận Laplace của $G_{uv}$ sau khi bỏ hàng và cột của $z$ là ma trận Laplace của $G$ sau khi bỏ các hàng và các cột của $u$ và $v$. Theo @thm:gmx-matrix-tree cho đa đồ thị, định thức của nó bằng $\tau(G_{uv})$.
2. $\tau(C_4) = 4$, và gộp hai đỉnh kề nhau cho một tam giác, với $\tau = 3$. Mạch điện gồm một điện trở mắc song song với ba điện trở mắc nối tiếp, và $1 \cdot 3/(1 + 3) = 3/4$.
:::

::: solution exr:gmx-kasteleyn-8
Một vòng lặp kép theo $j, k = 1, \dots, 4$ nhân các thừa số trong `float64` cho một số cách $12988816$ không quá $10^{-6}$.
:::

::: solution exr:gmx-schwartz-degrees
Quy nạp theo $m$. Viết $p = \sum_{i=0}^{t} x_1^i q_i$ với $q_t \ne 0$ và $t \le d_1$. Đa thức $q_t$ có bậc nhiều nhất $d_i$ theo $x_i$ với $i \ge 2$, nên nó triệt tiêu với xác suất nhiều nhất $\sum_{i \ge 2} d_i/|S_i|$. Nếu không, $p(x_1, s_2, \dots, s_m)$ có bậc $t \le d_1$ theo $x_1$, và triệt tiêu với xác suất nhiều nhất $d_1/|S_1|$.
:::

::: solution exr:gmx-wilf-equality
Các đồ thị đầy đủ và các chu trình lẻ đạt được cận này. Với chiều ngược lại, trước hết cho $H$ là một đồ thị con cảm sinh thực sự. Lấy một vectơ riêng đơn vị của $H$ ứng với $\lambda_1(H)$ có các phần tử không âm, vectơ này tồn tại theo @eq:gmx-perron-chain, và mở rộng nó bằng các số 0 thành $\mathbf{z}$. Khi đó $R_A(\mathbf{z}) = \lambda_1(H)$. Nếu $\lambda_1(H) = \lambda_1(G)$, thì $\mathbf{z}$ là một vectơ riêng của $G$ ứng với $\lambda_1$ có một phần tử bằng 0, trái với @prop:gmx-perron-graph. Vậy $\lambda_1(H) < \lambda_1(G)$.

Bây giờ cho $\chi(G) = 1 + \lambda_1(G)$. Theo @thm:vcol-szekeres-wilf có một đồ thị con cảm sinh $H$ với $\chi(G) \le 1 + \delta(H)$. Vậy $\delta(H) \ge \lambda_1(G) \ge \lambda_1(H) \ge \bar d(H) \ge \delta(H)$, và mọi số đều bằng nhau. Khi đó $H = G$, và $G$ chính quy bậc $\lambda_1$, với $\chi = \Delta + 1$. Theo định lý Brooks (@thm:vcol-brooks), $G$ là đồ thị đầy đủ hoặc một chu trình lẻ.
:::

::: solution exr:gmx-fiedler-paper
1. Thêm cạnh $ij$ thêm $(x_i - x_j)^2 \ge 0$ vào tử số của @eq:gmx-fiedler-min với mỗi $\mathbf{x}$. Vậy giá trị nhỏ nhất không giảm.
2. Cho $v$ có bậc $\delta$, và đặt $\mathbf{x} = \mathbf{e}_v - \frac1n\mathbf{1}$. Khi đó $\sum_i x_i = 0$ và, vì $L\mathbf{1} = \mathbf{0}$, $\mathbf{x}^{\mathsf T}L\mathbf{x} = \mathbf{e}_v^{\mathsf T}L\mathbf{e}_v = \delta$. Ngoài ra $\mathbf{x}^{\mathsf T}\mathbf{x} = 1 - \frac1n$. Vậy $\mu_2 \le \delta n/(n - 1)$.
3. $\delta \le n - 1$, nên $\mu_2 \le n$. Dấu bằng cần $\delta = n - 1$, nên $G = K_n$, và $\mu_2(K_n) = n$.
:::
