---
title: "Bài tập"
source: content/G6-riemann-surfaces/03-forms-on-surfaces/exercises.md
source_hash: "83a973d9"
translator: agent
reviewed_by: ""
---

::: exercise exr:sdf-dz-infinity {level=1}
Trên $\mathbb{P}^1$, cho $w = 1/z$.

1. Tìm cấp của $dz$ tại $\infty$, và cấp của $z^n \, dz$ tại $0$ và tại $\infty$ với mỗi $n \in \mathbb{Z}$.
2. Cho $R = p/q$ với các đa thức $p$ và $q$ không có không điểm chung, $p \neq 0$. Chứng minh rằng $\operatorname{ord}_\infty (R \, dz) = \deg q - \deg p - 2$.
3. Suy ra $\deg (R \, dz) = -2$ mà không dùng @thm:sdf-degree.
:::

::: exercise exr:sdf-rational-residues {level=1}
Cho $\omega = dz/(z^2 + 1)$ trên $\mathbb{P}^1$.

1. Tìm thặng dư của $\omega$ tại $i$ và $-i$, cùng cấp và thặng dư của nó tại $\infty$.
2. Làm tương tự cho $z \, \omega$, và kiểm tra @eq:sdf-residue-theorem cho cả hai.
:::

::: exercise exr:sdf-rotation-form {level=1}
Cho $\omega = x \, dy - y \, dx$ trên $\mathbb{C}$.

1. Viết $\omega$ theo $dz$ và $d\bar{z}$, và tìm các phần kiểu $(1, 0)$ và $(0, 1)$ của nó. Dạng $\omega$ có một kiểu không?
2. Tính $\partial \omega$, $\bar{\partial} \omega$ và $d \omega$, và kiểm tra rằng $d\omega = 2 \, dx \wedge dy$.
3. Tính $\star \omega$.
:::

::: exercise exr:sdf-cubic {level=1}
Cho $X$ là mặt compact $y^2 = x^3 - x$ giống $1$.

1. Chứng minh trong các bản đồ rằng $dx/y$ không có không điểm và không có cực điểm trên $X$, kể cả tại $\infty$.
2. Tìm các không điểm và cực điểm của $dx$ và của $dy$ trên $X$, cùng bậc của cả hai.
:::

::: exercise exr:sdf-dbar-rules {level=2}
Cho $f$ và $g$ là các hàm trơn trên một mặt Riemann $X$.

1. Chứng minh, không tính toán trong bản đồ, rằng $\bar{\partial} f = 0$ khi và chỉ khi $df_p \colon T_p X \to \mathbb{C}$ là $\mathbb{C}$-tuyến tính với mỗi $p$.
2. Chứng minh rằng $\bar{\partial} (f g) = f \, \bar{\partial} g + g \, \bar{\partial} f$.
:::

::: exercise exr:sdf-orders-infinity {level=2}
Cho $X$ là mặt $y^2 = x^5 - 1$. Theo @exr:rsurf-pole-orders, $\operatorname{ord}_\infty x = -2$ và $\operatorname{ord}_\infty y = -5$.

1. Dùng @eq:sdf-order-df để tìm $\operatorname{ord}_\infty (dx)$ và $\operatorname{ord}_\infty (dx/y)$ mà không dùng bản đồ $v$.
2. Tìm $\operatorname{ord}_\infty (x^i y^j \, dx)$ với mọi số nguyên $i$ và $j$.
3. Tìm mọi $i \geq 0$ và $j \in \mathbb{Z}$ sao cho $x^i y^j \, dx$ chỉnh hình trên $X$.
:::

::: exercise exr:sdf-residue-algebra {level=2}
Đây là một chứng minh thứ hai của @prop:sdf-residue-chart cho cực điểm, không dùng tích phân. Cho $z$ và $w$ là các bản đồ có tâm tại $p$, và cho $\omega = \sum_{n \geq -m} c_n w^n \, dw$ là một vi phân phân hình gần $p$.

