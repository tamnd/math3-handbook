---
title: "Lời giải"
source: content/G17-geometric-group-theory/02-quasi-isometries/solutions.md
source_hash: "3707490c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qiso-opening
1. Nhiều nhất là $1$, vì mỗi số di chuyển không quá $\frac12$.
2. Không. Trên các trục, khoảng cách $n$ trở thành $|a|n$ và $|b|n$, nên $|a| = |b| = 1$. Khi đó khoảng cách $2n$ từ $(0, 0)$ đến $(n, n)$ trở thành $\sqrt2 \, n$, và hiệu này không bị chặn.
:::

::: answer chk:qiso-definition
1. Làm tròn mỗi tọa độ đến số nguyên gần nhất. Ánh xạ này di chuyển một điểm không quá $\frac{\sqrt2}{2}$.
2. Ở đây $D = 1$, và $S_H$ gồm các $h \neq 0$ trong $H$ với $|h| \leq 3$, nên $S_H = \{ 2, -2 \}$. Các hằng số là $L = 3$ và $C = 1$. Với phần tử sinh $2$ của $H$, ta có $|h| = 2|h|_H$, nên với $C = 0$, hằng số tốt nhất là $L = 2$.
3. Đó là các đường đi mà các cạnh thứ $1$, $3$ và $5$ thuộc cặp ghép. Ảnh có độ dài $2$.
:::

::: answer chk:qiso-svarc-milnor
1. Tập compact $K = [-\frac12, \frac12]$ cho $D = \frac12$. Khi đó $S = \{ \pm 1, \pm 2 \}$ và $L = 2D + 1 = 2$.
2. Đáp án là $\epsilon = \pi$. Hình cầu mở bán kính $\pi$ là đường tròn bỏ đi một điểm, và nó được phủ đều. Với một bán kính lớn hơn, hình cầu là cả đường tròn, và đường tròn không được phủ đều bởi đường thẳng.
3. Có. Nhóm cơ bản của hình vành khăn là $\mathbb{Z}$, nên đây là @cor:qiso-universal-cover. Phủ này là một dải $\mathbb{R} \times [0, 1]$, nhưng mêtric của nó không phải là mêtric của mặt phẳng.
:::

::: answer chk:qiso-surface
1. Bây giờ $\cosh c = \cosh a \cosh b$. Với $a$ lớn, ta có $\cosh a \approx \frac12 e^a$, nên $c \approx a + b - \log 2$. Đường đi dọc theo hai cạnh góc vuông gần như là đường ngắn nhất. Trong mặt phẳng, $c$ sẽ là $\frac{1}{\sqrt2}(a + b)$ khi $a = b$.
2. Các số là $0, 3, 2, 1, 4, 7, 6, 5, 8, 11, 10, 9$, rồi lại là $0$.
3. Tam giác vuông có hai góc bằng nhau là $\frac{\pi}{4g}$, nên hai cạnh góc vuông của nó bằng nhau. Một cạnh góc vuông là bán kính đường tròn nội tiếp, và cạnh kia là một nửa cạnh của hình.
:::

::: answer chk:qiso-invariants
1. Không. Nhóm $\mathbb{Z} \times \mathbb{Z}/2$ có một phần tử như vậy, và nó tựa đẳng cự với nhóm con $\mathbb{Z}$ chỉ số $2$ của nó.
2. Ta được $K = 1$ và $M = \max(\rho, 4)$. Vậy $R$ gồm mọi từ có độ dài không quá $\max(\rho, 4)$ và bằng $1$ trong $G$.
3. Nó có $61$ đỉnh kề: $2$ đỉnh qua các bước và $59$ đỉnh qua các thay đổi của đèn.
:::

::: answer chk:qiso-quasigeodesics
1. Ánh xạ thứ nhất là một đường tựa trắc địa. Khoảng cách giữa $\gamma(s)$ và $\gamma(t)$ ít nhất là $|s - t|$. Nó không quá $|s - t| + \sqrt{|s - t|} \leq 2|s - t| + 1$. Ánh xạ thứ hai không phải là một đường tựa trắc địa, vì khoảng cách giữa $\gamma(n)$ và $\gamma(n + 1)$ lớn hơn $2n$.
2. Góc đó cách đường chéo một khoảng $\frac{n}{\sqrt2}$.
:::

