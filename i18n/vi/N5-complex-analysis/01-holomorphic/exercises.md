---
title: Bài tập
source: content/N5-complex-analysis/01-holomorphic/exercises.md
source_hash: "ac04a0b7"
translator: agent
reviewed_by: ""
---

::: exercise exr:hol-arithmetic {level=1}
Viết mỗi số dưới dạng $a + bi$.

1. $(3 - 2i) + (1 + 5i)(2 - i)$.
2. $\dfrac{1 + i}{2 - 3i}$.
3. $i^{2027}$ và $(1 - i)^{10}$.
:::

::: exercise exr:hol-moduli {level=1}
1. Tính $|3 + 4i|$, $|(1 + i)^7|$ và $\left| \dfrac{(2 + i)^3}{(1 - 2i)^2} \right|$ mà không khai triển các lũy thừa.
2. Chứng tỏ rằng $\overline{1/z} = 1/\bar z$ và $|z^n| = |z|^n$ với $z \neq 0$ và mọi số nguyên $n$.
3. Mô tả các tập $\{ z : |z - 1| = |z + 1| \}$ và $\{ z : |z - i| < |z + i| \}$.
:::

::: exercise exr:hol-polar-roots {level=1}
1. Viết $1 - \sqrt3 i$ và $-5$ ở dạng lượng giác, và cho acgumen chính của chúng.
2. Tính $(1 - \sqrt3 i)^{6}$ bằng @eq:hol-de-moivre.
3. Tìm ba căn bậc ba của $i$ dưới dạng $a + bi$, và bốn nghiệm của $z^4 = -16$.
:::

::: exercise exr:hol-cr-check {level=1}
Viết mỗi hàm dưới dạng $u + iv$, kiểm tra các phương trình Cauchy-Riemann, và xác định nơi hàm chỉnh hình. Tính $f'$ ở nơi nó tồn tại.

1. $f(z) = z^3 - 2z$.
2. $f(z) = 1/z$ trên $\mathbb{C} \setminus \{0\}$.
3. $f(x + iy) = x^2 + iy^2$.
:::

::: exercise exr:hol-parallelogram {level=2}
1. Chứng minh đẳng thức hình bình hành $|z + w|^2 + |z - w|^2 = 2|z|^2 + 2|w|^2$, và giải thích tên gọi.
2. Chứng minh rằng với $z, w \neq 0$, $|z + w| = |z| + |w|$ khi và chỉ khi $w = tz$ với một số thực $t > 0$.
3. Cho $|z| < 1$ và $|w| < 1$. Chứng tỏ rằng $|1 - \bar w z|^2 - |z - w|^2 = (1 - |z|^2)(1 - |w|^2)$, và suy ra $\left| \dfrac{z - w}{1 - \bar w z} \right| < 1$.
:::

::: exercise exr:hol-inversion-sphere {level=2}
Cho $R$ là phép quay của $\mathbb{R}^3$ một góc $\pi$ quanh trục $X_1$, $R(X_1, X_2, X_3) = (X_1, -X_2, -X_3)$.

1. Chứng tỏ rằng $R(P(z)) = P(1/z)$ với $z \neq 0$, trong đó $P$ là phép chiếu nổi, và $R$ đổi chỗ $P(0)$ và $P(\infty)$.
2. Suy ra rằng $z \mapsto 1/z$, với $0 \mapsto \infty$ và $\infty \mapsto 0$, là một phép đẳng cự của khoảng cách dây cung.
3. Suy ra từ @thm:hol-stereographic-circles rằng $1/z$ biến tập các đường tròn và đường thẳng của $\mathbb{C}$ lên chính nó.
:::

::: exercise exr:hol-where-differentiable {level=2}
1. Chứng tỏ rằng $f(z) = |z|^2$ khả vi phức tại $0$ và không ở đâu khác.
2. Tìm các điểm mà tại đó $f(z) = z \operatorname{Re} z$ khả vi phức. Hàm này có chỉnh hình trên tập mở nào không?
3. Cho $f(x + iy) = \sqrt{|xy|}$. Chứng tỏ rằng $f$ thỏa @eq:hol-cauchy-riemann tại $0$, nhưng không khả vi phức tại $0$.
:::

