---
title: "Lời giải"
source: content/C8-classical-mechanics/11-perturbation-kam/solutions.md
source_hash: "c680526c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kam-opening
1. $\varphi = \varphi_0 + \nu t$ và $I' = \varepsilon\sin\varphi$. Vậy $I = I_0 + \frac\varepsilon\nu\bigl( \cos\varphi_0 - \cos(\varphi_0 + \nu t) \bigr)$ với $\nu \ne 0$, và thay đổi nhiều nhất là $2\varepsilon/\lvert\nu\rvert$ với mọi $t$. Chặn $\varepsilon t$ là tồi với $t$ lớn.
2. Ở đây $\varphi_2$ không đổi và $I_2' = \varepsilon\sin\varphi_2$ cũng không đổi. Tác dụng tăng tỉ lệ với $t$, và chặn đạt được với $\varphi_2 = \pi/2$. Vectơ tần số $(1, 0)$ là cộng hưởng.
3. Viết chuỗi theo các lũy thừa của $u = \varepsilon t$. Theo công thức Taylor theo $u$, sai số sau lũy thừa bậc $k$ nhiều nhất là $u^{k + 1}/(k + 1)!$. Với $u = 1$ và $k = 6$ giá trị này là $1/5040$. Vậy bảy số hạng là đủ.
:::

::: answer chk:kam-averaging
1. Trung bình của $\cos^2t$ là $\frac12$. Vậy $Y' = \frac12Y^2$ và $Y = 1/(1 - \tau/2)$. Nghiệm này tồn tại với $\tau < 2$, nên mỗi $T < 2$ đều được phép, với một khoảng bị chặn làm $D$.
2. Chu kỳ làm cho $G(x, t) = \int_0^tg\,ds$ bị chặn. Với $f(t) = \cos(\ln(1 + t))$ trung bình trên $[0, t]$ dao động mãi mãi. Khi đó $x(T/\varepsilon) - x(0) = \varepsilon\int_0^{T/\varepsilon}f\,dt$ không có giới hạn khi $\varepsilon \to 0$, và không phương trình lấy trung bình nào cho được nó.
3. Các cực đại của $V$ ở $\cos\psi = 2g\ell/(d\,\Omega)^2 = 2 \cdot 9.81 \cdot 0.2/9 \approx 0.436$. Vậy thanh có thể nghiêng đến khoảng $64^\circ$.
:::

::: answer chk:kam-adiabatic
1. Quỹ đạo trong mặt phẳng của $q$ và $p$ là một hình chữ nhật có các cạnh $L$ và $2v$. Vậy $I = Lv/\pi$. Nếu $L$ giảm còn một nửa thì $v$ tăng gấp đôi, và năng lượng tăng gấp bốn.
2. Đứa trẻ cử động hai lần trong mỗi lần đu. Tham số không thay đổi chậm, vì tốc độ thay đổi của nó so được với tần số của xích đu.
:::

::: answer chk:kam-small-divisors
1. Các chỉ số là $\pm(1, 0)$ và $\pm(1, -1)$, với các mẫu số $\pm1$ và $\pm(1 - \alpha)$. Vậy $S = -\sin\varphi_1 - \frac1{1 - \alpha}\sin(\varphi_1 - \varphi_2)$. Không có nghiệm với $\alpha = 1$.
2. Không. Với $z = (1, 1, -1)$ ta có $\langle z, \nu\rangle = 0$. Vậy $\nu$ là cộng hưởng.
3. Với $x_0 = A\cos s$ vế phải của bậc nhất là $r_1 = 2\nu_1A\cos s + A\sin s$. Số hạng với $\sin s$ còn lại với mỗi $\nu_1$, nên thuật toán dừng. Thật vậy các nghiệm tắt dần, và không nghiệm nào tuần hoàn.
:::

::: answer chk:kam-theorem
1. Ma trận thứ nhất là $\operatorname{diag}(1, 0)$ có định thức $0$, nên không. Ma trận thứ hai là $\operatorname{diag}(1, -1)$ có định thức $-1$, nên có.
2. Các xuyến trong $D_0$ có vectơ tần số thỏa mãn @eq:kam-diophantine với $\gamma$ và $\tau$ cố định. Các xuyến khác tồn tại ở đây chỉ vì không có nhiễu.
3. Cho $H_0'(I_*) \ne 0$. Theo định lý hàm ẩn và tính compact của đường tròn, tập mức $H = H_0(I_*)$ gần $I_*$ là một đường cong kín $I = I(\varphi)$ với $\varepsilon$ nhỏ. Trên nó $\varphi' \ne 0$, nên quỹ đạo chạy quanh cả đường cong.
:::

::: answer chk:kam-standard-map
1. $(\pi/2, 0) \mapsto (\pi, \pi/2) \mapsto (3\pi/2, \pi/2) \mapsto (3\pi/2, 0)$. Chẳng hạn, bước cuối cùng có $\sin(3\pi/2) = -1$.
2. Bánh xe quay trọn một vòng giữa hai cú kích. Tại cú kích nó luôn ở góc $\pi$, nơi $\sin q = 0$.
3. Vết là $2 - K = 2\cos\frac\pi2 = 0$, nên $K = 2$.
:::