::: answer chk:qiso-cones
1. Giới hạn là $1$. Tập các $n$ với $(-1)^n = 1$ thuộc $\omega$.
2. Đó là điểm $(0, 3) \in \mathbb{R}^2$, vì $\frac{\sqrt n}{n} \to 0$.
3. Nón lại là $[0, \infty)$, với khoảng cách thông thường. Chứng minh giống như trong @ex:qiso-cone-lattice.
:::

::: answer chk:qiso-rigidity
1. Hàng thứ nhất với $n = 1$, và cả hàng thứ hai. Nhóm $G$ có một nhóm con chỉ số hữu hạn đẳng cấu với $\mathbb{Z}$. Bản thân $G$ không nhất thiết đẳng cấu với $\mathbb{Z}$, như $\mathbb{Z} \times \mathbb{Z}/2$ và nhóm nhị diện vô hạn cho thấy.
2. Các số $4$ và $8$ là lũy thừa của $2$, nên $BS(1, 4)$ và $BS(1, 8)$ tựa đẳng cự với nhau. Các số $2$ và $3$ không phải là lũy thừa của cùng một số nguyên, nên $BS(1, 2)$ và $BS(1, 3)$ thì không.
:::

## Bài tập

::: solution exr:qiso-sine
Đạo hàm $2 + \cos x$ nằm giữa $1$ và $3$. Theo định lý giá trị trung bình, $|x - y| \leq |f(x) - f(y)| \leq 3|x - y|$. Điều này cho $L = 3$ và $C = 0$. Ta cũng có $|\sin x - \sin y| \leq 2$, nên $2|x - y| - 2 \leq |f(x) - f(y)| \leq 2|x - y| + 2$. Điều này cho $L = 2$ và $C = 2$. Ánh xạ $f$ liên tục và không bị chặn trên cũng không bị chặn dưới, nên nó là toàn ánh.
:::

::: solution exr:qiso-square
Hai điểm $n$ và $n + 1$ cách nhau $1$, và ảnh của chúng cách nhau $2n + 1$. Với $n > L + C$, số này lớn hơn $L \cdot 1 + C$. Vậy không có hằng số nào dùng được.
:::

