---
title: Danh mục các ánh xạ
source: content/N5-complex-analysis/09-conformal/07-conf-catalogue.md
source_hash: "4665e4b4"
translator: agent
reviewed_by: ""
---

Các ánh xạ Möbius biến đĩa và nửa mặt phẳng thành đĩa và nửa mặt phẳng. Với các miền khác ta cần các hàm khác: lũy thừa mở rộng và thu hẹp góc, hàm mũ biến dải thành góc, và ánh xạ Joukowski mở một khe. Hợp của các ánh xạ này đạt tới nhiều miền có biên đơn giản.

## Lũy thừa và hình quạt

Cho $0 < \theta \le 2\pi$, và cho $\Sigma_\theta = \{ z \ne 0 : 0 < \arg z < \theta \}$ là hình quạt mở có góc $\theta$, với $\arg z$ lấy trong $(0, 2\pi)$. Với $\alpha > 0$ sao cho $\alpha \theta \le 2\pi$, lũy thừa $z^\alpha = |z|^\alpha e^{i \alpha \arg z}$, một nhánh của [[complex-power|lũy thừa phức]] (@def:cps-power), ánh xạ $\Sigma_\theta$ lên $\Sigma_{\alpha\theta}$. Nó đơn ánh trên đó, vì môđun và acgumen của $z$ được xác định bởi môđun và acgumen của $z^\alpha$, và đạo hàm $\alpha z^{\alpha - 1}$ của nó không có không điểm. Vậy $z \mapsto z^{\pi/\theta}$ ánh xạ bảo giác $\Sigma_\theta$ lên $\mathbb{H}$. Chẳng hạn, $z^2$ ánh xạ góc phần tư thứ nhất lên $\mathbb{H}$, và căn bậc hai chính ánh xạ $\mathbb{C} \setminus (-\infty, 0]$ lên nửa mặt phẳng phải.

## Hàm mũ và dải

Theo @prop:cps-exp-strip, hàm mũ ánh xạ dải $\{ 0 < \operatorname{Im} z < \pi \}$ lên $\mathbb{H}$. Đường thẳng nằm ngang $\operatorname{Im} z = t$ đi tới tia $\arg w = t$, và đoạn thẳng đứng $\operatorname{Re} z = s$ đi tới nửa đường tròn $|w| = e^s$. Nửa dải trái $\{ \operatorname{Re} z < 0, \ 0 < \operatorname{Im} z < \pi \}$ đi lên nửa trên của $\mathbb{D}$. @fig:conf-exp-strip cho thấy cả hai. Các ánh xạ ngược là các nhánh của lôgarit (@def:cps-branch-log), và $\operatorname{Log}$ ánh xạ $\mathbb{H}$ lên dải.

::: figure fig:conf-exp-strip {fig=n5-conf-exp-strip width=0.66 panels=2}
(a) Dải $0 < \operatorname{Im} z < \pi$ với các đường thẳng $\operatorname{Im} z = k\pi/6$ và các đoạn $\operatorname{Re} z = s$ với $s = -1.5, -1, -0.5, 0, 0.5$. Nửa dải trái được tô bóng. (b) Ảnh của chúng qua $e^z$: các tia với góc $k\pi/6$ và các nửa đường tròn bán kính $e^s$, từ $0.223$ tới $1.649$. Nửa dải trái đi lên nửa đĩa trên (tô bóng).
:::

## Hàm sin và nửa dải

