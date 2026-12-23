---
title: Lời giải
source: content/N10-dynamical-systems/01-orbits/solutions.md
source_hash: "a5dfacf9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:orb-systems
1. $D(\frac15) = \frac25$, $D^2(\frac15) = \frac45$ và $D^3(\frac15) = \frac35$. Với ánh xạ lều, $T(\frac15) = \frac25$, $T^2(\frac15) = \frac45$ và $T^3(\frac15) = 2 - \frac85 = \frac25$.
2. $0$ và $1 - 1/3.9 = \frac{29}{39} = 0.7436$.
3. Các ánh xạ $\varphi_t(x) = \operatorname{sign}(x) |x|^{3^t}$ thỏa mãn $\varphi_0 = \mathrm{id}$ và $\varphi_{t+s} = \varphi_t \circ \varphi_s$, vì $(|x|^{3^s})^{3^t} = |x|^{3^{t+s}}$, và $\varphi_1(x) = x^3$. Lấy đạo hàm tại $t = 0$ cho trường $f(x) = (\ln 3) \, x \ln |x|$, với $f(0) = 0$.
:::

::: answer chk:orb-orbits
1. Dưới $D$ quỹ đạo là $\frac15, \frac25, \frac45, \frac35, \frac15, \ldots$, với tiền chu kỳ $0$ và chu kỳ $4$. Dưới $T$ nó là $\frac15, \frac25, \frac45, \frac25, \ldots$, với tiền chu kỳ $1$ và chu kỳ $2$.
2. Với $x \mapsto x/2$, $\omega(x) = \{ 0 \}$ với mọi $x$. Với $x \mapsto -x$ quỹ đạo là $x, -x, x, \ldots$, nên $\omega(x) = \{ x, -x \}$.
3. Không: $T([0, \frac12]) = [0, 1]$. Có: cả hai điểm đều là điểm bất động.
:::

::: answer chk:orb-periodic
1. Các điểm là $\frac{k}{7}$ với $k = 1, \ldots, 6$. Các chu trình là $\{ \frac17, \frac27, \frac47 \}$ và $\{ \frac37, \frac67, \frac57 \}$.
2. Vì $7$ là số nguyên tố, $P_7 = 2^7 - 2 = 126$, và có $126 / 7 = 18$ chu trình.
3. $T(\frac25) = \frac45$ và $T(\frac45) = 2 - \frac85 = \frac25$, và không điểm nào là điểm bất động.
:::

::: answer chk:orb-cobweb
1. Với $\mu = 0.5$, điểm bất động duy nhất trong $[0, 1]$ là $0$, với $f'(0) = 0.5$: hút. Với $\mu = 2$, $f'(0) = 2$ và $0$ đẩy, còn $p = \frac12$ có $f'(p) = 0$ và hút. Với $\mu = 3.5$, $0$ đẩy và $p = \frac57$ có $f'(p) = -1.5$, nên nó cũng đẩy.
2. Các điểm bất động là $0$ và $1$. Đạo hàm $2 - 2x$ bằng $2$ tại $0$, điểm này đẩy, và bằng $0$ tại $1$, điểm này hút.
3. Với $f'(x) = 2x$, nhân tử là $f'(0) f'(-1) = 0$, nên chu trình là siêu hút.
:::

::: answer chk:orb-conjugacy
1. $h(0) = 0$ và $h(\frac23) = \sin^2(\pi/3) = \frac34$. Đây là các điểm bất động của $L$, các nghiệm của $4x(1 - x) = x$.
2. Không. Điểm bất động $0$ đẩy với $x \mapsto 2x$ và hút với $x \mapsto x/2$, và theo @thm:orb-conjugacy-keeps một liên hợp biến nó thành một điểm bất động cùng loại.
3. Không. Nửa liên hợp $k$ của @ex:orb-tent-factor đi từ $D$, có một điểm bất động $0$ trên đường tròn, tới $T$, có hai điểm bất động $0$ và $\frac23$. Một nửa liên hợp biến điểm bất động thành điểm bất động, nhưng nó không nhất thiết đạt tới tất cả các điểm bất động.
:::

