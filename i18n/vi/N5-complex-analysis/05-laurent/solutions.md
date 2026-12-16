---
title: Lời giải
source: content/N5-complex-analysis/05-laurent/solutions.md
source_hash: "b9604fa4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:laur-annulus
1. Phần $\sum_{n \ge 0} 2^{-n} z^n$ hội tụ khi $|z| < 2$, và phần $\sum_{n \ge 1} 2^{-n} z^{-n}$ hội tụ khi $|z| > \frac12$. Vậy chuỗi hội tụ trên $\frac12 < |z| < 2$, với tổng $\frac{2}{2 - z} + \frac{1}{2z - 1}$.
2. Lấy $\rho = 2$ trong @eq:laur-estimate. Khi đó $M(2) \le 5$, nên $|c_n| \le 5 \cdot 2^{-n}$.
3. Sự hội tụ tại một điểm với $|z| > 2$ cho $R > 2$ đối với phần không âm, và sự hội tụ tại các điểm gần $0$ cho một $r$ nhỏ đối với phần âm. Vậy chuỗi hội tụ trên $r < |z| < R$, tập này chứa $1 < |z| < 2$.
:::

::: answer chk:laur-examples
1. Đặt $u = z - 1$. Với $|u| > 1$, $\frac1z = \frac{1}{u} \cdot \frac{1}{1 + 1/u} = \sum_{n \ge 1} (-1)^{n-1} u^{-n}$. Vậy $f = \frac1u - \frac1z = \sum_{n \ge 2} (-1)^n (z - 1)^{-n}$.
2. $\sin^2 z = z^2 (1 - \frac{z^2}{3} + \frac{2z^4}{45} - \cdots)$, nên $\frac{1}{\sin^2 z} = \frac{1}{z^2} + \frac13 + \frac{z^2}{15} + \cdots$.
3. Trong $z^2 e^{1/z} = \sum_n z^{2 - n}/n!$ lũy thừa $z^{-1}$ ứng với $n = 3$. Tích phân chia cho $2\pi i$ là $c_{-1} = \frac16$.
:::

::: answer chk:laur-classification
1. $\frac{1 - \cos z}{z^2} = \frac12 - \frac{z^2}{24} + \cdots$ có một điểm bất thường bỏ được với giá trị $\frac12$. $\frac{\cos z}{z^3}$ có một cực điểm. $z \sin \frac1z = \sum_k (-1)^k z^{-2k}/(2k + 1)!$ có một điểm bất thường cốt yếu.
2. $\frac{e^z}{z^2} = \frac{1}{z^2} + \frac1z + \frac12 + \cdots$, nên phần chính là $\frac{1}{z^2} + \frac1z$.
3. $|z f(z)| \le |z|^{1/2} \to 0$, nên dạng tổng quát của @thm:laur-riemann-removable áp dụng được. Hàm mở rộng liên tục tại $0$, nên $f$ bị chặn gần $0$.
:::

::: answer chk:laur-poles
1. $z^2 \sin z$ có một không điểm cấp $3$ tại $0$, nên hàm thứ nhất có một cực điểm cấp $3$. Trong hàm thứ hai, $e^z - 1$ có một không điểm đơn, nên @eq:laur-quotient cho một cực điểm cấp $3$.
2. Với $g(z) = z$ và $h(z) = z^4 - 1$, $c_{-1} = g(i)/h'(i) = i/(4i^3) = -\frac14$.
3. Các không điểm của $e^z - 1$ là các điểm $2\pi i k$, và đạo hàm $e^z = 1$ tại đó khác $0$. Vậy các cực điểm là các điểm $2\pi i k$, $k \in \mathbb{Z}$, và tất cả đều đơn.
:::

::: answer chk:laur-essential
1. Ta cần $1/z = 2\pi i k$ với $k \ne 0$, nên $z = -i/(2\pi k)$. Khi đó $|z| < 0.01$ khi và chỉ khi $|k| \ge 16$.
2. Theo @thm:laur-casorati-weierstrass với $w = 0$, mỗi $D'(a, 1/n)$ chứa một điểm $z_n$ với $|f(z_n)| < 1/n$.
3. Chuỗi $\sin \frac1z = \sum_k (-1)^k z^{-2k - 1}/(2k + 1)!$ có vô hạn lũy thừa âm. Vì $\sin(\frac{\pi}{2} + iy) = \cosh y$, các điểm $z_n = 1/(\frac{\pi}{2} + 2\pi n + i \ln(2 + \sqrt3))$ thỏa $\sin(1/z_n) = 2$, và $z_n \to 0$.
:::

