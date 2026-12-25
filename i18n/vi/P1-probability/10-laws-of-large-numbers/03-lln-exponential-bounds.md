---
title: Cận Chernoff và bất đẳng thức Hoeffding
source: content/P1-probability/10-laws-of-large-numbers/03-lln-exponential-bounds.md
source_hash: "f8c4ad20"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối 100 lần. Khả năng có từ 60 mặt ngửa trở lên là bao nhiêu? Bất đẳng thức Chebyshev cho cận $\frac{25}{100} = 0.25$, vì $|S_{100} - 50| \ge 10$ và $\operatorname{Var}(S_{100}) = 25$. Giá trị chính xác là $0.028$. Với 1000 lần tung và từ 600 mặt ngửa trở lên, Chebyshev cho $0.025$, và giá trị chính xác vào khoảng $1.4 \cdot 10^{-10}$. Cận này yếu, và nó càng tệ hơn khi $n$ tăng: nó giảm như $\frac1n$, còn xác suất thật giảm theo hàm mũ. Mục này đưa ra các cận có đúng dạng mũ.

## Phương pháp của Chernoff

Bất đẳng thức Markov áp dụng cho $X$ cho một cận yếu, áp dụng cho $(X - \mu)^2$ cho cận Chebyshev, và áp dụng cho một lũy thừa cao hơn cho một cận tốt hơn đối với các độ lệch lớn. Lựa chọn tốt nhất là một hàm mũ. Với mọi $t > 0$, ánh xạ $x \mapsto e^{tx}$ tăng, nên $\{X \ge a\} = \{e^{tX} \ge e^{ta}\}$.

::: theorem thm:chernoff-bound (Cận Chernoff)
Cho $X$ là một biến ngẫu nhiên, cho $a \in \mathbb{R}$, và cho $M(t) = \mathbb{E}[e^{tX}]$ là hàm sinh mômen của nó (@def:mgf). Với mọi $t \ge 0$ mà $M(t) < \infty$,
$$ \mathbb{P}(X \ge a) \le e^{-ta} M(t) , \qquad \text{nên} \qquad \mathbb{P}(X \ge a) \le \inf_{t \ge 0} e^{-ta} M(t) . $$
Cho $S_n$ là tổng của $n$ bản sao i.i.d. của $X$. Khi đó
$$ \mathbb{P}(S_n \ge na) \le \Big( \inf_{t \ge 0} e^{-ta} M(t) \Big)^n . $$
:::

::: proof
Với $t = 0$, cận bằng $1$. Với $t > 0$, áp dụng bất đẳng thức Markov (@thm:markov-inequality) cho biến $e^{tX} > 0$ và số $e^{ta}$:
$$ \mathbb{P}(X \ge a) = \mathbb{P}(e^{tX} \ge e^{ta}) \le \frac{\mathbb{E}[e^{tX}]}{e^{ta}} = e^{-ta} M(t) . $$
Vế trái không phụ thuộc vào $t$, nên nó không vượt quá cận dưới đúng theo $t$. Với tổng, hàm sinh mômen của $S_n$ là $M(t)^n$ (@thm:mgf-sum-independent). Vậy $\mathbb{P}(S_n \ge na) \le e^{-tna} M(t)^n = (e^{-ta} M(t))^n$ với mọi $t \ge 0$, và ta lấy cận dưới đúng bên trong lũy thừa.
:::

::: lean thm:chernoff-bound
:::

Cận cho $S_n$ có dạng $e^{-n I(a)}$, trong đó $I(a) = -\ln \inf_{t \ge 0} e^{-ta} M(t)$. Khi $a > \mathbb{E}[X]$ và $M$ hữu hạn gần 0, có thể chứng minh rằng $I(a) > 0$, nên cận giảm theo hàm mũ của $n$.

