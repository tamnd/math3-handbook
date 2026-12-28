---
title: "Bài tập"
source: content/C17-convex-analysis/03-subdifferentials/exercises.md
source_hash: "e702b517"
translator: agent
reviewed_by: ""
---

::: exercise exr:cvsd-two-corners {level=1}
Tìm $\partial f(t)$ với mỗi $t \in \mathbb{R}$, trong đó $f(t) = \lvert t \rvert + \lvert t - 1 \rvert$. Hàm $f$ đạt giá trị nhỏ nhất ở đâu?
:::

::: exercise exr:cvsd-euclidean-norm {level=1}
Tìm dưới vi phân của chuẩn Euclid trên $\mathbb{R}^n$ tại $0$ và tại $x \ne 0$.
:::

::: exercise exr:cvsd-eps-abs {level=1}
Cho $\varepsilon > 0$. Tìm $\partial_\varepsilon \lvert \cdot \rvert (0)$ và $\partial_\varepsilon \iota_{[0, 1]}(0)$ trên $\mathbb{R}$.
:::

::: exercise exr:cvsd-three-pairs {level=1}
Trong $\mathbb{R} \times \mathbb{R}$, xác định xem mỗi tập sau có đơn điệu tuần hoàn hay không. Với tập đơn điệu tuần hoàn, tìm $f$ bằng @eq:cvsd-rockafellar với $(x_0, y_0) = (0, 0)$.

1. $\{ (0, 1), (1, 2), (2, 0) \}$.
2. $\{ (0, 0), (1, 1), (2, 1) \}$.
:::

::: exercise exr:cvsd-hilbert-j {level=1}
Cho $H$ là một không gian Hilbert, với $H^*$ được đồng nhất với $H$ theo định lý Riesz-Fréchet. Chứng minh rằng $J(x) = \{ x \}$ với mỗi $x$.
:::

::: exercise exr:cvsd-support-subdifferential {level=2}
Cho $C$ là một tập con lồi đóng không rỗng của một không gian định chuẩn $X$, và cho $\sigma_C(y) = \sup_{x \in C} \langle x, y \rangle$ trên $X^*$.

1. Cho $y \in X^*$ và cho $x \in C$ với $\langle x, y \rangle = \sigma_C(y)$. Chứng minh rằng $x$, được coi là phần tử của $X^{**}$, thuộc $\partial \sigma_C(y)$.
2. Cho $X = c_0$, cho $C$ là hình cầu đơn vị đóng của nó, và cho $y = (2^{-n}) \in \ell^1 = X^*$. Chứng minh rằng $\partial \sigma_C(y) = \{ (1, 1, 1, \dots) \}$ trong $\ell^\infty = X^{**}$, và phần tử này không thuộc $c_0$.
:::

::: exercise exr:cvsd-max-eigenvalue {level=2}
Trên không gian các ma trận đối xứng $n \times n$ với $\langle A, B \rangle = \operatorname{tr}(A B)$, cho $\lambda(A)$ là trị riêng lớn nhất. Chứng minh rằng $\partial \lambda(A) = \operatorname{conv} \{ v v^{\mathsf T} : \lVert v \rVert = 1 , \ A v = \lambda(A) v \}$. Tìm $\partial \lambda(I)$ với $n = 2$.
:::

::: exercise exr:cvsd-total-variation {level=2}
Cho $T(u) = \sum_{i=1}^{n-1} \lvert u_{i+1} - u_i \rvert$ trên $\mathbb{R}^n$. Viết $T = \lVert D \cdot \rVert_1$ với một ma trận $D$, và tìm $\partial T(u)$ bằng @cor:cvsd-chain-rule. Tìm $\partial T(0, 0, 1)$.
:::

::: exercise exr:cvsd-caristi {level=2}
Cho $(E, d)$ là một không gian mêtric đầy đủ không rỗng, cho $\varphi \colon E \to [0, \infty)$ nửa liên tục dưới, và cho $T \colon E \to E$ thỏa mãn $d(x, T x) \le \varphi(x) - \varphi(T x)$ với mọi $x$. Dùng @thm:cvsd-ekeland, chứng minh rằng $T$ có một điểm bất động.
:::

::: exercise exr:cvsd-eps-parabola-halfplane {level=2 compute=true}
Cho $A$ là tập của @ex:cvsd-sum-fails. Viết một chương trình kiểm tra $(1, -c) \in \partial_\varepsilon \iota_A(0)$ bằng giá trị lớn nhất của $s - c s^2$ trên một lưới các điểm $s \in [-10, 10]$ với bước $10^{-5}$. Dùng phương pháp chia đôi, tìm $c$ nhỏ nhất với $\varepsilon = 10^{-1}, 10^{-2}, 10^{-3}$, và so sánh với @sec:cvsd-epsilon.
:::

