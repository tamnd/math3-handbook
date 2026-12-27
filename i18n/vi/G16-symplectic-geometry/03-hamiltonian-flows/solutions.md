---
title: "Lời giải"
source: content/G16-symplectic-geometry/03-hamiltonian-flows/solutions.md
source_hash: "e1c501bc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hflw-opening
1. Điểm $(0, 0)$, nơi cả hai côsin bằng $1$. Ở gần đó $H$ là $2\varepsilon$ trừ $2\pi^2\varepsilon(x^2 + y^2)$, sai khác các số hạng bậc cao hơn. Hàm $|z|^2$ cho một dòng theo chiều kim đồng hồ, nên ở gần điểm cực đại này các điểm quay ngược chiều kim đồng hồ.
2. $H(x, y) = ay - bx$. Khi đó $x' = a$ và $y' = b$.
3. Với $\tau_t(x, y) = (x + \frac t3, y)$, diện tích $\frac13$ đi qua vòng $x = 0$. Không diện tích nào đi qua vòng $y = 0$, vì các điểm di chuyển dọc theo vòng đó.
:::

::: answer chk:hflw-fields
1. Ta có $\omega(u\,\partial_x, \cdot) = u\,dy$, và $d(u\,dy) = \partial_xu\,dx \wedge dy$. Vậy trường là symplectic khi và chỉ khi $u$ chỉ phụ thuộc vào $y$. Nó là Hamilton khi và chỉ khi còn có $\int_0^1 u(y)\,dy = 0$, vì chỉ khi đó $u\,dy$ mới có một nguyên hàm tuần hoàn.
2. Với $r$ và $\theta$, dạng là $r\,dr \wedge d\theta$ và trường là $\frac1r\,\partial_r$. Vậy $i_X\omega_0 = d\theta$. Dạng này đóng, và tích phân của nó trên đường tròn đơn vị là $2\pi$, nên nó không khớp.
3. Hạt nhân gồm các hàm hằng địa phương. Số chiều của nó là $3$.
:::

::: answer chk:hflw-time
1. $2H$. Theo quy tắc cho tích, đó là $H + H \circ (\varphi_H^t)^{-1}$, và $H$ không đổi dọc theo dòng của chính nó. Quy tắc cho phép đổi thời gian với $\rho(t) = 2t$ cho cùng kết quả với $t$ nhỏ.
2. $H(z) = \omega_0(a, z)$ và $K(z) = \omega_0(b, z)$. Vậy $K \circ (\varphi_H^t)^{-1}(z) = K(z - ta) = K(z) - t\,\omega_0(b, a)$. Hàm này chỉ khác $K$ một hàm của $t$. Vậy tích là dòng của $H + K$, tức là phép tịnh tiến theo $t(a + b)$.
3. Có. Hàm Hamilton bằng $0$ với mọi $t$ bên ngoài một hình cầu nào đó, và ở đó các điểm không di chuyển. Vậy phép tịnh tiến theo $(1, 0)$ không thuộc nhóm này.
:::

::: answer chk:hflw-flux
1. Trường là $a\,\partial_x + b\,\partial_y$, và thông lượng là $a\,[dy] - b\,[dx]$. Trên vòng $s \mapsto (0, s)$ giá trị của nó là $a$, và trên $s \mapsto (s, 0)$ là $-b$.
2. Thông lượng là $[\sin(2\pi y)\,dy] = 0$. Dòng này là dòng của $H = -\frac{1}{2\pi}\cos 2\pi y$, nên ánh xạ cuối là Hamilton.
3. Mặt cầu đơn liên, nên mỗi $1$-dạng đóng là khớp. Do đó $i_{X_t}\omega$ khớp với mỗi $t$, và bổ đề cho các nguyên hàm trơn theo $t$. Vậy mỗi phép đẳng luân qua các vi phôi symplectic là một dòng Hamilton.
:::

::: answer chk:hflw-bracket
1. Với $f = \frac12(q^2 + p^2)$ ta được $\{f, q\} = -p$ và $\{f, p\} = q$. Dòng của $q$ là $(q, p) \mapsto (q, p - t)$ và dòng của $p$ là $(q, p) \mapsto (q + t, p)$. Các móc là các đạo hàm của $f$ dọc theo chúng.
2. Trong đồng nhất thức Jacobi, các số hạng $\{g, \{k, f\}\}$ và $\{k, \{f, g\}\}$ bằng $0$.
3. Giá trị trung bình của $h^2$ trên mặt cầu là $\frac12\int_{-1}^1 h^2\,dh = \frac13$. Vậy hàm cần tìm là $h^2 - \frac13$.
:::

