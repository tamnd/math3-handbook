---
title: "Bài tập"
source: content/G16-symplectic-geometry/01-linear-algebra/exercises.md
source_hash: "90bd6684"
translator: agent
reviewed_by: ""
---

::: exercise exr:slin-coordinate-planes {level=1}
Một mặt phẳng tọa độ của $\mathbb{R}^4$ được sinh bởi các vectơ của hai trong các tọa độ $q_1, q_2, p_1, p_2$. Tìm phần bù symplectic của mỗi mặt phẳng trong sáu mặt phẳng này, và nói mặt phẳng nào là không gian con Lagrange và mặt phẳng nào là symplectic.
:::

::: exercise exr:slin-lines {level=1}
Cho $V$ là một không gian vectơ symplectic có số chiều $2n \ge 2$. Chứng tỏ rằng các đường thẳng là đẳng hướng và các siêu phẳng là đối đẳng hướng. Khi nào một đường thẳng là một không gian con Lagrange?
:::

::: exercise exr:slin-sl2 {level=1}
Chứng tỏ rằng $\operatorname{Sp}(2) = SL(2, \mathbb{R})$. Tìm một ma trận trong $SL(4, \mathbb{R})$ không thuộc $\operatorname{Sp}(4)$.
:::

::: exercise exr:slin-small-williamson {level=1}
Tìm dạng chuẩn của $Q = q^2 + 4p^2$ trên $\mathbb{R}^2$ và một ma trận $P$. So sánh diện tích của $\{ Q < 1 \}$ với $\pi r_1^2$.
:::

::: exercise exr:slin-mixed-kind {level=2}
Cho $V_j$ là mặt phẳng của $q_j$ và $p_j$ trong $\mathbb{R}^{2n}$, và cho $W = W_1 \oplus \dots \oplus W_n$ với các không gian con $W_j \subseteq V_j$. Tìm $W^\omega$, và tìm các số $k$ và $r$ của @thm:slin-adapted-basis từ các số chiều của các $W_j$. Khi nào $W$ là một không gian con Lagrange, và khi nào nó là symplectic?
:::

::: exercise exr:slin-common-complement {level=2}
Cho $L$ và $L'$ là các không gian con Lagrange của $V$, và cho $r = \dim(L \cap L')$.

1. Tìm một cơ sở symplectic với $L = \operatorname{span}(e_1, \dots, e_n)$ và $L' = \operatorname{span}(e_1, \dots, e_r, f_{r+1}, \dots, f_n)$.
2. Tìm một không gian con Lagrange $L''$ với $L \cap L'' = L' \cap L'' = 0$.
:::