::: answer chk:kam-resonances
1. $z = (1, -1)$, với cộng hưởng $I_1 = I_2$. Khi đó $a = 1 + 1 = 2$ và $c = 1$, và độ rộng theo $J$ là $4\sqrt{\varepsilon/2}$ sai khác $O(\varepsilon)$. Các tác dụng di chuyển dọc theo $(1, -1)$, và $I_1 + I_2$ không đổi.
2. Các cộng hưởng ở $p = 0$ và $p = 1$, cả hai với $a = 1$ và $c = 1$. Các đảo chạm nhau nếu $4\sqrt\varepsilon = 1$, nên $\varepsilon = \frac1{16}$.
3. Ma trận có thể không xác định dấu. Với $H_0 = \frac12I_1^2 - \frac12I_2^2$ và $z = (1, 1)$ ta có $a = 1 - 1 = 0$.
:::

## Lời giải

::: solution exr:kam-mean-sin
Vì $\sin^2t = \frac12 - \frac12\cos2t$, trung bình là $\frac12$. Phương trình lấy trung bình là $Y' = -\frac12Y$, nên $Y(\varepsilon t) = e^{-\varepsilon t/2}$. Nghiệm chính xác là $x(t) = e^{-\varepsilon(t/2 - \frac14\sin2t)}$. Do đó $\lvert x - Y\rvert = e^{-\varepsilon t/2}\lvert e^{\frac\varepsilon4\sin2t} - 1\rvert \le e^{\varepsilon/4} - 1$, và giá trị này nhỏ hơn $\varepsilon/2$ với $\varepsilon \le 1$.
:::

::: solution exr:kam-rotor-area
Từ $p' = p + K\sin q$ và $q' = q + p + K\sin q$ đạo hàm theo $(q, p)$ là
$$ \begin{pmatrix}1 + K\cos q & 1\\K\cos q & 1\end{pmatrix} , $$
và định thức của nó là $1$. Ánh xạ là phép trượt $(q, p) \mapsto (q, p + K\sin q)$, rồi đến phép trượt $(q, p) \mapsto (q + p, p)$. Nghịch đảo hủy chúng theo thứ tự ngược lại: $q = q' - p'$ và $p = p' - K\sin q$.
:::

::: solution exr:kam-fixed-points
Trên mặt trụ một điểm bất động cần $K\sin q = 0$ và $p' = p \in 2\pi\mathbb{Z}$. Vậy $q \in \{0, \pi\}$ và $p \in 2\pi\mathbb{Z}$. Định thức là $1$, và các trị riêng là nghiệm của $\lambda^2 - s\lambda + 1 = 0$, trong đó $s$ là vết. Tại $q = 0$ ta có $s = 2 + K > 2$. Vậy $\lambda = 1 + \frac K2 \pm \sqrt{K + \frac{K^2}4}$ là thực, dương và khác $1$, và điểm này là một điểm yên ngựa. Tại $q = \pi$ ta có $s = 2 - K$ và $\lambda = 1 - \frac K2 \pm \sqrt{\frac{K^2}4 - K}$. Với $0 < K < 4$ các trị riêng không thực và có môđun $1$, nên điểm này là eliptic. Với $K > 4$ chúng thực và âm, với tích $1$, nên điểm này là một điểm yên ngựa. Với $K = 4$ có một trị riêng kép $-1$, và ma trận không chéo hóa được.
:::

::: solution exr:kam-accelerator
Tại $q = \pi/2$ cú kích cộng $2\pi$ vào $p$. Vậy $p$ là một bội của $2\pi$ sau mỗi cú kích, và $q$ không thay đổi trên đường tròn. Sau $j$ cú kích quỹ đạo ở $(\pi/2, 2\pi j)$, và $p$ không bị chặn. Một đường tròn bất biến đi vòng quanh mặt trụ có vô hạn bản sao, tịnh tiến theo các bội của $2\pi$. Hai bản sao trong số đó sẽ kẹp điểm xuất phát, và quỹ đạo sẽ ở lại giữa chúng. Đây là một mâu thuẫn.
:::

::: solution exr:kam-kapitza
*Khẳng định 1.* Theo @eq:kam-kapitza-w và @eq:kam-kapitza,
$$ w' = \phi'' + \frac{a\,\Omega}\ell\cos\Omega t\sin\phi + \frac a\ell\sin\Omega t\cos\phi\;\phi' = \frac g\ell\sin\phi + \frac a\ell\sin\Omega t\cos\phi\;\phi' , $$
vì $d\,\Omega^2 = a\,\Omega$. Với $\phi' = w - \frac a\ell\sin\Omega t\sin\phi$ và $s = \Omega t$ đây là @eq:kam-kapitza-system. Trung bình của $\sin s$ là $0$ và trung bình của $\sin^2s$ là $\frac12$. Vậy hệ lấy trung bình theo thời gian chậm $\tau = s/\Omega = t$ là
$$ \psi' = \bar w , \qquad \bar w' = \frac g\ell\sin\psi - \frac{a^2}{2\ell^2}\sin\psi\cos\psi = -V'(\psi) . $$
Các giá trị ban đầu là $\psi(0) = \phi(0)$ và $\bar w(0) = w(0) = \phi'(0)$, vì $\sin0 = 0$. Hàm $\frac12\bar w^2 + V(\psi)$ không đổi và $V$ bị chặn, nên $\lvert\bar w\rvert \le R_0$ với một $R_0$ nào đó. Lấy $D = \mathbb{R} \times (-R_0 - 2, R_0 + 2)$ và $\rho = 1$. Trên $D$ các vế phải của @eq:kam-kapitza-system không kể thừa số $1/\Omega$, và các đạo hàm cấp một của chúng, đều bị chặn. Bây giờ @thm:kam-averaging với $\varepsilon = 1/\Omega$ cho khẳng định với $0 \le s \le T\Omega$, tức là với $0 \le t \le T$.

