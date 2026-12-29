---
title: "Bài tập"
source: content/C17-convex-analysis/06-variational-analysis/exercises.md
source_hash: "ba9d5bfa"
translator: agent
reviewed_by: ""
---

::: exercise exr:vrnl-clarke-max {level=1}
Cho $f(x) = \max(x, 0)$ và $g(x) = \min(x, 0)$ trên $\mathbb{R}$. Tìm $\partial_C f(x)$ và $\partial_C g(x)$ với mỗi $x$. Sau đó tìm $\partial_L g(0)$, và so sánh với @thm:vrnl-clarke-hull.
:::

::: exercise exr:vrnl-minus-abs {level=1}
Cho $f(x) = -\lvert x \rvert$ trên $\mathbb{R}$. Chứng tỏ rằng $\hat\partial f(0) = \varnothing$. Dùng nón $N_{\operatorname{epi} f}(0, 0)$ của @sec:vrnl-normals để chứng tỏ rằng $\partial_L f(0) = \{ -1, 1 \}$, và tìm $\partial_C f(0)$.
:::

::: exercise exr:vrnl-square-corner {level=1}
Tìm $\hat N_C(0)$ và $N_C(0)$ với hình vuông $C = [0, 1]^2$ và với tập đóng $S = \mathbb{R}^2 \setminus (0, 1)^2$.
:::

::: exercise exr:vrnl-cube-map {level=1}
Cho $F(x) = x^3$ trên $\mathbb{R}$. Chứng tỏ rằng $F$ không chính quy mêtric tại $0$ ứng với $0$. Chứng tỏ rằng $F$ chính quy mêtric tại $1$ ứng với $1$ với mọi hằng số $\kappa > \frac13$.
:::

::: exercise exr:vrnl-epi-intervals {level=1}
Cho $a_k \le b_k$ là các số thực với $a_k \to a$ và $b_k \to b$. Chứng tỏ rằng $\iota_{[a_k, b_k]} \xrightarrow{e} \iota_{[a, b]}$. Tìm giới hạn epi của $\iota_{(0, 1/k)}$.
:::

::: exercise exr:vrnl-clarke-minus {level=2}
Cho $f$ Lipschitz ở gần $x$ trong một không gian Banach. Chứng tỏ rằng $(-f)^\circ(x; v) = f^\circ(x; -v)$ và $\partial_C (-f)(x) = -\partial_C f(x)$. Chứng tỏ rằng $\partial_L (-g)(0) \ne -\partial_L g(0)$ với $g(x) = \lvert x \rvert$ trên $\mathbb{R}$.
:::

::: exercise exr:vrnl-min-smooth {level=2}
Cho $f_1, f_2 \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^1$, $g = \min(f_1, f_2)$, và cho $f_1(x) = f_2(x)$ và $\nabla f_1(x) \ne \nabla f_2(x)$. Chứng tỏ rằng $\partial_L g(x) = \{ \nabla f_1(x), \nabla f_2(x) \}$ và $\partial_C g(x)$ là đoạn thẳng nối hai gradient này.

Gợi ý: tại một điểm $y$ với $f_1(y) = f_2(y)$, một dưới gradient Fréchet của $g$ vừa là dưới gradient Fréchet của $f_1$ vừa là dưới gradient Fréchet của $f_2$.
:::

::: exercise exr:vrnl-sphere {level=2}
Cho $S = \{ x \in \mathbb{R}^n : \lVert x \rVert = 1 \}$ và $x \in S$. Dùng @cor:vrnl-tangent-space để tìm $T_S(x)$. Sau đó, từ các định nghĩa, chứng tỏ rằng $\hat N_S(x) = N_S(x) = \mathbb{R} x$.
:::

