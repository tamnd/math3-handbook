---
title: Bài tập
source: content/N7-functional-analysis/04-hahn-banach/exercises.md
source_hash: "be2e7883"
translator: agent
reviewed_by: ""
---

::: exercise exr:hahn-extensions-r3 {level=1}
Trong $\mathbb{R}^3$ cho $M$ là đường thẳng đi qua $(1, 1, 0)$, và đặt $f(t, t, 0) = t$. Tìm $\lVert f \rVert$ và mọi mở rộng của $f$ lên $\mathbb{R}^3$ có cùng chuẩn, trước hết với $\lVert \cdot \rVert_1$ rồi với $\lVert \cdot \rVert_2$. Với $\lVert \cdot \rVert_1$, tìm khoảng của @prop:hahn-one-step với $x_0 = (0, 0, 1)$, và so sánh.
:::

::: exercise exr:hahn-gauge-square {level=1}
Chứng minh rằng phiếm hàm Minkowski của hình vuông $[-1, 1]^2$ là $\lVert \cdot \rVert_\infty$. Sau đó tìm phiếm hàm Minkowski của hình hộp $[-1, 2] \times [-3, 1]$, và các giá trị của nó tại $(4, 0)$, $(-1, -1)$ và $(1, 2)$. Nó có phải là một nửa chuẩn không?
:::

::: exercise exr:hahn-banach-limit-alternating {level=1}
Cho $L$ là một giới hạn Banach. Chứng minh rằng $L(x) = \frac12$ với $x = (1, 0, 1, 0, \ldots)$, và $L(y) = 0$ với $y_k = (-1)^k$. Chỉ dùng ba tính chất của @def:hahn-banach-limit.
:::

::: exercise exr:hahn-sublinear-check {level=1}
Những ánh xạ nào sau đây trên $\ell^\infty$ là dưới tuyến tính? Hãy đưa ra một chứng minh hoặc một phản ví dụ cho mỗi ánh xạ.

1. $p(x) = \sup_k x_k$.
2. $p(x) = \inf_k x_k$.
3. $p(x) = \limsup_k |x_k| + x_1$.
4. $p(x) = |x_1| - |x_2|$.
5. $p(x) = \sum_k 2^{-k} |x_k|$.
:::

::: exercise exr:hahn-complex-real {level=2}
1. Xem $\mathbb{C}$ như một không gian vectơ phức, và đặt $f(z) = (2 + i) z$. Viết $u = \operatorname{Re} f$ như một phiếm hàm thực theo $(x, y)$, trong đó $z = x + i y$, và kiểm tra rằng $f(z) = u(z) - i u(i z)$.
2. Cho $X$ là một không gian định chuẩn phức và $f$ là một phiếm hàm tuyến tính phức bị chặn trên $X$. Chứng minh rằng $\lVert f \rVert = \lVert \operatorname{Re} f \rVert$. Kiểm tra điều này cho phần 1, với chuẩn $|z|$.
3. Phát biểu và chứng minh @thm:hahn-norming cho các không gian định chuẩn phức.
:::

::: exercise exr:hahn-dual-separable-apps {level=2}
1. Chứng minh rằng $(\ell^\infty)^*$ không khả li.
2. Với $t \in [0, 1]$, đặt $\delta_t(u) = u(t)$ trên $C[0, 1]$. Chứng minh rằng $\lVert \delta_s - \delta_t \rVert = 2$ với $s \ne t$, và suy ra rằng $C[0, 1]^*$ không khả li, trong khi $C[0, 1]$ khả li.
3. Chứng minh rằng phép nhúng chính tắc của $\ell^1$ vào song đối ngẫu của nó không phải là toàn ánh.
:::

