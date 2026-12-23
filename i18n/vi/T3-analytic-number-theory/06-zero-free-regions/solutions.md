---
title: "Lời giải"
source: content/T3-analytic-number-theory/06-zero-free-regions/solutions.md
source_hash: "070bac8f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anzr-opening
1. Ta có $10^{12 (\beta - 1)} = 10^{-1}$, nên $\beta = 1 - \frac{1}{12} = 0.9166\ldots$
2. Mọi sóng có độ lớn không vượt quá $x^{\beta - 1} \le x^{-0.01}$. Vậy sai số tương đối là $x^{-0.01}$, không kể các lũy thừa của $\log x$, và với $x$ lớn điều này tốt hơn nhiều so với @eq:anzr-error-shape.
3. Không. Không điểm này cho $\frac12 \le 1 - \frac{c}{\log 14.1347}$, nên $c \le \frac12 \log 14.1347 = 1.324\ldots$
:::

::: answer chk:anzr-lemmas
1. Với $A = R = 1$ và $r = \frac13$, cận là $\frac{2/3}{2/3} = 1$. Hàm $\frac{2z}{1 + z}$ có giá trị $-1$ tại $-\frac13$, nên cận $1$ được đạt tới.
2. Trên đường tròn bán kính $R$, ta cần $|s - \rho| \ge |s_0 - \rho|$. Điều này suy ra từ $|s - \rho| \ge \frac R2 \ge |s_0 - \rho|$. Một không điểm gần đường tròn sẽ tạo ra một thừa số $\frac{s_0 - \rho}{s - \rho}$ lớn ở đó.
3. Các số hạng ứng với các không điểm có cùng một dấu. Nếu ta bỏ một không điểm, cận trên vẫn đúng, nhưng cận dưới thì không. Gần một không điểm $\rho$, giá trị $-\operatorname{Re} \frac1{s - \rho}$ tiến tới $-\infty$ khi $s \to \rho$ từ bên phải.
:::

::: answer chk:anzr-classical
1. Với một không điểm ở gần $\sigma = 1$, $\cos(\gamma \log p)$ sẽ phải gần $-1$ với hầu hết các số nguyên tố. Hàm số ở độ cao $2\gamma$ đo $\cos(2\gamma \log p)$, và khi đó số này sẽ gần $1$, như ở cực điểm. Nếu không có số hạng này, ta chỉ có $1 + \cos\theta \ge 0$, và nó cho $\frac{1}{\delta + 1 - \beta} \le \frac1\delta + \dots$, một bất đẳng thức luôn đúng.
2. Khi đó nó nói rằng $\frac{3}{\delta + 1 - \beta} < \frac3\delta + 32(\dots)$. Điều này đúng với mọi $\beta < 1$, nên ta không biết thêm gì. Ta cần $a_1 > a_0$.
3. Bây giờ $M = O(\sqrt{\log|t|})$ với $R = \frac12$. Vậy độ rộng là một hằng số chia cho $\sqrt{\log|t|}$.
:::

::: answer chk:anzr-bounds
1. Một không điểm gần có thể có $\beta = 1 - \eta$ hoặc xấp xỉ như vậy, và khi đó $\sigma - \beta$ có thể bằng $0$. Thương $\frac{|s' - \rho|}{|s - \rho|}$ không có cận nào, và @eq:anzr-compare không còn đúng.
2. Khoảng lấy tích phân ngắn. Độ dài của nó không vượt quá $1.5 \eta = \frac{1.5 c}{\ell}$, và hàm dưới dấu tích phân là $O(\ell)$.
:::

::: answer chk:anzr-characters
1. Trường hợp cuối cùng. Modulo $5$ chỉ có một đặc trưng thực khác $\chi_0$, đó là ký hiệu Legendre.
2. Cho $\chi'$ modulo $3q$ là đặc trưng được cảm sinh từ $\chi$. Theo @eq:anch-l-induced, $L(s, \chi')$ bằng $L(s, \chi)$ hoặc $L(s, \chi) (1 - \chi(3) 3^{-s})$. Vậy $\beta_1$ là một không điểm của nó. Nhưng bây giờ mức giới hạn là $1 - \frac{c}{\log 6q}$, và số này lớn hơn $1 - \frac{c}{\log 2q}$. Vậy có thể $\beta_1$ không phải là ngoại lệ đối với môđun $3q$.
3. Một không điểm tại $s = \frac12$ có $\sigma = \frac12$, nên nó không mâu thuẫn với giả thuyết.
:::

