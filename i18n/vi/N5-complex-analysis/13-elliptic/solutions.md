---
title: Lời giải
source: content/N5-complex-analysis/13-elliptic/solutions.md
source_hash: "c8a28521"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ell-lattices
(a) Không. Phương trình $a(1 + i) + b(1 - i) = 1$ đòi hỏi $a + b = 1$ và $a - b = 0$, nên $a = b = \frac12$, và $1$ không thuộc tập thứ nhất. Tập thứ nhất là dàn gồm các $m + ni$ với $m + n$ chẵn, có chỉ số $2$ trong $\mathbb{Z} + \mathbb{Z} i$. (b) $A = |\operatorname{Im}(2 (1 + 3i))| = 6$ và $h = 6/\sqrt{10} \approx 1.897$. (c) Trừ đi $2 - 3i$: điểm cần tìm là $\frac12 + \frac23 i$.
:::

::: answer chk:ell-liouville
(a) Ba nghiệm, tính cả bội, theo @thm:ell-zeros-poles áp dụng cho $f - 5$. (b) Theo @thm:ell-abel, tổng các không điểm đồng dư với $3b$. (c) Không. Các thặng dư trong $P_a$ sẽ có tổng bằng $1 \ne 0$, trái với @thm:ell-residue-sum.
:::

::: answer chk:ell-wp
(a) $\wp'(z) = -2 z^{-3} + 6 G_4 z + 20 G_6 z^3 + O(z^5)$. (b) Khi $\omega$ chạy khắp $\Lambda$ thì $i\omega$ cũng vậy. Với $(iz - i\omega)^{-2} = -(z - \omega)^{-2}$ và $(i\omega)^{-2} = -\omega^{-2}$, mọi số hạng của @eq:ell-wp đổi dấu, nên $\wp(iz) = -\wp(z)$. Ngoài ra $G_6(\Lambda) = G_6(i\Lambda) = i^{-6} G_6(\Lambda) = -G_6(\Lambda)$, nên $G_6 = 0$. Cuối cùng $i \cdot \frac{1 + i}{2} = \frac{1 + i}{2} - 1$, nên $e_2 = \wp(\frac{1 + i}{2}) = -e_2$ và $e_2 = 0$.
:::

::: answer chk:ell-differential-equation
(a) Khai triển $4(x - e_1) x (x + e_1) = 4x^3 - 4 e_1^2 x$ cho $g_2 = 4 e_1^2$ và $g_3 = 0$. (b) $g_2 \approx 4 \cdot 6.8752^2 \approx 189.07$. (c) Theo @eq:ell-wp-second, $\wp''(\frac12) = 6 e_1^2 - \frac{g_2}{2} = 4 e_1^2 \approx 189.07$.
:::

::: answer chk:ell-curves
(a) Ở đây $g_2 = 4$ và $g_3 = -4$, nên $g_2^3 - 27 g_3^2 = 64 - 432 = -368 \ne 0$. (b) Đường thẳng qua $P$ và $Q$ là $y = 2$, nên $m = 0$, và điểm thứ ba có $x = 0 - 0 - 1 = -1$. Vậy $R = (-1, 2)$, điểm này nằm trên đường cong, và $P + Q = (-1, -2)$. (c) $P + P = O$ nghĩa là $P = -P$, nên $y = 0$ và $x^3 - x + 1 = 0$. Đa thức bậc ba này có một nghiệm thực, nên đáp số là một điểm duy nhất $(x_0, 0)$ với $x_0 \approx -1.3247$.
:::

::: answer chk:ell-integrals
(a) $a_1 = 1.5$, $b_1 = \sqrt2 \approx 1.414214$, $a_2 \approx 1.457107$, $b_2 \approx 1.456475$, nên $M(2, 1) \approx 1.457$. (b) $k = \sin 30^\circ = \frac12$, và $T/T_0 = \frac{2}{\pi} K(\frac12) \approx 1.0732$. (c) Thế $t = cs$ cho $J(ca, cb) = J(a, b)/c$, nên $\frac{\pi}{2 M(ca, cb)} = \frac{\pi}{2c M(a, b)}$. Phép truy hồi @eq:ell-agm cũng co giãn theo $c$ ở mọi bước.
:::

