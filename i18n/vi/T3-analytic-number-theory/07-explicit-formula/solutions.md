---
title: "Lời giải"
source: content/T3-analytic-number-theory/07-explicit-formula/solutions.md
source_hash: "8d9099a5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anxf-opening
1. Chu kỳ là $\frac{2\pi}{100} = 0.0628$. Biên độ là $\frac{2}{|\rho|} = 0.0200$, nhân với $\sqrt x$.
2. Một chu kỳ ứng với thừa số $e^{0.4445} = 1.56$, và $20.05 \cdot 1.56 = 31.3$.
3. Như $x^{0.9}$: độ lớn của nó là $\frac{2 x^{0.9}}{|\rho|}$.
:::

::: answer chk:anxf-perron
1. Cận là $\frac{2}{80 \pi \log 2} = 0.0115$. Hiệu thật trong bảng là $0.0052$.
2. Ở đây $a_n = 1$, nên tổng đếm các số $1, \dots, 6$ và một nửa của $7$. Nó bằng $6\frac12$.
3. Ta đặt $u = xv$. Khi đó $\int_0^\infty w(\frac ux) \, u^{s - 1} \, du = x^s \, W(s)$.
:::

::: answer chk:anxf-counting
1. Giá trị $S(30)$ gần $3 - 3.5647 = -0.5647$.
2. Nó giảm một lượng đúng bằng mức tăng của phần trơn giữa $\gamma_1$ và $\gamma_2$. Tại $\gamma_2$, nó nhảy lên một lượng bằng cấp của không điểm.
3. Số hạng chính là $\frac{10}{\pi} \log \frac{1009 \cdot 10}{2\pi e} = 20.3$. Vậy có khoảng $20$ không điểm, với sai số $O(\log 10090)$.
:::