::: answer chk:laur-infinity
1. $\frac{z^3 + 1}{z - 2}$ có một cực điểm cấp $2$ tại $\infty$. $\sin z$ có một điểm bất thường cốt yếu ở đó. $e^{1/z}$ có một điểm bất thường bỏ được với giá trị $1$.
2. Đặt $g(w) = f(1/w)$. Khi đó $|w^3 g(w)| \le 5$ với $0 < |w| \le 1$, nên $w^3 g(w)$ có một điểm bất thường bỏ được tại $0$, và $g$ có một cực điểm cấp không quá $3$ hoặc một điểm bất thường bỏ được ở đó. Theo @thm:laur-entire-polynomial, $f$ là một đa thức bậc không quá $3$.
3. $\frac{z^3}{z^2 - 1} = z + \frac{z}{z^2 - 1} = z + z^{-1} + z^{-3} + \cdots$ với $|z| > 1$, nên phần chính tại $\infty$ là $z$.
:::

::: answer chk:laur-partial-fractions
1. $\frac{z^3}{z^2 - 1} = z + \frac{1/2}{z - 1} + \frac{1/2}{z + 1}$.
2. Tại $2$ hệ số là $\frac14$. Tại $0$, $g(z) = 1/(z - 2)$ cho $g(0) = -\frac12$ và $g'(0) = -\frac14$. Vậy $\frac{1}{z^2(z - 2)} = -\frac{1}{2z^2} - \frac{1}{4z} + \frac{1}{4(z - 2)}$.
3. Nhân cả hai vế với $z$ và cho $z \to \infty$. Vế trái dần tới $0$ khi $n \ge 2$, và vế phải dần tới $\frac1n \sum_k \omega^k$.
:::

## Bài tập

::: solution exr:laur-annuli
1. Viết $f = \frac{1}{z - 2} - \frac{1}{z - 1}$. Trên $|z| < 1$, $f(z) = \sum_{n \ge 0} (1 - 2^{-n-1}) z^n$. Trên $1 < |z| < 2$, $f(z) = -\sum_{n \ge 1} z^{-n} - \sum_{n \ge 0} 2^{-n-1} z^n$. Trên $|z| > 2$, $\frac{1}{z - 2} = \sum_{n \ge 1} 2^{n-1} z^{-n}$, nên $f(z) = \sum_{n \ge 2} (2^{n-1} - 1) z^{-n}$.
2. $\frac{1}{z^2(1 - z)} = \sum_{n \ge 0} z^{n - 2} = z^{-2} + z^{-1} + 1 + z + \cdots$.
:::

::: solution exr:laur-types
1. $\frac{z^2 - 1}{z - 1} = z + 1$ với $z \ne 1$: bỏ được, với giá trị $2$. $\frac{\sin z}{z^2} = \frac1z - \frac{z}{6} + \cdots$: một cực điểm đơn.
2. $z^2 \sin \frac1z = \sum_k (-1)^k z^{1 - 2k}/(2k + 1)!$ và $\cos \frac1z = \sum_k (-1)^k z^{-2k}/(2k)!$ có vô hạn lũy thừa âm: cả hai đều là cốt yếu.
3. Theo @eq:laur-bernoulli, $\frac{1}{e^z - 1} = \frac1z \cdot \frac{z}{e^z - 1} = \frac1z - \frac12 + \frac{z}{12} - \cdots$. Vậy điểm bất thường là bỏ được, với giá trị $-\frac12$.
:::

::: solution exr:laur-pole-orders
1. $(z^2 + 1)^2 = (z - i)^2 (z + i)^2$ có một không điểm cấp $2$ tại $i$: một cực điểm cấp $2$. Tại $0$, $\sin^2 z$ có một không điểm cấp $2$ và $z$ có một không điểm cấp $1$, nên @eq:laur-quotient cho một cực điểm đơn.
2. $z(e^z - 1)$ có một không điểm cấp $2$ tại $0$: một cực điểm cấp $2$. Tại $\pi$, $\sin^2 z$ có một không điểm cấp $2$ và $z - \pi$ có một không điểm cấp $1$: một cực điểm đơn.
:::