::: answer chk:anzr-rare
1. Có. Nếu $\chi^*$ modulo $f$ có không điểm này, thì các đặc trưng được cảm sinh từ nó cũng có, và chúng có các môđun $f, 2f, 3f, \dots$ Với những bội đầu tiên, $\beta_1$ có thể vẫn nằm trong miền.
2. @thm:anzr-landau có $\log(q_1 q_2)$, và $q_1 q_2$ có thể gần bằng $Q^2$. Điều này cho $2 \log Q$ ở mẫu số.
:::

::: answer chk:anzr-siegel-zero
1. Ta có $1 - \beta \ge \frac{1}{355 \cdot 1000 \cdot 13.8155^3} = 1.07 \cdot 10^{-9}$, trong khi $\frac{1}{\log q} = 0.0724$. Cận này nhỏ hơn khoảng $7 \cdot 10^7$ lần.
2. Số $L(1, \chi)$ là giới hạn của các số dương $L(\sigma, \chi)$ khi $\sigma \to 1$ từ bên phải, và nó khác $0$. Vậy $L(1, \chi) > 0$. Vì $L(\beta, \chi) = 0$, hàm số có độ dốc trung bình dương giữa $\beta$ và $1$.
:::

::: answer chk:anzr-general
1. Lấy $\varphi(t) = \log\log t + C'$. Khi đó độ rộng là $\frac{c \theta}{\log\log t}$. Kết quả này sẽ mạnh hơn nhiều so với những gì đã biết.
2. Chứng minh cũng dùng $\zeta$ trong một đĩa ở độ cao $2\gamma$. Ở đó $\varphi$ lớn hơn và $\theta$ nhỏ hơn. Các điểm của cả hai đĩa nằm dưới $2\gamma + 1$.
:::

::: answer chk:anzr-computing
1. Với mỗi đoạn chứa không điểm, điều kiện $|\zeta(m)| > Dr + 3\varepsilon$ không được thỏa mãn, vì ở đó $\zeta$ gần $0$ tùy ý. Thuật toán chia đôi các đoạn này hết lần này đến lần khác. Chương trình dừng ở độ dài $2 \cdot 10^{-9}$ và không trả về kết quả.
2. Với $n = 1, \dots, 8$, các giá trị là $1, 0, 1, 0, -1, 0, -1, 0$ và các tổng là $1, 1, 2, 2, 1, 1, 0, 0$. Không có tổng nào âm, và tổng đầu tiên dương. Vậy tích phân trong @eq:anzr-l-integral dương với $\sigma > 0$.
3. Có, không kể các sai số làm tròn. Một đặc trưng thực $\chi \neq \chi_0$ modulo $q \le 10^4$ được cảm sinh từ một $\chi_D$ với $1 < |D| \le q$ (@thm:anch-real-characters), và các không điểm thêm vào có $\sigma = 0$. Một không điểm ngoại lệ lớn hơn $\frac12$, vì $c \le \frac{1}{4100}$.
:::

## Bài tập

::: solution exr:anzr-borel-shift
Đặt $g = f - f(a)$. Khi đó $g(a) = 0$, và $\operatorname{Re} g \le A + |f(a)|$ trên đường tròn. Theo phần 1, với $|z - a| \le r$,
$$ |f(z)| \le |f(a)| + \frac{2r (A + |f(a)|)}{R - r} = \frac{2r A}{R - r} + \frac{R + r}{R - r} |f(a)| . $$
Phần 1 cho $g$ sẽ sai nếu cận của nó âm. Điều này không xảy ra: $\operatorname{Re} f(a)$ là giá trị trung bình của $\operatorname{Re} f$ trên đường tròn, nên $\operatorname{Re} f(a) \le A$ và $A + |f(a)| \ge 0$. Trong chứng minh của phần 1, đây là bước $2\pi A \ge 0$ cho tích phân của $A - \operatorname{Re} f$.
:::