::: exercise exr:hahn-distance-plane {level=2}
1. Cho $X$ là một không gian định chuẩn và $f \in X^*$ với $f \ne 0$. Chứng minh rằng $\operatorname{dist}(x_0, \ker f) = |f(x_0)|/\lVert f \rVert$ với mọi $x_0 \in X$. Dùng @prop:hahn-distance và linh hóa tử của $\ker f$.
2. Trong $\mathbb{R}^2$ đặt $f(x, y) = x + 2 y$ và $x_0 = (3, 1)$. Tìm khoảng cách từ $x_0$ tới đường thẳng $x + 2 y = 0$ với $\lVert \cdot \rVert_1$, $\lVert \cdot \rVert_2$ và $\lVert \cdot \rVert_\infty$.
3. Với mỗi chuẩn trong ba chuẩn đó, tìm một điểm gần nhất của đường thẳng.
:::

::: exercise exr:hahn-banach-limit-periodic {level=2}
1. Cho $x = (0, 1, 2, 0, 1, 2, \ldots)$. Chứng minh rằng $L(x) = 1$ với mọi giới hạn Banach $L$.
2. Cho $x$ tuần hoàn với chu kỳ $n$, tức là $x_{k+n} = x_k$ với mọi $k$. Chứng minh rằng mọi giới hạn Banach đều cho giá trị trung bình $(x_1 + \dots + x_n)/n$.
3. Cho $L$ là một giới hạn Banach. Chứng minh rằng $L(x y) = L(x) L(y)$ không đúng với một số $x, y \in \ell^\infty$, nên $L$ không nhân tính.
:::

::: exercise exr:hahn-unique-strictly-convex {level=2}
1. Cho $X$ là một không gian định chuẩn có đối ngẫu $X^*$ lồi ngặt (@def:bsp-uniformly-convex). Chứng minh rằng mỗi phiếm hàm bị chặn trên một không gian con của $X$ có đúng một mở rộng lên $X$ có cùng chuẩn.
2. Suy ra rằng mở rộng là duy nhất trong $\ell^p$ với $1 < p < \infty$. Dùng @prop:bsp-clarkson.
3. Trong $\ell^1$, cho $M$ là đường thẳng đi qua $e_1$ và $f(t e_1) = t$. Tìm mọi mở rộng của $f$ có cùng chuẩn.
:::

::: exercise exr:hahn-projection-norm {level=2}
1. Cho $x_0 \ne 0$ trong một không gian định chuẩn $X$. Chứng minh rằng có một phép chiếu $P$ từ $X$ lên đường thẳng $\mathbb{R} x_0$ với $\lVert P \rVert = 1$.
2. Trong $C[0, 1]$ với chuẩn max, đặt $x_0(t) = t$. Tìm một phép chiếu có chuẩn $1$ lên $\mathbb{R} x_0$.
3. Chứng minh rằng $P u = 2 \big( \int_0^1 u \big) x_0$ cũng là một phép chiếu lên $\mathbb{R} x_0$, và tìm chuẩn của nó.
:::

::: exercise exr:hahn-compute {level=2 compute=true}
Dùng gói của @alg:hahn-gauge, @alg:hahn-one-step và @alg:hahn-separate.

1. Tính cỡ của ngũ giác có các đỉnh $(2, 0)$, $(1, 2)$, $(-1, 1)$, $(-1, -1)$ và $(1, -2)$ tại các điểm $(3, 3)$, $(-2, 0)$, $(1, 1)$ và $(0, -3)$. Kiểm tra một giá trị bằng tay.
2. Trong $\mathbb{R}^3$ với $\lVert \cdot \rVert_\infty$, đặt $f(t, t, 0) = t$ trên đường thẳng đi qua $(1, 1, 0)$. Tính khoảng của một bước mở rộng với $x_0 = (0, 0, 1)$ và với $x_0 = (1, 0, 0)$, và tìm mọi mở rộng của $f$ có cùng chuẩn.
3. Cho $P = \{ (0, 0), (3, 0), (0, 3), (2, 2) \}$ và $Q = \{ (4, 3), (5, 1), (6, 4), (3, 5) \}$. Tìm một đường thẳng tách ngặt hai bao lồi, và khoảng cách giữa hai bao lồi đó. Sau đó thêm điểm $(2, 1)$ vào $Q$, và giải thích câu trả lời của chương trình.
:::

