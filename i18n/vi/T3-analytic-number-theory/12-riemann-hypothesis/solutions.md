---
title: "Lời giải"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/solutions.md
source_hash: "484eeef0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anrh-opening
1. Các điểm $0.6 - 100i$, $0.4 - 100i$ và $0.4 + 100i$ cũng sẽ là không điểm.
2. Một không điểm nằm ngoài đường tới hạn sẽ kéo theo một không điểm thứ hai ở cùng độ cao, và khi đó sẽ thiếu hai không điểm. Vậy không điểm còn thiếu nằm trên đường tới hạn, và nó là không điểm đơn. Hàm $Z$ đổi dấu ở đó. Giữa hai điểm liền nhau mà tại đó $Z$ có cùng dấu, số các không điểm là chẵn. Vậy chương trình đã để lại một khoảng trống, chẳng hạn ở một đầu của miền tìm kiếm.
:::

::: answer chk:anrh-equivalents
1. Tích phân không vượt quá $C \int_1^\infty x^{-\sigma - 1/2} \, dx = \frac{C}{\sigma - \frac12}$. Nếu $\frac12 + i\gamma$ là một không điểm cấp $m$, thì vế trái sẽ tăng như $(\sigma - \frac12)^{-m}$ với $s = \sigma + i\gamma$ và $\sigma \to \frac12$. Vậy $m = 1$.
2. Cận trong Bước 1 chỉ cho $\frac{1}{\zeta(s)} = O_\delta(|t|^A)$ với một $A$ cố định nào đó. Khi đó cạnh thẳng đứng mới sẽ là $O(x^{1/2 + \varepsilon + A})$.
3. $\sigma(12) = 1 + 2 + 3 + 4 + 6 + 12 = 28$. Vế phải của @eq:anrh-robin là $19.45$, nên bất đẳng thức sai, nhưng $12$ không lớn hơn 5040. Vế phải của @eq:anrh-lagarias là $28.32$ với $H_{12} = 3.1032$, nên bất đẳng thức này đúng.
:::

::: answer chk:anrh-hardy
1. Tích phân này là $22.615 + 8.924 = 31.539$. Tích phân của $Z$ là $22.615 - 8.924 = 13.691$. Nếu $Z$ chỉ có một dấu, thì hai số này có cùng giá trị tuyệt đối.
2. Trong Bước 5. Với một hàm thực chỉ có một dấu, ta có $\int |Z| = \big| \int Z \big|$, và một lần đổi dấu của một hàm thực liên tục cho một không điểm. Cả hai điều này đều sai với hàm phức.
3. $F'(t) = \frac12 \log \frac{t}{2\pi} - \log n$ bằng $0$ tại $t = 2\pi n^2$. Vậy đó là các $n$ với $T \le 2\pi n^2 \le 2T$.
:::

::: answer chk:anrh-density
1. $2\pi (0.8 - 0.5) = 1.885$.
2. Khi đó $P = 1$ và $f = \zeta - 1$. Số hạng thứ nhất trong @eq:anrh-density-balance là $T \log^4 T$, và ta không giảm được lũy thừa nào của $T$.
3. $3(3 + 5\sigma) = 15(2 - \sigma)$ cho $30\sigma = 21$, nên $\sigma = \frac{7}{10}$.
:::

::: answer chk:anrh-short
1. Trong Bước 2, để có cận trên $1 - \eta$ của tích phân. Ở gần $\sigma = 1$, ước lượng mật độ cho phép có $\log^6 T$ không điểm. Một không điểm với $\beta_\rho$ đủ gần 1 đóng góp $x^{\beta_\rho - 1} \approx 1$, và số này không tiến tới $0$.
2. Từ $1 - \frac1A$, ta được $\theta > \frac{7}{12}$ và $\theta > \frac{17}{30}$.
3. Mọi $\theta > 1 - \frac{0.1}{6.4} = \frac{63}{64} = 0.984375$.
:::

::: answer chk:anrh-lindelof
1. Tính lồi cho $\mu_\zeta(\frac34) \le \frac{1}{12}$. Vậy $\mu_\zeta(\frac14) = \frac14 + \mu_\zeta(\frac34) \le \frac13$.
2. Bổ đề cần $\sigma \ge \frac12 + 2\delta$, và các hằng số của nó phụ thuộc vào $\delta > 0$. Tại $\sigma = \frac12$, hàm $\log \zeta$ có các điểm kỳ dị. Tính liên tục của $\mu_\zeta$ lấp chỗ trống này.
:::

