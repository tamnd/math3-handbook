---
title: "Bài tập"
source: content/N11-elliptic-equations/07-lp-estimates/exercises.md
source_hash: "427d6527"
translator: agent
reviewed_by: ""
---

$1 < p < \infty$ và $n \ge 2$, nếu không nói gì khác. $T_{ij}$ là toán tử với nhân tử $-\frac{\xi_i \xi_j}{|\xi|^2}$.

::: exercise exr:ecz-symbol {level=1}
Cho $f \in L^2(\mathbb{R}^2)$.

1. Giá trị tuyệt đối lớn nhất của nhân tử của $T_{12}$ là bao nhiêu? Từ đó hãy suy ra hằng số tốt nhất trong $\lVert T_{12} f \rVert_2 \le C \lVert f \rVert_2$ cho mặt phẳng.
2. Cho $-\Delta u + u = f$. Hãy tìm nhân tử của ánh xạ $f \mapsto \partial_{12} u$. Chuẩn của ánh xạ này có nhỏ hơn không?
:::

::: exercise exr:ecz-circle-mean {level=1}
Hãy chứng tỏ từ @eq:ecz-kernel rằng tích phân của $\partial_{ij} \Phi$ trên mỗi mặt cầu quanh $0$ bằng $0$, với mọi $i$, $j$ và mọi $n \ge 2$.
:::

::: exercise exr:ecz-scaling {level=1}
Đặt $v(x) = u(\lambda x)$ với một hàm $u \in C_c^\infty(\mathbb{R}^n)$ và $\lambda > 0$.

1. Hãy chứng tỏ rằng $\lVert D^2 v \rVert_p$ và $\lVert \Delta v \rVert_p$ bằng $\lambda^{2 - n/p}$ lần các chuẩn của $u$.
2. Cho $1 \le p, q \le \infty$. Giả sử $\lVert D^2 u \rVert_p \le C \lVert \Delta u \rVert_q$ với mọi $u \in C_c^\infty(\mathbb{R}^n)$. Hãy chứng tỏ $p = q$.
:::

::: exercise exr:ecz-indicator {level=1}
Lấy $f$ là hàm chỉ thị của $(0, \frac18)$ trên $Q_0 = (0, 1)$. Hãy tìm các khoảng dừng, $g$ và $b$ ở mức $t = \frac12$, rồi ở mức $t = \frac25$.
:::

::: exercise exr:ecz-weak-not-strong {level=2}
Cho $n = 2$ và $T = T_{12}$, và lấy $f$ là hàm chỉ thị của hình vuông đơn vị $(0, 1)^2$.

1. Hãy chứng tỏ $|Tf(x) - K(x)| \le C |x|^{-3}$ với $|x| \ge 4$, và kết luận rằng $Tf$ không thuộc $L^1(\mathbb{R}^2)$.
2. Theo @chk:ecz-weak-bound, $t \, |\{ |K| > t \}| = \frac1\pi$ với mọi $t > 0$. Từ đó hãy suy ra rằng $t \, |\{ |Tf| > t \}| \to \frac1\pi$ khi $t \to 0$.
:::

::: exercise exr:ecz-cubes-maximal {level=2}
Cho $f \in L^1(\mathbb{R}^n)$ và $t > 0$, gọi $Q_k$ là các hình lập phương dừng của $f$ ở mức $t$, và gọi $Mf$ là hàm cực đại (@def:ldiff-maximal). Gọi $3Q_k$ là hình lập phương có cùng tâm và có cạnh dài gấp ba.

1. Hãy chứng tỏ rằng $Mf > ct$ trên mọi $Q_k$, với $c = \frac{1}{\omega_n n^{n/2}}$.
2. Hãy chứng tỏ rằng $Mf \le Ct$ ngoài $\bigcup_k 3 Q_k$, với một hằng số $C$ chỉ phụ thuộc vào $n$.
3. Hãy suy ra một cận yếu cho $M$ mà không dùng bổ đề phủ nào.
:::

::: exercise exr:ecz-best-l2 {level=2}
Cho $u \in H^2(\mathbb{R}^n)$.

