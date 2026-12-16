---
title: Lời giải
source: content/N5-complex-analysis/03-cauchy-theorem/solutions.md
source_hash: "beb55b7b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cint-curves
1. Đoạn thẳng là $z(t) = 1 + t(i - 1)$ với $0 \le t \le 1$, với $z'(t) = i - 1$. Đường tròn là $z(t) = -1 + 2e^{it}$ với $0 \le t \le 2\pi$, với $z'(t) = 2i e^{it}$.
2. Của $-C(0, 1)$, nhờ phép đổi biến $t \mapsto 2\pi - t$.
3. Các cạnh có độ dài $3$, $4$ và $5$, nên độ dài là $12$.
:::

::: answer chk:cint-contour-integral
1. Với $z = t(1 + i)$ và $dz = (1 + i) \, dt$, tích phân là $(1 + i)^3 \int_0^1 t^2 \, dt = \frac{(1 + i)^3}{3} = \frac{-2 + 2i}{3}$.
2. Trên đoạn thẳng $z^2 = 2i t^2$ có phần thực $0$, nên $|e^{z^2}| = 1$. Độ dài là $\sqrt2$, và cận là $\sqrt2$.
3. Tích phân thứ nhất bằng $0$ và tích phân thứ hai bằng $3 \cdot 2\pi i = 6\pi i$, theo @prop:cint-circle-powers.
:::

::: answer chk:cint-primitives
1. Một nguyên hàm là $z^3 - z^2$. Giá trị của nó tại $2i$ là $-8i + 4$, và tại $1$ là $0$. Vậy tích phân bằng $4 - 8i$.
2. Có, $-1/z$ là một nguyên hàm của $1/z^2$. Hàm $1/z$ không có nguyên hàm, theo @ex:cint-no-log.
3. Trong định nghĩa của $F$. Mỗi điểm $z$ phải được nối với điểm cố định bằng một đường gấp khúc trong $U$, và một miền có tính chất này vì nó liên thông.
:::

::: answer chk:cint-goursat
1. Điểm $z_0$ nằm trong mỗi $T_n$, và $z \in \partial T_n$ cũng vậy. Hai điểm của một tập cách nhau không quá đường kính của nó.
2. Tích phân bằng $0$ theo cả hai cách. Một nguyên hàm là $z^3/3$, và một đường cong đóng bắt đầu và kết thúc tại cùng một điểm.
3. Điểm $z_0$ chung của mọi $T_n$ nằm trong $T$, và $f$ phải khả vi tại đó.
:::

::: answer chk:cint-disc
1. Có, đối với mỗi điểm thực $c \in (-2, 1)$, và không đối với điểm nào khác. Một đoạn thẳng từ một $c$ như vậy chỉ gặp trục thực tại $c$, hoặc nằm trên trục thực ở bên trái $1$.
2. Cả hai tích phân đều bằng $0$. Hàm dưới dấu tích phân thứ nhất là hàm nguyên. Hàm thứ hai chỉnh hình trên đĩa $D(3, 2)$, vì $|3 \mp i| = \sqrt{10} > 2$.
3. Ở đây $\partial f/\partial \bar z = 2 z \bar z = 2|z|^2$, nên tích phân là $2i \int_0^{2\pi} \int_0^1 2r^2 \, r \, dr \, d\theta = 2i \cdot 2\pi \cdot \frac12 = 2\pi i$.
:::

::: answer chk:cint-index
1. Đường cong đi ba lần quanh $0$ theo chiều kim đồng hồ, nên $n(\gamma, 0) = -3$.
2. Theo @ex:cint-index-circle, tích phân thứ nhất bằng $2\pi i$, vì $\frac12$ nằm bên trong đường tròn. Tích phân thứ hai bằng $0$, vì $2$ nằm trong thành phần không bị chặn.
3. Mỗi góc bằng $\operatorname{Arg}(i) = \frac{\pi}{2}$. Tổng là $2\pi$, và chỉ số bằng $1$.
:::