1. Chứng minh rằng đạo hàm $F'(z)$ của một hàm $F$ phân hình tại $0$ không có số hạng $z^{-1}$. Suy ra rằng với $n \neq -1$, vi phân $w^n \, dw$ có thặng dư $0$ trong bản đồ $z$.
2. Viết $w = z \, h(z)$ với $h(0) \neq 0$, và chứng minh rằng $dw/w$ có thặng dư $1$ trong bản đồ $z$.
3. Kết luận.
:::

::: exercise exr:sdf-zeros-pencil {level=2}
Cho $X$ là mặt $y^2 = x^5 - 1$, và cho $\omega_a = (x - a) \, dx/y$ với $a \in \mathbb{C}$.

1. Tìm các không điểm của $x \, dx/y$ và cấp của chúng.
2. Tìm các không điểm của $\omega_a$ với mỗi $a$.
3. Chứng minh rằng với mỗi điểm $p \in X$, sai khác một thừa số, có đúng một tổ hợp của $dx/y$ và $x \, dx/y$, với các hệ số không đồng thời bằng $0$, triệt tiêu tại $p$.
:::

::: exercise exr:sdf-pullback {level=2}
Cho $F \colon X \to Y$ là một ánh xạ chỉnh hình khác hằng, có bội $e_p$ tại $p$, và cho $\omega \neq 0$ là một vi phân phân hình trên $Y$.

1. Chứng minh rằng $F^* \omega$ là một vi phân phân hình trên $X$, với $\operatorname{ord}_p (F^* \omega) = e_p ( \operatorname{ord}_{F(p)} \omega + 1 ) - 1$.
2. Chứng minh rằng $\operatorname{Res}_p (F^* \omega) = e_p \operatorname{Res}_{F(p)} \omega$.
3. Kiểm tra phần 1 cho $\omega = dz$ trên $\mathbb{P}^1$ và $F(z) = z^n$ với $n \geq 1$, tại $0$ và tại $\infty$.
:::

::: exercise exr:sdf-imaginary-period {level=2}
Cho $e_1 > e_2 > e_3$ là các số thực, và $h(x) = (x - e_1)(x - e_2)(x - e_3)$.

1. Dùng $x = - t$ và @eq:sdf-agm-period, chứng minh rằng $\int_{-\infty}^{e_3} dx/\sqrt{- h(x)} = \pi/M(\sqrt{e_1 - e_3}, \sqrt{e_2 - e_3})$.
2. Cho $T(x) = e_2 + (e_1 - e_2)(e_3 - e_2)/(x - e_2)$. Chứng minh rằng $T$ là một ánh xạ tăng từ $(-\infty, e_3)$ lên $(e_2, e_1)$, và $h(T(x)) = c^2 \, h(x)/(x - e_2)^4$ với $c = (e_1 - e_2)(e_2 - e_3)$. Suy ra rằng $\int_{e_2}^{e_1} dx/\sqrt{- h(x)}$ có cùng giá trị.
3. Chứng minh rằng vòng nâng của đoạn $[e_2, e_1]$, đi tới trên một lá và đi về trên lá kia, là một vòng kín mà trên đó $dx/y$ có chu kỳ $\pm 2 \pi i/M(\sqrt{e_1 - e_3}, \sqrt{e_2 - e_3})$.
:::

::: exercise exr:sdf-hurwitz-from-degree {level=3}
Chứng minh của @thm:sdf-degree chỉ dùng công thức Riemann-Hurwitz cho các ánh xạ vào $\mathbb{P}^1$. Cho $F \colon X \to Y$ là một ánh xạ chỉnh hình bậc $n$ giữa các mặt Riemann compact giống $g$ và $h$, và giả sử $Y$ có một hàm phân hình khác hằng.