Hàm sin ánh xạ bảo giác nửa dải $P = \{ -\frac{\pi}{2} < \operatorname{Re} z < \frac{\pi}{2}, \ \operatorname{Im} z > 0 \}$ lên $\mathbb{H}$. Để thấy điều này, viết $\sin z = \frac{1}{2i} (e^{iz} - e^{-iz})$ dưới dạng một hợp. Ánh xạ $\zeta = e^{iz}$ gửi $P$ lên nửa phải của $\mathbb{D}$, vì $|e^{iz}| = e^{-\operatorname{Im} z} < 1$ và $\arg e^{iz} = \operatorname{Re} z$. Phép quay $\eta = -i\zeta$ gửi nửa phải của $\mathbb{D}$ lên nửa dưới của $\mathbb{D}$. Khi đó
$$ \sin z = \frac12 \Big( \eta + \frac1\eta \Big) , $$ {#eq:conf-sine-joukowski}
và mệnh đề tiếp theo cho thấy $\eta \mapsto \eta + \frac1\eta$ ánh xạ nửa dưới của $\mathbb{D}$ lên $\mathbb{H}$. Các cạnh của $P$ đi tới các tia $(-\infty, -1]$ và $[1, \infty)$, và đoạn $[-\frac{\pi}{2}, \frac{\pi}{2}]$ đi tới $[-1, 1]$.

## Ánh xạ Joukowski

::: proposition prop:conf-joukowski (Ánh xạ Joukowski) {lean="none: thư viện này chỉ có điều kiện để hai điểm có cùng ảnh, chưa có ảnh của các miền và các đường tròn"}
**Ánh xạ Joukowski** $J(z) = z + \frac1z$ có các tính chất sau.

1. $J(z) = J(w)$ đúng khi $z = w$ hoặc $zw = 1$.
2. $J$ ánh xạ bảo giác $\{ |z| > 1 \}$ lên $\mathbb{C} \setminus [-2, 2]$, và nó ánh xạ bảo giác $\mathbb{D} \setminus \{0\}$ lên cùng miền đó.
3. Với $r > 0$, $r \ne 1$, đường tròn $|z| = r$ đi lên đường elip có các bán trục $r + \frac1r$ và $|r - \frac1r|$ và các tiêu điểm $\pm 2$. Đường tròn đơn vị đi lên đoạn $[-2, 2]$, được phủ hai lần.
4. $J$ ánh xạ nửa dưới của $\mathbb{D}$ lên $\mathbb{H}$.
:::

::: proof
1. $J(z) - J(w) = (z - w) \big( 1 - \frac{1}{zw} \big)$.
2. Theo phần 1, $J$ đơn ánh trên $|z| > 1$ và trên $0 < |z| < 1$, vì ở đó $zw = 1$ là không thể với $z \ne w$. Đạo hàm $1 - \frac{1}{z^2}$ của nó chỉ triệt tiêu tại $\pm 1$. Cho $w \in \mathbb{C}$. Các nghiệm của $J(z) = w$ là các nghiệm của $z^2 - wz + 1 = 0$, có tích bằng $1$. Nếu một nghiệm $e^{it}$ nằm trên đường tròn đơn vị, thì $w = 2 \cos t \in [-2, 2]$. Vậy với $w \notin [-2, 2]$, một nghiệm nằm ngoài đường tròn và một nghiệm nằm trong.
3. Với $z = r e^{it}$, $J(z) = (r + \frac1r) \cos t + i (r - \frac1r) \sin t$. Một đường elip có các bán trục này có các tiêu điểm $\pm c$ với $c^2 = (r + \frac1r)^2 - (r - \frac1r)^2 = 4$.
4. Với $r < 1$ và $-\pi < t < 0$, cả $r - \frac1r$ và $\sin t$ đều âm, nên $\operatorname{Im} J(z) > 0$. Mỗi điểm của $\mathbb{H}$ có một nghịch ảnh trong $\mathbb{D}$ theo phần 2, và nghịch ảnh đó nằm ở nửa dưới theo quy tắc dấu này.
:::

@fig:conf-joukowski cho thấy các đường tròn và các tia. Các tia $\arg z = t$ đi tới các nhánh của các đường hypebol $\frac{u^2}{4\cos^2 t} - \frac{v^2}{4\sin^2 t} = 1$, có cùng các tiêu điểm. Một đường tròn đi qua $-1$ và chứa $1$ đi tới một đường cong đóng có một điểm lùi tại $-2$. Đó là các mặt cắt cánh của @fig:conf-opening.

::: figure fig:conf-joukowski {fig=n5-conf-joukowski width=0.66 panels=2}
(a) Các đường tròn $|z| = 1.2, 1.5, 2$ và đường tròn đơn vị, với các tia có góc $k\pi/6$. (b) Ảnh của chúng qua $J(z) = z + \frac1z$: các đường elip với các bán trục $2.033$, $2.167$, $2.5$ và $0.367$, $0.833$, $1.5$, tất cả đều có các tiêu điểm $\pm 2$, đoạn $[-2, 2]$ (nét đậm) và các nhánh của các đường hypebol.
:::

## Ánh xạ bằng phép hợp

::: example ex:conf-half-disc (Nửa đĩa lên nửa mặt phẳng)
Cho $U = \{ |z| < 1, \ \operatorname{Im} z > 0 \}$ là nửa đĩa trên. Ánh xạ Möbius $\zeta = \frac{1 + z}{1 - z}$ gửi $-1, 0, 1$ tới $0, 1, \infty$, nên nó gửi đoạn $(-1, 1)$ tới nửa trục thực dương. Nó gửi cung tròn tới một đường thẳng qua $0$ và $\infty$ cắt trục thực theo góc vuông, và điểm $i$ đi tới $i$. Vậy $\zeta$ ánh xạ $U$ lên góc phần tư thứ nhất, và $w = \zeta^2 = \big( \frac{1 + z}{1 - z} \big)^2$ ánh xạ bảo giác $U$ lên $\mathbb{H}$.
:::

Cùng các bước đó áp dụng được nói chung. Một miền giới hạn bởi hai cung tròn gặp nhau tại hai điểm với góc $\theta$ là một hình trăng khuyết. Một ánh xạ Möbius gửi hai góc tới $0$ và $\infty$ ánh xạ hình trăng khuyết lên một hình quạt có góc $\theta$, và một lũy thừa ánh xạ hình quạt lên $\mathbb{H}$. Một dải đi lên $\mathbb{H}$ qua một hàm mũ, và đĩa qua một ánh xạ Möbius.

::: check chk:conf-catalogue
1. Tìm một ánh xạ bảo giác từ hình quạt $0 < \arg z < \frac{\pi}{3}$ lên $\mathbb{D}$.
2. Tìm ảnh của dải $0 < \operatorname{Im} z < \frac{\pi}{2}$ qua $e^z$.
3. Tìm ảnh của đường tròn $|z| = 3$ qua $J$.
:::