::: answer chk:cint-homotopy
1. Ánh xạ $H(s, t) = e^{2\pi i s} + 3t$ là một đồng luân trong $\mathbb{C}$. Không đồng luân nào tránh được $0$: trong $\mathbb{C} \setminus \{0\}$ các tích phân của $1/z$ sẽ bằng nhau, nhưng chúng là $2\pi i$ và $0$.
2. Có. Ánh xạ $(r, \theta) \mapsto r e^{i\theta}$ đưa hình chữ nhật lồi $(1, 2) \times (-\pi, \pi)$ lên hình vành khăn có vết cắt, với ánh xạ ngược liên tục $z \mapsto (|z|, \operatorname{Arg} z)$.
3. Không. Tích phân của $1/z$ dọc $C(0, 1)$ bằng $2\pi i \ne 0$, nên @thm:cint-simply-connected không đúng ở đó.
:::

::: answer chk:cint-general
1. Chỉ số bằng $2$ với $|a| < 1$, bằng $1$ với $1 < |a| < 2$ và bằng $0$ với $|a| > 2$.
2. Với $0 < \rho_1 < \rho_2 < 1$ chu trình $C(0, \rho_2) - C(0, \rho_1)$ có chỉ số $1 - 1 = 0$ tại $0$, và $0$ tại mỗi $a$ với $|a| \ge 1$. Vậy @thm:cint-general cho các tích phân bằng nhau.
3. Vì $\frac{z}{z^2 - 1} = \frac12 \big( \frac{1}{z - 1} + \frac{1}{z + 1} \big)$, mỗi đường tròn nhỏ cho $\pi i$, và tích phân bằng $2\pi i$.
:::

## Bài tập

::: solution exr:cint-compute-integrals
1. Một nguyên hàm của $z^2 + 1$ là $\frac{z^3}{3} + z$. Vì $(2 + i)^3 = 2 + 11i$, tích phân thứ nhất bằng $\frac{2 + 11i}{3} + 2 + i = \frac{8 + 14i}{3}$. Với tích phân thứ hai, $z = 1 + t(i - 1)$, $\bar z = 1 - t(1 + i)$ và $dz = (i - 1) \, dt$. Vậy tích phân là $(i - 1) \int_0^1 (1 - t(1 + i)) \, dt = (i - 1) \frac{1 - i}{2} = i$.
2. Đa thức có nguyên hàm, nên tích phân thứ nhất bằng $0$. Tích phân thứ hai bằng $2\pi i$ theo @prop:cint-circle-powers.
3. Trên cạnh phải,
$$ \int_{-1}^{1} \frac{i \, dy}{1 + iy} = i \int_{-1}^{1} \frac{1 - iy}{1 + y^2} \, dy = i \int_{-1}^{1} \frac{dy}{1 + y^2} = \frac{\pi i}{2} , $$
vì phần lẻ có tích phân bằng $0$. Ánh xạ $z \mapsto iz$ đưa mỗi cạnh tới cạnh kế tiếp, và $\frac{d(iz)}{iz} = \frac{dz}{z}$. Vậy mỗi cạnh cho $\frac{\pi i}{2}$, và toàn bộ tích phân bằng $2\pi i$. Điều này khớp với chỉ số $1$ của hình vuông đối với $0$.
:::

::: solution exr:cint-length-estimates
1. Trên $|z| = 2$ ta có $|e^z| = e^{\operatorname{Re} z} \le e^2$ và $|z^2 + 1| \ge 4 - 1 = 3$. Độ dài là $4\pi$, nên cận là $\frac{4\pi e^2}{3}$.
2. Mỗi điểm của đoạn thẳng có $\operatorname{Im} z = 1$, nên $|z| \ge 1$ và $|z^{-4}| \le 1$. Độ dài là $2$.
3. Với $R > 2$ ta có $|z^2 + 4| \ge R^2 - 4$ trên $S_R$, có độ dài $\pi R$. Tích phân không quá $\frac{\pi R}{R^2 - 4}$, có dáng điệu như $\frac{\pi}{R}$.
:::

