---
title: Bài tập
source: content/N5-complex-analysis/13-elliptic/exercises.md
source_hash: "ac422f57"
translator: agent
reviewed_by: ""
---

::: exercise exr:ell-periods-orders {level=1}
Tìm cấp của mỗi hàm eliptic đối với $\Lambda$: (a) $\wp^2$; (b) $\wp'^2$; (c) $\wp(2z)$; (d) $\frac{1}{\wp - e_1}$; (e) $\wp(z) + \wp(z + \frac{\omega_1}{2})$. Trong mỗi trường hợp, cho biết các cực điểm trong một hình bình hành cơ bản.
:::

::: exercise exr:ell-laurent {level=1}
Với dàn vuông $\mathbb{Z} + \mathbb{Z} i$, dùng $g_2 = 4 e_1^2 \approx 189.07$ từ @chk:ell-differential-equation và $G_6 = 0$ để viết chuỗi Laurent của $\wp$ tại $0$ tới số hạng chứa $z^4$. Ước lượng $\wp(0.1)$, và chặn số hạng tiếp theo bằng @exr:ell-g8.
:::

::: exercise exr:ell-real-cubics {level=1}
Với mỗi đường cong bậc ba, tính $g_2^3 - 27 g_3^2$, cho biết nó có xác định một đường cong eliptic không, và phác họa các điểm thực của nó: (a) $y^2 = 4x^3 - 4x$; (b) $y^2 = 4x^3 - 4$; (c) $y^2 = 4x^3$. Với (c), tìm điểm kỳ dị và chứng minh rằng $t \mapsto (t^{-2}, -2t^{-3})$ ánh xạ $\mathbb{C} \setminus \{ 0 \}$ lên các điểm còn lại của đường cong.
:::

::: exercise exr:ell-half-period-shift {level=2}
Chứng minh rằng
$$ \wp \left( z + \frac{\omega_1}{2} \right) - e_1 = \frac{(e_1 - e_2)(e_1 - e_3)}{\wp(z) - e_1} . $$
So sánh các không điểm và cực điểm của hai vế, và tính giá trị tại $z = \frac{\omega_2}{2}$.
:::

::: exercise exr:ell-duplication {level=2}
Dùng @eq:ell-duplication và @eq:ell-wp-second để chứng minh
$$ \wp(2z) = \frac{\wp^4 + \frac12 g_2 \wp^2 + 2 g_3 \wp + \frac{1}{16} g_2^2}{4 \wp^3 - g_2 \wp - g_3} , \qquad \wp = \wp(z) . $$
Kiểm tra cấp của hai vế bằng @exr:ell-periods-orders.
:::

::: exercise exr:ell-agm-quadratic {level=2}
Chứng minh @eq:ell-agm-quadratic. Với $a = \sqrt 2$ và $b = 1$, chứng minh $a_n - b_n \le 8 \, (\frac{\sqrt2 - 1}{8})^{2^n}$, và tìm số bước cần để có $M(\sqrt 2, 1)$ với $100$ chữ số.
:::

::: exercise exr:ell-pendulum-90 {level=2}
Một con lắc dao động tới $\theta_0 = 90^\circ$. Tính tay $M(1, \frac{1}{\sqrt 2})$ với sáu chữ số bằng @eq:ell-agm, rồi tính $K(\frac{1}{\sqrt 2})$ và tỉ số $T/T_0$. Cho biết $T$ và $T_0$ với $L = 1$ m và $g = 9.81$ m/s².
:::

::: exercise exr:ell-g8 {level=2}
So sánh các hệ số của $z^4$ ở hai vế của @eq:ell-wp-second, và chứng minh $G_8 = \frac37 G_4^2$. Giải thích vì sao mọi $G_{2k}$ với $k \ge 4$ là một đa thức theo $G_4$ và $G_6$ với các hệ số hữu tỉ.
:::

::: exercise exr:ell-j-real {level=2}
(a) Chứng minh rằng $g_2(\bar\Lambda) = \overline{g_2(\Lambda)}$ và $g_3(\bar\Lambda) = \overline{g_3(\Lambda)}$, trong đó $\bar\Lambda$ là tập các số liên hợp. (b) Chứng minh rằng $\bar\Lambda_\tau = \Lambda_\tau$ với $\tau$ trên trục ảo và với $\operatorname{Re} \tau = \pm \frac12$, và rằng $\bar\Lambda_\tau = \tau^{-1} \Lambda_\tau$ với $|\tau| = 1$. (c) Suy ra rằng $j$ thực trên biên của $F$ và trên trục ảo.
:::

::: exercise exr:ell-legendre {level=3}
Cho $\zeta(z) = \frac1z + \sum_{\omega \ne 0} \left( \frac{1}{z - \omega} + \frac{1}{\omega} + \frac{z}{\omega^2} \right)$, *hàm zeta Weierstrass*. (a) Chứng minh rằng chuỗi hội tụ đều địa phương trên $\mathbb{C} \setminus \Lambda$ và $\zeta' = -\wp$. (b) Chứng minh rằng $\zeta(z + \omega_k) - \zeta(z)$ là một hằng số $\eta_k$ với $k = 1, 2$. (c) Với $\operatorname{Im}(\omega_2/\omega_1) > 0$, lấy tích phân $\zeta$ quanh một hình bình hành như trong @fig:ell-parallelogram-contour, và chứng minh hệ thức Legendre $\eta_1 \omega_2 - \eta_2 \omega_1 = 2\pi i$. (d) Suy ra rằng $\wp$ không có nguyên hàm nào là hàm eliptic.
:::

