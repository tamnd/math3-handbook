---
title: "Đổi tọa độ trong không gian pha"
source: content/C8-classical-mechanics/08-canonical-transformations/01-cano-opening.md
source_hash: "28cd0c67"
translator: agent
reviewed_by: ""
---

Cho $q = (q^1, \dots, q^n)$ và $p = (p_1, \dots, p_n)$ là các tọa độ tự nhiên của $T^*Q$. Dạng chính tắc là $\omega = \sum_i dq^i \wedge dp_i$ (@thm:dfm-symplectic-canonical). Trường $X_H$ của một hàm $H$ được định nghĩa bởi $i_{X_H}\omega = dH$, và các đường cong tích phân của nó là các nghiệm của các phương trình Hamilton @eq:dfm-hamilton-equations. Vậy các phương trình chỉ phụ thuộc vào tọa độ thông qua $\omega$. Một ánh xạ giữ nguyên $\omega$ thì phải giữ nguyên dạng của chúng.

## Các ánh xạ giữ nguyên dạng

::: definition def:cano-canonical-transformation (Phép biến đổi chính tắc) {lean="none: math3-lean có định nghĩa này cho các đa tạp symplectic là tập mở của không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $(N, \omega)$ và $(\bar{N}, \bar\omega)$ là các đa tạp symplectic (@def:dfm-symplectic-form) có cùng số chiều $2n$. Một ánh xạ trơn $\Phi \colon N \to \bar{N}$ là một **phép biến đổi chính tắc**, hay một ánh xạ chính tắc, nếu
$$ \Phi^*\bar\omega = \omega . $$ {#eq:cano-canonical}
:::

Đây là nghĩa của từ này trong chương. Một số sách cũng cho phép $\Phi^*\bar\omega = c\,\omega$ với một hằng số $c \ne 0$, và một số cho phép $\Phi$ phụ thuộc $t$. Chương 9 xét các ánh xạ phụ thuộc thời gian.

Một ánh xạ chính tắc là một [[local-diffeomorphism|vi phôi địa phương]]. Thật vậy, nếu $d\Phi_z(v) = 0$, thì $\omega_z(v, w) = \bar\omega(d\Phi_z v, d\Phi_z w) = 0$ với mọi $w$, và do đó $v = 0$. Nhưng nó không nhất thiết đơn ánh, như @ex:cano-polar sẽ cho thấy. Hợp của các ánh xạ chính tắc là chính tắc, và nghịch đảo của một vi phôi chính tắc cũng vậy, vì $(\Psi \circ \Phi)^* = \Phi^*\Psi^*$.

::: definition def:cano-canonical-coordinates (Tọa độ chính tắc) {lean="none: math3-lean có định nghĩa này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Các **tọa độ chính tắc** trên một tập mở $U$ của một đa tạp symplectic có số chiều $2n$ là một bản đồ $(q^1, \dots, q^n, p_1, \dots, p_n)$ trên $U$ với $\omega = \sum_i dq^i \wedge dp_i$ trên $U$.
:::

Nói cách khác, bản đồ này là một ánh xạ chính tắc tới $\mathbb{R}^{2n}$ với dạng chuẩn của nó. Các tọa độ tự nhiên của $T^*Q$ là các tọa độ chính tắc, với mỗi bản đồ của $Q$. Còn nhiều tọa độ chính tắc khác.

::: example ex:cano-shears (Cú đẩy và phép trôi)
Cho $U$ là một hàm trơn trên một tập mở $W \subseteq \mathbb{R}^n$, cho $T$ là một hàm trơn trên $\mathbb{R}^n$, và cho $a \in \mathbb{R}$. Cú đẩy $K_a$ trên $W \times \mathbb{R}^n$ và phép trôi $L_a$ trên $\mathbb{R}^n \times \mathbb{R}^n$ là
$$ K_a(q, p) = \bigl( q, \; p - a\nabla U(q) \bigr) , \qquad L_a(q, p) = \bigl( q + a\nabla T(p), \; p \bigr) . $$ {#eq:cano-shears}
Cả hai đều chính tắc. Với cú đẩy,
$$ \sum_i dq^i \wedge d\Bigl( p_i - a\frac{\partial U}{\partial q^i} \Bigr) = \omega - a\sum_{i, j} \frac{\partial^2U}{\partial q^i\,\partial q^j}\,dq^i \wedge dq^j = \omega , $$
vì các đạo hàm cấp hai đối xứng theo $i$ và $j$ còn tích ngoài thì phản đối xứng. Phép trôi cũng tương tự. Một cú đẩy thay đổi mọi động lượng một lượng chỉ phụ thuộc vào vị trí, và nó có thể khác một ánh xạ tuyến tính bao nhiêu tùy ý.
:::

## Các ánh xạ tuyến tính

Với các ánh xạ tuyến tính, điều kiện này trở thành một điều kiện trên một ma trận. Viết $z = (q, p)$ cho một cột có độ dài $2n$, và đặt
$$ J = \begin{pmatrix} 0 & I \\ -I & 0 \end{pmatrix} , \qquad J^{\mathsf T} = J^{-1} = -J . $$ {#eq:cano-j}
Khi đó $\omega(u, w) = u^{\mathsf T}Jw$ và $X_H = J\nabla H$, như trong @def:lyap-hamiltonian.

::: proposition prop:cano-linear (Các ánh xạ chính tắc tuyến tính)
Với một ma trận thực cỡ $2n \times 2n$, gọi là $P$, các điều sau tương đương:

1. ánh xạ $z \mapsto Pz$ của $\mathbb{R}^{2n}$ là chính tắc;
2. $P^{\mathsf T}JP = J$;
3. $PJP^{\mathsf T} = J$.

Trong trường hợp này $P^{-1} = -JP^{\mathsf T}J$ và $\det P = 1$. Với $n = 1$, điều kiện $\det P = 1$ cũng là đủ.
:::

::: lean prop:cano-linear
:::

Bạn chứng minh điều này trong @exr:cano-linear. Với $n \ge 2$, định thức không quyết định được: $\operatorname{diag}(2, \frac12, 1, 1)$ theo thứ tự $(q^1, q^2, p_1, p_2)$ có định thức $1$, nhưng nó đổi $dq^1 \wedge dp_1$ thành $2\,dq^1 \wedge dp_1$. Trong Mathlib của Lean, ma trận `Matrix.J` là $-J$. Các điều kiện 2 và 3 cho $-J$ và cho $J$ là như nhau.

@fig:cano-linear cho thấy ba ánh xạ chính tắc tuyến tính của mặt phẳng.

::: figure fig:cano-linear {fig=c8-cano-linear width=1.0}
Hình vuông đơn vị (nét đứt) và ảnh của nó qua ba ánh xạ chính tắc tuyến tính của mặt phẳng. (a) Phép trượt $(q + \frac35p, p)$, là một phép trôi. (b) Phép quay một góc $35$ độ. (c) Phép ép $(\frac32q, \frac23p)$. Mỗi ảnh có diện tích $1$.
:::

## Các trường đi theo

::: proposition prop:cano-fields (Ánh xạ chính tắc và trường Hamilton) {lean="none: math3-lean chứng minh điều này cho các đa tạp symplectic là tập mở của không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $\Phi \colon N \to \bar{N}$ là một ánh xạ trơn giữa các đa tạp symplectic có cùng số chiều. Khi đó $\Phi$ là chính tắc khi và chỉ khi với mọi hàm trơn $H$ trên $\bar{N}$, trường $X_{H \circ \Phi}$ trên $N$ liên hệ $\Phi$ với $X_H$:
$$ d\Phi_z\bigl( X_{H \circ \Phi}(z) \bigr) = X_H(\Phi(z)) , \qquad z \in N . $$ {#eq:cano-fields}
:::

::: proof
Với mọi $z \in N$ và $w \in T_zN$, quy tắc dây chuyền cho
$$ \omega\bigl( X_{H \circ \Phi}, w \bigr) = d(H \circ \Phi)(w) = dH(d\Phi\,w) = \bar\omega\bigl( X_H, d\Phi\,w \bigr) . $$ {#eq:cano-fields-proof}
Cho $\Phi$ là chính tắc. Vế trái là $\bar\omega(d\Phi X_{H \circ \Phi}, d\Phi\,w)$. Vì $d\Phi_z$ là một đẳng cấu, $d\Phi\,w$ nhận mọi giá trị, và $\bar\omega$ không suy biến. Vậy @eq:cano-fields đúng.

Bây giờ cho @eq:cano-fields đúng với mọi $H$. Mỗi đối vectơ tại $\Phi(z)$ là một $dH$ nào đó, nên mỗi vectơ tiếp xúc tại $\Phi(z)$ là một $X_H(\Phi(z))$ nào đó. Do đó $d\Phi_z$ là toàn ánh, và nó là một đẳng cấu, vì các số chiều bằng nhau. Theo @eq:cano-fields, khi đó các vectơ $X_{H \circ \Phi}(z)$ lấp đầy $T_zN$. Cùng với @eq:cano-fields, @eq:cano-fields-proof trở thành $\omega(v, w) = \bar\omega(d\Phi\,v, d\Phi\,w)$ với $v = X_{H \circ \Phi}(z)$. Đây là mọi $v$, nên $\Phi^*\bar\omega = \omega$.
:::

Theo @prop:vff-related-flows, một ánh xạ chính tắc $\Phi$ mang mỗi nghiệm ứng với $H \circ \Phi$ tới một nghiệm ứng với $H$. Trong thực hành: hãy viết hàm cũ $H$ theo các tọa độ chính tắc mới, và các phương trình Hamilton đúng trong chúng.

::: pitfall pit:cano-one-hamiltonian (Một hàm Hamilton là chưa đủ)
Cho $H = \frac12(q^2 + p^2)$. Ánh xạ $\Phi(z) = 2z$ giao hoán với các phép quay, nên nó mang các nghiệm ứng với $H$ tới các nghiệm ứng với $H$. Nhưng $\Phi^*\omega = 4\omega$, và $\Phi$ không chính tắc. Một ánh xạ chính tắc phải giữ nguyên dạng của các phương trình với mọi $H$.
:::

## Tọa độ cực cho dao động tử

::: example ex:cano-polar (Góc và diện tích)
Trên $\mathbb{R} \times (0, \infty)$ với các tọa độ $(\varphi, I)$ và dạng $d\varphi \wedge dI$, đặt
$$ \Phi(\varphi, I) = (q, p) = \bigl( \sqrt{2I}\sin\varphi, \; \sqrt{2I}\cos\varphi \bigr) . $$ {#eq:cano-polar}
Khi đó
$$ dq \wedge dp = \Bigl( \sqrt{2I}\cos\varphi \cdot \frac{\cos\varphi}{\sqrt{2I}} + \frac{\sin\varphi}{\sqrt{2I}} \cdot \sqrt{2I}\sin\varphi \Bigr) d\varphi \wedge dI = d\varphi \wedge dI . $$
Vậy $\Phi$ là chính tắc, với $\varphi$ ở chỗ của vị trí và $I$ ở chỗ của động lượng. Hàm $H = \frac12(q^2 + p^2)$ trở thành $H \circ \Phi = I$, và các phương trình là $\varphi' = 1$, $I' = 0$. Chuyển động là $q = \sqrt{2I}\sin(t + \varphi_0)$, $p = \sqrt{2I}\cos(t + \varphi_0)$.

Có bốn nhận xét về ví dụ này.

- Góc $\varphi$ được đo từ trục $p$ theo hướng của chuyển động, tức là theo chiều kim đồng hồ. Với góc $\theta$ ngược chiều kim đồng hồ kể từ trục $q$, ta được $dq \wedge dp = dI \wedge d\theta$. Khi đó $I$ đứng ở chỗ của vị trí.
- Các tọa độ cực thông thường không chính tắc: $dq \wedge dp = r\,dr \wedge d\theta$.
- Ánh xạ $\Phi$ không đơn ánh, vì $\varphi$ và $\varphi + 2\pi$ cho cùng một điểm. Nếu $\varphi$ là một góc trong $S^1$, thì $\Phi$ là một vi phôi lên mặt phẳng bỏ đi gốc tọa độ. Tại gốc tọa độ các tọa độ này không tồn tại.
- Dạng $p\,dq$ không được giữ nguyên. Tính toán cho $p\,dq - I\,d\varphi = d\bigl( \frac12I\sin 2\varphi \bigr)$, và đạo hàm của dạng này là $0$, đúng như phải thế.
:::

Đường tròn có năng lượng $I$ bao diện tích $2\pi I$. Chương 10 định nghĩa một cặp như vậy cho mọi hệ khả tích.

::: check chk:cano-opening
1. Với $a, b, c, d$ nào thì $(q, p) \mapsto (aq + bp, cq + dp)$ là chính tắc?
2. Tìm một hàm $\bar{q}(q, p)$ trên $p > 0$ sao cho $(\bar{q}, \bar{p})$ với $\bar{p} = \frac12p^2$ là các tọa độ chính tắc. Trong chúng, các phương trình của một hạt tự do với $H = \frac12p^2$ là gì?
3. Cho $\Phi^*\bar\omega = c\,\omega$ với một hằng số $c \ne 0$. Bội nào của $H \circ \Phi$ có trường liên hệ $\Phi$ với $X_H$?
:::
