---
title: "Bài tập"
source: content/G6-riemann-surfaces/04-hodge-decomposition/exercises.md
source_hash: "6235cba3"
translator: agent
reviewed_by: ""
---

::: exercise exr:hodg-torus-forms {level=1}
Cho $X = \mathbb{C}/\Lambda$ là một xuyến có diện tích $A$, và cho $\omega = a \, dx + b \, dy$ với $a, b \in \mathbb{C}$.

1. Từ @def:hodg-harmonic-differential, chứng minh rằng $dx$ và $dy$ là các vi phân điều hòa trên $X$.
2. Tìm $\omega^{1, 0}$, $\omega^{0, 1}$ và $\| \omega \|^2$.
:::

::: exercise exr:hodg-star-harmonic {level=1}
Cho $\omega$ là một vi phân điều hòa trên một mặt Riemann $X$.

1. Từ @def:hodg-harmonic-differential, chứng minh rằng $\star \omega$ điều hòa.
2. Chứng minh rằng $\star \omega = - i \omega$ khi và chỉ khi $\omega \in \Omega(X)$.
:::

::: exercise exr:hodg-exact-coexact {level=1}
1. Cho $f$ và $g$ là các hàm trơn trên một mặt Riemann compact. Chứng minh rằng $df$ và $\star dg$ trực giao.
2. Tính $\langle df, \star dg \rangle$ trên $\mathbb{D}$ với $f = x$ và $g = y$. Vì sao điều này không mâu thuẫn với @prop:hodg-orthogonal?
:::

::: exercise exr:hodg-l-cover {level=2}
Cho $X_{a, b}$ là mặt của @ex:hodg-l-shape.

1. Tìm $\| dz \|^2$ trên $X_{a, b}$.
2. Cho $a$ và $b$ là các số nguyên dương. Chứng minh rằng $z \mapsto z + \mathbb{Z} + i \mathbb{Z}$ xác định một ánh xạ chỉnh hình $f \colon X_{a, b} \to \mathbb{C}/(\mathbb{Z} + i \mathbb{Z})$. Tìm bậc và các điểm phân nhánh của nó, rồi kiểm tra công thức Riemann-Hurwitz.
3. Tìm một hàm phân hình khác hằng trên $X_{a, b}$ với các giá trị $a$ và $b$ này.
:::

::: exercise exr:hodg-split {level=2}
Cho $\omega$ là một vi phân điều hòa thực trên một mặt Riemann $X$.

1. Chứng minh rằng $\alpha = \omega + i \star \omega$ là vi phân chỉnh hình duy nhất có $\operatorname{Re} \alpha = \omega$.
2. Cho $u$ là một hàm điều hòa thực trên một đĩa $D$ và $\omega = du$. Dùng phần 1 để tìm một hàm chỉnh hình trên $D$ có phần thực là $u$.
:::

::: exercise exr:hodg-parallelogram {level=2}
1. Chứng minh đẳng thức hình bình hành @eq:hodg-parallelogram trong một không gian tích trong trên $\mathbb{C}$.
2. Chứng minh rằng chuẩn $\max(|x|, |y|)$ trên $\mathbb{R}^2$ không thỏa luật này, và theo chuẩn này điểm $(0, 1)$ có nhiều hơn một điểm gần nhất trên đường thẳng $y = 0$.
:::

::: exercise exr:hodg-sphere {level=2}
Không dùng $\Omega(\mathbb{P}^1) = 0$, chứng minh rằng một vi phân điều hòa trên $\mathbb{P}^1$ bằng $0$. Suy ra $\Omega(\mathbb{P}^1) = 0$.
:::

::: exercise exr:hodg-zero-periods {level=2}
Cho $X$ là một mặt Riemann compact và $\alpha \in \Omega(X)$.

1. Chứng minh rằng $\alpha = 0$ nếu mọi chu kỳ của $\alpha$ bằng $0$.
2. Chứng minh rằng $\alpha = 0$ nếu phần thực của mọi chu kỳ của $\alpha$ bằng $0$.
:::

::: exercise exr:hodg-torus-parts {level=2}
Trên xuyến vuông $\mathbb{C}/(\mathbb{Z} + i \mathbb{Z})$, cho $\omega = \cos(2 \pi (x + y)) \, dx$. Tìm phân tích $\omega = h + df + \star dg$ của @thm:hodg-decomposition, và kiểm tra công thức cho $\| \omega \|^2$.
:::

::: exercise exr:hodg-disc {level=2}
1. Chứng minh rằng các dạng $z^n \, dz$, $n \ge 0$, trực giao trong $L^2(\mathbb{D})$ và $\| z^n \, dz \|^2 = 2 \pi / (n + 1)$. Suy ra $\mathcal{H}(\mathbb{D})$ có số chiều vô hạn.
2. Chứng minh rằng $\mathcal{H}(\mathbb{C}) = 0$. Với $f$ chỉnh hình, hãy chặn $|f(w)|$ bằng trung bình của nó trên một đĩa lớn tâm $w$.
:::

::: exercise exr:hodg-convex {level=3}
Cho $V$ là một không gian tích trong đầy đủ trên $\mathbb{R}$ hoặc $\mathbb{C}$, cho $C \subseteq V$ đóng, lồi và khác rỗng, và cho $x \in V$.

1. Chứng minh rằng $C$ có đúng một điểm $k$ gần $x$ nhất.
2. Chứng minh rằng $\operatorname{Re} \langle x - k, c - k \rangle \le 0$ với mọi $c \in C$, và $k$ là điểm duy nhất của $C$ có tính chất này.
3. Suy ra @thm:hodg-projection.
:::