1. Cho $\omega \neq 0$ là một vi phân phân hình trên $Y$. Dùng @exr:sdf-pullback, chứng minh rằng $\deg (F^* \omega) = n \deg \omega + \sum_{p \in X} (e_p - 1)$.
2. Chứng minh rằng $X$ cũng có một hàm phân hình khác hằng, và suy ra $2g - 2 = n(2h - 2) + \sum_p (e_p - 1)$.
:::

::: exercise exr:sdf-fermat-forms {level=3}
Cho $C$ là đường cong Fermat $x^d + y^d = 1$ trong $\mathbb{P}^2$ với $d \geq 3$, và cho $\omega_{a,b} = x^a y^b \, dx/y^{d - 1}$ với $a, b \geq 0$ và $a + b \leq d - 3$.

1. Chứng minh rằng $\omega_{a,b}$ có cấp $a$ tại mỗi điểm trong $d$ điểm có $x = 0$, và cấp $b$ tại mỗi điểm trong $d$ điểm có $y = 0$. Chứng minh rằng nó có cấp $d - 3 - a - b$ tại mỗi điểm trong $d$ điểm ở vô cực. Chứng minh rằng nó không có không điểm nào khác.
2. Kiểm tra rằng bậc bằng $2g - 2$.
3. Cho $\zeta = e^{2 \pi i/d}$. Dùng các tự đẳng cấu $(x, y) \mapsto (\zeta x, y)$ và $(x, y) \mapsto (x, \zeta y)$ để chứng minh rằng các $\omega_{a,b}$ đôi một trực giao.
:::

::: exercise exr:sdf-single-pole {level=3}
Cho $X$ là một mặt Riemann compact.

1. Cho $p \in X$, và cho $\omega$ là một vi phân chỉnh hình trên $X$ với $\operatorname{ord}_p \omega = 0$. Dùng thặng dư, chứng minh rằng không có hàm phân hình nào trên $X$ có đúng một cực điểm, và cực điểm đó là một cực điểm đơn tại $p$.
2. Cho $X$ là mặt $y^2 = h(x)$ của @prop:sdf-hyperelliptic-differentials với $g \geq 1$. Tìm một $\omega$ như vậy cho mỗi điểm $p$.
3. Với một mặt $X$ tổng quát giống $g \geq 1$, sự tồn tại của một $\omega$ như vậy cần đến Chương 6. Thay vào đó, hãy chứng minh khẳng định cho các mặt $X$ này bằng @cor:brc-simple-pole.
:::

::: exercise exr:sdf-upper-bound {level=3}
Cho $X$ là một mặt Riemann compact giống $g$, nên $H_1(X, \mathbb{Z}) \cong \mathbb{Z}^{2g}$.

1. Cho $\omega, \eta \in \Omega(X)$ và $\omega + \bar{\eta} = dF$ với một hàm trơn $F$. Chứng minh rằng $\omega \wedge \bar{\omega} = d(F \bar{\omega})$, và từ @thm:sdf-positivity suy ra $\omega = 0$. Chứng minh rằng cũng có $\eta = 0$.
2. Suy ra rằng $\omega + \bar{\eta} \mapsto \operatorname{per}_{\omega + \bar{\eta}}$ là một ánh xạ tuyến tính đơn ánh từ $\Omega(X) \oplus \overline{\Omega(X)}$ vào $\operatorname{Hom}(H_1(X, \mathbb{Z}), \mathbb{C})$, và $\dim \Omega(X) \leq g$.
:::

::: exercise exr:sdf-three-kinds {level=4 source=riemann1857}
Một tích phân Abel là một tích phân $\int_{p_0}^p \omega$ của một vi phân phân hình $\omega$ trên một mặt compact $X$. Nó thuộc loại một nếu $\omega$ chỉnh hình, thuộc loại hai nếu $\omega$ có cực điểm nhưng mọi thặng dư đều bằng $0$, và thuộc loại ba trong các trường hợp còn lại.