*Các khẳng định 2 và 3.* Cho $c = \cos\psi$ và $W(c) = \frac g\ell c + \frac{a^2}{4\ell^2}(1 - c^2)$. Khi đó $V(\psi) = W(\cos\psi)$, và $W'(c) = \frac g\ell - \frac{a^2}{2\ell^2}c$ chỉ triệt tiêu tại $c_* = 2g\ell/a^2$. Vậy $W$ tăng ngặt với $c < c_*$ và giảm ngặt với $c > c_*$. Nếu $a^2 > 2g\ell$, thì $0 < c_* < 1$. Gần $\psi = 0$ ta có $c_* < \cos\psi \le 1$, và $V$ có một cực tiểu ngặt ở nơi $\cos\psi$ lớn nhất, tại $\psi = 0$. Khi $\lvert\psi\rvert$ tăng, $V$ tăng cho đến $\cos\psi = c_*$ rồi giảm. Nếu $a^2 \le 2g\ell$, thì $c_* \ge 1$, và $W$ tăng ngặt trên $[-1, 1]$. Vậy $V$ có một cực đại ngặt tại $\psi = 0$.
:::

::: solution exr:kam-section-area
*Khẳng định 1* là @exr:kam-rotor-area.

*Khẳng định 2.* Cho $g^t$ là ánh xạ từ trạng thái tại thời điểm $0$ đến trạng thái tại thời điểm $t$, và $M(t) = Dg^t(x)$. Khi đó $M' = AM$ với
$$ A = \begin{pmatrix}H_{pq} & H_{pp}\\-H_{qq} & -H_{qp}\end{pmatrix} , $$
lấy dọc theo nghiệm. Vết của $A$ là $0$, nên $(\det M)' = 0$ và $\det M(t) = \det M(0) = 1$. Với $t = T$ đây là khẳng định.

*Khẳng định 3.* Vì $\partial H/\partial p_2 > 0$, ta có thể giải $H = E$ theo $p_2$ trên $q^2 = c$, và $(q^1, p_1)$ là các tọa độ. Vì $(q^2)' = \partial H/\partial p_2 \ne 0$, thời gian $\vartheta(x)$ của lần quay về đầu tiên là trơn theo định lý hàm ẩn. Ánh xạ quay về là $P(x) = g^{\vartheta(x)}(x)$. Với một vectơ tiếp xúc $v$ của lát cắt,
$$ DP\,v = Dg^\vartheta v + d\vartheta(v)X_H . $$
Cho $\omega = dq^1 \wedge dp_1 + dq^2 \wedge dp_2$. Số $\omega(X_H, u)$ là $\pm dH(u)$, nên nó bằng $0$ với mỗi vectơ $u$ tiếp xúc với mặt $H = E$. Các vectơ $Dg^\vartheta v$, $Dg^\vartheta w$ và $X_H$ tiếp xúc với mặt ấy. Do đó
$$ \omega(DP\,v, DP\,w) = \omega(Dg^\vartheta v, Dg^\vartheta w) = \omega(v, w) , $$
vì dòng giữ nguyên $\omega$. Trên lát cắt $dq^2 = 0$, nên ở đó $\omega$ là $dq^1 \wedge dp_1$.
:::

::: solution exr:kam-homological
Ta có $\cos\varphi_1\cos\varphi_2 = \frac12\cos(\varphi_1 + \varphi_2) + \frac12\cos(\varphi_1 - \varphi_2)$. Với $S = b\sin\langle z, \varphi\rangle$ vế trái của @eq:kam-homological là $b\langle z, \nu\rangle\cos\langle z, \varphi\rangle$, và với $S = b\cos\langle z, \varphi\rangle$ nó là $-b\langle z, \nu\rangle\sin\langle z, \varphi\rangle$. Vậy
$$ S = -\frac{\sin(\varphi_1 + \varphi_2)}{2(1 + \sqrt2)} - \frac{\sin(\varphi_1 - \varphi_2)}{2(1 - \sqrt2)} + \frac{\cos(3\varphi_1 - 2\varphi_2)}{3 - 2\sqrt2} . $$
Các hệ số có cỡ khoảng $0.21$, $1.21$ và $5.83$. Hệ số cuối là lớn nhất, vì $3 - 2\sqrt2 \approx 0.17$ là một mẫu số nhỏ. Không có nghiệm nếu $\nu_1 = -\nu_2$, $\nu_1 = \nu_2$ hoặc $3\nu_1 = 2\nu_2$.
:::