::: exercise exr:hol-harmonic-conjugate {level=2}
1. Chứng tỏ rằng $u = x^3 - 3xy^2$ là điều hòa, và tìm mọi $v$ sao cho $u + iv$ chỉnh hình trên $\mathbb{C}$. Viết $u + iv$ như một hàm của $z$.
2. Làm tương tự với $u = e^{x} \cos y - 2xy$.
3. Chứng tỏ rằng $u = x^2 + 2y^2$ không phải là phần thực của bất kỳ hàm chỉnh hình nào.
:::

::: exercise exr:hol-grid-compute {level=2 compute=true}
Dùng gói `examples/N5/cplx`, hoặc một chương trình của riêng bạn, cho ánh xạ $f(z) = (z - 1)/(z + 1)$.

1. Vẽ ảnh của các đường thẳng $x = a$ với $a = 0, \pm\tfrac12, \pm1, \pm2$, và của các đường thẳng $y = b$ với cùng các giá trị đó, với $|x|, |y| \le 4$. Những đường nào đi qua cực điểm $-1$, và chương trình xử lý chúng thế nào?
2. Đoán ảnh của trục ảo và của nửa mặt phẳng phải, và chứng minh điều bạn đoán.
3. Tính độ lệch khỏi các phương trình Cauchy-Riemann tại $z = 2 + i$ với các bước $h = 10^{-2}, 10^{-4}, 10^{-6}$, và giải thích nó thay đổi thế nào theo $h$.
:::

::: exercise exr:hol-lean {level=2 lean=true}
Trong Mathlib, một số phức $z$ có chuẩn `‖z‖`, chính là môđun của @def:hol-modulus, và số phức liên hợp `conj z`, với ký hiệu của phạm vi `ComplexConjugate`. Chứng minh trong Lean:

1. `‖z * w‖ = ‖z‖ * ‖w‖` và `‖z + w‖ ≤ ‖z‖ + ‖w‖`;
2. `z * conj z = ((‖z‖ ^ 2 : ℝ) : ℂ)`, tức là @eq:hol-z-zbar;
3. đẳng thức hình bình hành của @exr:hol-parallelogram.

Tìm các bổ đề Mathlib bằng `exact?` hoặc trong tài liệu.
:::

::: lean exr:hol-lean
:::

::: exercise exr:hol-cr-polar {level=3}
Cho $f$ khả vi phức tại $a = r_0(\cos\theta_0 + i \sin\theta_0) \neq 0$, và viết $f(r\cos\theta + i r\sin\theta) = U(r, \theta) + i V(r, \theta)$.

1. Chứng tỏ rằng $U_r = \frac1r V_\theta$ và $V_r = -\frac1r U_\theta$ tại $(r_0, \theta_0)$. So sánh các tỉ sai phân của $f$ dọc tia và dọc đường tròn đi qua $a$.
2. Chứng tỏ rằng $f'(a) = (\cos\theta_0 - i\sin\theta_0)(U_r + i V_r)$.
3. Dùng phần 1 để chứng tỏ rằng $f(z) = \ln|z| + i \operatorname{Arg} z$ thỏa các phương trình trên $\mathbb{C} \setminus (-\infty, 0]$, và tính $f'$.
:::

::: exercise exr:hol-line-constant {level=3}
Cho $U$ là một miền và $f \in H(U)$.

1. Giả sử mọi giá trị của $f$ nằm trên một đường thẳng $\{ c + tw : t \in \mathbb{R} \}$ với $w \neq 0$. Chứng tỏ rằng $f$ là hàm hằng. Áp dụng @prop:hol-modulus-constant cho $(f - c)/w$.
2. Giả sử $\operatorname{Re} f$ và $\operatorname{Im} f$ thỏa $a \operatorname{Re} f + b \operatorname{Im} f = 0$ với $(a, b) \neq (0, 0)$ thực. Chứng tỏ rằng $f$ là hàm hằng.
3. Giả sử cả $f$ và $\bar f$ đều chỉnh hình trên $U$. Chứng tỏ rằng $f$ là hàm hằng.
:::