::: answer chk:ell-modular
(a) $|\tau|^2 = \frac12 < 1$, nên áp dụng $S$: $-1/\tau = -\frac{2}{1 + i} = -1 + i$. Sau đó $T$ cho $i \in F$, và $j(\frac{1 + i}{2}) = j(i) = 1728$. (b) $\tau = (\tau + 1) - 1$ và $\tau + 1$ là các tổ hợp nguyên của $1$ và $\tau$, và chiều ngược lại cũng đúng. (c) $T^{-5}$ cho $3i \in F$.
:::

## Bài tập

::: solution exr:ell-periods-orders
(a) $\wp^2$ có một cực điểm cấp $4$ tại $0$ và không có cực điểm nào khác, nên cấp của nó là $4$. (b) $\wp'^2$ có cấp $6$, với một cực điểm cấp $6$ tại $0$. (c) $\wp(2z)$ có cực điểm tại những chỗ $2z \in \Lambda$: tại $0$, $\frac{\omega_1}{2}$, $\frac{\omega_2}{2}$ và $\frac{\omega_1 + \omega_2}{2}$. Gần mỗi điểm đó nó bằng $\frac{1}{4(z - u)^2}$ cộng một hàm chỉnh hình, nên cấp là $4 \cdot 2 = 8$. (d) $\wp - e_1$ có một không điểm kép tại $\frac{\omega_1}{2}$ (@prop:ell-distinct-roots) và không có không điểm nào khác, nên $\frac{1}{\wp - e_1}$ có một cực điểm kép duy nhất, tại $\frac{\omega_1}{2}$, và cấp $2$. (e) Các cực điểm kép tại $0$ và tại $\frac{\omega_1}{2}$, nên cấp là $4$.
:::

::: solution exr:ell-laurent
Theo @eq:ell-wp-laurent với $3 G_4 = g_2/20 \approx 9.4536$ và $5 G_6 = 0$,
$$ \wp(z) = z^{-2} + 9.4536 \, z^2 + 0 \cdot z^4 + O(z^6) . $$
Vậy $\wp(0.1) \approx 100 + 0.094536 = 100.094536$. Số hạng tiếp theo là $7 G_8 z^6 = 3 G_4^2 z^6 \approx 3 \cdot 3.1512^2 \cdot 10^{-6} \approx 3.0 \cdot 10^{-5}$, cho ra $100.094566$. Chương trình của @alg:ell-wp với $n = 400$ cho $100.0945661$ với cận sai số $1.5 \cdot 10^{-6}$.
:::

::: solution exr:ell-real-cubics
(a) $g_2 = 4$, $g_3 = 0$, và $g_2^3 - 27 g_3^2 = 64$. Đây là một đường cong eliptic với các nghiệm $-1, 0, 1$: các điểm thực của nó là một ô van trên $[-1, 0]$ và một nhánh trên $[1, \infty)$, như trong @fig:ell-cubic. (b) $g_2 = 0$, $g_3 = 4$, và biệt thức bằng $-432 \ne 0$. Đây là một đường cong eliptic với một nghiệm thực $x = 1$, và các điểm thực của nó tạo thành một nhánh trên $[1, \infty)$. (c) Biệt thức bằng $0$, nên đây không phải đường cong eliptic. Cả hai đạo hàm riêng $2y$ và $-12 x^2$ đều triệt tiêu tại $(0, 0)$, điểm kỳ dị, một điểm lùi. Với $t \ne 0$, $4 t^{-6} = (-2 t^{-3})^2$, nên điểm đó nằm trên đường cong. Ngược lại, tại một điểm $(x, y) \ne (0, 0)$ của đường cong thì $x \ne 0$ và $y \ne 0$. Khi đó $t = -2x/y$ cho $t^{-2} = \frac{y^2}{4x^2} = x$ và $-2 t^{-3} = \frac{y^3}{4x^3} = y$, và $t$ này là lựa chọn duy nhất.
:::