::: solution exr:kam-golden
Các nghiệm của $x^2 + x - 1$ là $\alpha$ và $\alpha' = -1 - \alpha$, với $\alpha + \alpha' = -1$ và $\alpha\alpha' = -1$. Vậy
$$ (z_1 + z_2\alpha)(z_1 + z_2\alpha') = z_1^2 - z_1z_2 - z_2^2 . $$
Đây là một số nguyên. Nó khác $0$ với $z \ne 0$, vì $\alpha$ và $\alpha'$ là vô tỉ. Vậy giá trị tuyệt đối của nó ít nhất là $1$. Ngoài ra
$$ \lvert z_1 + z_2\alpha'\rvert \le \lvert z\rvert(1 + \lvert\alpha'\rvert) = \lvert z\rvert(2 + \alpha) = \lvert z\rvert\,\frac{3 + \sqrt5}2 . $$
Do đó $\lvert z_1 + z_2\alpha\rvert \ge \frac2{3 + \sqrt5}\cdot\frac1{\lvert z\rvert} = \frac{3 - \sqrt5}2\cdot\frac1{\lvert z\rvert}$. Với $z = (1, -1)$ có dấu bằng, vì $1 - \alpha = (3 - \sqrt5)/2$. Vậy hằng số này là tốt nhất.
:::

::: solution exr:kam-duffing
*Chuỗi.* Với $s = \nu t$ phương trình là $\nu^2x_{ss} + x + \varepsilon x^3 = 0$. Bậc $0$ cho $x_0 = A\cos s$. Bậc $1$ cho
$$ x_1'' + x_1 = -2\nu_1x_0'' - x_0^3 = 2\nu_1A\cos s - A^3\bigl( \tfrac34\cos s + \tfrac14\cos3s \bigr) . $$
Số hạng với $\cos s$ triệt tiêu với $\nu_1 = \frac38A^2$. Phương trình $x_1'' + x_1 = -\frac14A^3\cos3s$ có nghiệm $\frac1{32}A^3\cos3s$. Với $x_1(0) = x_1'(0) = 0$ ta được $x_1 = \frac1{32}A^3(\cos3s - \cos s)$.

*Các chặn.* Năng lượng $\frac12x'^2 + \frac12x^2 + \frac14\varepsilon x^4$ không đổi, nên
$$ x'^2 = (A^2 - x^2)\bigl( 1 + \tfrac12\varepsilon(A^2 + x^2) \bigr) . $$
Với $x = A\sin u$ điều này cho $u'^2 = 1 + w$ với $w = \frac12\delta(1 + \sin^2u) \ge 0$. Một chu kỳ ứng với việc $u$ tăng thêm $2\pi$. Vậy $2\pi/\nu = \int_0^{2\pi}(1 + w)^{-1/2}\,du$, và $1/\nu$ là trung bình của $(1 + w)^{-1/2}$ theo $u$. Các trung bình của $\sin^2u$ và $\sin^4u$ là $\frac12$ và $\frac38$. Vậy trung bình của $w$ là $\frac34\delta$, và trung bình của $w^2$ là $\frac14\delta^2(1 + 1 + \frac38) = \frac{19}{32}\delta^2$.

Hàm $(1 + w)^{-1/2}$ là lồi. Theo bất đẳng thức Jensen $1/\nu \ge (1 + \frac34\delta)^{-1/2}$, nên $\nu \le \sqrt{1 + \frac34\delta} \le 1 + \frac38\delta$. Với chặn kia ta dùng $(1 + w)^{-1/2} \le 1 - \frac12w + \frac38w^2$ với $w \ge 0$, theo công thức Taylor. Do đó
$$ \frac1\nu \le 1 - y , \qquad y = \tfrac38\delta - \tfrac{57}{256}\delta^2 . $$
Vì $1/\nu > 0$, ta có $y < 1$, và $\nu \ge 1/(1 - y) \ge 1 + y$. Hai chặn cho $\nu = 1 + \frac38\delta + O(\delta^2)$ với tần số thật.
:::

::: solution exr:kam-rope
Với $q$ nhỏ hàm @eq:kam-rope là $-g\ell + \frac{p^2}{2\ell^2} + \frac12g\ell q^2$ sai khác các bậc cao hơn. Đường cong có năng lượng $E$ tính từ điểm thấp nhất là một elip có các bán trục $\sqrt{2E/(g\ell)}$ và $\ell\sqrt{2E}$. Diện tích của nó là $2\pi E\sqrt{\ell/g}$, nên $I = E\sqrt{\ell/g} = E/\nu$. Nếu $I$ không đổi, thì $E \propto \ell^{-1/2}$. Từ $E = \frac12g\ell q_{\max}^2$ ta được $q_{\max}^2 \propto \ell^{-3/2}$, nên $q_{\max} \propto \ell^{-3/4}$. Độ dời theo phương ngang $\ell q_{\max}$ tỉ lệ với $\ell^{1/4}$, và nó tăng theo thừa số $1.19$ khi $\ell$ tăng gấp đôi.