::: solution exr:qiso-bounded
Nếu mọi khoảng cách trong $X$ không quá $D$, thì ánh xạ từ $X$ đến một điểm thỏa mãn $d(x, x') - D \leq 0 \leq d(x, x') + D$ và là toàn ánh. Vậy nó là một tựa đẳng cự với các hằng số $(1, D)$. Theo chiều ngược lại, cho $X$ tựa đẳng cự với một điểm. Khi đó có một tựa đẳng cự từ $X$ đến một điểm, theo @prop:qiso-inverse. Cận dưới của nó là $\frac1L d(x, x') - C \leq 0$, nên mọi khoảng cách không quá $LC$.
:::

::: solution exr:qiso-translations
Không có $v$ nào. Nếu $v = 0$, thì mỗi $n$ cố định mỗi điểm, và tính chất 2 của @def:qiso-geometric-action không đúng. Giả sử $v \neq 0$, và cho $K$ là một tập compact. Khi đó mọi điểm của các tập $K + nv$ cách đường thẳng $\mathbb{R}v$ không quá một khoảng cố định. Các tập này không phủ mặt phẳng, và tính chất 3 không đúng.
:::

::: solution exr:qiso-composite
Đặt $d = d(x, x')$. Hai cận trên cho
$$ d(f_2(f_1(x)), f_2(f_1(x'))) \leq L_2(L_1 d + C_1) + C_2 = L_1L_2 \, d + (L_2C_1 + C_2) . $$
Hai cận dưới cho khoảng cách ít nhất là $\frac{1}{L_2} \big( \frac{1}{L_1} d - C_1 \big) - C_2 = \frac{1}{L_1L_2} d - \frac{C_1}{L_2} - C_2$. Vì $L_2 \geq 1$, ta có $\frac{C_1}{L_2} \leq L_2C_1$.

Bây giờ giả sử cả hai là tựa đẳng cự, và cho $z \in Z$. Có $y \in Y$ với $d(f_2(y), z) \leq C_2$, và có $x \in X$ với $d(f_1(x), y) \leq C_1$. Khi đó $d(f_2(f_1(x)), f_2(y)) \leq L_2C_1 + C_2$, nên $f_2(f_1(x))$ cách $z$ không quá $L_2C_1 + 2C_2$.
:::

::: solution exr:qiso-half-line
Cho $f \colon \mathbb{R} \to [0, \infty)$ là một phép nhúng tựa đẳng cự với các hằng số $(L, C)$. Với các số nguyên $m \geq 0$, ta có $|f(\pm m) - f(0)| \geq \frac{m}{L} - C$. Vậy $f(m) \to \infty$ và $f(-m) \to \infty$ khi $m \to \infty$, vì các giá trị không âm.

Cho $n \geq 0$ với $v = f(n) \geq f(0)$. Lấy $m \geq 0$ nhỏ nhất với $f(-m) \geq v$. Nếu $m = 0$, thì $f(0) = v$. Nếu $m > 0$, thì $f(-(m - 1)) < v$, và một bước làm $f$ thay đổi không quá $L + C$. Trong cả hai trường hợp, $|f(-m) - f(n)| \leq L + C$. Cận dưới cho
$$ n \leq n + m = |n - (-m)| \leq L(L + C + C) . $$
Điều này sai khi $n$ lớn. Một chứng minh khác dùng các nón. Theo @thm:qiso-cone-invariant, ta được một ánh xạ liên tục đơn ánh $\hat f \colon \mathbb{R} \to [0, \infty)$ với $|\hat f(s) - \hat f(t)| \geq \frac1L |s - t|$. Nó đơn điệu, nên nó bị chặn trên một nửa của $\mathbb{R}$, mâu thuẫn.
:::

::: solution exr:qiso-dihedral
Hợp thành của hai ánh xạ là $x \mapsto x + 1$ hoặc nghịch đảo của nó. Mọi phần tử của $D_\infty$ có dạng $x \mapsto \pm x + n$ với $n \in \mathbb{Z}$.

Cách thứ nhất: các ánh xạ $x \mapsto x + n$ là một nhóm con chỉ số $2$ đẳng cấu với $\mathbb{Z}$. Hãy dùng phần 2 của @prop:qiso-first.

Cách thứ hai: nhóm $D_\infty$ tác động lên $\mathbb{R}$ bằng các phép đẳng cự, và các ảnh của $[0, 1]$ dưới tác động này phủ $\mathbb{R}$. Cho $B$ là hình cầu bán kính $r$ quanh $x$. Nếu $\gamma(y) = \pm y + n$ và $\gamma B$ gặp $B$, thì $|\pm x + n - x| \leq 2r$, và điều này chỉ đúng với hữu hạn $n$. Vậy tác động là hình học. Theo @thm:qiso-svarc-milnor, $D_\infty$ tựa đẳng cự với $\mathbb{R}$, và do đó tựa đẳng cự với $\mathbb{Z}$.
:::

::: solution exr:qiso-polygon
Vì $n \geq 5$, ta có $\cot \frac{\pi}{n} > 1$. Đặt $\cosh r = \cot \frac{\pi}{n}$, và lấy một tam giác vuông có hai cạnh góc vuông cùng độ dài $r$. Hai góc nhọn của nó bằng nhau, và theo @eq:qiso-right-triangle chúng thỏa mãn $\cot \alpha = \cosh r$, nên $\alpha = \frac{\pi}{n}$. Đặt $2n$ bản sao quanh một điểm, mỗi bản sao là ảnh phản chiếu của bản sao kế tiếp. Tổng các góc tại điểm này là $2n \cdot \frac{\pi}{n} = 2\pi$. Ta được một hình $n$ cạnh đều có góc $\frac{2\pi}{n}$ tại mỗi đỉnh, và tổng các góc là $2\pi$. Một nửa cạnh là một cạnh góc vuông, nên $\cosh \frac s2 = \cot \frac{\pi}{n}$. Bán kính đường tròn ngoại tiếp là cạnh huyền, nên $\cosh R = \cot^2 \frac{\pi}{n}$.

Với giống $3$, ta có $n = 12$ và $\cot \frac{\pi}{12} = 2 + \sqrt3 = 3.7321$. Vậy $s = 2 \cdot 1.9917 = 3.9833$, và $\cosh R = 7 + 4\sqrt3 = 13.928$ cho $R = 3.3258$. Khi $n$ lớn, cạnh không bị chặn: $\cot \frac{\pi}{n} \approx \frac{n}{\pi}$, nên $s \approx 2 \log \frac{2n}{\pi}$.
:::

::: solution exr:qiso-heisenberg
Cho $f \colon H(\mathbb{Z}) \to \mathbb{Z}^3$ là một phép nhúng tựa đẳng cự với các hằng số $(L, C)$. Với $m \geq 1$, hãy xét các phần tử $z^r y^q x^p$ với $|p|, |q| \leq m$ và $|r| \leq m^2$. Chúng khác nhau, và có $(2m + 1)^2(2m^2 + 1) \geq 8m^4$ phần tử như vậy. Theo @prop:wmet-heisenberg-centre, độ dài của chúng không quá $(4m + 4) + 2m = 6m + 4$. Vậy ảnh của chúng nằm trong hình cầu bán kính $\varrho = L(6m + 4) + C$ quanh $f(1)$. Hình cầu này có không quá $(2\varrho + 1)^3 \leq cm^3$ điểm, với một hằng số $c$ không phụ thuộc vào $m$.

Hai phần tử có cùng một ảnh cách nhau không quá $LC$. Vậy có không quá $M$ phần tử có cùng một ảnh, trong đó $M$ là số phần tử trong hình cầu bán kính $LC$ của $H(\mathbb{Z})$. Do đó $8m^4 \leq M c m^3$ với mọi $m$. Điều này sai khi $m$ lớn.
:::

::: solution exr:qiso-tree-plane
Cho $f \colon \mathbb{H}^2 \to T_3$ là một phép nhúng tựa đẳng cự với các hằng số $(L, C)$, trong đó $T_3$ có các cạnh độ dài $1$. Cho $\ell$ là một đường thẳng đi qua $p \in \mathbb{H}^2$, và cho $x, x'$ là hai điểm của $\ell$ ở khoảng cách $\varrho$ từ $p$. Cho $m$ là điểm giữa của đường trắc địa trong $T_3$ từ $f(x)$ đến $f(x')$.

*Cả hai cung đều đến gần $m$.* Chọn các điểm trên cung phía trên từ $x$ đến $x'$ với các bước không quá $1$. Các ảnh của chúng có các bước không quá $L + C$. Trong một cây, $m$ tách $f(x)$ khỏi $f(x')$. Vậy đường trắc địa giữa hai ảnh liên tiếp nào đó chứa $m$. Ta được một điểm $u$ trên cung phía trên với $d(f(u), m) \leq L + C$, và tương tự một điểm $w$ trên cung phía dưới. Vậy
$$ d(u, w) \leq L \big( 2(L + C) + C \big) = E , $$
và $E$ không phụ thuộc vào $\varrho$.

*Điểm $u$ ở xa $x$ và $x'$.* Ta có $d(m, f(x)) = \frac12 d(f(x), f(x')) \geq \frac{\varrho}{L} - \frac C2$. Vậy $d(f(u), f(x)) \geq \frac{\varrho}{L} - \frac{C}{2} - L - C$, và $d(u, x) \geq \frac1L \big( d(f(u), f(x)) - C \big)$. Số này tiến ra vô cực cùng với $\varrho$, và điều tương tự đúng với $x'$. Lấy $\varrho$ đủ lớn để cả hai khoảng cách đều lớn hơn $2E$.

*Mâu thuẫn.* Đường trắc địa từ $u$ đến $w$ gặp $\ell$ tại một điểm $c$. Trong hai đầu, ta ký hiệu $x$ là đầu nằm cùng phía với $c$ đối với $p$. Khi đó
$$ d(c, x) = |\varrho - d(p, c)| = |d(p, u) - d(p, c)| \leq d(u, c) . $$
Vậy $d(u, x) \leq 2d(u, c) \leq 2d(u, w) \leq 2E$, mâu thuẫn. Chứng minh này cũng dùng được cho mặt phẳng Euclid.
:::

::: solution exr:qiso-tree-cone
Đặt $T = T_k$ và $Q = \operatorname{Cone}_\omega(T)$. Cho $\xi = [x_n]$ và $\eta = [y_n]$ là hai điểm khác nhau của $Q$. Cho $c_n \colon [0, 1] \to T$ chạy với tốc độ không đổi trên đường trắc địa từ $x_n$ đến $y_n$. Khi đó $c(t) = [c_n(t)]$ thỏa mãn $d_\omega(c(s), c(t)) = |s - t| \, d_\omega(\xi, \eta)$, nên ảnh $I$ của nó là một cung từ $\xi$ đến $\eta$.

*Mỗi điểm $m = c(t)$ với $0 < t < 1$ nằm trên mọi đường đi từ $\xi$ đến $\eta$.* Giả sử một đường đi không đi qua $m$. Nó compact, nên mọi điểm của nó cách $m$ ít nhất một khoảng $\epsilon > 0$. Chọn các điểm $\xi = \zeta_0, \zeta_1, \dots, \zeta_q = \eta$ trên đường đi với $d_\omega(\zeta_{i-1}, \zeta_i) < \epsilon$, và viết $\zeta_i = [z^i_n]$ với $z^0_n = x_n$ và $z^q_n = y_n$. Trong cây, đường trắc địa từ $x_n$ đến $y_n$ nằm trong hợp của các đường trắc địa từ $z^{i-1}_n$ đến $z^i_n$. Vậy với mỗi $n$ có một $i$ sao cho $m_n = c_n(t)$ nằm trên đường trắc địa từ $z^{i-1}_n$ đến $z^i_n$. Có một $i$ ứng với mọi $n$ của một tập thuộc $\omega$, vì chỉ có hữu hạn $i$. Với các $n$ này, ta có $d(m_n, z^i_n) \leq d(z^{i-1}_n, z^i_n)$. Vậy $d_\omega(m, \zeta_i) \leq d_\omega(\zeta_{i-1}, \zeta_i) < \epsilon$, mâu thuẫn.

*Chỉ có một cung.* Cho $A$ là một cung từ $\xi$ đến $\eta$. Khi đó $I \subseteq A$. Một cung bỏ đi một điểm bên trong của nó thì không liên thông, và hai đầu của nó nằm trong hai phần khác nhau. Tập $I$ liên thông và chứa cả hai đầu, nên $I = A$.

*Ba thành phần.* Cho $\xi = [x_n]$ là một điểm bất kỳ của $Q$. Ta có thể lấy các $x_n$ là đỉnh, vì một thay đổi không quá $\frac12$ không ảnh hưởng gì. Đỉnh $x_n$ có ba đỉnh kề khác nhau. Đi qua mỗi đỉnh kề đó, không quay lui, đến các đỉnh $y^1_n, y^2_n, y^3_n$ cách $x_n$ một khoảng $n$. Khi đó $x_n$ là điểm giữa của đường trắc địa từ $y^i_n$ đến $y^j_n$ với $i \neq j$. Vậy $\xi$ là điểm giữa của cung từ $[y^i_n]$ đến $[y^j_n]$, và mỗi đường đi giữa hai điểm này đi qua $\xi$. Ba điểm đó nằm trong ba thành phần liên thông đường khác nhau của $Q$ bỏ đi $\xi$.
:::

::: solution exr:qiso-volume
Cho $G = \pi_1(M)$ tác động lên $X$ bằng các phép biến đổi phủ, với một tập phần tử sinh hữu hạn $S$. Cho $q \colon X \to M$ là ánh xạ phủ. Nó là một phép đẳng cự địa phương, nên nó bảo toàn độ dài của các đường, và khoảng cách của $X$ là mêtric của @cor:qiso-universal-cover. Vậy tác động là hình học. Nó bảo toàn thể tích, vì các phép biến đổi phủ bảo toàn mêtric Riemann.

*Ước lượng thứ nhất.* Cho $\mu$ là số lớn nhất trong các $d(x_0, sx_0)$ với $s \in S$. Theo tính chất 2, chỉ có hữu hạn điểm $gx_0$ ở gần $x_0$, nên $r = \frac12 \min \{ d(x_0, gx_0) : g \neq 1 \}$ là số dương. (Lấy $r = 1$ nếu $G$ là nhóm tầm thường.) Các hình cầu mở bán kính $r$ quanh các điểm $gx_0$ rời nhau, và tất cả có cùng thể tích $v > 0$. Với $|g| \leq s$, chúng nằm trong hình cầu bán kính $\mu s + r$ quanh $x_0$. Vậy $b(s) \, v \leq V(\mu s + r)$.

*Ước lượng thứ hai.* Cho $D$ sao cho mỗi điểm của $X$ cách quỹ đạo của $x_0$ không quá $D$, và cho $(L, C)$ là các hằng số của ánh xạ quỹ đạo. Nếu $d(x, x_0) \leq s$, lấy $g$ với $d(x, gx_0) \leq D$. Khi đó $d(x_0, gx_0) \leq s + D$, nên $|g| \leq L(s + D + C)$. Vậy hình cầu bán kính $s$ được phủ bởi $b(L(s + D + C))$ hình cầu có thể tích $V(D)$, và $V(s) \leq V(D) \, b(L(s + D + C))$.

Cho $A$ là số lớn nhất trong các số $\mu$, $r$, $\frac1v$, $V(D)$ và $L(D + C + 1)$. Vì $b$ và $V$ không giảm, cả hai khẳng định suy ra từ đó. Milnor dùng phép so sánh này để đi từ độ cong của $M$ đến sự tăng trưởng của $\pi_1(M)$ [@milnor1968].
:::

::: solution exr:qiso-orbit-constants
Có $3193$ phần tử có độ dài không quá $4$, nên danh sách còn chứa $1807$ phần tử có độ dài $5$. Chương trình cho

| $C$ | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- |
| $L$ tốt nhất | $3.0571$ | $2.8571$ | $2.6571$ | $2.4571$ |

Thương nhỏ nhất $\frac{d(0, \gamma 0)}{|\gamma|}$ trong danh sách là $1.2242$. Vậy vế dưới của @eq:qiso-embedding đúng với $L = 1$ và $C = 0$, và vế trên quyết định. Khoảng cách lớn nhất với độ dài $5$ là $5 \cdot 2r = 15.2857$, nên $L = 2r - \frac{C}{5}$ với $2r = 3.0571$.

Với cả nhóm, một $C$ lớn hơn không giúp được gì. Nếu ta đi qua các cạnh đối diện nhau hết lần này đến lần khác, thì các tâm nằm trên một đường thẳng. Khi đó một phần tử có độ dài không quá $n$ đưa $0$ đi một khoảng $2rn$. Độ dài của nó là $n$, vì $d(0, \gamma 0) \leq 2r|\gamma|$. Vậy $2rn \leq Ln + C$ với mọi $n$, và $L \geq 2r$. Với $C = 0$ và $L = 2r$, vế trên đúng với mọi phần tử. Chương trình chỉ kiểm tra vế dưới với các phần tử của danh sách.
:::

::: solution exr:qiso-lean-composite
Cận trên của $f_2$ được dùng tại hai điểm $f_1(x)$ và $f_1(x')$. Cận của $f_1$ được nhân với $L_2 \geq 0$. Phần còn lại là tuyến tính.

```lean
example {X Y Z : Type*} [PseudoMetricSpace X]
    [PseudoMetricSpace Y] [PseudoMetricSpace Z]
    {f₁ : X → Y} {f₂ : Y → Z} {L₁ C₁ L₂ C₂ : ℝ} (hL₂ : 0 ≤ L₂)
    (h₁ : ∀ x x', dist (f₁ x) (f₁ x') ≤ L₁ * dist x x' + C₁)
    (h₂ : ∀ y y', dist (f₂ y) (f₂ y') ≤ L₂ * dist y y' + C₂)
    (x x' : X) :
    dist (f₂ (f₁ x)) (f₂ (f₁ x'))
      ≤ L₁ * L₂ * dist x x' + (L₂ * C₁ + C₂) := by
  have h := mul_le_mul_of_nonneg_left (h₁ x x') hL₂
  linarith [h₂ (f₁ x) (f₁ x')]
```
:::