::: solution exr:ell-half-period-shift
Vế trái là hàm eliptic cấp $2$, với một cực điểm kép tại $-\frac{\omega_1}{2} \equiv \frac{\omega_1}{2}$. Tại $z = 0$ nó triệt tiêu cùng với đạo hàm $\wp'(\frac{\omega_1}{2}) = 0$, nên nó có một không điểm kép tại $0$ và không có không điểm nào khác. Vế phải có một không điểm kép tại $0$, nơi $\wp$ có cực điểm, và một cực điểm kép tại không điểm kép $\frac{\omega_1}{2}$ của $\wp - e_1$. Vậy thương của hai vế là một hàm eliptic không có không điểm hay cực điểm, và là hằng số theo @thm:ell-liouville-constant. Tại $z = \frac{\omega_2}{2}$ vế trái bằng $e_2 - e_1$ và vế phải bằng $\frac{(e_1 - e_2)(e_1 - e_3)}{e_3 - e_1} = e_2 - e_1$. Vậy hằng số là $1$.
:::

::: solution exr:ell-duplication
Viết $D = \wp'^2 = 4\wp^3 - g_2 \wp - g_3$ và $\wp'' = 6\wp^2 - \frac{g_2}{2}$. Khi đó @eq:ell-duplication cho
$$ \wp(2z) = \frac{\frac14 (6\wp^2 - \frac12 g_2)^2 - 2\wp D}{D} = \frac{9\wp^4 - \frac32 g_2 \wp^2 + \frac{1}{16} g_2^2 - 8\wp^4 + 2 g_2 \wp^2 + 2 g_3 \wp}{D} , $$
chính là công thức đã nêu. Vế phải có một cực điểm kép tại $0$, nơi nó hành xử như $\wp/4$, và một cực điểm kép tại mỗi nửa chu kỳ, nơi $D$ có không điểm kép. Vậy cấp của nó là $2 + 3 \cdot 2 = 8$, như trong @exr:ell-periods-orders.
:::

::: solution exr:ell-agm-quadratic
Đẳng thức thứ nhất trong @eq:ell-agm-quadratic là $\frac{a + b}{2} - \sqrt{ab} = \frac12 (\sqrt a - \sqrt b)^2$. Đẳng thức thứ hai là $(\sqrt a - \sqrt b)(\sqrt a + \sqrt b) = a - b$. Vì $b_n \ge b$, ta có $(\sqrt{a_n} + \sqrt{b_n})^2 \ge 4b$, từ đó suy ra cận. Với $b = 1$ và $d_n = a_n - b_n$, các số $\epsilon_n = d_n/8$ thỏa mãn $\epsilon_{n+1} \le \epsilon_n^2$. Vậy $\epsilon_n \le \epsilon_0^{2^n}$ với $\epsilon_0 = \frac{\sqrt2 - 1}{8} \approx 0.0518 \approx 10^{-1.286}$. Vì $M$ nằm trong $[b_n, a_n]$, sai số của $a_n$ không vượt quá $d_n \le 8 \cdot 10^{-1.286 \cdot 2^n}$. Với $n = 7$ số này nhỏ hơn $10^{-160}$, nên $7$ bước cho $100$ chữ số, nếu phép tính giữ đủ chữ số.
:::

::: solution exr:ell-pendulum-90
Với $a_0 = 1$, $b_0 = 0.7071068$: $a_1 = 0.8535534$, $b_1 = 0.8408964$; $a_2 = 0.8472249$, $b_2 = 0.8472013$; $a_3 = 0.8472131$, $b_3 = 0.8472131$. Vậy $M(1, \frac{1}{\sqrt2}) = 0.847213$, và @eq:ell-k-agm cho $K(\frac{1}{\sqrt 2}) = \frac{\pi}{2 \cdot 0.847213} = 1.854075$. Tỉ số là $T/T_0 = \frac{2}{\pi} K = \frac{1}{M} = 1.180341$, như trong @fig:ell-pendulum. Với $L = 1$ m, $\sqrt{L/g} = 0.319275$ s, nên $T_0 = 2.0061$ s và $T = 4 \cdot 0.319275 \cdot 1.854075 = 2.3678$ s.
:::