::: solution exr:cint-indices-picture
1. Ở đây $\gamma(t) = \frac32 \cos t + \frac{i}{2} \sin t$, một elip đi ngược chiều kim đồng hồ. Vậy $n(\gamma, 0) = 1$ và $n(\gamma, 2) = 0$, vì $2$ nằm bên ngoài.
2. Với $t \in (\frac{2\pi}{3}, \frac{4\pi}{3})$ thừa số $1 + 2\cos t$ âm, và đường cong đi qua một vòng nhỏ bên trong gặp trục thực tại $0$ và $1$. Vòng ngoài gặp trục thực tại $0$ và $3$. Tia từ $0.5$ sang phải cắt đường cong tại $1$ và $3$, cả hai lần đều đi lên, nên chỉ số bằng $2$. Tia từ $2$ sang phải chỉ cắt tại $3$, và chỉ số bằng $1$. Tia từ $-1$ sang trái không cắt đường cong, nên chỉ số bằng $0$.
3. Các đường tròn không gặp nhau, vì $|2 - 0| = 2 > 1 + \frac12$. Chỉ số bằng $2$ với $|a| < 1$, bằng $-1$ với $|a - 2| < \frac12$ và bằng $0$ tại mọi điểm khác ngoài vết.
:::

::: solution exr:cint-reverse-join
1. Cả hai đường cong đều đi từ $0$ tới $1 + i$. Với $f(z) = z$ cả hai tích phân đều bằng $\frac{(1 + i)^2}{2} = i$. Với $\bar z$, đoạn thẳng $\gamma_1$ cho $\int_0^1 t \, dt = \frac12$, và $\gamma_2$ với $z = 1 + it$ cho $\int_0^1 (1 - it) i \, dt = i + \frac12$, nên $\gamma_1 + \gamma_2$ cho $1 + i$. Dọc $-\gamma_3$, $z = t(1 + i)$ và $\int_0^1 t(1 - i)(1 + i) \, dt = 1$.
2. Hàm $z$ có nguyên hàm $z^2/2$, nên tích phân của nó chỉ phụ thuộc vào các điểm đầu mút. Hàm $\bar z$ không có nguyên hàm. Hiệu $i$ là tích phân dọc tam giác đóng, bằng $2i$ nhân diện tích $\frac12$ của nó, như trong @exr:cint-conjugate-area.
3. Độ dài là $1 + 1 + \sqrt2 = 2 + \sqrt2$.
:::

::: solution exr:cint-conjugate-area
1. Với $z = c + re^{it}$ ta được $\bar z \, dz = (\bar c + re^{-it}) \, ire^{it} \, dt = (i r \bar c e^{it} + ir^2) \, dt$. Số hạng thứ nhất có tích phân bằng $0$, và số hạng thứ hai cho $2\pi i r^2$.
2. Hàm $f(z) = \bar z$ trơn, với $\partial f/\partial \bar z = 1$. Theo @eq:cint-green, $\oint_\gamma \bar z \, dz = 2i \iint_D 1 \, dx \, dy = 2i \operatorname{Area}(D)$.
3. Tam giác có diện tích $\frac12$, nên tích phân bằng $i$, như đã tìm được trong @sec:cint-goursat.
:::

::: solution exr:cint-primitive-gauss
1. Một nguyên hàm là $F(z) = \frac12 e^{z^2}$. Tích phân bằng $F(-1) - F(1) = \frac12 (e - e) = 0$.
2. Đường cong đi từ $\gamma(0) = 0$ tới $\gamma(1) = 1$, nên tích phân bằng $\frac12 (e - 1)$.
3. Hàm $e^{z^2}$ là hàm nguyên, và $\mathbb{C}$ có dạng hình sao, nên @thm:cint-cauchy-disc cho một nguyên hàm. Nếu $(p e^{z^2})' = e^{z^2}$ thì $p' + 2zp = 1$. Với $p \ne 0$ có bậc $d$, vế trái có bậc $d + 1 \ge 1$, và với $p = 0$ vế trái bằng $0$. Cả hai đều không phải hằng số $1$.
:::