Sự thay đổi phải chậm so với một lần đu. Chu kỳ là $2\pi\sqrt{\ell/g}$, khoảng $2$ s với $\ell = 1$ m và $2.8$ s với $\ell = 2$ m. Trong các đơn vị của bảng, đơn vị thời gian là $\sqrt{\ell/g} \approx 0.32$ s, và $\varepsilon = 0.01$ cho $100$ đơn vị, khoảng $32$ s. Trong thời gian này tác dụng ở đó thay đổi ít hơn $1$ phần trăm. Vậy một thời gian nửa phút là tốt.
:::

::: solution exr:kam-averaging
*Một chặn cho một hàm có trung bình $0$.* Cho $h(t)$ có chu kỳ $2\pi$ và trung bình $0$, với $\lvert h\rvert \le M$. Khi đó $\lvert\int_0^th\rvert \le \pi M$ với mọi $t$. Thật vậy ta có thể lấy $0 \le t \le 2\pi$. Với $t \le \pi$ chặn là hiển nhiên, và với $t > \pi$ tích phân bằng $-\int_t^{2\pi}h$.

Cho $g = f - \bar f$ và $G(x, t) = \int_0^tg(x, s)\,ds$. Khi đó $\lvert g\rvert \le 2B$ và $\lVert\partial_xg\rVert \le 2L$, và cả hai có trung bình $0$ theo $t$. Vậy $\lvert G\rvert \le 2\pi B$ và $\lVert\partial_xG\rVert \le 2\pi L$.

*Tích phân dọc theo trung bình.* Cho $y(t) = Y(\varepsilon t)$, nên $y' = \varepsilon\bar f(y)$. Từ $\frac d{ds}G(y(s), s) = g(y(s), s) + \varepsilon\,\partial_xG\,\bar f(y(s))$ ta được với $0 \le t \le T/\varepsilon$
$$ \Bigl\lvert\int_0^tg(y(s), s)\,ds\Bigr\rvert \le 2\pi B + \varepsilon t \cdot 2\pi L \cdot B \le 2\pi B(1 + LT) . $$

*Hiệu.* Chừng nào $x(s)$ còn tồn tại và nằm trong hình cầu đóng bán kính $\rho$ quanh $y(s)$, hình cầu này là một tập con lồi của $D$, và $\lvert f(x, s) - f(y, s)\rvert \le L\lvert x - y\rvert$. Vì $x' - y' = \varepsilon\bigl( f(x, t) - f(y, t) \bigr) + \varepsilon g(y, t)$ và $x(0) = y(0)$,
$$ \lvert x(t) - y(t)\rvert \le \varepsilon L\int_0^t\lvert x - y\rvert\,ds + 2\pi B(1 + LT)\varepsilon . $$
Bất đẳng thức Gronwall (@cor:dep-gronwall-affine) cho $\lvert x(t) - y(t)\rvert \le 2\pi B(1 + LT)e^{\varepsilon Lt}\varepsilon \le C\varepsilon < \rho$.

*Nghiệm không rời đi.* Giả sử $\lvert x - y\rvert$ đạt giá trị $\rho$ lần đầu tiên tại một thời điểm $t_1 \le T/\varepsilon$. Cho đến $t_1$ ước lượng đúng, nên $\lvert x(t_1) - y(t_1)\rvert \le C\varepsilon < \rho$, một mâu thuẫn. Vậy $x$ ở lại trong hợp của các hình cầu đóng quanh các điểm $y(t)$, $0 \le t \le T/\varepsilon$. Đây là một tập con compact của $D$. Theo @thm:exu-blowup một nghiệm kết thúc trước thời điểm $T/\varepsilon$ thì rời mọi tập compact. Vậy $x$ tồn tại trên $[0, T/\varepsilon]$, và ước lượng đúng ở đó.
:::

::: solution exr:kam-adiabatic
Viết $I = \mathcal{I}(q, p, \tau)$ và $\varphi = \Phi(q, p, \tau)$, với nghịch đảo $q = Q(\varphi, I, \tau)$, $p = P(\varphi, I, \tau)$.

*Các phương trình.* Với $\tau$ đứng yên ta có $I' = 0$ và $\varphi' = \nu(I, \tau)$. Với $\tau = \varepsilon t$ có thêm các số hạng $\varepsilon\,\partial_\tau\mathcal{I}$ và $\varepsilon\,\partial_\tau\Phi$. Vậy $I' = \varepsilon g(\varphi, I, \tau)$ và $\varphi' = \nu(I, \tau) + \varepsilon h(\varphi, I, \tau)$, trong đó $g$ và $h$ trơn và có chu kỳ $2\pi$ theo $\varphi$.

