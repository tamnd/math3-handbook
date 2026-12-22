---
title: "Bài tập"
source: content/G6-riemann-surfaces/09-uniformization/exercises.md
source_hash: "a2828a7b"
translator: agent
reviewed_by: ""
---

::: exercise exr:unfm-automorphisms {level=1}
1. Tìm mọi tự đẳng cấu của $\mathbb{C}$ giao hoán với $T(z) = z + 1$.
2. Tìm mọi tự đẳng cấu của $\mathbb{C} \setminus \{ 0 \}$. Dùng ánh xạ phủ $z \mapsto e^{2 \pi i z}$ và chứng minh phần 3 của @thm:unfm-quotients.
:::

::: exercise exr:unfm-green-examples {level=1}
1. Với $a \in \mathbb{D}$, $a \neq 0$, tìm $G_a(0)$. Chứng minh rằng mỗi đường mức $G_a = t$ với $t > 0$ là một đường tròn.
2. Tìm hàm Green của $\mathbb{C} \setminus (- \infty, 0]$ với cực điểm $1$.
:::

::: exercise exr:unfm-curvature-examples {level=1}
Tìm độ cong của các mêtric sau.

1. Mêtric $|z|^a \, |dz|$ trên $\mathbb{C} \setminus \{ 0 \}$, với $a$ thực.
2. Mêtric $e^{|z|^2} \, |dz|$ trên $\mathbb{C}$.
3. Mêtric $\frac{|dz|}{\cos x}$ trên dải $|x| < \frac{\pi}{2}$, trong đó $z = x + iy$.
:::

::: exercise exr:unfm-classify {level=1}
Mô hình nào phủ mỗi mặt sau?

1. Mặt $\mathbb{D} \setminus \{ 0 \}$.
2. Mặt $\mathbb{C} \setminus \mathbb{Z}$.
3. Đường bậc bốn phẳng trơn $x^4 + y^4 + z^4 = 0$ trong $\mathbb{P}^2$.
4. Đường cong $xy = 1$ trong $\mathbb{C}^2$.
:::

::: exercise exr:unfm-plane-not-disc {level=2}
Hãy đưa ra ba chứng minh rằng $\mathbb{C}$ và $\mathbb{D}$ không song chỉnh hình với nhau, mà không dùng định lý Liouville cho các hàm nguyên:

1. bằng các hàm Green;
2. bằng các tự đẳng cấu: chứng minh rằng hai tự đẳng cấu bất kỳ của $\mathbb{C}$ không có điểm bất động thì giao hoán với nhau, và điều này sai với $H$;
3. bằng các mêtric: chứng minh rằng không có mêtric bảo giác nào trên $\mathbb{C}$ nhận mọi tự đẳng cấu của $\mathbb{C}$ làm phép đẳng cự.
:::

::: exercise exr:unfm-smooth-subharmonic {level=2}
1. Cho $u$ là một hàm thực trơn trên $X$ với $\Delta u \geq 0$ trong mỗi bản đồ. Chứng minh rằng $u$ điều hòa dưới. Với một đĩa tọa độ đóng $B$, hãy xét $u - u_B + \varepsilon |z|^2$.
2. Cho $f$ là một hàm chỉnh hình trên $X$. Tính $\Delta \log(1 + |f|^2)$ trong một bản đồ.
3. Từ đó suy ra lại rằng các hàm chỉnh hình trên một mặt Riemann compact là hằng.
:::

::: exercise exr:unfm-no-green {level=2}
Không dùng @thm:unfm-green, chứng minh rằng các mặt sau không có hàm Green.

1. Một mặt Riemann compact. Hãy xét giá trị cực tiểu.
2. Mặt phẳng $\mathbb{C}$. Hãy so sánh một hàm dương $h$ với $\log(R/|z|)$.
:::

::: exercise exr:unfm-flat-cylinder {level=2}
Cho $X = \mathbb{C} \setminus \{ 0 \}$ với ánh xạ phủ $\pi(z) = e^z$.

