---
title: "Lời giải"
source: content/C8-classical-mechanics/01-newton-two-body/solutions.md
source_hash: "17d83258"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nwtn-opening
1. Cả hai đều không. Ánh xạ $(t, \mathbf{x}) \mapsto (2t, \mathbf{x})$ nhân đôi mỗi khoảng thời gian. Ánh xạ $(t, \mathbf{x}) \mapsto (t, \mathbf{x} + (t^2, 0, 0))$ giữ các khoảng thời gian và khoảng cách của các sự kiện đồng thời, nhưng nó không afin, nên nó không có dạng @eq:nwtn-galilean.
2. Chỉ khi $\mathbf{u} = \mathbf{0}$. Áp dụng phép tịnh tiến trước rồi đến chuyển động đều cho $(t + 1, \mathbf{x} + \mathbf{u}(t + 1))$. Thứ tự ngược lại cho $(t + 1, \mathbf{x} + \mathbf{u}t)$.
3. Không. Theo @ex:nwtn-inertia, lực lên một điểm duy nhất là $\mathbf{0}$ trong mọi hệ quy chiếu quán tính. Lực $-\mathbf{x}$ cần một vật thứ hai tại gốc tọa độ, và khi đó hệ gồm một điểm không kín.
:::

::: answer chk:nwtn-energy
1. $\mathbf{X} = (1 \cdot (0, 0, 0) + 3 \cdot (4, 0, 0))/4 = (3, 0, 0)$.
2. $U = x^2/2 + 2y^2$, vì $-\nabla U = (-x, -4y, 0)$. Năng lượng là $E = \frac12 \cdot 1 + U(1, 0, 0) = 1$.
3. Không. Trường $(P, Q) = (-y, x)$ có $\partial Q/\partial x - \partial P/\partial y = 2 \ne 0$, nên nó không phải là một gradient. Trên đường tròn, vận tốc là $s(-y, x, 0)$ với tốc độ $s > 0$, nên $T' = \mathbf{F} \cdot \mathbf{x}' = s(x^2 + y^2) = s > 0$. Động năng tăng, một lượng $2\pi$ trong mỗi vòng theo @eq:nwtn-work.
:::

::: answer chk:nwtn-one-degree
1. Một chuyển động với năng lượng $E > 0$ quay lại tại $\pm\sqrt{E}$, và @eq:nwtn-period cho $T = \sqrt4 \int_{-\sqrt E}^{\sqrt E} dx/\sqrt{E - x^2} = 2\pi$, với mọi biên độ.
2. Nó quay lại nơi $x^4/4 = 1/4$, tại $x = \pm 1$, nơi $U'(\pm1) = \pm1 \ne 0$. Theo @eq:nwtn-period và tính đối xứng, $T = \sqrt2 \cdot 2 \int_0^1 dx/\sqrt{(1 - x^4)/4} = 4\sqrt2 \int_0^1 dx/\sqrt{1 - x^4} = 7.416299$. @exr:nwtn-quartic tìm giá trị này ở dạng đóng.
3. $K(k) \to \infty$, theo @exr:nwtn-pendulum-elliptic. Vậy các dao động gần đường phân lưu mất thời gian ngày càng dài. Trên đường phân lưu, con lắc không bao giờ đến được vị trí thẳng đứng lên trên: vị trí đó là một điểm cân bằng, và theo @thm:exu-picard-lindelof không nghiệm nào khác gặp nó tại một thời điểm hữu hạn.
:::

::: answer chk:nwtn-central
1. $\mathbf{M} = (2, 0, 0) \times (0, 0.5, 0.5) = (0, -1, 1)$. Chuyển động nằm trong mặt phẳng $-y + z = 0$, tức là $y = z$, theo @prop:nwtn-central-planar.
2. Diện tích là $\pi ab = 8.995992$, được quét với tốc độ $M/(2m) = 0.6$, nên thời gian là $14.99332$, tức chu kỳ $T$.
3. $U_{\mathrm{eff}} = -1/r + 1/(2r^2)$ có $U_{\mathrm{eff}}' = 1/r^2 - 1/r^3$, triệt tiêu tại $r = 1$. Quỹ đạo tròn ở đó có $E = U_{\mathrm{eff}}(1) = -1/2$.
:::

::: answer chk:nwtn-two-body
1. $\mu = 1/2$. Theo @eq:nwtn-bodies, $\mathbf{x}_1 = \mathbf{x}/2$ và $\mathbf{x}_2 = -\mathbf{x}/2$.
2. Vật nhẹ ở $-\frac34\mathbf{x}$, và $\lvert\mathbf{x}\rvert \le r_{\max} = 18/7$. Vậy khoảng cách lớn nhất của nó là $\frac34 \cdot \frac{18}{7} = 27/14 = 1.928571$.
3. Với $\mu = 1/2$ và $U' = 1/r^2$, @eq:nwtn-relative cho $\mathbf{x}'' = -2\mathbf{x}/\lvert\mathbf{x}\rvert^3$. Với $m_1 = 2$, $\mu = 2/3$ và $\mathbf{x}'' = -\frac32 \mathbf{x}/\lvert\mathbf{x}\rvert^3$.
:::