::: example ex:lln-chernoff-coin (Cận Chernoff cho việc tung đồng xu)
Cho $X$ là một biến Bernoulli với $\mathbb{P}(X = 1) = p$, nên $M(t) = 1 - p + p e^t$, và cho $p < a < 1$. Ta cực tiểu hóa $g(t) = -ta + \ln(1 - p + pe^t)$. Đạo hàm
$$ g'(t) = -a + \frac{pe^t}{1 - p + pe^t} $$
bằng 0 khi $pe^t (1 - a) = a(1 - p)$, tại $e^t = \frac{a(1-p)}{p(1-a)}$, giá trị này lớn hơn 1 vì $a > p$. Tại đó $1 - p + pe^t = \frac{1-p}{1-a}$, và
$$ e^{-ta} M(t) = \Big(\frac{p}{a}\Big)^{a} \Big(\frac{1-p}{1-a}\Big)^{1-a} = e^{-D(a \,\|\, p)}, \qquad D(a \,\|\, p) = a \ln \frac{a}{p} + (1 - a) \ln \frac{1-a}{1-p} . $$
Vậy số lần thành công $S_n$ trong $n$ phép thử thỏa mãn $\mathbb{P}(S_n \ge na) \le e^{-n D(a \,\|\, p)}$. Với một đồng xu cân đối và $a = 0.6$, $D(0.6 \,\|\, 0.5) = 0.6 \ln 1.2 + 0.4 \ln 0.8 \approx 0.0201$. Vậy $\mathbb{P}(S_{100} \ge 60) \le e^{-2.01} \approx 0.13$, và $\mathbb{P}(S_{1000} \ge 600) \le e^{-20.1} \approx 1.8 \cdot 10^{-9}$.
:::

Số $D(a \,\|\, p)$ là entropy tương đối của đồng xu có xác suất mặt ngửa $a$ đối với đồng xu có xác suất $p$. Nó xuất hiện lại trong thống kê và trong lý thuyết thông tin. @fig:lln-chernoff so sánh các cận với đuôi chính xác. Trên thang lôgarit, đuôi chính xác và cận Chernoff gần như là hai đường thẳng song song: chúng giảm với cùng tốc độ mũ, và cận chỉ lệch một thừa số tăng như $\sqrt n$.

::: figure fig:lln-chernoff {fig=p1-chebyshev-vs-chernoff width=1}
Xác suất $\mathbb{P}(S_n \ge 0.6\,n)$ với $n$ lần tung một đồng xu cân đối, trên thang lôgarit, theo $n$ từ 10 đến 1000. Giá trị chính xác (các chấm màu nhấn), cận Chernoff $e^{-n D(0.6 \| 0.5)}$ (nét liền), cận Hoeffding $e^{-0.02\,n}$ (nét đứt) và cận Chebyshev $\frac{25}{n}$ (màu xám). Ba đường đầu giảm với gần như cùng một tốc độ mũ, và hai cận gần như trùng nhau. Cận Chebyshev giảm như $\frac1n$.
:::

## Bất đẳng thức Hoeffding

Cận Chernoff cần hàm sinh mômen, và cận dưới đúng thường khó tính. Với các biến bị chặn, có một cận đơn giản đúng cho mọi phân phối cùng lúc. Nó dựa trên một bổ đề về một biến bị chặn.

::: lemma lem:lln-hoeffding-lemma (Bổ đề Hoeffding)
Cho $X$ là một biến ngẫu nhiên với $a \le X \le b$ và $\mathbb{E}[X] = 0$. Khi đó với mọi $t \in \mathbb{R}$,
$$ \mathbb{E}[e^{tX}] \le e^{t^2 (b - a)^2 / 8} . $$
:::