::: solution exr:laur-principal-parts
1. $e^z = e \cdot e^{z - 1} = e (1 + (z - 1) + \cdots)$, nên phần chính tại $1$ là $\frac{e}{(z - 1)^2} + \frac{e}{z - 1}$.
2. $z \sin z = z^2 (1 - \frac{z^2}{6} + \cdots)$, nên $\frac{1}{z \sin z} = \frac{1}{z^2} + \frac16 + \cdots$. Phần chính là $\frac{1}{z^2}$.
3. $\cot$ có chu kỳ $\pi$, nên $\cot z = \cot(z - k\pi)$, và @eq:laur-cot cho phần chính $\frac{1}{z - k\pi}$.
:::

::: solution exr:laur-integrals
1. $z^k e^{1/z} = \sum_{n \ge 0} z^{k - n}/n!$, và lũy thừa $z^{-1}$ ứng với $n = k + 1$. Vậy tích phân bằng $2\pi i/(k + 1)!$ khi $k \ge -1$, và bằng $0$ khi $k \le -2$.
2. Đường tròn $C(0, 2)$ nằm trong $|z| > 1$, nơi chuỗi của @ex:laur-three-annuli không có lũy thừa $z^{-1}$. Vậy tích phân thứ nhất bằng $0$. Đường tròn $C(0, 1)$ nằm trong $0 < |z| < \pi$, nơi @eq:laur-cot có $c_{-1} = 1$. Vậy tích phân thứ hai bằng $2\pi i$.
:::

::: solution exr:laur-bessel
1. Với $z \ne 0$ các chuỗi $\sum_j z^j/j!$ và $\sum_k z^{-k}/k!$ hội tụ tuyệt đối, nên các tích của các số hạng của chúng có thể cộng theo thứ tự bất kỳ. Gom các số hạng với $j - k = n$: $c_n = \sum_{k \ge \max(0, -n)} \frac{1}{(k + n)! \, k!}$. Đây là công thức đã nêu với $n \ge 0$. Hàm không đổi khi thay $z$ bằng $1/z$, nên $c_{-n} = c_n$ theo @prop:laur-uniqueness.
2. Lấy $\rho = 1$ và $\zeta = e^{it}$ trong @eq:laur-coefficients: $c_n = \frac{1}{2\pi} \int_0^{2\pi} e^{2 \cos t} e^{-int} \, dt$. Phép thế $t \mapsto 2\pi - t$ chứng tỏ rằng phần với $\sin nt$ bằng $0$ và tích phân của phần côsin trên $[0, 2\pi]$ bằng hai lần tích phân trên $[0, \pi]$.
3. $c_0 = \sum 1/(k!)^2 = 2.279585$ và $c_1 = \sum 1/(k! (k + 1)!) = 1.590637$.
:::

::: solution exr:laur-bernoulli-numbers
1. Với $n = 6$: $1 - \frac72 + \frac{21}{6} - \frac{35}{30} + 7B_6 = 0$, nên $B_6 = \frac{1}{42}$. Với $n = 8$: $1 - \frac92 + 6 - \frac{126}{30} + \frac{84}{42} + 9B_8 = 0$, nên $B_8 = -\frac{1}{30}$.
2. Với $c = \cot z$, $2 \cot 2z = (c^2 - 1)/c$, nên $\cot z - 2\cot 2z = 1/c = \tan z$. Theo @eq:laur-cot,
$$ \tan z = \sum_{k \ge 1} \frac{(-4)^k (1 - 4^k) B_{2k}}{(2k)!} z^{2k - 1} = z + \frac{z^3}{3} + \frac{2z^5}{15} + \cdots , $$
với $0 < |z| < \pi/2$, nơi cả hai chuỗi đều hội tụ. Số hạng với $k = 0$ triệt tiêu.
3. Bán kính là $\pi/2$. Hàm $\tan z$ chỉnh hình trên $|z| < \pi/2$, và nó không bị chặn gần $\pm \pi/2$.
:::

::: solution exr:laur-tan-cot
1. Các không điểm của $\sin z$ là các điểm $k\pi$ (@prop:cps-trig-zeros), và $\cos k\pi = \pm 1 \ne 0$. Vậy chúng là các không điểm đơn, $\cot z$ có các cực điểm đơn ở đó, và @eq:laur-simple-pole cho $c_{-1} = \cos k\pi / \cos k\pi = 1$.
2. Các không điểm của $\cos z$ là các điểm $a = \frac{\pi}{2} + k\pi$, nơi $\sin a = \pm 1$. Vậy $c_{-1} = \sin a / (-\sin a) = -1$.
3. Với $h(z) = \sin \pi z$, $h'(n) = \pi \cos \pi n = (-1)^n \pi$. Vậy $\pi \cot \pi z$ có $c_{-1} = \pi \cos \pi n / h'(n) = 1$, và $\pi/\sin \pi z$ có $c_{-1} = \pi/h'(n) = (-1)^n$.
:::