1. Hãy chứng tỏ @eq:ecz-l2 cho $u$ bằng định lý Plancherel.
2. Hãy chứng tỏ $\lVert \partial_{11} u \rVert_2 \le \lVert \Delta u \rVert_2$. Hãy chứng tỏ rằng $1$ là hằng số tốt nhất, và rằng đẳng thức chỉ xảy ra khi $u = 0$.
:::

::: exercise exr:ecz-gradient-product {level=2}
Hãy chứng tỏ rằng tồn tại một hằng số $C$ chỉ phụ thuộc vào $n$ và $p$ với
$$ \lVert \nabla u \rVert_p^2 \le C \, \lVert u \rVert_p \, \lVert \Delta u \rVert_p \qquad \text{với mọi } u \in W^{2,p}(\mathbb{R}^n) . $$
Với $p = 2$, hãy tìm một chứng minh có $C = 1$ trong một dòng.
:::

::: exercise exr:ecz-reverse-power {level=2}
Lấy $g(x) = |x|^{-a}$ với $a > 0$, và cho $q > 1$ và $aq < n$. Hãy chứng tỏ rằng tồn tại một hằng số $M$ với
$$ \frac{1}{|B|} \int_B g^q \, dx \le M \Big( \frac{1}{|B|} \int_B g \, dx \Big)^q \qquad \text{với mọi hình cầu } B = B_r(y) . $$
Hãy xét riêng $|y| \ge 2r$ và $|y| < 2r$. Điều gì xảy ra khi $aq \ge n$?
:::

::: exercise exr:ecz-helmholtz {level=3}
Cho $F \colon \mathbb{R}^n \to \mathbb{R}^n$ có các thành phần thuộc $C_c^\infty(\mathbb{R}^n)$. Gọi $G$ là trường với các thành phần $G_i = -\sum_j T_{ij} F_j$.

1. Hãy chứng tỏ rằng $G = \nabla w$ với một hàm trơn $w$, rằng $H = F - G$ thỏa mãn $\operatorname{div} H = 0$, và rằng $\lVert G \rVert_p + \lVert H \rVert_p \le C \lVert F \rVert_p$.
2. Hãy chứng tỏ rằng phép phân tích là duy nhất: nếu $F = \nabla w_1 + H_1$ với $\nabla w_1, H_1 \in L^p$ và $\operatorname{div} H_1 = 0$, thì $\nabla w_1 = G$.
3. Hãy thác triển phép phân tích lên mọi $F \in L^p(\mathbb{R}^n; \mathbb{R}^n)$. Trường hợp $p = 2$ có gì đặc biệt?
:::

::: exercise exr:ecz-neumann {level=3}
Cho $u \in W^{2,p}(\mathbb{R}^n_+)$ bằng $0$ ngoài một tập bị chặn.

1. Giả sử $\partial_n u$ có vết $0$ trên $\{ x_n = 0 \}$. Hãy chứng tỏ $\lVert D^2 u \rVert_{L^p(\mathbb{R}^n_+)} \le C \lVert \Delta u \rVert_{L^p(\mathbb{R}^n_+)}$.
2. Cho $A_0$ là một ma trận hằng như trong @lem:ecz-half-space. Với điều kiện nào trên $\{ x_n = 0 \}$ thì ta được ước lượng theo $A_0 : D^2 u$ bằng cùng cách đó?
:::

::: exercise exr:ecz-gradient-continuous {level=3}
Cho $U$ bị chặn với biên thuộc lớp $C^\infty$, và gọi $u$ là nghiệm của @thm:ecz-solvability với $f \in L^p(U)$.

1. Với $p > n$, hãy chứng tỏ rằng $\sup_U |\nabla u| \le C \lVert f \rVert_{L^p(U)}$, và rằng $u$ thuộc lớp $C^1$ trên $\bar U$.
2. Với $p = n$, điều này sai. Lấy $u = x_1 (-\log r)^\beta$ ở gần $0$ với $0 < \beta < 1 - \frac1n$. Hãy chứng tỏ rằng $\Delta u$ thuộc $L^n$ ở gần $0$ và $\nabla u$ không bị chặn.
:::