::: proof
Nếu $a = b$ thì $X = 0$ và cả hai vế bằng 1. Cho $a < b$. Vì $\mathbb{E}[X] = 0$, ta có $a \le 0 \le b$. Hàm $x \mapsto e^{tx}$ lồi, nên trên $[a, b]$ nó nằm dưới dây cung của nó:
$$ e^{tx} \le \frac{b - x}{b - a} e^{ta} + \frac{x - a}{b - a} e^{tb} \qquad (a \le x \le b) . $$
Đặt $x = X$ và lấy kỳ vọng. Với $\mathbb{E}[X] = 0$ và $p = \frac{-a}{b - a} \in [0, 1]$, ta được
$$ \mathbb{E}[e^{tX}] \le (1 - p) e^{ta} + p e^{tb} = e^{ta} (1 - p + p e^{t(b - a)}) . $$
Cho $h = t(b - a)$. Khi đó $ta = -ph$, và vế phải là $e^{L(h)}$ với $L(h) = -ph + \ln(1 - p + pe^h)$. Ta có $L(0) = 0$ và
$$ L'(h) = -p + q(h), \qquad L''(h) = q(h)\big(1 - q(h)\big), \qquad \text{trong đó } q(h) = \frac{pe^h}{1 - p + pe^h} \in [0, 1] . $$
Vậy $L'(0) = 0$, và $L''(h) \le \frac14$, vì $q(1 - q) \le \frac14$ với mọi $q \in [0, 1]$. Theo định lý Taylor với phần dư Lagrange (@thm:taylor-lagrange), $L(h) = L(0) + L'(0) h + \frac12 L''(\xi) h^2 \le \frac{h^2}{8}$ với một $\xi$ nào đó nằm giữa 0 và $h$. Do đó $\mathbb{E}[e^{tX}] \le e^{h^2/8} = e^{t^2 (b-a)^2/8}$.
:::

::: lean lem:lln-hoeffding-lemma
:::

::: theorem thm:hoeffding (Bất đẳng thức Hoeffding)
Cho $X_1, \ldots, X_n$ là các biến ngẫu nhiên độc lập với $a_i \le X_i \le b_i$, và cho $S_n = X_1 + \cdots + X_n$. Khi đó với mọi $s > 0$,
$$ \mathbb{P}\big(S_n - \mathbb{E}[S_n] \ge s\big) \le \exp\Big( -\frac{2 s^2}{\sum_{i=1}^n (b_i - a_i)^2} \Big) , $$
và cùng cận đó đúng cho $\mathbb{P}(S_n - \mathbb{E}[S_n] \le -s)$. Nói riêng, nếu các $X_i$ là i.i.d. với giá trị trong $[a, b]$ và kỳ vọng $\mu$ thì với mọi $\varepsilon > 0$,
$$ \mathbb{P}\big(|\overline{X}_n - \mu| \ge \varepsilon\big) \le 2 \exp\Big( -\frac{2 n \varepsilon^2}{(b - a)^2} \Big) . $$
:::

::: proof
Cho $Y_i = X_i - \mathbb{E}[X_i]$. Khi đó $\mathbb{E}[Y_i] = 0$, và $Y_i$ nằm trong một khoảng có độ dài $b_i - a_i$. Các $Y_i$ độc lập, nên theo @thm:expectation-product-independent và @lem:lln-hoeffding-lemma, với $t > 0$,
$$ \mathbb{E}\big[e^{t(S_n - \mathbb{E}[S_n])}\big] = \prod_{i=1}^n \mathbb{E}[e^{tY_i}] \le \exp\Big( \frac{t^2}{8} \sum_{i=1}^n (b_i - a_i)^2 \Big) . $$
Viết $c = \sum_i (b_i - a_i)^2$. Như trong chứng minh của @thm:chernoff-bound,
$$ \mathbb{P}\big(S_n - \mathbb{E}[S_n] \ge s\big) \le e^{-ts} \, e^{t^2 c / 8} . $$
Số mũ $-ts + \frac{t^2 c}{8}$ nhỏ nhất tại $t = \frac{4s}{c}$, tại đó nó bằng $-\frac{2s^2}{c}$. Với đuôi dưới, áp dụng điều này cho các biến $-X_i$. Với trung bình, lấy $s = n\varepsilon$ và $c = n(b-a)^2$, và cộng các cận của hai đuôi.
:::

::: lean thm:hoeffding
:::

Với một đồng xu cân đối, $a = 0$, $b = 1$ và $\varepsilon = 0.1$ cho $\mathbb{P}(S_n \ge 0.6\,n) \le e^{-0.02\,n}$. Đây là đường nét đứt của @fig:lln-chernoff, nằm trên cận Chernoff một chút, với cùng kiểu suy giảm.

## Khoảng sai số cho một trung bình

