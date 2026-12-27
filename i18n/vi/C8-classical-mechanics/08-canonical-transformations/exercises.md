---
title: "Bài tập"
source: content/C8-classical-mechanics/08-canonical-transformations/exercises.md
source_hash: "a56dcdfc"
translator: agent
reviewed_by: ""
---

::: exercise exr:cano-quarter-turn {level=1}
Chứng tỏ rằng $(q, p) \mapsto (p, -q)$ là một ánh xạ chính tắc của $\mathbb{R}^{2n}$. Bạn được ánh xạ nào nếu áp dụng nó hai lần?
:::

::: exercise exr:cano-squares {level=1}
Tính $\{q^2, p^2\}$ với $n = 1$ từ @eq:cano-bracket-coordinates, và kiểm tra @eq:cano-square-bracket.
:::

::: exercise exr:cano-scaling {level=1}
Cho $c \ne 0$. Chứng tỏ rằng $(q, p) \mapsto (cq, p/c)$ là chính tắc. Với $a, b$ nào thì $(q, p) \mapsto (aq, bp)$ là chính tắc?
:::

::: exercise exr:cano-bracket-rules {level=2}
Chứng minh @prop:cano-bracket-rules từ @eq:cano-bracket-derivative.
:::

::: exercise exr:cano-angular {level=2}
Chứng minh @prop:cano-angular-brackets. Trước hết hãy chứng tỏ rằng $\{\mathbf{a} \cdot \mathbf{M}, \mathbf{b} \cdot \mathbf{q}\} = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{q}$ với các vectơ hằng $\mathbf{a}$ và $\mathbf{b}$.
:::

::: exercise exr:cano-linear {level=2}
Chứng minh @prop:cano-linear.
:::

::: exercise exr:cano-euler-canonical {level=2}
Chứng minh @prop:cano-euler-canonical.
:::

::: exercise exr:cano-verlet-composition {level=2}
Viết bước $S_h$ của @eq:cano-verlet thành hợp của ba ánh xạ chính tắc, và chứng minh @prop:cano-verlet-canonical.
:::

::: exercise exr:cano-log-map {level=2}
Trên $q > 0$, $0 < p < \pi$, cho $Q = \ln(\sin p/q)$ và $P = q\cot p$. Chứng tỏ rằng $(q, p) \mapsto (Q, P)$ là chính tắc và đơn ánh.
:::

::: exercise exr:cano-polar-lift {level=2}
Cho $h(x, y) = (r, \theta)$ là tọa độ cực trên mặt phẳng bỏ đi nửa đường thẳng $y = 0$, $x \le 0$. Chứng tỏ rằng nâng đối tiếp xúc cho $p_r = (xp_x + yp_y)/r$ và $p_\theta = xp_y - yp_x$. Viết $\frac12(p_x^2 + p_y^2)$ trong các tọa độ mới.
:::

::: exercise exr:cano-jacobi {level=3}
Chứng minh @thm:cano-jacobi-identity theo hai cách.

1. Áp dụng @eq:cano-bracket-fields cho một hàm $h$.
2. Làm việc trong các tọa độ chính tắc, không dùng @eq:cano-bracket-fields. Chứng tỏ rằng mỗi số hạng của tổng chứa đúng một đạo hàm cấp hai. Sau đó chứng tỏ rằng không còn lại đạo hàm cấp hai nào của $f$, và dùng tính đối xứng của tổng.
:::

::: exercise exr:cano-characterization {level=3}
Chứng minh @thm:cano-characterization. Ở bước đi từ các móc đến các dạng, dùng @prop:cano-fields.
:::

::: exercise exr:cano-darboux-planar {level=3}
Chứng minh @prop:cano-darboux-planar. Chỉ ra bằng một ví dụ rằng $dX \wedge dY = \sigma$ có thể không cho một bản đồ nếu $f$ có một không điểm.
:::

