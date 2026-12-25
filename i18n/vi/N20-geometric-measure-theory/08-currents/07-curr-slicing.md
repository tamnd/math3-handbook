---
title: "Phép cắt lát"
source: content/N20-geometric-measure-theory/08-currents/07-curr-slicing.md
source_hash: "9939bf95"
translator: agent
reviewed_by: ""
---

Một mặt phẳng cắt một mặt theo một đường cong. Một dòng không có điểm nào để lấy giao, nhưng ta có thể cắt nó bằng một tập $\{f \le r\}$. Phần mới của biên là lát cắt.

Trong mục này, $T \in \mathcal{D}_m(U)$ là một dòng chuẩn tắc với $m \ge 1$, và $f \colon U \to \mathbb{R}$ là một hàm Lipschitz với hằng số $L$.

::: definition def:curr-slice (Lát cắt)
**Lát cắt của dòng** $T$ theo $f$ tại giá trị $r$ là dòng
$$ \langle T, f, r \rangle = \partial \big( T \llcorner \{ f \le r \} \big) - (\partial T) \llcorner \{ f \le r \} $$ {#eq:curr-slice}
có số chiều $m - 1$.
:::

Số hạng thứ hai loại bỏ phần biên cũ. Để hiểu dấu, cho $f$ trơn. Theo @eq:curr-product-rule, lát cắt là giới hạn của $T \llcorner (\frac1h df)$ trên các lớp mỏng $\{r < f \le r + h\}$. Vậy $df$ đứng trước và lát cắt đứng sau, giống như pháp tuyến ngoài đứng trước trong biên.

::: example ex:curr-disc-slices (Các lát cắt của một hình tròn)
Cho $D$ là hình tròn đơn vị trong $\mathbb{R}^2$, $T = [\![D]\!]$ và $f(x, y) = x$. Cho $|r| < 1$ và đặt $s = \sqrt{1 - r^2}$. Biên của $T \llcorner \{x \le r\}$ gồm một cung của đường tròn và dây cung tại $x = r$, với pháp tuyến ngoài $e_1$. Cung này là $(\partial T) \llcorner \{x \le r\}$. Vậy
$$ \langle T, f, r \rangle = [\![(r, -s), (r, s)]\!] , \qquad \int_{-1}^1 \mathbf{M}(\langle T, f, r \rangle) \, dr = \int_{-1}^1 2 \sqrt{1 - r^2} \, dr = \pi = \mathbf{M}(T) . $$
Trong @fig:curr-slice, dây cung chạy lên trên. Cung chạy từ $(r, s)$ qua phía bên trái tới $(r, -s)$, nên $\langle \partial T, f, r \rangle = [\![(r, -s)]\!] - [\![(r, s)]\!]$. Đây là biên của dây cung với dấu trừ.
:::

::: figure fig:curr-slice {fig=n20-curr-slice width=0.95}
(a) Hình tròn, bị cắt tại $x = r$. Dây cung là lát cắt, và cung thuộc $\partial [\![D]\!]$. (b) Độ dài của lát cắt như một hàm của $r$.
:::

::: theorem thm:curr-slicing (Phép cắt lát) {lean="none: Mathlib has no currents"}
Cho $T$ và $f$ như trên.

1. Ta có $\operatorname{supp} \langle T, f, r \rangle \subset \operatorname{supp} T \cap \{f = r\}$, và $\partial \langle T, f, r \rangle = - \langle \partial T, f, r \rangle$ nếu $m \ge 2$.
2. Với mỗi $r$, ta có $\mathbf{M}(\langle T, f, r \rangle) \le L \liminf_{h \to 0, \, h > 0} \frac1h \lVert T \rVert \big( \{ r < f \le r + h \} \big)$.
3. Hàm $r \mapsto \mathbf{M}(\langle T, f, r \rangle)$ đo được, và với $a < b$ ta có
$$ \int_a^b \mathbf{M}(\langle T, f, r \rangle) \, dr \le L \, \lVert T \rVert \big( \{ a < f \le b \} \big) . $$ {#eq:curr-slicing}
Nói riêng, $\int_{-\infty}^\infty \mathbf{M}(\langle T, f, r \rangle) \, dr \le L \, \mathbf{M}(T)$, và hầu hết mọi lát cắt là một dòng chuẩn tắc.
:::

::: proof
1. Giả sử giá của $\omega$ không cắt $\{f = r\}$. Khi đó $\mathbf{1}_{\{f \le r\}} \, \omega$ trơn, và $\langle T, f, r \rangle(\omega) = T(d(\mathbf{1}_{\{f \le r\}} \omega)) - \partial T(\mathbf{1}_{\{f \le r\}} \omega) = 0$. Nếu giá của $\omega$ không cắt $\operatorname{supp} T$ thì cả hai số hạng trong @eq:curr-slice bằng $0$. Với phần về biên, đặt $A = \{f \le r\}$. Vì $\partial \partial = 0$ nên
$$ \partial \langle T, f, r \rangle = - \partial \big( (\partial T) \llcorner A \big) = - \Big( \partial \big( (\partial T) \llcorner A \big) - (\partial \partial T) \llcorner A \Big) = - \langle \partial T, f, r \rangle . $$

2. Cho $\omega \in \mathcal{D}^{m-1}(U)$ với $\sup \lVert \omega \rVert \le 1$, và cho $h, \kappa > 0$. Lấy một hàm trơn giảm $\gamma \colon \mathbb{R} \to [0, 1]$ bằng $1$ với $s \le r + \delta$ và bằng $0$ với $s \ge r + h - \delta$, trong đó $\delta > 0$ nhỏ và $|\gamma'| \le (1 + \kappa)/h$. Ở gần $\operatorname{supp} \omega$, gọi $f_\varepsilon$ là các hàm được làm trơn của $f$. Chúng hội tụ đều tới $f$ trên $\operatorname{supp} \omega$, với $|df_\varepsilon| \le L$. Theo @eq:curr-product-rule,
$$ T(\gamma(f_\varepsilon) \, d\omega) - \partial T(\gamma(f_\varepsilon) \, \omega) = - T(\gamma'(f_\varepsilon) \, df_\varepsilon \wedge \omega) . $$
Theo phần 4 của @prop:curr-comass-rules, vế phải không quá $(1 + \kappa) \frac{L}{h}$ nhân với độ đo $\lVert T \rVert$ của phần của $\operatorname{supp} \omega$ có $r + \delta \le f_\varepsilon \le r + h - \delta$. Với $\varepsilon$ nhỏ, phần này nằm trong $\{r < f \le r + h\}$. Cho $\varepsilon \to 0$ ở vế trái, theo hội tụ bị trội:
$$ T(\gamma(f) \, d\omega) - \partial T(\gamma(f) \, \omega) \le (1 + \kappa) \frac{L}{h} \, \lVert T \rVert \big( \{ r < f \le r + h \} \big) . $$
Bây giờ cho $h \to 0$ dọc theo một dãy ứng với giới hạn dưới, với $\kappa \to 0$. Khi đó $\gamma(f) \to \mathbf{1}_{\{f \le r\}}$ tại mỗi điểm, và vế trái hội tụ tới $\langle T, f, r \rangle(\omega)$.

3. Với $\omega$ cố định, số $\langle T, f, r \rangle(\omega)$ là hiệu của hai tích phân trên $\{f \le r\}$, nên nó đo được theo $r$. Gọi $\mathcal{B}$ là tập các $\omega \in \mathcal{D}^{m-1}(U)$ có $\sup \lVert \omega \rVert \le 1$. Với chuẩn của $C^1$, nó là một không gian mêtric khả li. Nếu $\omega_j \to \omega$ theo chuẩn này thì $\langle T, f, r \rangle(\omega_j) \to \langle T, f, r \rangle(\omega)$, vì $T$ và $\partial T$ có khối lượng hữu hạn. Vậy khối lượng của lát cắt là cận trên đúng trên một tập con đếm được trù mật của $\mathcal{B}$, và nó đo được. Hàm $F(r) = \lVert T \rVert(\{f \le r\})$ tăng và bị chặn. Phần 2 cho $\mathbf{M}(\langle T, f, r \rangle) \le L F'(r)$ tại mọi điểm mà $F$ khả vi. Theo @thm:ldiff-monotone, điều này xảy ra hầu khắp nơi, và $\int_a^b F' \, dr \le F(b) - F(a)$. Cuối cùng, cho $a \to -\infty$ và $b \to \infty$. Theo phần 1, biên của một lát cắt là một lát cắt của $\partial T$, sai khác dấu, nên với hầu hết mọi $r$ nó cũng có khối lượng hữu hạn.
:::

Bất đẳng thức có thể là ngặt: một đường cong nằm trong một tập mức của $f$ chỉ có các lát cắt bằng $0$. Với các dòng khả trường, công thức đối diện tích cho biết phần nào bị mất.

::: proposition prop:curr-integral-slices (Lát cắt của dòng nguyên) {lean="none: Mathlib has no currents and no coarea formula"}
Cho $T$ là khả trường và chuẩn tắc, được cho bởi $E, \theta, \tau$. Gọi $\nabla^E f(x) \in T_xE$ là gradient của $f$ dọc theo $E$. Với hầu hết mọi $r$, lát cắt $\langle T, f, r \rangle$ là dòng khả trường trên $E_r = \{x \in E : f(x) = r, \ \nabla^E f(x) \ne 0\}$ với số bội $\theta$ và định hướng $\tau_r$ thỏa mãn
$$ \frac{\nabla^E f}{|\nabla^E f|} \wedge \tau_r = \tau . $$ {#eq:curr-slice-orientation}
Hơn nữa, $\int_{-\infty}^\infty \mathbf{M}(\langle T, f, r \rangle) \, dr = \int_E |\nabla^E f| \, \theta \, d\mathcal{H}^m$. Nếu $T$ là dòng nguyên thì hầu hết mọi lát cắt là dòng nguyên.
:::

::: proof
Cho $\omega \in \mathcal{D}^{m-1}(U)$ và $\psi \in C_c^\infty(\mathbb{R})$, và đặt $\Psi(s) = \int_s^\infty \psi(r) \, dr$. Khi đó $\int \psi(r) \mathbf{1}_{\{f(x) \le r\}} \, dr = \Psi(f(x))$. Theo định lý Fubini,
$$ \int_{-\infty}^\infty \psi(r) \, \langle T, f, r \rangle(\omega) \, dr = T(\Psi(f) \, d\omega) - \partial T(\Psi(f) \, \omega) . $$
Gọi $f_j$ là các hàm được làm trơn của $f$ ở gần $\operatorname{supp} \omega$. Với chúng, vế phải là $T(\psi(f_j) \, df_j \wedge \omega)$ theo @eq:curr-product-rule, vì $\Psi' = -\psi$. Ta khẳng định rằng khi $j \to \infty$,
$$ T(\psi(f_j) \, df_j \wedge \omega) \to \int_E \psi(f) \, \langle d^E f \wedge \omega, \tau \rangle \, \theta \, d\mathcal{H}^m . $$ {#eq:curr-slice-limit}
Trên một mảnh $K = g(A)$ của $E$, vế trái là một tổng các số hạng $\int_A \partial_i(f_j \circ g) \, \psi(f_j \circ g) \, b_i \, du$ với các hàm $b_i \in L^1(A)$ không phụ thuộc $j$. Các hàm $f_j \circ g$ hội tụ đều, nên $\psi(f_j \circ g) \, b_i$ hội tụ trong $L^1$. Chúng có chung một hằng số Lipschitz. Vậy các đạo hàm của chúng hội tụ yếu-sao trong $L^\infty$ tới các đạo hàm của $f \circ g$. Điều này có được nhờ tích phân từng phần với các hàm $C_c^\infty$, vốn trù mật trong $L^1$. Vậy mỗi số hạng hội tụ. Tổng trên các mảnh hội tụ, vì các phần ở xa trong tổng có khối lượng nhỏ.

Theo phép tính trong @eq:curr-wedge-one, $\langle d^E f \wedge \omega, \tau \rangle = |\nabla^E f| \, \langle \omega, \tau_r \rangle$. Jacobi của $f$ dọc theo $E$ là $|\nabla^E f|$. Vậy công thức đối diện tích (@thm:rcfb-coarea với $k = 1$) biến giới hạn trong @eq:curr-slice-limit thành
$$ \int_{-\infty}^\infty \psi(r) \int_{E_r} \langle \omega, \tau_r \rangle \, \theta \, d\mathcal{H}^{m-1} \, dr . $$
Điều này đúng với mọi $\psi$. Vậy với hầu hết mọi $r$, lát cắt tại $\omega$ là tích phân bên trong. Trước hết, lấy mọi $\omega$ trong một tập đếm được trù mật trong $\mathcal{D}^{m-1}(U)$ theo chuẩn của $C^1$. Với hầu hết mọi $r$, cả hai vế có khối lượng hữu hạn hoặc liên tục theo chuẩn này, nên đẳng thức đúng với mọi $\omega$. Theo @thm:rcfb-coarea, $E_r$ là $(m-1)$-khả trường với $T_xE_r = \ker d^E f(x)$ với hầu hết mọi $r$. Mặt phẳng của $\tau_r$ là hạt nhân này. Với $m = 1$, tập $E_r$ hữu hạn với hầu hết mọi $r$, vì $\int \sum_{E_r} \theta \, dr < \infty$. Công thức cho khối lượng là @eq:rcfb-coarea với $h = \theta$. Giả sử $T$ là dòng nguyên. Theo phần 1 của @thm:curr-slicing, biên của một lát cắt là một lát cắt của dòng khả trường $\partial T$ với dấu trừ, và dòng này có biên $0$.
:::

Chương 9 dùng các lát cắt để quy nạp theo số chiều. Với $f(x) = |x - a|$, bất đẳng thức @eq:curr-slicing tìm được các hình cầu cắt $T$ theo một lát cắt nhỏ.

::: check chk:curr-slicing
1. Tính các lát cắt của $[\![ [0, 1]^2 ]\!]$ theo $f(x, y) = x + y$ với $0 < r < 1$, kể cả định hướng. So sánh tích phân của các khối lượng trên $0 < r < 2$ với $L \, \mathbf{M}(T)$.
2. Lát cắt $\langle T, f, r \rangle$ là gì nếu $f \le r$ trên $\operatorname{supp} T$?
3. Dấu nào thay đổi nếu ta thay $\{f \le r\}$ bằng $\{f > r\}$ trong @eq:curr-slice?
:::