::: exercise exr:ell-period-group {level=3}
Cho $G$ là một nhóm con rời rạc của $\mathbb{C}$. Chứng minh rằng $G$ là $\{ 0 \}$, một nhóm $\mathbb{Z} \omega$ với $\omega \ne 0$, hoặc một dàn. (Lấy $\omega_1 \in G \setminus \{ 0 \}$ có môđun nhỏ nhất. Nếu $G \not\subseteq \mathbb{R}\omega_1$, lấy $\omega_2 \in G \setminus \mathbb{R}\omega_1$ có môđun nhỏ nhất, và chứng minh rằng một điểm của $G$ trong hình bình hành sinh bởi $\omega_1$ và $\omega_2$ là một đỉnh.)
:::

::: exercise exr:ell-rectangle {level=3}
Cho $\omega_1 > 0$ và $\omega_2 \in i\mathbb{R}$ với $\operatorname{Im} \omega_2 > 0$, và cho $R$ là hình chữ nhật mở có các đỉnh $0$, $\frac{\omega_1}{2}$, $\frac{\omega_1 + \omega_2}{2}$, $\frac{\omega_2}{2}$. Chứng minh rằng $\wp$ ánh xạ $R$ một-một lên nửa mặt phẳng dưới. Dùng $\wp(\bar z) = \overline{\wp(z)}$, $\wp(-z) = \wp(z)$ và cấp của $\wp$. So sánh với ánh xạ một hình chữ nhật lên một nửa mặt phẳng trong @alg:conf-schwarz-christoffel.
:::

::: exercise exr:ell-group-law {level=4 source=mckeanmoll1997}
(a) Chứng minh @eq:ell-group-law trong các trường hợp mà @thm:ell-addition bỏ ra ngoài: $w \equiv z$ với tiếp tuyến, $w \equiv -z$ với đường thẳng đứng, và $w \equiv 0$. (b) Suy ra rằng phép dựng dây cung biến $E$ thành một nhóm abel. (c) Trên $y^2 = 4x^3 - 4x + 4$, cho $P = (0, 2)$ và $Q = (1, 2)$. Tính $(P + P) + Q$ và $P + (P + Q)$ từ các công thức của phép dựng dây cung, và kiểm tra rằng chúng bằng nhau.
:::

::: exercise exr:ell-lemniscate {level=4 source=abel1827b}
Cung của đường lemniscate $(x^2 + y^2)^2 = x^2 - y^2$ từ gốc tọa độ tới một điểm cách gốc tọa độ một khoảng $r$ có độ dài $u = \int_0^r \frac{dt}{\sqrt{1 - t^4}}$. Viết $r = \operatorname{sl}(u)$ cho hàm ngược trên $[0, \frac{\varpi}{2}]$, với $\varpi$ từ @exr:conf-lemniscate. (a) Thế $t = s^{-1/2}$ và chứng minh $\operatorname{sl}(u)^2 = 1/\wp(u)$, trong đó $\wp$ có $g_2 = 4$ và $g_3 = 0$. (b) Chứng minh rằng dàn của hàm $\wp$ này là $\mathbb{Z}\varpi + \mathbb{Z} i\varpi$ và $\varpi = \pi / M(\sqrt2, 1)$. (c) Dùng @exr:ell-duplication để chứng minh $\operatorname{sl}(\frac{\varpi}{4})^2 = \sqrt 2 - 1$. Vậy điểm chia đôi cung của phần tư thứ nhất dựng được bằng thước và compa.
:::

::: exercise exr:ell-wp-compute {level=2 compute=true}
Chạy chương trình của @alg:ell-wp với $\omega_1 = 1$, $\omega_2 = 0.4 + 1.1i$ và $z = 0.3 + 0.2i$ với $n = 25, 50, 100, 200$. Tính $g_2$ và $g_3$ với cùng mức cắt, và in ra $|\wp'^2 - 4\wp^3 + g_2\wp + g_3|$. Nó giảm nhanh đến mức nào theo $n$? Kiểm tra rằng $\wp'$ gần như triệt tiêu tại ba nửa chu kỳ.
:::

::: exercise exr:ell-lean {level=2 lean=true}
Trong Mathlib, một dàn được cho bởi một `PeriodPair` `L`, và `L.weierstrassP` và `L.derivWeierstrassP` là $\wp$ và $\wp'$. Chứng minh rằng $\wp$ chẵn, và $\wp'(\frac{\omega_1}{2}) = 0$, như trong chứng minh của @prop:ell-distinct-roots. Dùng `PeriodPair.weierstrassP_neg`, `PeriodPair.derivWeierstrassP_neg` và `PeriodPair.derivWeierstrassP_add_coe`.
:::

::: lean exr:ell-lean
:::