::: answer chk:anxf-local
1. Theo định lý, $N(T + 1) - N(T)$ bằng mức tăng của phần trơn cộng với $S(T + 1) - S(T) + O(\frac1T)$. Phần trơn có đạo hàm $\frac{1}{2\pi} \log \frac{T}{2\pi}$, nên mỗi phần là $O(\log T)$.
2. Tổng $\sum_\rho \frac{1}{s - \rho}$ không hội tụ tuyệt đối, vì $\sum \frac{1}{|\rho|}$ phân kỳ. Phân số thứ hai làm cho các số hạng nhỏ cỡ $\frac{1}{|\rho|^2}$.
3. Hàm cotang có một cực điểm tại $-4$. Đây là không điểm tầm thường, và ở đó chính $\frac{\zeta'}{\zeta}$ có một cực điểm.
:::

::: answer chk:anxf-explicit
1. Số $6$ không phải là lũy thừa nguyên tố, nên vế trái là $\psi(6) = \log 60$. Tại $7$, vế trái là điểm giữa của bước nhảy, $\log 60 + \frac12 \log 7$.
2. Người đọc dùng $T = 5000$: ở đây $\frac xT = 0.02$ nhỏ hơn khoảng cách $0.5$. Với $T = 50$, thương này là $2$.
3. Trong cận $|W(s)| \le \frac{C_w}{|s(s + 1)|}$ của @prop:anxf-mellin-inversion. Nhờ cận này, tổng theo các không điểm và các tích phân trên các đường thẳng hội tụ tuyệt đối.
:::

::: answer chk:anxf-error
1. $O\big( x \exp(-c' (\log x)^{2/3}) \big)$.
2. Lấy $\eta = 0.1$ và $T = x^{0.1}$, hoặc một $T$ bất kỳ lớn hơn, miễn là $T \le x$. Sai số là $O(x^{0.9} \log^2 x)$.
3. Khi đó $\eta$ khoảng $\frac{c}{\log x}$ và $x^{-\eta} = e^{-c}$ là một hằng số. Cận là $O(x \log^2 x)$, và nó kém hơn cận tầm thường.
:::

::: answer chk:anxf-characters
1. Ta mất các lũy thừa nguyên tố $2, 4, 8, 3, 9$. Vậy hiệu là $-(3 \log 2 + 2 \log 3) = -\log 72 = -4.28$.
2. Tổng $\sum_{|\gamma_\rho| \le 1} \frac1\rho$ và một phần của số hạng sai số. Cả hai đều xuất phát từ $-\frac{L'}{L}(0, \chi)$. Không có số hạng chứa $\log x$, vì $a = 1$.
3. Một trong các không điểm này có thể là một không điểm ngoại lệ $\beta_1$ gần $1$. Số hạng của nó có độ lớn $x^{\beta_1}$, và số này có thể lớn hơn $\sqrt x$ rất nhiều.
:::

::: answer chk:anxf-riemann
1. Tích phân trong @eq:anxf-difference-integral hội tụ với $\sigma > 0.6$. Vậy không có không điểm nào với $\sigma > 0.6$, và do tính đối xứng, không có không điểm không tầm thường nào với $\sigma < 0.4$.
2. Trong bước 1: một không điểm trên $(\frac12, 1)$ sẽ là một điểm kỳ dị thực, và ta không thể dùng bổ đề Landau để đi qua điểm đó. Trong bước 2: một không điểm tại $\frac12$ sẽ làm thay đổi thặng dư $c$.
3. Không có gì đáng chú ý. Số hạng chính là $\frac{x}{\varphi(x)}$, và số hạng sai số lớn hơn nó. Lớp này chứa nhiều nhất một số $n \le x$, nên vế trái không vượt quá $\log x$.
:::

::: answer chk:anxf-computing
1. Acgumen của $\zeta$ có thể thay đổi nhanh ở nơi $|\zeta|$ nhỏ. Một bước tỉ lệ với $|\zeta|$ giữ $\frac wv$ ở trong đĩa quanh $1$ có bán kính $\frac12$.
2. Phép đếm cho $N(100) = 29$, nên còn thiếu hai không điểm. Chúng có thể là một cặp gần nhau trên đường tới hạn, nằm giữa hai điểm của lưới, hoặc một cặp ở ngoài đường tới hạn. Một lưới mịn hơn sẽ cho câu trả lời.
3. Số hạng sai số trong @eq:anxf-truncated không có hằng số tường minh. Vì thế ta không có cận nào đã được chứng minh cho khoảng cách từ đầu ra tới $\psi_0(x)$.
:::

## Bài tập

::: solution exr:anxf-kernel-one
Trên đoạn thẳng này, $s = b + it$ và $ds = i \, dt$. Vậy giá trị là
$$ \frac{1}{2\pi} \int_{-T}^T \frac{b - it}{b^2 + t^2} \, dt = \frac1\pi \arctan \frac Tb , $$
vì tích phân của phần lẻ bằng $0$. Khi $T \to \infty$, arctang tiến tới $\frac\pi2$, và giá trị tiến tới $\frac12$. Với $b = 1$ và $T = 5$, ta được $\frac{1.3734}{\pi} = 0.4372$, như trong bảng.
:::

::: solution exr:anxf-residues
Tại $0$, hàm $\frac{x^s}{s}$ có thặng dư $1$, và $-\frac{\zeta'}{\zeta}$ chỉnh hình. Thặng dư là $-\frac{\zeta'}{\zeta}(0) = -\log 2\pi$. Tại $-2k$, hàm zeta có một không điểm đơn, nên $-\frac{\zeta'}{\zeta}$ có thặng dư $-1$. Thặng dư của tích là $-\frac{x^{-2k}}{-2k} = \frac{x^{-2k}}{2k}$.

Với $x = 2$, ba thặng dư đầu tiên có tổng $\frac18 + \frac1{64} + \frac1{384} = 0.143229$. Tổng của tất cả là $-\frac12 \log \frac34 = 0.143841$.
:::

::: solution exr:anxf-amplitudes
Biên độ là $\frac{2}{|\rho|} = \frac{2}{\sqrt{1/4 + \gamma_\rho^2}}$, và chu kỳ là $\frac{2\pi}{\gamma_\rho}$.

| không điểm | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| biên độ | $0.0657$ | $0.0607$ | $0.0532$ | $0.0489$ | $0.0462$ | $0.0417$ | $0.0402$ |
| chu kỳ | $0.2065$ | $0.1908$ | $0.1672$ | $0.1536$ | $0.1450$ | $0.1309$ | $0.1262$ |
:::

::: solution exr:anxf-unbounded
Giả sử $N(T + 1) - N(T) \le C$ với mọi $T \ge 0$. Ta cộng các bất đẳng thức này với $T = 0, 1, \dots, n - 1$. Khi đó $N(n) \le Cn$ với mọi $n$. Nhưng theo @thm:anxf-riemann-von-mangoldt và @prop:anxf-s-bound, thương $\frac{N(n)}{n}$ bằng $\frac{1}{2\pi} \log \frac{n}{2\pi e} + O\big( \frac{\log n}{n} \big)$, và đại lượng này tiến tới vô cực.
:::

::: solution exr:anxf-perron-mobius
Ở đây $F(s) = \frac{1}{\zeta(s)}$, $|a_n| \le 1$, $b < 3$ và $x^b = ex$. Ta ước lượng ba phần của @eq:anxf-perron-clean.

- Tổng thứ nhất không vượt quá $\zeta(b) \le 1 + \frac{1}{b - 1} = 1 + \log x$. Phần này là $O\big( \frac{x \log x}{T} \big)$.
- Trong tổng thứ hai, số nguyên gần nhất ở mỗi phía của $x$ đóng góp không quá $1$. Các số khác ở mỗi phía cách $x$ ít nhất là $1, 2, 3, \dots$. Chúng đóng góp không quá $\frac xT \sum_{j \le x} \frac1j = O\big( \frac{x \log x}{T} \big)$.
- Phần cuối không vượt quá $\frac1T$.

Ngoài ra, $|M(x) - A_0(x)| \le \frac12$. Vậy
$$ M(x) = \frac{1}{2\pi i} \int_{b - iT}^{b + iT} \frac{x^s}{s \, \zeta(s)} \, ds + O\Big( \frac{x \log x}{T} + 1 \Big) . $$
:::

::: solution exr:anxf-log-mean
Các hệ số $a_n = \frac{\Lambda(n)}{n}$ có chuỗi $-\frac{\zeta'}{\zeta}(s + 1)$, và chuỗi này hội tụ tuyệt đối với $\sigma > 0$. Theo @eq:anxf-perron-limit với $b = 1$, vế trái là $\frac{1}{2\pi i} \int -\frac{\zeta'}{\zeta}(s + 1) \frac{x^s}{s} \, ds$. Các thặng dư như sau.

- Gần $0$, ta có $-\frac{\zeta'}{\zeta}(s + 1) = \frac1s - \gamma + O(|s|)$ và $\frac{x^s}{s} = \frac1s + \log x + O_x(|s|)$. Thặng dư của tích là $\log x - \gamma$.
- Tại $s = \rho - 1$, thặng dư là $-\frac{x^{\rho - 1}}{\rho - 1}$ cho mỗi lần lặp lại của $\rho$.
- Tại $s = -2k - 1$, thặng dư là $-\frac{x^{-2k - 1}}{-2k - 1} = \frac{x^{-2k - 1}}{2k + 1}$.

Ta dịch tích phân sang trái như trong chứng minh của @thm:anxf-explicit. Ở các độ cao tốt $\pm T_1$, các cạnh ngang cho $O_x\big( \frac{\log^2 T_1}{T_1} \big)$. Cạnh trái tại $\sigma = -U$ với $U$ chẵn cho một tích phân tiến tới $0$ khi $U \to \infty$. Các không điểm với $T < |\gamma_\rho| \le T_1$, có số lượng $O(\log T)$, cho các số hạng có độ lớn không vượt quá $\frac1T$. Khi $T \to \infty$, mọi sai số này tiến tới $0$. Để kiểm tra, ta lấy $x = 20.5$: vế trái là $2.4749$, và $10$ cặp không điểm cho $2.4942$.
:::

::: solution exr:anxf-psi-integral
Vế trái là $\sum_{n \le x} \Lambda(n)(x - n)$, vì mỗi $n$ được tính từ $t = n$ đến $t = x$.

*Nhân của tích phân.* Vì $\frac{1}{s(s + 1)} = \frac1s - \frac{1}{s + 1}$, với $y > 0$ @lem:anxf-perron-kernel cho
$$ \frac{1}{2\pi i} \int_{2 - i\infty}^{2 + i\infty} \frac{y^s}{s(s + 1)} \, ds = \delta(y) - \frac{\delta(y)}{y} = \max\Big( 0, 1 - \frac1y \Big) . $$
Tích phân này hội tụ tuyệt đối. Ta đặt $y = \frac xn$, nhân với $x \Lambda(n)$ và lấy tổng theo $n$:
$$ \int_1^x \psi(t) \, dt = \frac{1}{2\pi i} \int_{2 - i\infty}^{2 + i\infty} -\frac{\zeta'}{\zeta}(s) \, \frac{x^{s + 1}}{s(s + 1)} \, ds . $$

*Các thặng dư.* Tại $1$, thặng dư là $\frac{x^2}{2}$, tại $\rho$ là $-\frac{x^{\rho + 1}}{\rho(\rho + 1)}$, và tại $0$ là $-x \log 2\pi$. Tại $-1$, thừa số $\frac{1}{s(s + 1)}$ có thặng dư $-1$, nên ta được $\frac{\zeta'}{\zeta}(-1)$. Tại $-2k$, ta được $-\frac{x^{1 - 2k}}{(-2k)(1 - 2k)} = -\frac{x^{1 - 2k}}{2k(2k - 1)}$.

*Các cạnh khác.* Các cạnh ngang ở các độ cao tốt cho $O_x\big( \frac{\log^2 T_1}{T_1^2} \big)$. Trên $\sigma = -U$ với $U \ge 3$ lẻ, hàm dưới dấu tích phân là $O\big( x^{1 - U} \frac{\log 2|s|}{|s|^2} \big)$, và tích phân của nó tiến tới $0$ khi $U \to \infty$. Tổng theo các không điểm hội tụ tuyệt đối, vì $\sum |\rho|^{-2} < \infty$.

Để kiểm tra, ta lấy $x = 20.5$. Vế trái là $175.4695$. Vế phải với $10$ cặp không điểm là $175.5991$, trong đó $\frac{\zeta'}{\zeta}(-1) = 1.985054$.
:::

::: solution exr:anxf-square-sum
1. Theo @eq:anzf-b-sum và @eq:anzf-b-value, ta có $2 \sum_\rho \operatorname{Re} \frac1\rho = -2B = 2 + \gamma - \log 4\pi$. Nếu $\beta_\rho = \frac12$, thì $2 \operatorname{Re} \frac1\rho = \frac{2\beta_\rho}{|\rho|^2} = \frac{1}{|\rho|^2}$.
2. Đặt $R = \sum_{|\gamma_\rho| > T} 2 \operatorname{Re} \frac1\rho$. Theo phần 1 và giả thiết, $R = a - \sum_{|\gamma_\rho| \le T} \frac{1}{|\rho|^2}$. Không điểm $1 - \bar\rho$ có cùng độ cao và cùng cấp với $\rho$. Vậy ta có thể thay $2 \operatorname{Re} \frac1\rho$ bằng tổng của hai phần thực:
$$ R = \sum_{|\gamma_\rho| > T} \Big( \frac{\beta_\rho}{\beta_\rho^2 + \gamma_\rho^2} + \frac{1 - \beta_\rho}{(1 - \beta_\rho)^2 + \gamma_\rho^2} \Big) \ge \sum_{|\gamma_\rho| > T} \frac{1}{1 + \gamma_\rho^2} . $$
Với $|\gamma_\rho| > T$, số hạng cuối ít nhất là $\frac{1}{\gamma_\rho^2} \big( 1 + \frac{1}{T^2} \big)^{-1}$.
3. Cận này là $(1 + 10^{-6})(0.0461914 - 0.0442601) = 0.0019313$. Cận này cần giả thiết rằng mọi không điểm tới $1000$ đều nằm trên đường tới hạn, và Mục 7.9 kiểm tra điều đó.
:::

::: solution exr:anxf-mobius-error
Gọi $c$ là hằng số của @prop:anzr-bounds, cho $T \ge 2$, và đặt $\sigma_1 = 1 - \frac{c}{2 \log(T + 2)}$ và $b = 1 + \frac{1}{\log x}$. Ta lấy hình chữ nhật với $\sigma_1 \le \sigma \le b$ và $|t| \le T$. Với $|t| \ge 2$, nó không chứa không điểm nào của $\zeta(s)$ theo mệnh đề đó, và với $|t| \le 2$ thì theo @prop:anzf-no-low-zero. Tại $s = 1$, hàm $\frac{1}{\zeta(s)}$ có một không điểm, không phải một cực điểm. Vậy $\frac{x^s}{s \, \zeta(s)}$ chỉnh hình trong hình chữ nhật, và tích phân trên cạnh phải bằng tích phân trên ba cạnh còn lại.

- Trên các cạnh ngang, $\frac{1}{\zeta(s)} = O(\log T)$ và $|x^s| \le ex$. Chúng cho $O\big( \frac{x \log T}{T} \big)$.
- Trên cạnh trái, $\frac{1}{\zeta(s)}$ bị chặn với $|t| \le 2$, vì các $s$ này nằm trong một tập compact không chứa không điểm. Với $|t| \ge 2$, nó là $O(\log|t|)$. Cạnh này cho $O\big( x^{\sigma_1} \big( 1 + \int_2^T \frac{\log t}{t} \, dt \big) \big) = O(x^{\sigma_1} \log^2 T)$.

Kết hợp với @exr:anxf-perron-mobius, ta được
$$ M(x) = O\Big( x^{\sigma_1} \log^2 T + \frac{x \log x + x \log T}{T} + 1 \Big) . $$
Bây giờ ta đặt $T = e^{\sqrt{\log x}}$. Với $x \ge 2$, số này lớn hơn $2$, và $\log(T + 2) \le 2 \log T = 2 \sqrt{\log x}$. Vậy $x^{\sigma_1} \le x \exp\big( -\frac c4 \sqrt{\log x} \big)$ và $\frac xT = x \exp( -\sqrt{\log x} )$. Các thừa số $\log x$ được hấp thụ vào hàm mũ, và ta được khẳng định với mỗi hằng số nhỏ hơn $\frac c4$.
:::

::: solution exr:anxf-jump
Theo @eq:anxf-explicit, $f(x) = x - \log 2\pi - \frac12 \log(1 - x^{-2}) - \psi_0(x)$ với $x > 1$. Ba số hạng đầu liên tục. Gọi $g$ là giá trị của chúng tại $p^k$. Hàm $\psi_0$ có giới hạn trái $\psi(p^k) - \log p$, giới hạn phải $\psi(p^k)$, và trung bình của hai số này tại $p^k$. Vậy tại $p^k$, hàm $f$ giảm từ $g - \psi(p^k) + \log p$ xuống $g - \psi(p^k)$, và giá trị của nó ở đó là trung bình của hai số này.

Mỗi tổng riêng là một tổng hữu hạn của các hàm liên tục. Nếu sự hội tụ là đều trên một khoảng quanh $p^k$, thì $f$ sẽ liên tục ở đó. Nhưng $f$ không liên tục.
:::

::: solution exr:anxf-landau-sum
Gọi $T_1 \in [T, T + 1]$ là một độ cao tốt. Mọi không điểm đều có $|\gamma_\rho| > 14$, nên theo định lý thặng dư, tích phân của $\frac{1}{2\pi i} \frac{\zeta'}{\zeta}(s) x^s$ quanh hình chữ nhật bằng $\sum_{0 < \gamma_\rho \le T_1} x^\rho$.

*Cạnh phải.* Trên $\sigma = 2$, chuỗi của $\frac{\zeta'}{\zeta}$ hội tụ đều, và ta được
$$ - \frac{1}{2\pi} \sum_{n = 1}^\infty \Lambda(n) \Big( \frac xn \Big)^2 \int_1^{T_1} \Big( \frac xn \Big)^{it} dt . $$
Số hạng với $n = x$, nếu có, là $-\frac{T_1 - 1}{2\pi} \Lambda(x)$. Với $n \neq x$, tích phân không vượt quá $\frac{2}{|\log(x/n)|}$. Các số này bị chặn khi $x$ cố định, nên tổng của các số hạng khác là $O_x(1)$.

*Cạnh trên và cạnh dưới.* Ở độ cao tốt, $\frac{\zeta'}{\zeta} = O(\log^2 T)$, nên cạnh trên cho $O_x(\log^2 T)$. Cạnh dưới không phụ thuộc vào $T$.

*Cạnh trái.* Trên $s = -1 + it$, ta dùng @eq:anxf-left. Ta phải lấy tích phân của mỗi số hạng nhân với $x^{it}$ trên $[1, T_1]$.

- Hàm cotang bằng một hằng số cộng với $O(e^{-\pi t})$. Cùng với $\log 2\pi$, số hạng này cho $O_x(1)$, vì $\int x^{it} dt$ bị chặn.
- Ta có $-\frac{\zeta'}{\zeta}(2 - it) = \sum \Lambda(n) n^{-2} n^{it}$, và $\int (xn)^{it} dt$ không vượt quá $\frac{2}{\log x}$. Tổng là $O_x(1)$.
- Ta có $\frac{\Gamma'}{\Gamma}(2 - it) = \log(2 - it) + O(\frac1t)$ theo @eq:anzf-digamma. Phần còn lại cho $O(\log T)$. Ta lấy tích phân từng phần với $\log(2 - it) \, x^{it}$. Các số hạng ở biên là $O_x(\log T)$, và tích phân mới không vượt quá $\frac{1}{\log x} \int_1^{T_1} \frac{dt}{t}$.

Vậy cạnh trái cho $O_x(\log T)$. Khi đi từ $T_1$ trở về $T$, ta bỏ $O(\log T)$ số hạng có độ lớn không vượt quá $x$, và $\frac{T_1 - T - 1}{2\pi} \Lambda(x) = O_x(1)$. Như vậy công thức được chứng minh. Với $T = 1000$ và $x = 5$, phần thực của tổng là $-252.1$, còn $-\frac{1000}{2\pi} \log 5 = -256.1$. Với $x = 6$, phần thực này là $4.8$.
:::

::: solution exr:anxf-half-plane
1. Nếu $\psi(x) - x = O(x^\theta)$, thì tích phân trong @eq:anxf-difference-integral hội tụ tuyệt đối và đều trên $\sigma \ge \theta + \varepsilon$ với mỗi $\varepsilon > 0$. Vậy giá trị của nó chỉnh hình với $\sigma > \theta$. Vế trái có một cực điểm tại mỗi không điểm của $\zeta(s)$. Do đó không có không điểm nào với $\sigma > \theta$, và $\Theta \le \theta$.
2. Ta lấy $T = x$ và $\eta = 1 - \Theta$ trong phần 1 của @prop:anxf-region-to-error. Sai số là $O\big( (x^\Theta + 1) \log^2 x \big)$.
3. Theo phần 1, chỉ có thể dùng $\theta \ge \Theta$, và theo phần 2, mọi $\theta > \Theta$ đều dùng được. Ta biết rằng $\frac12 \le \Theta \le 1$. Nhưng tính đến tháng 12 năm 2026, chưa có chứng minh nào đã được bình duyệt cho $\Theta < 1$. Vậy chưa có số $\theta < 1$ nào được chứng minh là dùng được. (@sec:anzr-general nêu một bản thảo tuyên bố $\Theta \le \frac78$. Lời giải này không dùng đến nó.)
:::

::: solution exr:anxf-region-from-error
Ta viết $\psi(u) = u + E(u)$ với $|E(u)| \le K u e^{-c\sqrt{\log u}}$ khi $u \ge 2$. Các hằng số sau đây chỉ phụ thuộc vào $c$ và $K$. Đặt $\tau = |t| + 2$.

1. Các số hạng với $n \le X$ cho không quá $\sum_{n \le X} \frac{\Lambda(n)}{n} = O(\log X)$ theo @eq:ands-mertens-first. Với phần còn lại, phép lấy tổng từng phần cho
$$ \sum_{n > X} \frac{\Lambda(n)}{n^s} = \frac{X^{1 - s}}{s - 1} - \frac{E(X)}{X^s} + s \int_X^\infty \frac{E(u)}{u^{s + 1}} \, du . $$
Số hạng thứ nhất không vượt quá $\frac{1}{|t|}$ và số hạng thứ hai không vượt quá $K$. Trong số hạng cuối, ta đặt $v = \log u$. Nó không vượt quá
$$ |s| \, K \int_{\log X}^\infty e^{-c \sqrt v} \, dv = \frac{2 |s| K}{c} \Big( \sqrt{\log X} + \frac1c \Big) e^{-c \sqrt{\log X}} . $$
Với $\sqrt{\log X} = \frac2c \log \tau$, hàm mũ bằng $\tau^{-2}$, và $|s| \le \tau$. Vậy số hạng cuối là $O\big( \frac{\log \tau}{\tau} \big) = O(1)$. Gộp lại, ta được $O(\log X) = O(\log^2 \tau) = O(\log^2|t|)$.
2. Cho $\rho = \beta_\rho + i\gamma_\rho$ là một không điểm và đặt $s = \sigma + i\gamma_\rho$ với $1 < \sigma \le 2$. Ta lấy phần thực trong @eq:anxf-local-sum. Mọi số hạng $\operatorname{Re} \frac{1}{s - \rho'}$ đều dương, và số hạng của $\rho$ là $\frac{1}{\sigma - \beta_\rho}$. Vậy
$$ \frac{1}{\sigma - \beta_\rho} \le \operatorname{Re} \frac{\zeta'}{\zeta}(s) + O(\log|\gamma_\rho|) \le C \log^2|\gamma_\rho| . $$
Cho $\sigma \to 1$. Khi đó $1 - \beta_\rho \ge \frac{1}{C \log^2|\gamma_\rho|}$.
3. Miền dẫn tới sai số này có độ rộng $\frac{c_0}{\log|\gamma_\rho|}$. Ta chỉ thu lại được $\frac{c'}{\log^2|\gamma_\rho|}$, một độ rộng nhỏ hơn. Nếu ta đưa miền này vào @prop:anxf-region-to-error, thì $\alpha = 2$ cho số mũ $\frac13$ chứ không phải $\frac12$. Vậy con đường trở về này làm mất một phần thông tin.
:::

::: solution exr:anxf-short-gaps
Đặt $m(T) = \frac{T}{2\pi} \log \frac{T}{2\pi e}$. Theo @thm:anxf-riemann-von-mangoldt và @prop:anxf-s-bound, có một số $K$ với $|N(T) - m(T)| \le K \log T$ khi $T \ge 2$. Đạo hàm $m'(T) = \frac{1}{2\pi} \log \frac{T}{2\pi}$ tăng, và với $T \ge 40$, nó ít nhất là $\frac{1}{4\pi} \log T$, vì $40 > 4\pi^2$. Cho $C \ge 2$. Khi đó $\log(T + C) \le \log T + \log C$, và với $T \ge 40$,
$$ N(T + C) - N(T) \ge \frac{C}{4\pi} \log T - K \log T - K \log(T + C) \ge \Big( \frac{C}{4\pi} - 2K \Big) \log T - K \log C . $$
Ta chọn $C \ge 41$ đủ lớn sao cho $\frac{C}{4\pi} - 2K \ge K \log C + 1$. Khi đó vế phải ít nhất là $1$, vì $\log T > 1$. Vậy $(T, T + C]$ chứa một độ cao. Với $0 \le T < 40$, đoạn $[T, T + C]$ chứa độ cao $40.9187$.
:::

::: solution exr:anxf-mean-square
Đặt $U = \log X$ và $g(u) = (\psi(e^u) - e^u) e^{-u/2}$. Ta cần $\frac1U \int_{\log 2}^U g(u)^2 \, du$.

*Công thức.* Với $\log 2 \le u \le U$, @eq:anxf-truncated với $T = X^2$ cho $g(u) = -s(u) + E(u)$ với
$$ s(u) = \sum_{|\gamma_\rho| \le X^2} \frac{e^{i\gamma_\rho u}}{\rho} , \qquad E(u) = O\Big( u e^{-u/2} + X^{-3/2} \log^2 X \Big) . $$
Phần đầu của $E$ chứa các hằng số, lôgarit cuối cùng, số hạng có $\langle x \rangle$ và hiệu giữa $\psi$ và $\psi_0$. Vậy $\int_{\log 2}^U |E(u)|^2 \, du = O(1)$.

*Bình phương của tổng.* Hàm $s(u)$ nhận giá trị thực. Ta viết nó thành một tổng theo các không điểm khác nhau với các thừa số $m_\rho$ và khai triển $s \bar s$. Các cặp gồm hai không điểm bằng nhau cho
$$ (U - \log 2) \sum_{|\gamma_\rho| \le X^2} \frac{m_\rho^2}{|\rho|^2} . $$
Chuỗi theo mọi không điểm hội tụ, vì $m_\rho = O(\log|\gamma_\rho|)$ theo @lem:anxf-unit-interval. Với hai không điểm khác nhau, $\big| \int_{\log 2}^U e^{i(\gamma_\rho - \gamma_{\rho'})u} \, du \big| \le \min\big( U, \frac{2}{|\gamma_\rho - \gamma_{\rho'}|} \big)$. Vậy sau khi chia cho $U$, các cặp khác đóng góp không quá
$$ \sum_{\rho \neq \rho'} \frac{m_\rho m_{\rho'}}{|\rho \rho'|} \min\Big( 1, \frac{2}{U |\gamma_\rho - \gamma_{\rho'}|} \Big) . $$

*Tổng này tiến tới $0$.* Với $U \ge 1$, mỗi số hạng không vượt quá giá trị của nó tại $U = 1$. Ta chứng minh rằng chuỗi tại $U = 1$ hội tụ. Ta cố định $\rho$ với độ cao $\gamma_\rho$. Có $O(\log n)$ không điểm với $n \le |\gamma_{\rho'}| < n + 1$. Các số hạng ứng với các không điểm có $|\gamma_{\rho'} - \gamma_\rho| \le \frac12 |\gamma_\rho|$ có tổng là $O\big( \frac{\log|\gamma_\rho|}{|\gamma_\rho|} \sum_{j \le |\gamma_\rho|} \frac1j \big)$. Các số hạng ứng với các không điểm thấp hơn hoặc ở phía bên kia trục thực có tổng không vượt quá cỡ này, và các số hạng ứng với các không điểm cao hơn có tổng là $O\big( \sum_{n > |\gamma_\rho|} \frac{\log n}{n^2} \big)$. Vậy tổng theo $\rho'$ là $O\big( \frac{\log^2|\gamma_\rho|}{|\gamma_\rho|} \big)$, và $\sum_\rho \frac{\log^2|\gamma_\rho|}{|\gamma_\rho|^2}$ hội tụ.

Bây giờ cho $\varepsilon > 0$. Có hữu hạn số hạng của chuỗi tại $U = 1$ mà tổng của chúng khác tổng của cả chuỗi một lượng nhỏ hơn $\varepsilon$. Trong tổng với $U$, mỗi số hạng trong hữu hạn số hạng này tiến tới $0$ khi $U \to \infty$. Vậy cả tổng nhỏ hơn $2\varepsilon$ khi $U$ lớn.

*Kết thúc.* Vậy $\frac1U \int |s|^2 \, du$ tiến tới $\sum \frac{m_\rho^2}{|\rho|^2}$. Theo bất đẳng thức Cauchy-Schwarz, số hạng chéo $\frac2U \int |s E| \, du$ là $O\big( \frac{1}{\sqrt U} \big)$. Nếu mọi không điểm đều đơn, thì giới hạn là $0.0462$ theo @exr:anxf-square-sum. Sự hội tụ chậm: với $X = 10^6$, trung bình vẫn còn là $0.156$, vì các $x$ nhỏ thêm một lượng bị chặn vào tích phân.
:::

::: solution exr:anxf-von-mangoldt
Ghi chú để đọc. Có một bài trình bày bằng tiếng Anh trong [@edwards1974, Chương 3].

1. Từ bài báo năm 1893 của Hadamard, ông lấy công thức viết $\xi(s)$ thành tích theo các không điểm, và cùng với nó là sự hội tụ của $\sum |\rho|^{-2}$. Ông chứng minh rằng số các không điểm với $T \le \gamma_\rho \le T + 1$ là $O(\log T)$. Đây là @lem:anxf-unit-interval, với cùng một ý tưởng: phần thực của tổng theo các không điểm tại $\sigma = 2$.
2. Ông không dịch đường lấy tích phân sang trái qua các không điểm. Ông thay tổng theo các không điểm của $\frac{\zeta'}{\zeta}(s)$ vào tích phân và lấy tích phân từng số hạng. Số hạng $\frac{1}{s - \rho} + \frac1\rho = \frac{s}{\rho(s - \rho)}$ cho $\frac{x^\rho}{\rho}$ theo tích phân của @lem:anxf-perron-kernel với $s - \rho$ thay cho $s$. Phần khó là việc đổi thứ tự của tổng và giới hạn $T \to \infty$, và ở đó ông cần số các không điểm trong các khoảng ngắn. Chứng minh trong chương này cũng cần số đó cho các độ cao tốt. Nó cho ngay một số hạng sai số với mỗi $T$.
3. Cũng bằng cách đó, ta được một công thức cho $\sum_{n \le x} \Lambda(n) n^{-r}$ với một tham số $r \ge 0$, $r \neq 1$. Các số hạng là $\frac{x^{1 - r}}{1 - r}$, $-\frac{x^{\rho - r}}{\rho - r}$, $\frac{x^{-2k - r}}{2k + r}$ và $-\frac{\zeta'}{\zeta}(r)$. Bây giờ $\int_0^\infty n^{-r} \, dr = \frac{1}{\log n}$. Vậy tích phân theo $r$ biến vế trái thành $\sum_{n \le x} \frac{\Lambda(n)}{\log n}$, một tổng đếm mỗi lũy thừa nguyên tố $p^k$ với trọng số $\frac1k$. Các số hạng ở vế phải trở thành các tích phân lôgarit của Riemann. Sau đó số các số nguyên tố suy ra bằng phép nghịch đảo Möbius.
:::

::: solution exr:anxf-compute
Hàm `PsiFromZeros` trong `examples/T3/explicit/psi.go` tính tổng này, và `Heights` trong `zeros.go` tìm các không điểm. Nhóm $300$ không điểm đầu tiên có độ cao tới $541.8$. Trong thư mục `examples`, chạy:

```sh
go test -count=1 -timeout 30m -v -run TestExerciseCompute ./T3/explicit -args -long
```

Sai số lớn nhất là $4.945$, tại $x = 823.1$. Điểm này nằm bên phải số nguyên tố $823$ và cách nó $0.1$, và riêng $\frac12 \log 823 = 3.36$ đã là một nửa của bước nhảy. Ở khoảng cách ít nhất là $\frac12$ tới mọi lũy thừa nguyên tố, sai số lớn nhất là $4.017$, tại $x = 823.5$. Ở đó $\frac xT = 1.52$. Vậy độ phân giải $\frac xT$ lớn hơn $\frac12$, và tổng với $300$ cặp vẫn thấy bước nhảy tại $823$ như một đoạn dốc. Với $x \le 100$, khi $\frac xT < 0.19$, sai số lớn nhất ở khoảng cách này là $0.486$.
:::

::: solution exr:anxf-lean
Hình chữ nhật là tích của hai đoạn đóng, nên nó compact. Tập các không điểm trong nó là giao với `riemannZetaZeros`. Số $N(T)$ đếm một phần của tập hữu hạn này, với các cấp hữu hạn.

```lean
import Mathlib

open Complex

theorem finite_zeros_in_rectangle (T : ℝ) :
    {s : ℂ | riemannZeta s = 0 ∧ 0 ≤ s.re ∧ s.re ≤ 1 ∧ |s.im| ≤ T}.Finite := by
  have hK : IsCompact (Set.Icc (0 : ℝ) 1 ×ℂ Set.Icc (-T) T) :=
    isCompact_Icc.reProdIm isCompact_Icc
  refine hK.inter_riemannZetaZeros_finite.subset ?_
  rintro s ⟨hs, h0, h1, ht⟩
  exact ⟨⟨⟨h0, h1⟩, abs_le.mp ht⟩, hs⟩
```
:::