*Trung bình của $g$ là $0$.* Lấy đạo hàm $\mathcal{I}(Q, P, \tau) = I$ theo $\tau$. Điều này cho $g = -\mathcal{I}_qQ_\tau - \mathcal{I}_pP_\tau$. Định thức Jacobi là $1$, nên ma trận nghịch đảo có $Q_\varphi = \mathcal{I}_p$ và $P_\varphi = -\mathcal{I}_q$. Do đó $g = P_\varphi Q_\tau - Q_\varphi P_\tau$. Điều kiện diện tích là $2\pi I = \int_0^{2\pi}PQ_\varphi\,d\varphi$ với mọi $\tau$. Lấy đạo hàm nó theo $\tau$ và tích phân từng phần:
$$ 0 = \int_0^{2\pi}(P_\tau Q_\varphi + PQ_{\varphi\tau})\,d\varphi = \int_0^{2\pi}(P_\tau Q_\varphi - P_\varphi Q_\tau)\,d\varphi = -\int_0^{2\pi}g\,d\varphi . $$

*Một biến tốt hơn.* Vậy $G(\varphi, I, \tau) = \int_0^\varphi g\,d\varphi$ có chu kỳ $2\pi$ theo $\varphi$. Đặt $J_* = I - \varepsilon G/\nu$. Vì $I'$ và $\tau'$ là $O(\varepsilon)$ và $\varphi' = \nu + O(\varepsilon)$,
$$ J_*' = \varepsilon g - \frac\varepsilon\nu\,g\,\nu + O(\varepsilon^2) = O(\varepsilon^2) . $$
Chọn $a < a'' < a'$ và $b' < b'' < b$. Trên tập compact $a'' \le I \le b''$, $0 \le \tau \le 1$ có các hằng số với $\lvert J_*'\rvert \le C_1\varepsilon^2$ và $\lvert I - J_*\rvert \le C_2\varepsilon$. Vậy chừng nào nghiệm còn ở trong tập này và $t \le 1/\varepsilon$,
$$ \lvert I(t) - I(0)\rvert \le C_1\varepsilon^2t + 2C_2\varepsilon \le (C_1 + 2C_2)\varepsilon = C\varepsilon . $$
Chọn $\varepsilon_0$ với $C\varepsilon_0 < \min(a' - a'', b'' - b')$. Khi đó nghiệm không thể đến $I = a''$ hoặc $I = b''$. Nó ở lại trong một tập compact, nên nó tồn tại cho đến thời điểm $1/\varepsilon$, và chặn đúng ở đó.
:::

::: solution exr:kam-diophantine-measure
Cố định $R > 0$, và cho $B_R$ là hình cầu bán kính $R$ quanh $0$. Với $\gamma > 0$ cho $E_\gamma$ là tập mọi $\nu \in B_R$ có $\lvert\langle z, \nu\rangle\rvert < \gamma\lvert z\rvert^{-\tau}$ với một $z \ne 0$ nào đó.

Với một $z$ các $\nu$ này nằm trong một tấm giữa hai siêu phẳng song song. Bề dày của nó là $2\gamma\lvert z\rvert^{-\tau}$ chia cho độ dài Euclid của $z$, nên nhiều nhất là $2\gamma\lvert z\rvert^{-\tau - 1}$. Phần nằm trong $B_R$ nằm trong một hình hộp xoay có các cạnh khác bằng $2R$, và thể tích của nó nhiều nhất là $2\gamma\lvert z\rvert^{-\tau - 1}(2R)^{n - 1}$.

Nếu $\lvert z\rvert = m$, thì một thành phần nào đó là $\pm m$, và các thành phần khác có nhiều nhất $2m + 1 \le 3m$ giá trị. Vậy có nhiều nhất $2n\,3^{n - 1}m^{n - 1}$ vectơ $z$ như vậy. Tổng của mọi thể tích nhiều nhất là
$$ C_R\,\gamma , \qquad C_R = 4n(6R)^{n - 1}\sum_{m = 1}^\infty m^{n - 2 - \tau} . $$
Tổng hội tụ, vì $\tau > n - 1$. Một hình hộp xoay có thể tích $v$ có thể được phủ bằng hữu hạn hình hộp có các cạnh song song với các trục và có tổng thể tích nhiều nhất là $2v$. Vậy $E_\gamma$ có một phủ đếm được gồm các hình hộp với tổng thể tích $2C_R\gamma$.

Một vectơ trong $B_R$ không thỏa mãn @eq:kam-diophantine với bất kỳ $\gamma$ nào thì nằm trong $E_\gamma$ với mỗi $\gamma > 0$. Vậy tập các vectơ này có độ đo không (@rem:mult-measure-zero). Tập đầy đủ là hợp theo $R = 1, 2, 3, \dots$. Một hợp đếm được của các tập có độ đo không có độ đo không: phủ tập thứ $k$ bằng các hình hộp có tổng thể tích $2^{-k}\eta$.
:::

::: solution exr:kam-resonance-pendulum
*Khẳng định 1.* Các phương trình Hamilton là $\varphi' = \nu(I)$ và $I' = \varepsilon cz\sin\langle z, \varphi\rangle$. Vậy $I'$ có hướng $z$, và $I = I_* + Jz$ ở lại trên đường thẳng, với $J' = \varepsilon c\sin\psi$. Cho $G(J) = H_0(I_* + Jz)$. Khi đó $\psi' = \langle z, \nu(I_* + Jz)\rangle = G'(J)$. Đây là các phương trình $\psi' = \partial\mathcal{K}/\partial J$ và $J' = -\partial\mathcal{K}/\partial\psi$ với $\mathcal{K} = G(J) + \varepsilon c\cos\psi$. Ngoài ra $G'(0) = \langle z, \nu(I_*)\rangle = 0$ và $G''(0) = a$, và công thức Taylor cho @eq:kam-pendulum.