::: exercise exr:cano-kepler-algebra {level=3}
Chứng minh @prop:cano-kepler-algebra. Viết $m\mathbf{A} = \mathbf{W} - mk\,\mathbf{u}$ với $\mathbf{W} = \lvert\mathbf{p}\rvert^2\mathbf{q} - (\mathbf{q} \cdot \mathbf{p})\mathbf{p}$ và $\mathbf{u} = \mathbf{q}/\lvert\mathbf{q}\rvert$. Với khẳng định cuối, dùng các ma trận
$$ R(\mathbf{a}, \mathbf{b}) = \begin{pmatrix} \hat{\mathbf{a}} & \mathbf{b} \\ -\mathbf{b}^{\mathsf T} & 0 \end{pmatrix} , \qquad \hat{\mathbf{a}}\mathbf{x} = \mathbf{a} \times \mathbf{x} . $$
:::

::: exercise exr:cano-moser {level=4 source=moser1965}
Moser nối hai dạng bằng một đường và đi dọc theo đường đó.

1. Cho $M$ là một đa tạp compact liên thông định hướng không có biên với số chiều $n \ge 1$, và cho $\mu_0$, $\mu_1$ là các dạng thể tích dương với $\int_M\mu_0 = \int_M\mu_1$. Đặt $\mu_t = \mu_0 + t(\mu_1 - \mu_0)$. Chứng tỏ rằng có một dạng $\alpha$ và các trường $Z_t$ với $\mu_1 - \mu_0 = d\alpha$ và $i_{Z_t}\mu_t = -\alpha$.
2. Cho $\psi_t$ là các ánh xạ với $\frac{d}{dt}\psi_t = Z_t \circ \psi_t$ và $\psi_0 = \mathrm{id}$. Chứng tỏ rằng $\psi_1$ là một vi phôi của $M$ với $\psi_1^*\mu_1 = \mu_0$.
3. Thay đổi lập luận để nó chứng minh @thm:cano-darboux.
:::

::: exercise exr:cano-modified-hamiltonian {level=4 source=hairer2006}
Cho $S_h$ là một bước của Störmer-Verlet với $T = \frac12p^2$ và một hàm trơn $U(q)$ trên $\mathbb{R}$. Với các hàm $G$, đặt $\mathsf{A}G = \{G, T\}$ và $\mathsf{B}G = \{G, U\}$.

1. Chứng tỏ rằng chuỗi Taylor của $G \circ S_h$ theo $h$ là tích hình thức $e^{\frac h2\mathsf{B}}e^{h\mathsf{A}}e^{\frac h2\mathsf{B}}G$.
2. Tìm $H_2$ sao cho $\tilde{H}_h = H + h^2H_2$ thỏa mãn $\tilde{H}_h \circ S_h - \tilde{H}_h = O(h^5)$ trên các tập compact. Kiểm tra @eq:cano-modified-verlet.
3. Giả sử các điểm $S_h^k(z_0)$ ở lại trong một tập compact với $kh \le t$. Chứng tỏ rằng $\lvert H(S_h^kz_0) - H(z_0) \rvert \le C(h^2 + th^4)$ với $C$ không phụ thuộc $h \le 1$, $k$ và $t$.
4. Với con lắc có trạng thái đầu $(1, 0)$, tìm sai số năng lượng lớn nhất đến bậc $h^2$. So sánh nó với @ex:cano-pendulum-energy.
:::

::: exercise exr:cano-compute {level=2 compute=true}
Chạy bốn phương pháp của @ex:cano-pendulum-energy với $h = 0.1$ và $h = 0.2$, và lập bảng các sai số năng lượng lớn nhất cho đến $t = 10$, $10^3$ và $10^4$. Những sai số nào tăng theo $t$? Mỗi sai số thay đổi bao nhiêu lần khi $h$ giảm một nửa?
:::

::: exercise exr:cano-lean {level=2 lean=true}
Chứng minh $J^2 = -I$ và $J^{\mathsf T} = -J$ trong Lean. Ma trận `Matrix.J` của Mathlib là $-J$ trong ký hiệu của chúng ta, và hai điều này không phụ thuộc vào dấu đó.

```lean
open Matrix in
example : Matrix.J (Fin 2) ℝ * Matrix.J (Fin 2) ℝ = -1 := by
  sorry

open Matrix in
example : (Matrix.J (Fin 2) ℝ)ᵀ = -Matrix.J (Fin 2) ℝ := by
  sorry
```
:::

::: lean exr:cano-lean
:::
