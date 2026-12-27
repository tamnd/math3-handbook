---
title: "Móc Poisson trên một đa tạp"
source: content/G16-symplectic-geometry/03-hamiltonian-flows/05-hflw-bracket.md
source_hash: "12dd27b1"
translator: agent
reviewed_by: ""
---

Móc $\{f, g\} = \omega(X_f, X_g)$ là một hàm trên $M$ với hai hàm trơn $f$ và $g$ bất kỳ. Nó đo xem $f$ thay đổi như thế nào dọc theo dòng của $g$, vì $\{f, g\} = df(X_g) = X_g f$. Bây giờ $(M, \omega)$ là một đa tạp symplectic bất kỳ, và các hàm không cần có giá compact.

::: proposition prop:hflw-bracket-rules (Các quy tắc cho móc) {lean="none: Mathlib has no symplectic manifolds and no Poisson bracket of functions"}
Với các hàm trơn $f, g, k$ trên $M$ và một vi phôi symplectic $\psi$ của $M$:

1. móc là song tuyến tính trên $\mathbb{R}$ và $\{g, f\} = -\{f, g\}$;
2. $\{fg, k\} = f\{g, k\} + \{f, k\}g$ (quy tắc Leibniz);
3. $\{f, \{g, k\}\} + \{g, \{k, f\}\} + \{k, \{f, g\}\} = 0$ (đồng nhất thức Jacobi);
4. $[X_f, X_g] = -X_{\{f, g\}}$;
5. $\{f \circ \psi, g \circ \psi\} = \{f, g\} \circ \psi$;
6. trong một bản đồ Darboux $\{f, g\} = \sum_i \bigl( \frac{\partial f}{\partial q_i}\frac{\partial g}{\partial p_i} - \frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q_i} \bigr)$.
:::

::: proof
Quy tắc 1 đúng vì $\omega$ song tuyến tính và phản đối xứng, và quy tắc 2 đúng vì $X_k$ là một phép lấy đạo hàm. Quy tắc 4 là @prop:hflw-commutator với $\omega(X_g, X_f) = -\{f, g\}$. Trong một bản đồ Darboux, $X_g$ có các thành phần $\partial g/\partial p_i$ và $-\partial g/\partial q_i$, và điều này cho quy tắc 6. Với quy tắc 5, cho $v$ là một vectơ tiếp xúc của $M$. Vì $\psi$ giữ nguyên $\omega$, ta có $\omega(d\psi X_{f \circ \psi}, d\psi v) = \omega(X_{f \circ \psi}, v) = df(d\psi v)$. Vậy $\psi$ đưa $X_{f \circ \psi}$ đến $X_f$, và theo cùng cách đưa $X_{g \circ \psi}$ đến $X_g$. Với quy tắc 3, ta áp dụng hai vế của quy tắc 4 cho $k$. Ở vế trái
$$ [X_f, X_g]k = X_f\{k, g\} - X_g\{k, f\} = \{\{k, g\}, f\} - \{\{k, f\}, g\} . $$
Ở vế phải $-X_{\{f, g\}}k = -\{k, \{f, g\}\}$. Theo quy tắc 1, hiệu của hai vế là tổng trong quy tắc 3.
:::

Theo @thm:darb-darboux, mỗi điểm có một bản đồ Darboux. Vậy ta cũng có thể đọc ra các quy tắc 2 và 3 từ phép tính của C8 trên $\mathbb{R}^{2n}$. Chứng minh ở trên không dùng tọa độ nào. Nó cho thấy đồng nhất thức Jacobi chính là phát biểu về móc của các trường, nhìn trên các hàm.

## Khi nào các dòng giao hoán

::: proposition prop:hflw-commuting (Hàm không đổi và dòng giao hoán) {lean="none: Mathlib has no symplectic manifolds and no commuting theorem for flows on manifolds"}
Cho $f$ và $g$ là các hàm trơn trên $M$.

1. $f$ không đổi dọc theo mỗi nghiệm của dòng của $g$ khi và chỉ khi $\{f, g\} = 0$.
2. Cho $X_f$ và $X_g$ là đầy đủ. Khi đó $\varphi_f^s \circ \varphi_g^t = \varphi_g^t \circ \varphi_f^s$ với mọi $s, t \in \mathbb{R}$ khi và chỉ khi $\{f, g\}$ là hằng địa phương.
:::

::: proof
Đạo hàm của $f$ dọc theo một nghiệm của dòng của $g$ là $\{f, g\}$, và tại mỗi điểm có một nghiệm bắt đầu. Đây là phần 1. Theo @thm:vff-commuting-flows, các dòng giao hoán khi và chỉ khi $[X_f, X_g] = 0$. Theo quy tắc 4, điều này nói rằng $X_{\{f, g\}} = 0$, tức là $d\{f, g\} = 0$.
:::

Hai điều kiện này khác nhau. Nếu $\{f, g\}$ là một hằng số $c \ne 0$, thì các dòng giao hoán, nhưng $f$ tăng dọc theo dòng của $g$ với tốc độ $c$.