::: solution exr:ell-g8
Viết $\wp = z^{-2} + \sum_{n \ge 1} c_n z^{2n}$ với $c_n = (2n + 1) G_{2n+2}$. Tới số hạng $z^4$,
$$ \wp'' = 6 z^{-4} + 2 c_1 + 12 c_2 z^2 + 30 c_3 z^4 , \qquad \wp^2 = z^{-4} + 2 c_1 + 2 c_2 z^2 + (2 c_3 + c_1^2) z^4 . $$
Các hệ số của $z^4$ trong @eq:ell-wp-second cho $30 c_3 = 12 c_3 + 6 c_1^2$, nên $c_3 = \frac13 c_1^2$. Tức là $7 G_8 = 3 G_4^2$, hay $G_8 = \frac37 G_4^2$. Tổng quát, hệ số của $z^{2n - 2}$ với $n \ge 3$ cho
$$ (2n(2n - 1) - 12) \, c_n = 6 \sum_{i + j = n - 1, \ i, j \ge 1} c_i c_j . $$
Thừa số ở vế trái dương, và vế phải chỉ chứa các $c_i$ với $i \le n - 2$. Bằng quy nạp, mọi $c_n$ là một đa thức theo $c_1 = 3G_4$ và $c_2 = 5G_6$ với các hệ số hữu tỉ.
:::

::: solution exr:ell-j-real
(a) $G_k(\bar\Lambda) = \sum \bar\omega^{-k} = \overline{G_k(\Lambda)}$, và $g_2$, $g_3$ là các bội thực của $G_4$, $G_6$. (b) Với $\tau = iy$, $\bar\tau = -\tau$. Với $\tau = \pm \frac12 + iy$, $\bar\tau = \pm 1 - \tau$. Trong cả hai trường hợp $\bar\tau \in \Lambda_\tau$, nên $\bar\Lambda_\tau = \mathbb{Z} + \mathbb{Z}\bar\tau = \Lambda_\tau$. Với $|\tau| = 1$, $\bar\tau = \tau^{-1}$, và $\bar\Lambda_\tau = \mathbb{Z} + \mathbb{Z}\tau^{-1} = \tau^{-1}(\mathbb{Z}\tau + \mathbb{Z}) = \tau^{-1} \Lambda_\tau$. (c) Theo (a), $j(\bar\Lambda) = \overline{j(\Lambda)}$. Theo (b) và tính bất biến của $j$ dưới phép co giãn, $j(\bar\Lambda_\tau) = j(\Lambda_\tau)$ trong tất cả các trường hợp này. Vậy $j(\tau)$ là số thực.
:::

::: solution exr:ell-legendre
(a) Số hạng là $\frac{z^2}{\omega^2 (z - \omega)}$, có môđun không vượt quá $\frac{2|z|^2}{|\omega|^3}$ khi $|\omega| \ge 2|z|$. Theo @prop:ell-lattice-sum với $s = 3$, chuỗi hội tụ đều địa phương trên $\mathbb{C} \setminus \Lambda$, và theo @thm:cif-weierstrass ta có thể lấy đạo hàm từng số hạng: $\zeta'(z) = -z^{-2} - \sum (\frac{1}{(z - \omega)^2} - \frac{1}{\omega^2}) = -\wp(z)$. (b) Đạo hàm của $\zeta(z + \omega_k) - \zeta(z)$ là $-\wp(z + \omega_k) + \wp(z) = 0$, và $\mathbb{C} \setminus \Lambda$ liên thông. (c) Lấy hình bình hành có các đỉnh $a$, $a + \omega_1$, $a + \omega_1 + \omega_2$, $a + \omega_2$, chứa một điểm dàn ở bên trong và không có điểm dàn nào trên biên. Hàm $\zeta$ có một cực điểm đơn với thặng dư $1$ tại mỗi điểm dàn, nên tích phân bằng $2\pi i$. Ghép các cạnh đối diện như trong @lem:ell-opposite-sides cho
$$ \int_a^{a + \omega_1} (\zeta(z) - \zeta(z + \omega_2)) \, dz + \int_a^{a + \omega_2} (\zeta(z + \omega_1) - \zeta(z)) \, dz = -\eta_2 \omega_1 + \eta_1 \omega_2 . $$
(d) Nếu $F$ là hàm eliptic với $F' = \wp$, thì $\zeta + F$ là hằng số. Khi đó $\zeta$ là hàm eliptic và $\eta_1 = \eta_2 = 0$, trái với (c).
:::

