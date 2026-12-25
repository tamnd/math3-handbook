---
title: "Bài tập"
source: content/G6-riemann-surfaces/05-divisors-line-bundles/exercises.md
source_hash: "286b4713"
translator: agent
reviewed_by: ""
---

::: exercise exr:divl-rational {level=1}
Cho $f = (z^2 - 1)/z$ trên $\mathbb{P}^1$.

1. Tìm $\operatorname{div} f$ và kiểm tra rằng bậc của nó bằng $0$.
2. Tìm $\operatorname{div}(df)$ và kiểm tra rằng bậc của nó bằng $-2$.
:::

::: exercise exr:divl-equivalence {level=1}
1. Chứng minh rằng $\sim$ là một quan hệ tương đương trên $\operatorname{Div}(X)$, và rằng từ $D \sim D'$ và $E \sim E'$ suy ra $D + E \sim D' + E'$.
2. Chứng minh rằng từ $D \geq 0$ và $\deg D = 0$ suy ra $D = 0$.
:::

::: exercise exr:divl-sphere-space {level=1}
Trên $\mathbb{P}^1$, hãy tìm một cơ sở của $L(D)$ và kiểm tra $l(D) = \deg D + 1$ với:

1. Ước $D = 2 \infty$;
2. Ước $D = [0] + [1]$;
3. Ước $D = 3 \infty - 2 [1]$.
:::

::: exercise exr:divl-base-points {level=1}
Cho $X$ là mặt $y^2 = x^5 - 1$. Hãy dùng @eq:divl-genus-two-dimensions để quyết định, với mỗi $n$ thỏa $0 \leq n \leq 6$, liệu $\infty$ có là một điểm cơ sở của $|n \infty|$ hay không. Chứng minh rằng không có điểm nào khác là điểm cơ sở của $|n \infty|$.
:::

::: exercise exr:divl-sphere-bundle {level=1}
Hãy dùng phủ $U_0 = \mathbb{C}$, $U_1 = \mathbb{P}^1 \setminus \{ 0 \}$ của $\mathbb{P}^1$ và $w = 1/z$.

1. Chứng minh rằng $f_0 = z (z - 1)$ và $f_1 = 1 - w$ là các phương trình địa phương của $[0] + [1]$, và rằng chúng cho hàm chuyển của $O(2)$.
2. Tìm ước của các lát cắt của $O(2)$ với $s_0 = z^2 + 1$, $s_0 = z$ và $s_0 = 1$.
:::

::: exercise exr:divl-torsion {level=2}
Cho $X$ là mặt $y^2 = x^5 - 1$ và $P_+ = (0, i)$.

1. Chứng minh rằng $\operatorname{div}(y - i) = 5 P_+ - 5 \infty$.
2. Chứng minh rằng lớp của $P_+ - \infty$ trong $\operatorname{Cl}^0(X)$ có cấp $5$.
3. Tìm ước của $x - 1$ và của $dy$.
:::

::: exercise exr:divl-degree-zero {level=2}
Cho $D$ là một ước bậc $0$ trên một mặt Riemann compact $X$.

1. Chứng minh rằng $l(D) = 1$ nếu $D$ là ước chính, và $l(D) = 0$ trong trường hợp ngược lại.
2. Cho $K$ là một ước chính tắc trên một mặt $X$ có giống $1$. Suy ra rằng $K$ là ước chính khi và chỉ khi $X$ có một vi phân chỉnh hình khác không, và khi đó vi phân này không có không điểm.
:::

::: exercise exr:divl-tensor {level=2}
Cho $D$ và $E$ là các ước trên một mặt Riemann compact.

1. Chứng minh rằng $O(D) \otimes O(E) \cong O(D + E)$, bằng các phương trình địa phương trên một phủ chung.
2. Tích các lát cắt cho ánh xạ song tuyến tính $L(D) \times L(E) \to L(D + E)$ nào? Hãy chỉ ra bằng một ví dụ trên $\mathbb{P}^1$ rằng các tích không nhất thiết sinh ra $L(D + E)$ khi $\deg D < 0$.
:::