::: example ex:hflw-translations (Hai phép tịnh tiến của mặt phẳng)
Với $a \in \mathbb{R}^{2n}$ cho $\ell_a(z) = \omega_0(a, z)$. Khi đó $\omega_0(a, \cdot) = d\ell_a$, nên dòng của $\ell_a$ là phép tịnh tiến $z \mapsto z + ta$. Với hai vectơ
$$ \{\ell_a, \ell_b\} = \omega_0(a, b) . $$ {#eq:hflw-linear-bracket}
Các phép tịnh tiến giao hoán, và móc là một hằng số. Nó chỉ bằng $0$ khi $\omega_0(a, b) = 0$. Với $n = 1$ hằng số này là diện tích có hướng của hình bình hành dựng trên $a$ và $b$.

Các ánh xạ đã quên diện tích này, nhưng một không gian lớn hơn giữ lại nó. Trên $\mathbb{R}^{2n} \times \mathbb{R}$ cho $T_a(z, s) = \bigl( z + a, s + \frac12\omega_0(a, z) \bigr)$. Một phép tính cho
$$ T_aT_b(z, s) = \bigl( z + a + b,\; s + \tfrac12\omega_0(a, z) + \tfrac12\omega_0(b, z) + \tfrac12\omega_0(a, b) \bigr) . $$
Vậy $T_aT_bT_a^{-1}T_b^{-1}$ là phép dời $s$ đi $\omega_0(a, b)$. Các phép nâng này không giao hoán, và hoán tử chính là móc. Mục 5.7 ở Chương 5 dùng chúng cho một nhóm tác động thay cho các phép tịnh tiến.
:::

## Các đa tạp đóng

::: proposition prop:hflw-bracket-integral (Tích phân của một móc) {lean="none: Mathlib has no integration of differential forms on manifolds"}
Cho $M$ là một đa tạp symplectic đóng có số chiều $2n$. Khi đó
$$ \int_M \{f, g\}\,\omega^n = 0 $$ {#eq:hflw-bracket-integral}
với mọi hàm trơn $f$ và $g$. Nếu $\{f, g\}$ là hằng địa phương, thì nó bằng $0$.
:::

::: proof
Dòng của $X_g$ giữ nguyên $\omega^n$. Vậy theo quy tắc tích và công thức Cartan
$$ \{f, g\}\,\omega^n = L_{X_g}(f\omega^n) = d\bigl( i_{X_g}(f\omega^n) \bigr) . $$
Tích phân của một dạng khớp trên một đa tạp đóng có định hướng là $0$ (@prop:stk-exact-zero). Điều tương tự đúng cho mỗi thành phần của $M$, và $\omega^n$ có tích phân dương trên mỗi thành phần. Vậy một móc hằng địa phương bằng $0$.
:::

Vậy trên một đa tạp đóng không có hai hàm nào thỏa mãn $\{f, g\} = 1$, dù mỗi bản đồ Darboux có các hàm $q_1$ và $p_1$ với móc này. Trên một đa tạp đóng, hai dòng của các hàm $f$ và $g$ giao hoán khi và chỉ khi $f$ không đổi dọc theo dòng của $g$. Trên mặt xuyến, các trường hằng $\partial_x$ và $\partial_y$ giao hoán và $\omega(\partial_x, \partial_y) = 1$. Chúng không là Hamilton, nên không có mâu thuẫn nào.

Mệnh đề cũng cho một cách chọn tốt của hằng số trong $H$. Cho $M$ đóng và liên thông, và cho $C^\infty_0(M)$ là không gian các hàm trơn với $\int_M f\,\omega^n = 0$. Theo @eq:hflw-bracket-integral, nó đóng đối với móc, nên nó là một [[lie-algebra|đại số Lie]]. Mỗi hàm là tổng của một hằng số và một hàm trong không gian này, theo đúng một cách. Vậy ánh xạ
$$ C^\infty_0(M) \to \{ \text{các trường Hamilton} \} , \qquad f \mapsto -X_f , $$ {#eq:hflw-normalized}
là đơn ánh và toàn ánh. Theo quy tắc 4, nó là một đẳng cấu của các đại số Lie: $[-X_f, -X_g] = -X_{\{f, g\}}$. Dấu trong ánh xạ đến từ quy ước của ta, và không thể bỏ nó đi. Theo nghĩa này $C^\infty_0(M)$ là đại số Lie của nhóm $\operatorname{Ham}(M)$. Ở đây đó là một điều dẫn đường chứ không phải một định nghĩa, vì nhóm này không phải là một đa tạp có số chiều hữu hạn.

::: check chk:hflw-bracket
1. Tính $\{\frac12|z|^2, q\}$ và $\{\frac12|z|^2, p\}$ trên $\mathbb{R}^2$, và mô tả các dòng.
2. Cho $\{f, g\} = 0$ và $\{f, k\} = 0$. Chứng tỏ rằng $\{f, \{g, k\}\} = 0$.
3. Hàm nào trong $C^\infty_0(S^2)$ có cùng trường với $h^2$, với độ cao $h$?
:::