::: answer chk:nwtn-kepler
1. $p = 1$, $e = \sqrt{1 - 1} = 0$, $a = 1/(2 \cdot 0.5) = 1$ và $T = 2\pi$. Quỹ đạo là đường tròn đơn vị.
2. $r_{\min} = a(1 - e) = 0.1a = 0.5$, nên $a = 5$, $r_{\max} = a(1 + e) = 9.5$ và $T = 2\pi \cdot 5^{3/2} = 70.248$.
3. Đường tròn có $a = 2$ và $T = 2\pi \cdot 2^{3/2} = 17.772$. Quỹ đạo kia có $E = 0.845 - 1 = -0.155$, nên $a = 1/0.31 = 3.2258$ và $T = 36.403$. Chu kỳ thứ hai dài hơn, vì $T$ tăng theo $a$.
:::

::: answer chk:nwtn-runge-lenz
1. $\mathbf{M} = (0, 0, 1)$ và $\mathbf{x}' \times \mathbf{M} = (0, 1, 0) \times (0, 0, 1) = (1, 0, 0)$, nên $\mathbf{A} = \mathbf{0}$. Theo @cor:nwtn-orbit-from-a, quỹ đạo là đường tròn $r = p = 1$.
2. $\mathbf{M} = (0, 0, 1.6)$ và $\mathbf{x}' \times \mathbf{M} = (2.56, 0, 0)$, nên $\mathbf{A} = (1.56, 0, 0)$ và $e = 1.56$, một đường hypebol.
3. Không. Chuyển động $\mathbf{x} = (\alpha\cos\omega t, \beta\sin\omega t, 0)$ với $\omega = \sqrt2$ là nghiệm của $\mathbf{x}'' = -2\mathbf{x}$, và $\mathbf{M} = \alpha\beta\omega\mathbf{e}_3$. Khi đó $\mathbf{x}' \times \mathbf{M} = \alpha\beta\omega^2(\beta\cos\omega t, \alpha\sin\omega t, 0)$. Tại $t = 0$ vectơ là $(\alpha\beta^2\omega^2 - k, 0, 0)$, và tại $\omega t = \pi/2$ nó là $(0, \alpha^2\beta\omega^2 - k, 0)$. Cả hai chỉ triệt tiêu nếu $\alpha = \beta$. Vậy với $\alpha \ne \beta$, không $k$ nào làm cho nó không đổi.
:::

::: answer chk:nwtn-kepler-equation
1. $u = \pi$, vì $\pi - e\sin\pi = \pi$, và nghiệm là duy nhất theo @prop:nwtn-kepler-unique. Điểm là $(-a(1 + e), 0)$, điểm xa nhất, với $r = a(1 + e)$.
2. Theo các tính đối xứng của @prop:nwtn-kepler-unique và @ex:nwtn-kepler-quarter, $u(-\pi/2) = -1.975289$ và $u(5\pi/2) = 2\pi + 1.975289 = 8.258475$.
3. Tại $t_0 + T/2$, $\ell = nT/2 = \pi$. Theo phần 1, $u = \pi$, điểm xa nhất.
:::

## Bài tập

::: solution exr:nwtn-center-of-mass
Khối lượng tổng cộng là $6$. Vậy $\mathbf{X}(0) = (1 \cdot (0, 0, 0) + 2 \cdot (3, 0, 0) + 3 \cdot (0, 2, 0))/6 = (1, 1, 0)$ và $\mathbf{P} = (1, 0, 0) + (0, 2, 0) + (0, 0, 3) = (1, 2, 3)$. Trong một hệ kín, các nội lực đi theo từng cặp, nên @prop:nwtn-momentum cho
$$ \mathbf{X}(t) = (1, 1, 0) + \frac{t}{6}(1, 2, 3) = \Bigl(1 + \frac{t}{6}, \ 1 + \frac{t}{3}, \ \frac{t}{2}\Bigr) . $$
:::

::: solution exr:nwtn-escape-speed
Theo @ex:nwtn-escape, $v_{\mathrm{esc}} = \sqrt{2k/(mr)} = \sqrt{1/2} = 0.707107$. Điểm xuất phát với tốc độ $1$ có $E = \frac12 - \frac14 = \frac14 > 0$, nên quỹ đạo của nó là một đường hypebol và $r \to \infty$. Khi đó $\frac12 v^2 = E + 1/r \to E$, nên tốc độ tiến đến $v_\infty = \sqrt{2E} = 0.707107$. Tổng quát, $v_\infty^2 = v^2 - v_{\mathrm{esc}}^2$.
:::

::: solution exr:nwtn-circular-energy
Theo @ex:nwtn-circular, $k/r_0^2 = M^2/(mr_0^3)$, và $v = M/(mr_0)$. Vậy $mv^2 = M^2/(mr_0^2) = k/r_0$, và động năng là $\frac12 mv^2 = k/(2r_0)$. Khi đó $E = k/(2r_0) - k/r_0 = -k/(2r_0) = U/2$, và động năng là $E - U = -E$.
:::

