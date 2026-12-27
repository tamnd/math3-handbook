---
title: "Định nghĩa và ví dụ"
source: content/G16-symplectic-geometry/04-lagrangian-submanifolds/02-lagr-definition.md
source_hash: "d22f20eb"
translator: agent
reviewed_by: ""
---

Cho $(M, \omega)$ là một đa tạp symplectic có số chiều $2n$.

::: definition def:lagr-lagrangian (Đa tạp con Lagrange) {lean="none: Mathlib has no symplectic manifolds"}
Một **đa tạp con Lagrange** của $(M, \omega)$ là một đa tạp con nhúng $L$ có số chiều $n$ với $\omega(u, v) = 0$ với mọi $x \in L$ và $u, v \in T_xL$. Nếu $L$ là một đa tạp có số chiều $n$ và $f \colon L \to M$ là một [[immersion|phép dìm]] với $f^*\omega = 0$, thì $f$ là một *phép dìm Lagrange*.
:::

Các không gian tiếp xúc của $L$ là các không gian con đẳng hướng có số chiều lớn nhất có thể, nên chúng là các không gian con Lagrange theo nghĩa của @def:slin-subspaces. Điều kiện nói rằng một vectơ $v \in T_xM$ với $\omega(v, u) = 0$ với mọi $u \in T_xL$ thì chính nó tiếp xúc với $L$. Dạng thứ hai này là dạng mà các chứng minh dùng.

Nếu $\varphi$ là một vi phôi symplectic của $M$, thì $\varphi(L)$ cũng là Lagrange. Nếu $L_1$ và $L_2$ là các đa tạp con Lagrange của $(M_1, \omega_1)$ và $(M_2, \omega_2)$, thì $L_1 \times L_2$ là một đa tạp con Lagrange của $M_1 \times M_2$ với dạng $\omega_1 \oplus \omega_2$. Với $n = 1$ mỗi đường cong đều là Lagrange (@exr:lagr-curves).

