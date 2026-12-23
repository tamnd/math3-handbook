---
title: "Các dạng tương đương"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/02-anrh-equivalents.md
source_hash: "a501f226"
translator: agent
reviewed_by: ""
---

Với mỗi số $n \le x$ không chia hết cho bình phương nào lớn hơn 1, ta cộng $+1$ nếu số đó có một số chẵn thừa số nguyên tố, và cộng $-1$ nếu có một số lẻ thừa số nguyên tố. Tổng này là [[mertens-function|hàm Mertens]] $M(x)$ trong @def:anpt-mertens-function. Chẳng hạn $M(10) = -1$.

| $x$ | $M(x)$ | giá trị lớn nhất của $\lvert M(n) \rvert$ với $n \le x$ | $\sqrt x$ |
| --- | --- | --- | --- |
| $10^3$ | 2 | 12 | 31.6 |
| $10^4$ | $-23$ | 43 | 100 |
| $10^5$ | $-48$ | 132 | 316.2 |
| $10^6$ | 212 | 368 | 1000 |

Trong @fig:anrh-mertens, thương $\frac{M(x)}{\sqrt x}$ luôn nằm giữa $-1$ và $1$. Giả thuyết Riemann là một khẳng định về độ lớn của $M(x)$.

::: figure fig:anrh-mertens {fig=t3-anrh-mertens width=0.95}
Thương $\frac{M(x)}{\sqrt x}$ với $1 \le x \le 10^6$ trên một trục lôgarit. Hai đường nét đứt nằm ở $1$ và $-1$.
:::

## Lôgarit của zeta dưới giả thuyết

Một chiều của chứng minh cần một cận cho $\frac1\zeta$ ở bên phải đường tới hạn. Công cụ là một định lý về tính lồi cho ba đường tròn.

