---
title: Bức tranh địa phương và định lý ánh xạ mở
source: content/N5-complex-analysis/07-argument-principle/04-argp-open-mapping.md
source_hash: "2e933fc6"
translator: agent
reviewed_by: ""
---

Một hàm thực khác hằng như $x^2$ có thể ánh xạ một khoảng mở lên một khoảng nửa đóng: $(-1, 1)$ đi tới $[0, 1)$. Một hàm chỉnh hình khác hằng trên một miền không thể làm điều này. Gần mỗi điểm, nó trông giống một lũy thừa $z \mapsto z^m$ sau một phép đổi tọa độ, và $z^m$ phủ cả một đĩa quanh $0$.

## Dạng địa phương

::: theorem thm:argp-local-form (Dạng địa phương của một hàm chỉnh hình)
Cho $f$ chỉnh hình gần $a$, và cho $f - f(a)$ có một không điểm cấp $m \ge 1$ tại $a$.

1. Có một đĩa $D(a, \rho)$ và một hàm $\varphi$ chỉnh hình trên đó với $\varphi(a) = 0$, $\varphi'(a) \ne 0$ và $f(z) = f(a) + \varphi(z)^m$.
2. Có $\varepsilon > 0$ và $\delta > 0$ sao cho mỗi $w$ với $0 < |w - f(a)| < \delta$ có đúng $m$ nghịch ảnh trong $D(a, \varepsilon)$, và $f' \ne 0$ tại mỗi nghịch ảnh đó.
:::

::: proof
Phần 1. Theo @prop:cif-factor, $f(z) - f(a) = (z - a)^m g(z)$ với $g$ chỉnh hình và $g(a) \ne 0$. Chọn $\rho$ sao cho $g$ không có không điểm trên $D(a, \rho)$ và $D(a, \rho)$ nằm trong miền xác định. Một đĩa là đơn liên, nên theo @cor:cint-log-simply-connected có một hàm $h$ chỉnh hình trên $D(a, \rho)$ với $h^m = g$, và $h(a) \ne 0$. Hàm $\varphi(z) = (z - a) h(z)$ có $\varphi^m = (z - a)^m g$, $\varphi(a) = 0$ và $\varphi'(a) = h(a) \ne 0$.

Phần 2. Các không điểm của $f - f(a)$ và, khi $m \ge 2$, của $f'$ là cô lập (@prop:cif-zeros-isolated); khi $m = 1$, $f'(a) \ne 0$. Vậy có $\varepsilon > 0$ sao cho $\bar D(a, \varepsilon)$ nằm trong miền xác định, $f(z) \ne f(a)$ với $0 < |z - a| \le \varepsilon$, và $f'(z) \ne 0$ với $0 < |z - a| \le \varepsilon$. Đặt $\delta = \min_{|z - a| = \varepsilon} |f(z) - f(a)| > 0$. Với $|w - f(a)| < \delta$, so sánh $F = f - f(a)$ và $G = f - w$ trên $C(a, \varepsilon)$: $|F - G| = |w - f(a)| < \delta \le |F|$. Theo @thm:argp-rouche, $f - w$ có $m$ không điểm trong $D(a, \varepsilon)$, đếm theo cấp của chúng. Với $w \ne f(a)$ không có không điểm nào trong số đó là $a$, nên $f' \ne 0$ tại mỗi không điểm, và mỗi không điểm là đơn. Vậy có $m$ nghịch ảnh phân biệt.
:::

::: lean thm:argp-local-form
:::

Vậy trong tọa độ $\zeta = \varphi(z)$ ánh xạ là $\zeta \mapsto f(a) + \zeta^m$. @fig:argp-local-form cho thấy $w = z^3$: mỗi hình quạt trong ba hình quạt góc $2\pi/3$ tại $0$ được ánh xạ lên đĩa bỏ đi một bán kính, và mỗi $w_0 \ne 0$ có một nghịch ảnh trong mỗi hình quạt.

::: figure fig:argp-local-form {fig=n5-argp-local-form width=1}
(a) Đĩa đơn vị được cắt thành ba hình quạt góc $2\pi/3$, và ba căn bậc ba $z_1$, $z_2$, $z_3$ của $w_0 = \frac12 e^{0.6 i}$. (b) Đĩa của $w = z^3$. Mỗi hình quạt được ánh xạ lên đĩa bỏ đi bán kính nét đứt, nên mỗi $w_0 \ne 0$ có ba nghịch ảnh.
:::

## Định lý ánh xạ mở

::: theorem thm:argp-open-mapping (Định lý ánh xạ mở)
Cho $U$ là một miền và $f$ chỉnh hình và khác hằng trên $U$. Khi đó $f(V)$ mở với mọi tập mở $V \subseteq U$.
:::

::: proof
Cho $a \in V$. Nếu $f - f(a)$ bằng $0$ trên một đĩa quanh $a$, thì $f$ sẽ là hằng trên $U$ theo @thm:cif-identity. Vậy $f - f(a)$ có một không điểm với cấp hữu hạn $m \ge 1$ nào đó tại $a$. Lấy $\varepsilon$ và $\delta$ từ @thm:argp-local-form, với $\varepsilon$ đủ nhỏ để $D(a, \varepsilon) \subseteq V$. Mỗi $w$ trong $D(f(a), \delta)$ có một nghịch ảnh trong $D(a, \varepsilon)$, nên $D(f(a), \delta) \subseteq f(V)$.
:::

