---
title: "Cực điểm, không điểm và hình dạng độ lợi"
source: content/C6-signal-processing/05-z-transform/05-ztrf-geometry.md
source_hash: "555209cd"
translator: agent
reviewed_by: ""
---

Một bản ghi cũ có tiếng ù ở 50 Hz, tần số của lưới điện. Ta đặt các không điểm và cực điểm ở đâu để loại bỏ riêng âm này và giữ lại phần còn lại?

## Đọc độ lợi bằng một cái thước

::: proposition prop:ztrf-distances (Độ lợi tính từ các khoảng cách) {lean="none: the gain and the phase from the distances to the zeros and poles need the factored transfer function on the unit circle, which has no short proof from Mathlib"}
Cho $H = B/A$ là một bộ lọc đệ quy ổn định ở dạng tối giản, và cho $b_K$ là hệ số đầu tiên khác $0$ ở tử. Cho $\zeta_1, \dots, \zeta_{M-K}$ là các không điểm và $p_1, \dots, p_N$ là các cực điểm trong $\mathbb{C} \setminus \{0\}$, mỗi điểm được viết lặp lại một số lần bằng cấp của nó. Khi đó
$$ |\hat h(\omega)| = |b_K|\, \frac{\prod_i |e^{i\omega} - \zeta_i|}{\prod_j |e^{i\omega} - p_j|} . $$ {#eq:ztrf-distances}
:::

::: proof
Phân tích $B$ và $A$ thành thừa số như các đa thức theo $\frac1z$: $H(z) = b_K z^{-K} \prod_i (1 - \zeta_i/z) \big/ \prod_j (1 - p_j/z)$. Với $|z| = 1$ ta có $|z^{-K}| = 1$ và $|1 - \zeta/z| = |z - \zeta|$.
:::

Hãy đi dọc đường tròn đơn vị từ $1$ (tần số $0$) đến $-1$ (tần số $\pi$). Gần một cực điểm thì độ lợi cao, gần một không điểm thì độ lợi thấp, và một không điểm nằm trên đường tròn loại bỏ tần số của nó (@fig:ztrf-surface, @fig:ztrf-distances).

::: figure fig:ztrf-surface {fig=c6-ztrf-surface width=1}
(a) Các đường mức của $20 \log_{10} |H(z)|$, cách nhau 6 dB, so với giá trị 1, với $H(z) = \frac{1 - 1/z^2}{1 - 1.8 \cos(\pi/4)/z + 0.81/z^2}$. Dấu chéo: các cực điểm $0.9\, e^{\pm i\pi/4}$. Vòng tròn nhỏ: các không điểm $\pm 1$. Đường tròn đơn vị vẽ đậm, và đường 0 dB màu đen. (b) Độ cao dọc theo đường tròn đơn vị là độ lợi, tính bằng đêxiben so với 1.
:::

Một **bộ cộng hưởng số** là bộ lọc đệ quy với một cặp cực điểm ở gần đường tròn,
$$ y[n] = b_0\, x[n] + 2r \cos \omega_0\; y[n-1] - r^2\, y[n-2] , \qquad 0 < r < 1 , \; 0 < \omega_0 < \pi . $$ {#eq:ztrf-resonator}
Các cực điểm của nó là $re^{\pm i\omega_0}$, và đáp ứng xung của nó là $b_0\, r^n\, \frac{\sin (n+1)\omega_0}{\sin \omega_0}$, một âm tắt dần. Lấy $r = 0.95$, $\omega_0 = \frac{\pi}{4}$ và $b_0 = 1$. Tại $\omega_0$ các khoảng cách là $1 - r = 0.05$ và $|1 - re^{-2i\omega_0}| = \sqrt{1 + r^2} = 1.3793$. Độ lợi là $\frac{1}{0.05 \cdot 1.3793} = 14.50$. Muốn có một đỉnh nhọn thì $r$ phải gần $1$, và khi đó âm tắt chậm.

::: figure fig:ztrf-distances {fig=c6-ztrf-distances width=0.95}
Độ lợi của $H(z) = \frac{1 - 1/z^2}{1 - 1.8 \cos(\pi/4)/z + 0.81/z^2}$ nhìn qua các khoảng cách. (a) Điểm $e^{i\omega}$ tại $\omega = 1$ cùng khoảng cách từ nó đến hai không điểm (nét đứt) và đến hai cực điểm (nét liền). (b) Tích các độ dài nét đứt chia cho tích các độ dài nét liền là độ lợi tại $\omega = 1$ (dấu chấm).
:::

## Chặn một dải hẹp tại 50 Hz

Để loại bỏ tần số $\omega_0$ ta cần các không điểm $e^{\pm i\omega_0}$. Để giữ các tần số khác, hãy đặt một cực điểm ở gần mỗi không điểm. Ở xa cặp này hai khoảng cách gần bằng nhau, và chúng khử nhau.

::: definition def:ztrf-notch (Bộ lọc chặn dải hẹp)
Cho $0 < \omega_0 < \pi$ và $0 < r < 1$. **Bộ lọc chặn dải hẹp** tại $\omega_0$ với bán kính $r$ là bộ lọc đệ quy có hàm truyền
$$ H(z) = \frac{1 - 2\cos\omega_0\, z^{-1} + z^{-2}}{1 - 2r\cos\omega_0\, z^{-1} + r^2 z^{-2}} . $$ {#eq:ztrf-notch}
:::

::: lean def:ztrf-notch
:::

Hệ số đầu tiên của bộ lọc là $1$, nên độ lợi ở xa $\omega_0$ chỉ gần bằng $1$.

::: example ex:ztrf-notch (Bộ lọc chặn dải hẹp tại 50 Hz)
Với 8000 mẫu mỗi giây, tiếng ù có $\omega_0 = 2\pi \cdot \frac{50}{8000} = 0.03927$. Lấy $r = 0.99$. Độ lợi tại 60 Hz là bao nhiêu? Điểm $e^{i\omega}$ cách không điểm khoảng $d = 2\pi \cdot \frac{10}{8000} = 0.00785$. Cực điểm nằm sâu $0.01$ bên trong đường tròn, nên nó cách điểm đó khoảng $\sqrt{d^2 + 0.01^2} = 0.01272$. Không điểm kia và cực điểm kia gần như khử nhau. Vậy độ lợi vào khoảng $\frac{0.00785}{0.01272} = 0.618$, và chương trình cho $0.6178$.

Với $r = 0.9$ độ lợi tại 60 Hz chỉ còn $0.0523$, và tại 200 Hz là $0.7291$. Bộ lọc này làm yếu cả các âm thấp của giọng nói. Cái giá của một dải chắn hẹp là thời gian. Sau khi tiếng ù bắt đầu, đầu ra chứa một phần tắt dần như $r^n$ (@fig:ztrf-notch). Phải mất 459 mẫu (57 ms) để $r^n$ giảm xuống $1$ phần trăm với $r = 0.99$, và 44 mẫu với $r = 0.9$.
:::

::: figure fig:ztrf-notch {fig=c6-ztrf-notch width=1}
Bộ lọc chặn dải hẹp tại 50 Hz với 8000 mẫu mỗi giây. (a) Độ lợi với $r = 0.99$ (nét liền) và $r = 0.9$ (nét đứt). Dấu chấm đánh dấu độ lợi $0.6178$ tại 60 Hz. (b) Đầu ra khi đầu vào là một tiếng ù 50 Hz bắt đầu tại thời điểm 0, với cùng hai bộ lọc đó.
:::

## Các bộ lọc chỉ làm thay đổi pha

::: definition def:ztrf-all-pass (Bộ lọc toàn thông)
Một **bộ lọc toàn thông** là một bộ lọc ổn định với $|\hat h(\omega)| = 1$ với mọi $\omega$.
:::

::: lean def:ztrf-all-pass
:::

Phép làm trễ $z^{-1}$ là một bộ lọc như vậy. Các bộ lọc khác ghép một cực điểm $p$ với một không điểm tại $1/\bar p$, ảnh đối xứng của $p$ qua đường tròn đơn vị.

::: proposition prop:ztrf-all-pass (Các bộ lọc toàn thông) {lean="none: thư viện này chỉ có phần (b), chưa có việc bộ lọc là bộ lọc thông tất"}
(a) Cho $|p| < 1$. Bộ lọc đệ quy với
$$ H_p(z) = \frac{z^{-1} - \bar p}{1 - p\, z^{-1}} $$ {#eq:ztrf-all-pass}
là một bộ lọc toàn thông nhân quả. Cực điểm của nó là $p$, và với $p \ne 0$ không điểm của nó là $1/\bar p$. Tích của các thừa số như vậy và của các hằng số có môđun $1$ cũng là bộ lọc toàn thông.

(b) $|H_p(z)| < 1$ khi $|z| > 1$, và $|H_p(z)| > 1$ khi $|z| < 1$ với $z \ne 0, p$.

(c) Trễ nhóm của $H_p$ là $\tau(\omega) = \dfrac{1 - |p|^2}{|e^{i\omega} - p|^2} > 0$.
:::

Chứng minh là @exr:ztrf-all-pass. Trên đường tròn $\bar z = z^{-1}$, nên $|z^{-1} - \bar p| = |\bar z - \bar p| = |z - p| = |1 - p z^{-1}|$. Theo @eq:ltis-inversion, một bộ lọc toàn thông giữ nguyên năng lượng của mọi tín hiệu trong $\ell^2$. Với $p = 0.5$ độ trễ là $3$ mẫu tại tần số $0$ và $\frac13$ mẫu tại $\pi$, nên các sóng chậm đến muộn hơn các sóng nhanh.

Một thừa số toàn thông cũng lấy đối xứng một không điểm. Nếu $H$ có không điểm $\zeta$ với $0 < |\zeta| < 1$ thì $H \cdot H_\zeta$ có không điểm $1/\bar\zeta$ thay vào chỗ của nó, và có cùng độ lợi.

::: check chk:ztrf-geometry
1. Các không điểm của trung bình $\frac14(1 + z^{-1} + z^{-2} + z^{-3})$ nằm ở đâu? Nó loại bỏ những tần số nào?
2. Bộ lọc đệ quy thực bậc 2 nào có độ lợi $0$ tại các tần số $0$ và $\pi$ và có các cực điểm $\pm 0.9i$? Độ lợi của nó lớn nhất ở đâu?
3. Một bộ lọc ổn định có không điểm $3$. Nhân $H$ với một thừa số toàn thông để không điểm chuyển vào bên trong đường tròn. Đó là thừa số nào?
:::