::: solution exr:laur-infinity-types
1. $\sin z = \sum (-1)^k z^{2k+1}/(2k + 1)!$ có vô hạn lũy thừa dương: cốt yếu tại $\infty$. Với $|z| > 1$, $\frac{z}{z^2 + 1} = z^{-1} - z^{-3} + \cdots$: bỏ được tại $\infty$ với giá trị $0$. $P(1/z)$ chỉ có các lũy thừa không dương: bỏ được với giá trị $P(0)$.
2. Chuỗi Laurent trên $A(0; 0, \infty)$ là chuỗi tại $0$ và tại $\infty$. Bỏ được tại $0$ nghĩa là $c_n = 0$ với $n < 0$, và bỏ được tại $\infty$ nghĩa là $c_n = 0$ với $n > 0$. Vậy $f = c_0$.
3. Một cực điểm tại $0$ chỉ để lại hữu hạn $n < 0$ với $c_n \ne 0$, và một cực điểm tại $\infty$ chỉ để lại hữu hạn $n > 0$.
:::

::: solution exr:laur-laurent-proof
1. Cho $|z - a| < \rho < \rho' < R$. Hàm $\zeta \mapsto f(\zeta)/(\zeta - z)$ chỉnh hình trên hình vành khăn $A(a; \max(r, |z - a|), R)$, tập này chứa cả hai đường tròn, nên @eq:cint-annulus cho các tích phân bằng nhau. Với $\rho$ cố định, viết tích phân theo $t \in [0, 2\pi]$ với $\zeta = a + \rho e^{it}$. Hàm dưới dấu tích phân liên tục theo $(t, z)$ và chỉnh hình theo $z \in D(a, \rho)$, nên @prop:cif-integral-holomorphic chứng tỏ rằng $f_1$ chỉnh hình trên $D(a, \rho)$. Các đĩa này phủ $D(a, R)$.
2. Cùng lập luận đó dùng được trên $|z - a| > \rho$. Cho $M = \max_{C(a, \rho)} |f|$. Với $|z - a| \ge 2\rho$, $|\zeta - z| \ge |z - a|/2$, nên $|f_2(z)| \le 2\rho M/|z - a| \to 0$.
3. @eq:cif-annulus chính là $f = f_1 + f_2$. Nếu cũng có $f = g_1 + g_2$, thì $f_1 - g_1 = g_2 - f_2$ trên hình vành khăn. Vậy hàm bằng $f_1 - g_1$ trên $D(a, R)$ và bằng $g_2 - f_2$ trên $|z - a| > r$ được xác định tốt và là hàm nguyên. Nó dần tới $0$ tại $\infty$, nên nó bị chặn, và theo @thm:cif-liouville nó là hằng số $0$.
4. Các chuỗi hình học trong chứng minh của @thm:laur-laurent cho $f_1(z) = \sum_{n \ge 0} c_n (z - a)^n$ và $f_2(z) = \sum_{n \ge 1} c_{-n} (z - a)^{-n}$.
:::

::: solution exr:laur-riemann-proof
1. $(h(z) - h(a))/(z - a) = (z - a) f(z) \to 0$, nên $h'(a) = 0$.
2. Hàm $h$ chỉnh hình trên $D'(a, r)$ và khả vi phức tại $a$, nên nó chỉnh hình trên $D(a, r)$. Theo @thm:cif-analytic, $h(z) = \sum_n a_n (z - a)^n$ ở đó, với $a_0 = h(a) = 0$ và $a_1 = h'(a) = 0$. Vậy $f(z) = \sum_{n \ge 2} a_n (z - a)^{n - 2}$ với $z \ne a$, và chuỗi chỉnh hình trên $D(a, r)$.
3. $f(z) = 1/(z - a)$ có $(z - a) f(z) = 1$, nhưng $a$ là một cực điểm.
:::