::: solution exr:cint-two-paths
1. Trên nửa mặt phẳng phải, nhánh chính của lôgarit là một nguyên hàm, nên nửa bên phải cho $\log i - \log(-i) = \pi i$. Nửa bên trái là $e^{it}$ với $t$ đi từ $-\frac{\pi}{2}$ xuống $-\frac{3\pi}{2}$, và cho $\int i \, dt = -\pi i$.
2. Đặt $L(z) = \log |z| + i\theta$ với $z = |z| e^{i\theta}$ và $0 < \theta < 2\pi$. Hàm này chỉnh hình trên mặt phẳng bị cắt dọc $[0, \infty)$, với $L' = 1/z$ và $L(-1) = \pi i$. Nửa bên trái của đường tròn nằm trong mặt phẳng này. Vậy tích phân bằng $L(i) - L(-i) = \frac{\pi i}{2} - \frac{3\pi i}{2} = -\pi i$.
3. Tích phân bằng $\int_{-\pi/2}^{5\pi/2} i \, dt = 3\pi i$. Nếu $\gamma_1$ và $\gamma_2$ đi từ $-i$ tới $i$ thì $\gamma_1 - \gamma_2$ là đường cong đóng, và tích phân dọc nó bằng $2\pi i$ nhân chỉ số của nó đối với $0$. Vậy mọi giá trị đều nằm trong $\pi i + 2\pi i \mathbb{Z}$. Mỗi giá trị $\pi i + 2\pi i k$ đều xuất hiện: lấy nửa bên phải nối sau $k$ vòng quanh $C(0, 1)$ từ $-i$, đi ngược lại nếu $k < 0$.
:::

::: solution exr:cint-index-components
1. Với $|h| < \delta/2$, trong đó $\delta$ là khoảng cách từ $a$ tới $\gamma^*$,
$$ \frac{1}{z - a - h} - \frac{1}{z - a} = \frac{h}{(z - a - h)(z - a)} . $$
Chia cho $2\pi i h$ rồi lấy tích phân. Khi $h \to 0$, hàm dưới dấu tích phân hội tụ đều về $(z - a)^{-2}$ trên $\gamma^*$, vì các mẫu số luôn lớn hơn $\delta^2/2$. Áp dụng @prop:cint-uniform-limit cho mỗi dãy $h_n \to 0$.
2. Hàm $(z - a)^{-2}$ có nguyên hàm $-(z - a)^{-1}$ trên $\mathbb{C} \setminus \{a\}$, nên tích phân của nó dọc đường cong đóng $\gamma$ bằng $0$.
3. Một thành phần của tập mở $\mathbb{C} \setminus \gamma^*$ là mở và liên thông, nên nó là một miền, và một hàm có đạo hàm $0$ trên một miền là hằng (@thm:hol-zero-derivative). Chương trình của @alg:cint-index, với đường limaçon được lấy là một đường gấp khúc có $400$ đỉnh, trả về $2$, $1$ và $0$ tại $0.5$, $2$ và $-1$.
:::

::: solution exr:cint-exp-series
1. Chuỗi $e^z / z = \sum_{n \ge 0} z^{n - 1}/n!$ hội tụ đều trên đường tròn. Chỉ còn lại số hạng $n = 0$, và tích phân bằng $2\pi i$.
2. Với $z = e^{it}$, $\frac{e^z}{z} \, dz = i e^{e^{it}} \, dt$, và $e^{e^{it}} = e^{\cos t} (\cos(\sin t) + i \sin(\sin t))$. Vậy $i \int_0^{2\pi} e^{e^{it}} \, dt = 2\pi i$. Phần thực và phần ảo của $\int_0^{2\pi} e^{e^{it}} \, dt = 2\pi$ cho hai tích phân.
3. Lúc này chỉ còn lại số hạng $n = 1$, và $\oint \frac{e^z}{z^2} \, dz = 2\pi i$. Với $z = e^{it}$, biểu thức dưới dấu tích phân là $i e^{\cos t} e^{i(\sin t - t)} \, dt$. Vậy $\int_0^{2\pi} e^{\cos t} \cos(t - \sin t) \, dt = 2\pi$.
:::