::: solution exr:anzr-borel-equality
1. Ta có $|2A - f|^2 - |f|^2 = 4A (A - \operatorname{Re} f) \ge 0$, và $2A - f$ không có không điểm vì $\operatorname{Re} f \le A < 2A$. Vậy $|F| \le 1$, và $F(0) = 0$. Áp dụng bổ đề Schwarz cho $z \mapsto F(Rz)$, ta được $|F(z)| \le \frac{|z|}{R}$. (Nếu $|F| = 1$ tại một điểm nào đó, thì $F$ sẽ là hằng số theo nguyên lý môđun cực đại, nhưng $F(0) = 0$.) Từ $f = \frac{2A F}{1 + F}$, ta được
$$ |f(z)| \le \frac{2A |F|}{1 - |F|} \le \frac{2A |z|}{R - |z|} . $$
2. Ở đây $2A - f = \frac{2AR}{R + z}$, nên $F(z) = \frac zR$ và $\operatorname{Re} f \le A$. Tại $z = -r$, ta có $f = -\frac{2Ar}{R - r}$. Đạo hàm là $\frac{2AR}{(R + z)^2}$, và tại $-r$ nó bằng $\frac{2AR}{(R - r)^2}$. Hàm này có một cực điểm trên đường tròn bán kính $R$, nhưng các cận cho mỗi đường tròn nhỏ hơn và một phép lấy giới hạn cũng cho trường hợp này.
:::

::: solution exr:anzr-polynomials
1. Ta có $\cos 2\theta = 2x^2 - 1$ và $\cos 3\theta = 4x^3 - 3x$. Tổng này là $5 + 8x + 8x^2 - 4 + 4x^3 - 3x = 1 + 5x + 8x^2 + 4x^3 = (1 + x)(1 + 4x + 4x^2)$. Ở đây $1 + x \ge 0$.
2. Thừa số trong @eq:anzr-choice bây giờ là $(\sqrt8 - \sqrt5)^2 = 0.35088\ldots$ thay cho $0.07179\ldots$ Các sai số có tổng trọng số $8 + 4 + 1 = 13$ thay cho $4 + 1 = 5$. Vậy tỉ số là $\frac{0.35088}{13} : \frac{0.07179}{5} = 1.88$, và hằng số cho các độ cao lớn là $\frac{975}{1.88} = 519$. (Ta cũng cần công thức địa phương ở độ cao $3\gamma$, sau khi bỏ mọi không điểm.)
:::