::: solution exr:nwtn-equal-masses
Theo @eq:nwtn-relative-gravity, $\mathbf{x} = \mathbf{x}_1 - \mathbf{x}_2$ chuyển động theo $\mathbf{x}'' = -2Gm\,\mathbf{x}/\lvert\mathbf{x}\rvert^3$. Với $\mathbf{X} = \mathbf{0}$, @eq:nwtn-bodies cho $\mathbf{x}_1 = \mathbf{x}/2$ và $\mathbf{x}_2 = -\mathbf{x}/2$, nên $\mathbf{x}$ chạy trên một đường tròn bán kính $2R$. Theo @prop:nwtn-third-law với $a = 2R$ và $m_1 + m_2 = 2m$,
$$ T = 2\pi\sqrt{\frac{(2R)^3}{2Gm}} = 4\pi\sqrt{\frac{R^3}{Gm}} . $$
:::

::: solution exr:nwtn-central-planar
Trường được xác định trên $\mathbb{R}^3 \setminus \{\mathbf{0}\}$, nên $\mathbf{x}(t) \ne \mathbf{0}$, và $r = \lvert\mathbf{x}\rvert$ là $C^1$ với $r' = \mathbf{x} \cdot \mathbf{x}'/r$. Theo (A1, @exr:double-cross), $\mathbf{x} \times (\mathbf{x} \times \mathbf{x}') = (\mathbf{x} \cdot \mathbf{x}')\mathbf{x} - r^2\mathbf{x}'$. Vế trái là $\mathbf{0}$, vì $\mathbf{x} \times \mathbf{x}' = \mathbf{M}/m = \mathbf{0}$. Vậy $\mathbf{x}' = (\mathbf{x} \cdot \mathbf{x}')\mathbf{x}/r^2$. Đặt $\mathbf{w} = \mathbf{x}/r$. Khi đó
$$ \mathbf{w}' = \frac{\mathbf{x}'}{r} - \frac{(\mathbf{x} \cdot \mathbf{x}')\mathbf{x}}{r^3} = \mathbf{0} . $$
Vậy $\mathbf{w}$ là một vectơ đơn vị không đổi, và $\mathbf{x}(t) = r(t)\mathbf{w}$ nằm trên đường thẳng qua $\mathbf{0}$ theo hướng $\mathbf{w}$.
:::

::: solution exr:nwtn-third-law
Cho $M > 0$ và $E < 0$. Quỹ đạo là đường elip $r = p/(1 + e\cos(\theta - \theta_0))$, và theo @eq:nwtn-m-polar góc tăng. Trạng thái $(\mathbf{x}, \mathbf{x}')$ là một hàm của $\theta$, vì $r = r(\theta)$ và $\theta' = M/(mr^2)$. Vậy chuyển động lặp lại đúng khi $\theta$ đã tăng $2\pi$, và trong một chu kỳ $T$, đoạn thẳng quét toàn bộ đường elip một lần. Theo @cor:nwtn-areal, $\pi ab = MT/(2m)$. Với $b = \sqrt{ap}$ và $M = \sqrt{mkp}$ theo @eq:nwtn-p-e,
$$ T = \frac{2\pi m a\sqrt{ap}}{\sqrt{mkp}} = 2\pi\sqrt{\frac{ma^3}{k}} . $$
:::

::: solution exr:nwtn-hyperbola
Ở đây $m = k = 1$, $E = 1.28 - 1 = 0.28$, $M = 1.6$, $p = 2.56$ và $e = \sqrt{1 + 2 \cdot 0.28 \cdot 2.56} = \sqrt{2.4336} = 1.56$. Ở xa, $\frac12 v^2 \to E$, nên $v_\infty = \sqrt{0.56} = 0.748331$, và tham số va chạm là $M/v_\infty = 2.138090$.

Quỹ đạo là $r = 2.56/(1 + 1.56\cos\theta)$ với $\lvert\theta\rvert < \theta_\infty$, trong đó $\cos\theta_\infty = -1/1.56$, nên $\theta_\infty = 2.266630$. Khi $r \to \infty$, phần $r\theta' = M/(mr)$ của vận tốc trong @eq:nwtn-polar-velocity tiến đến $0$, nên vận tốc chỉ dọc theo $\pm\mathbf{e}_r$. Điểm đi vào theo hướng $-\mathbf{e}_r(-\theta_\infty) = \mathbf{e}_r(\pi - \theta_\infty)$ và đi ra theo $\mathbf{e}_r(\theta_\infty)$. Góc giữa chúng là $\chi = 2\theta_\infty - \pi$, nên $\sin(\chi/2) = -\cos\theta_\infty = 1/e$. Ở đây $\chi = 1.391668$, tức $79.7367°$.
:::

::: solution exr:nwtn-virial
Gọi $T = \frac12 m\lvert\mathbf{x}'\rvert^2$ là động năng. Khi đó
$$ (m\,\mathbf{x} \cdot \mathbf{x}')' = m\lvert\mathbf{x}'\rvert^2 + \mathbf{x} \cdot m\mathbf{x}'' = 2T - k\frac{\mathbf{x} \cdot \mathbf{x}}{\lvert\mathbf{x}\rvert^3} = 2T + U . $$
Vế trái là đạo hàm của một hàm tuần hoàn, nên trung bình của nó trên một chu kỳ là $0$. Do đó $2\langle T \rangle + \langle U \rangle = 0$. Cùng với $\langle T \rangle + \langle U \rangle = E$, điều này cho $\langle U \rangle = 2E$ và $\langle T \rangle = -E$. Với quỹ đạo xuyên suốt, $\langle U \rangle = -0.56$ và $\langle T \rangle = 0.28$.
:::

::: solution exr:nwtn-galilean-dimension
Áp dụng $g' = g(s', \mathbf{u}', \mathbf{b}', R')$ rồi $g = g(s, \mathbf{u}, \mathbf{b}, R)$:
$$ g(g'(t, \mathbf{x})) = (t + s + s', \ RR'\mathbf{x} + (R\mathbf{u}' + \mathbf{u})t + R\mathbf{b}' + \mathbf{u}s' + \mathbf{b}) . $$
Vậy tích có các tham số $(s + s', \mathbf{u} + R\mathbf{u}', \mathbf{b} + R\mathbf{b}' + \mathbf{u}s', RR')$. Nghịch đảo trong chứng minh của @prop:nwtn-galilean-structure là $(t - s, R^{\mathsf T}\mathbf{x} - R^{\mathsf T}\mathbf{u}t + R^{\mathsf T}(\mathbf{u}s - \mathbf{b}))$, với các tham số $(-s, -R^{\mathsf T}\mathbf{u}, R^{\mathsf T}(\mathbf{u}s - \mathbf{b}), R^{\mathsf T})$.

Theo @prop:nwtn-galilean-structure, ánh xạ tham số từ $\mathbb{R} \times \mathbb{R}^3 \times \mathbb{R}^3 \times O(3)$ lên nhóm là một song ánh. Theo (G4, @prop:sie-orthogonal-group) với $n = 3$, $O(3)$ là một đa tạp có số chiều $3$. Vậy nhóm, với cấu trúc được chuyển sang, là một đa tạp có số chiều $1 + 3 + 3 + 3 = 10$. Các công thức trên là đa thức theo các thành phần của các tham số, nên phép nhân và phép nghịch đảo là trơn.
:::

::: solution exr:nwtn-quartic
Chuyển động quay lại tại $\pm1$, và @eq:nwtn-period cùng tính đối xứng cho $T = 4\sqrt2\int_0^1 dx/\sqrt{1 - x^4}$, như trong @chk:nwtn-one-degree. Viết $1 - x^4 = (1 - x^2)(1 + x^2)$ và đặt $x = \cos\varphi$, $0 \le \varphi \le \pi/2$. Khi đó $dx = -\sin\varphi \, d\varphi$ và $\sqrt{1 - x^2} = \sin\varphi$, nên
$$ \int_0^1 \frac{dx}{\sqrt{1 - x^4}} = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 + \cos^2\varphi}} = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{2 - \sin^2\varphi}} = \frac{1}{\sqrt2} K\Bigl(\frac{1}{\sqrt2}\Bigr) . $$
Vậy $T = 4K(1/\sqrt2)$. Vì $\sin(\pi/4) = 1/\sqrt2$, đây là $T(\pi/2) = 7.416299$ của @prop:nwtn-pendulum-period.
:::

::: solution exr:nwtn-runge-lenz
Đặt $r = \lvert\mathbf{x}\rvert$, nên $r' = \mathbf{x} \cdot \mathbf{x}'/r$. Theo @prop:nwtn-central-planar, $\mathbf{M}$ không đổi, nên $(\mathbf{x}' \times \mathbf{M})' = \mathbf{x}'' \times \mathbf{M}$. Với $\mathbf{x}'' = -k\mathbf{x}/(mr^3)$ và (A1, @exr:double-cross),
$$ \mathbf{x}'' \times \mathbf{M} = -\frac{k}{r^3}\,\mathbf{x} \times (\mathbf{x} \times \mathbf{x}') = -\frac{k}{r^3}\bigl((\mathbf{x} \cdot \mathbf{x}')\mathbf{x} - r^2\mathbf{x}'\bigr) = \frac{k\,\mathbf{x}'}{r} - \frac{k(\mathbf{x} \cdot \mathbf{x}')\mathbf{x}}{r^3} . $$
Ngoài ra
$$ \Bigl(k\frac{\mathbf{x}}{r}\Bigr)' = \frac{k\,\mathbf{x}'}{r} - \frac{k\,r'\mathbf{x}}{r^2} = \frac{k\,\mathbf{x}'}{r} - \frac{k(\mathbf{x} \cdot \mathbf{x}')\mathbf{x}}{r^3} . $$
Hai đạo hàm trùng nhau, nên $\mathbf{A}' = \mathbf{0}$.
:::

::: solution exr:nwtn-pendulum-elliptic
Với mỗi $\varphi \in (0, \pi/2]$, biểu thức dưới dấu tích phân của @eq:nwtn-k tăng ngặt theo $k$ và lớn hơn $1$ với $k > 0$. Vậy $K$ tăng và $K(k) > \pi/2$ với $0 < k < 1$. Vì $\sin(A/2)$ tăng trên $(0, \pi)$, $T$ tăng và $T(A) > 4 \cdot \pi/2 = 2\pi$.

Đặt $k' = \sqrt{1 - k^2}$. Khi đó $1 - k^2\sin^2\varphi = \cos^2\varphi + k'^2\sin^2\varphi \le (\cos\varphi + k'\sin\varphi)^2$ trên $[0, \pi/2]$. Vậy với mỗi $\delta \in (0, \pi/2)$,
$$ K(k) \ge \int_0^{\pi/2 - \delta} \frac{d\varphi}{\cos\varphi + k'\sin\varphi} \to \int_0^{\pi/2 - \delta} \frac{d\varphi}{\cos\varphi} \quad (k \to 1) . $$
Vế phải là $\log(\sec\varphi + \tan\varphi)$ tại $\pi/2 - \delta$, lớn tùy ý khi $\delta$ nhỏ. Vậy $K(k) \to \infty$ khi $k \to 1$, và $T(A) \to \infty$ khi $A \to \pi$.

Với $0 \le s \le \frac12$, công thức Taylor cho $(1 - s)^{-1/2} = 1 + s/2 + R(s)$ với $0 \le R(s) \le \frac38 (\frac12)^{-5/2} s^2 \le 3s^2$. Với $s = k^2\sin^2\varphi$ và $\int_0^{\pi/2}\sin^2\varphi \, d\varphi = \pi/4$,
$$ K(k) = \frac{\pi}{2}\Bigl(1 + \frac{k^2}{4}\Bigr) + O(k^4) . $$
Vì $k^2 = \sin^2(A/2) = A^2/4 + O(A^4)$, $T(A) = 4K = 2\pi(1 + A^2/16) + O(A^4)$.
:::

::: solution exr:nwtn-rosette
Ở đây $U(1/u) = -ku + cu^2$, nên $\frac{d}{du}U(1/u) = -k + 2cu$, và @eq:nwtn-binet-general cho $\ddot u + u = mk/M^2 - 2mcu/M^2$, tức là $\ddot u + \gamma^2 u = mk/M^2$ với $\gamma > 0$. Các nghiệm của nó là
$$ u = \frac{mk}{M^2\gamma^2} + C\cos\bigl(\gamma(\theta - \theta_0)\bigr) , \qquad C \ge 0 . $$
Với $C > 0$, $u$ lớn nhất, và $r$ nhỏ nhất, tại $\theta = \theta_0 + 2\pi j/\gamma$ với các số nguyên $j$. Vậy từ một điểm gần nhất đến điểm gần nhất tiếp theo, góc tăng $2\pi/\gamma$, và điểm gần nhất quay đi $2\pi/\gamma - 2\pi$ trong mỗi vòng.

Trong @fig:nwtn-rosette, $m = k = 1$, $c = -0.05$ và $M = 1.2$. Vậy $\gamma^2 = 1 - 0.1/1.44 = 67/72$ và $mk/(M^2\gamma^2) = 1/1.34 = 50/67$. Điểm xuất phát có $u = 1$ và $\dot u = -(m/M)r' = 0$, nên $\theta_0 = 0$ và $C = 17/67$. Giá trị $u$ nhỏ nhất là $33/67$, nên $r_{\max} = 67/33 = 2.030303$. Góc quay đi là $2\pi\sqrt{72/67} - 2\pi = 0.230229$. Vì $72 \cdot 67 = 4824$ nằm thực sự giữa $69^2$ và $70^2$, $\sqrt{72/67} = \sqrt{4824}/67$ là vô tỉ.
:::

::: solution exr:nwtn-kepler-contraction
Theo định lý giá trị trung bình, $\lvert\sin u - \sin v\rvert \le \lvert u - v\rvert$, nên $\lvert\varphi(u) - \varphi(v)\rvert \le e\lvert u - v\rvert$. Khi đó $\lvert u_{j+1} - u_j\rvert \le e^j\lvert u_1 - u_0\rvert$, và với $i < j$,
$$ \lvert u_j - u_i\rvert \le \frac{e^i}{1 - e}\lvert u_1 - u_0\rvert . $$
Vậy $(u_j)$ là một dãy Cauchy với một giới hạn $L$. Theo tính liên tục, $\varphi(L) = L$, tức là $L - e\sin L = \ell$, và $L = u^*$ theo @prop:nwtn-kepler-unique. Ngoài ra $\lvert u_j - u^*\rvert = \lvert\varphi(u_{j-1}) - \varphi(u^*)\rvert \le e^j\lvert u_0 - u^*\rvert$. Với $u_0 = \ell$, $\lvert\ell - u^*\rvert = e\lvert\sin u^*\rvert \le e$, nên $\lvert u_j - u^*\rvert \le e^{j+1}$.

Với $e = 0.44$, $0.44^{j+1} \le 10^{-12}$ cần $j + 1 \ge 12/\log_{10}(1/0.44) = 33.66$, nên cần $j = 33$ bước. Trên @ex:nwtn-kepler-quarter, sai số ở dưới $10^{-12}$ sau $15$ bước, vì gần nghiệm hệ số là $e\lvert\cos u^*\rvert = 0.173$.
:::

::: solution exr:nwtn-bertrand
1. Cho $M > 0$. Theo @prop:nwtn-effective-potential, khi $r$ tăng từ $r_{\min}$ đến $r_{\max}$, $d\theta/dr = \theta'/r' = (M/r^2)/\sqrt{2(E - U_{\mathrm{eff}}(r))}$. Đặt $x = M/r$, nên $dx = -M\,dr/r^2$ và $U_{\mathrm{eff}}(M/x) = W(x)$. Góc từ điểm gần nhất đến điểm xa nhất là $\int_{x_1}^{x_2} dx/\sqrt{2(E - W(x))}$, và theo tính đối xứng theo thời gian, đường về mất cùng một góc.

2. Một đường tròn bán kính $r$ có $W'(x_0) = 0$ tại $x_0 = M/r$. Bây giờ $W'(x) = x - (M/x^2)U'(M/x)$, nên $x_0^3 = MU'(r)$ và $U'(r) > 0$. Tiếp theo $W''(x) = 1 + (2M/x^3)U' + (M^2/x^4)U''$. Với $M/x_0^3 = 1/U'(r)$ và $M^2/x_0^4 = r/U'(r)$,
$$ W''(x_0) = \frac{3U'(r) + rU''(r)}{U'(r)} . $$
Theo @eq:nwtn-period với khối lượng $1$, $\Phi$ là chu kỳ của chuyển động $y'' = -W'(y)$ với năng lượng $E$. Với $W''(x_0) > 0$ và $E \to W(x_0)$, đặt $u = \pm\sqrt{2(W - W(x_0))}$ với dấu của $x - x_0$. Đây là một tọa độ trơn gần $x_0$, với $du/dx = \sqrt{W''(x_0)}$ tại $x_0$. Với $u = \sqrt{2(E - W(x_0))}\sin\varphi$, $\Phi = 2\int_{-\pi/2}^{\pi/2} (dx/du)\,d\varphi \to 2\pi/\sqrt{W''(x_0)} = \Phi_c$.

3. Phần 2 cần được dùng tại mọi $r > 0$, nên trước hết ta chỉ ra rằng có một đường tròn ổn định, với $W''(x_0) > 0$, tại mọi bán kính. Lấy một quỹ đạo bị chặn với $M > 0$ không phải là đường tròn, như đã cho. Nó đóng, nên nó có $x_1 < x_2$ và $W < E$ giữa chúng. Vậy $W$ có giá trị nhỏ nhất $W_0$ trên $[x_1, x_2]$ tại một điểm $x_0$ ở bên trong, và $W'(x_0) = 0$. Giả sử $W''(x_0) = 0$. Theo công thức Taylor, $W(x) - W_0 \le C|x - x_0|^3$ gần $x_0$. Lấy $E'$ lớn hơn $W_0$ một chút và $\delta = ((E' - W_0)/C)^{1/3}$. Gọi $(x_1', x_2')$ là khoảng quanh $x_0$ nơi $W < E'$, nên nó chứa $(x_0 - \delta, x_0 + \delta)$. Nếu $W' = 0$ tại một đầu mút, thì một quỹ đạo với năng lượng $E'$ trong khoảng này bị chặn, tiến đến một đường tròn và không đóng. Vậy $W' \ne 0$ tại cả hai đầu mút, và phần 1 cho $\Phi \ge 4\delta/\sqrt{2(E' - W_0)}$. Đại lượng này tiến đến $\infty$ khi $E' \to W_0$, nhưng $\Phi$ là hằng số. Vậy $W''(x_0) > 0$.

Bây giờ gọi $G$ là tập mọi $r > 0$ có $U'(r) > 0$ và $3U'(r) + rU''(r) > 0$. Với $M^2 = r^3U'(r)$, đây là các bán kính của các đường tròn ổn định, nên $G$ mở và chứa $M/x_0$. Theo phần 2, $\Phi_c = \Phi$ trên $G$. Đặt $\Phi = 2\pi c$ với một hằng số $c > 0$. Khi đó $U'/(3U' + rU'') = c^2$ trên $G$, nên $rU''/U' = \alpha - 1$ với $\alpha = 1/c^2 - 2 > -2$. Gọi $I$ là khoảng của $G$ chứa $M/x_0$. Trên $I$, $(\log U')' = (\alpha - 1)/r$ và $U' = Cr^{\alpha - 1}$ với $C > 0$. Giả sử $I$ có một đầu mút $r_2$ với $0 < r_2 < \infty$. Theo tính liên tục, $U'(r_2) = Cr_2^{\alpha - 1} > 0$ và $3U' + rU'' = (\alpha + 2)U' > 0$ tại $r_2$. Vậy $r_2 \in G$, điều không thể xảy ra với một đầu mút của $I$. Vậy $I$ là toàn bộ nửa đường thẳng $r > 0$. Với $\alpha \ne 0$, $U = ar^\alpha$ với $a = C/\alpha$, sai khác một hằng số. Với $\alpha = 0$, $U = C\log r$, sai khác một hằng số. Trong cả hai trường hợp $U'/(3U' + rU'') = 1/(\alpha + 2)$.

4. Cho $\alpha > 0$, nên $a > 0$ và $W(x) = x^2/2 + aM^\alpha x^{-\alpha}$. Khi $E \to \infty$, $x_2 \to \infty$ và $x_1 \to 0$. Đặt $x = x_2 y$. Khi đó $2(E - W) = x_2^2\bigl((1 - y^2) - \varepsilon(y^{-\alpha} - 1)\bigr)$ với $\varepsilon = 2aM^\alpha x_2^{-\alpha - 2} \to 0$. Đặt $g(y) = (1 - y^2) - \varepsilon(y^{-\alpha} - 1)$, nên $\Phi = 2\int_{y_1}^1 dy/\sqrt{g(y)}$ với $y_1 = x_1/x_2$. Ở đây $g$ lõm, và $g(y_1) = g(1) = 0$. Cố định $\delta \in (0, 1)$. Với $\varepsilon$ nhỏ, $g(\delta) > 0$, nên $y_1 < \delta$ và $g(y) \ge g(\delta)(y - y_1)/(\delta - y_1)$ trên $[y_1, \delta]$. Vậy $\int_{y_1}^\delta dy/\sqrt{g} \le 2\delta/\sqrt{g(\delta)}$, và đại lượng này tiến đến $2\delta/\sqrt{1 - \delta^2}$. Trên $[\delta, 1]$, thương $(y^{-\alpha} - 1)/(1 - y)$ bị chặn. Vậy $g(y)/(1 - y^2) \to 1$ đều ở đó, và $\int_\delta^1 dy/\sqrt{g} \to \int_\delta^1 dy/\sqrt{1 - y^2}$. Bây giờ cho $\delta \to 0$. Khi đó $\Phi \to 2\int_0^1 dy/\sqrt{1 - y^2} = \pi$.

Cho $-2 < \alpha < 0$ và $\beta = -\alpha$, nên $U = -br^{-\beta}$ với $b > 0$ và $W(x) = x^2/2 - bM^{-\beta}x^\beta$. Các quỹ đạo bị chặn có $\min W < E < 0$. Khi $E \to 0$ từ phía dưới, $x_1 \to 0$ và $x_2^{2 - \beta} \to 2bM^{-\beta}$. Với $x = x_2 y$, $2(E - W) = x_2^2 g(y)$, trong đó $g(y) = \eta y^\beta - y^2 - (\eta - 1)$ và $\eta = 2bM^{-\beta}x_2^{\beta - 2} \to 1$. Theo biến $z = y^\beta$, hàm $G(z) = \eta z - z^{2/\beta} - (\eta - 1)$ lõm, vì $2/\beta > 1$. Nó triệt tiêu tại $z_1 = y_1^\beta$ và tại $1$. Cố định $\delta \in (0, 1)$. Như trên, với $\eta$ gần $1$, $z_1 < \delta$ và $G(z) \ge G(\delta)(z - z_1)/\delta$ trên $[z_1, \delta]$. Đặt $\gamma = 1/\beta - 1 > -1/2$, nên $dy = z^\gamma dz/\beta$. Khi đó phần của $\int dy/\sqrt{g}$ với $z \in [z_1, \delta]$ không vượt quá $\beta^{-1}\sqrt{\delta/G(\delta)}\int_{z_1}^\delta z^\gamma(z - z_1)^{-1/2}\,dz \le C_\beta\,\delta^{1/\beta}/\sqrt{G(\delta)}$. Ở đây $G(\delta) \to \delta - \delta^{2/\beta}$, và $1/\beta > 1/2$, nên chặn này tiến đến $0$ khi $\delta \to 0$. Hằng số $C_\beta$ không phụ thuộc $z_1$, vì $z^\gamma \le \delta^\gamma$ với $\gamma \ge 0$ và $z^\gamma \le (z - z_1)^\gamma$ với $\gamma < 0$. Với $y \ge \delta^{1/\beta}$, $g(y)/(1 - y) \to (y^\beta - y^2)/(1 - y)$ đều. Giới hạn này dương, với giá trị $2 - \beta$ tại $y = 1$. Vậy, như với $\alpha > 0$, $\Phi$ tiến đến tích phân của giới hạn. Đặt $s = y^{(2 - \beta)/2}$. Khi đó
$$ \Phi \to 2\int_0^1 \frac{dy}{\sqrt{y^\beta - y^2}} = \frac{4}{2 - \beta}\int_0^1 \frac{ds}{\sqrt{1 - s^2}} = \frac{2\pi}{2 + \alpha} . $$
Vì $\Phi$ là hằng số và bằng $\Phi_c$: với $\alpha > 0$, $\pi = 2\pi/\sqrt{\alpha + 2}$ cho $\alpha = 2$. Với $\alpha < 0$, $2\pi/(2 + \alpha) = 2\pi/\sqrt{2 + \alpha}$ cho $\alpha = -1$, nên $U = -k/r$ với $k = -a > 0$. Với $U = C\log r$, $\Phi = \Phi_c = 2\pi/\sqrt2$, một bội vô tỉ của $2\pi$, nên các quỹ đạo không đóng. Cùng với các sự kiện được coi là cho trước trong phần 3, điều này chứng minh @thm:nwtn-bertrand.
:::

::: solution exr:nwtn-newton-areas
1. Theo hai quy tắc, $\mathbf{x}_{j+1} \times \mathbf{v}_{j+1} = \mathbf{x}_{j+1} \times (\mathbf{v}_j + c_{j+1}\mathbf{x}_{j+1}) = \mathbf{x}_{j+1} \times \mathbf{v}_j = (\mathbf{x}_j + h\mathbf{v}_j) \times \mathbf{v}_j = \mathbf{x}_j \times \mathbf{v}_j$, theo @prop:cross-rules. Tam giác $\mathbf{0}\mathbf{x}_j\mathbf{x}_{j+1}$ có diện tích $\frac12\lvert\mathbf{x}_j \times h\mathbf{v}_j\rvert$, như nhau với mọi $j$.

2. Gọi $S$ là tâm, và cho vật đi từ $A$ đến $B$ trong thời gian $h$. Nếu không có cú đẩy, nó sẽ đi tiếp đến $c$ với $Bc = AB$ trên cùng đường thẳng. Các tam giác $SAB$ và $SBc$ có các đáy bằng nhau trên một đường thẳng và cùng đỉnh $S$, nên chúng có diện tích bằng nhau. Cú đẩy tại $B$ hướng dọc theo $BS$, nên vật đi đến một điểm $C$ với $cC$ song song với $SB$. Các tam giác $SBC$ và $SBc$ có đáy chung $SB$, và $C$ và $c$ nằm trên một đường thẳng song song với nó. Vậy chúng có chiều cao bằng nhau và diện tích bằng nhau. Do đó $SAB$ và $SBC$ có diện tích bằng nhau, và cứ thế với mỗi bước.

3. Theo @eq:nwtn-torque, $\mathbf{x} \times \mathbf{F} = \mathbf{M}' = \mathbf{0}$. Theo (A1, @exr:double-cross), $\mathbf{0} = \mathbf{x} \times (\mathbf{x} \times \mathbf{F}) = (\mathbf{x} \cdot \mathbf{F})\mathbf{x} - \lvert\mathbf{x}\rvert^2\mathbf{F}$. Vậy $\mathbf{F} = (\mathbf{x} \cdot \mathbf{F}/\lvert\mathbf{x}\rvert^2)\,\mathbf{x}$, song song với $\mathbf{x}$.
:::

::: solution exr:nwtn-compute
`OrbitElements(1, 1, x0, v0)` trả về $T = 14.993321$. Mười chu kỳ của `Step` với trường `Newton(1)` cho các thay đổi lớn nhất sau đây của $\mathbf{A}$ và $E$ dọc theo lần chạy, và khoảng cách đến điểm xuất phát ở cuối:

| $h$ | thay đổi của $\mathbf{A}$ | thay đổi của $E$ | khoảng cách đến điểm xuất phát |
| --- | --- | --- | --- |
| $T/1000$ | $2.0 \times 10^{-8}$ | $5.0 \times 10^{-10}$ | $3.4 \times 10^{-7}$ |
| $T/4000$ | $7.8 \times 10^{-11}$ | $1.1 \times 10^{-12}$ | $9.1 \times 10^{-10}$ |

Khi $h$ giảm đi $4$ lần, ba sai số giảm theo các hệ số $256$, $456$ và $377$. Với một phương pháp cấp $4$, như @alg:foe-rk4, hệ số $4^4 = 256$ là hệ số được trông đợi, và năng lượng cùng khoảng cách ở đây tốt hơn một chút. Phép kiểm thử `TestTenPeriods` của gói kiểm tra cả hai hàng.
:::

::: solution exr:nwtn-lean-torque
Ánh xạ `crossProduct x` là tuyến tính, nên `map_smul` biến `crossProduct x (c • x)` thành `c • crossProduct x x`. Sau đó `cross_self` cho `c • 0`, và `smul_zero` cho `0`.

```lean
example (x : Fin 3 → ℝ) (c : ℝ) : crossProduct x (c • x) = 0 := by
  rw [map_smul, cross_self, smul_zero]
```
:::