::: example ex:lagr-product-torus (Các xuyến tích)
Trong $\mathbb{C}^n = \mathbb{R}^{2n}$ cho $a_1, \dots, a_n > 0$. **Xuyến tích Lagrange** với các diện tích $a_j$ là
$$ T(a_1, \dots, a_n) = \{ z \in \mathbb{C}^n : \pi|z_j|^2 = a_j \text{ với } j = 1, \dots, n \} . $$ {#eq:lagr-product-torus}
Nó là tích của $n$ đường tròn trong các mặt phẳng của các $z_j$, và $a_j$ là diện tích của đĩa nằm trong đường tròn $j$. Là một tích của các đường cong, nó là Lagrange. Các số $a_j$ có thể nhỏ tùy ý. Theo định lý Darboux (@thm:darb-darboux), mỗi đa tạp symplectic khác rỗng chứa các xuyến Lagrange. Chúng nằm trong một hình cầu nhỏ.
:::

## Các điểm bất động của một phép đối hợp

Một phép đối hợp là một ánh xạ $\sigma$ với $\sigma \circ \sigma = \mathrm{id}$. Phép lấy liên hợp phức trên $\mathbb{C}^n$ là một phép đối hợp. Nó đổi dấu của $\omega_0 = \sum dq_j \wedge dp_j$, và các điểm bất động của nó tạo thành không gian con Lagrange $\mathbb{R}^n$. Đây là mô hình của một sự kiện tổng quát.

::: proposition prop:lagr-involution (Các điểm bất động của một phép đối hợp) {lean="none: Mathlib has no symplectic manifolds"}
Cho $\sigma \colon M \to M$ là một phép đối hợp trơn với $\sigma^*\omega = -\omega$. Khi đó tập $F$ các điểm bất động của nó là rỗng hoặc là một đa tạp con Lagrange.
:::

::: proof
*Không gian tiếp xúc.* Cho $x \in F$ và $S = d\sigma_x \colon T_xM \to T_xM$. Khi đó $S^2 = I$, nên $T_xM = E_+ \oplus E_-$ với $S = \pm I$ trên $E_\pm$. Nếu $u$ và $v$ cùng thuộc $E_+$ hoặc cùng thuộc $E_-$, thì $\omega(u, v) = \omega(Su, Sv) = (\sigma^*\omega)(u, v) = -\omega(u, v)$, nên $\omega(u, v) = 0$. Cả hai không gian đều đẳng hướng, và số chiều của chúng nhiều nhất là $n$ theo @prop:slin-complement. Tổng của hai số chiều là $2n$. Vậy mỗi không gian có số chiều $n$ và là Lagrange.

*Một bản đồ trong đó $\sigma$ là tuyến tính.* Cho $\psi$ là một vi phôi từ một lân cận $U$ của $x$ đến một tập mở của không gian vectơ $T_xM$, với $\psi(x) = 0$ và $d\psi_x = I$. Trên $U \cap \sigma^{-1}(U)$ ta lấy trung bình
$$ \Psi = \tfrac12\bigl( \psi + S \circ \psi \circ \sigma \bigr) . $$ {#eq:lagr-average}
Khi đó $\Psi(x) = 0$ và $d\Psi_x = \frac12(I + S^2) = I$. Hơn nữa $\Psi \circ \sigma = \frac12(\psi \circ \sigma + S \circ \psi) = S \circ \Psi$. Theo @thm:tgt-inverse-function, $\Psi$ là một vi phôi từ một lân cận $W$ của $x$ lên một tập mở, và ta có thể thay $W$ bằng $W \cap \sigma(W)$. Với $y \in W$ các điểm $y$ và $\sigma(y)$ đều thuộc $W$. Do đó $\sigma(y) = y$ khi và chỉ khi $S\Psi(y) = \Psi(y)$, tức là khi và chỉ khi $\Psi(y) \in E_+$.

Vậy $\Psi$ là một bản đồ trong đó $F \cap W$ là phần của ảnh nằm trong $E_+$. Theo @thm:sie-slice-chart, $F$ là một đa tạp con nhúng với $T_xF = E_+$. Mọi phần của nó có số chiều $n$, và $\omega$ bằng không trên các không gian tiếp xúc của nó.
:::

Không có điều kiện về $\omega$ thì bước thứ hai vẫn cho thấy các phần của $F$ là các đa tạp con, nhưng số chiều của chúng có thể khác nhau. Trên $\mathbb{C}P^2$ phép đối hợp $[z_0 : z_1 : z_2] \mapsto [z_0 : z_1 : -z_2]$ giữ cố định điểm $[0 : 0 : 1]$ và một đường thẳng phức. Tập $F$ có thể rỗng, như với ánh xạ xuyên tâm đối của $S^2$, vốn đổi dấu của dạng diện tích.

::: example ex:lagr-real-projective (Các điểm thực của không gian xạ ảnh)
Trên $\mathbb{C}P^n$ cho $\sigma[z] = [\bar z]$. Phép lấy liên hợp $C$ trên $\mathbb{C}^{n+1}$ có $C^*\omega_0 = -\omega_0$. Vậy dạng $-\sigma^*\omega_{\mathrm{FS}}$ có tính chất định nghĩa [[fubini-study-form|dạng Fubini-Study]] trong @prop:darb-fubini-study. Do đó $\sigma^*\omega_{\mathrm{FS}} = -\omega_{\mathrm{FS}}$. Một điểm bất động $[z]$ có $\bar z = e^{i\theta}z$ với một $\theta$ nào đó. Khi đó $w = e^{i\theta/2}z$ thỏa mãn $\bar w = w$, nên $[z] = [w]$ có một đại diện thực. Các điểm bất động tạo thành không gian xạ ảnh thực $\mathbb{R}P^n$, và nó là một đa tạp con Lagrange của $\mathbb{C}P^n$.

Với $n = 1$ hãy dùng bản đồ $w = z_0/z_1$ của @ex:darb-fs-chart. Các điểm thực là đường thẳng thực cùng với $\infty$. Đây là một đường cong đóng trên mặt cầu $\mathbb{C}P^1$. Ánh xạ $\sigma$ là $w \mapsto \bar w$. Nó đổi chỗ hai nửa mặt phẳng và giữ nguyên độ lớn của mỗi diện tích. Toàn bộ diện tích là $\pi$, nên $\mathbb{R}P^1$ chia nó thành hai nửa có diện tích $\frac\pi2$.
:::

## Các hàm giao hoán

::: proposition prop:lagr-commuting (Các mức chung của các hàm giao hoán) {lean="none: Mathlib has no symplectic manifolds"}
Cho $f_1, \dots, f_n$ là các hàm trơn trên $M$ với $\{f_i, f_j\} = 0$ với mọi $i, j$. Cho $L \subseteq M$ là một đa tạp con nhúng có số chiều $n$ mà trên đó mỗi $f_i$ không đổi. Giả sử các vi phân $df_1, \dots, df_n$ độc lập tuyến tính tại mỗi điểm của một tập con trù mật của $L$. Khi đó $L$ là Lagrange.
:::

::: proof
Cho $x$ là một điểm của tập con trù mật, và cho $K$ là hạt nhân chung của các vi phân tại $x$. Nó có số chiều $2n - n = n$ và chứa $T_xL$, nên $K = T_xL$. Ta có $df_i(X_{f_j}) = \{f_i, f_j\} = 0$, nên các vectơ $X_{f_j}(x)$ nằm trong $K$. Chúng độc lập tuyến tính, vì $\omega$ không suy biến và các $df_j$ độc lập. Vậy chúng là một cơ sở của $T_xL$. Trên cơ sở này $\omega(X_{f_i}, X_{f_j}) = \{f_i, f_j\} = 0$. Dạng $\omega$ trên $T_xL$ phụ thuộc liên tục vào $x \in L$, nên nó bằng không tại mọi điểm của $L$.
:::

Các năng lượng $H_1$ và $H_2$ của hai con lắc là một ví dụ. Với $n$ hàm giao hoán trên một hệ cơ học, C8 chứng minh rằng một thành phần compact của một mức chung là một mặt xuyến nếu các vi phân độc lập ở đó (@thm:larn-liouville-arnold). Theo mệnh đề của ta, đó là một xuyến Lagrange, và đây cũng là @prop:larn-lagrangian.

::: pitfall pit:lagr-independent
Các hàm phải độc lập trên $L$. Trên $\mathbb{R}^4$ các hàm $p_2$ và $p_2^2$ giao hoán, và cả hai bằng không trên mặt phẳng của $(q_1, p_1)$. Mặt phẳng này có số chiều $2$, nhưng nó không là Lagrange.
:::

## Các đa tạp con nhỏ hơn và lớn hơn

::: definition def:lagr-isotropic (Đa tạp con đẳng hướng và đối đẳng hướng) {lean="none: Mathlib has no symplectic manifolds"}
Cho $N$ là một đa tạp con nhúng của $(M, \omega)$. Nó là một **đa tạp con đẳng hướng** nếu $T_xN \subseteq (T_xN)^\omega$ với mỗi $x \in N$, tức là nếu $\omega$ bằng không trên mỗi $T_xN$. Nó là một **đa tạp con đối đẳng hướng** nếu $(T_xN)^\omega \subseteq T_xN$ với mỗi $x \in N$.
:::

Theo @prop:slin-complement, một đa tạp con đẳng hướng có số chiều nhiều nhất là $n$, và một đa tạp con đối đẳng hướng có số chiều ít nhất là $n$. Một đa tạp con Lagrange là cả hai cùng một lúc. Mỗi điểm và mỗi đường cong đều đẳng hướng. Trong $\mathbb{R}^{2n}$ không gian con tọa độ $p_1 = \dots = p_k = 0$ là đối đẳng hướng, vì phần bù của nó được sinh bởi $\partial_{q_1}, \dots, \partial_{q_k}$.

*Mỗi siêu mặt đều đối đẳng hướng.* Cho $W = T_xN$ có số chiều $2n - 1$. Khi đó $W^\omega$ là một đường thẳng, sinh bởi một vectơ $v$ nào đó. Vì $\omega(v, v) = 0$, vectơ $v$ thuộc $(W^\omega)^\omega = W$. Các đường thẳng $W^\omega$ là các hướng của các đường đặc trưng của @def:hflw-characteristic. Một đa tạp con Lagrange nằm trong một siêu mặt phải chứa chúng (@exr:lagr-characteristics).

::: check chk:lagr-definition
1. Cho $L$ là một đa tạp con có số chiều $n$ và cho $x \in L$. Giả sử $\omega(u, v) = 0$ với mọi $u, v \in T_xL$. Những vectơ $v \in T_xM$ nào có $\omega(v, u) = 0$ với mọi $u \in T_xL$?
2. Phép đối hợp nào của $\mathbb{R}^{2n}$ cho thấy mỗi thớ $\{ q = c \}$ là Lagrange?
3. Một đường tròn trong $\mathbb{R}^4$ là đẳng hướng, Lagrange hay đối đẳng hướng? Còn mặt cầu $S^3$ thì sao?
4. Xuyến $T(1, 2)$ trong $\mathbb{C}^2$ là một mức chung của hai hàm giao hoán. Hãy nêu tên chúng.
:::