1. Cho $P$ là tập các cực điểm, và cho $p_0, p \notin P$. Chứng minh rằng giá trị tại $p$ được xác định bởi $\omega$, $p_0$ và $p$, sai khác các chu kỳ của $\omega$ trên $X \setminus P$. Chứng minh rằng các chu kỳ này chứa $2 \pi i \operatorname{Res}_q \omega$ với mỗi $q \in P$.
2. Trên $y^2 = x^3 - x$, tìm loại của $dx/y$, $x \, dx/y$ và $dx/((x - 2) y)$, cùng mọi cực điểm và thặng dư.
3. Cho $\omega$ thuộc loại hai. Chứng minh rằng gần mỗi cực điểm, $\int \omega$ là một hàm phân hình đơn trị.
4. Đọc cách Riemann xác định một tích phân trên mặt của ông bằng các kỳ dị và phần thực của các chu kỳ, và so sánh với ràng buộc về cực điểm @eq:sdf-pole-constraint.
:::

::: exercise exr:sdf-fermat-periods {level=4 source=rohrlich1978}
Cho $C$ là đường cong Fermat $x^d + y^d = 1$ với $d \geq 3$, và $\zeta = e^{2 \pi i/d}$. Với $r, s \geq 1$ và $r + s \leq d - 1$, cho $\omega_{r,s} = x^{r - 1} y^{s - d} \, dx$, một vi phân chỉnh hình.

1. Cho $\gamma$ là đường đi gồm các điểm thực với $x$ từ $0$ đến $1$ và $y \geq 0$. Chứng minh rằng $\int_\gamma \omega_{r,s} = \frac{1}{d} B(\frac{r}{d}, \frac{s}{d})$, với [[beta-function|hàm beta]] $B$ của @def:gz-beta.
2. Cho $A(x, y) = (\zeta x, y)$ và $B(x, y) = (x, \zeta y)$ trên $C$. Chứng minh rằng xích $\kappa = \gamma - A \gamma - B \gamma + A B \gamma$ là một chu trình.
3. Chứng minh rằng $\int_\kappa \omega_{r,s} = \frac{1}{d} (1 - \zeta^r)(1 - \zeta^s) B(\frac{r}{d}, \frac{s}{d})$, và tìm các tích phân dọc $A^j B^k \kappa$.
4. Rohrlich chứng minh rằng các chu trình $A^j B^k \kappa$ sinh ra $H_1(C, \mathbb{Z})$. Suy ra lưới các chu kỳ với $d = 3$.
:::

::: exercise exr:sdf-compute {level=2 compute=true}
Tính $I = \int_1^\infty dx/\sqrt{x^3 - x}$ theo hai cách, bằng gói Go `periods` hoặc bằng một chương trình của riêng bạn.

1. Dùng $I = \pi/M(\sqrt{2}, 1)$. Cần bao nhiêu bước lặp của trung bình để được $10$ chữ số thập phân đúng?
2. Chứng minh rằng phép đổi biến $x = 1 + \tan^2 s$ biến $I$ thành $\int_0^{\pi/2} 2 \, ds/\sqrt{1 + \cos^2 s}$, và dùng công thức hình thang với $4$, $8$ và $16$ bước bằng nhau. Vì sao nó hội tụ nhanh như vậy?
3. Dùng `Loop` trên hình vuông có tâm $-1/2$ và nửa cạnh $3/4$, đi quanh $-1$ và $0$. So sánh tích phân của $dx/y$ dọc vòng nâng của nó với $2I$.
:::

::: exercise exr:sdf-lean {level=2 lean=true}
Chu kỳ của $dz/z$ dọc đường tròn đơn vị là $2 \pi i$. Hãy chứng minh điều này trong Lean bằng `circleIntegral.integral_sub_inv_of_mem_ball`.

```lean
import Mathlib.MeasureTheory.Integral.CircleIntegral

open Complex

example : (∮ z in C(0, 1), z⁻¹) = 2 * Real.pi * I := by
  sorry
```
:::