::: solution exr:anzr-low-heights
1. Với $|t| \le 14$, miền này nằm trong $\sigma \ge 1 - \frac{c}{\log 2} > 0$. Các không điểm với $\sigma > 0$ là các không điểm không tầm thường, và theo @prop:anzf-no-low-zero chúng có $|\gamma| > 14$.
2. Đĩa quanh $\frac{17}{16} + i\gamma$ chứa cực điểm tại $1$, nên @lem:anzr-local không áp dụng được cho $\zeta$. Hơn nữa $-\operatorname{Re} \frac{\zeta'}{\zeta}(\sigma + 2i\gamma)$ có thể khoảng $\frac1\delta$. Khi đó vế phải trở thành $\frac4\delta + \dots$, và bất đẳng thức không nói gì.
3. Hàm $(s - 1) \zeta(s)$ liên tục và không có không điểm trên đoạn thẳng $\sigma = 1$, $|t| \le 14$ (@thm:gz-no-zeros-line). Đoạn thẳng này compact, nên hàm này không có không điểm với $1 - \varepsilon \le \sigma \le 1$, $|t| \le 14$ với một $\varepsilon > 0$ nào đó. Đặt $c = \varepsilon \log 2$. Chứng minh này không cho một giá trị bằng số của $c$.
:::

::: solution exr:anzr-product
Cho $s = \sigma + it$ với $1 < \sigma \le 2$ và $t \ge 14$. Lấy phần thực của @eq:anzf-log-derivative. Theo @eq:anzf-b-sum, hằng số $B$ và tổng của $\operatorname{Re} \frac1\rho$ khử nhau. Theo @eq:anzf-digamma, $\operatorname{Re} \frac{\Gamma'}{\Gamma}(\frac s2 + 1) \le \log t + O(1)$. Vậy với một hằng số tuyệt đối $C$
$$ -\operatorname{Re} \frac{\zeta'}{\zeta}(s) \le \tfrac12 \log t + C - \sum_\rho \operatorname{Re} \frac{1}{s - \rho} , $$
và mọi số hạng của tổng đều dương, vì $\beta \le 1 < \sigma$. Cho $\beta + i\gamma$ là một không điểm với $\gamma > 14$. Dùng @eq:anzr-three-four-one với $\sigma = 1 + \delta$ và $t = \gamma$. Giữ lại một không điểm ở độ cao $\gamma$ và không giữ không điểm nào ở độ cao $2\gamma$:
$$ \frac{4}{\delta + 1 - \beta} < \frac3\delta + 4 \cdot \tfrac12 \log\gamma + \tfrac12 \log 2\gamma + 5C = \frac3\delta + \tfrac52 \log\gamma + C' . $$
Chọn $\delta$ như trong @eq:anzr-choice với $E = \frac52 \log\gamma + C'$ thay cho $288U$, ta được $1 - \beta > \frac{(2 - \sqrt3)^2}{E}$. Với $\gamma$ lớn, số này lớn hơn $\frac{c}{\log(\gamma + 2)}$ với mỗi $c < \frac{(2 - \sqrt3)^2}{5/2}$. Dưới mỗi độ cao cố định chỉ có hữu hạn không điểm, và tất cả có $\beta < 1$. Vậy một $c$ nhỏ hơn dùng được cho mọi độ cao.
:::

::: solution exr:anzr-log-zeta
Lấy $\ell$, $\eta$ và $s'$ như trong chứng minh của @prop:anzr-bounds. Với $\sigma \ge 1 + \eta$, tích Euler cho $|\log \zeta(s)| \le \log \zeta(\sigma) \le \log(1 + \frac1\eta) = O(\log \ell)$, vì từ $\ell \ge \log 4 > 1$ ta được $\log \ell \ge 0.32$. Với $1 - \frac\eta2 \le \sigma \le 1 + \eta$,
$$ |\log \zeta(s) - \log \zeta(s')| = \Big| \int_\sigma^{1 + \eta} \frac{\zeta'}{\zeta}(x + it) \, dx \Big| \le 1.5 \, \eta \cdot O(\ell) = O(1) . $$
Vậy $\log \zeta(s) = O(\log \ell)$. Đoạn thẳng này không chứa không điểm hay cực điểm nào, nên nhánh được xác định đúng đắn.
:::

::: solution exr:anzr-complex
1. Trước hết giả sử $\chi$ nguyên thủy, nên $q \ge 3$. Trong @eq:anch-log-derivative-real tại $s = \sigma$, số $\frac{\sigma + a}{2}$ không vượt quá $1.1$. Theo @thm:anzf-stirling, $\frac{\Gamma'}{\Gamma}(x) < \log x - \frac{1}{2x}$ với $x > 0$, vì $R(x)$ giảm. Vế phải tăng theo $x$, và tại $1.1$ nó bằng $-0.35\ldots$ Vậy số hạng này có lợi cho ta, và
$$ -\operatorname{Re} \frac{L'}{L}(\sigma, \chi) \le \tfrac12 \log \frac q\pi - \sum_\rho \operatorname{Re} \frac{1}{\sigma - \rho} . $$
Bây giờ cho $\chi^*$ modulo $f > 1$ cảm sinh $\chi$ modulo $q$, và gọi $r$ là tích của các số nguyên tố $p$ với $p \mid q$ và $p \nmid f$. Các thừa số $1 - \chi^*(p) p^{-s}$ thêm nhiều nhất $\sum_{p \mid r} \frac{\log p}{p - 1} \le \frac12 \log r + \frac12 \log 2$, vì $\frac{1}{p - 1} \le \frac12$ với $p \ge 3$. Ta có $fr \le q$ và $2 < \pi$. Vậy cận $\frac12 \log q$ đúng. Các không điểm với $0 < \sigma < 1$ của $\chi$ và của $\chi^*$ là như nhau.
2. Cho $\beta$ là một không điểm thực của $L(s, \chi)$. Ta có thể giả sử $\beta > 0$. Dùng @eq:anzr-three-characters tại $t = 0$ với $\sigma = 1 + \delta$, $\delta \le 0.2$. Số hạng thứ nhất nhỏ hơn $\frac3\delta$, và vì $\chi^2 \neq \chi_0$, ta có thể dùng phần 1 cho số hạng thứ ba:
$$ \frac{4}{\delta + 1 - \beta} < \frac3\delta + 4 \cdot \tfrac12 \log q + \tfrac12 \log q = \frac3\delta + \tfrac52 \log q . $$
Đặt $\delta = \frac{u}{2.5 \log q}$ với $u = \sqrt{12} - 3$. Một đặc trưng phức có $q \ge 5$, nên $\delta < 0.12$. Như trong @eq:anzr-choice, $1 - \beta > \frac{(2 - \sqrt3)^2}{2.5 \log q} > \frac{1}{35 \log q}$.
:::

::: solution exr:anzr-entire
Vì $f$ không có không điểm, $f = e^g$ với một hàm nguyên $g$. Vì $f$ có cấp $1$, ta có $\operatorname{Re} g(z) = \log|f(z)| \le |z|^{3/2}$ với mọi $|z|$ lớn. Dùng phần 2 của @lem:anzr-borel-caratheodory với các bán kính $r$ và $2r$ và $A = (2r)^{3/2}$. Với $r$ lớn, ta được $|g(z)| \le 2 (2r)^{3/2} + 3 |g(0)|$ trên $|z| \le r$. Theo @eq:cif-estimates, hệ số của $z^n$ trong $g$ là $O(r^{3/2 - n})$ với mọi $r$ lớn. Với $n \ge 2$, số này tiến tới $0$ khi $r \to \infty$. Vậy $g(z) = a + bz$. Đây là trường hợp không có không điểm của @thm:ent-hadamard.
:::

::: solution exr:anzr-powers
Vì $q_2 > q_1$, cả hai không điểm lớn hơn $1 - \frac{c'}{\log q_1}$. Theo @thm:anzr-landau, một trong hai không vượt quá $1 - \frac{c}{\log(q_1 q_2)}$. Vậy $\frac{c}{\log(q_1 q_2)} < \frac{c'}{\log q_1}$, tức là $\log q_1 + \log q_2 > (A + 1) \log q_1$. Do đó $q_2 > q_1^A$. Với $A = 2$, môđun thứ ba như vậy lớn hơn $q_1^4$, môđun tiếp theo lớn hơn $q_1^8$, và cứ thế tiếp tục.
:::

::: solution exr:anzr-coefficients
1. Phương pháp này cho $\frac{a_1}{\delta + 1 - \beta} \le \frac{a_0}{\delta} + E$ với một $E \ge 0$ nào đó. Nếu $a_1 \le a_0$, bất đẳng thức này đúng với mọi $\beta < 1$ và mọi $\delta > 0$.
2. Tích phân của $T(\theta)(1 - \cos\theta)$ trên $[0, 2\pi]$ là $2\pi a_0 - \pi a_1$. Hàm dưới dấu tích phân liên tục và không âm. Nếu tích phân bằng $0$, thì $T(\theta) = 0$ với $0 < \theta < 2\pi$, nên $T = 0$ và $a_0 = 0$. Do đó $a_1 < 2a_0$.
3. Lấy các tổng Fejér $T(\theta) = 1 + 2 \sum_{k = 1}^n \big( 1 - \frac{k}{n + 1} \big) \cos k\theta = \frac{1}{n + 1} \big| \sum_{j = 0}^n e^{ij\theta} \big|^2 \ge 0$. Ở đây $\frac{a_1}{a_0} = 2 - \frac{2}{n + 1}$. Nhưng khi đó các hệ số khác cũng lớn, và chúng được nhân vào sai số.
:::

::: solution exr:anzr-partial-sums
1. Nếu không có $S(n)$ nào âm, thì tích phân trong @eq:anzr-l-integral có hàm dưới dấu tích phân không âm, và hàm này dương với $1 \le x < 2$. Vậy $L(\sigma, \chi_D) > 0$ với mọi $\sigma > 0$, và không có không điểm thực $\beta > 0$ nào.
2. Với $D > 0$, đặc trưng này chẵn, $\chi_D(D - m) = \chi_D(m)$, và $S(D - 1) = 0$. Vậy $S(D - 2) = -\chi_D(D - 1) = -1$.
3. Cộng các số hạng theo từng khối năm số hạng. Khối với $n = 5k + 1, \dots, 5k + 4$ cho $\big( (5k + 1)^{-\sigma} - (5k + 2)^{-\sigma} \big) - \big( (5k + 3)^{-\sigma} - (5k + 4)^{-\sigma} \big)$. Hàm $x^{-\sigma}$ giảm và lồi ngặt, nên hiệu thứ nhất lớn hơn hiệu thứ hai. Các số hạng tiến tới $0$, nên tổng của các khối là $L(\sigma, \chi_5)$, và nó dương. Nhưng $S(3) = -1$.
:::

::: solution exr:anzr-small-l-one
Đặt $r(n) = \sum_{d \mid n} \chi(d)$. Hàm này có tính nhân, và $r(p^k) = 1 - 1 + 1 - \dots$ với $p \le y$, tức là bằng $1$ với $k$ chẵn và bằng $0$ với $k$ lẻ. Vậy với $n \le y$, ta có $r(n) = 1$ nếu $n$ là số chính phương, và $r(n) = 0$ nếu không. Do đó $\sum_{n \le y} r(n) \le \sqrt y$.

Bây giờ tính tổng này theo cách thứ hai. Đặt $P = 2 \sqrt q \log q$. Theo @thm:anch-polya-vinogradov, mỗi tổng của $\chi$ trên một khoảng có giá trị tuyệt đối không vượt quá $P$. Cho $U > 0$ và viết $n = dm$. Các số hạng với $d \le U$ cho
$$ \sum_{d \le U} \chi(d) \Big\lfloor \frac yd \Big\rfloor = y L(1, \chi) - y \sum_{d > U} \frac{\chi(d)}{d} + E , \qquad |E| \le U , $$
và bằng phép lấy tổng từng phần, tổng theo $d > U$ có giá trị tuyệt đối không vượt quá $\frac PU$. Trong các số hạng với $d > U$, ta có $m < \frac yU$, và với mỗi $m$, tổng theo $d$ có giá trị tuyệt đối không vượt quá $P$. Vậy $\big| \sum_{n \le y} r(n) - y L(1, \chi) \big| \le U + \frac{2yP}{U}$, và với $U = \sqrt{2yP}$ sai số là $2 \sqrt{2yP}$. Từ đó ta được
$$ L(1, \chi) \le \frac{1 + 2 \sqrt{2P}}{\sqrt y} = \frac{1 + 4 \sqrt{\sqrt q \log q}}{\sqrt y} \le \frac{5}{A} , $$
vì $\sqrt y \ge A \sqrt{\sqrt q \log q}$ và $\sqrt q \log q \ge 1$.

Với $q = 163$, ta có $\sqrt q \log q = 65.03$, và các số nguyên tố liên tiếp có dấu $-1$ dừng lại ở $37$. Vậy khẳng định này không áp dụng được cho nó.
:::

::: solution exr:anzr-littlewood
Ta có thể giả sử $C \ge 1$. Viết $v = \log\log t$, nên $\theta = v^2 e^{-v}$, và đặt $\varphi = 5v + \log C$. Đặt $t_0 = e^{e^3}$, nên $v \ge 3$ với $t \ge t_0$.

- Hàm $\varphi$ tăng và ít nhất là $15$.
- Hàm $v^2 e^{-v}$ có đạo hàm $v (2 - v) e^{-v} < 0$, nên $\theta$ giảm. Tại $v = 3$ nó bằng $0.448\ldots$, nên $\theta \le \frac12$.
- Ta có $\log\frac1\theta = v - 2 \log v \le \varphi$.
- Cận @eq:anzr-growth là giả thiết của bài.

Vậy $\zeta$ không có không điểm với $t \ge t_0 + 1$ trong miền @eq:anzr-general-region. Độ rộng của miền là $\frac{1}{5600} \cdot \frac{w^2 e^{-w}}{5w + \log C}$ với $w = \log\log(2t + 1)$. Số này ít nhất là $\frac{1}{5600 (5 + \log C)} \, w e^{-w}$. Bây giờ $w \ge v$, và $e^w = \log(2t + 1) \le 2 \log t$. Vậy độ rộng ít nhất là $\frac{c \log\log t}{\log t}$ với $c = \frac{1}{11200 (5 + \log C)}$. Với $3 \le t \le t_0 + 1$ chỉ có hữu hạn không điểm, tất cả có $\beta < 1$. Vậy một $c > 0$ nhỏ hơn dùng được với $t \ge 3$.
:::

::: solution exr:anzr-l-one-lower
1. Theo phần 1 của @prop:anzr-bounds-l tại $s = 1$, $\frac{1}{L(1, \chi)} = O(\log 2q) = O(\log q)$. Hơn nữa $L(1, \chi) > 0$.
2. Theo @eq:anzr-bounds-l tại $s = 1$, $\frac{1}{L(1, \chi)} = O\big( \log 2q + \frac{1}{1 - \beta_1} \big)$. Vì $1 - \beta_1 \le \frac{c}{\log 2q}$, số hạng thứ nhất không vượt quá một hằng số nhân với số hạng thứ hai. Đây là cận dưới. Cận trên là $L(1, \chi) = (1 - \beta_1) L'(\xi, \chi)$ cùng với @eq:anzr-derivative-l, như trong chứng minh của @prop:anzr-effective. Điểm $\xi > \beta_1$ thỏa mãn điều kiện, vì $\frac{c}{\log 2q} < \frac{1}{\log q}$.
3. Loại ra đặc trưng ngoại lệ duy nhất trong @thm:anzr-page, nếu có. Nếu $L(s, \chi)$ không có không điểm ngoại lệ, phần 1 cho $L(1, \chi) \ge \frac{c'}{\log q} \ge \frac{c'}{\log Q}$. Nếu có, thì $1 - \beta_1 \ge \frac{c}{2 \log Q}$, và cận dưới của phần 2 cho khẳng định. Cận dưới đó không cần $q \ge 8$.
:::

::: solution exr:anzr-vallee-poussin
Theo cách trình bày của Davenport, lập luận này là lập luận của @exr:anzr-product. Nó cần các sự kiện sau: $(s - 1) \zeta(s)$ là một hàm nguyên cấp $1$, tích của hàm này theo mọi không điểm, phương trình hàm và độ lớn của $\frac{\Gamma'}{\Gamma}$. Chứng minh trong chương này chỉ cần một cận của $\zeta(s)$ trong các đĩa gần $\sigma = 1$ và tích Euler. Cách dùng tích cho hằng số tốt hơn, vì sai số của nó ở một độ cao là $\frac12 \log t$, còn sai số ở đây là $32 \cdot \frac{7}{16} \log t = 14 \log t$. Công thức địa phương dễ chuyển sang các hàm khác hơn: @thm:anzr-general-region không cần gì ngoài một cận, và mỗi cận tốt hơn cho một miền lớn hơn. Cách dùng tích không thể có lợi như vậy, vì số hạng $\frac12 \log t$ đến từ thừa số gamma.
:::

::: solution exr:anzr-page-paper
1. Gọi $\beta_1$ là không điểm đó. Theo @thm:anzr-page và @prop:anzr-effective
$$ \frac{c_1}{\sqrt{q_1} \, \log^3 q_1} \le 1 - \beta_1 < \frac{c}{2 \log Q} , \qquad \text{nên} \qquad \sqrt{q_1} \, \log^3 q_1 > \frac{2 c_1}{c} \log Q . $$
Nếu $q_1 \ge \log^2 Q = \log x$, thì khẳng định đúng. Nếu không, $\log q_1 < 2 \log\log Q$, và $q_1 \ge \big( \frac{c_1}{4c} \big)^2 \frac{\log^2 Q}{(\log\log Q)^6}$. Ở đây $\log^2 Q = \log x$ và $\log\log Q = \frac12 \log\log x$.
2. Theo cách phát biểu trong Chương 20 của cuốn sách của Davenport và trong Mục 8.2: với mọi $q \le e^{c' \sqrt{\log x}}$ và $\gcd(a, q) = 1$, $\psi(x; q, a)$ bằng $\frac{x}{\varphi(q)}$ với sai số $O(x e^{-c'' \sqrt{\log x}})$. Chỉ các bội của $q_1$ có thêm số hạng thứ hai của @eq:anzr-two-terms. Mọi hằng số đều hữu hiệu. Trong một tổng theo $q \le Q$, ta bỏ các bội của $q_1$ ra hoặc chặn chúng riêng. Theo phần 1, có ít bội như vậy, nhiều nhất là $\frac{Q}{q_1}$.
:::

::: solution exr:anzr-compute
Trong thư mục `examples/`, chạy lệnh `go test ./T3/regions -run RealZeros -timeout 5h -v -args -limit 10000`. Với ba tiến trình, lệnh này chạy khoảng mười một phút. Không có trường hợp nào thất bại.

| $\lvert D \rvert \le$ | số biệt thức | chỉ cần bước 1 | số giá trị của $L$ | nhiều nhất cho một $D$ | giá trị nhỏ nhất của $L$ |
|---|---|---|---|---|---|
| $200$ | $122$ | $42$ | $346$ | $30$ tại $-163$ | $0.0671$ tại $-163$ |
| $1000$ | $607$ | $158$ | $2074$ | $30$ tại $-163$ | $0.0671$ tại $-163$ |
| $2000$ | $1218$ | $287$ | $4660$ | $67$ tại $-1411$ | $0.0237$ tại $-1411$ |
| $10000$ | $6086$ | $1157$ | $27299$ | $80$ tại $7213$ | $0.0223$ tại $-2787$ |

Giá trị nhỏ nhất giảm chậm. Một giá trị nhỏ có nghĩa là $L(\frac12 + it, \chi_D)$ có một không điểm gần trục thực, như trong @ex:anzr-minus-163, và khi đó các bước cũng nhỏ. Các cận nêu trong chương đã được chứng minh. Với các sai số làm tròn, chương trình chấp nhận sai số $10^{-10}$, và số này chưa được chứng minh.
:::

::: solution exr:anzr-lean
Mathlib có cận này với $\|z\|$ thay cho $r$. Biểu thức $\frac{x}{R - x}$ tăng theo $x$ trên $[0, R)$, và tactic `gcongr` chứng minh bước này.

```lean
import Mathlib

open Metric

theorem real_part_bounds {f : ℂ → ℂ} {r R A : ℝ} {z : ℂ} (hr : 0 < r) (hrR : r < R)
    (hA : 0 < A) (hf : DifferentiableOn ℂ f (ball 0 R)) (hf0 : f 0 = 0)
    (hre : ∀ w ∈ ball (0 : ℂ) R, (f w).re ≤ A) (hz : ‖z‖ ≤ r) :
    ‖f z‖ ≤ 2 * r * A / (R - r) := by
  have hzR : z ∈ ball (0 : ℂ) R := mem_ball_zero_iff.mpr (hz.trans_lt hrR)
  have h : ‖f z‖ ≤ 2 * A * ‖z‖ / (R - ‖z‖) :=
    Complex.borelCaratheodory_zero hA hf hre (hr.trans hrR) hzR hf0
  calc ‖f z‖ ≤ 2 * A * ‖z‖ / (R - ‖z‖) := h
    _ ≤ 2 * A * r / (R - r) := by
      have : 0 < R - r := sub_pos.mpr hrR
      gcongr
    _ = 2 * r * A / (R - r) := by ring
```
:::