::: exercise exr:cvsd-three-sums {level=2}
Cho $f_1, f_2, f_3$ lồi trên một không gian lồi địa phương, và cho $f_1$ và $f_2$ hữu hạn và liên tục tại một điểm của $\operatorname{dom} f_3$. Chứng minh rằng $\partial (f_1 + f_2 + f_3) = \partial f_1 + \partial f_2 + \partial f_3$.
:::

::: exercise exr:cvsd-derivative-continuous {level=2}
Cho $f$ lồi trên một khoảng mở $I$, và cho $D \subseteq I$ là tập các điểm mà tại đó $f$ khả vi. Chứng minh rằng $f'$ liên tục trên $D$.
:::

::: exercise exr:cvsd-unbounded {level=2}
1. Tìm $\partial \iota_{[0, 1]}(0)$ trên $\mathbb{R}$. Tập này không bị chặn.
2. Cho $f$ lồi trên một không gian định chuẩn với $f \le M$ trên $B(x, r)$. Không dùng @thm:cvsd-max-formula, chứng minh rằng $\lVert y \rVert \le (M - f(x))/r$ với $y \in \partial f(x)$.
:::

::: exercise exr:cvsd-small-derivative {level=3}
Cho $f \colon X \to \mathbb{R}$ khả vi Fréchet và bị chặn dưới trên một không gian Banach $X$. Chứng minh rằng với mỗi $\varepsilon > 0$, có một $z$ với $f(z) \le \inf f + \varepsilon$ và $\lVert f'(z) \rVert \le \varepsilon$.

Gợi ý: dùng @thm:cvsd-ekeland với $\lambda = 1$, và thử phần 3 với $w = z + t h$.
:::

::: exercise exr:cvsd-max-norm-frechet {level=3}
Chứng minh rằng chuẩn của $C[0, 1]$ không khả vi Fréchet tại điểm nào.

Gợi ý: dùng @sec:cvsd-max-formula cho các điểm khả vi Gâteaux, và @thm:cvsd-smulian với $\lVert \delta_s - \delta_t \rVert = 2$ khi $s \ne t$.
:::

::: exercise exr:cvsd-ell-one-uncountable {level=3}
Cho $I$ là một tập không đếm được. Chứng minh rằng chuẩn của $\ell^1(I)$ không khả vi Gâteaux tại điểm nào.

Gợi ý: mỗi $x \in \ell^1(I)$ chỉ có đếm được tọa độ khác $0$. Tìm hai phiếm hàm bị chặn trong $\partial \lVert \cdot \rVert (x)$.
:::

::: exercise exr:cvsd-ekeland-complete {level=3}
Cho $(E, d)$ là một không gian mêtric mà trong đó kết luận của @thm:cvsd-ekeland đúng với mỗi hàm $f$ chính thường, nửa liên tục dưới và bị chặn dưới. Chứng minh rằng $E$ đầy đủ.

Gợi ý: với một dãy Cauchy $(x_n)$ không có giới hạn, dùng $f(x) = 2 \lim_n d(x, x_n)$.
:::

::: exercise exr:cvsd-dual-frechet-reflexive {level=3}
Cho $X$ là một không gian Banach có chuẩn đối ngẫu khả vi Fréchet tại mỗi $y \ne 0$ trong $X^*$. Chứng minh rằng $X$ phản xạ.

Gợi ý: áp dụng @thm:cvsd-smulian trong không gian định chuẩn $X^*$ cho một dãy trong $X \subseteq X^{**}$, và dùng @thm:csep-james.
:::

::: exercise exr:cvsd-lean {level=2 lean=true}
Trong Lean với Mathlib, cho $E$ là một không gian định chuẩn thực và $f \colon E \to \mathbb{R}$. Cho $g_1, g_2 \colon E \to \mathbb{R}$ là các ánh xạ tuyến tính liên tục với $f(x_i) + g_i(y - x_i) \le f(y)$ với mọi $y$. Chứng minh rằng $0 \le (g_1 - g_2)(x_1 - x_2)$.
:::

## Cùng trao đổi

- Quy tắc tổng cần một điểm liên tục, còn công thức Hiriart-Urruty và Phelps thì không. Khi dùng mỗi công thức trong một bài toán có ràng buộc, cái giá phải trả là gì?
- Nguyên lý Ekeland cho một điểm, nhưng không cho cách tính điểm đó. Hãy thảo luận xem chứng minh cần thêm gì để trở thành một phương pháp.
- Định lý Mazur cho các điểm khả vi Gâteaux của một hàm lồi trên $\ell^1$, còn định lý Asplund không cho điểm khả vi Fréchet nào ở đó. Tính chất nào của không gian đối ngẫu tạo ra sự khác biệt?