::: exercise exr:vrnl-smooth-coderivative {level=2}
Cho $F \colon \mathbb{R}^n \to \mathbb{R}^m$ thuộc lớp $C^1$ ở gần $\bar x$ và $\bar y = F(\bar x)$. Chứng tỏ rằng $D^* F(\bar x \mid \bar y)(w) = \{ F'(\bar x)^{\mathsf T} w \}$ với mỗi $w$.

Gợi ý: áp dụng @lem:vrnl-diffeo cho $\Psi(x, y) = (x, y - F(x))$.
:::

::: exercise exr:vrnl-kappa-compute {level=2 compute=true}
Viết hai giá trị thuộc kiểu `System` của `examples/C17/variational`. Giá trị thứ nhất là $g_1 = -x_2$, $g_2 = x_2 - x_1^2$ ở gần $0$. Giá trị thứ hai là $g_1 = x_1^2 + x_2^2 - 2$, $g_2 = x_1 + x_2 - 2$ ở gần $(1, 1)$. Tính `KappaGrid` với $n = 7$ và $r = 0.1$, $0.05$ cho cả hai. Giải thích các con số bằng @cor:vrnl-mfcq. Trong hệ thứ hai, hai gradient tại $(1, 1)$ song song với nhau. Hệ này có chính quy không?
:::

::: exercise exr:vrnl-exact-penalty {level=2}
Cho $X$, $Y$ là các không gian Banach và $F \colon X \to Y$ liên tục, với $F(\bar x) = 0$, và cho $F$ chính quy mêtric tại $\bar x$ ứng với $0$ với hằng số $\kappa$. Cho $f \colon X \to \mathbb{R}$ Lipschitz ở gần $\bar x$ với hằng số $L$, và cho $\bar x$ là một điểm cực tiểu địa phương của $f$ trên $F^{-1}(0)$. Chứng tỏ rằng $\bar x$ là một điểm cực tiểu địa phương của $f + \mu \lVert F(\cdot) \rVert$ với mỗi $\mu > L \kappa$.
:::

::: exercise exr:vrnl-penalty-epi {level=2}
Cho $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ nửa liên tục dưới và $C \subseteq \mathbb{R}^n$ đóng. Chứng tỏ rằng $f + k \operatorname{dist}(\cdot, C)^2 \xrightarrow{e} f + \iota_C$.
:::

::: exercise exr:vrnl-everywhere-square {level=3}
Cho $E \subseteq \mathbb{R}$ là một tập đo được sao cho $E \cap I$ và $I \setminus E$ có độ đo dương với mỗi khoảng mở $I$. Cho $f(x) = \int_0^x (\mathbf 1_E - \mathbf 1_{\mathbb{R} \setminus E})$. Chứng tỏ rằng $f$ Lipschitz và $\partial_C f(x) = [-1, 1]$ với mỗi $x$. Sau đó dựng một tập $E$ như vậy.

Gợi ý: dùng @thm:vrnl-gradient-formula và định lý Lebesgue về đạo hàm của một tích phân. Với $E$, liệt kê các khoảng có đầu mút hữu tỉ, và lần lượt đặt vào mỗi khoảng hai tập đóng không đâu trù mật, rời nhau, có độ đo dương và không giao với các tập trước đó.
:::

::: exercise exr:vrnl-perturbation {level=3}
Cho $X$, $Y$ là các không gian Banach và $F \colon X \to Y$ liên tục và chính quy mêtric tại $\bar x$ ứng với $F(\bar x)$ với hằng số $\kappa$. Cho $g \colon X \to Y$ Lipschitz ở gần $\bar x$ với hằng số $\mu < 1/\kappa$. Chứng tỏ rằng $F + g$ chính quy mêtric tại $\bar x$ ứng với $F(\bar x) + g(\bar x)$ với mọi hằng số lớn hơn $\kappa/(1 - \kappa \mu)$.

Gợi ý: lấy $\kappa' > \kappa$ với $\kappa' \mu < 1$. Từ $x_0 = x$, chọn $x_{j+1} \in F^{-1}(y - g(x_j))$ ở gần $x_j$, và chứng tỏ rằng các bước co lại theo hệ số $\kappa' \mu$.
:::

::: exercise exr:vrnl-product-set {level=3}
Cho $C = \{ x \in \mathbb{R}^2 : x_1 x_2 \le 0 \}$.

1. Chứng tỏ rằng $\hat N_C(0) = \{ 0 \}$ và $N_C(0)$ là hợp của hai trục, một nón không lồi.
2. Cho $F(x) = [x_1 x_2, \infty)$. Dùng @thm:vrnl-mordukhovich để chứng tỏ rằng $F$ không chính quy mêtric tại $0$ ứng với $0$, và kiểm tra điều này với $x = 0$ và $y = -\varepsilon$.
:::

::: exercise exr:vrnl-distance {level=3}
Cho $C \subseteq \mathbb{R}^n$ đóng, $d_C = \operatorname{dist}(\cdot, C)$, và cho $\overline{B}$ là hình cầu đơn vị đóng.

1. Với $x \in C$, chứng tỏ rằng $\hat\partial d_C(x) = \hat N_C(x) \cap \overline{B}$.
2. Với $x \notin C$ và $v \in \hat\partial d_C(x)$, chứng tỏ rằng $v = (x - p)/d_C(x)$ với mỗi điểm $p$ của $C$ gần $x$ nhất, và $x - p \in \hat N_C(p)$.
3. Với $\bar x \in C$, suy ra rằng $\partial_L d_C(\bar x) = N_C(\bar x) \cap \overline{B}$.
:::

::: exercise exr:vrnl-kl-rate {level=3}
Trong @thm:vrnl-finite-length, cho $f$ có tính chất KL tại giới hạn $\tilde x$ với $\varphi(s) = c s^{1 - \theta}$.

1. Với $\theta = 0$, chứng tỏ rằng dãy là hằng kể từ một chỉ số nào đó.
2. Với $0 < \theta \le \frac12$, đặt $S_k = \sum_{i > k} \lVert x_i - x_{i-1} \rVert$. Chứng tỏ rằng $S_k \le \frac{M}{1 + M} S_{k-1}$ với $k$ lớn, trong đó $M = 1 + c^2 (1 - \theta) b^2 / a$, và suy ra rằng $\lVert x_k - \tilde x \rVert \le C q^k$ với một $C$ và một $q < 1$ nào đó.
:::

::: exercise exr:vrnl-mexican-hat {level=4 source=absil2005}
Trong tọa độ cực trên $\mathbb{R}^2$, đặt $s(r) = 1/(1 - r^2)$, $g(r) = 4 r^4 / (4 r^4 + (1 - r^2)^4)$ và
$$ f(r, \theta) = e^{-s(r)} \bigl( 1 - g(r) \sin(\theta - s(r)) \bigr) \quad \text{với } r < 1 , \qquad f = 0 \quad \text{với } r \ge 1 . $$
Absil, Mahony và Andrews chứng tỏ rằng $f$ thuộc lớp $C^\infty$. Hãy thừa nhận điều này.

1. Chứng tỏ rằng $f > 0$ với $r < 1$, nên mỗi điểm của đường tròn đơn vị là một điểm cực tiểu.
2. Chứng tỏ rằng đường cong $\theta = s(r)$, $0 < r < 1$, là một đường gradient: dọc theo nó, $-\nabla f$ tiếp xúc với đường cong, và $r$ tăng. Gợi ý: chứng tỏ rằng $g/(1 - g) = r^2 s'(r)^2$.
3. Chứng tỏ rằng nghiệm của $x' = -\nabla f(x)$ xuất phát trên đường cong này có $r(t) \to 1$, mọi điểm của đường tròn đơn vị là một điểm giới hạn của nó, và độ dài của nó vô hạn.
4. Chứng tỏ rằng $f$ không có tính chất KL tại bất kỳ điểm nào của đường tròn đơn vị.
:::

::: exercise exr:vrnl-lean {level=2 lean=true}
Trong Lean với Mathlib, cho $E$ là một không gian định chuẩn thực. Ta nói rằng một số $c$ chặn các tỉ số của @def:vrnl-clarke-derivative cho $f \colon E \to \mathbb{R}$ tại $x$ theo hướng $v$ nếu với mỗi $\varepsilon > 0$ có $\delta > 0$ với $(f(y + t v) - f(y))/t \le c + \varepsilon$ khi $\lVert y - x \rVert < \delta$ và $0 < t < \delta$. Chứng minh rằng các cận $a$ cho $f$ và $b$ cho $g$ cho cận $a + b$ cho $f + g$. Đây là bước đầu tiên của @prop:vrnl-clarke-sum.
:::

## Cùng trao đổi

- Dưới vi phân Clarke lồi và có một lý thuyết đối ngẫu phong phú, còn dưới vi phân giới hạn nhỏ hơn và cho nhiều thông tin hơn. Bạn sẽ chọn mỗi loại cho những bài toán nào?
- Nguyên lý cực trị thay cho định lý tách. Chứng minh của nó dùng gì thay cho tính lồi, và nó sẽ hỏng ở bước nào trong một không gian vô hạn chiều?
- Tính chính quy mêtric đòi hỏi một ước lượng ở gần một điểm, còn định lý ánh xạ mở cho một ước lượng trên cả không gian. Những kết luận nào của chương này chỉ cần ước lượng địa phương?
- Mỗi hàm nửa đại số chính thường nửa liên tục dưới có tính chất KL, nhưng chiếc mũ của Absil, Mahony và Andrews thì không. Chứng minh độ dài hữu hạn cần gì ở hàm, và một phương pháp cần gì ở dữ liệu?