::: exercise exr:divl-torus-functions {level=2}
Cho $X = \mathbb{C}/\Lambda$.

1. Tìm $l(n [0])$ với $0 \leq n \leq 4$ từ các cấp có thể có của cực điểm tại $[0]$, không dùng @prop:divl-torus-spaces.
2. Biểu diễn $\wp^2$ theo cơ sở $1, \wp, \wp', \wp''$ của $L(4 [0])$.
3. Cho $a \neq b$ là các điểm khác $0$ với $a + b \neq 0$. Hãy viết một hàm trong $L(3 [0])$ có các không điểm đơn hoặc một không điểm kép tại $a$, $b$ và $-(a + b)$ dưới dạng một định thức theo $\wp$ và $\wp'$.
:::

::: exercise exr:divl-degree-two {level=2}
Cho $X = \mathbb{C}/\Lambda$, và cho $D$ là một ước bậc $2$ trên $X$.

1. Chứng minh rằng $|D|$ gồm các ước $[p] + [q]$ với $p + q = S(D)$.
2. Chứng minh rằng $|D|$ không có điểm cơ sở, và rằng $\varphi_D \colon X \to \mathbb{P}^1$ có bậc $2$.
3. Tìm các điểm phân nhánh của $\varphi_D$.
:::

::: exercise exr:divl-dimension-equality {level=3}
Cho $X$ là một mặt Riemann compact, và cho $D$ là một ước bậc $d \geq 1$ với $l(D) = d + 1$. Chứng minh rằng $X$ song chỉnh hình với $\mathbb{P}^1$. Trước hết hãy hạ bậc xuống $1$.
:::

::: exercise exr:divl-trivial-bundle {level=3}
Cho $L$ là một phân thớ đường chỉnh hình trên một mặt Riemann compact $X$. Không dùng @thm:divl-meromorphic-section.

1. Chứng minh rằng $L$ tầm thường khi và chỉ khi nó có một lát cắt chỉnh hình không có không điểm.
2. Chứng minh rằng $L$ tầm thường khi và chỉ khi cả $L$ lẫn phân thớ đối ngẫu $L^{-1}$ của nó đều có lát cắt chỉnh hình khác không.
3. Chứng minh rằng mỗi đẳng cấu từ $L$ vào chính nó là phép nhân với một hằng số.
:::

::: exercise exr:divl-canonical-metric {level=3}
Trên $\mathbb{P}^1$, hãy định nghĩa một mêtric trên phân thớ chính tắc bởi $|dz|^2 = (1 + |z|^2)^2$.

1. Chứng minh rằng mêtric này mở rộng được qua $\infty$.
2. Tính trực tiếp tích phân @eq:divl-degree-curvature cho mêtric đó, và so sánh với $2g - 2$.
3. Tính $\frac{i}{2 \pi} \int_{|z| < R} \Theta$ cho mêtric $h_0$ trên $O(1)$ bằng định lý Stokes trên đĩa, không dùng tích phân @eq:divl-fs-disc.
:::

::: exercise exr:divl-quartic {level=3}
Cho $X = \mathbb{C}/\Lambda$.

