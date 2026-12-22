---
title: Lời giải
source: content/N5-complex-analysis/07-argument-principle/solutions.md
source_hash: "5f8a7556"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:argp-log-derivative
1. Theo @eq:argp-log-rules, $f'/f = 3/(z - 2) + 1 - 1/(z + 1)$. Các thặng dư là $3$ tại $2$ và $-1$ tại $-1$.
2. Hàm $\cos z$ có một không điểm đơn tại $\pi/2$, nên $(\cos z)'/\cos z$ có thặng dư $1$ tại đó theo @prop:argp-log-derivative-residues. Vậy $\tan z$ có thặng dư $-1$.
3. Với $|z|$ lớn, $\frac{p'}{p} = \frac{2}{z} \big( 1 - \frac{1}{z} \big) \big( 1 - \frac{2}{z} + \frac{5}{z^2} \big)^{-1} = \frac{2}{z} \big( 1 - \frac{1}{z} \big) \big( 1 + \frac{2}{z} - \frac{1}{z^2} + \dots \big) = \frac{2}{z} + \frac{2}{z^2} - \frac{6}{z^3} + \dots$. Vậy $s_1 = 2$ và $s_2 = -6$. Các nghiệm là $1 \pm 2i$, và quả thật $(1 + 2i)^2 + (1 - 2i)^2 = -6$.
:::

::: answer chk:argp-principle
1. Trong $D(0, 4)$ hàm $\tan z$ có các không điểm đơn $0$ và $\pm \pi$ và các cực điểm đơn $\pm \pi/2$. Các cực điểm tiếp theo $\pm 3\pi/2$ có môđun lớn hơn $4$. Tích phân bằng $3 - 2 = 1$.
2. Một đa thức không có cực điểm và có hữu hạn không điểm. Với $R$ lớn hơn môđun của mọi không điểm, đường tròn bao tất cả chúng, và cấp của chúng cộng lại bằng $n$.
3. Các không điểm của $f$ là các căn bậc năm của $-1/10$, với môđun $10^{-1/5} \approx 0.63 < 1$. Vậy ảnh của đường tròn quấn $5$ lần quanh $0$.
:::

::: answer chk:argp-rouche
1. Trên $|z| = 1$, $|z^4 + 3| \le 4 < 6 = |6z|$, nên đa thức có số không điểm trong $\mathbb{D}$ bằng số không điểm của $6z$, tức là một. Trên $|z| = 2$, $|6z + 3| \le 15 < 16 = |z^4|$, nên nó có bốn không điểm trong $D(0, 2)$.
2. Trên $|z| = 1$, $|z^6 + z - 1| \le 3 < 5 = |{-5z^4}|$. Vậy có bốn không điểm trong $\mathbb{D}$.
3. Với $f(z) = z$ và $g(z) = 2z$, $|f - g| = 1 = |f|$ trên đường tròn, nên bất đẳng thức ngặt không đúng. Khi đổi vai trò, $|g - f| = 1 < 2 = |g|$, và định lý áp dụng được. Cả hai hàm đều có một không điểm trong $\mathbb{D}$.
:::

::: answer chk:argp-open-mapping
1. Một đĩa chứa $0$ thì chứa $\varepsilon$ và $-\varepsilon$ với $\varepsilon > 0$ nhỏ, và hai số này có cùng bình phương. Trên nửa mặt phẳng phải, $z^2 = w^2$ cho $z = \pm w$, và $-w$ không nằm trong nửa mặt phẳng khi $w$ nằm trong đó.
2. Ảnh $f(U)$ nằm trên một đường tròn $|w| = c$, và không có đĩa nào nằm vừa trong một đường tròn. Nếu $f$ khác hằng, $f(U)$ sẽ mở và khác rỗng theo @thm:argp-open-mapping, điều này không thể xảy ra. Vậy $f$ là hằng.
3. Mỗi $w$ với $|w| < 1$ có một căn bậc hai $z$ với $|z| = |w|^{1/2} < 1$. Vậy ảnh là đĩa đơn vị, một tập mở.
:::

::: answer chk:argp-hurwitz
1. Các không điểm của $\cos(z/n)$ là $n \pi (k + 1/2)$, và môđun nhỏ nhất là $n\pi/2 > R$. Giới hạn là hằng số $1$, không có không điểm, và @thm:argp-hurwitz với một đĩa lớn hơn $D(0, R)$ cũng cho thấy không có không điểm với $n$ lớn.
2. Các không điểm của $f_n$ là $0$ và $\pm \sqrt{3/n}$, và giới hạn $z^3$ có một không điểm cấp $3$ tại $0$. Với $n > 12$, $\sqrt{3/n} < 1/2$, nên $f_n$ có ba không điểm trong $D(0, 1/2)$, cùng số lượng với $z^3$.
3. Có. Giới hạn là $z$. Mỗi $f_n$ đơn diệp: $f_n(z) = f_n(w)$ cho $(z - w)(1 + (z + w)/n) = 0$, và $|z + w| < 2 \le n$. Điều này khớp với @cor:argp-univalent-limits.
:::

::: answer chk:argp-counting
1. Các không điểm $0$ và $\pm 1$ nằm trong $D(0, 2)$, nên tích phân bằng $s_2 = 0 + 1 + 1 = 2$.
2. Theo @eq:argp-newton, $e_1 = 0$, $e_2 = (0 - 2)/2 = -1$ và $3 e_3 = e_2 s_1 - e_1 s_2 + s_3 = 0$. Đa thức là $z^3 - z$, với các không điểm $0$ và $\pm 1$.
3. Vì $\pi > 3$, không điểm duy nhất của $\sin z$ trong $D(0, 3)$ là $0$. Tích phân là tổng lũy thừa $s_1 = 0$.
:::

::: answer chk:argp-stability
1. Đa thức thứ nhất là $(z + 1)^3$, với mọi không điểm tại $-1$, nên nó ổn định. Với đa thức thứ hai, $a b = 2 < 3 = c$, nên nó không ổn định. Các không điểm của nó ở gần $-1.28$ và $0.14 \pm 1.53 i$.
2. Nếu $c = 0$, thì $0$ là một không điểm. Nếu $b = 0$ và $c > 0$, các không điểm $\pm i \sqrt c$ nằm trên trục. Ngoài ra $p(iy) = (c - y^2) + i b y$ không có không điểm. Với $b > 0$ và $c > 0$ đường cong đến từ hướng $-1$ trong nửa mặt phẳng dưới và cắt trục ảo âm, điểm $c > 0$ và trục ảo dương. Rồi nó trở về hướng $-1$ trong nửa mặt phẳng trên. Acgumen tăng thêm $2\pi$, nên $L - R = 2$ và $L = 2$. Với $b < 0$ đường cong chạy theo chiều ngược lại, độ biến thiên là $-2\pi$ và $R = 2$. Với $c < 0$ đường cong nằm trong nửa mặt phẳng trái, độ biến thiên là $0$ và $L = R = 1$.
3. Theo quy tắc cho đa thức bậc ba, nó ổn định đúng khi $k > 0$ và $2 \cdot 3 > k$, tức là $0 < k < 6$.
:::

## Bài tập

::: solution exr:argp-rouche-polynomials
Với $z^4 - 5z + 1$: trên $|z| = 1$, $|z^4 + 1| \le 2 < 5 = |5z|$, nên có một không điểm trong $\mathbb{D}$ và không có không điểm nào trên đường tròn. Trên $|z| = 2$, $|5z - 1| \le 11 < 16 = |z^4|$, nên cả bốn không điểm nằm trong $D(0, 2)$. Vậy ba không điểm nằm trong hình vành khăn. Môđun của chúng là $1.64$ và $1.75$ hai lần, và không điểm thứ tư ở gần $0.2$.

Với $z^6 + 4z^2 - 1$: trên $|z| = 1$, $|z^6 - 1| \le 2 < 4 = |4z^2|$, nên có hai không điểm trong $\mathbb{D}$. Trên $|z| = 2$, $|4z^2 - 1| \le 17 < 64$, nên cả sáu không điểm nằm trong $D(0, 2)$, và bốn không điểm nằm trong hình vành khăn. Thật ra $w = z^2$ là nghiệm của $w^3 + 4w - 1 = 0$, phương trình có một nghiệm thực gần $0.246$ và hai nghiệm phức có môđun $2.015$.
:::

::: solution exr:argp-index-picture
Theo @eq:argp-w-points, số nghiệm trong $\mathbb{D}$ là chỉ số $n(f \circ \gamma, w)$ với $\gamma = C(0, 1)$. Đếm các lần cắt của đường cong ảnh với một tia từ $w$, như trong @eq:argp-winding. Điểm $w = 2$ nằm giữa hai vòng, và chỉ số bằng $1$. Điểm $w = -0.3$ nằm bên trong vòng nhỏ, và chỉ số bằng $2$. Điểm $w = 4$ nằm ngoài vòng lớn, và chỉ số bằng $0$. Kiểm tra trực tiếp với $w = -0.3$: đa thức bậc ba $f + 0.3$ có hai không điểm trong $\mathbb{D}$, gần $0.82 - 0.15i$ và $-0.17 - 0.29i$, và một không điểm gần $1.66$.
:::

::: solution exr:argp-residues
Với hàm thứ nhất, $f(z) = (z - 1)^2 / \big( (z - i)^3 (z + i)^2 \big)$, vì $z^2 + 1 = (z - i)(z + i)$ và một nhân tử $z + i$ bị giản ước. Theo @prop:argp-log-derivative-residues, $f'/f$ có các thặng dư $2$ tại $1$, $-3$ tại $i$ và $-2$ tại $-i$.

Với $\sin z/z^3$, $f'/f = \cot z - 3/z$. Nó có các cực điểm đơn tại $k\pi$ với thặng dư $1$ khi $k \ne 0$, và tại $0$ thặng dư là $1 - 3 = -2$, tức là cấp của cực điểm của $f$ tại $0$ với dấu trừ.

Với $\cos(\pi z)$, $f'/f = -\pi \tan(\pi z)$. Nó có các cực điểm đơn tại các điểm $k + 1/2$, $k \in \mathbb{Z}$, mỗi cực điểm có thặng dư $1$.
:::

::: solution exr:argp-quintic
Trên $|z| = 1/2$, $|z^5 + 1| \le 1 + 1/32 < 7.5 = |15 z|$, nên có một không điểm trong $D(0, 1/2)$. Trên $|z| = 3/2$, $|z^5 + 1| \le 7.6 + 1 < 22.5 = |15 z|$, nên có một không điểm trong $D(0, 3/2)$. Trên $|z| = 2$, $|15 z + 1| \le 31 < 32 = |z^5|$, nên cả năm không điểm nằm trong $D(0, 2)$. Không có không điểm nào nằm trên ba đường tròn, vì các bất đẳng thức là ngặt. Vậy bốn không điểm nằm trong hình vành khăn $3/2 < |z| < 2$. Môđun của chúng là $1.96$ và $1.98$, mỗi giá trị hai lần.
:::

::: solution exr:argp-exp-power
Cho $f(z) = 3z^n$ và $g(z) = 3z^n - e^z$. Trên $|z| = 1$, $|f - g| = |e^z| = e^{\operatorname{Re} z} \le e < 3 = |f|$. Theo @thm:argp-rouche, $g$ có $n$ không điểm trong $\mathbb{D}$, đếm theo cấp của chúng. Tại một không điểm, $e^z = 3z^n$, nên $g'(z) = 3n z^{n - 1} - e^z = 3 z^{n - 1} (n - z)$. Ở đây $z \ne 0$, vì $g(0) = -1$, và $z \ne n$, vì $|z| < 1$. Vậy $g'(z) \ne 0$, và $n$ không điểm là đơn và phân biệt.
:::

::: solution exr:argp-injective-entire
1. Một hàm đơn ánh thì không là hằng. Theo @thm:argp-open-mapping, $f(\mathbb{D})$ mở. Giả sử $g(z) = f(1/z)$ có một điểm bất thường cốt yếu tại $0$. Theo @thm:laur-casorati-weierstrass, $g(\{ 0 < |z| < 1 \}) = f(\{ |z| > 1 \})$ trù mật trong $\mathbb{C}$, nên nó giao với tập mở $f(\mathbb{D})$. Khi đó $f(z) = f(w)$ với $|z| > 1 > |w|$, trái với tính đơn ánh.
2. Vậy $g$ có một điểm bất thường bỏ được hoặc một cực điểm tại $0$. Nếu nó bỏ được, $f$ bị chặn ngoài $\mathbb{D}$ và trên $\bar{\mathbb{D}}$, nên $f$ là hằng theo @thm:cif-liouville, điều không thể xảy ra. Vậy $f$ có một cực điểm tại $\infty$, và nó là một đa thức theo @thm:laur-entire-polynomial. Nếu bậc $d$ của nó ít nhất là $2$, thì $f - f(0)$ có $d$ không điểm đếm theo cấp. Tính đơn ánh chỉ để lại không điểm $0$, với cấp $d \ge 2$, nên $f'(0) = 0$, trái với @prop:argp-univalent-derivative. Vậy $d = 1$.
:::

::: solution exr:argp-open-z2
1. Nếu $|z| < r$, thì $|z^2| < r^2$. Nếu $w = \rho e^{i\theta}$ với $\rho < r^2$, thì $z = \rho^{1/2} e^{i\theta/2}$ có $z^2 = w$ và $|z| < r$. Trên nửa đĩa, $z = \rho e^{i\theta}$ với $0 < \rho < 1$ và $|\theta| < \pi/2$, và $z^2 = \rho^2 e^{2i\theta}$ với $|2\theta| < \pi$. Đây là các điểm của $\mathbb{D}$ ngoài nửa đường thẳng $(-1, 0]$, và mỗi điểm đến từ một $z$.
2. Cho $|w - a^2| < r(2|a| - r)$, và cho $\pm z$ là các căn bậc hai của $w$. Đặt $u = z - a$ và $v = -z - a$. Khi đó $uv = a^2 - w$ và $u + v = -2a$, nên $|u| + |v| \ge 2|a|$. Đặt $m = \min(|u|, |v|)$. Nếu $m \ge r$, thì hoặc $m \le |a|$ và $|uv| \ge m(2|a| - m) \ge r(2|a| - r)$, vì $t(2|a| - t)$ tăng trên $[0, |a|]$, hoặc $m > |a|$ và $|uv| \ge m^2 > |a|^2 \ge r(2|a| - r)$. Cả hai đều mâu thuẫn với $|uv| = |w - a^2| < r(2|a| - r)$. Vậy một căn bậc hai của $w$ nằm trong $D(a, r)$.
3. Ảnh của $(-1, 1)$ là $[0, 1)$, và không có khoảng nào quanh $0$ nằm trong đó. Bước không có tương tự thực là phép đếm: với $w$ gần $f(a)$ phương trình $f(z) = w$ có $m$ nghiệm phức gần $a$ theo @thm:argp-local-form, nhưng $x^2 = w$ không có nghiệm thực khi $w < 0$.
:::

::: solution exr:argp-stable-cubic
Với $z^3 + 4z^2 + 5z + 2$, $\Delta_1 = 4$, $\Delta_2 = 20 - 2 = 18$ và $\Delta_3 = 2 \cdot 18 = 36$. Nó ổn định. Thật ra nó bằng $(z + 1)^2 (z + 2)$.

Với $z^3 + z^2 + 4z + 30$, $\Delta_2 = 4 - 30 < 0$, nên nó không ổn định. Thật ra $-3$ là một không điểm, và đa thức bằng $(z + 3)(z^2 - 2z + 10)$, với các không điểm $1 \pm 3i$. Vậy $L = 1$ và $R = 2$. Trên trục, $p(iy) = (30 - y^2) + i y (4 - y^2)$. Khi $y \to -\infty$ điểm này đi ra $\infty$ theo hướng $i$, và khi $y \to \infty$ theo hướng $-i$. Ở giữa nó cắt trục ảo dương tại $y = -\sqrt{30}$, chạm trục thực dương ba lần tại $y = -2, 0, 2$ mà không đi vòng quanh $0$, và cắt trục ảo âm tại $y = \sqrt{30}$. Acgumen đi từ $\pi/2$ đến $-\pi/2$, một độ biến thiên $-\pi = \pi (L - R)$.

Với $z^4 + 2z^3 + 3z^2 + 2z + 1$, ma trận Hurwitz có các hàng $(2, 2, 0, 0)$, $(1, 3, 1, 0)$, $(0, 2, 2, 0)$ và $(0, 1, 3, 1)$. Các định thức con là $\Delta_1 = 2$, $\Delta_2 = 4$, $\Delta_3 = 4$ và $\Delta_4 = 4$, nên nó ổn định. Thật ra nó bằng $(z^2 + z + 1)^2$.
:::

::: solution exr:argp-one-root
Nhân với $e^{z}$: các nghiệm là các không điểm của $g(z) = e^{\lambda} z - e^{z}$. Cho $f(z) = e^\lambda z$. Trên $|z| = 1$, $|f - g| = |e^z| \le e < e^\lambda = |f|$. Theo @thm:argp-rouche, $g$ có một không điểm trong $\mathbb{D}$, như $f$. Trên $[0, 1]$ hàm thực $x e^{\lambda - x} - 1$ bằng $-1$ tại $0$ và bằng $e^{\lambda - 1} - 1 > 0$ tại $1$. Vậy nó có một không điểm trong $(0, 1)$, và đây là nghiệm duy nhất trong $\mathbb{D}$.
:::

::: solution exr:argp-principle-direct
Cho $f$ phân hình gần $\bar D(c, r)$ không có không điểm hay cực điểm trên $C(c, r)$. Các không điểm và các cực điểm là cô lập, nên chỉ hữu hạn trong số đó nằm trong $\bar D(c, r)$, và có $r' > r$ sao cho không có điểm nào nằm trong $r \le |z - c| < r'$. Cho $a_j$ là các không điểm và $b_k$ là các cực điểm trong $D(c, r)$, lặp lại theo cấp của chúng. Khi đó $g = f \prod_k (z - b_k) / \prod_j (z - a_j)$ có các điểm bất thường bỏ được tại các điểm này, và sau khi bỏ chúng đi, $g$ chỉnh hình và không có không điểm trên $D(c, r')$. Theo @eq:argp-log-rules,
$$ \frac{f'}{f} = \frac{g'}{g} + \sum_j \frac{1}{z - a_j} - \sum_k \frac{1}{z - b_k} . $$
Hàm $g'/g$ chỉnh hình trên $D(c, r')$, nên tích phân của nó trên $C(c, r)$ bằng $0$ theo @thm:cint-cauchy-disc. Với $|a - c| < r$, $\oint_{C(c, r)} dz/(z - a) = 2\pi i$, vì $C(c, r)$ có chỉ số $1$ đối với $a$. Vậy tích phân của $f'/f$ bằng $2\pi i$ nhân với số không điểm trừ số cực điểm.
:::

::: solution exr:argp-rouche-symmetric
Nếu $f(z) = 0$ tại một điểm của $\Gamma^*$, bất đẳng thức cho $|g(z)| < |g(z)|$. Vậy $f \ne 0$ trên $\Gamma^*$, và tương tự $g \ne 0$. Cho $h = g/f$ gần $\Gamma^*$. Chia cho $|f|$ ta được $|1 - h| < 1 + |h|$. Dấu bằng xảy ra trong bất đẳng thức tam giác $|1 - h| \le 1 + |h|$ đúng khi $-h$ là một số thực $\ge 0$. Vậy $h$ không nhận giá trị nào trong $(-\infty, 0]$ trên $\Gamma^*$, và do đó trên một tập mở $W \supseteq \Gamma^*$. Trên $W$, $\operatorname{Log} h$ chỉnh hình với đạo hàm $h'/h$. Vậy $\oint_\Gamma h'/h \, dz = 0$ theo @thm:cint-primitive-integral, và phần cuối của chứng minh @thm:argp-rouche cho cùng số không điểm của $f$ và $g$.
:::

::: solution exr:argp-open-minimum
Vì $|f - f(a)| > 0$ trên đường tròn compact, $\delta > 0$. Cho $|w - f(a)| < \delta$. Trên $C(a, r)$, $|f - w| \ge |f - f(a)| - |f(a) - w| > 2\delta - \delta = \delta$, trong khi $|f(a) - w| < \delta$. Vậy cực tiểu của $|f - w|$ trên $\bar D(a, r)$ đạt được tại một điểm của $D(a, r)$. Nếu $f - w$ không có không điểm trong $D(a, r)$, thì $f - w$ sẽ là hằng trên $D(a, r)$ theo @cor:cif-minimum-modulus, và $f$ sẽ là hằng trên $U$ theo @thm:cif-identity. Vậy $D(f(a), \delta) \subseteq f(D(a, r))$.

Với một tập mở $V \subseteq U$ và $a \in V$, các không điểm của $f - f(a)$ là cô lập, nên có $r > 0$ với $\bar D(a, r) \subseteq V$ và $f \ne f(a)$ trên $C(a, r)$. Khi đó $f(V)$ chứa một đĩa quanh $f(a)$, nên $f(V)$ mở.
:::

::: solution exr:argp-hurwitz-integral
Đặt $\delta = \min_{C(a, r)} |f| > 0$. Theo @thm:cif-weierstrass, $f_n \to f$ và $f_n' \to f'$ đều trên đường tròn compact. Với $n$ lớn, $|f_n| \ge \delta/2$ trên đường tròn, và
$$ \Big| \frac{f_n'}{f_n} - \frac{f'}{f} \Big| = \frac{|f_n' f - f' f_n|}{|f_n| \, |f|} \le \frac{2}{\delta^2} \big( |f_n' - f'| \, |f| + |f'| \, |f - f_n| \big) \to 0 $$
đều trên $C(a, r)$. Vậy các tích phân hội tụ theo @thm:cint-estimate. Theo @thm:argp-argument-principle chúng là các số $N_n$ không điểm của $f_n$ trong $D(a, r)$, và giới hạn là số $N$ không điểm của $f$. Một dãy số nguyên hội tụ thì không đổi từ một chỉ số nào đó trở đi, nên $N_n = N$ với $n$ lớn.
:::

::: solution exr:argp-szego
1. Với $j = n - k$,
$$ \frac{n!}{(nz)^n} s_n(nz) = \sum_{j = 0}^{n} c_{n, j} \, z^{-j} , \qquad c_{n, j} = \frac{n (n - 1) \cdots (n - j + 1)}{n^j} . $$
Ở đây $0 \le c_{n, j} \le 1$, và $c_{n, j} \to 1$ với mỗi $j$ cố định. Với $|z| \ge \rho > 1$ các số hạng không vượt quá $\rho^{-j}$, một cận khả tổng, nên tổng tiến tới $\sum_j z^{-j} = 1/(1 - 1/z)$, đều trên $|z| \ge \rho$.
2. Với $k = n + j$,
$$ \frac{n!}{(nz)^n} \big( e^{nz} - s_n(nz) \big) = \sum_{j \ge 1} d_{n, j} \, z^j , \qquad d_{n, j} = \frac{n^j}{(n + 1) \cdots (n + j)} . $$
Lại có $0 < d_{n, j} \le 1$ và $d_{n, j} \to 1$, và với $|z| \le \rho < 1$ các số hạng không vượt quá $\rho^j$. Vậy tổng tiến tới $z/(1 - z)$, đều trên $|z| \le \rho$.
3. Theo công thức Stirling, $n! = \sqrt{2\pi n} \, n^n e^{-n} (1 + o(1))$. Vậy $\big| (nz)^n/(n! \, e^{nz}) \big| = |z|^n e^{n (1 - \operatorname{Re} z)} (2\pi n)^{-1/2} (1 + o(1))$, và căn bậc $n$ tiến tới $|z| e^{1 - \operatorname{Re} z} = |z e^{1 - z}|$.
4. Chia $K$ thành các phần compact $K_1 = K \cap \{ |z| \ge 1 \}$, $K_2 = K \cap \{ |z| \le 1, |z e^{1 - z}| \le 1 \}$ và $K_3 = K \cap \{ |z| \le 1, |z e^{1 - z}| \ge 1 \}$. Trên $K_1$ các điểm có $|z| \ge \rho > 1$, và phần 1 cho $s_n(nz) = \frac{(nz)^n}{n!} \big( \frac{z}{z - 1} + o(1) \big)$, khác $0$ với $n$ lớn. Trên $K_2$, $|z e^{1 - z}| \le q < 1$ và $|z| \le \rho < 1$, nên theo phần 2 và phần 3
$$ s_n(nz) = e^{nz} \Big( 1 - \frac{(nz)^n}{n! \, e^{nz}} \big( \tfrac{z}{1 - z} + o(1) \big) \Big) , $$
và số hạng thứ hai trong ngoặc tiến tới $0$. Trên $K_3$, $|z e^{1 - z}| \ge q > 1$, nên $z \ne 0$, và cùng công thức đó, chia cho $(nz)^n/n!$, cho $s_n(nz) \, n!/(nz)^n = -z/(1 - z) + o(1)$, khác $0$ với $n$ lớn. Vậy mọi điểm giới hạn của các không điểm của $s_n(nz)$ nằm trên đường cong hoặc trên đường tròn đơn vị. Szegő chứng tỏ bằng một ước lượng tinh hơn gần $|z| = 1$ rằng các điểm giới hạn đúng là các điểm của đường cong, như @fig:argp-szego gợi ý.
:::

::: solution exr:argp-delves-lyness
1. Với $|z| = r$, $\frac{z^{p + 1}}{z - a} = \sum_{m \ge 0} a^m z^{p - m}$. Trung bình của $(r\omega^k)^{p - m}$ theo $k$ bằng $r^{p - m}$ khi $N$ chia hết $p - m$, và bằng $0$ trong trường hợp ngược lại. Vì $0 \le p < N$, các chỉ số được tính là $m = p + jN$, $j \ge 0$. Tổng bằng $\sum_j a^{p + jN} r^{-jN} = a^p/(1 - (a/r)^N)$.
2. Theo @eq:argp-log-rules, $f'/f = \sum_j 1/(z - a_j) + h$, trong đó $h = g'/g$ và $g = f / \prod_j (z - a_j)$ không có không điểm trong $D(0, \rho)$. Tổng @eq:argp-trapezoid với $c = 0$ là trung bình của $z_k^{p + 1} f'(z_k)/f(z_k)$. Theo phần 1, phần thứ nhất cho $\sum_j a_j^p / (1 - (a_j/r)^N)$, sai khác $s_p$ không quá $\sum_j |a_j|^p \, q^N / (1 - q^N)$ với $q = \max_j |a_j|/r$. Phần thứ hai là trung bình rời rạc của $H(z) = z^{p + 1} h(z)$, hàm chỉnh hình trên $D(0, \rho)$ với $H(0) = 0$. Theo @prop:cif-trapezoid-error với $n = 0$ và một bán kính $\rho' < \rho$, nó không vượt quá $M' (r/\rho')^N / (1 - (r/\rho')^N)$ với $M' = \max_{C(0, \rho')} |H|$.
3. Nếu $s_0$ lớn, đa thức của bước 6 có bậc cao, và các không điểm của nó phụ thuộc nhạy cảm vào các hệ số, mà các hệ số mang theo sai số của các tổng. Vì vậy Delves và Lyness chia đĩa cho đến khi mỗi phần chứa một vài không điểm. Nếu một không điểm nằm gần đường tròn, $q$ gần $1$ và sai số giảm chậm theo $N$. Ngoài ra $f'/f$ lớn gần không điểm, nên các số hạng của tổng mất độ chính xác.
:::

::: solution exr:argp-count-compute
Các không điểm trong các hình vuông là $-0.37$ và $0.61$ với $h = 1$, thêm $4.71$ với $h = 5$ và $h = 8$, và thêm $6.26 \pm 8.11 i$ với $h = 9$. Vậy số đếm đúng là $2$, $3$, $3$ và $5$.

1. Với quy tắc chia đôi, hàm trả về $2$, $3$, $3$ với $h = 1, 5, 8$ với cả $n = 1$ và $n = 4$, sau $26$ đến $68$ lần tính giá trị. Với $h = 9$ và $n = 1$ nó trả về $2$, kết quả sai, và với $n = 4$ nó trả về $5$ sau $60$ lần tính giá trị.
2. Không có chia đôi, $n = 1$ cho $0$ với mỗi hình vuông. Với $h = 1$, mọi $n \ge 2$ cho $2$. Với $h = 5$, $n = 2$ và $n = 4$ cho $1$, và $n = 8$ cho $3$. Với $h = 8$, $n = 2$ cho $1$, $n = 4$ cho $-1$, và $n = 8$ cho $3$. Với $h = 9$, $n = 2$ và $n = 4$ cho $1$, và $n = 8$ cho $5$.
3. Quy tắc chia đôi một bước khi acgumen của $f(b)/f(a)$ vượt quá $\pi/4$. Nó không thể thấy một vòng quay của ảnh một bội của $2\pi$ bên trong một bước, nếu hai giá trị ở hai đầu tình cờ có acgumen gần nhau. Trên các hình vuông lớn $e^z$ tăng như $e^{h}$ trên cạnh phải và quay nhanh, vì $\arg e^{z} = \operatorname{Im} z$. Với $h = 9$ và $n = 1$ một số bước đầu tiên vượt qua phép kiểm tra này với một acgumen sai. Một khởi đầu mịn hơn, hoặc một cận cho $|f'|$ để kiểm soát bước, loại bỏ sai số.
:::

::: solution exr:argp-lean
Định lý `AnalyticOnNhd.is_constant_or_isOpen` nói rằng một hàm giải tích trên một tập mở tiền liên thông thì là hằng ở đó hoặc ánh xạ các tập con mở thành các tập mở. Một hàm nguyên giải tích tại mỗi điểm.

```lean
example (f : ℂ → ℂ) (hf : Differentiable ℂ f) (h : ¬ ∃ w, ∀ z, f z = w) :
    IsOpen (Set.range f) := by
  have ha : AnalyticOnNhd ℂ f Set.univ := fun z _ => hf.analyticAt z
  rcases ha.is_constant_or_isOpen isPreconnected_univ with ⟨w, hw⟩ | h2
  · exact absurd ⟨w, fun z => hw z (Set.mem_univ z)⟩ h
  · simpa [Set.image_univ] using h2 Set.univ subset_rfl isOpen_univ
```
:::