::: solution exr:ell-period-group
Một tập bị chặn chỉ chứa hữu hạn điểm của $G$. Nếu không, các điểm này có một điểm giới hạn, và hiệu của các điểm gần nhau là các phần tử của $G \setminus \{ 0 \}$ gần $0$ tùy ý, nên $G$ không rời rạc tại $0$. Vậy các môđun nhỏ nhất trong gợi ý tồn tại. Nếu $t\omega_1 \in G$ với $t \notin \mathbb{Z}$, thì $(t - \lfloor t \rfloor)\omega_1$ là một phần tử có môđun nhỏ hơn. Vậy $G \cap \mathbb{R}\omega_1 = \mathbb{Z}\omega_1$, và nếu $G \subseteq \mathbb{R}\omega_1$ thì ta đã xong.

Trường hợp còn lại, lấy $\omega_2$ như trong gợi ý và $g \in G$. Viết $g = x\omega_1 + y\omega_2$ với $x, y$ thực, và đặt $g' = s\omega_1 + t\omega_2$ với $s = x - \lfloor x \rfloor$ và $t = y - \lfloor y \rfloor$. Khi đó $g' \in G$. Giả sử $t > 0$. Nếu $s + t \le 1$, thì $|g'| < s|\omega_1| + t|\omega_2| \le (s + t)|\omega_2| \le |\omega_2|$. Bất đẳng thức đầu là chặt vì $\omega_1$ và $\omega_2$ chỉ theo các hướng khác nhau, và $s > 0$; nếu $s = 0$, thì $|g'| = t|\omega_2| < |\omega_2|$. Điều này mâu thuẫn với cách chọn $\omega_2$, vì $g' \notin \mathbb{R}\omega_1$. Nếu $s + t > 1$, lập luận tương tự áp dụng cho $\omega_1 + \omega_2 - g'$. Vậy $t = 0$, khi đó $g' \in \mathbb{Z}\omega_1$ và $s = 0$, và $g \in \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$.
:::

::: solution exr:ell-rectangle
Vì $\bar\Lambda = \Lambda$ nên $\wp(\bar z) = \overline{\wp(z)}$. Cùng với tính chẵn và tính tuần hoàn, $\wp$ thực trên các đường thẳng $\operatorname{Re} z \in \frac{\omega_1}{2}\mathbb{Z}$ và $\operatorname{Im} z \in \frac{|\omega_2|}{2}\mathbb{Z}$. Chẳng hạn $\overline{\wp(\frac{\omega_1}{2} + it)} = \wp(\frac{\omega_1}{2} - it) = \wp(-\frac{\omega_1}{2} + it) = \wp(\frac{\omega_1}{2} + it)$. Bốn hình chữ nhật mở $R$, $-R$, $\bar R$, $-\bar R$ nằm trong hình bình hành mở có các đỉnh $\pm\frac{\omega_1}{2} \pm \frac{\omega_2}{2}$, trong đó không có hai điểm nào đồng dư.

Nếu $\wp(z) = x$ là số thực với một $z \in R$ nào đó, thì $z, -z, \bar z, -\bar z$ là bốn không điểm của hàm cấp $2$ là $\wp - x$, điều không thể xảy ra. Vậy $\wp(R)$ là một tập liên thông không chứa điểm thực, và nằm trong một nửa mặt phẳng. Với $z = \epsilon e^{i\theta}$, $0 < \theta < \frac{\pi}{2}$ và $\epsilon$ nhỏ, $\wp(z) = \epsilon^{-2} e^{-2i\theta} + O(\epsilon^2)$ có phần ảo âm, nên $\wp(R)$ nằm trong nửa mặt phẳng dưới, còn $\wp(\bar R)$ và $\wp(-\bar R)$ nằm trong nửa mặt phẳng trên.

Cho $\operatorname{Im} w < 0$. Khi đó $\wp - w$ có đúng hai không điểm $z_0$ và $-z_0$ trong một hình bình hành cơ bản, và chúng không nằm trên các đường thẳng mà trên đó $\wp$ thực. Vậy chúng nằm trong $R \cup (-R)$, và đúng một trong hai nằm trong $R$. Do đó $\wp$ ánh xạ $R$ một-một lên nửa mặt phẳng dưới. Ánh xạ ngược biến nửa mặt phẳng lên một hình chữ nhật, như ánh xạ Schwarz-Christoffel của @alg:conf-schwarz-christoffel, với bốn đỉnh ứng với $\infty, e_1, e_2, e_3$.
:::

