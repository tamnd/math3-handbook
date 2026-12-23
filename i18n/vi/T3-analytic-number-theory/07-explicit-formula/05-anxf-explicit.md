---
title: "Công thức tường minh"
source: content/T3-analytic-number-theory/07-explicit-formula/05-anxf-explicit.md
source_hash: "8185e05f"
translator: agent
reviewed_by: ""
---

Bây giờ ta đã có mọi phần cần thiết. Hàm mà ta lấy tích phân là
$$ G(s) = -\frac{\zeta'}{\zeta}(s) \, \frac{x^s}{s} . $$
Ta tìm các cực điểm của nó. Tại $s = 1$, hàm $-\frac{\zeta'}{\zeta}$ có thặng dư $1$, nên $G$ có thặng dư $x$. Tại một không điểm $\rho$ cấp $m$, hàm $-\frac{\zeta'}{\zeta}$ có thặng dư $-m$. Vậy $G$ có thặng dư $-m \frac{x^\rho}{\rho}$, tức là $-\frac{x^\rho}{\rho}$ cho mỗi lần trong $m$ lần lặp lại của $\rho$. Tại $s = 0$, thặng dư là $-\frac{\zeta'}{\zeta}(0) = -\log 2\pi$ theo @prop:anzf-zeta-prime-zero. Không điểm tầm thường $-2k$ cho $\frac{x^{-2k}}{2k}$, và
$$ \sum_{k = 1}^\infty \frac{x^{-2k}}{2k} = -\tfrac12 \log\Big( 1 - \frac{1}{x^2} \Big) \qquad (x > 1) . $$
Tổng của mọi thặng dư chính là vế phải của công thức. Trong @fig:anxf-rectangle, chu tuyến dịch sang trái và vượt qua các cực điểm.

::: figure fig:anxf-rectangle {fig=t3-anxf-rectangle width=0.72}
Chu tuyến trong chứng minh. Tích phân Perron chạy dọc theo cạnh phải tại $\sigma = b$. Hình chữ nhật chứa cực điểm tại $1$, điểm $0$, các không điểm tầm thường đầu tiên và các không điểm không tầm thường ở dưới độ cao $T_1$ (các chấm). Cạnh trái của nó dịch sang trái.
:::

::: theorem thm:anxf-explicit (Công thức tường minh)
1. Với $x > 1$,
$$ \psi_0(x) = x - \lim_{T \to \infty} \sum_{|\gamma_\rho| \le T} \frac{x^\rho}{\rho} - \log 2\pi - \tfrac12 \log\Big( 1 - \frac{1}{x^2} \Big) . $$ {#eq:anxf-explicit}
2. Với $x \ge 2$, $T \ge 2$ và một hằng số tuyệt đối,
$$ \psi_0(x) = x - \sum_{|\gamma_\rho| \le T} \frac{x^\rho}{\rho} - \log 2\pi - \tfrac12 \log\Big( 1 - \frac{1}{x^2} \Big) + O\Big( \frac{x \log^2 (xT)}{T} + \log x \, \min\Big( 1, \frac{x}{T \langle x \rangle} \Big) \Big) . $$ {#eq:anxf-truncated}

Ở đây $\langle x \rangle$ là khoảng cách từ $x$ tới lũy thừa nguyên tố gần nhất khác $x$, và các tổng tính mỗi không điểm theo cấp của nó.
:::

::: proof
Ta chứng minh phần 2 trước. Kế hoạch: lấy một độ cao tốt $T_1$ gần $T$, dịch tích phân trong công thức Perron sang trái, rồi cuối cùng đi từ $T_1$ trở về $T$.

*Bước 1: công thức Perron.* Gọi $T_1 \in [T, T + 1]$ là một độ cao tốt (@lem:anxf-good-heights), và đặt $b = 1 + \frac{1}{\log x}$. Theo @ex:anxf-psi-perron, $\psi_0(x)$ bằng $\frac{1}{2\pi i}$ nhân với tích phân của $G(s)$ từ $b - iT_1$ đến $b + iT_1$, với sai số @eq:anxf-psi-perron. Sai số này ứng với $T_1$ không lớn hơn sai số ứng với $T$.

*Bước 2: hình chữ nhật.* Cho $U$ là một số nguyên dương lẻ. Hình chữ nhật với $-U \le \sigma \le b$ và $|t| \le T_1$ không có cực điểm nào trên biên. Theo định lý thặng dư, tích phân bằng tổng của các thặng dư ở bên trong cộng với các tích phân trên ba cạnh còn lại.

*Bước 3: cạnh trái.* Trên $\sigma = -U$, phần 2 của @lem:anxf-good-heights cho $G(s) = O\big( x^{-U} \, \frac{\log(U + T_1)}{U} \big)$. Độ dài của cạnh này là $2T_1$, nên tích phân trên nó tiến tới $0$ khi $U \to \infty$.

*Bước 4: các cạnh ngang.* Với $-1 \le \sigma \le b$, ta có $\frac{\zeta'}{\zeta} = O(\log^2 T)$ và $|s| \ge T$. Phần này cho
$$ O\Big( \frac{\log^2 T}{T} \int_{-\infty}^b x^\sigma \, d\sigma \Big) = O\Big( \frac{x \log^2 T}{T \log x} \Big) . $$
Với $\sigma \le -1$, ta có $\frac{\zeta'}{\zeta}(s) \cdot \frac1s = O\big( \frac{\log 2|s|}{|s|} \big) = O\big( \frac{\log 2T}{T} \big)$, và tích phân của $x^\sigma$ trên phần này không vượt quá $\frac{1}{x \log x}$. Cả hai đều là $O\big( \frac{x \log^2 (xT)}{T} \big)$.

*Bước 5: từ $T_1$ về $T$.* Cho tới đây, tổng chạy trên $|\gamma_\rho| \le T_1$. Theo @lem:anxf-unit-interval, có $O(\log T)$ không điểm với $T < |\gamma_\rho| \le T_1$. Với mỗi không điểm đó, $|\frac{x^\rho}{\rho}| \le \frac xT$. Ta bỏ chúng với cái giá là $O\big( \frac{x \log T}{T} \big)$. Như vậy phần 2 được chứng minh.

*Phần 1.* Với $x \ge 2$, ta cho $T \to \infty$ trong phần 2. Với $1 < x < 2$, ta dùng các bước tương tự với $b = 2$. Theo @eq:anxf-perron-limit, sai số trong công thức Perron tiến tới $0$ với $x$ cố định này. Các sai số khác là $O_x\big( \frac{\log^2 T}{T} \big)$, với các hằng số phụ thuộc vào $x$, và chúng cũng tiến tới $0$.
:::

Công thức @eq:anxf-explicit là **công thức tường minh của Riemann** cho $\psi$. Tổng theo các không điểm chỉ hội tụ dưới dạng giới hạn theo $|\gamma_\rho| \le T$, vì $\sum \frac{1}{|\rho|}$ phân kỳ. Với $x \ge 2$, lôgarit cuối cùng nhỏ. Nhưng khi $x \to 1$, nó tiến tới vô cực, trong khi $\psi_0(x) = 0$. Vậy ở gần $1$, tổng theo các không điểm lớn, mặc dù nó hội tụ.

Với hầu hết các ứng dụng, một dạng ngắn hơn là đủ. Nếu $2 \le T \le x$, thì $\log^2(xT) \le 4 \log^2 x$ và $\log x = O\big( \frac{x \log^2 x}{T} \big)$. Vì thế ba số hạng cuối và hiệu giữa $\psi$ và $\psi_0$ được gộp vào sai số:
$$ \psi(x) = x - \sum_{|\gamma_\rho| \le T} \frac{x^\rho}{\rho} + O\Big( \frac{x \log^2 x}{T} \Big) \qquad (2 \le T \le x) . $$ {#eq:anxf-short}

::: example ex:anxf-table (Các số nguyên tố từ các không điểm)
Bảng sau so sánh $\psi_0(x)$ với vế phải của @eq:anxf-explicit, trong đó tổng có $0$, $10$, $50$, $100$ hoặc $300$ cặp không điểm.

| $x$ | $\psi_0(x)$ | $0$ | $10$ | $50$ | $100$ | $300$ |
| --- | --- | --- | --- | --- | --- | --- |
| $20.5$ | $19.2657$ | $18.6633$ | $19.6556$ | $19.2796$ | $19.2207$ | $19.3076$ |
| $50.5$ | $49.4854$ | $48.6623$ | $49.4732$ | $49.6667$ | $49.5254$ | $49.4545$ |
| $97$ | $91.7580$ | $95.1622$ | $91.6581$ | $91.8562$ | $91.4911$ | $91.7902$ |
| $100.5$ | $94.0453$ | $98.6622$ | $95.7762$ | $94.9050$ | $95.0093$ | $93.7825$ |
| $1000.5$ | $996.6809$ | $998.6621$ | $997.7695$ | $994.7328$ | $994.3099$ | $996.7927$ |

Số $97$ là số nguyên tố, và ở đó công thức cho điểm giữa của bước nhảy, $\psi(97) - \frac12 \log 97$. Sai số không giảm đều đặn, vì sự hội tụ không tuyệt đối. Tại $100.5$, sai số lớn hơn tại $97$: số nguyên tố $101$ cách $x$ một khoảng $0.5$, và $\frac xT$ là $0.19$ với $300$ cặp ($T = 542$).
:::

## Gần một bước nhảy

Mỗi tổng riêng là một hàm liên tục của $x$, còn giới hạn có các bước nhảy. Vì thế các tổng riêng không thể hội tụ đều ở gần một lũy thừa nguyên tố. Trong @fig:anxf-gibbs, các tổng riêng vọt quá mức ở gần $x = 23$. Vùng này hẹp dần như $\frac xT$, nhưng phần vọt quá không biến mất. Trên một đoạn $[x_1, x_2]$ với $x_1 \ge 2$ không chứa lũy thừa nguyên tố nào, các tổng riêng hội tụ đều theo @eq:anxf-truncated.

::: figure fig:anxf-gibbs {fig=t3-anxf-gibbs width=0.95}
Vế phải của @eq:anxf-explicit ở gần số nguyên tố $23$ với $30$ cặp (chấm chấm), $100$ cặp (nét đứt) và $300$ cặp (nét liền). Đường mảnh màu đen là $\psi(x)$. Mọi đường cong đều đi qua gần điểm giữa của bước nhảy, được đánh dấu bằng một chấm.
:::

## Dạng trơn

Với một trọng số trơn, mọi câu hỏi về sự hội tụ đều biến mất.

::: theorem thm:anxf-smooth (Công thức tường minh dạng trơn)
Cho $w$ là một trọng số thuộc lớp $C^2$ có giá trong $[A, B]$, với $0 < A < B$, và cho $W$ là biến đổi Mellin @eq:anxf-mellin của nó.

1. Tổng $\sum_\rho W(\rho)$ hội tụ tuyệt đối, và
$$ \sum_{n = 1}^\infty \Lambda(n) \, w(n) = W(1) - \sum_\rho W(\rho) - \frac{1}{2\pi i} \int_{-1 - i\infty}^{-1 + i\infty} \frac{\zeta'}{\zeta}(s) \, W(s) \, ds . $$ {#eq:anxf-smooth}
2. Nếu $A > 1$, thì số hạng cuối, kể cả dấu của nó, là
$$ - \sum_{k = 1}^\infty W(-2k) = - \int_A^B \frac{w(u)}{u (u^2 - 1)} \, du . $$ {#eq:anxf-smooth-trivial}
:::

::: proof
Theo @prop:anxf-mellin-inversion, có một hằng số $C_w$ với $|W(s)| \le \frac{C_w}{|s(s + 1)|}$ khi $-1 \le \sigma \le 2$. Khi $0 < \sigma < 1$, cận này không vượt quá $\frac{C_w}{|s|^2}$. Vì $\sum |\rho|^{-2} < \infty$ (@thm:anzf-product), tổng theo các không điểm hội tụ tuyệt đối.

*Phần 1.* Theo @eq:anxf-smooth-perron với $c = 2$, vế trái là $\frac{1}{2\pi i} \int -\frac{\zeta'}{\zeta}(s) W(s) \, ds$ trên đường thẳng $\sigma = 2$. Ta dịch đường thẳng này tới $\sigma = -1$ dọc theo các đoạn ngang ở các độ cao tốt $\pm T_1$. Các đoạn này cho $O\big( \frac{\log^2 T_1}{T_1^2} \big)$, và đại lượng này tiến tới $0$. Các thặng dư là $W(1)$ tại $s = 1$ và $-W(\rho)$ tại các không điểm. Tại $s = 0$ không có cực điểm, vì $W$ là hàm nguyên. Trên $\sigma = -1$, ta có $\frac{\zeta'}{\zeta}(s) = O(\log 2|s|)$ theo @lem:anxf-good-heights, nên tích phân ở đó hội tụ tuyệt đối.

*Phần 2.* Bây giờ ta dịch đường thẳng tiếp tới $\sigma = -U$ với $U$ lẻ. Thặng dư của $-\frac{\zeta'}{\zeta} W$ tại $-2k$ là $-W(-2k)$. Theo @eq:anxf-mellin, hằng số $C(-U)$ không vượt quá $A^{-U} \int |w''(u)| \, u \, du$. Vậy với $A > 1$, tích phân trên $\sigma = -U$ tiến tới $0$. Cuối cùng, $\sum_k W(-2k) = \int w(u) \sum_k u^{-2k - 1} \, du$, và chuỗi cấp số nhân này bằng $\frac{1}{u (u^2 - 1)}$.
:::

::: example ex:anxf-bump (Một phép đếm trơn các lũy thừa nguyên tố)
Đặt $w(u) = \big( \frac{4 (u - 50)(150 - u)}{100^2} \big)^3$ trên $[50, 150]$ và $w(u) = 0$ ở ngoài đoạn này. Trọng số này thuộc lớp $C^2$, nó bằng $1$ tại $u = 100$, và $W(1) = \int w = \frac{320}{7} = 45.7143$. Các không điểm tầm thường chỉ cho $-0.0001$.

| số cặp không điểm | $0$ | $1$ | $2$ | $3$ | $10$ | $30$ |
| --- | --- | --- | --- | --- | --- | --- |
| vế phải của @eq:anxf-smooth | $45.7142$ | $46.2573$ | $46.1183$ | $46.0630$ | $46.1066$ | $46.1137$ |

Vế trái, một tổng theo các lũy thừa nguyên tố từ $53$ đến $149$, là $46.1143$. Ba cặp là đủ cho một chữ số thập phân, và $30$ cặp là đủ cho ba chữ số. Cái giá phải trả là ta không còn thấy từng số nguyên tố riêng lẻ.
:::

::: check chk:anxf-explicit
1. Viết @eq:anxf-explicit tại $x = 6$ và tại $x = 7$. Vế trái là gì?
2. Hai người đọc dùng công thức tại $x = 100.5$, một người với $T = 50$ và một người với $T = 5000$. Ai có thể thấy rằng $101$ lớn hơn $100.5$?
3. Chứng minh của @thm:anxf-smooth dùng giả thiết $w$ có hai đạo hàm ở chỗ nào?
:::