::: exercise exr:hol-angles {level=3}
Cho $\gamma_1, \gamma_2 \colon (-1, 1) \to U$ là các đường cong khả vi với $\gamma_1(0) = \gamma_2(0) = a$ và các vận tốc khác không $\gamma_1'(0)$, $\gamma_2'(0)$. Góc từ $\gamma_1$ tới $\gamma_2$ tại $a$ là một acgumen của $\gamma_2'(0) / \gamma_1'(0)$.

1. Cho $f$ khả vi phức tại $a$ với $f'(a) \neq 0$. Chứng tỏ rằng $(f \circ \gamma_j)'(0) = f'(a) \gamma_j'(0)$, và $f$ giữ nguyên góc từ $\gamma_1$ tới $\gamma_2$.
2. Chứng tỏ rằng $z \mapsto \bar z$ đổi dấu mỗi góc.
3. Chứng tỏ rằng $f(z) = z^2$ biến hai đường thẳng qua $0$ hợp với nhau góc $\alpha$ thành hai tia hợp với nhau góc $2\alpha$. Dùng điều này để giải thích góc $\pi/4$ tại $0$ trong @fig:hol-level-curves.
:::

::: exercise exr:hol-looman {level=4 source=looman1923}
Định lý Looman-Menchoff nói rằng: một hàm liên tục trên một tập mở có bốn đạo hàm riêng tồn tại tại mỗi điểm và thỏa @eq:hol-cauchy-riemann tại mỗi điểm thì chỉnh hình. Bài tập này chứng minh trường hợp các đạo hàm riêng liên tục, và chứng tỏ rằng không thể bỏ tính liên tục của $f$.

1. Suy ra trường hợp các đạo hàm riêng liên tục từ @thm:hol-cr-sufficient, và giải thích vì sao trường hợp tổng quát khó hơn.
2. Cho $g(x + iy) = e^{-x}(\cos y - i \sin y)$, cho $f(z) = g(1/z^4)$ với $z \neq 0$, và cho $f(0) = 0$. Chứng tỏ rằng $f$ chỉnh hình trên $\mathbb{C} \setminus \{0\}$ nhờ @ex:hol-exponential-cr và @prop:hol-rules.
3. Chứng tỏ rằng $f(t) \to 0$ và $f(it) \to 0$ khi $t \to 0$ qua các giá trị thực, và suy ra bốn đạo hàm riêng của $f$ tồn tại tại $0$ và triệt tiêu. Vậy @eq:hol-cauchy-riemann đúng ở mọi nơi.
4. Chứng tỏ rằng $|f(z)| = e^{1/t^4}$ với $z = t(1 + i)/\sqrt 2$ và $t \neq 0$ thực. Vậy $f$ không liên tục tại $0$, và không chỉnh hình trên $\mathbb{C}$.
:::

::: exercise exr:hol-no-three {level=4 source=hurwitz1898}
Hurwitz chứng minh rằng một phép nhân song tuyến tính trên $\mathbb{R}^n$ với $|xy| = |x||y|$ chỉ tồn tại khi $n = 1, 2, 4, 8$. Bài tập này chứng minh rằng nó không tồn tại khi $n = 3$. Giả sử $\mathbb{R}^3$ có một phép nhân song tuyến tính với $|xy| = |x||y|$ với mọi $x, y$, trong đó $|\cdot|$ là chuẩn Euclid.

1. Với $x \in \mathbb{R}^3$, cho $L_x$ là ánh xạ tuyến tính $y \mapsto xy$. Chứng tỏ rằng $L_x^{\mathsf T} L_x = |x|^2 I$.
2. Cho $u, v$ trực chuẩn. Áp dụng phần 1 cho $x = u + tv$ với $t$ thực, và suy ra $L_u^{\mathsf T} L_v + L_v^{\mathsf T} L_u = 0$.
3. Chứng tỏ rằng $A = L_u^{\mathsf T} L_v$ thỏa $A^{\mathsf T} = -A$ và $A^{\mathsf T} A = I$, nên $A^2 = -I$.
4. Lấy định thức hai vế của $A^2 = -I$ và đi tới một mâu thuẫn. Vì sao lập luận thất bại trong $\mathbb{R}^2$, nơi phép nhân phức tồn tại?
:::