*Khẳng định 2.* Các điểm có $J = 0$ và $\sin\psi = 0$ là các điểm cân bằng. Với $\cos\psi = \sigma = \pm1$ phần tuyến tính là $u' = aJ$, $J' = \varepsilon c\sigma u$ với độ lệch $u$ của $\psi$. Vậy $u'' = \varepsilon ac\sigma u$. Với $\sigma = -\operatorname{sign}(ac)$ đây là một dao động tử có tần số $\sqrt{\varepsilon\lvert ac\rvert}$. Ở đó $\mathcal{K}$ có một cực tiểu hoặc cực đại ngặt, vì $a$ và $-\varepsilon c\sigma$ cùng dấu. Vậy các quỹ đạo gần điểm này là các đường cong kín, và nó là một tâm. Với dấu kia điểm là một điểm yên ngựa.

*Khẳng định 3.* Ta có thể giả sử $a > 0$, vì nếu không ta lấy $-\mathcal{K}$. Điểm yên ngựa có $c\cos\psi = \lvert c\rvert$ và $J = 0$. Tập mức của $\mathcal{K}$ đi qua nó là
$$ G(J) - G(0) = \varepsilon(\lvert c\rvert - c\cos\psi) =: u , \qquad 0 \le u \le 2\varepsilon\lvert c\rvert . $$
Gần $0$ hàm $G$ lồi ngặt với cực tiểu tại $J = 0$. Vậy với $\varepsilon$ nhỏ mỗi $u > 0$ ứng với đúng một $J_+ > 0$ và một $J_- < 0$ gần $0$. Từ $G(J) - G(0) = \frac12aJ^2(1 + O(J))$ ta được $J_\pm = \pm\sqrt{2u/a} + O(u)$. Độ rộng $J_+ - J_-$ tăng theo $u$. Giá trị lớn nhất của nó ở $u = 2\varepsilon\lvert c\rvert$, phía trên tâm, và đó là $2\sqrt{4\varepsilon\lvert c\rvert/a} + O(\varepsilon) = 4\sqrt{\varepsilon\lvert c/a\rvert} + O(\varepsilon)$.
:::

::: solution exr:kam-kolmogorov
Hàm sinh cho, với các đạo hàm tại $\varphi$,
$$ I = I' + \varepsilon\Bigl( \frac{\partial X}{\partial\varphi} + \xi + \frac{\partial\langle Y, I'\rangle}{\partial\varphi} \Bigr) , \qquad \varphi' = \varphi + \varepsilon Y(\varphi) . $$
Với $\varepsilon$ nhỏ điều này xác định một ánh xạ symplectic gần ánh xạ đồng nhất. Viết $\partial_\nu = \langle\nu, \partial/\partial\varphi\rangle$ và thay $I$ vào $H$. Sai khác $O(\varepsilon^2)$, với $I'$ bị chặn,
$$ H = \langle\nu, I'\rangle + \tfrac12\langle QI', I'\rangle + \varepsilon\bigl( \partial_\nu X + \langle\nu, \xi\rangle + A \bigr) + \varepsilon\Bigl\langle\partial_\nu Y + Q\Bigl( \frac{\partial X}{\partial\varphi} + \xi \Bigr) + B, \; I'\Bigr\rangle + \varepsilon R , $$
trong đó $R = \langle QI', \partial\langle Y, I'\rangle/\partial\varphi\rangle$ là bậc hai theo $I'$.

*Chọn $X$.* Cho $\bar A$ là trung bình của $A$. Giải $\partial_\nu X = -(A - \bar A)$. Các hệ số Fourier của một hàm trơn giảm nhanh hơn mỗi lũy thừa của $\lvert z\rvert$. Vậy theo @prop:kam-homological có một nghiệm. Cùng ước lượng ấy cho các đạo hàm mọi cấp cho thấy rằng $X$ trơn.

*Chọn $\xi$ và $Y$.* Ta cần $\partial_\nu Y = -Q(\partial X/\partial\varphi + \xi) - B$. Vế trái có trung bình $0$. Vậy $\xi$ phải thỏa mãn
$$ \bar Q\xi = -\overline{Q\,\partial X/\partial\varphi} - \bar B , $$
trong đó các gạch ngang là các trung bình. Phương trình này có nghiệm vì $\bar Q$ khả nghịch, và đây là nơi duy nhất ta dùng điều đó. Khi đó $Y$ tồn tại và trơn như trên.