::: solution exr:cint-trapezoid-compute
1. Các sai số $|T_N| = 2\pi/(2^N - 1)$ xấp xỉ $0.2027$, $6.142 \cdot 10^{-3}$, $5.992 \cdot 10^{-6}$ và $5.715 \cdot 10^{-12}$ với $N = 5$, $10$, $20$ và $40$. Chương trình cho các giá trị này, sai khác chỉ do sai số làm tròn cỡ $10^{-16}$.
2. Tổng là $\frac{1}{N} \sum_k e^{z_k} z_k^{-k}$, và tổng các lũy thừa của $\omega$ giữ lại các số hạng $z^m/m!$ với $N$ chia hết $m - k$. Vậy $\frac{1}{2\pi i} T_N = \sum_{j \ge 0} \frac{1}{(k + jN)!}$, và sai số không quá khoảng $1/32! \approx 3.8 \cdot 10^{-36}$. Chương trình cho $1/k!$ đúng tới chữ số cuối.
3. Lúc này $a_m = -1.1^{-m - 1}$, và @eq:cint-trapezoid-error cho sai số $2\pi/(1.1^N - 1)$, xấp xỉ $10.3$, $3.94$, $1.10$ và $0.142$. Tỉ số $q = r/\rho = 1/1.1$ gần $1$, vì cực điểm tại $1.1$ nằm gần đường tròn.
:::

::: solution exr:cint-lean
Hai bổ đề cho hai mệnh đề, khi số mũ được viết dưới dạng số nguyên.

```lean
import Mathlib

open Complex

example (c : ℂ) : (∮ z in C(c, 1), (z - c)⁻¹) = 2 * Real.pi * I :=
  circleIntegral.integral_sub_center_inv c one_ne_zero

example (c : ℂ) (R : ℝ) : (∮ z in C(c, R), (z - c) ^ (2 : ℤ)) = 0 :=
  circleIntegral.integral_sub_zpow_of_ne (by norm_num) c c R
```

Bổ đề thứ nhất cần $R \ne 0$, như trong @prop:cint-circle-powers, vì đường tròn bán kính $0$ cho $0$. Bổ đề thứ hai đúng với mọi tâm $w$ và mọi $R$. Với $n \ne -1$, giá trị bằng $0$ khi hàm có nguyên hàm trên đường tròn. Mathlib định nghĩa tích phân của một hàm không khả tích là $0$, nên các trường hợp $w$ nằm trên đường tròn không cần giả thiết nào.
:::

::: solution exr:cint-goursat-rectangle
1. Bốn biên gộp lại đi dọc $\partial Q$ một lần, và dọc mỗi đoạn bên trong hai lần theo hai hướng ngược nhau. Các tích phân đó triệt tiêu nhau.
2. Gọi $d$ là đường chéo và $\ell$ là chu vi của $Q$. Một trong bốn phần, $Q_1$, có $|\oint_{\partial Q_1} f| \ge \frac14 |\oint_{\partial Q} f|$. Lặp lại, ta được các hình chữ nhật lồng nhau $Q_n$ với đường chéo $d/2^n$, chu vi $\ell/2^n$ và $|\oint_{\partial Q} f| \le 4^n |\oint_{\partial Q_n} f|$. Điểm chung $z_0$ của chúng nằm trong $U$. Viết $f(z) = f(z_0) + f'(z_0)(z - z_0) + \eta(z)(z - z_0)$ với $\eta(z) \to 0$. Phần tuyến tính có nguyên hàm, nên $|\oint_{\partial Q_n} f| \le \max_{Q_n} |\eta| \cdot \frac{d}{2^n} \cdot \frac{\ell}{2^n}$. Do đó $|\oint_{\partial Q} f| \le d \ell \max_{Q_n} |\eta| \to 0$. Đường chéo và chu vi của $Q$ thay cho đường kính và chu vi của $T$.
3. Trên một đĩa trong $U$, @exr:cint-primitive-rectangles cho một nguyên hàm, nên tích phân dọc $\partial T$ bằng $0$ với mỗi tam giác nằm trong đĩa. Với một tam giác $T \subseteq U$, các đĩa trong $U$ phủ tập compact $T$. Gọi $\lambda$ là một số Lebesgue của phủ này (@thm:cpt-lebesgue-number). Chia $T$ bằng cách chia theo trung điểm cho tới khi mỗi tam giác nhỏ có đường kính nhỏ hơn $\lambda$. Mỗi tam giác nhỏ nằm trong một đĩa, và các tích phân dọc biên cộng lại thành $\oint_{\partial T} f$, như trong @eq:cint-four-triangles.
:::

