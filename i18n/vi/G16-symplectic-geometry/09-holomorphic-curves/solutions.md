---
title: "Lời giải"
source: content/G16-symplectic-geometry/09-holomorphic-curves/solutions.md
source_hash: "2be6cd69"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jhol-opening
1. Diện tích là $\int_{|z| < R} (1 + k^2|z|^{2k - 2}) \, ds \, dt = \pi R^2 + k\pi R^{2k}$.
2. Các độ dài giống như với $z^2$, và $u_s$, $u_t$ lại trực giao với cùng độ dài. Vậy diện tích là $3\pi$. Hình chiếu trên mặt phẳng của $w$ bây giờ có định hướng ngược lại, nên $\int_{S'} \omega_0 = \pi - 2\pi = -\pi$. Các mặt phẳng tiếp xúc của $S'$ không phải là đường thẳng phức, trừ tại $z = 0$, nên diện tích và tích phân có thể khác nhau. Đường cong biên là $(e^{i\theta}, e^{-2i\theta})$ chứ không phải đường cong biên của $S$.
3. Không. Nó là diện tích trên đĩa $|z| < 1$, nơi $|(z, z^2)|$ đến gần $\sqrt2$. Phần nằm trong hình cầu đơn vị được cho bởi $|z|^2 + |z|^4 < 1$, tức là $|z|^2 < \tau = \frac12(\sqrt5 - 1)$. Diện tích của nó là $\pi(\tau + 2\tau^2) = \pi(2 - \tau)$, khoảng $1.3820\,\pi$.
:::

::: answer chk:jhol-compatible
1. Với $-\omega$, vì $(-\omega)(v, -Jw) = \omega(v, Jw)$.
2. Hạn chế lên $K$ của một cấu trúc trong $\mathcal{J}(M, \omega)$ là hạn chế của một trường trơn. Một trường liên tục trên $K$ không nhất thiết thuộc loại này. Chẳng hạn, cho $K$ là một đĩa đóng trong một mặt và cho $J'$ liên tục nhưng không khả vi tại một điểm trong của $K$.
3. Với một ánh xạ hằng ta có thể lấy các khung hằng, nên $c_1 = 0$. Với $\zeta \mapsto \zeta^d$ ta lấy các khung của @ex:jhol-chern-numbers tại điểm $\zeta^d$. Vòng là $-\zeta^{2d}$, nên $c_1 = 2d$.
4. Nó là $0$. Khung hằng của $\mathbb{R}^{2n}$ dùng được trên cả $D_+$ lẫn $D_-$, và vòng là hằng.
:::

::: answer chk:jhol-integrable
1. Ta có $JE_2 = -E_1$ và $JE_3 = E_4$. Vậy $N_J(E_2, E_3) = [-E_1, E_4] - J[-E_1, E_3] - J[E_2, E_4] - [E_2, E_3] = -E_4$. Điều này khớp với $N_J(JE_1, E_3) = -JN_J(E_1, E_3) = -JE_3$.
2. Có. Tích của các bản đồ phức là các bản đồ phức của đa tạp tích. Dạng $\omega \oplus \omega'$ là symplectic, và cùng với $J \oplus J'$ nó cho tích trong $g_J \oplus g_{J'}$.
3. Không. Một đa tạp Kähler có một dạng symplectic, còn $S^1 \times S^3$ thì không có dạng nào (@cor:darb-no-sphere).
:::

::: answer chk:jhol-equation
1. Ta có $u_s = a + b$ và $u_t = i(a - b)$. Vậy $u_t = iu_s$ khi và chỉ khi $b = 0$. Năng lượng là $\frac12\pi(|a + b|^2 + |a - b|^2) = \pi(|a|^2 + |b|^2)$. Tích phân là $\pi$ nhân với định thức của $u$ xem như một ánh xạ tuyến tính thực, tức là $\pi(|a|^2 - |b|^2)$. Hiệu là $2\pi|b|^2$.
2. Theo @prop:jhol-energy, nó là $\int (u \circ \varphi)^*\omega = \int \varphi^*(u^*\omega) = d\,E(u)$.
3. Không. Dạng $\omega = d\lambda$, sai khác dấu, là khớp, nên @cor:jhol-constant áp dụng được.
:::

::: answer chk:jhol-minimal
1. Ta có $\omega_0(v, w) = \langle iv, w\rangle = 1$, $|v|^2 = 1$, $|w|^2 = 2$ và $\langle v, w\rangle = 0$. Vậy $|v \wedge w| = \sqrt2$. Giá trị $1$ nhỏ hơn, nên không gian sinh bởi chúng không phải là một đường thẳng phức.
2. Mỗi đường thẳng cho một đĩa có diện tích $\pi s^2$. Thương là $m\pi$.
3. Các tập $\{|u| \le s\}$ phải compact. Điều này làm cho $a(s)$ hữu hạn và tập $O$ các giá trị chính quy là mở. Nó làm cho $\{\rho \le s\}$ là một mặt compact có biên, để định lý Stokes áp dụng được. Và dòng của $\nabla\rho/|\nabla\rho|^2$ tồn tại giữa hai mức vì miền nằm giữa chúng là compact.
:::

::: answer chk:jhol-spheres
1. Điểm đó là $[0 : 1 : 1]$. Ba điểm nằm trên một đường thẳng chung chỉ khi các vectơ của chúng trong $\mathbb{C}^3$ phụ thuộc. Vậy nói chung không có đường thẳng nào.
2. Như trong chứng minh, phần trong xuyến là hằng và $\varphi$ là chỉnh hình bậc $2$. Vậy các mặt cầu là $(\varphi(\zeta), c)$, trong đó $\varphi$ là một ánh xạ chỉnh hình bậc $2$. Ví dụ, $\varphi$ có thể là thương của hai đa thức bậc hai không có không điểm chung.
3. Có. Ta chỉ cần $v$ là $J_N$-chỉnh hình với $\int v^*\omega_N = 0$, và điều này làm cho $v$ là hằng. Tính liên thông của $N$ làm cho lớp $A$ không phụ thuộc vào $c$.
:::

::: answer chk:jhol-bubbling
1. Trong giới hạn, năng lượng là $\pi + \pi\tau/(1 + \tau)$. Nó là $\frac32\pi$ với $\tau = 1$.
2. Ta có $u_\varepsilon(\sqrt\varepsilon\,\eta) = [\varepsilon\eta^2 : \varepsilon : \sqrt\varepsilon\,\eta] = [\sqrt\varepsilon\,\eta : \sqrt\varepsilon/\eta : 1]$. Trên các tập con compact của $\mathbb{C} \setminus \{0\}$, nó hội tụ tới hằng số $o = [0 : 0 : 1]$. Đây là cổ.
3. Không. Một mặt cầu trong $\mathbb{C}P^2$ có diện tích symplectic $m\pi$ với $m$ nguyên, nên mỗi mặt cầu chỉnh hình khác hằng có năng lượng ít nhất là $\pi$. Tổng các năng lượng là $2\pi$, nên nhiều nhất hai mặt cầu khác hằng.
:::

::: answer chk:jhol-moduli
1. Ở đây $n = 2$ và $c_1 = 6$, nên số chiều là $4 + 12 = 16$. Một đường cônic $[P_0 : P_1 : P_2]$ với các đa thức bậc hai có $9$ hệ số phức. Một nhân tử chung không được tính, và $2 \cdot (9 - 1) = 16$.
2. Một đường thẳng đi qua $[a]$ là một mặt phẳng phức chứa $a$. Các mặt phẳng này là các đường thẳng trong $\mathbb{C}^{n + 1}/\mathbb{C}a$, nên chúng tạo thành một $\mathbb{C}P^{n - 1}$ có số chiều thực $2n - 2$. Công thức khớp với điều này: các cặp gồm một đường thẳng và một điểm trên nó có số chiều $2n + 2(n + 1) - 6 + 2 = 4n - 2$, và việc cố định ảnh của điểm trừ đi $2n$.
3. Trên một đường các cấu trúc, các mặt cầu có thể xuất hiện hoặc biến mất theo từng cặp. Điều này giữ nguyên tính chẵn lẻ và làm thay đổi số lượng.
:::

## Bài tập

::: solution exr:jhol-planes
Mặt phẳng thứ nhất chứa $v = (1, 1)$ và $iv = (i, i)$. Nó là một đường thẳng phức, và với $v/\sqrt2$ và $iv/\sqrt2$ giá trị là $1$. Trên mặt phẳng thứ hai mọi vectơ là thực, nên $\omega_0 = 0$, và mặt phẳng là Lagrange. Trong mặt phẳng thứ ba, hai vectơ trực giao, và $(i, 2)$ có độ dài $\sqrt5$. Ta có $\omega_0((1, 0), (i, 2)) = \langle (i, 0), (i, 2)\rangle = 1$. Vậy giá trị trên một cơ sở trực chuẩn là $\frac{1}{\sqrt5}$. Nó không phải $0$ cũng không phải $\pm1$. Theo @lem:jhol-wirtinger, mặt phẳng này không phải là một đường thẳng phức, và nó không phải Lagrange.
:::

::: solution exr:jhol-cube
Trong $\mathbb{C}$, năng lượng là $\int |3\zeta^2|^2 = 9 \cdot 2\pi\int_0^R r^5 \, dr = 3\pi R^6$. Với $\omega_{\mathrm{FS}}$, ánh xạ phủ đĩa $|w| < R^3$ ba lần. Đĩa này có diện tích $\pi R^6/(1 + R^6)$ theo @ex:darb-fs-chart. Vậy năng lượng là $3\pi R^6/(1 + R^6)$. Với $R = 1$ ta được $3\pi$ và $\frac32\pi$. Khi $R \to \infty$, năng lượng thứ nhất tăng không bị chặn còn năng lượng thứ hai tiến tới $3\pi$, năng lượng của một ánh xạ hữu tỉ bậc $3$.
:::

::: solution exr:jhol-identity
Cho $f$ là một tọa độ của $u$. Nếu $f$ khác hằng, thì theo các nhận xét sau @lem:jhol-power-series nó sẽ khác hằng trên mọi tập mở khác rỗng. Vậy mỗi tọa độ là hằng. Nếu $u$ và $v$ trùng nhau trên một tập mở, thì $u - v$ là chỉnh hình và bằng $0$ ở đó, do đó bằng $0$ khắp nơi.
:::

::: solution exr:jhol-line-ball
Cho $p$ là điểm của $L$ gần $0$ nhất. Các điểm của $L$ trong hình cầu cách $p$ một khoảng nhỏ hơn $\sqrt{r^2 - \delta^2}$. Vậy $L \cap B^{2n}(r)$ là một đĩa tròn có diện tích $\pi(r^2 - \delta^2)$, và vì $L$ là một đường thẳng phức nên đây cũng là tích phân của $\omega_0$. Cận $\pi r^2$ chỉ đúng với $\delta = 0$. Với $\delta > 0$, tâm không nằm trên đường cong, mà định lý đòi hỏi điều này. Với $p$ làm tâm, định lý cho đúng diện tích này, vì hình cầu bán kính $\sqrt{r^2 - \delta^2}$ quanh $p$ nằm trong $B^{2n}(r)$: nếu $|x - p| < \sqrt{r^2 - \delta^2}$ và $x \in L$, thì $|x|^2 = \delta^2 + |x - p|^2 < r^2$.
:::

::: solution exr:jhol-surface
1. Ở gần mỗi điểm, quá trình Gram-Schmidt cho một khung trực chuẩn dương trơn $e_1, e_2$. Ở đó $Je_1 = e_2$ và $Je_2 = -e_1$, nên $J$ trơn và $J^2 = -1$. Với dạng diện tích $\theta$ ta có $\theta(e_1, e_2) = 1 = g(Je_1, e_2)$, và cả $\theta(v, w)$ lẫn $g(Jv, w)$ đều song tuyến tính và phản đối xứng. Vậy $\theta(v, w) = g(Jv, w)$. Do đó $\theta(v, Jw) = g(Jv, Jw) = g(v, w)$. Vậy $J$ tương thích với $\theta$, và $g_J = g$.
2. Phép nhân với $f$ không thay đổi các góc hay định hướng, nên $fg$ cho cùng một $J$. Ngược lại, cho $g$ và $g'$ cho cùng một $J$. Với $v \ne 0$, các vectơ $v$ và $Jv$ trực giao và có cùng độ dài đối với cả hai mêtric. Vậy $g(av + bJv, av + bJv) = (a^2 + b^2)g(v, v)$, và điều tương tự đúng với $g'$. Do đó $g' = fg$ với $f = g'(v, v)/g(v, v)$. Với một trường địa phương trơn $v$ không có không điểm, điều này cho thấy $f$ trơn và dương.
:::

::: solution exr:jhol-s6
1. Trong một bộ ba $(k, k + 1, k + 3)$, các hiệu $b - a$, $c - b$ và $a - c$ là $1$, $2$ và $4$ theo modulo $7$. Vậy với $j - i \in \{1, 2, 4\}$, đúng một bộ ba cho $e_i \times e_j$. Với $j - i \in \{3, 5, 6\}$ ta có $i - j \in \{4, 2, 1\}$, và tính phản đối xứng cho tích này. Số $\langle e_i \times e_j, e_k\rangle$ là $1$ nếu $(i, j, k)$ là một bộ ba sai khác một hoán vị vòng quanh, nó là $-1$ nếu $(j, i, k)$ là một bộ ba như vậy, và nó là $0$ trong các trường hợp khác. Vậy nó đổi dấu khi hai chỉ số đổi chỗ cho nhau, và do tính tuyến tính điều này đúng với mọi vectơ.
2. Cả hai vế là bậc hai theo $x$, nên chỉ cần chứng tỏ với các vectơ cơ sở $x$, $x'$, $y$ rằng
$$ x \times (x' \times y) + x' \times (x \times y) = \langle x, y\rangle x' + \langle x', y\rangle x - 2\langle x, x'\rangle y . $$

Cho $x = x' = e_i$. Với $y = e_i$, cả hai vế là $0$. Với $y = e_j$ và $j \ne i$, cho $e_i \times e_j = \pm e_k$. Khi đó $e_i \times e_k = \mp e_j$ theo quy tắc cho các bộ ba, và cả hai vế là $-2e_j$.

Cho $x = e_i$ và $x' = e_j$ với $i \ne j$. Với $y = e_i$, vế trái là $e_i \times (e_j \times e_i) = -e_i \times (e_i \times e_j) = e_j$, và vế phải cũng vậy. Trường hợp $y = e_j$ cũng thế. Nếu $y = \pm e_i \times e_j$, thì cả hai tích ở vế trái là $0$, vì $e_j \times y$ là một bội của $e_i$ và $e_i \times y$ là một bội của $e_j$. Vế phải cũng là $0$.

Còn lại bốn vectơ cơ sở $y$ khác, với chúng vế phải là $0$. Quy tắc không thay đổi nếu ta cộng $1$ vào mọi chỉ số. Nó cũng không thay đổi nếu ta nhân đôi chúng: $(2k, 2k + 2, 2k + 6)$ là một hoán vị vòng quanh của $(m, m + 1, m + 3)$ với $m = 2k - 1$. Hai phép toán này đưa mỗi cặp có $j - i \in \{1, 2, 4\}$ về $(1, 2)$, và khẳng định đối xứng theo $i$ và $j$. Vậy cho $i = 1$, $j = 2$. Khi đó $e_1 \times e_2 = e_4$ và $y \in \{e_3, e_5, e_6, e_7\}$.

| $y$ | $e_2 \times y$ | $e_1 \times (e_2 \times y)$ | $e_1 \times y$ | $e_2 \times (e_1 \times y)$ |
|---|---|---|---|---|
| $e_3$ | $e_5$ | $e_6$ | $e_7$ | $-e_6$ |
| $e_5$ | $-e_3$ | $-e_7$ | $e_6$ | $e_7$ |
| $e_6$ | $e_7$ | $-e_3$ | $-e_5$ | $e_3$ |
| $e_7$ | $-e_6$ | $e_5$ | $-e_3$ | $-e_5$ |

Cột thứ ba và cột thứ năm triệt tiêu nhau trong mỗi hàng.

3. Cho $|x| = 1$ và cho $y$ trực giao với $x$, tức là $y \in T_xS^6$. Khi đó $\langle x \times y, x\rangle = -\langle x \times x, y\rangle = 0$, nên $J_xy \in T_xS^6$. Theo phần 2, $J_x^2y = -y$. Trường $J$ là trơn, vì tích là song tuyến tính. Không dạng symplectic nào có thể thuần hóa nó, vì $S^6$ không có dạng symplectic nào (@cor:darb-no-sphere).
:::

::: solution exr:jhol-product
Ta có $du = (du_1, du_2)$, nên $du \circ j = J \circ du$ nói rằng $du_k \circ j = J_k \circ du_k$ với $k = 1, 2$. Đối với tensor, cho $a = (a_1, a_2)$ và $b = (b_1, b_2)$ là các vectơ tiếp xúc tại một điểm. Mở rộng $a_k$ và $b_k$ thành các trường $X_k$ và $Y_k$ trên $M_k$, và dùng $X = (X_1, X_2)$ và $Y = (Y_1, Y_2)$ trên đa tạp tích. Móc của các trường như vậy là $([X_1, Y_1], [X_2, Y_2])$, vì các trường của một nhân tử không phụ thuộc vào nhân tử kia. Vậy $N_J(a, b) = (N_{J_1}(a_1, b_1), N_{J_2}(a_2, b_2))$. Biểu thức này là $0$ với mọi $a$ và $b$ khi và chỉ khi cả hai tensor là $0$.
:::

::: solution exr:jhol-tensor
1. Theo định nghĩa và $J^2 = -1$,
$$ \begin{aligned} N_J(JX, Y) &= -[X, JY] + J[X, Y] - J[JX, JY] - [JX, Y] \\ &= -J\big( [JX, JY] - J[JX, Y] - J[X, JY] - [X, Y] \big) . \end{aligned} $$
Đây là $-JN_J(X, Y)$. Do tính phản đối xứng, $N_J(X, JY) = -N_J(JY, X) = JN_J(Y, X) = -JN_J(X, Y)$.
2. Các móc là $[J\partial_i, J\partial_j] = \sum_{k,l}\big( J^l_i\,\partial_lJ^k_j - J^l_j\,\partial_lJ^k_i \big)\partial_k$, $[J\partial_i, \partial_j] = -\sum_l \partial_jJ^l_i\,\partial_l$ và $[\partial_i, J\partial_j] = \sum_l \partial_iJ^l_j\,\partial_l$. Vậy hệ số của $\partial_k$ trong $N_J(\partial_i, \partial_j)$ là
$$ \sum_l \big( J^l_i\,\partial_lJ^k_j - J^l_j\,\partial_lJ^k_i + J^k_l\,\partial_jJ^l_i - J^k_l\,\partial_iJ^l_j \big) . $$
3. Các vectơ $v, Jv, w, Jw$ là một cơ sở của $T_xM$. Theo phần 1, $N_J(v, Jv) = -JN_J(v, v) = 0$, và cũng như vậy $N_J(w, Jw) = 0$. Hơn nữa $N_J(Jv, w) = N_J(v, Jw) = -JN_J(v, w) = 0$ và $N_J(Jv, Jw) = J^2N_J(v, w) = 0$. Vậy $N_J$ là $0$ trên mọi cặp vectơ cơ sở.
:::

::: solution exr:jhol-lagrangian
Cho $v \in L \cap JL$. Khi đó $v = Jw$ với $w \in L$, và $\omega(w, Jw) = \omega(w, v) = 0$, vì $L$ là Lagrange. Vì $\omega$ thuần hóa $J$, ta có $w = 0$ và $v = 0$. Một đường thẳng phức trong $L$ sẽ nằm trong $L \cap JL$, nên không có đường thẳng nào như vậy.

Trên $\mathbb{R}^4$, cho $J\partial_{q_1} = \partial_{q_2}$, $J\partial_{q_2} = -\partial_{q_1}$, $J\partial_{p_1} = \partial_{p_2}$ và $J\partial_{p_2} = -\partial_{p_1}$. Khi đó $J^2 = -1$. Mặt phẳng của $\partial_{q_1}$ và $\partial_{q_2}$ là Lagrange và là một đường thẳng phức. Dạng $\omega_0$ không thuần hóa $J$ này, vì $\omega_0(\partial_{q_1}, J\partial_{q_1}) = 0$.
:::

::: solution exr:jhol-coordinates
Cho $a = u_\zeta$ và $b = u_{\bar\zeta}$. Khi đó $u_s = a + b$ và $u_t = i(a - b)$. Phương trình $u_t = J(u)u_s$ là $J_0(a - b) = J(a + b)$, tức là $(J + J_0)b = -(J - J_0)a$. Tại $0$, ma trận $J + J_0$ là $2J_0$. Vậy nó khả nghịch ở gần $0$, và phương trình là $b = -Wa$ với $W = (J + J_0)^{-1}(J - J_0)$, một hàm trơn của điểm với $W(0) = 0$.

Ta có $(J - J_0)J_0 = JJ_0 + 1 = -J(J - J_0)$ và $(J + J_0)J_0 = JJ_0 - 1 = J(J + J_0)$. Đẳng thức thứ hai cho $(J + J_0)^{-1}J = J_0(J + J_0)^{-1}$. Vậy $WJ_0 = -(J + J_0)^{-1}J(J - J_0) = -J_0W$. Do đó $W$ là tuyến tính liên hợp trên $\mathbb{C}$, và $Wa = Q\bar a$ với một ma trận phức $Q$ mà các cột của nó là các giá trị của $W$ trên hai vectơ cơ sở của $\mathbb{C}^2$. Điều này cho $u_{\bar\zeta} + Q(u)\,\overline{u_\zeta} = 0$. Với $Q = 0$, nó là $u_{\bar\zeta} = 0$, tức là các phương trình Cauchy-Riemann.
:::

::: solution exr:jhol-harmonic
1. Từ $u_t = iu_s$ ta được $u_{tt} = iu_{st} = i^2u_{ss} = -u_{ss}$. Vậy $\Delta u = 0$, và điều này đúng cho phần thực và phần ảo. Khi đó $\Delta|u|^2 = 2|u_s|^2 + 2|u_t|^2 + 2\langle u, \Delta u\rangle = 4|u_s|^2$.
2. Cho $|u|$ đạt cực đại $R$ của nó tại $p$. Nếu $R = 0$ thì $u = 0$. Nếu không, cho $e = u(p)/R$, và cho $f = \sum_k u_k\bar e_k$. Hàm này là chỉnh hình với $|f| \le |u| \le R$ và $f(p) = R$. Ảnh của $f$ nằm trong đĩa bán kính $R$ và chứa một điểm biên của đĩa này, nên $f$ không phải là một ánh xạ mở. Do đó $f$ là hằng số $R$. Vì $|u| \le R$ và thành phần của $u$ dọc theo $e$ có độ dài $R$, ta được $u = Re$.
3. Cho hình cầu có tâm $c$ và bán kính $R$, và cho $v = u - c$. Hàm $|v|$ có một cực đại trên $\Sigma$ compact. Nếu nó đạt được tại một điểm biên thì $|v| \le R$. Nếu nó đạt được tại một điểm của phần trong, thì theo phần 2 $v$ là hằng trên phần trong, vốn liên thông. Do tính liên tục, nó là hằng trên $\Sigma$, và giá trị của nó là một giá trị trên $\partial\Sigma$. Vậy ta lại có $|v| \le R$.
:::

::: solution exr:jhol-torus
Như trong @lem:jhol-least-area, mặt cầu $u$ nâng được thành một ánh xạ vào $\mathbb{R}^{2n}$, và $\omega_T$ trở thành dạng khớp $\omega_0$. Vậy $\int u^*\omega_T = 0$, và $u$ là hằng theo @cor:jhol-constant. Với $J_0$, lấy mặt Riemann $\Sigma = \mathbb{C}/(L\mathbb{Z} + iL\mathbb{Z})$ và $u(\zeta) = (\zeta, 0, \dots, 0)$. Nó được xác định tốt, chỉnh hình và khác hằng. Năng lượng của nó là $L^2$.
:::

::: solution exr:jhol-critical
Cho $p \in \Sigma$, và cho $\zeta$ là một bản đồ với $\zeta(p) = 0$. Một tọa độ nào đó của $u$ khác hằng, và khi đó nó khác hằng ở gần $p$. Vậy $u = u(p) + \zeta^kh$ với $k \ge 1$ và một $h$ chỉnh hình có $h(0) \ne 0$. Đạo hàm là $u' = \zeta^{k - 1}(kh + \zeta h')$. Biểu thức trong ngoặc là $kh(0) \ne 0$ tại $p$, nên $u' \ne 0$ với mọi $\zeta \ne 0$ nhỏ. Do đó các điểm có $du = 0$ là cô lập.

Nếu $du_p \ne 0$, thì một tọa độ $f$ nào đó của $u$ có $f'(p) \ne 0$. Theo định lý hàm ngược, $f$ là đơn ánh ở gần $p$, và $u$ cũng vậy. Ánh xạ $u(\zeta) = (\zeta^2, \zeta^3)$ có $u'(0) = 0$. Nó là đơn ánh: với $\zeta \ne 0$, thương của hai tọa độ là $\zeta$, và chỉ $\zeta = 0$ đi đến $0$.
:::

::: solution exr:jhol-soap
1. Cho $X$ có giá compact trong hình cầu, và cho $\psi_t$ là dòng của nó. Theo định lý Sard có một $s < r$ sao cho giá nằm trong $B(s)$ và $|x|$ có giá trị chính quy $s$ trên $S$. Khi đó $\Sigma = \{x \in S : |x| \le s\}$ là một mặt Riemann compact có biên, và phép bao hàm $u$ của nó là chỉnh hình. Ánh xạ $\psi_t \circ u$ trùng với $u$ ở gần $\partial\Sigma$, nên nó là một ánh xạ so sánh của $u$. Theo @thm:jhol-minimal, diện tích của nó có một cực tiểu tại $t = 0$, và đạo hàm của diện tích ở đó là $0$. Với một cơ sở trực chuẩn $e_1, e_2$ của $T_xS$, các vectơ $d\psi_te_i = e_i + tD_{e_i}X + O(t^2)$ dựng nên một hình bình hành có bình phương diện tích là $1 + 2t\operatorname{div}_SX + O(t^2)$. Vậy đạo hàm của diện tích là $\int_S \operatorname{div}_SX \, dA$.
2. Cho $\varphi \colon [0, \infty) \to [0, 1]$ trơn, bằng $1$ ở gần $0$ và bằng $0$ trên $[1, \infty)$, với $\varphi' \le 0$. Với $s < r$, cho $I(s) = \int_S \varphi(|x|/s) \, dA$. Tích phân này hữu hạn, vì $S \cap \{|x| \le s\}$ là compact. Trường $X = \varphi(|x|/s)\,x$ là trơn với giá compact. Với $x^T$ là phần của $x$ tiếp xúc với $S$,
$$ \operatorname{div}_SX = 2\varphi(|x|/s) + \varphi'(|x|/s)\,\frac{|x^T|^2}{s|x|} . $$
Vì $S$ là cực tiểu, $|x^T| \le |x|$ và $\varphi' \le 0$,
$$ 2I(s) = -\int_S \varphi'(|x|/s)\,\frac{|x^T|^2}{s|x|} \, dA \le -\int_S \varphi'(|x|/s)\,\frac{|x|}{s} \, dA = s\,I'(s) . $$
Vậy $I(s)/s^2$ không giảm. Lấy một dãy các $\varphi$ như vậy tăng dần tới hàm bằng $1$ trên $[0, 1)$ và bằng $0$ ở các nơi khác. Khi đó $I(s) \to a(s)$ theo định lý hội tụ đơn điệu, nên $a(s)/s^2$ không giảm. Ở gần $0$, mặt là một đồ thị trên $T_0S$ có đạo hàm bằng $0$ tại $0$. Vậy $a(s) = \pi s^2(1 + o(1))$, và giới hạn là $\pi$.
3. Cả hai chứng minh đều cho thấy $a' \ge 2a/s$ ở một dạng nào đó. Trong @thm:jhol-monotonicity, điều này đến từ nguyên hàm $\alpha$ và độ dài của biên. Ở đây nó đến từ trường $x$, trường này làm giãn mặt, và không cần dạng symplectic nào. Chứng minh thứ hai bao gồm các mặt cực tiểu trong mỗi $\mathbb{R}^m$. Chứng minh thứ nhất cho phép các không điểm của $du$ và các đường cong không được nhúng.
:::

::: solution exr:jhol-double-line
1. Ở gần một $\zeta$ hữu hạn, các tọa độ trong bản đồ nơi tọa độ thứ ba bằng $1$ là $\varepsilon\zeta$ và $\zeta^2$. Ở gần $\infty$, cho $\eta = 1/\zeta$. Khi đó $u_\varepsilon = [\varepsilon\eta : 1 : \eta^2]$. Vậy $u_\varepsilon$ là chỉnh hình trên $S^2$. Tọa độ $\varepsilon\zeta$ xác định $\zeta$, và chỉ $\infty$ có tọa độ thứ ba bằng $0$, nên $u_\varepsilon$ là đơn ánh. Phương trình của ảnh là $x^2 = \varepsilon^2yz$. Với $0 \le \lambda \le \varepsilon$, các ánh xạ $[\lambda\zeta : \zeta^2 : 1]$ nối $u_\varepsilon$ với $u_0(\zeta) = [0 : \zeta^2 : 1]$. Ánh xạ này phủ đường thẳng $x = 0$ hai lần và có năng lượng $2\pi$ theo @ex:jhol-rational. Vậy $E(u_\varepsilon) = 2\pi$.
2. Trong cả hai bản đồ, các tọa độ của $u_\varepsilon$ là các đa thức theo $\varepsilon$ và $\zeta$, hoặc theo $\varepsilon$ và $\eta$. Vậy $u_\varepsilon \to u_0$ cùng với mọi đạo hàm, đều trên $|\zeta| \le 1$ và trên $|\eta| \le 1$. Năng lượng của giới hạn là $2\pi$, nên không có gì tập trung lại. Điều bị mất đi là tính đơn ánh: $u_0$ nhận mỗi giá trị hai lần trừ tại $0$ và $\infty$, và ở đó $du_0 = 0$. Phương trình $x^2 = 0$ ghi nhớ đường thẳng kép, còn tập $\{x = 0\}$ thì không.
:::

::: solution exr:jhol-rational-curves
1. Viết $F = (P_0, P_1, P_2)$. Ở gần một $\zeta_0$ hữu hạn, có một $k$ với $P_k(\zeta_0) \ne 0$, và hai thương còn lại là chỉnh hình. Ở gần $\infty$, ta chia $F$ cho $\zeta^d$ và được các đa thức theo $\eta = 1/\zeta$ không đồng thời bằng $0$ tại $\eta = 0$. Vậy $u$ là chỉnh hình.

Cho $G$ là một bộ ba khác như trong bài tập. Ta nối $F$ và $G$ bằng $F_\lambda = (1 - \lambda)F + \lambda G$ với $\lambda \in \mathbb{C}$, và đọc các giá trị tại $\infty$ sau khi chia cho $\zeta^d$. Nếu $F(\zeta)$ và $G(\zeta)$ phụ thuộc với vô hạn $\zeta$, thì các đa thức $P_iR_j - P_jR_i$ là $0$, trong đó $G = (R_0, R_1, R_2)$. Khi đó $F$ và $G$ cho cùng một ánh xạ. Nếu không, $F_\lambda(\zeta) = 0$ chỉ có thể xảy ra với hữu hạn $\zeta$, và với mỗi giá trị đó chỉ với nhiều nhất một $\lambda$, vì $F(\zeta)$ và $G(\zeta)$ khác $0$. Vậy một đường từ $0$ đến $1$ trong $\mathbb{C}$ có thể tránh các $\lambda$ này, và hai ánh xạ đồng luân.

Do đó $u$ có năng lượng và số $c_1$ của $\zeta \mapsto [\zeta^d : 1 : 0]$. Đây là hợp thành của một đường thẳng với $\zeta \mapsto \zeta^d$. Năng lượng của nó là $d\pi$ theo @ex:jhol-rational. Với các khung của @ex:jhol-chern-numbers tại điểm $\zeta^d$, định thức là $-\zeta^{3d}$, nên $c_1 = 3d$.

2. Các bộ ba có $3(d + 1)$ hệ số phức, và một nhân tử chung không làm thay đổi $u$. Vậy các ánh xạ có $3d + 2$ tham số. Các ánh xạ Möbius có $3$ tham số, và còn lại $3d - 1$. Theo @eq:jhol-dimension, số chiều thực kỳ vọng không kể tham số hóa là $4 + 6d - 6 = 2(3d - 1)$. Hai số này khớp nhau. Đây là một phép đếm tham số. Nó không chứng minh rằng với một cấu trúc $J$ khác, không gian các mặt cầu là một đa tạp.

3. Phép đếm gợi ý $3d - 1$ điểm, tức là $2$ điểm với $d = 1$ và $5$ điểm với $d = 2$. Chứng minh là một việc riêng.

*Hai điểm.* Với $d = 1$ ta có $F = \zeta a + b$. Các vectơ $a$ và $b$ độc lập, vì $b = ca$ sẽ cho không điểm chung $-c$, và $a = 0$ bị loại trừ. Vậy ảnh là một đường thẳng, và mỗi đường thẳng đều xuất hiện. Theo @prop:jhol-lines, đúng một đường thẳng đi qua hai điểm.

*Năm điểm.* Một đường cônic là tập không điểm của một dạng toàn phương $q \ne 0$ trên $\mathbb{C}^3$. Các dạng như vậy có $6$ hệ số, và mỗi điểm cho một phương trình tuyến tính. Vậy có một dạng $q \ne 0$ bằng $0$ tại năm điểm $p_1, \dots, p_5$. Giả sử có hai dạng như vậy độc lập với nhau. Cho $\ell$ là đường thẳng đi qua $p_1$ và $p_2$, và cho $r$ là một điểm thứ ba của $\ell$. Một tổ hợp $q' \ne 0$ nào đó của hai dạng bằng $0$ tại $r$. Trên $\ell$, dạng $q'$ là bậc hai theo hai biến và có ba không điểm, nên nó bằng $0$ trên $\ell$. Do đó $q' = l\,l'$ với các dạng tuyến tính $l$, $l'$, trong đó $\ell = \{l = 0\}$. Các điểm $p_3, p_4, p_5$ không nằm trên $\ell$, nên chúng nằm trên đường thẳng $l' = 0$, trái với giả thiết. Vậy $q$ là duy nhất sai khác một nhân tử.

Nếu ma trận của $q$ có định thức bằng $0$, thì $q$ sẽ là tích của hai dạng tuyến tính, và một trong hai đường thẳng sẽ chứa ba trong số các điểm. Vậy $q$ không suy biến, và một phép đổi tọa độ tuyến tính biến nó thành $xy - z^2$. Đường cônic $xy = z^2$ là ảnh của $[\zeta^2 : 1 : \zeta]$: một điểm có $y \ne 0$ có dạng $[z^2 : 1 : z]$, và $y = 0$ cho $[1 : 0 : 0]$, giá trị tại $\infty$. Phép đổi tuyến tính biến ánh xạ này thành một bộ ba đa thức có bậc nhiều nhất là $2$ như trong bài tập.
:::

::: solution exr:jhol-hyperbola
Ánh xạ là $u(\zeta) = (\zeta, \varepsilon/\zeta)$ với $|u'|^2 = 1 + \varepsilon^2|\zeta|^{-4}$. Điều kiện $|\zeta|^2 + \varepsilon^2|\zeta|^{-2} < 1$ nghĩa là $\tau_- < |\zeta|^2 < \tau_+$ với $\tau_\pm = \frac12(1 \pm \sqrt{1 - 4\varepsilon^2})$. Với $|\zeta| = e^\sigma$, diện tích là
$$ 2\pi\int_{\sigma_-}^{\sigma_+} \big( e^{2\sigma} + \varepsilon^2e^{-2\sigma} \big) \, d\sigma , \qquad \sigma_\pm = \frac12\log\tau_\pm . $$
Một nguyên hàm của hàm dưới dấu tích phân là $\frac12(e^{2\sigma} - \varepsilon^2e^{-2\sigma})$. Vì $\tau_+\tau_- = \varepsilon^2$, tích phân là $\pi\big( (\tau_+ - \tau_-) - (\tau_- - \tau_+) \big) = 2\pi\sqrt{1 - 4\varepsilon^2}$.

| $\varepsilon$ | Simpson, $200$ khoảng | $2\pi\sqrt{1 - 4\varepsilon^2}$ |
|---|---|---|
| $0.1$ | $6.156239$ | $6.156239$ |
| $0.01$ | $6.281929$ | $6.281929$ |
| $0.001$ | $6.283174$ | $6.283173$ |

Hiệu nhỏ hơn $10^{-6}$ trong mỗi hàng. Giới hạn là $2\pi$, diện tích của hai đĩa là giao của các đường thẳng $x = 0$ và $y = 0$ với hình cầu. Hàm `Neck` trong `examples/G16/curves` thực hiện phép tính này, với $\sigma$ được dời đi $\frac12\log\varepsilon$.
:::

::: solution exr:jhol-lean
Cho $m_{ij} = v_iw_j - v_jw_i$. Đồng nhất thức Lagrange nói rằng vế phải là tổng của sáu bình phương $m_{ij}^2$ với $i < j$, và vế trái là $(m_{02} + m_{13})^2$. Vì $m_{01}m_{23} - m_{02}m_{13} + m_{03}m_{12} = 0$, hiệu của hai vế là $(m_{01} - m_{23})^2 + (m_{03} - m_{12})^2$. Hiệu này lớn hơn hoặc bằng $0$. Chương trình chỉ cần hai bình phương này làm gợi ý.

```lean
example (v w : Fin 4 → ℝ) :
    (v 0 * w 2 + v 1 * w 3 - v 2 * w 0 - v 3 * w 1) ^ 2 ≤
      (∑ i, v i ^ 2) * (∑ i, w i ^ 2) - (∑ i, v i * w i) ^ 2 := by
  simp only [Fin.sum_univ_four]
  linarith [sq_nonneg (v 0 * w 1 - v 1 * w 0 - (v 2 * w 3 - v 3 * w 2)),
    sq_nonneg (v 0 * w 3 - v 3 * w 0 - (v 1 * w 2 - v 2 * w 1))]
```
:::