::: lemma lem:anrh-three-circles (Định lý ba đường tròn Hadamard)
Cho $0 < r_1 < r_2 < r_3$, và cho $f$ chỉnh hình trên một tập mở chứa đĩa $|z - a| \le r_3$. Gọi $M_j$ là giá trị lớn nhất của $|f|$ trên đường tròn $|z - a| = r_j$. Khi đó ta có
$$ M_2 \le M_1^{1 - \lambda} M_3^\lambda , \qquad \lambda = \frac{\log(r_2 / r_1)}{\log(r_3 / r_1)} . $$ {#eq:anrh-three-circles}
:::

::: proof
Ta có thể giả sử $a = 0$ và $f$ không phải là hàm không. Cho $p$ và $q > 0$ là các số nguyên. Hàm $z^p f(z)^q$ chỉnh hình với $r_1 \le |z| \le r_3$, và môđun của nó đạt giá trị lớn nhất trên biên (@cor:cif-maximum-boundary). Trên đường tròn $|z| = r_j$, môđun lớn nhất là $r_j^p M_j^q$. Với $\alpha = \frac pq$, điều này cho $r_2^\alpha M_2 \le \max( r_1^\alpha M_1 , \, r_3^\alpha M_3 )$. Cả hai vế đều liên tục theo $\alpha$, nên bất đẳng thức đúng với mọi số thực $\alpha$. Ta chọn $\alpha$ sao cho $r_1^\alpha M_1 = r_3^\alpha M_3$. Khi đó $\big( \frac{r_3}{r_1} \big)^\alpha = \frac{M_1}{M_3}$, và $M_2 \le M_1 \big( \frac{r_2}{r_1} \big)^{-\alpha} = M_1 \big( \frac{r_3}{r_1} \big)^{-\alpha\lambda} = M_1^{1 - \lambda} M_3^\lambda$.
:::

Dưới giả thuyết Riemann, $\zeta$ không có không điểm và không có cực điểm với $\sigma > \frac12$, $t > 0$. Vậy $\log \zeta(s)$ có một nhánh chỉnh hình ở đó (@cor:cint-log-simply-connected). Ta lấy nhánh thỏa mãn @eq:gz-log-zeta với $\sigma > 1$.

::: lemma lem:anrh-log-zeta (Lôgarit của zeta dưới giả thuyết)
Ta thừa nhận giả thuyết Riemann và cho $0 < \delta \le \frac14$. Khi đó tồn tại các hằng số $C_\delta$ và $t_\delta$ sao cho với $\sigma \ge \frac12 + 2\delta$ và $t \ge t_\delta$, ta có
$$ |\log \zeta(\sigma + it)| \le C_\delta (\log t)^{1 - \delta} . $$ {#eq:anrh-log-zeta}
Do đó với mỗi $\varepsilon > 0$ và $\sigma_0 > \frac12$, cả $\zeta(s)$ và $\frac{1}{\zeta(s)}$ đều là $O_{\varepsilon, \sigma_0}(|t|^\varepsilon)$ khi $\sigma \ge \sigma_0$ và $|t| \ge 1$.
:::

::: proof
*Bước 1: cận $O(\log t)$.* Cho $t \ge 4$. Trên đĩa có tâm $2 + it$ và bán kính $R = \frac32 - \frac\delta2$, phần thực $\log |\zeta|$ của $\log \zeta$ không vượt quá $A \log t$ (@cor:anzf-polynomial-growth). Tại tâm ta có $|\log \zeta(2 + it)| \le \log \zeta(2) < \frac12$. Theo @lem:anzr-borel-caratheodory với $r = \frac32 - \delta$, tồn tại một hằng số tuyệt đối $C$ với
$$ |\log \zeta(\sigma + it)| \le \frac C\delta \log t \qquad \big( \sigma \ge \tfrac12 + \delta , \ t \ge 4 \big) . $$ {#eq:anrh-log-zeta-first}
Với $\sigma > 2$, vế trái nhỏ hơn $\frac12$.

*Bước 2: ba đường tròn.* Với $\sigma \ge 1 + \delta$, ta có $|\log \zeta(s)| \le \log \zeta(1 + \delta)$, một hằng số. Bây giờ cho $\frac12 + 2\delta \le \sigma < 1 + \delta$. Ta lấy một số thực $\sigma_1 > 2$ và các đường tròn quanh $\sigma_1 + it$ với bán kính $r_1 = \sigma_1 - 1 - \delta$, $r_2 = \sigma_1 - \sigma$ và $r_3 = \sigma_1 - \frac12 - \delta$. Trên đường tròn thứ nhất, các phần thực ít nhất là $1 + \delta$, nên $M_1 \le \log \zeta(1 + \delta)$. Trên đường tròn thứ ba, chúng ít nhất là $\frac12 + \delta$. Với $t \ge 4 + \sigma_1$, điều này cho $M_3 \le \frac C\delta \log 2t$. Điểm $\sigma + it$ nằm trên đường tròn thứ hai.

*Bước 3: cho tâm tiến sang phải.* Ta có $\lambda = \frac{\log(1 + (1 + \delta - \sigma)/r_1)}{\log(1 + 1/(2 r_1))}$, và số này giảm theo $\sigma$. Khi $\sigma_1 \to \infty$, nó tiến tới $2(1 + \delta - \sigma) \le 1 - 2\delta$. Vậy ta có thể cố định $\sigma_1$, chỉ phụ thuộc vào $\delta$, sao cho $\lambda \le 1 - \delta$ với mọi $\sigma$ trong miền đang xét. Theo @lem:anrh-three-circles, ta có $M_2 \le C_\delta (\log t)^{1 - \delta}$.

*Bước 4: zeta và nghịch đảo của nó.* Lấy $\delta \le \frac12 (\sigma_0 - \frac12)$. Với $t$ lớn, cận @eq:anrh-log-zeta nhỏ hơn $\varepsilon \log t$, nên $\log |\zeta|$ và $-\log |\zeta|$ cũng vậy. Trong một miền bị chặn của $t$, cả hai hàm đều bị chặn. Với $t < 0$, ta dùng $\zeta(\bar s) = \overline{\zeta(s)}$.
:::

## Hàm Möbius

::: theorem thm:anrh-mobius (Littlewood)
Giả thuyết Riemann đúng khi và chỉ khi với mọi $\varepsilon > 0$, ta có
$$ M(x) = O_\varepsilon( x^{1/2 + \varepsilon} ) \qquad (x \ge 1) . $$ {#eq:anrh-mobius}
:::

::: proof
*Từ cận tới giả thuyết.* Giả sử @eq:anrh-mobius đúng, và cho $\sigma > \frac12$. Theo @thm:ands-partial-summation, tổng $\sum_{n \le x} \mu(n) n^{-s}$ bằng $M(x) x^{-s} + s \int_1^x M(u) u^{-s - 1} \, du$. Với $\varepsilon < \sigma - \frac12$, số hạng thứ nhất tiến tới $0$ và tích phân hội tụ. Vậy $F(s) = \sum \mu(n) n^{-s}$ chỉnh hình với $\sigma > \frac12$ (@thm:ands-convergence). Với $\sigma > 1$, ta có $F(s) \zeta(s) = 1$ theo @eq:ands-mu-lambda, và theo @thm:cif-identity, đẳng thức này đúng với mọi $s \neq 1$ có $\sigma > \frac12$. Vậy $\zeta$ không có không điểm nào ở đó. Theo tính đối xứng $\rho \mapsto 1 - \rho$, mọi không điểm không tầm thường đều có $\sigma = \frac12$.

*Từ giả thuyết tới cận.* Cho $0 < \varepsilon \le \frac14$. Ta có thể giả sử $x > 2$ là một nửa của một số nguyên lẻ. Lấy $b = 1 + \frac{1}{\log x}$ và $T = x$ trong công thức Perron @eq:anxf-perron-clean cho các số $\mu(n)$. Cả hai số hạng sai số đều là $O(\log x)$, nên ta có
$$ M(x) = \frac{1}{2\pi i} \int_{b - ix}^{b + ix} \frac{x^s}{s \, \zeta(s)} \, ds + O(\log x) . $$
Dưới giả thuyết, hàm dưới dấu tích phân chỉnh hình với $\sigma > \frac12$, vì $\frac1\zeta$ có một không điểm tại $s = 1$. Ta dời đường lấy tích phân tới $\sigma = \frac12 + \varepsilon$. Theo @lem:anrh-log-zeta, ta có $\frac{1}{\zeta(s)} = O_\varepsilon(1 + |t|^\varepsilon)$ trên đường mới và giữa hai đường. Các cạnh nằm ngang cho $O_\varepsilon(x^\varepsilon)$. Cạnh thẳng đứng mới cho $O_\varepsilon( x^{1/2 + \varepsilon} ( 1 + \int_1^x t^{\varepsilon - 1} dt ) ) = O_\varepsilon(x^{1/2 + 2\varepsilon})$. Đây là @eq:anrh-mobius với $2\varepsilon$ thay cho $\varepsilon$.
:::

Năm 1912, Littlewood tìm ra chiều khó của định lý [@littlewood1912].

## Các số nguyên tố và bội chung nhỏ nhất

::: corollary cor:anrh-equivalents (Bốn khẳng định tương đương)
Các khẳng định sau tương đương với nhau.

1. Giả thuyết Riemann.
2. $\psi(x) = x + O(\sqrt x \log^2 x)$ với $x \ge 2$.
3. $\pi(x) = \operatorname{li}(x) + O(\sqrt x \log x)$ với $x \ge 2$.
4. $\log \operatorname{lcm}(1, 2, \dots, n) = n + O(\sqrt n \log^2 n)$ với các số nguyên $n \ge 2$.

Ta có thể thay các số hạng sai số bằng $O_\varepsilon(x^{1/2 + \varepsilon})$, hoặc $O_\varepsilon(n^{1/2 + \varepsilon})$, với mọi $\varepsilon > 0$.
:::

::: proof
@thm:anxf-rh-error nói rằng các phần 1, 2 và dạng yếu của phần 2 tương đương với nhau, và chúng kéo theo phần 3. Bây giờ giả sử $\pi(x) = \operatorname{li}(x) + E(x)$ trong đó $E(x) = O_\varepsilon(x^{1/2 + \varepsilon})$ với mọi $\varepsilon > 0$. Phép lấy tổng từng phần và phép lấy tích phân từng phần cho
$$ \theta(x) = \pi(x) \log x - \int_2^x \frac{\pi(u)}{u} \, du , \qquad x - 2 = \operatorname{li}(x) \log x - \int_2^x \frac{\operatorname{li}(u)}{u} \, du . $$
Ta trừ hai đẳng thức. Khi đó $\theta(x) - x + 2 = E(x) \log x - \int_2^x \frac{E(u)}{u} \, du = O_\varepsilon(x^{1/2 + 2\varepsilon})$. Vì $\psi(x) - \theta(x) = O(\sqrt x)$ theo @eq:anpt-psi-theta, đây là dạng yếu của phần 2. Phần 4 là một dạng của phần 2, vì $\psi(n) = \log \operatorname{lcm}(1, \dots, n)$ (@exr:cheb-lcm). Ta dành điều này cho @exr:anrh-lcm.
:::

## Hai bất đẳng thức cho tổng các ước

Gọi $\sigma(n)$ là tổng các ước của $n$, và đặt $H_n = \sum_{k \le n} \frac1k$. Năm 1984, Robin chứng minh rằng giả thuyết Riemann đúng khi và chỉ khi
$$ \sigma(n) < e^\gamma \, n \log\log n \qquad \text{với mọi } n > 5040 $$ {#eq:anrh-robin}
[@robin1984]. Tới $10^6$, bất đẳng thức này sai với 26 số $n \ge 3$, và hai số cuối là 2520 và 5040.

::: example ex:anrh-robin (Ngoại lệ cuối cùng)
Ta có $5040 = 2^4 \cdot 3^2 \cdot 5 \cdot 7$ và $\sigma(5040) = 31 \cdot 13 \cdot 6 \cdot 8 = 19344$. Vế phải của @eq:anrh-robin chỉ là 19237.1.
:::

Năm 2002, Lagarias tìm được một dạng không có ngoại lệ. Giả thuyết Riemann đúng khi và chỉ khi
$$ \sigma(n) \le H_n + e^{H_n} \log H_n \qquad \text{với mọi } n \ge 1 , $$ {#eq:anrh-lagarias}
và khi đó dấu bằng chỉ xảy ra với $n = 1$ [@lagarias2002]. Không có ngoại lệ nào tới $10^6$.

## Một giả thuyết quá mạnh

Mertens phỏng đoán rằng $|M(x)| < \sqrt x$ với mọi $x > 1$. Theo @thm:anrh-mobius, điều này sẽ kéo theo giả thuyết Riemann. Nhưng năm 1985, Odlyzko và te Riele chứng minh rằng giả thuyết này sai:
$$ \limsup_{x \to \infty} \frac{M(x)}{\sqrt x} > 1.06 , \qquad \liminf_{x \to \infty} \frac{M(x)}{\sqrt x} < -1.009 $$ {#eq:anrh-mertens-false}
[@odlyzkoteriele1985]. Chứng minh của họ không cho một $x$ tường minh nào với $|M(x)| \ge \sqrt x$.

::: check chk:anrh-equivalents
1. Vì sao $M(x) = O(\sqrt x)$ kéo theo rằng mọi không điểm trên đường tới hạn đều là không điểm đơn? Hãy xét $\frac{1}{s \, \zeta(s)} = \int_1^\infty M(x) x^{-s - 1} dx$ ở gần một không điểm.
2. Trong chứng minh của @thm:anrh-mobius, bước nào hỏng nếu ta chỉ dùng cận trong Bước 1 của @lem:anrh-log-zeta?
3. Hãy tính $\sigma(12)$, và kiểm tra @eq:anrh-robin và @eq:anrh-lagarias với $n = 12$.
:::