::: answer chk:orb-circle
1. $F(x) = 3x$ là một phép nâng, nên bậc là $3$. Các điểm bất động thỏa $3x - x \in \mathbb{Z}$, nên chúng là $0$ và $\frac12$.
2. Mọi điểm đều tuần hoàn với chu kỳ nguyên tố $8$, vì $\frac38$ ở dạng tối giản.
3. $n = 5$: $5\sqrt2 = 7.0711$, nên $d(R_\alpha^5(0), 0) = 0.0711$.
:::

::: answer chk:orb-flows-maps
1. Chu trình $r = 1$ có chu kỳ $\pi$, vì $\theta$ tăng thêm $2\pi$ trong thời gian $\pi$. Mọi điểm quay lại nửa đường thẳng sau thời gian $\pi$.
2. $P(0.5, 0.5) = (0.680, 0.267)$.
3. Phép treo của ánh xạ đồng nhất của một điểm là một đường tròn, được đi hết trong thời gian $1$. Với $x \mapsto -x$, hai đoạn $\{ -1 \} \times [0, 1]$ và $\{ 1 \} \times [0, 1]$ được dán nối đầu với nhau thành một đường tròn, đó là một quỹ đạo tuần hoàn chu kỳ $2$.
:::

## Bài tập

::: solution exr:orb-squaring-orbits
Ta có $f^n(x) = x^{2^n}$. Các điểm $0$ và $1$ là điểm bất động, và $-1$ là điểm cuối cùng bất động, vì $f(-1) = 1$. Với $0 < |x| < 1$, quỹ đạo giảm tới $0$ từ bước đầu tiên trở đi và không bao giờ đạt tới nó, nên $x$ không cuối cùng tuần hoàn và $\omega(x) = \{ 0 \}$. Với $|x| > 1$ quỹ đạo tăng tới $\infty$, và $\omega(x)$ là tập rỗng. Các số âm không có nghịch ảnh, $0$ có một nghịch ảnh $0$, và mỗi $y > 0$ có hai nghịch ảnh $\pm \sqrt y$.
:::

::: solution exr:orb-quadratic-minus-one
1. $x^2 - 1 = x$ cho $x = (1 \pm \sqrt5)/2$, tức là $1.618$ và $-0.618$. Vì $f'(x) = 2x$, các đạo hàm là $3.236$ và $-1.236$, và cả hai điểm bất động đều đẩy.
2. $f(0) = -1$ và $f(-1) = 0$. Nhân tử là $f'(0) f'(-1) = 0 \cdot (-2) = 0$.
3. $f^2(x) - x = (x^2 - 1)^2 - 1 - x = x^4 - 2x^2 - x = x (x + 1)(x^2 - x - 1)$. Các nghiệm là $0$, $-1$ và hai điểm bất động, nên $\{ 0, -1 \}$ là chu trình $2$ điểm duy nhất.
:::

::: solution exr:orb-classify
1. Hàm $\cos x - x$ có đạo hàm $-\sin x - 1 \le 0$, với các không điểm cô lập, nên nó giảm ngặt và có một không điểm, $p = 0.739085$. Khi đó $\cos'(p) = -0.6736$, và $p$ hút; biểu đồ mạng nhện xoắn vào trong.
2. $x^3 = x$ cho $-1$, $0$ và $1$. Đạo hàm $3x^2$ bằng $3$ tại $\pm 1$, các điểm này đẩy, và bằng $0$ tại $0$, điểm này hút.
3. $\frac12 x + \frac1x = x$ cho $x = \sqrt2$. Đạo hàm $\frac12 - 1/x^2$ bằng $0$ tại đó, nên $\sqrt2$ hút. Đây là ánh xạ Newton cho $x^2 - 2$.
:::

::: solution exr:orb-doubling-prime
1. Với $|\operatorname{Per}_n(D)| = 2^n - 1$ ta được $P_1 = 1$, $P_2 = 2$, $P_3 = 6$, $P_4 = 12$, $P_5 = 30$, $P_6 = 54$, $P_7 = 126$ và $P_8 = 255 - 1 - 2 - 12 = 240$.
2. Các ước của $p$ là $1$ và $p$, nên $P_p = (2^p - 1) - P_1 = 2^p - 2$. Theo @lem:orb-prime-period, mỗi chu trình có chu kỳ nguyên tố $p$ có đúng $p$ điểm, và các chu trình khác nhau thì rời nhau.
3. Số chu trình $P_p / p$ là một số nguyên, nên $p$ chia hết $2^p - 2$.
:::