::: solution exr:laur-cw-proof
1. Theo @thm:laur-casorati-weierstrass, mỗi $D'(a, 1/n)$ chứa một điểm $z_n$ với $|f(z_n) - w| < 1/n$.
2. Theo @thm:laur-entire-polynomial, $\infty$ là một điểm bất thường cốt yếu của $f$, nên $g(u) = f(1/u)$ có một điểm bất thường cốt yếu tại $0$. Phần 1 cho $u_n \to 0$ với $g(u_n) \to w$. Đặt $z_n = 1/u_n$.
3. Nếu $f^2$ bị chặn gần $a$, thì $f$ sẽ bị chặn gần $a$, và $a$ sẽ là bỏ được đối với $f$. Nếu $|f^2| \to \infty$, thì $|f| \to \infty$, và $a$ sẽ là một cực điểm của $f$. Vậy $f^2$ không bị chặn gần $a$ và cũng không dần tới $\infty$, nên điểm bất thường của nó là cốt yếu.
:::

::: solution exr:laur-rational-proof
1. Gần $a_j$, $f = g_j/(z - a_j)^{m_j}$ theo @thm:laur-pole-order, nên $Qf$ có một điểm bất thường bỏ được ở đó và mở rộng thành một hàm nguyên. Tại $\infty$, $f$ bị chặn hoặc có một cực điểm cấp $m$ nào đó, nên $|f(z)| \le C |z|^m$ khi $|z|$ lớn, và $|Q f| \le C' |z|^{m + \deg Q}$. Khi đó $u^{m + \deg Q} (Qf)(1/u)$ bị chặn gần $0$, nên $Qf$ có một cực điểm hoặc một điểm bất thường bỏ được tại $\infty$. Theo @thm:laur-entire-polynomial, $Qf$ là một đa thức, và $f = (Qf)/Q$.
2. Viết $f = P/Q$ không có không điểm chung, $p = \deg P$, $q = \deg Q$. Trong $\mathbb{C}$, $f$ có $p$ không điểm và $q$ cực điểm, tính cả cấp, theo định lý cơ bản của đại số (@thm:cif-fta) và @eq:laur-quotient. Với $P^*(u) = u^p P(1/u)$ và $Q^*(u) = u^q Q(1/u)$, các đa thức có giá trị khác không tại $0$, ta có $f(1/u) = u^{q - p} P^*(u)/Q^*(u)$. Vậy tại $\infty$ có một không điểm cấp $q - p$ nếu $q > p$ và một cực điểm cấp $p - q$ nếu $p > q$. Tổng cộng có $\max(p, q)$ không điểm và $\max(p, q)$ cực điểm.
3. Với $w \in \mathbb{C}$, $f - w$ là hàm hữu tỉ có cùng các cực điểm như $f$, nên nó có $\max(p, q)$ không điểm. Giá trị $\infty$ được nhận tại các cực điểm, $\max(p, q)$ lần.
:::

::: solution exr:laur-little-picard
Hàm $f - a$ có cùng cấp hữu hạn như $f$ và không có không điểm. Theo sự kiện từ Chương 11, $f - a = e^{p}$ với một đa thức $p$. Bây giờ $e^{p}$ bỏ qua giá trị $b - a \ne 0$, nên $p$ bỏ qua giá trị $\operatorname{Log}(b - a)$. Một đa thức khác hằng nhận mọi giá trị, theo @thm:cif-fta. Vậy $p$ là hằng, và $f$ cũng vậy.
:::

::: solution exr:laur-largest-annulus
1. Đặt $\rho_+ = 1/\limsup |c_n|^{1/n}$ và $\rho_- = \limsup |c_{-n}|^{1/n}$. Chuỗi hội tụ trên $A(a; r, R)$, nên $\rho_- \le r < R \le \rho_+$. Tổng của nó chỉnh hình trên $A(a; \rho_-, \rho_+)$ và bằng $f$ trên $A(a; r, R)$, nên $f$ mở rộng được lên $A(a; \rho_-, \rho_+)$. Ngược lại, cho $F$ mở rộng $f$ lên $A(a; r', R')$. Chuỗi Laurent của $F$ hội tụ tới $f$ trên $A(a; r, R)$, nên theo @prop:laur-uniqueness nó có các hệ số $c_n$. Nó hội tụ trên $A(a; r', R')$, nên $\rho_- \le r'$ và $\rho_+ \ge R'$. Vậy $\rho_- = r^*$ và $\rho_+ = R^*$.
2. Vì $1/\rho_2 > \limsup |c_n|^{1/n}$, $|c_n| \le \rho_2^{-n}$ với mọi $n$ vượt quá một $n_0$ nào đó. Điều tương tự đúng với $c_{-n}$ và $\rho_1^n$. Lấy $C$ đủ lớn cho hữu hạn $n$ còn lại.
3. $1/\sin z$ chỉnh hình trên $0 < |z| < \pi$ và không bị chặn gần $0$ và gần $\pm\pi$. Vậy $r^* = 0$ và $R^* = \pi$, và $\limsup |c_n|^{1/n} = 1/\pi$.
:::

