---
title: "Bài tập"
source: content/C8-classical-mechanics/06-rigid-bodies/exercises.md
source_hash: "f95b33c6"
translator: agent
reviewed_by: ""
---

::: exercise exr:rigb-rod {level=1}
Một thanh mỏng có khối lượng $m$ và độ dài $l$ nằm dọc theo $\mathbf{e}_3$ và có mật độ không đổi. Hãy tính các mômen quán tính chính của nó đối với một đầu bằng một tích phân. So sánh chúng với các mômen đối với tâm và với @prop:rigb-parallel-axis.
:::

::: exercise exr:rigb-cube {level=1}
Hãy tính tensor quán tính của một hình lập phương cạnh $a$ và khối lượng $m$ đối với một đỉnh, với các trục dọc theo các cạnh. Chứng tỏ rằng đường chéo của hình lập phương là một trục chính, và tìm ba mômen quán tính chính.
:::

::: exercise exr:rigb-disk {level=1}
Một đĩa mỏng có khối lượng $m$ và bán kính $r$ nằm trong mặt phẳng $b_3 = 0$. Hãy tìm các mômen quán tính chính của nó đối với tâm. Sau đó tìm các mômen đối với một điểm của vành, với trục vuông góc với đĩa, với tiếp tuyến, và với đường kính qua điểm đó.
:::

::: exercise exr:rigb-wobble {level=1}
Bạn ném một đĩa phẳng sao cho nó quay quanh trục của nó với tốc độ $\Omega_3$, với một sai số nhỏ. Khi đó trục của nó lắc quanh $\mathbf{M}_s$. Dùng @prop:rigb-triangle và @ex:rigb-symmetric để so sánh tốc độ lắc với $\Omega_3$.
:::

::: exercise exr:rigb-konig {level=2}
Một vật không có điểm cố định có các vị trí $\mathbf{x}_i = \mathbf{y} + R\mathbf{b}_i$, trong đó $\mathbf{y}$ là khối tâm và $\sum_i m_i\mathbf{b}_i = \mathbf{0}$. Chứng tỏ rằng trong trọng trường $-g\,\mathbf{e}_3$
$$ L = \tfrac12m\lvert\mathbf{y}'\rvert^2 - mg\,y_3 + \tfrac12\,\mathbb{I}\boldsymbol{\Omega} \cdot \boldsymbol{\Omega} . $$
Vì sao cuốn sách được ném quay như thể không có trọng lực?
:::

::: exercise exr:rigb-angular-velocity {level=2}
Chứng minh @prop:rigb-angular-velocity. Cũng chứng minh rằng một nghiệm của $R' = R\hat{\boldsymbol{\Omega}}(t)$ với $\boldsymbol{\Omega}(t)$ liên tục và $R(0) \in SO(3)$ ở lại trong $SO(3)$.
:::

::: exercise exr:rigb-triangle {level=2}
Chứng minh @prop:rigb-triangle. Sau đó chứng tỏ rằng mỗi bộ ba số dương thỏa mãn ba bất đẳng thức là bộ ba mômen quán tính chính của một vật rắn nào đó.
:::

::: exercise exr:rigb-integrals {level=2}
Chứng minh @prop:rigb-integrals.
:::

::: exercise exr:rigb-stationary {level=2}
Chứng minh @prop:rigb-stationary, với các mômen quán tính chính $I_1, I_2, I_3 > 0$ bất kỳ.
:::

::: exercise exr:rigb-precession {level=2}
Cho $I_1 = I_2$, $\mathbf{M}_s \ne \mathbf{0}$, $\mathbf{m} = \mathbf{M}_s/\lvert\mathbf{M}_s\rvert$ và $\kappa = \frac{I_3 - I_1}{I_1}\Omega_3$. Chứng tỏ rằng vật tự do chuyển động theo
$$ R(t) = R\Bigl(\mathbf{m}, \frac{\lvert\mathbf{M}\rvert}{I_1}t\Bigr)\,R(0)\,R(\mathbf{e}_3, -\kappa t) . $$
Hãy tìm góc của mặt nón của trục $R(t)\mathbf{e}_3$. Khi nào trục đứng yên?
:::

::: exercise exr:rigb-flip-time {level=2 compute=true}
Viết một chương trình cho @alg:rigb-euler với $I = (1, 2, 3)$ và xuất phát tại $\boldsymbol{\Omega}(0) = (10^{-3}, 1, 0)$. Hãy tìm ba thời điểm $t > 0$ đầu tiên mà $\Omega_2$ quay lại, và so sánh chúng với @eq:rigb-flip-time. Sau đó nhân đôi $\boldsymbol{\Omega}(0)$. Điều gì xảy ra với các thời điểm, và vì sao?
:::

::: exercise exr:rigb-lean {level=2 lean=true}
Trong Mathlib một phép quay là một ma trận trong `Matrix.specialOrthogonalGroup`. Chứng minh ba kết quả dưới đây. Kết quả cuối cùng là bước trong chứng minh của @prop:rigb-angular-velocity mà ở đó $A$ thay cho $R'$. Các kết quả có ích là `Matrix.mem_orthogonalGroup_iff'` và `Matrix.mem_specialOrthogonalGroup_iff`.

```lean
example (R : Matrix (Fin 3) (Fin 3) ℝ) (h : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ) :
    R.transpose * R = 1 := by
  sorry

