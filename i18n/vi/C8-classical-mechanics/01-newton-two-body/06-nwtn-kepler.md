---
title: "Bài toán Kepler"
source: content/C8-classical-mechanics/01-newton-two-body/06-nwtn-kepler.md
source_hash: "2f38f1d5"
translator: agent
reviewed_by: ""
---

Ta gọi **bài toán Kepler** là chuyển động của một điểm khối lượng $m$ trong trường xuyên tâm có thế năng $U(r) = -k/r$, $k > 0$. Với một hành tinh quanh một mặt trời cố định khối lượng $m_0$, $k = G m_0 m$. Theo @eq:nwtn-relative-gravity, bài toán hai vật của lực hấp dẫn là trường hợp $m = \mu$, $k = G m_1 m_2$. Mục này chứng minh **các định luật Kepler** [@arnold1989, §8], [@landau1976, §15]. Các hành tinh chuyển động trên các đường elip với mặt trời ở một tiêu điểm, và chúng quét các diện tích bằng nhau trong các thời gian bằng nhau. Bình phương của chu kỳ tỉ lệ với lập phương của bán trục lớn.

## Phương trình Binet

Mẹo là mô tả quỹ đạo bằng $u = 1/r$ như một hàm của góc. Cho $M > 0$. Khi đó $\theta$ tăng ngặt theo $t$ theo @eq:nwtn-m-polar, nên $r$ và $u$ là các hàm $C^2$ của $\theta$. Ta viết $\dot u = du/d\theta$.