::: exercise exr:hahn-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `E` là một không gian định chuẩn thực. Chứng minh rằng mỗi `x : E` với `x ≠ 0` có một phiếm hàm `g : StrongDual ℝ E` với `‖g‖ = 1` và `g x = ‖x‖`, như trong @thm:hahn-norming. Sau đó chứng minh rằng hai điểm khác nhau `x ≠ y` có một phiếm hàm `g` với `g x ≠ g y`, như trong @cor:hahn-separates-points.
:::

::: lean exr:hahn-lean
:::

::: exercise exr:hahn-minimal-sublinear {level=3}
Bài tập này cho một chứng minh thứ hai của @thm:hahn-dominated, với bổ đề Zorn áp dụng cho các phiếm hàm dưới tuyến tính. Cho $p$, $M$ và $f$ như trong định lý.

1. Đặt $p'(x) = \inf_{m \in M} \big( p(x - m) + f(m) \big)$. Chứng minh rằng $p'$ là một phiếm hàm dưới tuyến tính nhận giá trị thực với $p' \le p$ và $p' = f$ trên $M$. Chứng minh rằng mỗi phiếm hàm tuyến tính $F \le p'$ đều mở rộng $f$.
2. Chứng minh rằng các phiếm hàm dưới tuyến tính $q$ với $q \le p'$, được sắp thứ tự bởi $q_1 \le q_2$ tại mỗi điểm, có một phần tử tối tiểu. Infimum theo từng điểm của một xích là một cận dưới.
3. Cho $q$ là tối tiểu, cho $x_0 \in X$, và đặt $q_1(y) = \inf_{t \ge 0} \big( q(y + t x_0) - t q(x_0) \big)$. Chứng minh rằng $q_1$ là dưới tuyến tính và $q_1 \le q$. Suy ra rằng $q(x_0) + q(-x_0) = 0$.
4. Chứng minh rằng $q$ là tuyến tính, và hoàn thành chứng minh.
:::

::: exercise exr:hahn-hilbert-strict {level=3}
Cho $H$ là một không gian Hilbert, cho $A$ là một tập con lồi đóng khác rỗng, và cho $B$ là một tập con lồi compact khác rỗng với $A \cap B = \emptyset$.

1. Chứng minh rằng $K = B - A$ đóng và lồi, và $0 \notin K$.
2. Cho $z$ là điểm của $K$ gần $0$ nhất (@thm:bsp-nearest-point). Chứng minh rằng $\langle z, k \rangle \ge \lVert z \rVert^2$ với mọi $k \in K$.
3. Suy ra @thm:hahn-separation-strict trong $H$ với $f = \langle z, \cdot \rangle$, không dùng định lý Hahn-Banach, và chứng minh rằng $\inf_B f - \sup_A f = \lVert z \rVert^2$.
:::

::: exercise exr:hahn-ellinfty-annihilator {level=3}
Bài tập này cho một chứng minh thứ hai của @cor:hahn-ellinfty-dual, và mô tả toàn bộ đối ngẫu của $\ell^\infty$.

1. Chứng minh rằng có một $g \in (\ell^\infty)^*$ với $g = 0$ trên $c_0$, $g(\mathbf{1}) = 1$ và $\lVert g \rVert = 1$.
2. Chứng minh rằng $g$ không có dạng $\varphi_b$ với $b \in \ell^1$.
3. Cho $f \in (\ell^\infty)^*$, và đặt $b_k = f(e_k)$. Chứng minh rằng $b \in \ell^1$ với $\lVert b \rVert_1 \le \lVert f \rVert$, và $f - \varphi_b \in c_0^0$. Vậy mỗi $f$ là $\varphi_b + h$ với $b \in \ell^1$ và $h \in c_0^0$, theo đúng một cách.
:::