::: solution exr:ell-group-law
(a) Cho $w \equiv z$ với $z$ không phải nửa chu kỳ, nên $\wp'(z) \ne 0$. Tiếp tuyến tại $\Phi(z)$ có hệ số góc $m = \frac{12 \wp(z)^2 - g_2}{2\wp'(z)} = \frac{\wp''(z)}{\wp'(z)}$. Khi đó $f(u) = \wp'(u) - m\wp(u) - b$ có $f(z) = 0$ và $f'(z) = \wp''(z) - m\wp'(z) = 0$, một không điểm kép tại $z$. Theo @thm:ell-abel, không điểm thứ ba của nó là $-2z$, nên tiếp tuyến cắt đường cong lần nữa tại $\Phi(-2z)$, và $\Phi(z) + \Phi(z) = \Phi(2z)$. Nếu $z$ là một nửa chu kỳ, tiếp tuyến thẳng đứng, $\Phi(z) + \Phi(z) = O = \Phi(2z)$. Nếu $w \equiv -z$, thì $\Phi(w)$ là ảnh đối xứng của $\Phi(z)$, và tổng là $O = \Phi(0)$. Nếu $w \equiv 0$, thì $\Phi(z) + O = \Phi(z)$, vì đường thẳng đứng qua $\Phi(z)$ cắt đường cong lần nữa tại ảnh đối xứng của nó.

(b) Theo (a) và @thm:ell-addition, $P + Q = \Phi(\Phi^{-1}(P) + \Phi^{-1}(Q))$ với mọi $P, Q \in E$, với song ánh $\Phi$ của @prop:ell-torus-curve. Vậy phép cộng trên $E$ là luật nhóm của $\mathbb{C}/\Lambda$ được chuyển sang qua $\Phi$. Nó kết hợp và giao hoán, $O$ là phần tử trung hòa, và $(x, -y)$ là phần tử đối của $(x, y)$.

(c) Dùng $x_3 = \frac{m^2}{4} - x_1 - x_2$, và đường thẳng để tìm $y$. Với $P + P$: $m = \frac{12 \cdot 0 - 4}{2 \cdot 2} = -1$, nên $x = \frac14$, và đường thẳng $y = 2 - x$ cho $y = \frac74$. Vậy $P + P = (\frac14, -\frac74)$. Cộng thêm $Q$: $m = \frac{2 + 7/4}{1 - 1/4} = 5$, $x = \frac{25}{4} - \frac14 - 1 = 5$, và đường thẳng cho $y = 22$, nên $(P + P) + Q = (5, -22)$. Ở phía bên kia, $P + Q = (-1, -2)$ theo @chk:ell-curves. Cộng thêm $P$: $m = \frac{2 + 2}{0 + 1} = 4$, $x = 4 - 0 + 1 = 5$, đường thẳng $y = 4x + 2$ cho $y = 22$, và $P + (P + Q) = (5, -22)$. Thật vậy $4 \cdot 125 - 20 + 4 = 484 = 22^2$.
:::

::: solution exr:ell-lemniscate
(a) và (b). Bắt đầu với dàn vuông $\Lambda_i$. Theo @chk:ell-differential-equation và @eq:ell-half-period, các bất biến của nó là $g_2 = 4 e_1^2$, $g_3 = 0$ với $e_1 = \varpi^2$, trong đó $\varpi = \pi/M(\sqrt2, 1)$ như trong @sec:ell-integrals. Theo @eq:ell-scaling, dàn $\Lambda = \varpi \Lambda_i = \mathbb{Z}\varpi + \mathbb{Z} i\varpi$ có $g_2 = 4$, $g_3 = 0$, và $e_1 = 1$, $e_2 = 0$, $e_3 = -1$. Nó là dàn chữ nhật với $\omega_1 = \varpi$. Bây giờ thế $t = s^{-1/2}$ vào độ dài cung:
$$ \int_0^r \frac{dt}{\sqrt{1 - t^4}} = \int_{1/r^2}^{\infty} \frac{ds}{2\sqrt{s^3 - s}} = \int_{1/r^2}^{\infty} \frac{ds}{\sqrt{4 s^3 - 4 s}} . $$
Theo @eq:ell-inversion, vế phải bằng $u$ đúng khi $\wp(u) = 1/r^2$, với $0 < u \le \frac{\varpi}{2}$. Vậy $\operatorname{sl}(u)^2 = 1/\wp(u)$. Tại $r = 1$ điều này cũng cho $\frac{\varpi}{2} = \int_0^1 \frac{dt}{\sqrt{1 - t^4}}$, nửa chu kỳ.

(c) Đặt $q = \wp(\frac{\varpi}{4})$. Theo @exr:ell-duplication với $g_2 = 4$ và $g_3 = 0$, $1 = e_1 = \wp(\frac{\varpi}{2}) = \frac{(q^2 + 1)^2}{4q(q^2 - 1)}$. Vậy $q^4 - 4q^3 + 2q^2 + 4q + 1 = (q^2 - 2q - 1)^2 = 0$, và $q = 1 \pm \sqrt2$. Vì $\wp > e_1 = 1$ trên $(0, \frac{\varpi}{2})$, ta có $q = 1 + \sqrt 2$ và $\operatorname{sl}(\frac{\varpi}{4})^2 = \frac{1}{1 + \sqrt2} = \sqrt2 - 1$. Số $\sqrt{\sqrt2 - 1}$ được xây dựng từ $1$ bằng các phép khai căn bậc hai, nên dựng được bằng thước và compa. Abel đã chứng minh rằng đường lemniscate chia được thành $n$ cung bằng nhau bằng thước và compa với cùng những $n$ như đối với đường tròn [@abel1827b].
:::

::: solution exr:ell-wp-compute
Chương trình cho, tại $z = 0.3 + 0.2i$ và $n = 200$, $\wp(z) \approx 2.962327 - 6.241745 i$ với cận $9.6 \cdot 10^{-5}$, $\wp'(z) \approx 10.58319 + 47.06282 i$ với cận $7.1 \cdot 10^{-4}$, $g_2 \approx 104.8414 + 17.9890 i$ và $g_3 \approx 399.1063 - 79.6318 i$. Phần dư $|\wp'^2 - 4\wp^3 + g_2\wp + g_3|$ bằng $0.024$, $0.0061$, $0.0015$ và $0.00039$ với $n = 25, 50, 100, 200$. Nó giảm theo thừa số $4$ khi $n$ tăng gấp đôi, như $n^{-2}$, đúng bằng tốc độ của các cận sai số. Tại các nửa chu kỳ $\frac12$, $\frac{1.4 + 1.1i}{2}$ và $\frac{0.4 + 1.1i}{2}$, các giá trị $|\wp'|$ với $n = 200$ là $2.0 \cdot 10^{-5}$, $3.6 \cdot 10^{-5}$ và $2.3 \cdot 10^{-5}$, nằm gọn trong các cận $1.0 \cdot 10^{-3}$, $1.8 \cdot 10^{-3}$ và $1.2 \cdot 10^{-3}$.
:::

::: solution exr:ell-lean
Tính chẵn là `PeriodPair.weierstrassP_neg`. Với nửa chu kỳ, $\wp'$ lẻ và có chu kỳ $\omega_1$, nên $\wp'(\frac{\omega_1}{2}) = \wp'(-\frac{\omega_1}{2} + \omega_1) = \wp'(-\frac{\omega_1}{2}) = -\wp'(\frac{\omega_1}{2})$. Chứng minh dưới đây đã được kiểm tra với Mathlib.

```lean
import Mathlib.Analysis.SpecialFunctions.Elliptic.Weierstrass

open PeriodPair

example (L : PeriodPair) (z : ℂ) : L.weierstrassP (-z) = L.weierstrassP z :=
  L.weierstrassP_neg z

example (L : PeriodPair) : L.derivWeierstrassP (L.ω₁ / 2) = 0 := by
  have h1 := L.derivWeierstrassP_neg (L.ω₁ / 2)
  have h2 := L.derivWeierstrassP_add_coe (-(L.ω₁ / 2)) ⟨L.ω₁, L.ω₁_mem_lattice⟩
  have h3 : -(L.ω₁ / 2) + ((⟨L.ω₁, L.ω₁_mem_lattice⟩ : L.lattice) : ℂ) = L.ω₁ / 2 := by
    show -(L.ω₁ / 2) + L.ω₁ = L.ω₁ / 2
    ring
  rw [h3, h1] at h2
  linear_combination h2 / 2
```
:::