::: exercise exr:hodg-weyl-functions {level=3}
Cho $U \subseteq \mathbb{C}$ mở, và cho $V$ là bổ sung đầy đủ của $C^\infty_c(U)$ theo tích trong $\langle f, g \rangle = \int_U f \bar g \, dA$. Cho $\xi \in V$ với $\langle \xi, \Delta f \rangle = 0$ với mọi $f \in C^\infty_c(U)$. Chứng minh rằng có một hàm điều hòa $u$ trên $U$ với $\langle \xi, \varphi \rangle = \int_U u \bar\varphi \, dA$ với mọi $\varphi \in C^\infty_c(U)$.
:::

::: exercise exr:hodg-real-dimension {level=3}
Cho $X$ là một mặt Riemann compact giống $g$.

1. Dùng @prop:hodg-closed-split và @exr:hodg-split, chứng minh rằng $\dim_{\mathbb{R}} \Omega(X) = 2g$. Đây là một chứng minh thứ hai cho $\dim_{\mathbb{C}} \Omega(X) = g$.
2. Cho $c_1, \dots, c_{2g}$ là một cơ sở của $H_1(X, \mathbb{Z})$, và cho $r_1, \dots, r_{2g}$ là các số thực. Chứng minh rằng có đúng một $\alpha \in \Omega(X)$ với $\operatorname{Re} \int_{c_j} \alpha = r_j$ với mọi $j$.
:::

::: exercise exr:hodg-genus-zero {level=3}
Cho $X$ là một mặt Riemann compact giống $0$, và cho $p \in X$.

1. Dùng @thm:hodg-singularities, nhưng không dùng @thm:hodg-functions-exist, để tìm một hàm phân hình trên $X$ có một cực điểm đơn tại $p$ và không có cực điểm nào khác.
2. Suy ra $X$ song chỉnh hình với $\mathbb{P}^1$.
:::

::: exercise exr:hodg-weyl1940 {level=4 source=weyl1940}
Weyl làm việc với các trường vectơ trên các tập mở của $\mathbb{R}^3$. Cho $G \subseteq \mathbb{R}^3$ mở, và cho $V$ là bổ sung đầy đủ của không gian các trường vectơ thực trơn có giá compact trong $G$, với $\langle \xi, \eta \rangle = \int_G \xi \cdot \eta$. Cho $E$ là bao đóng của các gradient $\nabla f$ và $S$ là bao đóng của các rot $\nabla \times v$, với $f$ và $v$ trơn có giá compact trong $G$.

1. Chứng minh rằng $V = E \oplus S \oplus H$ với các không gian con đóng trực giao với nhau.
2. Chứng minh rằng mỗi phần tử của $H$ là một trường trơn trên $G$ có độ phân kỳ bằng $0$ và rot bằng $0$. Bạn được dùng định lý giá trị trung bình cho các hàm điều hòa trên các hình cầu trong $\mathbb{R}^3$.
3. Chứng minh rằng $H = 0$ khi $G = \mathbb{R}^3$.
:::

::: exercise exr:hodg-hilbert1900 {level=4 source=hilbert1900}
Hilbert chứng minh sự tồn tại bằng cách đi theo một dãy có năng lượng tiến tới cận dưới đúng.

1. Trong các hàm $C^1$ trên $[0, 1]$ với $f(0) = a$ và $f(1) = b$, cho $f_n$ là một dãy có năng lượng $\int_0^1 f_n'(x)^2 \, dx$ tiến tới cận dưới đúng. Dùng @eq:hodg-parallelogram, chứng minh rằng $(f_n)$ hội tụ đều, và tìm giới hạn.
2. Chứng minh rằng các hàm $\varphi_\varepsilon$ của @ex:hodg-weierstrass không hội tụ đều khi $\varepsilon \to 0$.
3. Xét các hàm liên tục, trơn từng khúc $u$ trên $\bar{\mathbb{D}}$ với $u = 0$ trên đường tròn và $u(0) = 1$. Dùng $u_\varepsilon = \min(1, \log |z| / \log \varepsilon)$, chứng minh rằng cận dưới đúng của năng lượng bằng $0$ và không đạt được.
:::

::: exercise exr:hodg-compute-dirichlet {level=2 compute=true}
Trên hình vuông đơn vị, cho $u = e^x \cos y$. Dùng gói Go `harmonic`, hoặc một chương trình của riêng bạn theo @alg:hodg-relax, với giá trị biên của $u$ trên các lưới có $n = 4, 8, 16, 32$ ô vuông mỗi cạnh.

1. Cho biết sai số lớn nhất tại một điểm lưới và số lượt quét với dung sai $10^{-13}$.
2. Khi $n$ tăng gấp đôi, các đại lượng này thay đổi theo những thừa số nào?
3. Giải thích vì sao giá trị biên của $x^2 - y^2$ cho đúng hàm này trên mỗi lưới.
:::

::: exercise exr:hodg-lean-projection {level=2 lean=true}
Chứng minh trong Lean rằng $K + K^\perp = V$ với một không gian con đóng $K$ của một không gian tích trong thực đầy đủ $V$, bằng `Submodule.sup_orthogonal_of_hasOrthogonalProjection`.

```lean
import Mathlib.Analysis.InnerProductSpace.Projection.Submodule

example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [CompleteSpace V]
    (K : Submodule ℝ V) (hK : IsClosed (K : Set V)) : K ⊔ Kᗮ = ⊤ := by
  sorry
```
:::