::: solution exr:cint-primitive-rectangles
1. Đỉnh $w = \operatorname{Re} z + i \operatorname{Im} c$ có $|w - c| = |\operatorname{Re}(z - c)| \le |z - c|$. Mỗi điểm của hai đoạn thẳng cách $c$ không quá $|z - c| < R$. Vậy $\sigma_z$ nằm trong $D$.
2. Với $h$ thực, các đường $\sigma_{z + h}$ và $\sigma_z$ cùng với $[z, z + h]$ bao một hình chữ nhật có các cạnh song song với các trục, có thể có chiều rộng $0$. Tích phân dọc biên của nó bằng $0$, nên $F(z + h) - F(z) = \int_{[z, z + h]} f$. Với $h$ thuần ảo, $\sigma_{z + h}$ là $\sigma_z$ nối tiếp bởi $[z, z + h]$.
3. Như trong @lem:cint-derivative-integral, $\int_{[z, z + h]} f = h f(z) + o(|h|)$. Vậy $\partial F/\partial x = f$ và, với $h = ik$, $\partial F/\partial y = i f$. Cả hai đạo hàm riêng đều liên tục, và $\partial F/\partial y = i \, \partial F/\partial x$. Vậy $F$ chỉnh hình theo @thm:hol-cr-sufficient, với $F' = \partial F/\partial x = f$.
:::

::: solution exr:cint-close-curves
1. Giá trị lớn nhất tồn tại và nhỏ hơn $\delta$, nên $\eta > 0$. Cả hai đường cong đều liên tục đều, điều này cho $n$. Đặt $t_j = \frac{j}{n}$. Với $s \in [t_j, t_{j + 1}]$, $|\gamma_0(s) - \gamma_0(t_j)| < \eta/2$ và
$$ |\gamma_1(s) - \gamma_0(t_j)| \le |\gamma_1(s) - \gamma_1(t_j)| + |\gamma_1(t_j) - \gamma_0(t_j)| < \frac{\eta}{2} + \delta - \eta < \delta . $$
2. Gọi $F_j$ là một nguyên hàm của $f$ trên $D_j = D(\gamma_0(t_j), \delta)$, và đặt $\sigma_j = [\gamma_0(t_j), \gamma_1(t_j)]$. Đoạn thẳng $\sigma_j$ nằm trong $D_j$ và trong $D_{j - 1}$, là các tập lồi chứa cả hai điểm đầu mút của nó. Theo @thm:cint-primitive-integral, tích phân của $f$ dọc đường đi theo $\gamma_0$ trên $[t_j, t_{j + 1}]$, rồi $\sigma_{j + 1}$, rồi $\gamma_1$ ngược lại trên $[t_j, t_{j + 1}]$, rồi $\sigma_j$ ngược lại, bằng $0$. Cộng theo $j$. Các đoạn $\sigma_j$ triệt tiêu nhau, vì $\sigma_n = \sigma_0$ với các đường cong đóng. Vậy $\oint_{\gamma_0} f - \oint_{\gamma_1} f = 0$.
3. Lấy $U = \mathbb{C} \setminus \{a\}$ và $f(z) = 1/(z - a)$. Khi đó $D(\gamma_0(s), \delta) \subseteq U$ với mọi $s$. Với một đường gấp khúc đi qua các điểm $\gamma_0(t_j)$, được tham số hóa tuyến tính trên mỗi $[t_j, t_{j + 1}]$, tính liên tục đều của $\gamma_0$ cho $|\gamma_0(s) - P(s)| < \delta$ khi $N$ đủ lớn.
:::