::: answer chk:hflw-levels
1. Dòng của $H$ là $z \mapsto e^{-2\pi it}z$. Vậy các đường đặc trưng là các đường tròn mà các đường thẳng phức qua $0$ cắt mặt cầu. Chu kỳ là $1$ với $H$. Trường của $H^2$ là $2HX_H$, nên chu kỳ của nó là $\frac{1}{2\pi r^2}$.
2. Không. Trong @fig:hflw-levels, chu kỳ trên đường tròn là $2\pi$ với $H$, còn với $K$ là $\int_0^{2\pi}\frac{dt}{1 + \frac12\cos t} = \frac{4\pi}{\sqrt3}$. Sau một phép đổi tỉ lệ, chu kỳ thứ nhất là $1$ còn chu kỳ thứ hai thì không.
3. Đặt $v_2 = X_H$ trong @eq:hflw-level-form. Vế trái là $\omega(Y, X_H) = -dH(Y) = -1$. Vậy $|\int_S \sigma_S|$ là thời gian mà dòng cần để đi hết đường tròn, tức là chu kỳ.
:::

::: answer chk:hflw-poisson
1. Có. Móc này song tuyến tính, phản đối xứng và thỏa mãn quy tắc Leibniz. Theo @lem:hflw-jacobiator, chỉ cần thử $J$ trên $x$ và $y$. Hàm $J$ đổi dấu nếu ta đổi chỗ hai đối số, nên nó bằng $0$ nếu hai trong ba đối số bằng nhau. Hạng là $0$ trên đường thẳng $x = 0$ và là $2$ ở những chỗ khác.
2. $\eta_3' = (\nabla H \times \eta)_3 = \frac{\eta_1}{I_1}\eta_2 - \frac{\eta_2}{I_2}\eta_1 = 0$.
3. Các hàm hằng. Nếu $\pi_x$ không suy biến và $\pi_x(dC_x, dg_x) = 0$ với mọi $g$, thì $dC_x = 0$.
:::

::: answer chk:hflw-extension
1. Phép quay một góc $2\pi t$ là dòng của $-\pi|z|^2$. Lấy $H = -\pi\chi(|z|)\,|z|^2$ với một hàm cắt $\chi$ bằng $1$ với $|z| \le 2$ và bằng $0$ với $|z| \ge 3$. Ánh xạ $\varphi_H$ là ánh xạ đồng nhất ở gần $K$ và với $|z| \ge 3$. Nói chung nó không là ánh xạ đồng nhất ở giữa hai miền này, vì ở đó góc quay đi từ $2\pi$ đến $0$.
2. Tập $\varphi_t(U)$ là một hợp rời của các tập vi phôi với các hình cầu. Dạng $i_{X_t}\omega$ đóng, và theo @thm:drc-poincare-lemma nó khớp trên mỗi tập trong số đó.
3. Với $r = |z|^2$ ta có $\omega_0 = \frac12\,dr \wedge d\theta$. Cả $dr$ và $d\theta$ đều đổi dấu, nên $\psi$ giữ nguyên dạng này. Cho $\varphi_H = \psi$ trên hình vành khăn. Đĩa $|z| < 1$ là phần bị chặn của phần bù của đường tròn $|z| = 1$. Vậy $\varphi_H$ biến nó thành phần bị chặn của phần bù của $\psi(|z| = 1)$, tức là đĩa $|z| < 2$. Nhưng $\varphi_H$ giữ nguyên diện tích.
:::

## Bài tập

::: solution exr:hflw-three-fields
Ta tính $i_X\omega$ của dạng $\omega = dx \wedge dy$ với mỗi trường $X$.

- Với $(1 + \cos 2\pi y)\,\partial_x$ ta được $(1 + \cos 2\pi y)\,dy$. Dạng này đóng, và tích phân của nó trên vòng $s \mapsto (0, s)$ là $1$. Vậy trường là symplectic và không là Hamilton. Lớp là $[dy]$.
- Với $\sin(2\pi x)\,\partial_y$ ta được $-\sin(2\pi x)\,dx = d\bigl( \frac{1}{2\pi}\cos 2\pi x \bigr)$. Vậy trường là Hamilton với hàm $\frac{1}{2\pi}\cos 2\pi x$, và lớp của nó là $0$.
- Với $\sin(2\pi y)\,\partial_y$ ta được $-\sin(2\pi y)\,dx$. Vi phân của dạng này là $2\pi\cos(2\pi y)\,dx \wedge dy \ne 0$. Vậy trường không là symplectic.
:::