::: exercise exr:ecz-corner-coefficients {level=3}
Cho $a > b > 0$. Trong mặt phẳng, đặt $A = aI$ trong góc phần tư thứ nhất và thứ ba, và $A = bI$ trong góc phần tư thứ hai và thứ tư. Đặt $u = r^\alpha \varphi(\theta)$, trong đó $\varphi = \cos\big( \alpha (\theta - \frac\pi4) \big)$ với $0 \le \theta \le \frac\pi2$, $\varphi = -c \sin\big( \alpha (\theta - \frac{3\pi}{4}) \big)$ với $\frac\pi2 \le \theta \le \pi$, và $\varphi(\theta + \pi) = -\varphi(\theta)$.

1. Hãy tìm $c$ và $\alpha$ sao cho $\varphi$ và tích của $A$ và $\varphi'$ liên tục.
2. Hãy chứng tỏ rằng $u$ là một nghiệm yếu của $\operatorname{div}(A \nabla u) = 0$ trong $B_1$. Đừng quên điểm $0$.
3. Với những $p$ nào thì $\nabla u \in L^p(B_1)$? Hãy tính ngưỡng với $a = 4$, $b = 1$, và so sánh nó với @eq:ecz-meyers-limit.
4. Hãy chứng tỏ rằng $u \notin W^{2,p}(B_1)$ với mọi $p > 1$.
:::

::: exercise exr:ecz-meyers-limit {level=3}
1. Hãy chứng tỏ rằng với mọi số chiều $n \ge 2$, số mũ $p_0$ của @thm:ecz-meyers tiến tới $2$ khi $\frac{a_1}{a_0} \to \infty$.
2. Chứng minh của chính Meyers đi như sau. Gọi $P$ là ánh xạ $F \mapsto G$ của @exr:ecz-helmholtz, và gọi $C_p$ là chuẩn của nó trên $L^p(\mathbb{R}^n; \mathbb{R}^n)$. Ta thừa nhận mà không chứng minh rằng $C_p \to 1$ khi $p \to 2$. Cho $A$ đối xứng với các trị riêng nằm giữa $a_0$ và $a_1$, và cho $F \in L^2 \cap L^p$. Hãy viết $A = a_1 (I - E)$, và chứng tỏ rằng $G = P(EG) + \frac{1}{a_1} P F$ có một nghiệm trong $L^2 \cap L^p$ nếu $C_p \big( 1 - \frac{a_0}{a_1} \big) < 1$. Trường $G$ là nghiệm của phương trình nào?
:::

::: exercise exr:ecz-principal-value {level=4 source=calderonzygmund1952}
Calderón và Zygmund xuất phát từ một nhân, không phải từ một phương trình. Cho $K$ thuộc lớp $C^1$ trên $\mathbb{R}^n \setminus \{0\}$, thuần nhất bậc $-n$, với tích phân bằng $0$ trên mặt cầu đơn vị. Với $0 < \varepsilon < R$, đặt $K_{\varepsilon,R} = K$ khi $\varepsilon < |x| < R$ và $0$ ở nơi khác.

1. Hãy chứng tỏ rằng biến đổi Fourier của mọi hàm $K_{\varepsilon,R}$ bị chặn bởi cùng một hằng số. Tách tại $|x| = \frac{1}{|\xi|}$. Ở bên trong, dùng trung bình $0$. Ở bên ngoài, so sánh $x$ với $x - z$, trong đó $z = \frac{\xi}{2|\xi|^2}$.
2. Hãy chứng tỏ rằng $K_{\varepsilon,R} * f$ hội tụ đều với $f \in C_c^\infty(\mathbb{R}^n)$ khi $\varepsilon \to 0$ và $R \to \infty$, và suy ra rằng nó hội tụ trong $L^2$ với mỗi $f \in L^2(\mathbb{R}^n)$.
3. Hãy kết luận rằng toán tử giới hạn bị chặn trên $L^p(\mathbb{R}^n)$ với $1 < p < \infty$.
:::