::: exercise exr:slin-transversal-pairs {level=2}
Chứng tỏ rằng $\operatorname{Sp}(2n)$ tác động bắc cầu lên các cặp $(L, L')$ gồm các không gian con Lagrange của $\mathbb{R}^{2n}$ với $L \cap L' = 0$. Tìm nhóm con ổn định của cặp $(\mathbb{R}^n, i\mathbb{R}^n)$.
:::

::: exercise exr:slin-palindrome {level=2}
Cho $\chi$ là đa thức đặc trưng của $P \in \operatorname{Sp}(2n)$. Chứng tỏ rằng $\chi(\lambda) = \lambda^{2n}\chi(1/\lambda)$, nên dãy các hệ số của nó đọc xuôi hay đọc ngược đều như nhau. Với $n = 2$, viết $\chi = \lambda^4 - a\lambda^3 + b\lambda^2 - a\lambda + 1$ và tìm phương trình bậc hai của $x = \lambda + 1/\lambda$.
:::

::: exercise exr:slin-graph {level=2}
Cho $P$ là một ánh xạ tuyến tính từ một không gian vectơ symplectic $(V, \omega)$ vào chính nó. Trên $V \oplus V$ lấy dạng $\omega \oplus (-\omega)$. Chứng tỏ rằng $P$ là symplectic khi và chỉ khi đồ thị $\{ (v, Pv) \}$ của nó là một không gian con Lagrange.
:::

::: exercise exr:slin-cayley-disc {level=2}
Cho $n = 1$. Chứng tỏ rằng $\sigma \mapsto (i - \sigma)/(i + \sigma)$ là một song ánh từ nửa mặt phẳng trên lên đĩa đơn vị. Cho $U = e^{i\theta} \in U(1)$. $w$ thay đổi như thế nào nếu $J$ được thay bằng $UJU^{-1}$?
:::

::: exercise exr:slin-tamed-only {level=2}
Cho $n = 2$, $0 < c < 1$, và $Wz = (c\bar z_2, 0)$. Tìm cấu trúc $J$ ứng với $W$ trong @thm:slin-cayley. Kiểm tra trực tiếp rằng $J^2 = -1$, rằng $\omega_0$ thuần hóa $J$, và rằng $J$ không tương thích.
:::

::: exercise exr:slin-complex-line {level=2}
Một đường thẳng phức trong $\mathbb{C}^n$ là một tập $\mathbb{C}a$ với $a \ne 0$. Diện tích trên đó được đo bằng $\omega_0$.

1. Cho $E = E(\pi r_1^2, \dots, \pi r_n^2)$ với $r_1 \le \dots \le r_n$. Chứng tỏ rằng diện tích nhỏ nhất của một thiết diện $E \cap \mathbb{C}a$ là $w_L(E)$.
2. Cho $E$ là một ellipsoid bất kỳ có tâm $0$. Tìm một cấu trúc tương thích $J$ sao cho $w_L(E)$ là diện tích nhỏ nhất của một thiết diện của $E$ với một đường thẳng $J$-phức.
3. Cho $E$ là ảnh của hình cầu đơn vị qua $\operatorname{diag}(\frac13, 3, \frac13, 3)$ theo thứ tự $(q_1, p_1, q_2, p_2)$. Tìm diện tích của thiết diện với đường thẳng của $a = (1, i)$, và so sánh nó với $w_L(E)$.
:::

::: exercise exr:slin-exp {level=3}
Cho $P \in \operatorname{Sp}(2)$. Chứng tỏ rằng $P = e^X$ với $X \in \mathfrak{sp}(2)$ khi và chỉ khi $\operatorname{tr}P > -2$ hoặc $P = -I$.
:::

::: exercise exr:slin-triple {level=3}
Với các không gian con Lagrange $L_1, L_2, L_3$ của $V$, lấy dạng toàn phương $\omega(v_1, v_2) + \omega(v_2, v_3) + \omega(v_3, v_1)$ trên $L_1 \oplus L_2 \oplus L_3$. Cho $s(L_1, L_2, L_3)$ là hiệu $n_+ - n_-$ của các số trong ký số của nó (@def:form-signature).

1. Chứng tỏ rằng $s$ đổi dấu nếu hai trong các không gian con đổi chỗ cho nhau. $s$ bằng bao nhiêu nếu hai trong chúng bằng nhau?
2. Cho $L_1 \cap L_3 = 0$. Chứng tỏ rằng $s$ là hiệu $n_+ - n_-$ của dạng $\omega(x_1, x_3)$ trên $L_2$, trong đó $v_2 = x_1 + x_3$ với $x_1 \in L_1$ và $x_3 \in L_3$. Vậy $|s| \le n$.
3. Tìm $s$ cho các đường thẳng trong mặt phẳng có các góc $0$, $60$ và $120$ độ.
:::

::: exercise exr:slin-crossing {level=3}
Cho $L$ là một vòng trong $\Lambda(n)$ với $L(t) \cap i\mathbb{R}^n = 0$ trừ tại hữu hạn thời điểm $t_1, \dots, t_m$ trong $(0, 1)$. Tại các thời điểm khác, $L(t)$ là đồ thị $L_{A(t)}$ của một ma trận đối xứng. Giả sử tại mỗi $t_k$ có một trị riêng của $A(t)$ tiến đến $\pm\infty$ từ bên trái và đến $\mp\infty$ từ bên phải, và các trị riêng còn lại có giới hạn hữu hạn, như nhau từ cả hai phía. Chứng tỏ rằng $\mu(L)$ là số các $t_k$ có $+\infty$ ở bên trái trừ đi số các thời điểm như vậy có $-\infty$ ở bên trái. Kiểm tra điều này với $e^{\pi it}\mathbb{R}$.
:::

::: exercise exr:slin-compact {level=4 source=mcduffsalamon2017}
Cho $K$ là một nhóm con compact của $\operatorname{Sp}(2n)$. Chứng tỏ rằng có một $P \in \operatorname{Sp}(2n)$ với $P^{-1}KP \subseteq U(n)$.
:::

::: exercise exr:slin-random {level=2 compute=true}
1. Lấy $S = M^{\mathsf T}M$ với các ma trận ngẫu nhiên $M$ cỡ $4 \times 4$, và tính $r_1^2$ và $r_2^2$. Thay $S$ bằng $P^{\mathsf T}SP$ với $P$ symplectic ngẫu nhiên, và kiểm tra rằng các số này không đổi.
2. Tạo $10^4$ ma trận ngẫu nhiên trong $\operatorname{Sp}(4)$ dưới dạng tích của các phép trượt. Tìm hình chiếu nhỏ nhất của hình cầu đơn vị lên mặt phẳng của $q_1$ và $p_1$, và lên mặt phẳng của $q_1$ và $q_2$.
:::

::: exercise exr:slin-lean {level=2 lean=true}
Cho $A$ là một ma trận của nhóm symplectic. Chứng tỏ bằng Lean rằng ma trận chuyển vị của nó thuộc nhóm này, và rằng nhóm này chứa một nghịch đảo của $A$. `Matrix.J` của Mathlib là $J_0$ của ta, và nhóm của nó là tập các $A$ với $AJ_0A^{\mathsf T} = J_0$.

```lean
open Matrix in
example (A : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℝ)
    (hA : A ∈ symplecticGroup (Fin 2) ℝ) :
    Aᵀ ∈ symplecticGroup (Fin 2) ℝ := by
  sorry

open Matrix in
example (A : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℝ)
    (hA : A ∈ symplecticGroup (Fin 2) ℝ) :
    ∃ B ∈ symplecticGroup (Fin 2) ℝ, B * A = 1 ∧ A * B = 1 := by
  sorry
```
:::