::: solution exr:hflw-linear-bracket
Viết $a = (a', a'')$ với các phần ứng với $q$ và $p$. Theo quy tắc 6 trong @prop:hflw-bracket-rules, $\{f_a, f_b\} = a' \cdot b'' - a'' \cdot b' = \omega_0(a, b)$. Các hằng số có móc bằng $0$ với mọi hàm. Vậy móc của $f_a + c$ và $f_b + c'$ là hằng số $\omega_0(a, b)$, và hằng số này lại thuộc không gian đó. Đồng nhất thức Jacobi đúng với mọi hàm. Một phần tử $f_a + c$ có móc bằng $0$ với mọi phần tử khác khi và chỉ khi $\omega_0(a, b) = 0$ với mọi $b$, tức là khi và chỉ khi $a = 0$. Vậy các phần tử này là các hằng số. Đại số Lie này có số chiều $2n + 1$, và các phép nâng trong @ex:hflw-translations cho thấy cùng hằng số $\omega_0(a, b)$ trong các hoán tử của chúng.
:::

::: solution exr:hflw-rotation-center
Cho $H(z) = -\frac{\alpha}{2}|z - c|^2$. Khi đó $X_H = -J_0\nabla H = \alpha J_0(z - c)$, và $J_0$ là phép nhân với $i$. Vậy dòng là $z \mapsto c + e^{i\alpha t}(z - c)$. Tại thời điểm $1$ nó là phép quay ngược chiều kim đồng hồ một góc $\alpha$ quanh $c$.
:::

::: solution exr:hflw-sphere-linear
Theo @ex:hflw-sphere-height, hàm $h(u) = \mathbf{e}_3 \cdot u$ có trường $\mathbf{e}_3 \times u$. Một phép quay $R$ giữ nguyên dạng diện tích. Vậy theo @eq:hflw-transport, hàm $u \mapsto (R\mathbf{e}_3) \cdot u$ có trường $R(\mathbf{e}_3 \times R^{-1}u) = (R\mathbf{e}_3) \times u$. Với một bội của một vectơ đơn vị, cả hai vế được nhân với cùng một số. Do đó $X_F = n \times u$. Móc là
$$ \{F, G\}(u) = dF(X_G) = n \cdot (m \times u) = (n \times m) \cdot u . $$
Vậy các hàm tuyến tính tạo thành một đại số Lie, và nó là $\mathbb{R}^3$ với tích có hướng.
:::

::: solution exr:hflw-normalization
1. Dòng xác định trường tại mỗi thời điểm, vì mỗi điểm là $\varphi_t(x)$ với một $x$ nào đó. Vậy hai dòng bằng nhau khi và chỉ khi $X_{H_t} = X_{K_t}$ với mọi $t$. Điều này nói rằng $d(H_t - K_t) = 0$.
2. Với $M$ đóng và liên thông, điều kiện là $\int_M H_t\,\omega^n = 0$ với mọi $t$. Nếu $H_t$ là một hàm bất kỳ cho dòng này, hãy trừ đi giá trị trung bình của nó, một giá trị trơn theo $t$. Hai hàm như vậy sai khác $c(t)$, và $c(t)\int_M \omega^n = 0$ cho $c = 0$. Nếu $M$ liên thông và không compact, điều kiện là $H$ có giá compact. Hai hàm như vậy sai khác $c(t)$, và $c(t)$ bằng $0$ bên ngoài một tập compact, nên $c = 0$.
:::

::: solution exr:hflw-simply-connected
Cho $\varphi_t$ là phép đẳng luân với trường $X_t$. Dạng $i_{X_t}\omega$ đóng. Tích phân của nó trên một đường cong đóng không thay đổi qua một phép đồng luân, và mỗi đường cong đóng đồng luân với một điểm. Vậy mọi tích phân bằng $0$. Theo @lem:hflw-primitive có một $H$ trơn với $dH_t = i_{X_t}\omega$, và $\varphi_t = \varphi_H^t$. Vì $M$ là đa tạp đóng, $H$ có giá compact. Vậy $\varphi_1 \in \operatorname{Ham}(M)$, và $\operatorname{Symp}_0(M) \subseteq \operatorname{Ham}(M)$. Bao hàm thức kia đúng trên mọi đa tạp đóng $M$, vì một dòng Hamilton là một phép đẳng luân qua các vi phôi symplectic.
:::

::: solution exr:hflw-casimir-symplectic
Ta có $0 = \{f, g\}(x) = df_x(X_g(x))$. Với mỗi đối vectơ tại $x$ có một hàm $g$ có vi phân này tại $x$. Dạng $\omega_x$ không suy biến, nên các vectơ $X_g(x)$ lấp đầy $T_xM$. Do đó $df_x = 0$ tại mỗi điểm, và $f$ là hằng địa phương. Các hàm có giá compact là đủ: nhân $g$ với một hàm cắt bằng $1$ ở gần $x$. Vi phân tại $x$ không thay đổi.
:::

::: solution exr:hflw-double-speed
Với $t \le \frac12$, quy tắc cuối trong @prop:hflw-group-rules với $\rho(t) = 2t$ cho hàm $2H_{2t}$. Nếu $H$ không phụ thuộc vào $t$, thì $\varphi_H \circ \varphi_H = \varphi_H^2$ là ánh xạ tại thời điểm $1$ trong dòng của $2H$. Tổng quát, ta lấy $K = H$ trong @eq:hflw-join. Hàm là $2h'(2t)\,H_{h(2t)}$ với $t \le \frac12$ và là $2h'(2t - 1)\,H_{h(2t - 1)}$ với $t \ge \frac12$. Một đáp án thứ hai là quy tắc cho tích: $H_t + H_t \circ (\varphi_H^t)^{-1}$ có dòng $\varphi_H^t \circ \varphi_H^t$.
:::

::: solution exr:hflw-dehn-twist
1. Ma trận có các phần tử nguyên và định thức $1$, nên $D$ là một vi phôi của $T^2$ giữ nguyên $dx \wedge dy$. Ta có $D^*dx = dx + dy$. Tích phân của $dx$ trên vòng $s \mapsto (0, s)$ là $0$, và tích phân của $D^*dx$ là $1$. Vậy $D^*$ không là ánh xạ đồng nhất trên $H^1(T^2)$. Một ánh xạ đẳng luân với ánh xạ đồng nhất thì tác động ở đó như ánh xạ đồng nhất, theo @thm:drc-homotopy-invariance. Vậy không có phép đẳng luân nào từ ánh xạ đồng nhất đến $D$, và thông lượng chỉ được định nghĩa cho các phép đẳng luân.
2. Hàm $H = \frac12p^2$ trên hình trụ có dòng $(q, p) \mapsto (q + tp, p)$, và tại thời điểm $1$ đây là $D$. Trên $T^2$ điểm $(q, p + 1)$ bằng $(q, p)$, nhưng ảnh của nó bị dời thêm $t$. Với $0 < t < 1$ hai ảnh này khác nhau trong $T^2$. Ngoài ra $\frac12p^2$ không tuần hoàn theo $p$.
:::

::: solution exr:hflw-half-disc
Cho $E$ là đĩa đóng đó và $E'$ là bao đóng của phần bù của nó. Cả hai có biên $C$ và có diện tích $2\pi$. Giả sử $\varphi(C) \cap C = \emptyset$. Đường cong $\varphi(C)$ liên thông, nên nó nằm trong phần trong của $E$ hoặc của $E'$. Ta có thể đổi tên hai tập, nên cho nó nằm trong phần trong của $E$. Tập liên thông $E'$ không cắt $\varphi(C)$. Vậy nó nằm trong một trong hai thành phần của $S^2 \setminus \varphi(C)$, và hai thành phần này là ảnh của các phần trong của $E$ và $E'$. Gọi thành phần này là $W$. Nó mở và có diện tích $2\pi$. Tập $W \setminus E'$ mở và có diện tích $2\pi - 2\pi = 0$. Vậy nó rỗng và $W = E'$. Khi đó tập này vừa mở vừa đóng trong mặt cầu liên thông, và điều này là không thể vì nó khác rỗng và không phải là cả mặt cầu.

Phép quay một góc $\pi$ quanh $\mathbf{e}_1$ biến chỏm $h \ge h_0$ thành $h \le -h_0$. Hai tập này rời nhau với $h_0 > 0$.
:::

::: solution exr:hflw-affine-group
Các hàm tuyến tính thỏa mãn $\{a, b\} = b$. Vậy
$$ \{f, g\} = b\,\Bigl( \frac{\partial f}{\partial a}\frac{\partial g}{\partial b} - \frac{\partial f}{\partial b}\frac{\partial g}{\partial a} \Bigr) . $$
Hạng là $2$ với $b \ne 0$ và là $0$ trên đường thẳng $b = 0$. Dạng $c\,da \wedge db$ cho $\{a, b\} = \frac1c$. Vậy với $b > 0$ dạng symplectic là $\frac1b\,da \wedge db$. Cho $C$ là một hàm Casimir. Trên các nửa mặt phẳng $b > 0$ và $b < 0$ nó là hằng theo @exr:hflw-casimir-symplectic. Đường thẳng $b = 0$ nằm trong bao đóng của cả hai. Vậy hai hằng số bằng nhau, và $C$ là hằng trên $\mathfrak{g}^*$.
:::

::: solution exr:hflw-so3-casimir
Ta có $\{C, f\}(\eta) = \eta \cdot (\nabla C \times \nabla f) = \nabla f \cdot (\eta \times \nabla C)$. Đại lượng này bằng $0$ với mọi $f$ khi và chỉ khi $\eta \times \nabla C(\eta) = 0$ với mọi $\eta$. Với $\eta \ne 0$ điều này nói rằng $\nabla C(\eta)$ là một bội của $\eta$. Điều này đúng khi và chỉ khi đạo hàm của $C$ theo mọi hướng tiếp xúc với mặt cầu đi qua $\eta$ bằng $0$. Các mặt cầu liên thông, nên điều kiện nói rằng $C$ không đổi trên mỗi mặt cầu. Khi đó $C(\eta)$ chỉ phụ thuộc vào $|\eta|$. Ngược lại, một hàm trơn không đổi trên mỗi mặt cầu thỏa mãn điều kiện.
:::

::: solution exr:hflw-conjugate
Vì $df_x \ne 0$, trường $X_f$ khác $0$ tại $x$. Theo @thm:vff-flow-box có các tọa độ $x_1, \dots, x_{2n}$ ở gần $x$ với $X_f = \partial/\partial x_1$. Cho $g = -x_1$. Khi đó
$$ \{f, g\} = -\{g, f\} = -X_fg = 1 . $$
Trên hình trụ $X_p = \partial_q$. Nếu $\{p, g\} = 1$ trên cả hình trụ, thì $\partial_qg = -1$. Nhưng tích phân của $\partial_qg$ trên đường tròn $p = 0$ là $0$. Đây là một mâu thuẫn.
:::

::: solution exr:hflw-annulus
Cho $\psi_t$ là một phép đẳng luân của $M$ qua các vi phôi symplectic với $\psi_1 = \varphi_1$, với trường $Y_t$, và với $\psi_t = \mathrm{id}$ với $|p| \ge R$. Cho $R$ lớn đến mức ta cũng có $f(p) = 0$ với $|p| \ge R$. Cho $S(t, s) = \psi_t(0, s)$ với $0 \le t \le 1$ và $|s| \le R$, và cho
$$ A = \int S^*\omega , \qquad (S^*\omega)(\partial_t, \partial_s) = \omega(Y_t, \partial_sS) , $$
với định hướng $dt \wedge ds$.

*Số $A$ chỉ phụ thuộc vào $\varphi_1$.* Hình chữ nhật đơn liên, nên $S$ có một phép nâng $\tilde S$ lên $\mathbb{R}^2$ với $\tilde S(0, s) = (0, s)$. Các đầu mút không di chuyển, nên $\tilde S(t, \pm R) = (0, \pm R)$. Ta có $\omega = -d(p\,dq)$. Theo định lý Stokes, $A$ là số đối của tích phân của $p\,dq$ trên biên của hình chữ nhật. Hai cạnh $s = \pm R$ biến thành các điểm, và trên cạnh $t = 0$ ta có $dq = 0$. Vậy
$$ A = -\int_{\tilde S(1, \cdot)} p\,dq . $$
Đường cong $\tilde S(1, \cdot)$ là phép nâng của $s \mapsto \varphi_1(0, s)$ bắt đầu tại $(0, -R)$, và chỉ có một phép nâng như vậy (@cor:covr-path-lifting).

*Hai giá trị.* Với phép đẳng luân $\varphi_t$ của bài tập, trường là $f(p)\,\partial_q$. Vậy $\omega(Y_t, \partial_sS) = f(s)$ và $A = \int f\,dp$. Với một dòng Hamilton $\varphi_H^t$ có giá compact, chọn $R$ lớn đến mức ta cũng có $H_t = 0$ với $|p| \ge R$. Khi đó
$$ \omega(X_{H_t}, \partial_sS) = \frac{\partial}{\partial s}H_t(S(t, s)) , $$
và tích phân theo $s$ là $H_t(0, R) - H_t(0, -R) = 0$. Vậy $A = 0$. Nếu $\varphi_1 \in \operatorname{Ham}(M)$, thì cả hai giá trị ứng với cùng một ánh xạ cuối, và $\int f\,dp = 0$.
:::

::: solution exr:hflw-torus-pairs
1. Mặt xuyến liên thông, nên theo @thm:darb-transitive có một $\varphi \in \mathcal{G}(T^2)$ với $\varphi(x_1) = y_1$ và $\varphi(x_2) = y_2$. Theo @thm:hflw-ham-group, nhóm $\mathcal{G}(T^2)$ nằm trong $\operatorname{Ham}(T^2)$.
2. Cho $\tau(z) = z + v$, và cho $U$ là một hợp của các đĩa nhỏ rời nhau quanh các điểm của $F$. Các ánh xạ $\varphi_t(z) = z + tv$ là các phép nhúng symplectic của $U$. Tập $\varphi_t(U)$ là một hợp rời của các đĩa, nên $i_{X_t}\omega$ khớp trên nó. Theo @thm:hflw-extension có một hàm Hamilton $H$ với $\varphi_H = \tau$ ở gần $F$. Định lý về các phép tịnh tiến nói rằng $\varphi_H$ không thể bằng $\tau$ trên cả mặt xuyến nếu $v \notin \mathbb{Z}^2$. Hàm phải đưa diện tích trở lại ở giữa các đĩa.
:::

::: solution exr:hflw-small-period
1. *Bất đẳng thức.* Chỉ cần chứng minh nó cho mỗi thành phần. Vậy cho $y$ là một hàm thực thuộc lớp $C^1$ có chu kỳ $T$ và trung bình $0$, và cho $k = \frac{2\pi}{T}$. Hàm $y(t + \frac T2) - y(t)$ đổi dấu nếu $t$ tăng thêm $\frac T2$. Vậy nó bằng $0$ tại một $t_0$ nào đó. Ta dời thời gian để $t_0 = 0$, và đặt $c = y(0) = y(\frac T2)$ và $w = y - c$. Trên các khoảng $(0, \frac T2)$ và $(\frac T2, T)$
$$ \bigl( w' - kw\cot kt \bigr)^2 = w'^2 - k^2w^2 - \frac{d}{dt}\bigl( kw^2\cot kt \bigr) . $$
Tại các đầu mút của các khoảng $w = 0$. Vậy ở đó $w^2\cot kt \to 0$, vì $w^2$ có một không điểm cấp $2$ và $\cot kt$ có một cực điểm cấp $1$. Ta lấy tích phân và được $\int_0^T w'^2 \ge k^2\int_0^T w^2$. Cuối cùng $\int_0^T w^2 = \int_0^T y^2 + Tc^2 \ge \int_0^T y^2$, vì trung bình của $y$ là $0$.

*Chu kỳ.* Cho $x(t)$ là một quỹ đạo có chu kỳ $T$, cho $s$ cố định, và cho $y(t) = x(t + s) - x(t)$. Trung bình của $y$ trên một chu kỳ là $0$, và $|y'(t)| = |X(x(t + s)) - X(x(t))| \le L|y(t)|$. Vậy
$$ \int_0^T |y|^2\,dt \le \Bigl( \frac{T}{2\pi} \Bigr)^2\int_0^T |y'|^2\,dt \le \Bigl( \frac{TL}{2\pi} \Bigr)^2\int_0^T |y|^2\,dt . $$
Nếu $TL < 2\pi$, thì $y = 0$ với mỗi $s$. Vậy $x$ là hằng, và quỹ đạo là một điểm. Do đó $T \ge 2\pi/L$. Cận này đã được biết và là tốt nhất, và bài báo [@busenbergfishermartelli1986] có một chứng minh ngắn cho các trường trong một không gian Hilbert.

2. Trường là $X_H(z) = \bigl( -\frac{2\pi i}{a_1}z_1, -\frac{2\pi i}{a_2}z_2 \bigr)$. Nó tuyến tính, và $|X_H(z)| \le \frac{2\pi}{a_1}|z|$ vì $a_1 \le a_2$. Vậy $L = \frac{2\pi}{a_1}$, và phần 1 cho $T \ge a_1$. Không có điểm cân bằng nào trên mức $H = 1$. Dòng là $z_j \mapsto e^{-2\pi it/a_j}z_j$. Đường tròn $z_2 = 0$, $\pi|z_1|^2 = a_1$ là một quỹ đạo trên mức này với chu kỳ $a_1$. Vậy cận này là tốt nhất.

3. Nếu $z_1 \ne 0$ và $z_2 \ne 0$, thì một chu kỳ $T$ thỏa mãn $T/a_1 \in \mathbb{Z}$ và $T/a_2 \in \mathbb{Z}$. Khi đó $a_1/a_2$ là thương của hai số nguyên, và điều này bị loại trừ. Vậy chỉ các đường tròn $z_2 = 0$ và $z_1 = 0$ là các quỹ đạo đóng. Có hai quỹ đạo như vậy, với các chu kỳ $a_1$ và $a_2$.
:::

::: solution exr:hflw-rigid-orbits
Cho $m = \frac12(\eta_k + \eta_{k+1})$ và $D = \eta_{k+1} - \eta_k = \delta\,\nabla H(m) \times m$. Khi đó $D$ trực giao với $m$, và $|\eta_{k+1}|^2 - |\eta_k|^2 = 2D \cdot m = 0$. Gradient $\nabla H$ là tuyến tính và đối xứng, nên $H(\eta_{k+1}) - H(\eta_k) = D \cdot \nabla H(m)$. Đại lượng này cũng bằng $0$, vì $D$ trực giao với $\nabla H(m)$. Vậy cả hai tích phân đầu chỉ thay đổi do việc làm tròn.

```go file=examples/G16/flows/flows.go region=midpoint
// Step makes one step of the implicit midpoint rule for eta' = grad H x eta.
// The equation for the new point is solved by repeated substitution, which
// converges if dt |eta| is small.
func (b Body) Step(eta Vec, dt float64) Vec {
    next := eta
    for k := 0; k < 100; k++ {
        var mid, grad Vec
        for j := range mid {
            mid[j] = (eta[j] + next[j]) / 2
            grad[j] = mid[j] / b[j]
        }
        x := Cross(grad, mid)
        old := next
        for j := range next {
            next[j] = eta[j] + dt*x[j]
        }
        if old == next {
            break
        }
    }
    return next
}
```

Phép thử đi $20000$ bước với $\delta = 0.01$ từ bốn điểm, và cả hai tích phân đầu chỉ lệch không quá $10^{-10}$. Các chu kỳ với $\varepsilon = 0.1, 0.01, 0.001$ vào khoảng $41.37$, $73.41$ và $105.32$. Chúng tăng khoảng $31.9$ nếu $\varepsilon$ được chia cho $10$. Đây là thời gian ở gần các điểm yên ngựa $\pm\mathbf{e}_2$. Các phương trình tuyến tính tại $\mathbf{e}_2$ là $\eta_1' = \frac16\eta_3$ và $\eta_3' = \frac12\eta_1$, nên khoảng cách tăng như $e^{\lambda t}$ với $\lambda = \frac{1}{\sqrt{12}}$. Một quỹ đạo đi đến gần rồi đi ra xa tại hai điểm yên ngựa, nên một hệ số $10$ tốn bốn lần thời gian $\sqrt{12}\,\log 10 = 7.98$.
:::

::: solution exr:hflw-lean-jacobi
Móc của các hàm tuyến tính $y$ và $z$ là hàm tuyến tính $y \times z$. Vậy tổng của ba móc kép là tích trong của $\eta$ với tổng của các tích có hướng kép. Mathlib có tổng này với tên `jacobi_cross`.

```lean
example (η x y z : Fin 3 → ℝ) :
    η ⬝ᵥ (x ⨯₃ (y ⨯₃ z) + y ⨯₃ (z ⨯₃ x) + z ⨯₃ (x ⨯₃ y)) = 0 := by
  rw [jacobi_cross, dotProduct_zero]
```
:::