::: exercise exr:ecz-quasiconformal {level=4 source=gehring1973}
Gehring cần bổ đề của mình cho những ánh xạ chỉ làm méo các góc một lượng bị chặn. Cho $f = (u, v) \colon B_1 \to \mathbb{R}^2$ có các thành phần thuộc $H^1(B_1)$, đặt $J = \det Df$, và giả sử $|Df|^2 \le \kappa J$ hầu khắp nơi, trong đó $|Df|$ là giá trị kỳ dị lớn nhất và $\kappa \ge 1$.

1. Đặt $A = J \, (Df^T Df)^{-1}$ ở nơi mà $J > 0$, và $A = I$ ở nơi khác. Hãy chứng tỏ rằng $A$ đối xứng với các trị riêng nằm giữa $\frac1\kappa$ và $\kappa$.
2. Hãy chứng tỏ $A \nabla u = (\partial_2 v, -\partial_1 v)$, và rằng $u$ và $v$ là các nghiệm yếu của $\operatorname{div}(A \nabla w) = 0$.
3. Hãy kết luận rằng $|Df| \in L^p(B_{1/2})$ với một $p > 2$ chỉ phụ thuộc vào $\kappa$, và $\int_E J \, dx \le C |E|^{1 - 2/p}$ với mọi tập đo được $E \subseteq B_{1/2}$, trong đó $C$ không phụ thuộc vào $E$.
4. Lấy $f(x) = |x|^{\alpha - 1} x$ với $0 < \alpha < 1$. Hãy tìm $\kappa$ nhỏ nhất và mọi $p$ với $|Df| \in L^p(B_1)$, theo $\kappa$.
:::

::: exercise exr:ecz-power-bound {level=3 compute=true}
Các cận dưới của chuẩn của $T_{12}$ trên $L^p(\mathbb{R}^2)$.

1. Hãy chứng minh @eq:ecz-power-bound.
2. Hãy dùng $u = r^{2 - \beta}$ theo cùng cách, và chứng tỏ $\lVert T_{12} \rVert_p \ge \frac{1}{2(p-1)} \, \mu_p$, trong đó $\mu_p$ là căn bậc $p$ của trung bình của $|\sin 2\theta|^p$ trên đường tròn.
3. Hãy tính cả hai cận với $p = 1.1$, $2$, $4$, $16$ (`PowerRatio` cho cận thứ nhất), và so sánh chúng với chuẩn chính xác. Họ nào tốt hơn khi $p$ nhỏ, và vì sao?
:::

::: exercise exr:ecz-lean-cubes {level=2 lean=true}
Một hàm bậc thang trên một phân hoạch nhị phân là một cây nhị phân có một số hữu tỉ ở mỗi lá. Hãy định nghĩa trong Lean trung bình của một cây và danh sách các trung bình trên các khoảng dừng ở mức $t$. Hãy chứng minh rằng mỗi trung bình $m$ trong danh sách thỏa mãn $t < m \le 2t$, nếu mọi giá trị không âm và trung bình của cây không vượt quá $t$.
:::

## Thảo luận

- Quy tắc dừng nhìn vào các thang lớn trước, và dừng ngay khi có một thứ gì đó lớn xuất hiện. Người ta tìm kiếm theo cách này ở đâu, và họ bỏ sót điều gì?
- Chứng minh tách một hàm thành một phần tốt và một phần xấu, và mỗi phần được xử lý bằng một phương pháp khác. Những chứng minh nào khác trong cuốn sách này đi theo cách đó?
- Định lý Meyers cho một phần thu được nhỏ mà không nói nhỏ đến đâu. Khi nào thì chỉ cần biết rằng có một phần thu được là đã hữu ích?
- Dự án: xem một bức ảnh như một hàm trên một lưới và vẽ các hình vuông dừng của nó ở ba mức. Chúng tìm ra điều gì? Bạn sẽ dùng chúng thế nào để lưu bức ảnh?