1. Chứng minh rằng $1, \wp, \wp', \wp^2$ là một cơ sở của $L(4 [0])$.
2. Chứng minh rằng $\varphi = (1 : \wp : \wp' : \wp^2)$ là một phép nhúng $X$ vào $\mathbb{P}^3$, và tìm $\varphi(0)$.
3. Chứng minh rằng ảnh là giao của hai mặt bậc hai $X_0 X_3 = X_1^2$ và $X_2^2 = 4 X_1 X_3 - g_2 X_0 X_1 - g_3 X_0^2$.
:::

::: exercise exr:divl-dedekind-weber {level=4 source=dedekindweber1882}
Dedekind và Weber đã khôi phục các điểm của một mặt từ trường các hàm của nó. Cho $X$ là mặt $y^2 = h(x)$, trong đó $h$ có bậc $2g + 1$, $g \geq 1$, và có các nghiệm phân biệt, và cho $M$ là trường các hàm phân hình trên $X$. Một định giá rời rạc của $M$ là một ánh xạ $v$ từ $M \setminus \{ 0 \}$ lên $\mathbb{Z}$ với $v(fg) = v(f) + v(g)$, $v(f + g) \geq \min(v(f), v(g))$ nếu $f + g \neq 0$, và $v(c) = 0$ với các hằng số $c \neq 0$. Mỗi $\operatorname{ord}_p$ là một định giá rời rạc.

1. Cho $v$ là một định giá rời rạc với $v(x) \geq 0$. Chứng minh rằng $v(y) \geq 0$, và rằng $I = \{ f \in \mathbb{C}[x, y] : f = 0 \text{ hoặc } v(f) > 0 \}$ là tập các hàm trong $\mathbb{C}[x, y]$ triệt tiêu tại một điểm $P \in X$, $P \neq \infty$.
2. Chứng minh rằng mọi $f \in M$ với $\operatorname{ord}_P f = 0$ là một thương $q_1/q_2$ với $q_1, q_2 \in \mathbb{C}[x, y]$ và $q_1(P) \neq 0$, $q_2(P) \neq 0$. Suy ra $v = \operatorname{ord}_P$.
3. Chứng minh rằng $v(x) < 0$ kéo theo $v = \operatorname{ord}_\infty$. Vậy các điểm của $X$ tương ứng với các định giá rời rạc của $M$.
:::

::: exercise exr:divl-brill-noether {level=4 source=brillnoether1874}
Brill và Noether đã nghiên cứu các nhóm điểm di chuyển trong những họ lớn hơn dự kiến. Cho $X$ là một mặt Riemann compact, và cho $D = p_1 + \dots + p_d$ với $d \geq 1$ điểm phân biệt. Cho $\omega_1, \dots, \omega_m$ là một cơ sở của $\Omega(X)$, và cho $z_k$ là một bản đồ có tâm tại $p_k$. Viết $\omega_i = w_i \, dz_k$ gần $p_k$ và $B_{ik} = w_i(p_k)$.

1. Cho $f \in L(D)$ có hệ số $c_k$ tại $1/z_k$ gần $p_k$. Chứng minh rằng $\sum_k B_{ik} c_k = 0$ với mỗi $i$.
2. Suy ra $l(D) \leq d + 1 - \operatorname{rank} B$.
3. Cho $X$ là mặt $y^2 = x^5 - 1$ và $D = p + q$ với $p \neq q$, cả hai đều khác $\infty$. Chứng minh rằng $l(D) = 2$ nếu $x(p) = x(q)$, và $l(D) = 1$ trong trường hợp ngược lại.
:::

::: exercise exr:divl-compute {level=2 compute=true}
Hãy dùng gói `divisors`, hoặc một chương trình của riêng bạn, cho $y^2 = x^5 - 1$.

1. In ra một cơ sở của $L(n \infty)$ với $0 \leq n \leq 10$, và so sánh $l(n \infty)$ với $n + 1 - g$, trong đó $g = 2$. Với những $n$ nào thì hai số này khác nhau?
2. In ra ước của $x$, $y$ và $x - 1 + y$, và kiểm tra rằng bậc của chúng bằng $0$.
:::

::: exercise exr:divl-lean {level=2 lean=true}
Trong Mathlib, ước của một hàm $f \colon \mathbb{C} \to \mathbb{C}$ trên một tập $U$ là `MeromorphicOn.divisor f U`. Hãy chứng minh trong Lean rằng ước của một hằng số bằng $0$, và rằng một thừa số hằng $c \neq 0$ không làm thay đổi ước. Các định lý `MeromorphicOn.divisor_const` và `MeromorphicOn.divisor_const_smul` sẽ giúp ích.

```lean
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Meromorphic.Divisor

open MeromorphicOn

example (c : ℂ) (U : Set ℂ) : divisor (fun _ : ℂ => c) U = 0 := by
  sorry

example (c : ℂ) (hc : c ≠ 0) (f : ℂ → ℂ) (U : Set ℂ) :
    divisor (c • f) U = divisor f U := by
  sorry
```
:::