::: lean thm:argp-open-mapping
:::

Ta gọi @thm:argp-open-mapping là **định lý ánh xạ mở cho hàm chỉnh hình**. @fig:argp-open cho thấy đĩa trong ảnh mà chứng minh cung cấp.

::: figure fig:argp-open {fig=n5-argp-open width=1}
(a) Điểm $a = 0.3 + 0.3i$ và đĩa $D(a, 0.25)$ trong đĩa đơn vị. (b) Ảnh của đường tròn đơn vị qua $f(z) = z^2 + z$, ảnh của $C(a, 0.25)$, và đĩa $D(f(a), \delta)$ với $\delta \approx 0.36$, khoảng cách từ $f(a)$ đến ảnh đó. Ảnh của đĩa nhỏ chứa $D(f(a), \delta)$.
:::

Định lý này lại cho nguyên lý môđun cực đại (@thm:cif-maximum-modulus). Nếu $|f|$ đạt cực đại tại $a \in U$, tập mở $f(U)$ sẽ chứa một đĩa quanh $f(a)$, và đĩa đó chứa những điểm có môđun lớn hơn. Cũng như vậy, $\operatorname{Re} f$ và $\operatorname{Im} f$ không có cực đại địa phương và không có cực tiểu địa phương trên $U$ trừ khi $f$ là hằng.

## Hàm đơn diệp và hàm ngược của chúng

::: definition def:argp-univalent (Hàm đơn diệp)
Một **hàm đơn diệp** trên một tập mở $U$ là một hàm chỉnh hình $f \colon U \to \mathbb{C}$ đơn ánh.
:::

::: lean def:argp-univalent
:::

::: proposition prop:argp-univalent-derivative (Đạo hàm của một hàm đơn diệp) {lean="none: needs the exact number of the preimages near a zero of the derivative; the proof is long"}
Nếu $f$ đơn diệp trên $U$, thì $f'(z) \ne 0$ với mọi $z \in U$.
:::

::: proof
Cho $a \in U$. Hàm $f$ không là hằng gần $a$, vì nó là đơn ánh. Nếu $f'(a) = 0$, thì $f - f(a)$ có một không điểm cấp $m \ge 2$ tại $a$, và theo @thm:argp-local-form mỗi giá trị gần $f(a)$ khác $f(a)$ được nhận $m$ lần gần $a$. Điều đó mâu thuẫn với tính đơn ánh.
:::

Hàm thực $x^3$ là đơn ánh với $(x^3)' = 0$ tại $0$, nên mệnh đề không có tương tự thực. Chiều ngược lại sai: $(e^z)' \ne 0$, nhưng $e^z$ chỉ đơn diệp trên những tập nhỏ hơn như dải $|\operatorname{Im} z| < \pi$.

::: theorem thm:argp-inverse (Hàm ngược của một hàm đơn diệp) {lean="none: rests on prop:argp-univalent-derivative"}
Cho $f$ đơn diệp trên một tập mở $U$. Khi đó $V = f(U)$ mở, và hàm ngược $f^{-1} \colon V \to U$ chỉnh hình với
$$ (f^{-1})'(w) = \frac{1}{f'(f^{-1}(w))} . $$ {#eq:argp-inverse-derivative}
:::

::: proof
Trên mỗi thành phần của $U$ hàm $f$ không là hằng, nên định lý ánh xạ mở áp dụng được ở đó. Vậy $V$ mở, và $f$ ánh xạ mỗi tập con mở của $U$ lên một tập mở. Điều này nói rằng $g = f^{-1}$ liên tục. Cho $w_0 \in V$ và $z_0 = g(w_0)$. Khi $w \to w_0$ với $w \ne w_0$, $z = g(w) \to z_0$ với $z \ne z_0$, và
$$ \frac{g(w) - g(w_0)}{w - w_0} = \frac{z - z_0}{f(z) - f(z_0)} \to \frac{1}{f'(z_0)} , $$
vì $f'(z_0) \ne 0$ theo @prop:argp-univalent-derivative.
:::

Định lý hàm ngược của N3 (@thm:bder-inverse-function) cần một đạo hàm khả nghịch và cho một hàm ngược địa phương. Ở đây tính đơn ánh trên $U$ cho một hàm ngược trên toàn bộ $f(U)$, và điều kiện về đạo hàm có được mà không mất gì.

::: check chk:argp-open-mapping
1. Chứng tỏ rằng $f(z) = z^2$ không đơn diệp trên bất kỳ đĩa nào chứa $0$, và nó đơn diệp trên nửa mặt phẳng phải.
2. Cho $f$ chỉnh hình trên một miền $U$ với $|f|$ là hằng. Dùng @thm:argp-open-mapping để chứng tỏ rằng $f$ là hằng.
3. Tìm ảnh của đĩa đơn vị qua $z \mapsto z^2$, và kiểm tra rằng nó mở.
:::