::: answer chk:anrh-turing
1. $N(g_n) = 1 + n$.
2. $N(1000)$ là 648 hoặc 649. Trong trường hợp thứ hai, còn thiếu một không điểm. Nó nằm trên đường tới hạn và là không điểm đơn, vì các không điểm nằm ngoài đường tới hạn đi thành từng cặp có cùng độ cao. Vậy ta chưa chứng minh được rằng danh sách là đầy đủ.
3. Số $2 + \frac15 \log x_m$ được chia cho $x_m - x_0$, và nó tăng chậm hơn độ dài này.
:::

::: answer chk:anrh-consequences
1. Nếu phi thặng dư nhỏ nhất là $n = ab$ với $1 < a, b < n$, thì $a$ và $b$ sẽ là các thặng dư, và $n$ cũng vậy.
2. Trong Bước 2. Với $\chi_0$, hàm $\frac{L'}{L}$ có một cực điểm tại $1$, và cực điểm này cho số hạng chính $y$. Khi đó hai vế của phép so sánh phù hợp với nhau.
3. Không có phần nào, ngay cả dưới giả thuyết Riemann. Định lý nói về $F(\alpha, T)$ với $|\alpha| < 1$, còn mật độ cần mọi $\alpha$.
:::

::: answer chk:anrh-computing
1. Cận $U = 650.0475$ không loại trừ $N(1000) = 650$.
2. Ở phía trên cặp này, danh sách có $K \le N(T) - 2$ phần tử. Cận thỏa mãn $U \ge N(T) \ge K + 2$ với mọi cách chọn các điểm $x_j$. Vậy bước 3 của @alg:anrh-turing không bao giờ trả về “đầy đủ”, và ta phải tìm với một bước nhỏ hơn.
:::

## Bài tập

::: solution exr:anrh-four-points
Viết $\rho = \beta + i\gamma$. Không có không điểm thực nào trong dải theo @eq:anzf-negative, nên $\gamma \neq 0$. Độ cao của $\rho$ và của $1 - \bar\rho = 1 - \beta + i\gamma$ là $\gamma$, còn độ cao của $\bar\rho$ và của $1 - \rho$ là $-\gamma$. Hai số có cùng độ cao trùng nhau khi và chỉ khi $\beta = \frac12$. Vậy có hai số khi $\beta = \frac12$, và bốn số trong trường hợp còn lại.
:::

::: solution exr:anrh-modulus
Với $\rho = \beta + i\gamma$, ta có $|\rho|^2 - |1 - \rho|^2 = \beta^2 - (1 - \beta)^2 = 2\beta - 1$. Số này bằng $0$ khi và chỉ khi $\beta = \frac12$.
:::

::: solution exr:anrh-robin-values
Với $5040$, ví dụ cho $19\,344 > 19\,237.1$. Với $10\,080 = 2^5 \cdot 3^2 \cdot 5 \cdot 7$, ta có $\sigma = 63 \cdot 13 \cdot 6 \cdot 8 = 39\,312$, và vế phải là $39\,877.5$. Vậy bất đẳng thức đúng với $10\,080$. Nó sai với $5040$, nhưng tiêu chuẩn của Robin chỉ nói về $n > 5040$. Không số nào trong hai số này bác bỏ giả thuyết.
:::

::: solution exr:anrh-sign-change
Giữa $a$ và $b$, hàm $Z$ có hữu hạn không điểm. Nếu $Z$ không đổi dấu tại không điểm nào trong số đó, thì $Z(a) Z(b) > 0$. Vậy $Z$ đổi dấu tại một $t$ nào đó. Ở gần $t$ này, ta có $Z(u) = (u - t)^m g(u)$ với $g(t) \neq 0$, và $m$ lẻ. Vì $Z(u) = e^{i\vartheta(u)} \zeta(\frac12 + iu)$ và $\vartheta$ giải tích, $m$ là cấp của không điểm $\frac12 + it$ của $\zeta$. Các không điểm cấp chẵn không cho lần đổi dấu nào. Người ta chưa biết một không điểm nào như vậy.
:::

::: solution exr:anrh-lcm
Theo @exr:cheb-lcm, phần 4 nói rằng $\psi(n) = n + O(\sqrt n \log^2 n)$ với các số nguyên $n \ge 2$. Đây là phần 2 với $x = n$. Theo chiều ngược lại, cho $x \ge 2$ và $n = \lfloor x \rfloor$. Khi đó $\psi(x) = \psi(n)$ và $|x - n| < 1$. Vậy $\psi(x) = x + O(1) + O(\sqrt x \log^2 x)$. Cùng lập luận này dùng được với $O_\varepsilon(n^{1/2 + \varepsilon})$.
:::

::: solution exr:anrh-liouville
Cả hai vế của $\lambda(n) = \sum_{d^2 \mid n} \mu(\frac{n}{d^2})$ đều có tính nhân. Với $n = p^k$, tổng là $\sum_{2j \le k} \mu(p^{k - 2j})$, và tổng này là $1$ khi $k$ chẵn và $-1$ khi $k$ lẻ. Phép lấy tổng theo $n \le x$ cho công thức thứ nhất. Để có công thức thứ hai, ta thay nó vào:
$$ \sum_{d \le \sqrt x} \mu(d) L\Big( \frac{x}{d^2} \Big) = \sum_{d, e} \mu(d) M\Big( \frac{x}{d^2 e^2} \Big) = \sum_{m \le \sqrt x} M\Big( \frac{x}{m^2} \Big) \sum_{d \mid m} \mu(d) = M(x) . $$
Nếu một trong hai hàm là $O_\varepsilon(x^{1/2 + \varepsilon})$, thì hàm kia không vượt quá một hằng số nhân với $\sum_{d \ge 1} \big( \frac{x}{d^2} \big)^{1/2 + \varepsilon} = \zeta(1 + 2\varepsilon) \, x^{1/2 + \varepsilon}$. Bây giờ ta dùng @thm:anrh-mobius.
:::

::: solution exr:anrh-hardy-interval
Đặt $H = T^a \le T$. Trong Bước 1, số hạng chính bây giờ là $H$, và các sai số không thay đổi: $\int_T^{T+H} |Z| \, dt \ge H - O(T^{1/2})$. Các cận trong Bước 3 và Bước 4 đúng với mọi khoảng con của $[T, 2T]$, nên $\int_T^{T+H} Z \, dt = O(T^{7/8})$. Nếu $Z$ không đổi dấu, thì $T^a = O(T^{7/8})$. Điều này sai với $a > \frac78$ và $T$ lớn. Vậy mọi $a$ với $\frac78 < a < 1$ đều dùng được. Khoảng $[T, 2T]$ chứa ít nhất $\frac12 T^{1 - a}$ khoảng như vậy, đôi một không có điểm chung. Vậy $N_0(T) \ge c_a T^{1 - a}$ với một $c_a > 0$ nào đó, tức là gần bằng $T^{1/8}$.
:::

::: solution exr:anrh-few-zeros
Lấy $f = \zeta$, $a = \frac12 + \frac\delta2$, $b = 3$ và $T_1 = 2$. Chọn $T_2$ là một số trong $[T, T + 1]$ không phải là độ cao của một không điểm. Mỗi không điểm mà ta đếm đóng góp ít nhất $2\pi \cdot \frac\delta2$ vào vế trái của @eq:anrh-littlewood. Ở vế phải, lôgarit là một hàm lõm, nên bất đẳng thức Jensen và @thm:anzf-mean-square cho
$$ \int_2^{T_2} \log |\zeta(a + it)| \, dt \le \frac{T_2 - 2}{2} \log\Big( \frac{1}{T_2 - 2} \int_2^{T_2} |\zeta(a + it)|^2 \, dt \Big) = O_\delta(T) . $$
Trên $\sigma = 3$, ta có $\big| \log |\zeta| \big| \le \log \zeta(3)$, và điều này cho $O(T)$. Chứng minh của @prop:anxf-s-bound cho thấy $\arg \zeta(\sigma + iT_2) = O(\log T)$ với $\frac12 \le \sigma \le 3$. Vậy vế phải là $O_\delta(T)$, và $N(\frac12 + \delta, T) = O_\delta(T)$. Vì $N(T)$ xấp xỉ $\frac{T}{2\pi} \log T$, hầu hết các không điểm nằm ở bên trái $\frac12 + \delta$.
:::

::: solution exr:anrh-density-exponent
Chọn $a$ với $1 - \theta < a < \frac1A \le \frac12$, và $T = x^a$. Bước 1 trong chứng minh của @thm:anrh-hoheisel không thay đổi. Trong Bước 2, các không điểm với $\beta_\rho \le \frac12$ đóng góp $O(x^{a - 1/2} \log x) = o(1)$. Số $N(\frac12, T) x^{-1/2}$ có cùng cận này. Trong tích phân, ta có
$$ N(u, T) \, x^{u - 1} = O\big( x^{-(1 - Aa)(1 - u)} \log^B T \big) , \qquad 1 - Aa > 0 . $$
Vậy số hạng thứ hai là $O_a\big( x^{-(1 - Aa)\eta} \log^B T \big)$. Trong miền của Vinogradov và Korobov, $\eta \log x$ ít nhất là $c'' (\log T)^{1/3} (\log\log T)^{-1/3}$, nên $x^{-(1 - Aa)\eta}$ nhỏ hơn mọi lũy thừa của $\frac{1}{\log T}$. Bước 4 không thay đổi. Với $A = \frac{12}{5}$, ta được mọi $\theta > \frac{7}{12}$.
:::

::: solution exr:anrh-lindelof-density
*Bước 1: một hàm lồi.* Cho $F$ chỉnh hình với $\frac12 \le \sigma \le 2$, và $F(s) = O(\frac{1}{1 + t^2})$. Lý thuyết biến đổi Fourier cho $F(\sigma + it) = \int g(u) e^{(\sigma + it)u} \, du$ với cùng một hàm $g$ cho mọi $\sigma$. Vậy $I(\sigma) = \int |F(\sigma + it)|^2 \, dt = 2\pi \int |g(u)|^2 e^{2\sigma u} \, du$, và $\log I(\sigma)$ lồi theo bất đẳng thức Hölder.

*Bước 2: hai trung bình bình phương.* Lấy
$$ F(s) = f(s) \, \frac{s - 1}{s + 1} \, \exp\Big( \Big( \frac{s - \frac32 iT}{T} \Big)^2 \Big) , \qquad f = \zeta P - 1 , \quad X = T . $$
Phân thức khử cực điểm của $\zeta$. Thừa số cuối cùng không nhỏ hơn một hằng số dương khi $T - 1 \le t \le 2T + 1$, và nó giảm nhanh với $|t| \ge 4T$. Trên $\sigma = \frac12$, giả thuyết Lindelöf cho $\zeta = O_\varepsilon((1 + |t|)^\varepsilon)$, và tích phân bình phương môđun của $P$ trên một khoảng có độ dài $V \ge T$ là $O(V \log T)$ theo @thm:anls-mean-value. Vậy $I(\frac12) = O_\varepsilon(T^{1 + 2\varepsilon})$. Trên $\sigma_2 = 1 + \frac{1}{\log T}$, ta có $f = \sum_{n > T} c_n n^{-s}$ với $|c_n| \le \tau(n)$. Định lý giá trị trung bình cho
$$ I(\sigma_2) = O\Big( \sum_{n > T} \frac{\tau(n)^2}{n^{2\sigma_2}} (T + n) \Big) = O\big( \zeta(1 + \tfrac{2}{\log T})^4 \big) = O(\log^4 T) . $$

*Bước 3: giữa hai đường thẳng.* Với $\frac12 \le \sigma_0 \le 1$, tính lồi cho $I(\sigma_0) \le I(\frac12)^\lambda I(\sigma_2)^{1 - \lambda}$ với $\lambda = \frac{\sigma_2 - \sigma_0}{\sigma_2 - \frac12} \le 2(1 - \sigma_0) + \frac{2}{\log T}$. Vậy $\int_{T-1}^{2T+1} |f(\sigma_0 + it)|^2 \, dt = O_\varepsilon(T^{2(1 - \sigma_0) + 3\varepsilon})$.

*Bước 4: các không điểm.* Với $\sigma \ge \frac12 + \frac{1}{\log T}$, đặt $\sigma_0 = \sigma - \frac{1}{\log T}$. Các Bước 2, 4 và 5 trong chứng minh của @thm:anrh-density dùng được với $X = T$. Ở đó đường thẳng $\sigma = 3$ đóng góp $O(T^{-3} \log^2 T)$. Vậy mỗi khối có $O_\varepsilon(T^{2(1 - \sigma) + 4\varepsilon})$ không điểm. Với $\sigma$ nhỏ hơn, cận $O(T \log T)$ cho mọi không điểm là đủ. Đây là giả thuyết mật độ với mọi $\sigma$. Ingham làm tương tự với $\mu_\zeta(\frac12) \le c$ và tìm được $A = 2 + 4c$ [@ingham1937].
:::

::: solution exr:anrh-least-prime
Đặt $x = C \varphi(q)^2 \log^4 q$ với $C \ge 10$. Vì $\varphi(q)^2 \ge \frac q2$ và $\log^4 2 > 0.23$, ta có $x \ge q$. Các lũy thừa nguyên tố $p^k \le x$ với $k \ge 2$ đóng góp $O(\sqrt x)$ vào $\psi(x; q, a)$. Vậy ta có
$$ \sum_{p \le x, \ p \equiv a \, (q)} \log p = C \varphi(q) \log^4 q + O\big( \sqrt C \, \varphi(q) \log^2 q \, \log^2 x \big) . $$
Ở đây $\log x = O\big( (1 + \log C) \log q \big)$. Vậy thương của sai số và số hạng chính là $O\big( (1 + \log C)^2 / \sqrt C \big)$. Với một hằng số tuyệt đối $C$ lớn, thương này nhỏ hơn 1, và tổng dương.
:::

::: solution exr:anrh-moments
Cho $0 < \eta \le \min(\sigma - \frac12, \frac12)$ với $\sigma - \eta \neq 1$, và cho $1 \le t \le T$. Theo phép nghịch đảo Mellin, $e^{-u} = \frac{1}{2\pi i} \int \Gamma(w) u^{-w} \, dw$ trên $\operatorname{Re} w = 2$. Vậy ta có
$$ D(s) = \sum_{n = 1}^\infty \frac{d_k(n)}{n^s} \, e^{-n/N} = \frac{1}{2\pi i} \int_{2 - i\infty}^{2 + i\infty} \Gamma(w) \, \zeta(s + w)^k N^w \, dw . $$
Ta dời đường lấy tích phân tới $\operatorname{Re} w = -\eta$, ở đó $\operatorname{Re}(s + w) \ge \frac12$. Cực điểm tại $w = 0$ cho $\zeta(s)^k$. Cực điểm của $\zeta^k$ tại $w = 1 - s$ cho $O(N e^{-t})$, vì $\Gamma$ giảm như $e^{-\pi |\operatorname{Im} w|/2}$, sai khác một thừa số lũy thừa. Trên đường mới, $\zeta(s + w) = O_\varepsilon((t + |w| + 1)^\varepsilon)$ theo giả thuyết Lindelöf và @prop:anrh-growth-exponent. Vậy $\zeta(s)^k = D(s) + E(s)$ với $E(s) = O_\varepsilon(N^{-\eta} T^\varepsilon + N e^{-t})$.

Với $N = T^{1/4}$, ta được $\int_1^T |E|^2 \, dt = O(T^{1 - \eta/2 + 2\varepsilon} + T^{1/2}) = o(T)$. Bây giờ @thm:anls-mean-value cho
$$ \int_1^T |D(\sigma + it)|^2 \, dt = \sum_{n = 1}^\infty \frac{d_k(n)^2}{n^{2\sigma}} \, e^{-2n/N} (T + O(n)) . $$
Vì $d_k(n) = O_\varepsilon(n^\varepsilon)$, các số hạng với $O(n)$ có tổng là $O(N^{1 + \varepsilon}) = o(T)$. Phần còn lại là $T \big( \sum d_k(n)^2 n^{-2\sigma} + o(1) \big)$, vì chuỗi hội tụ với $2\sigma > 1$. Bất đẳng thức Cauchy-Schwarz cho $D \bar E$ kết thúc chứng minh.
:::

::: solution exr:anrh-hardy-theta
1. Đặt $\Lambda(s) = \pi^{-s/2} \Gamma(\frac s2) \zeta(s)$, nên $H(t) = \Lambda(\frac12 + it)$. Hàm này thực và chẵn. Ta dùng công thức $e^{-u} = \frac{1}{2\pi i} \int \Gamma(w) u^{-w} \, dw$ với $u = \pi n^2 z$ và $w = \frac s2$. Tổng theo $n$ là
$$ \omega(z) = \frac{1}{4\pi i} \int_{2 - i\infty}^{2 + i\infty} \Lambda(s) \, z^{-s/2} \, ds \qquad (z > 0) . $$
Ta dời đường lấy tích phân tới $\sigma = \frac12$. Cực điểm tại $1$ có thặng dư 1 và cho $\frac12 z^{-1/2}$. Vì $H(t)$ giảm như $e^{-\pi |t|/4}$, sai khác một thừa số là lũy thừa của $t$, cả hai vế đều chỉnh hình với $\operatorname{Re} z > 0$. Với $z = e^{2i\alpha}$, ta có $z^{-1/4 - it/2} = e^{-i\alpha/2} e^{\alpha t}$, và
$$ \omega(e^{2i\alpha}) = \tfrac12 e^{-i\alpha} + \frac{e^{-i\alpha/2}}{4\pi} \int_{-\infty}^\infty H(t) \, e^{\alpha t} \, dt . $$
Tích phân cuối cùng là $2 \int_0^\infty H(t) \cosh(\alpha t) \, dt$. Ta nhân với $2\pi e^{i\alpha/2}$, và dùng $\pi e^{-i\alpha/2} = 2\pi \cos\frac\alpha2 - \pi e^{i\alpha/2}$.

2. Đặt $\theta = 1 + 2\omega$. Vì $e^{-\pi i n^2} = (-1)^n$, ta có $\omega(i + \delta) = 2\omega(4\delta) - \omega(\delta)$. Vậy $\frac12 + \omega(i + \delta) = \theta(4\delta) - \frac12 \theta(\delta)$. Vì $\theta(\delta) = \delta^{-1/2} \theta(\frac1\delta)$, số này là $\frac12 \delta^{-1/2} \big( \theta(\frac{1}{4\delta}) - \theta(\frac1\delta) \big)$, đúng như ta muốn. Với $\alpha = \frac\pi4 - \kappa$, ta có $e^{2i\alpha} = i e^{-2i\kappa} = i + \delta$ với $\delta = 2\kappa + O(\kappa^2)$. Vậy $\operatorname{Re} \frac1\delta \to \infty$ như $\frac{1}{2\kappa}$, và $\omega(\frac{1}{4\delta})$ nhỏ theo hàm mũ. Hàm này và mọi đạo hàm của nó theo $\alpha$ tiến tới $0$ khi $\alpha \to \frac\pi4$.

3. Ta lấy đạo hàm hai vế của đẳng thức trong phần 1 đúng $2n$ lần theo $\alpha$, và cho $\alpha \to \frac\pi4$. Nếu $H$ chỉ có một dấu với $t \ge T_0$, thì định lý hội tụ đơn điệu cho phép lấy giới hạn dưới dấu tích phân:
$$ \int_0^\infty H(t) \, t^{2n} \cosh\frac{\pi t}{4} \, dt = (-1)^{n + 1} \, 2\pi \, 4^{-n} \cos\frac\pi8 \qquad (n = 0, 1, 2, \dots) . $$
Giả sử $H \ge 0$ với $t \ge T_0$, và lấy $n$ chẵn. Vế phải âm, nên ta có
$$ \int_{T_0}^\infty H(t) \, t^{2n} \cosh\frac{\pi t}{4} \, dt \le \int_0^{T_0} |H(t)| \, t^{2n} \cosh\frac{\pi t}{4} \, dt \le K \, T_0^{2n} $$
với $K$ không phụ thuộc vào $n$. Nhưng vế trái ít nhất là $m \, (2T_0)^{2n}$, trong đó $m > 0$ là tích phân của $H(t) \cosh\frac{\pi t}{4}$ trên $[2T_0, 2T_0 + 1]$. Điều này sai với $n$ lớn. Nếu $H \le 0$ với $t \ge T_0$, ta lấy $n$ lẻ. Vậy $H$ đổi dấu vô hạn lần, và $Z$ cũng vậy.
:::

::: solution exr:anrh-log-zeta-sharp
Cho $0 < \varepsilon \le 1 - \sigma$. Ta dùng Bước 2 trong chứng minh của @lem:anrh-log-zeta với một $\delta < \frac\varepsilon4$ cũng nhỏ hơn $\frac12(\sigma - \frac12)$. Khi $\sigma_1 \to \infty$, số $\lambda$ tiến tới $2(1 + \delta - \sigma) = 2 - 2\sigma + 2\delta$. Vậy có một $\sigma_1$ cố định với $\lambda \le 2 - 2\sigma + \varepsilon$. Khi đó $M_2 \le M_1^{1 - \lambda} M_3^\lambda$ với một hằng số $M_1$ và $M_3 = O_\delta(\log t)$ cho khẳng định với $t$ lớn. Với $t$ trong một miền bị chặn, hàm bị chặn.
:::

::: solution exr:anrh-argument
Đặt $L = \log t$, nên $y = \sqrt L$ và $\log y = \frac12 \log\log t$. Chỉ cần xét các $t$ lớn không phải là độ cao của một không điểm. Dưới giả thuyết, ta có
$$ f(\sigma) = \sum_\rho \frac{\sigma - \frac12}{(\sigma - \frac12)^2 + (t - \gamma_\rho)^2} . $$

*Phần 1.* Với $u > 0$, tích phân $\frac{1}{2\pi i} \int u^w w^{-2} \, dw$ trên $\operatorname{Re} w = 2$ là $\max(\log u, 0)$. Vậy tích phân trong bài tập cho $\sum_n \Lambda(n) k(n) n^{-s}$ với $k(n) = 1$ khi $n \le y$, $k(n) = \frac{\log(y^2/n)}{\log y}$ khi $y \le n \le y^2$ và $k(n) = 0$ khi $n > y^2$. Ta dời đường lấy tích phân tới $\operatorname{Re}(s + w) = -\frac12$, trong đó $\frac12 < \sigma \le 2$. Tại $w = 0$, thặng dư là $-\frac{\zeta'}{\zeta}(s)$. Cực điểm của $\zeta$ cho $O(\frac{y}{t^2})$. Trên đường mới, $|y^w| \le \frac1y$ và $\frac{\zeta'}{\zeta}(s + w) = O(\log(t + |w|))$, nên tích phân là $O(\frac Ly)$. Do đó ta có
$$ -\frac{\zeta'}{\zeta}(s) = \sum_{n \le y^2} \frac{\Lambda(n) k(n)}{n^s} + \sum_\rho \frac{y^{2(\rho - s)} - y^{\rho - s}}{(\rho - s)^2 \log y} + O(\sqrt L) . $$

*Phần 2.* Mỗi số hạng của tổng theo $\rho$ có môđun không vượt quá $\frac{2 y^{1/2 - \sigma}}{\log y} \cdot \frac{1}{|\rho - s|^2}$. Vậy tổng không vượt quá $\frac{2 y^{1/2 - \sigma}}{(\sigma - \frac12) \log y} f(\sigma)$. Tại $\sigma_1$, cận này là $e^{-2} f(\sigma_1)$. Tổng theo $n$ là $O\big( \sum_{n \le y^2} \Lambda(n) n^{-1/2} \big) = O(y)$. Với $s_1 = \sigma_1 + it$, ta có $\big| \frac{\zeta'}{\zeta}(s_1) \big| \le e^{-2} f(\sigma_1) + O(\sqrt L)$. Phần thực của @eq:anzf-log-derivative và công thức Stirling cho
$$ f(\sigma_1) = \tfrac12 L + \operatorname{Re} \frac{\zeta'}{\zeta}(s_1) + O(1) \le \tfrac12 L + e^{-2} f(\sigma_1) + O(\sqrt L) . $$
Vậy $f(\sigma_1) = O(L)$. Thương $\frac{f(\sigma)}{\sigma - 1/2}$ giảm theo $\sigma$. Do đó với $\sigma_1 \le \sigma \le 2$, tổng theo $\rho$ không vượt quá $y^{1/2 - \sigma} f(\sigma_1) = O(y^{1/2 - \sigma} L)$.

*Phần 3.* Ta có $\pi S(t) = -\int_{1/2}^\infty \operatorname{Im} \frac{\zeta'}{\zeta}(\sigma + it) \, d\sigma$, và phần $\sigma \ge 2$ là $O(1)$. Với $\sigma_1 \le \sigma \le 2$, ba số hạng cho
$$ O\Big( \sum_{n \le y^2} \frac{\Lambda(n)}{\sqrt n \, \log n} \Big) + O\Big( \frac{L}{\log y} \Big) + O(\sqrt L) = O\Big( \frac{L}{\log L} \Big) . $$
Đặt $a = \sigma_1 - \frac12 = \frac{2}{\log y}$. Với $\frac12 < \sigma \le \sigma_1$, đặt $v = \sigma - \frac12$, và so sánh với $s_1$. Theo @eq:anzf-log-derivative, ta có
$$ \operatorname{Im} \frac{\zeta'}{\zeta}(s) = \operatorname{Im} \frac{\zeta'}{\zeta}(s_1) - \sum_\rho \frac{(t - \gamma_\rho)(a^2 - v^2)}{(v^2 + (t - \gamma_\rho)^2)(a^2 + (t - \gamma_\rho)^2)} + O(1) . $$
Số hạng thứ nhất là $O(L)$, và tích phân của nó trên một khoảng có độ dài $a$ là $O(\frac{L}{\log L})$. Với một không điểm, $\int_0^\infty \frac{|t - \gamma|}{v^2 + (t - \gamma)^2} \, dv = \frac\pi2$. Vậy tổng đóng góp không quá $\frac\pi2 \sum_\rho \frac{a^2}{a^2 + (t - \gamma_\rho)^2} = \frac\pi2 \, a \, f(\sigma_1) = O(\frac{L}{\log L})$.
:::

::: solution exr:anrh-montgomery
1. Ta có $\int_0^\infty e^{-2v} (e^{iuv} + e^{-iuv}) \, dv = \frac{1}{2 - iu} + \frac{1}{2 + iu} = \frac{4}{4 + u^2}$. Với $u = \gamma - \gamma'$, tổng kép là
$$ \int_{-\infty}^\infty e^{-2|v|} \, \Big| \sum_{0 < \gamma \le T} T^{i\alpha\gamma} e^{i\gamma v} \Big|^2 \, dv \ge 0 . $$
Phép đổi chỗ $\gamma$ và $\gamma'$ thay $\alpha$ bằng $-\alpha$ và không làm thay đổi tổng.

2. Đây là một bài đọc. Dàn ý như sau. Ở gần $\alpha = 0$, hàm $F(\alpha, T)$ có một đỉnh nhọn với tích phân bằng 1. Giới hạn với $\alpha \neq 0$ cố định không cho thấy đỉnh này. Ta nhân $F$ với $\frac1\lambda \max\big( 0, 1 - \frac{|\alpha|}{\lambda} \big)$, trong đó $0 < \lambda < 1$, và lấy tích phân. Đỉnh nhọn cho $\frac1\lambda$, và $|\alpha|$ cho $\frac\lambda3$. Ở vế kia là một tổng theo các cặp không điểm với trọng số $\big( \frac{\sin x}{x} \big)^2 \frac{4}{4 + (\gamma - \gamma')^2} \ge 0$, trong đó $x = \frac{\lambda}{2} (\gamma - \gamma') \log T$. Các cặp với $\gamma = \gamma'$ cho $\sum_\rho m_\rho$, trong đó $m_\rho$ là cấp của $\rho$ và mỗi không điểm được đếm kể cả cấp. Vậy $\sum_\rho m_\rho \le \big( \frac1\lambda + \frac\lambda3 + o(1) \big) N(T)$. Khi $\lambda \to 1$, cận này là $\frac43 N(T)$. Vì $2 - m_\rho \le 0$ khi $m_\rho \ge 2$, số các không điểm đơn ít nhất là $\sum_\rho (2 - m_\rho) \ge \big( \frac23 - o(1) \big) N(T)$.
:::

::: solution exr:anrh-compute
| $T$ | Số lần đổi dấu tới $T$ | $x_m$ | $U$ |
| --- | --- | --- | --- |
| 200 | 79 | 210 | 79.8075 |
| 300 | 138 | 315 | 138.6915 |
| 1000 | 649 | 1010 | 649.8188 |

Trong mỗi hàng, ta có $U < K + 1$, nên danh sách là đầy đủ. Với $T = 1000$, điểm $x_m = 1005$ cho 650.0475 và ở quá gần. Gói `examples/T3/critical` chứa các chương trình này. Các điểm $x_j$ khác nằm giữa những không điểm liền nhau ở trên $T$.
:::

::: solution exr:anrh-lean
Trong Mathlib, khẳng định có hai ngoại lệ: các không điểm tầm thường $s = -2(n + 1)$ và điểm $s = 1$. Các không điểm tầm thường có phần thực âm, còn điểm kia có phần thực 1. Vậy không ngoại lệ nào nằm trong dải mở.

```lean
import Mathlib

theorem re_eq_half (h : RiemannHypothesis) {s : ℂ} (hs : riemannZeta s = 0)
    (h0 : 0 < s.re) (h1 : s.re < 1) : s.re = 1 / 2 := by
  refine h s hs ?_ ?_
  · rintro ⟨n, rfl⟩
    norm_num at h0
    have := n.cast_nonneg (α := ℝ)
    linarith
  · rintro rfl
    simp at h1
```
:::