Bây giờ $H = E' + \langle\nu, I'\rangle + \frac12\langle QI', I'\rangle + \varepsilon R + O(\varepsilon^2)$ với $E' = \varepsilon(\bar A + \langle\nu, \xi\rangle)$. Ở đây $Q$ và $R$ là các hàm của $\varphi = \varphi' + O(\varepsilon)$. Nếu ta viết chúng thành các hàm của $\varphi'$, chỉ các số hạng bậc hai theo $I'$ thay đổi ở bậc $\varepsilon$. Vậy phần bậc hai là $\frac12\langle Q'(\varphi')I', I'\rangle$ với $Q' = Q + O(\varepsilon)$, và các số hạng không chứa $I'$ và tuyến tính theo $I'$ là $O(\varepsilon^2)$. Bước có thể được lặp lại, vì $\bar Q'$ vẫn khả nghịch với $\varepsilon$ nhỏ.
:::

::: solution exr:kam-poincare
(a) Trong các tọa độ chính tắc $\{F, H\} = \sum_j(\partial_{\varphi_j}F\,\partial_{I_j}H - \partial_{I_j}F\,\partial_{\varphi_j}H)$. Bậc $0$ cho $\langle\nu(I), \partial F_0/\partial\varphi\rangle = 0$. Vậy $F_0$ không đổi dọc theo các quỹ đạo $\varphi + t\nu(I)$. Nếu $\nu(I)$ không cộng hưởng, các quỹ đạo này trù mật trong xuyến (@prop:larn-weyl), và $\partial F_0/\partial\varphi = 0$ tại $I$ này. Ánh xạ $\nu$ là một vi phôi địa phương, và các vectơ không cộng hưởng là trù mật. Vậy các $I$ không cộng hưởng trù mật trong $D$, và do tính liên tục $\partial F_0/\partial\varphi = 0$ ở mọi nơi.

(b) Bậc $1$ cho $\langle\nu, \partial F_1/\partial\varphi\rangle - \langle\partial F_0/\partial I, \partial H_1/\partial\varphi\rangle = 0$. Hệ số Fourier có chỉ số $z$ là $i\langle z, \nu\rangle f_z - i\langle z, \partial F_0/\partial I\rangle h_z = 0$.

(c) Cho $\nu(I)$ cộng hưởng, với $\langle z, \nu(I)\rangle = 0$ và $z \ne 0$. Theo (b) và $h_z(I) \ne 0$ ta cũng có $\langle z, \partial F_0/\partial I\rangle = 0$. Vậy hai vectơ $\nu(I)$ và $\partial F_0/\partial I$ của $\mathbb{R}^2$ trực giao với cùng một vectơ $z \ne 0$, và chúng phụ thuộc tuyến tính. Do đó $\det(\partial H_0/\partial I, \partial F_0/\partial I) = 0$ tại mọi $I$ cộng hưởng. Chúng trù mật theo @prop:larn-resonant-dense, nên định thức bằng $0$ trên $D$. Vì $F_0$ và $H_0$ chỉ phụ thuộc vào $I$, $dF_0$ và $dH_0$ phụ thuộc ở mọi nơi. Vậy chuỗi $F$ không phải là một tích phân đầu thứ hai độc lập với $H$ khi $\varepsilon \to 0$.

(d) Lấy $H_1(\varphi) = \sum_{z \in \mathbb{Z}^2}e^{-\lvert z\rvert}\cos\langle z, \varphi\rangle$. Các số hạng của $z$ và $-z$ bằng nhau, nên $h_z = e^{-\lvert z\rvert} > 0$. Các hệ số giảm theo hàm mũ, nên chuỗi hội tụ với $\varphi$ phức có phần ảo nhỏ, và $H_1$ giải tích.
:::

::: solution exr:kam-compute-rotor
Hàm `Rotor` trong `examples/C8/kam` thực hiện các bước. Các hình vẽ là @fig:kam-rotor-small và @fig:kam-rotor-large. Với $K = 0.5$ giá trị $\lvert p\rvert$ lớn nhất ở giữa $1.44$ và $1.47$. Một thay đổi $10^{-9}$ của điểm xuất phát làm điểm sau $40$ cú kích thay đổi ít hơn $10^{-6}$. Với $K = 2$ giá trị $\lvert p\rvert$ lớn nhất lớn hơn $50$ trong lần chạy của chúng tôi. Sau $40$ cú kích hai quỹ đạo không còn gì chung, và khoảng cách của chúng lớn hơn $1$. Vậy giá trị của bạn sẽ khác giá trị của chúng tôi: các sai số làm tròn tác dụng như một thay đổi của điểm xuất phát. Điều trùng nhau là bức tranh nói chung, và việc $p$ trở nên lớn.
:::

::: solution exr:kam-lean
Định lý trong Mathlib cho các số nguyên $m$ và $b$ với $0 < b \le N$ và $\lvert bx - m\rvert \le 1/(N + 1)$. Ta lấy $a = -m$.

```lean
example (x : ℝ) (N : ℕ) (hN : 0 < N) :
    ∃ a b : ℤ, 0 < b ∧ b ≤ N ∧ |a + b * x| ≤ 1 / (N + 1) := by
  obtain ⟨m, b, hb, hbN, h⟩ := Real.exists_int_int_abs_mul_sub_le x hN
  refine ⟨-m, b, hb, hbN, ?_⟩
  have e : ((-m : ℤ) : ℝ) + b * x = b * x - m := by push_cast; ring
  rw [e]
  exact h
```
:::