::: exercise exr:hahn-separable-dominated {level=3}
Cho $X$ là một không gian định chuẩn khả li, và cho $p$ là một phiếm hàm dưới tuyến tính trên $X$ với $p(x) \le C \lVert x \rVert$ với mọi $x$ và một hằng số $C$ nào đó.

1. Chứng minh rằng $|p(x) - p(y)| \le C \lVert x - y \rVert$.
2. Cho $M$ là một không gian con và $f$ là một phiếm hàm tuyến tính trên $M$ với $f \le p$. Chứng minh rằng $f$ có một mở rộng tuyến tính $F \le p$ lên $X$, không dùng bổ đề Zorn.
3. Trên $c_0$ đặt $p(x) = \sup_k x_k$. Tìm mọi $F \in c_0^*$ với $F \le p$.
:::

::: exercise exr:hahn-moments-1927 {level=4 source=hahn1927}
Bài báo năm 1927 của Hahn đặt câu hỏi khi nào một hệ phương trình tuyến tính cho một phiếm hàm có nghiệm với một cận cho trước trên chuẩn của nó [@hahn1927]. Cho $X$ là một không gian định chuẩn, cho $x_1, \dots, x_n \in X$, cho $c_1, \dots, c_n$ là các số thực, và cho $K \ge 0$.

1. Giả sử có một $f \in X^*$ với $f(x_i) = c_i$ với mọi $i$ và $\lVert f \rVert \le K$. Chứng minh rằng $\big| \sum_i a_i c_i \big| \le K \big\lVert \sum_i a_i x_i \big\rVert$ với mọi số thực $a_1, \dots, a_n$.
2. Chứng minh điều ngược lại.
3. Trên $C[0, 1]$ với chuẩn max, tìm mọi $c$ sao cho có một $f$ với $\lVert f \rVert \le 1$ thỏa $f(1) = 1$ và $f(t) = c$.
4. Chứng minh rằng không có $f \in C[0, 1]^*$ nào với $\lVert f \rVert \le 1$ thỏa $f(1) = 1$, $f(t) = \frac12$ và $f(t^2) = 0$.
:::

::: exercise exr:hahn-invariant-mean-1923 {level=4 source=banach1923}
Banach đã xây dựng một độ đo cộng tính hữu hạn trên mọi tập con bị chặn của đường thẳng, bất biến qua các phép tịnh tiến và gán cho mỗi khoảng độ dài của nó [@banach1923]. Bài tập này xây dựng một độ đo như vậy trên đường tròn bằng định lý Hahn-Banach, một con đường đến sau và ngắn hơn. Cho $X$ là không gian các hàm bị chặn $f \colon \mathbb{R} \to \mathbb{R}$ với $f(x + 1) = f(x)$, với chuẩn sup. Với $a$ thực, đặt $(\tau_a f)(x) = f(x + a)$. Với $f \in X$, đặt
$$ p(f) = \inf \sup_x \frac1n \sum_{i=1}^n f(x + a_i) , $$
trong đó infimum lấy trên mọi $n \ge 1$ và mọi số thực $a_1, \dots, a_n$.

1. Chứng minh rằng $p$ là dưới tuyến tính và $p(f) \le \sup f$. Để chứng minh tính dưới cộng tính, hãy dùng $n m$ số $a_i + b_j$.
2. Chứng minh rằng $p(f - \tau_a f) \le 0$ với mọi $f \in X$ và mọi $a$. Dùng $a_i = i a$.
3. Suy ra rằng có một phiếm hàm tuyến tính $L$ trên $X$ với $\inf f \le L(f) \le \sup f$ và $L(\tau_a f) = L(f)$ với mọi $f$ và $a$.
4. Đặt $\mu(A) = L(1_A)$ với mỗi tập $A \subseteq [0, 1)$, trong đó $1_A$ được mở rộng tuần hoàn với chu kỳ $1$. Chứng minh rằng $\mu$ cộng tính hữu hạn, bất biến qua các phép quay của đường tròn, và $\mu([0, r/n)) = r/n$ với các số nguyên $0 \le r \le n$.
:::