::: solution exr:cint-square-root
1. Theo @cor:cint-log-simply-connected, có $g$ với $e^g = f$, và $h = e^{g/2}$ thỏa $h^2 = f$. Khi đó $-h$ là căn bậc hai thứ hai. Nếu $h_1^2 = h_2^2 = f$, thương $h_1/h_2$ liên tục với giá trị trong $\{1, -1\}$, nên nó là hằng trên miền $U$ theo @prop:mcon-constant.
2. Nếu $1 - 1/z^2 = -s$ với $s \ge 0$ thì $z^2 = 1/(1 + s) \in (0, 1]$ và $z \in [-1, 1]$. Vậy với $z \notin [-1, 1]$, giá trị $1 - 1/z^2$ nằm trong mặt phẳng có vết cắt, nơi nhánh chính của căn bậc hai chỉnh hình. Hàm $h(z) = z \sqrt{1 - 1/z^2}$ chỉnh hình ở đó, và $h(z)^2 = z^2 - 1$. Vậy @cor:cint-log-simply-connected cho một điều kiện đủ, không phải điều kiện cần.
3. Từ $h^2 = z$ ta được $2 h h' = 1$, nên $h$ không có không điểm và $h'/h = \frac{1}{2z}$. Vậy $\oint_{C(0, 1)} \frac{h'}{h} \, dz = \pi i$. Với $w = h(z)$, cùng tích phân đó là $\oint_{h \circ C(0, 1)} \frac{dw}{w}$, bằng $2\pi i$ nhân một số nguyên theo @thm:cint-index-integer. Giá trị $\pi i$ không có dạng này.
:::

::: solution exr:cint-fresnel
1. Trên cung $z = Re^{i\theta}$ ta có $|e^{-z^2}| = e^{-R^2 \cos 2\theta}$. Hàm $\cos 2\theta$ lõm trên $[0, \frac{\pi}{4}]$, nên nó nằm trên dây cung $1 - \frac{4\theta}{\pi}$ của nó. Vậy tích phân dọc cung không quá
$$ R \int_0^{\pi/4} e^{-R^2 (1 - 4\theta/\pi)} \, d\theta = \frac{\pi}{4R} \big( 1 - e^{-R^2} \big) \to 0 . $$
Ước lượng theo độ dài ở đây chỉ cho cận $\frac{\pi R}{4}$, vì $\cos 2\theta = 0$ tại $\theta = \frac{\pi}{4}$.
2. Trên tia $z = t e^{i\pi/4}$ ta có $z^2 = it^2$ và $dz = e^{i\pi/4} \, dt$. Theo @thm:cint-cauchy-disc, $\int_0^R e^{-x^2} \, dx + \int_{\text{cung}} e^{-z^2} \, dz - e^{i\pi/4} \int_0^R e^{-it^2} \, dt = 0$. Khi $R \to \infty$, @thm:gaussian-integral cho $e^{i\pi/4} \int_0^\infty e^{-it^2} \, dt = \frac{\sqrt{\pi}}{2}$.
3. Vì $e^{-i\pi/4} = \frac{1 - i}{\sqrt2}$ và $e^{-it^2} = \cos t^2 - i \sin t^2$, phần thực và phần ảo cho $\int_0^\infty \cos t^2 \, dt = \int_0^\infty \sin t^2 \, dt = \frac{\sqrt{\pi}}{2\sqrt2}$.
:::

::: solution exr:cint-dixon
1. Ngoài đường chéo, $g$ liên tục. Gần một điểm $(w_0, w_0)$, lấy một đĩa $D \subseteq U$ tâm $w_0$. Với $z, w \in D$, hàm $f$ là một nguyên hàm của $f'$, nên $f(z) - f(w) = \int_{[w, z]} f'$, và
$$ g(z, w) = \int_0^1 f'(w + s(z - w)) \, ds , $$
kể cả khi $z = w$. Vì $f'$ liên tục, biểu thức này liên tục theo $(z, w)$.
2. Với $w \in U \cap V$, $h(w) = \oint_\Gamma \frac{f(z)}{z - w} \, dz - 2\pi i \, n(\Gamma, w) f(w)$, và số hạng cuối bằng $0$. Một điểm nằm ngoài $U$ thì không nằm trên $\Gamma^*$ và có chỉ số $0$, nên nó nằm trong $V$. Tập $V$ mở theo @thm:cint-index-integer.
3. Trên $U$, $h$ liên tục, và tích phân của nó dọc biên của mỗi tam giác bằng $0$ theo định lý Fubini và định lý Goursat cho $g(\cdot, w)$. Theo định lý Morera của Chương 4, $h$ chỉnh hình ở đó. Trên $V$, $h$ là một tích phân kiểu Cauchy, chỉnh hình theo Chương 4. Tập $V$ chứa mọi $w$ có $|w|$ lớn, và ở đó $|h(w)| \le L(\Gamma) \max |f| / \operatorname{dist}(w, \Gamma^*) \to 0$. Vậy $h$ là một hàm nguyên bị chặn có giới hạn $0$, và $h = 0$ theo định lý Liouville. Với $w \in U \setminus \Gamma^*$, đây chính là công thức tích phân. Áp dụng cho $F(z) = (z - w) f(z)$, nó cho $0 = n(\Gamma, w) F(w) = \frac{1}{2\pi i} \oint_\Gamma f(z) \, dz$.
:::

::: solution exr:cint-pringsheim
1. Gọi một hình vuông là tốt nếu nó có một phép chia như vậy. Nếu cả bốn phần tư của một hình vuông đều tốt thì hình vuông đó tốt. Giả sử $Q$ không tốt. Khi đó có một phần tư không tốt, và lặp lại ta được các hình vuông lồng nhau $Q_n$ không tốt, có một điểm chung $z_0 \in U$. Vì $f$ khả vi tại $z_0$, có $r > 0$ với $|f(z) - f(z_0) - f'(z_0)(z - z_0)| < \varepsilon |z - z_0|$ khi $|z - z_0| < r$. Với $n$ lớn, $Q_n \subseteq D(z_0, r)$, và $Q_n$ cùng với điểm $z_0$ là một phép chia tốt của chính nó, mâu thuẫn.
2. Các tích phân dọc biên của các $Q_j$ cộng lại thành $\oint_{\partial Q} f$, vì các cạnh bên trong được đi hai lần theo hai hướng ngược nhau. Trên $Q_j$, trừ đi hàm tuyến tính $f(z_j) + f'(z_j)(z - z_j)$, hàm này có nguyên hàm. Phần còn lại không quá $\varepsilon \operatorname{diam}(Q_j)$ trên $\partial Q_j$, nên $|\oint_{\partial Q_j} f| \le 4\varepsilon \sqrt2 \, s_j^2$. Tổng không quá $4\sqrt2 \, \varepsilon \operatorname{Area}(Q)$, và $\varepsilon$ tùy ý.
3. Chứng minh bằng tam giác chọn ở mỗi bước phần có tích phân lớn nhất, nên nó đi theo một dãy lồng nhau duy nhất và không cần một phủ hữu hạn của $T$. Các tam giác có một đỉnh tại $c$ là thứ mà @cor:cint-primitive-star cần trên một tập hình sao. Hình chữ nhật chỉ cho một nguyên hàm qua các đường song song với các trục, như trong @exr:cint-primitive-rectangles, cách này dùng được trên một đĩa nhưng không trên mọi tập hình sao.
:::