1. Tìm mêtric bảo giác $m$ trên $X$ với $\pi^* m = |dz|$.
2. Tìm độ dài của đường tròn $|w| = r$ và diện tích của hình vành khăn $1 < |w| < R$. Với mêtric này, $X$ trông như thế nào?
3. Làm lại phần 1 với ánh xạ phủ $z \mapsto e^{2 \pi i z}$. Điều này nói gì về phần 2 của @thm:unfm-curvature-metric đối với các mặt không hyperbolic?
:::

::: exercise exr:unfm-constant-maps {level=2}
1. Cho $X$ là một mặt Riemann không song chỉnh hình với $\mathbb{P}^1$. Chứng minh rằng mỗi ánh xạ chỉnh hình $\mathbb{P}^1 \to X$ là hằng.
2. Chứng minh rằng mỗi ánh xạ chỉnh hình từ một xuyến vào một mặt compact có giống $g \geq 2$ là hằng.
:::

::: exercise exr:unfm-hyperbolic-maps {level=2}
1. Cho $f \colon X \to Y$ là một ánh xạ chỉnh hình giữa các mặt hyperbolic, với các mêtric hyperbolic của chúng. Chứng minh rằng độ dài của $f \circ \gamma$ không lớn hơn độ dài của $\gamma$, với mỗi đường đi trơn từng khúc $\gamma$ trong $X$.
2. Chứng minh rằng mêtric hyperbolic của $\mathbb{D} \setminus \{ 0 \}$ là $\frac{|dw|}{|w| \log(1/|w|)}$.
3. Tìm độ dài của đường tròn $|w| = r$ theo mêtric này, và giới hạn của nó khi $r \to 0$.
:::

::: exercise exr:unfm-prove-perron {level=3}
Chứng minh @thm:unfm-perron. Cho $\mathcal{F}$ là một họ Perron trên $W$ với bao trên $s$, và $B \subset W$ là một đĩa tọa độ đóng.

1. Với $x_0 \in \operatorname{int} B$, tìm một dãy tăng trong $\mathcal{F}$ gồm các hàm điều hòa trên $\operatorname{int} B$ và có giới hạn tại $x_0$ là $s(x_0)$.
2. Cho $s(x_0) < \infty$. Chứng minh rằng giới hạn $w$ của dãy bằng $s$ trên toàn bộ $\operatorname{int} B$.
3. Hoàn thành chứng minh.
:::

::: exercise exr:unfm-prove-uniformization {level=3}
Cho $X$ là một mặt Riemann đơn liên có các hàm Green. Chứng minh rằng $X$ song chỉnh hình với $\mathbb{D}$.

1. Xây dựng $f_p \colon X \to \mathbb{D}$ với $|f_p| = e^{-G_p}$.
2. Chứng minh rằng $G_p(q) = G_q(p)$ với $p \neq q$.
3. Chứng minh rằng $f_p$ là đơn ánh, và hoàn thành chứng minh.
:::

::: exercise exr:unfm-prove-picard {level=3}
1. Chứng minh @thm:unfm-picard.
2. Cho $f$ là một hàm nguyên sao cho $f \circ f$ không có điểm bất động. Chứng minh rằng $f(z) = z + b$ với $b \neq 0$. Hãy xét $h(z) = \frac{f(f(z)) - z}{f(z) - z}$.
:::

::: exercise exr:unfm-curvature-comparison {level=3}
1. Cho $\lambda \, |dz|$ là một mêtric bảo giác trên $\mathbb{D}$ với độ cong $K \leq -1$ tại mỗi điểm. Chứng minh rằng $\lambda(z) \leq \frac{2}{1 - |z|^2}$. Với $r < 1$, hãy so sánh $\lambda$ với $\lambda_r(z) = \frac{2r}{r^2 - |z|^2}$ trên $|z| < r$, tại một điểm cực đại của $\lambda/\lambda_r$.
2. Cho $X$ compact. Chứng minh rằng $X$ có nhiều nhất một mêtric bảo giác với độ cong hằng $-1$.
:::