::: solution exr:laur-compute
1. Chương trình cho $c_0 = 2.2795853$, $c_{\pm 1} = 1.5906369$, $c_{\pm 2} = 0.6889484$ và $c_{\pm 3} = 0.2127400$, khớp với @exr:laur-bessel tới mọi chữ số được in ra. Theo @eq:laur-aliasing sai số vào cỡ $c_{32} < 10^{-35}$, dưới sai số làm tròn.
2. Các giá trị là $-1.7558$, $-1.2274$ và $-1.0356$, trong khi $c_0 = -1$. Trên $|z| < 1$, $c_n = -1$ với $n \ge 0$ và $c_{-n} = 0$ với $n \ge 2$. Vậy @eq:laur-aliasing cho $\tilde c_0 = -1 - \sum_{l \ge 1} 0.9^{lN} = -1 - 0.9^N/(1 - 0.9^N)$, chính là giá trị đã tính. Đường tròn nằm gần cực điểm tại $1$, nên sai số giảm chậm theo $N$.
:::

::: solution exr:laur-lean
Chứng minh chặn $\|\sin z\|$ bởi $2\|z\|$ trên đĩa, từ `Complex.sin_bound`, rồi chia cho $\|z\|$.

```lean
import Mathlib

open Metric Set

example : DifferentiableOn ℂ
    (Function.update (fun z : ℂ => Complex.sin z / z) 0
      ((nhdsWithin (0 : ℂ) {0}ᶜ).limUnder (fun z : ℂ => Complex.sin z / z)))
    (ball (0 : ℂ) 1) := by
  apply Complex.differentiableOn_update_limUnder_of_bddAbove (ball_mem_nhds 0 one_pos)
  · intro z hz
    have hz0 : z ≠ 0 := fun h => hz.2 (by simp [h])
    exact ((Complex.differentiable_sin z).div differentiableAt_id hz0).differentiableWithinAt
  · refine ⟨2, ?_⟩
    rintro _ ⟨z, ⟨hz1, hz0⟩, rfl⟩
    have h1 : ‖z‖ ≤ 1 := le_of_lt (by simpa using hz1)
    have hz0' : z ≠ 0 := fun h => hz0 (by simp [h])
    have hpos : 0 < ‖z‖ := norm_pos_iff.mpr hz0'
    have hb := Complex.sin_bound h1
    have h3 : ‖z - z ^ 3 / 6‖ ≤ ‖z‖ + ‖z‖ ^ 3 / 6 := by
      calc ‖z - z ^ 3 / 6‖ ≤ ‖z‖ + ‖z ^ 3 / 6‖ := norm_sub_le _ _
        _ = ‖z‖ + ‖z‖ ^ 3 / 6 := by simp [norm_pow]
    have h5 : ‖z‖ ^ 5 ≤ ‖z‖ := by
      simpa using pow_le_pow_of_le_one (norm_nonneg z) h1 (by norm_num : 1 ≤ 5)
    have h3' : ‖z‖ ^ 3 ≤ ‖z‖ := by
      simpa using pow_le_pow_of_le_one (norm_nonneg z) h1 (by norm_num : 1 ≤ 3)
    have hs : ‖Complex.sin z‖ ≤ 2 * ‖z‖ := by
      calc ‖Complex.sin z‖ = ‖(Complex.sin z - (z - z ^ 3 / 6)) + (z - z ^ 3 / 6)‖ := by
            rw [sub_add_cancel]
        _ ≤ ‖Complex.sin z - (z - z ^ 3 / 6)‖ + ‖z - z ^ 3 / 6‖ := norm_add_le _ _
        _ ≤ ‖z‖ ^ 5 / 100 + (‖z‖ + ‖z‖ ^ 3 / 6) := add_le_add hb h3
        _ ≤ 2 * ‖z‖ := by linarith
    show ‖Complex.sin z / z‖ ≤ 2
    rw [norm_div, div_le_iff₀ hpos]
    exact hs
```
:::