::: solution exr:orb-floyd
1. Quỹ đạo của $\frac1{10}$ là $\frac1{10}, \frac15, \frac25, \frac45, \frac35, \frac15, \ldots$. Ở bước 3 các cặp $(s, r)$ là $(\frac15, \frac25)$, $(\frac25, \frac35)$, $(\frac45, \frac25)$ và $(\frac35, \frac35)$, nên vòng lặp kết thúc với $k = 4$. Bước 4 di chuyển $s$ từ $\frac1{10}$ tới $\frac15$ và $r$ từ $\frac35$ tới $\frac15$, nên $\mu = 1$. Bước 5 đếm được $\lambda = 4$.
2. Nếu $e \ge 1$, thì $p$ lẻ, và $2p/q = p / (2^{e-1} q')$ ở dạng tối giản; trừ đi một số nguyên không làm thay đổi mẫu số. Nếu $q$ lẻ, $2p \bmod q$ nguyên tố cùng nhau với $q$, nên mẫu số vẫn là $q$. Vậy $D^j(x)$ có mẫu số $2^{e - j} q'$ với $j \le e$ và $q'$ sau đó. Theo @prop:orb-doubling-periodic, các điểm tuần hoàn là các phân số có mẫu số lẻ, nên tiền chu kỳ là $e$.
3. Cho $y = D^e(x) = r/q'$ với $r$ nguyên tố cùng nhau với $q'$. Khi đó $D^\lambda(y) = y$ nghĩa là $2^\lambda r \equiv r \pmod{q'}$, điều này đúng khi và chỉ khi $2^\lambda \equiv 1 \pmod{q'}$, vì $r$ khả nghịch modulo $q'$.
:::

::: solution exr:orb-power-conjugacy
1. $h(2x) = 2^\gamma x^\gamma$ bằng $3 h(x)$ khi $2^\gamma = 3$, nên $\gamma = \log 3 / \log 2 = 1.585$.
2. Trên $(0, \infty)$, cả $h$ và $h^{-1}(y) = y^{1/\gamma}$ đều trơn với đạo hàm dương. Vì $1/\gamma < 1$, tỉ sai phân $y^{1/\gamma}/y$ của $h^{-1}$ tại $0$ dần tới $\infty$.
3. Một liên hợp biến điểm bất động duy nhất $0$ của $f$ thành điểm bất động duy nhất $0$ của $g$. Nếu nó khả vi tại $0$, lấy đạo hàm $h(2x) = 3h(x)$ tại đó sẽ cho $2h'(0) = 3h'(0)$, nên $h'(0) = 0$. Khi đó $h^{-1}$ không khả vi tại $0$, theo quy tắc dây chuyền áp dụng cho $h^{-1} \circ h = \mathrm{id}$.
:::

::: solution exr:orb-two-cycle-born
1. Khi $\mu \to 3$, căn bậc hai $\sqrt{(\mu + 1)(\mu - 3)}$ dần tới $0$, và $q_{1,2} \to 4/6 = \frac23$.
2. Nhân tử $m(\mu) = 4 + 2\mu - \mu^2$ giảm với $\mu > 1$, với $m(3) = 1$ và $m(1 + \sqrt6) = 4 + 2 + 2\sqrt6 - (7 + 2\sqrt6) = -1$. Vậy $m(\mu) < -1$ với $\mu > 1 + \sqrt6$, và chu trình đẩy theo @prop:orb-repelling áp dụng cho $f^2$.
3. Tại $\mu = 4$ chu trình là $(5 \mp \sqrt5)/8$, tức là $0.3455$ và $0.9045$, với nhân tử $4 + 8 - 16 = -4$. Vì $\cos(2\pi/5) = (\sqrt5 - 1)/4$, ta được $h(\frac25) = \sin^2(\pi/5) = \frac12 (1 - \cos(2\pi/5)) = (5 - \sqrt5)/8$, và tương tự $h(\frac45) = (5 + \sqrt5)/8$. Nhân tử của chu trình của ánh xạ lều cũng là $2 \cdot (-2) = -4$. Điều này khớp với nhận xét sau @thm:orb-conjugacy-keeps, vì $h$ là một vi phôi của $(0, 1)$.
:::

::: solution exr:orb-degree-power
1. $z = e^{2\pi i x}$ cho $z^d = e^{2\pi i d x}$, nên ánh xạ là $x \mapsto dx \bmod 1$, với phép nâng $dx$ và bậc $d$.
2. $\bar z = e^{-2\pi i x}$ cho bậc $-1$, và $z^2 \bar z^5 = e^{2\pi i (2 - 5) x}$ cho bậc $-3$.
3. Cho $f$ không đi qua điểm $\pi(c)$, và cho $F$ là một phép nâng. Khi đó $F(\mathbb{R})$ là một khoảng không chứa điểm nào của $c + \mathbb{Z}$, nên nó nằm trong một khoảng $(c + k, c + k + 1)$ nào đó. Khi đó $|F(x + n) - F(x)| = |n \deg f| < 1$ với mọi $n$, nên $\deg f = 0$.
:::

::: solution exr:orb-degree-minus-one
1. Cho $F$ là một phép nâng và $G(x) = F(x) - x$. Khi đó $G(x + 1) = G(x) - 2$, nên trên $[0, 1)$ hàm $G$ nhận mọi giá trị trong $(G(0) - 2, G(0)]$. Khoảng này chứa hai số nguyên, đạt được tại hai điểm khác nhau, và mỗi điểm như vậy là điểm bất động. Với $x \mapsto -x$ điều kiện là $2x \in \mathbb{Z}$, cho $0$ và $\frac12$.
2. Một phép quay $R_\alpha$ với $\alpha \notin \mathbb{Z}$ có bậc $1$ và không có điểm bất động. Ánh xạ đồng nhất có bậc $1$, và mọi điểm đều là điểm bất động.
3. $\deg f^2 = (-1)^2 = 1$, và hai điểm bất động của $f$ từ phần 1 được $f^2$ giữ cố định.
:::

::: solution exr:orb-suspension
1. Dòng là $\varphi_t(x, y) = (x + t, y + \alpha t)$ modulo $\mathbb{Z}^2$. Một điểm $(0, y)$ quay lại đường tròn $x = 0$ lần đầu tại $t = 1$, tại điểm $(1, y + \alpha) \equiv (0, y + \alpha)$.
2. Ánh xạ $(y, s) \mapsto (s, y + \alpha s)$ từ $\mathbb{S} \times [0, 1]$ tới mặt xuyến biến $(y, 1)$ và $(R_\alpha(y), 0)$ thành cùng một điểm $(0, y + \alpha)$. Vậy nó xác định trên không gian đã dán, và nó là một phép đồng phôi lên mặt xuyến. Nó biến $\psi_t$ thành $\varphi_t$ với $t$ nhỏ, và do đó với mọi $t$.
3. Cho $(a, b)$ là một điểm của mặt xuyến và $\varepsilon > 0$. Quỹ đạo của một điểm gặp đường tròn $x = 0$ theo một quỹ đạo thuận của $R_\alpha$, quỹ đạo này đến gần $(0, b - \alpha a)$ trong phạm vi $\varepsilon$ theo @thm:orb-irrational-rotation. Đi theo dòng trong thời gian $a$ di chuyển cả hai điểm bởi cùng một phép tịnh tiến, nên quỹ đạo đến gần $(a, b)$ trong phạm vi $\varepsilon$.
:::

::: solution exr:orb-count-periodic
1. Gói `iterate` cho $|\operatorname{Per}_n(T)| = 2^n$, như @sec:orb-periodic chứng minh.
2. Một chương trình với độ chính xác kép tìm được các số lần đổi dấu sau đây với $n = 1, \ldots, 14$:

| $n$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ | $14$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $2^n$ | $128$ | $256$ | $512$ | $1024$ | $2048$ | $4096$ | $8192$ | $16384$ |
| $N = 10^5$ | $128$ | $254$ | $502$ | $982$ | $1928$ | $3760$ | $7218$ | $13560$ |
| $N = 10^6$ | $128$ | $254$ | $508$ | $1006$ | $2004$ | $3982$ | $7874$ | $15468$ |

Với $n \le 6$ cả hai lưới đều cho $2^n$.

3. Theo @prop:orb-tent-logistic, các khúc của $L^n$ là ảnh qua $h$ của các khúc $[j/2^n, (j + 1)/2^n]$ của $T^n$. Gần giữa khoảng $h' \approx \pi/2$, và các khúc có độ rộng khoảng $1.6 \cdot 2^{-n}$. Gần hai đầu mút $h(x) \approx (\pi x/2)^2$ và $1 - h(1 - x) \approx (\pi x/2)^2$, nên các khúc hẹp hơn nhiều, và hai giao điểm nằm ở hai phía của một điểm gãy đến rất gần nhau. Hai giao điểm cuối cùng, ảnh của $1 - 1/(2^n - 1)$ và $1 - 1/(2^n + 1)$, cách nhau khoảng $\pi^2 \, 8^{-n}$. Với $n = 8$ chúng là $0.9999621$ và $0.9999626$, nằm giữa cùng hai điểm kề nhau của cả hai lưới, nên hai lần đổi dấu của chúng triệt tiêu nhau. Một lưới có thể bỏ sót hai điểm nằm gần nhau hơn bước lưới, và khoảng cách nhỏ nhất giữa hai điểm co lại như $8^{-n}$.
:::

::: solution exr:orb-lean
Ánh xạ biến $0$ thành $-1$ và $-1$ thành $0$, và `norm_num` tính $f^{[2]}(0)$ khi mục tiêu đã được mở ra thành `f^[2] 0 = 0`. Điểm $0$ không là điểm bất động, vì $f(0) = -1$. `Function.minimalPeriod_eq_prime` của Mathlib nói rằng nếu $p$ là một số nguyên tố và $x$ là một điểm tuần hoàn có chu kỳ $p$ mà không là điểm bất động, thì chu kỳ nhỏ nhất của $x$ là $p$. Tệp đã được kiểm tra với Mathlib.

```lean
import Mathlib

open Function

/-- The map x ↦ x² - 1 sends 0 to -1 and -1 back to 0. -/
theorem zero_isPeriodicPt_two :
    IsPeriodicPt (fun x : ℝ => x ^ 2 - 1) 2 0 := by
  show (fun x : ℝ => x ^ 2 - 1)^[2] 0 = 0
  norm_num

theorem zero_not_fixed : ¬ IsFixedPt (fun x : ℝ => x ^ 2 - 1) 0 := by
  unfold IsFixedPt
  norm_num

theorem zero_minimalPeriod :
    minimalPeriod (fun x : ℝ => x ^ 2 - 1) 0 = 2 :=
  minimalPeriod_eq_prime zero_isPeriodicPt_two zero_not_fixed
```
:::

::: solution exr:orb-neutral-cases
1. Với $0 < |x| < 1$ ta có $|x - x^3| = |x| (1 - x^2) < |x|$, và $x - x^3$ cùng dấu với $x$. Vậy $|x_n|$ giảm tới một giới hạn $c$ với $c = c(1 - c^2)$, tức là $c = 0$, và $0$ hút với $U = (-1, 1)$. Như trong @sec:orb-cobweb, $1/(x - x^3)^2 = 1/x^2 + 2 + O(x^2)$, nên $x_n \sim 1/\sqrt{2n}$. Với $x + x^3$, $|f(x)| = |x| (1 + x^2) > |x|$. Một quỹ đạo ở lại trong $(-r, r)$ sẽ tăng về môđun tới một điểm bất động khác $0$, và không có điểm nào như vậy, nên $0$ đẩy.
2. Với $f(x) = -x + x^3$, lần lặp thứ hai là $f^2(x) = x - 2x^3 + O(x^5)$, và lập luận của phần 1 chỉ ra rằng $0$ hút đối với $f^2$, do đó đối với $f$. Trực tiếp, $|f(x)| = |x| (1 - x^2) < |x|$. Với $-x - x^3$ ta được $f^2(x) = x + 2x^3 + O(x^5)$ và $|f(x)| > |x|$, nên $0$ đẩy.
3. Cho $p$ hút với $|f'(p)| > 1$. Thay $f$ bằng $f^2$, ánh xạ có cùng $U$ và có đạo hàm $f'(p)^2$ tại $p$, ta có thể giả sử $f'(p) > 1$. Ta cũng có thể thay $U$ bằng thành phần $I$ của nó chứa $p$, vì $f(I)$ liên thông, chứa $p$ và nằm trong $U$. Có một $r > 0$ với $f(x) > x$ với $p < x \le p + r$, và với $p + r \in I$. Nếu $f(z) > z$ với mọi $z \in I$ mà $z > p$, quỹ đạo của $p + r$ tăng và không dần tới $p$. Ngược lại, có một $z \in I$, $z > p + r$, với $f(z) \le z$, và $f(x) - x$ có một không điểm $q$ trong $(p + r, z]$. Điểm bất động $q \in I$ không dần tới $p$. Cả hai trường hợp đều không thể xảy ra. Nếu $p$ đẩy và $|f'(p)| < 1$, thì theo @thm:orb-attracting, quỹ đạo của mọi điểm gần $p$ ở lại gần $p$, điều này mâu thuẫn với định nghĩa.
:::

::: solution exr:orb-conjugacy-keeps
1. Nếu $f^{n_k}(x) \to q$, thì $g^{n_k}(h(x)) = h(f^{n_k}(x)) \to h(q)$. Vậy $h(\omega(x)) \subseteq \omega(h(x))$. Nghịch đảo $h^{-1}$ là một liên hợp từ $g$ tới $f$, và cùng lập luận đó cho $h^{-1}(\omega(h(x))) \subseteq \omega(x)$.
2. Cho $U$ là một lân cận của $p$ như trong @def:orb-attracting-point, và $V = h(U)$, một lân cận của $h(p)$. Khi đó $g(V) = h(f(U)) \subseteq V$, và $g^n(h(x)) = h(f^n(x)) \to h(p)$ với $x \in U$. Với $p$ đẩy, cho $y = h(x) \in V$ với $y \ne h(p)$. Khi đó $x \in U$, $x \ne p$, nên $f^n(x) \notin U$ với một $n$ nào đó, và $g^n(y) = h(f^n(x)) \notin h(U) = V$, vì $h$ là đơn ánh. Các chiều ngược lại suy ra từ $h^{-1}$.
3. Chứng minh bao hàm thức ở phần 1 chỉ dùng tính liên tục của $h$. Cho $X$ compact và $g^{n_k}(h(x)) \to r$. Một dãy con của $f^{n_k}(x)$ hội tụ tới một $q \in \omega(x)$ nào đó, và $h(q) = r$ theo tính liên tục.
:::

::: solution exr:orb-subgroup-rotation
1. Cho $a > 0$. Nếu $a \notin G$, có $g_1 > g_2$ trong $G \cap (a, 2a)$, và $g_1 - g_2 \in G \cap (0, a)$, điều này không thể xảy ra. Vậy $a \in G$. Với $g \in G$, phần tử $g - \lfloor g/a \rfloor a$ của $G$ nằm trong $[0, a)$, nên nó bằng $0$, và $G = a\mathbb{Z}$. Nếu $a = 0$, thì với mỗi $\varepsilon > 0$ có một $g \in G$ với $0 < g < \varepsilon$, và các bội của $g$ gặp mọi khoảng có độ dài $\varepsilon$.
2. Nếu $\mathbb{Z} + \alpha\mathbb{Z} = a\mathbb{Z}$, thì $1 = ka$ và $\alpha = ja$ với các số nguyên $j$ và $k$, và $\alpha = j/k$ là số hữu tỉ.
3. Theo phần 1 và phần 2, với mỗi $\varepsilon > 0$ có các số nguyên $n \ne 0$ và $m$ với $|n\alpha + m| < \varepsilon$. Thay $n$ bằng $-n$ nếu cần, $k = |n| \ge 1$ và $R_\alpha^k$ di chuyển mọi điểm một khoảng nhỏ hơn $\varepsilon$, và khác $0$. Phần cuối của chứng minh của @thm:orb-irrational-rotation chỉ ra rằng quỹ đạo thuận của $0$ gặp mọi cung có độ dài $\varepsilon$. Quỹ đạo thuận của $x$ là quỹ đạo thuận của $0$ dịch đi $x$, nên nó cũng trù mật.
:::

::: solution exr:orb-chebyshev
1. $C(\cos \theta) = 2\cos^2 \theta - 1 = \cos 2\theta$. Với $x \le \frac12$, $k(T(x)) = \cos 2\pi x$. Với $x \ge \frac12$, $k(T(x)) = \cos(2\pi - 2\pi x) = \cos 2\pi x$. Và $C(k(x)) = \cos 2\pi x$. Ánh xạ $k$ giảm từ $1$ xuống $-1$, nên nó là một phép đồng phôi từ $[0, 1]$ lên $[-1, 1]$.
2. $a(x) = (1 - x)/2$ thỏa mãn: $L(a(x)) = 4 \cdot \frac{1 - x}{2} \cdot \frac{1 + x}{2} = 1 - x^2$ và $a(C(x)) = (2 - 2x^2)/2 = 1 - x^2$. Khi đó $a \circ k$ là một liên hợp từ $T$ tới $L$, và $a(k(x)) = \frac12 (1 - \cos \pi x) = \sin^2(\pi x/2) = h(x)$.
3. $C^3(\cos \theta) = \cos 8\theta$, bằng $\cos \theta$ khi $8\theta = \pm \theta + 2\pi j$. Vậy các điểm chu kỳ $3$ là $\cos(2\pi j/7)$ với $j = 0, \ldots, 3$ và $\cos(2\pi j/9)$ với $j = 0, \ldots, 4$, tổng cộng tám điểm, với $j = 0$ chỉ đếm một lần. Các điểm bất động là $1$ và $\cos(2\pi/3) = -\frac12$. Hai chu trình $3$ điểm là $\{ \cos \frac{2\pi}{7}, \cos \frac{4\pi}{7}, \cos \frac{6\pi}{7} \}$ và $\{ \cos \frac{2\pi}{9}, \cos \frac{4\pi}{9}, \cos \frac{8\pi}{9} \}$.
:::

::: solution exr:orb-newton-doubling
1. Hàm $\cot(\pi\theta)$ giảm từ $+\infty$ xuống $-\infty$ trên $(0, 1)$, nên $h$ là một phép đồng phôi lên $\mathbb{R}$. Công thức góc nhân đôi $\cot 2\phi = (\cot^2 \phi - 1)/(2\cot \phi)$ cho $N(\cot \phi) = \cot 2\phi$, và $\cot$ có chu kỳ $\pi$.
2. Gửi $\theta = 0$ tới $\infty$. Khi đó $h$ là một phép đồng phôi từ đường tròn lên $\mathbb{R} \cup \{ \infty \}$, cũng là một đường tròn. Phương trình $N \circ h = h \circ D$ đúng tại $\theta = \frac12$, nơi cả hai vế đều bằng $\infty$ vì $h(\frac12) = 0$, và tại $\theta = 0$, nơi cả hai vế đều bằng $\infty$.
3. Các điểm tuần hoàn của $D$ trù mật, và $D$ có một quỹ đạo trù mật, theo @prop:orb-doubling-periodic và @sec:orb-circle. Một phép đồng phôi giữ cả hai tính chất. Chu trình $2$ điểm $\{ \frac13, \frac23 \}$ của $D$ cho chu trình $2$ điểm $\{ 1/\sqrt3, -1/\sqrt3 \}$ của $N$; thật vậy $N(1/\sqrt3) = \frac12 (1/\sqrt3 - \sqrt3) = -1/\sqrt3$.
4. Lập luận dựa trên hai bước: công thức góc nhân đôi cho côtang, và điểm ở vô cực, điểm làm cho $h$ thành một phép đồng phôi giữa hai đường tròn. So sánh thứ tự mà lập luận của bạn và lập luận của Devaney thực hiện các bước này.
:::

::: solution exr:orb-poincare-torus
1. Poincaré cắt mặt xuyến dọc theo một đường cong đóng mà các đường cong tích phân cắt ngang mà không tiếp xúc, theo cách nói của ông là một chu trình không tiếp xúc. Ảnh của một điểm của đường cong, nơi đường cong tích phân của nó gặp lại đường cong lần tiếp theo, là *conséquent* của nó.
2. Lấy ba điểm của mặt cắt theo thứ tự vòng. Các dải của mặt xuyến được quét bởi các đường cong tích phân của chúng cho tới lúc quay về không thể cắt nhau, vì hai nghiệm không gặp nhau. Vậy các điểm quay về đến theo cùng thứ tự vòng, và ánh xạ quay về là một phép đồng phôi của đường tròn có bậc $1$.
3. Với $R_\alpha$, độ quay trung bình mỗi lần quay về là $\alpha$, modulo $1$. Poincaré tìm được các đường cong tích phân đóng khi số này hữu tỉ và không có đường nào khi nó vô tỉ. Điều này khớp với @thm:orb-irrational-rotation: với $\alpha$ hữu tỉ, mọi quỹ đạo của ánh xạ quay về đều tuần hoàn, và với $\alpha$ vô tỉ thì không có quỹ đạo nào tuần hoàn. Chương 6 định nghĩa số này cho mọi phép đồng phôi đường tròn.
:::