::: proposition prop:nwtn-binet (Phương trình Binet)
Trong một trường xuyên tâm có thế năng $U(r)$ và với $M > 0$, hàm $u(\theta) = 1/r$ thỏa mãn
$$ \ddot u + u = -\frac{m}{M^2} \frac{d}{du} U(1/u) . $$ {#eq:nwtn-binet-general}
Với bài toán Kepler, đây là $\ddot u + u = mk/M^2$.
:::

::: proof
Theo @eq:nwtn-m-polar, $\theta' = Mu^2/m$. Vậy $r' = -\dot u \, \theta'/u^2 = -(M/m)\dot u$ và $r'' = -(M/m)\ddot u \, \theta' = -(M^2/m^2) u^2 \ddot u$. Phương trình xuyên tâm $m r'' = -U'(r) + M^2/(mr^3)$ của @prop:nwtn-effective-potential trở thành
$$ -\frac{M^2}{m} u^2 \ddot u = -U'(1/u) + \frac{M^2}{m} u^3 . $$
Chia cho $-M^2u^2/m$, và dùng $\frac{d}{du} U(1/u) = -U'(1/u)/u^2$. Với $U = -k/r$, $U(1/u) = -ku$.
:::

::: lean prop:nwtn-binet
:::

## Các quỹ đạo là các đường conic

::: theorem thm:nwtn-kepler-orbit (Các quỹ đạo của bài toán Kepler)
Cho một chuyển động của bài toán Kepler có năng lượng $E$ và $M > 0$, và đặt
$$ p = \frac{M^2}{mk} , \qquad e = \sqrt{1 + \frac{2EM^2}{mk^2}} . $$ {#eq:nwtn-p-e}
Khi đó, với một góc $\theta_0$ nào đó, quỹ đạo là đường cong
$$ r = \frac{p}{1 + e\cos(\theta - \theta_0)} , $$ {#eq:nwtn-conic}
ở nơi $1 + e\cos(\theta - \theta_0) > 0$. Nó là một đường conic với một tiêu điểm tại tâm và tâm sai $e$: một đường tròn nếu $e = 0$, một đường elip nếu $E < 0$, một đường parabol nếu $E = 0$ và một nhánh của một đường hypebol nếu $E > 0$. Với $E < 0$, bán trục lớn là $a = -k/(2E)$, và $p = a(1 - e^2)$.
:::

::: proof
Các nghiệm của $\ddot u + u = 1/p$ là $u = (1 + \varepsilon\cos\varphi)/p$ với $\varphi = \theta - \theta_0$, với các hằng số $\varepsilon \ge 0$ và $\theta_0$. Theo năng lượng của @prop:nwtn-effective-potential và $r' = -(M/m)\dot u$,
$$ E = \frac{M^2}{2m}(\dot u^2 + u^2) - ku = \frac{k}{2p}(1 + \varepsilon^2 + 2\varepsilon\cos\varphi) - \frac{k}{p}(1 + \varepsilon\cos\varphi) = \frac{k}{2p}(\varepsilon^2 - 1) , $$
vì $M^2/(mp) = k$. Vậy $\varepsilon^2 = 1 + 2pE/k$, và $\varepsilon = e$.

Nếu $e = 0$, quỹ đạo là đường tròn $r = p$. Cho $e > 0$ và $\theta_0 = 0$. Với $\psi = \theta + \pi$, @eq:nwtn-conic trở thành $r = e(p/e)/(1 - e\cos\psi)$. Theo @thm:plr-conic, đây là đường conic có tiêu điểm tại cực, tâm sai $e$ và đường chuẩn ở khoảng cách $p/e$, quay đi một góc $\pi$. Theo @thm:fdx-eccentricity, nó là một đường elip, một đường parabol hay một đường hypebol tùy theo $e < 1$, $e = 1$ hay $e > 1$, tức là tùy theo $E < 0$, $E = 0$ hay $E > 0$. Với $e > 1$, chuyển động có $r > 0$, tức là nhánh quanh tiêu điểm theo @thm:plr-conic.

Chuyển động phủ toàn bộ đường cong. Vì $r \ge p/(1 + e)$, năng lượng chặn tốc độ, nên trên mỗi khoảng thời gian bị chặn trạng thái ở lại trong một tập compact. Vậy nghiệm tồn tại với mọi thời gian (N4, @thm:exu-blowup). Ngoài ra $\theta' = M/(mr^2) > 0$. Nếu $\theta$ có một giới hạn ở nơi $1 + e\cos(\theta - \theta_0) > 0$, thì $r$ sẽ bị chặn và $\theta'$ sẽ ở trên một hằng số dương, mâu thuẫn. Điều tương tự đúng khi $t \to -\infty$.

Với $e < 1$, điểm gần nhất và điểm xa nhất có $r = p/(1 + e)$ và $r = p/(1 - e)$. Tổng của chúng là $2a = 2p/(1 - e^2)$, và $1 - e^2 = -2pE/k$ cho $a = -k/(2E)$.
:::

::: lean thm:nwtn-kepler-orbit
:::

Trên một đường elip, $\theta' = M/(mr^2) \ge M/(m r_{\max}^2) > 0$, nên điểm chạy quanh đường elip hết vòng này đến vòng khác. Bán trục nhỏ của nó là $b = a\sqrt{1 - e^2} = \sqrt{ap}$. Năng lượng xác định $a$, và sau đó mômen động lượng xác định $e$. @fig:nwtn-conics cho thấy bốn loại quỹ đạo từ cùng một điểm xuất phát.

::: figure fig:nwtn-conics {fig=c8-nwtn-conics width=0.75}
Các quỹ đạo của một khối lượng đơn vị trong trường $-\mathbf{x}/\lvert\mathbf{x}\rvert^3$ từ $(1, 0)$ với vận tốc $(0, v)$. Ở đây $M = v$, $p = v^2$ và $E = v^2/2 - 1$, nên $e = \lvert v^2 - 1 \rvert$. Các tốc độ $1$, $1.2$, $\sqrt2$ và $1.6$ cho một đường tròn, đường elip xuyên suốt, một đường parabol và một đường hypebol, với $e = 0$, $0.44$, $1$ và $1.56$.
:::

## Định luật thứ ba của Kepler

::: proposition prop:nwtn-third-law (Định luật thứ ba của Kepler)
Một quỹ đạo elip với bán trục lớn $a$ có chu kỳ $T = 2\pi \sqrt{m a^3/k}$. Vậy $T^2 = 4\pi^2 a^3/(G m_0)$ quanh một mặt trời cố định khối lượng $m_0$, và $T^2 = 4\pi^2 a^3/(G(m_1 + m_2))$ cho hai vật, với $a$ của quỹ đạo tương đối.
:::

::: proof
Công thức thứ nhất là @exr:nwtn-third-law: diện tích $\pi ab$ được quét với tốc độ $M/(2m)$ của @cor:nwtn-areal. Sau đó đặt $k = G m_0 m$, hoặc $m = \mu$ và $k = G m_1 m_2$. @sec:nwtn-kepler-equation cho một chứng minh thứ hai.
:::

::: lean prop:nwtn-third-law
:::

::: example ex:nwtn-running-elements (Các yếu tố của quỹ đạo xuyên suốt)
Quỹ đạo xuyên suốt có $m = k = 1$, $\mathbf{x}_0 = (1, 0, 0)$ và $\mathbf{v}_0 = (0, 1.2, 0)$. Khi đó $E = 0.72 - 1 = -0.28$ và $\mathbf{M} = (0, 0, 1.2)$. Vậy $p = 1.44$, $e^2 = 1 - 2 \cdot 0.28 \cdot 1.44 = 0.1936$ và $e = 0.44$. Tiếp theo $a = 1/0.56 = 25/14 = 1.785714$, $b = \sqrt{ap} = 1.603567$, $r_{\min} = p/(1 + e) = 1$ và $r_{\max} = p/(1 - e) = 2.571429$. Chu kỳ là $T = 2\pi (25/14)^{3/2} = 14.993321$. Lúc xuất phát $r = r_{\min}$, nên $\theta_0 = 0$, và quỹ đạo là $r = 1.44/(1 + 0.44\cos\theta)$, như trong @fig:nwtn-opening.
:::

::: example ex:nwtn-escape (Tốc độ thoát)
Một điểm với $M > 0$ thoát ra vô tận đúng khi quỹ đạo của nó là một đường parabol hay một đường hypebol, tức là khi $E \ge 0$, hay $\frac12 m v^2 \ge k/r$:
$$ v \ge v_{\mathrm{esc}} = \sqrt{\frac{2k}{mr}} = \sqrt{\frac{2Gm_0}{r}} . $$
Đây là $\sqrt2$ lần tốc độ tròn của @ex:nwtn-circular. Theo các đơn vị xuyên suốt, tại $r = 1$ nó là $\sqrt2 = 1.414214$, tốc độ của đường parabol trong @fig:nwtn-conics.
:::

::: pitfall pit:nwtn-binet-zero (Phương trình Binet cần M > 0)
Với $M = 0$, góc không thay đổi, và $u$ không phải là một hàm của $\theta$. Quỹ đạo nằm trên một nửa đường thẳng từ tâm, không phải một đường conic, mặc dù @eq:nwtn-p-e cho $p = 0$ và $e = 1$.
:::

::: check chk:nwtn-kepler
1. Với $m = k = 1$, một chuyển động có $E = -0.5$ và $M = 1$. Hãy tìm $p$, $e$, $a$ và $T$.
2. Một sao chổi có $e = 0.9$ và $r_{\min} = 0.5$ với $m = k = 1$. Hãy tìm $a$, $r_{\max}$ và $T$.
3. Trong trường $-\mathbf{x}/\lvert\mathbf{x}\rvert^3$, cái nào có chu kỳ dài hơn: đường tròn bán kính 2, hay quỹ đạo từ $(1, 0)$ với vận tốc $(0, 1.3)$?
:::