example (R : Matrix (Fin 3) (Fin 3) ℝ)
    (h : R ∈ Matrix.specialOrthogonalGroup (Fin 3) ℝ) : R.det = 1 := by
  sorry

example (R A : Matrix (Fin 3) (Fin 3) ℝ)
    (h : A.transpose * R + R.transpose * A = 0) :
    (R.transpose * A).transpose = -(R.transpose * A) := by
  sorry
```
:::

::: lean exr:rigb-lean
:::

::: exercise exr:rigb-torque {level=3}
Cho các lực $\mathbf{F}_i$ tác dụng lên một vật rắn với một điểm cố định và các ràng buộc lý tưởng. Chứng minh @eq:rigb-torque từ @thm:lagm-dalembert. Suy ra lại các phương trình Euler của vật tự do từ kết quả này.
:::

::: exercise exr:rigb-lagrange-so3 {level=3}
Suy ra các phương trình Euler từ các phương trình Lagrange trên $SO(3)$, không dùng định lý Noether.

1. Cho $q(s, t)$ là một họ trơn các đường cong trong một bản đồ và $V = \partial q/\partial s$ tại $s = 0$. Chứng tỏ rằng $q(0, t)$ là nghiệm của các phương trình Lagrange khi và chỉ khi $\frac{d}{dt}\bigl(\frac{\partial L}{\partial v}V\bigr) = \frac{\partial L}{\partial s}$ tại $s = 0$ với mọi họ có đường cong này.
2. Với một họ $R(s, t)$ đặt $\hat{\boldsymbol{\Omega}} = R^{\mathsf T}\partial_tR$ và $\hat{\boldsymbol{\eta}} = R^{\mathsf T}\partial_sR$. Chứng tỏ rằng $\partial_s\boldsymbol{\Omega} = \partial_t\boldsymbol{\eta} + \boldsymbol{\Omega} \times \boldsymbol{\eta}$.
3. Kết luận với $L = \frac12\mathbb{I}\boldsymbol{\Omega} \cdot \boldsymbol{\Omega}$.
:::

::: exercise exr:rigb-stability {level=3}
Chứng minh nhiều hơn những gì @thm:rigb-stability nói về trục thứ ba.

1. Cho $I_1 \le I_2 < I_3$. Chứng tỏ rằng $\Omega_1^2 + \Omega_2^2 \le C(\Omega_1(0)^2 + \Omega_2(0)^2)$ với mọi $t$, với một hằng số $C$ chỉ phụ thuộc vào các mômen. Trục thứ ba có ổn định không?
2. Chứng tỏ rằng góc giữa $R(t)\mathbf{e}_3$ và $\mathbf{M}_s$ vẫn nhỏ nếu nó nhỏ tại $t = 0$.
3. Những phép quay dừng nào là ổn định nếu $I_1 < I_2 = I_3$?
:::

::: exercise exr:rigb-sleeping-top {level=3}
Chứng minh tính không ổn định trong @prop:rigb-sleeping-top. Cho $p^2 < 4I_1mgl$ với $p = I_3\Omega_3$. Xuất phát với $\theta$ đứng yên tại một $\theta(0) > 0$ nhỏ có $M_3 = M_z = p$, và chứng tỏ rằng $\theta$ tăng đến một độ lớn không phụ thuộc vào $\theta(0)$.
:::

::: exercise exr:rigb-poinsot-cones {level=4 source=poinsot1834}
Khai triển chuyển động tự do từ bức tranh của Poinsot. Cho $\delta$ là khoảng cách từ $\Pi$ đến $\mathbf{0}$.

1. Chứng tỏ rằng mặt phẳng tiếp xúc của $\mathcal{E}$ tại $\mathbf{w}$ có khoảng cách $1/\lvert\mathbb{I}\mathbf{w}\rvert$ đến $\mathbf{0}$. Chứng tỏ rằng đường polhode nằm trên mặt nón $\sum_i I_i(1 - \delta^2I_i)w_i^2 = 0$.
2. Chứng tỏ rằng mặt nón này lăn không trượt trên một mặt nón thứ hai, cố định trong không gian.
3. Với $I = (1, 2, 3)$ và điểm xuất phát $\boldsymbol{\Omega}(0) = (1, 1, 1)$ hãy tìm hình vành khăn trong $\Pi$ chứa đường herpolhode.
:::

::: exercise exr:rigb-kovalevskaya {level=4 source=kowalevski1889}
Con quay của Kovalevskaya có $I_1 = I_2 = 2I_3$ đối với điểm cố định, và khối tâm của nó nằm trong mặt phẳng của hai mômen bằng nhau: $\mathbf{c} = l\mathbf{e}_1$. Đặt $\mu = mgl/I_3$.

1. Viết @eq:rigb-heavy cho $z = \Omega_1 + i\Omega_2$, $\zeta = \gamma_1 + i\gamma_2$, $\Omega_3$ và $\gamma_3$.
2. Chứng tỏ rằng $\lvert z^2 - \mu\zeta\rvert^2 = (\Omega_1^2 - \Omega_2^2 - \mu\gamma_1)^2 + (2\Omega_1\Omega_2 - \mu\gamma_2)^2$ không đổi.
3. Kiểm tra điều này bằng một phép tính với $I = (2, 2, 1)$ và $\mu = 1$, rồi với $I = (2, 2, 1.1)$ với cùng $mgl = 1$ và cùng hàm đó.
:::