::: exercise exr:unfm-exhaustion {level=4 source=koebe1907}
Cho $X$ là hợp của các tập mở đơn liên $\Omega_1 \subset \Omega_2 \subset \cdots$ có hàm Green. Koebe tìm ánh xạ từ $X$ như giới hạn của các ánh xạ từ các tập $\Omega_n$. Cho $p \in \Omega_1$, và cho $z$ là một bản đồ với $z(p) = 0$.

1. Chứng minh rằng có các ánh xạ song chỉnh hình $f_n \colon \Omega_n \to \{ |w| < R_n \}$ với $f_n(p) = 0$ và $\frac{d f_n}{dz}(p) = 1$, và $R_1 \leq R_2 \leq \cdots$.
2. Một hàm chỉnh hình đơn ánh $F$ trên $|\zeta| < R$ với $F(0) = 0$ và $F'(0) = 1$ thỏa mãn $|F(\zeta)| \leq \frac{R^2 |\zeta|}{(R - |\zeta|)^2}$. Bạn có thể dùng điều này mà không cần chứng minh. Chứng minh rằng một dãy con của $(f_n)$ hội tụ trên $X$, đều trên các tập compact, tới một hàm chỉnh hình đơn ánh $f$.
3. Chứng minh rằng $X$ song chỉnh hình với $\mathbb{C}$ hoặc với $\mathbb{D}$.
:::

::: exercise exr:unfm-algebraic-functions {level=4 source=poincare1883}
Định lý năm 1883 của Poincaré biểu diễn một hàm đa trị $y$ của $x$ bằng hai hàm đơn trị của một biến thứ ba. Cho $F(x, y)$ là một đa thức bất khả quy có bậc dương theo $y$, và cho $X$ là mặt của nó trong @thm:brc-algebraic-function.

1. Chứng minh rằng có một mô hình $M$ và các hàm phân hình $x(t)$, $y(t)$ trên $M$ với $F(x(t), y(t)) = 0$. Chứng minh rằng chúng bất biến dưới một nhóm $\Gamma \cong \pi_1(X)$ các tự đẳng cấu của $M$ tác động không có điểm bất động.
2. Các hàm $x(t)$ và $y(t)$ thuộc loại nào nếu $X$ có giống $0$, và nếu nó có giống $1$?
3. Cho $X$ có giống $g \geq 2$, và cho $x(t)$, $y(t)$ là các hàm phân hình trên $\mathbb{C}$ với $F(x(t), y(t)) = 0$. Chứng minh rằng cả hai đều là hằng.
:::

::: exercise exr:unfm-compute {level=2 compute=true}
Dùng hàm `Green` của gói `uniformize` với dung sai $10^{-9}$.

1. Cho $n = 80$. Tìm giá trị tại điểm $(\frac{1}{2}, 0)$ với đĩa đơn vị và với toàn bộ hình vuông. Vì sao giá trị thứ hai phải lớn hơn, sai khác sai số của phương pháp?
2. Lấy bước lưới làm đơn vị độ dài, để đĩa đơn vị có bán kính $n/2$. Tìm các giá trị với đĩa tại điểm cách tâm bốn bước, với $n = 20$, $40$ và $80$. Bạn thấy tính chất nào của $\mathbb{C}$?
:::

::: exercise exr:unfm-lean {level=2 lean=true}
Chứng minh trong Lean rằng $\exp$ là một ánh xạ phủ từ $\mathbb{C}$ vào $\mathbb{C} \setminus \{ 0 \}$, và tìm các thớ của nó. Khẳng định thứ nhất có trong Mathlib.

```lean
import Mathlib.Analysis.Complex.CoveringMap

example : IsCoveringMap
    (fun z : ℂ ↦ (⟨Complex.exp z, z.exp_ne_zero⟩ : {z : ℂ // z ≠ 0})) := by
  sorry

example (z w : ℂ) : Complex.exp z = Complex.exp w ↔
    ∃ n : ℤ, z = w + n * (2 * Real.pi * Complex.I) := by
  sorry
```
:::