Bất đẳng thức Hoeffding cho ta một khoảng sai số. Cho các $X_i$ là i.i.d. với giá trị trong $[a, b]$. Cho vế phải của @thm:hoeffding bằng một rủi ro $\delta$, và giải theo $\varepsilon$:
$$ \varepsilon_n = (b - a) \sqrt{\frac{\ln(2/\delta)}{2n}} . $$
Khi đó $\mathbb{P}(|\overline{X}_n - \mu| < \varepsilon_n) \ge 1 - \delta$. Khoảng $(\overline{X}_n - \varepsilon_n, \overline{X}_n + \varepsilon_n)$ được tính từ dữ liệu, và nó chứa kỳ vọng chưa biết $\mu$ với xác suất ít nhất $1 - \delta$. Đó là một khoảng tin cậy, một khái niệm mà Chương 11 và P2 Thống kê phát triển. @fig:lln-hoeffding-band cho thấy các khoảng như vậy dọc theo một lượt.

::: figure fig:lln-hoeffding-band {fig=p1-hoeffding-band width=1}
Một lượt gồm $n$ phép thử với xác suất thành công $0.3$, với $n$ đến 2000. Đường cong màu nhấn là tỉ lệ thành công $\overline{X}_n$. Dải tô màu là $\overline{X}_n \pm \varepsilon_n$ từ bất đẳng thức Hoeffding với $\delta = 0.05$. Các đường cong nét đứt màu xám là dải rộng hơn từ bất đẳng thức Chebyshev với cùng rủi ro. Đường nằm ngang là kỳ vọng thật $0.3$.
:::

Hãy so sánh hai cận với cùng một rủi ro. Bất đẳng thức Chebyshev với $\sigma^2 \le \frac{(b-a)^2}{4}$ cho nửa độ rộng $\frac{b-a}{2\sqrt{n\delta}}$. Với $\delta = 0.05$, hệ số của $\frac{b-a}{\sqrt n}$ là $2.24$ cho Chebyshev và $1.36$ cho Hoeffding. Với $\delta = 0.001$, nó là $15.8$ cho Chebyshev và $1.95$ cho Hoeffding. Với Hoeffding, các rủi ro nhỏ có giá rẻ, vì rủi ro đi vào qua $\sqrt{\ln(2/\delta)}$, chứ không qua $\frac{1}{\sqrt\delta}$.

::: example ex:lln-poll-hoeffding (Lại cuộc thăm dò)
Với cuộc thăm dò của @ex:lln-poll, mỗi câu trả lời nằm trong $[0, 1]$. Bất đẳng thức Hoeffding với $\varepsilon = 0.03$ và $\delta = 0.05$ đòi hỏi
$$ 2 e^{-2n \cdot 0.03^2} \le 0.05 , \qquad n \ge \frac{\ln 40}{2 \cdot 0.0009} \approx 2049.4 , $$
nên 2050 người là đủ, so với 5556 người theo Chebyshev. Định lý giới hạn trung tâm của Chương 11 hạ con số này xuống khoảng 1068.
:::

::: pitfall pit:lln-fixed-n (Một khoảng, một n)
Bảo đảm “khoảng chứa $\mu$ với xác suất ít nhất $1 - \delta$” đúng cho một $n$ được cố định từ trước. Nếu bạn theo dõi khoảng tại mọi $n$ và dừng ở $n$ đầu tiên mà bạn thích kết quả thì bảo đảm này mất. Qua nhiều giá trị $n$, khoảng bỏ lỡ $\mu$ tại một thời điểm nào đó với xác suất lớn hơn $\delta$ nhiều. Bạn cũng cần kiểm tra các điều kiện: bất đẳng thức Hoeffding cần các biến bị chặn với các cận đã biết, và cận Chernoff cần hàm sinh mômen hữu hạn.
:::

::: check chk:lln-exponential-bounds
1. Hãy dùng bất đẳng thức Hoeffding để chặn xác suất 1000 lần tung một đồng xu cân đối cho không quá 450 mặt ngửa.
2. Vì sao chứng minh của @thm:chernoff-bound cần $t \ge 0$? Cùng lập luận đó cho gì khi $t < 0$?
3. Một chương trình Monte Carlo lấy trung bình $n$ giá trị trong $[0, 1]$. Theo bất đẳng thức Hoeffding, $n$ phải lớn bao nhiêu để có khoảng sai số $\pm 0.001$ với rủi ro $10^{-6}$?
:::
