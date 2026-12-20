---
title: Lời giải
source: content/P3-probability-theory/10-martingales/solutions.md
source_hash: "c585c002"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mart-fair-games
1. W với xác suất $\frac12$, LW với $\frac14$ và LLW với $\frac18$, mỗi trường hợp lãi $1$. LLL với xác suất $\frac18$ thua $1 + 2 + 4 = 7$. Mức lãi trung bình là $\frac78 - \frac78 = 0$.
2. Trên $\{\tau > n\}$ bước ngẫu nhiên nằm ở mức không quá $0$, và $\mathbb{E}[S_n \mathbf{1}\{\tau > n\}] = -\mathbb{P}(\tau \le n)$, đại lượng này dần tới $-1$. Vì $\mathbb{P}(\tau > n) \to 0$, trên biến cố này bước ngẫu nhiên trung bình nằm rất thấp dưới $0$.
:::

::: answer chk:mart-martingales
1. $\mathbb{E}[(S_n + \xi)^3 \mid \mathcal{F}_n] = S_n^3 + 3 S_n$, vì $\mathbb{E}[\xi] = \mathbb{E}[\xi^3] = 0$ và $\mathbb{E}[\xi^2] = 1$. Vậy $\mathbb{E}[S_{n+1}^3 - 3(n + 1) S_{n+1} \mid \mathcal{F}_n] = S_n^3 - 3n S_n$, một martingale. $S_n^2$ là một martingale dưới, vì $\mathbb{E}[S_{n+1}^2 \mid \mathcal{F}_n] = S_n^2 + 1$, chứ không phải một martingale.
2. Với $H_k$ là số mặt ngửa trong $k$ lần tung đầu tiên, $X_k = H_k + \frac{3 - k}{2}$. Vậy $X_2 = H_2 + \frac12$, $X_1 = H_1 + 1$ và $X_0 = \frac32$.
3. $\mathbb{E}[X_n] = \mathbb{E}[X_0] = 0$ và $X_n \ge 0$, nên $X_n = 0$ hầu chắc chắn.
:::

::: answer chk:mart-transforms
1. $\mathbf{1}\{X_{n-1} > 0\}$ là $\mathcal{F}_{n-1}$-đo được, nên nó khả đoán. $\mathbf{1}\{X_{n+1} > X_n\}$ phụ thuộc vào tương lai và nói chung thậm chí không thích nghi.
2. Lấy tổng $X_k^2 - X_{k-1}^2 = 2 X_{k-1} (X_k - X_{k-1}) + (X_k - X_{k-1})^2$ theo $k \le n$. Với bước ngẫu nhiên công bằng, các bình phương bằng $1$, và $(H \cdot S)_n = \frac12 (S_n^2 - n)$.
:::

::: answer chk:mart-stopping
1. $\{\tau + 1 = n\} = \{\tau = n - 1\} \in \mathcal{F}_{n-1} \subseteq \mathcal{F}_n$, nên $\tau + 1$ là một thời điểm dừng. $\{\tau - 1 = n\} = \{\tau = n + 1\}$ thuộc $\mathcal{F}_{n+1}$ nhưng nói chung không thuộc $\mathcal{F}_n$. Với $\tau$ là thời điểm đầu tiên bước ngẫu nhiên công bằng ở $1$, $\tau - 1$ không phải là thời điểm dừng.
2. Không. Biến cố thời điểm cuối cùng là $n$ đòi hỏi $X_{n+1}, \ldots, X_{10} \notin B$, điều này chưa biết được tại thời điểm $n$. @exr:mart-hit-time đưa ra một ví dụ.
3. $\{\tau \le \sigma\} \cap \{\tau = n\} = \{\tau = n\} \cap \{\sigma \le n - 1\}^c \in \mathcal{F}_n$.
:::

::: answer chk:mart-optional-stopping
1. Bước ngẫu nhiên đã dừng bị chặn, nên $0 = b \, \mathbb{P}(S_\tau = b) - a \, \mathbb{P}(S_\tau = -a)$, và $\mathbb{P}(S_\tau = b) = \frac{a}{a + b}$. Như trong @prop:mart-gambler-ruin, $\mathbb{E}[\tau] = \mathbb{E}[S_\tau^2] = \frac{a b^2 + b a^2}{a + b} = ab$.
2. HTTH có các độ chồng $1$ và $4$, nên trung bình là $2 + 16 = 18$. HHTT chỉ có độ chồng $4$, nên trung bình là $16$.
3. Phần 1 không áp dụng được, vì $\tau$ không bị chặn. Điều kiện (a) không thỏa, vì các số gia $2^{k-1}$ không bị chặn, dù $\mathbb{E}[\tau] = 2$. Điều kiện (b) không thỏa, vì $X_{\tau \wedge n} = 1 - 2^n$ trên $\{\tau > n\}$.
:::

::: answer chk:mart-wald
1. Các lần gieo độc lập cùng phân phối với trung bình $\frac72$, và mặt $6$ đầu tiên xuất hiện tại một thời điểm có phân phối hình học với trung bình $6$. Vậy tổng trung bình là $21$.
2. Tỉ số của hai cận dần tới $1$, nên $\mathbb{E}[\tau] \sim a^2/\sigma^2$.
3. Với $\tau$ là thời điểm đầu tiên bước ngẫu nhiên công bằng ở $1$, $\tau < \infty$ và $\mathbb{E}[S_\tau] = 1$, nhưng $\mathbb{E}[\xi_1] \, \mathbb{E}[\tau] = 0 \cdot \infty = 0$. Vậy đẳng thức không còn đúng. Chứng minh cần $\mathbb{E}[\tau] < \infty$ để có cận khả tích $W$.
:::

::: answer chk:mart-doob
1. $\mathbb{E}[S_k^2 - S_{k-1}^2 \mid \mathcal{F}_{k-1}] = 2\mu S_{k-1} + \sigma^2 + \mu^2$. Với $S_0 = 0$, $A_n = n(\sigma^2 + \mu^2) + 2\mu \sum_{k < n} S_k$ và $M_n = S_n^2 - A_n$.
2. Theo @eq:mart-maximal-p với $p = 2$, xác suất này không quá $\frac{1}{100}$. Theo @thm:mart-doob-lp, $\mathbb{E}[\max_{k \le n} M_k^2] \le 4$.
3. $\mathbb{E}\lvert S_1 \rvert = 1$, $\mathbb{E}\lvert S_2 \rvert = \frac{2 + 0 + 0 + 2}{4} = 1$ và $\mathbb{E}\lvert S_3 \rvert = \frac{2 \cdot 3 + 6 \cdot 1}{8} = \frac32$. Công thức cho $1$, $1 + 0$ và $1 + 0 + \frac12$.
:::

::: answer chk:mart-azuma
1. $\exp(-900/200) = e^{-4.5} = 0.0111$. Giá trị đúng là $\mathbb{P}(\text{ít nhất } 65 \text{ mặt ngửa}) = 0.00176$.
2. Quả bi rời một hộp, hộp này có thể trở thành rỗng, và vào một hộp khác, hộp này có thể thôi rỗng. Các hộp còn lại không đổi, nên $Z$ thay đổi một lượng $-1$, $0$ hoặc $1$.
3. Nếu $I$ là một tập độc lập lớn nhất của $G$, thì $I \setminus \{v\}$ là độc lập trong đồ thị mới $G'$. Vậy $\alpha(G') \ge \alpha(G) - 1$, và do tính đối xứng $\alpha(G) \ge \alpha(G') - 1$.
:::

## Bài tập

::: solution exr:mart-which
1. $\mathbb{E}[S_{n+1}^2 \mid \mathcal{F}_n] = S_n^2 + 1$, nên $S_n^2$ là một martingale dưới. $\mathbb{E}[S_{n+1} - (n + 1) \mid \mathcal{F}_n] = S_n - n - 1$, nên $S_n - n$ là một martingale trên. Không quá trình nào là martingale.
2. $\mathbb{E}[S_{n+1}^4 \mid \mathcal{F}_n] = S_n^4 + 6 S_n^2 + 1$ và $\mathbb{E}[S_{n+1}^2 \mid \mathcal{F}_n] = S_n^2 + 1$. Vậy trung bình có điều kiện của quá trình tại thời điểm $n + 1$ là $S_n^4 + 6 S_n^2 + 1 - 6(n + 1)(S_n^2 + 1) + 3(n + 1)^2 + 2(n + 1)$, bằng $S_n^4 - 6n S_n^2 + 3n^2 + 2n$. Nó là một martingale.
3. $\max_{k \le n + 1} S_k \ge \max_{k \le n} S_k$, và cả hai đều bị chặn bởi $n + 1$. Vậy nó là một martingale dưới.
4. $\mathbb{E}[e^{S_{n+1}} \mid \mathcal{F}_n] = e^{S_n} \cosh 1 \ge e^{S_n}$, nên $e^{S_n}$ là một martingale dưới. Phần 3 của @prop:mart-examples với các nhân tử $e^{\xi_k} / \cosh 1$ cho thấy $e^{S_n} / \cosh(1)^n$ là một martingale.
:::

::: solution exr:mart-hit-time
1. $\{\tau + \sigma = n\} = \bigcup_{k \le n} \{\tau = k\} \cap \{\sigma = n - k\}$, và mỗi tập đều thuộc $\mathcal{F}_n$.
2. $\{\lambda = 0\}$ là biến cố bước ngẫu nhiên không quay lại $0$ cho đến thời điểm $10$. Nó chứa đường đi gồm mười bước lên, có xác suất $2^{-10}$, và nó không giao với $\{S_2 = 0\}$, biến cố có xác suất $\frac12$. Vậy xác suất của nó khác $0$ và khác $1$, và nó không thuộc $\mathcal{F}_0 = \{\emptyset, \Omega\}$.
:::

::: solution exr:mart-ruin-numbers
Ở đây $\rho = \frac{19}{18}$.

1. $r_{10} = 0.6320$ và $k_{10} = 97.66$.
2. $r_{50} = 0.9372$ và $k_{50} = 1617.7$.
3. Đây là trò chơi với $i = 1$ và $N = 2$: $r_1 = \frac{\rho - \rho^2}{1 - \rho^2} = \frac{\rho}{1 + \rho} = \frac{19}{37} = 0.5135$. Mỗi ván, trung bình cô ấy mất $\frac{1}{37}$ tiền cược. Lối chơi táo bạo cho lợi thế của nhà cái ít ván hơn để tác động, và nó làm giảm xác suất phá sản.
:::

::: solution exr:mart-likelihood
1. Các nhân tử $g(X_k)/f(X_k) \ge 0$ độc lập cùng phân phối với trung bình $\int (g/f) f \, dx = \int g \, dx = 1$. Phần 3 của @prop:mart-examples áp dụng được.
2. $g(x)/f(x) = e^{\theta x - \theta^2/2}$, nên $L_n = \exp(\theta S_n - n\theta^2/2)$.
3. Theo luật mạnh (@thm:slaw-kolmogorov), $\frac1n \log L_n = \theta \frac{S_n}{n} - \frac{\theta^2}{2} \to -\frac{\theta^2}{2} < 0$ hầu chắc chắn. Vậy $L_n \to 0$ hầu chắc chắn, trong khi $\mathbb{E}[L_n] = 1$ với mỗi $n$.
:::

::: solution exr:mart-transform-l2
Tích $H_k (X_k - X_{k-1})$ khả tích theo bất đẳng thức Cauchy-Schwarz, nên $H \cdot X$ thích nghi và khả tích. Quy tắc lấy ra phần đã biết (@thm:cexp-properties) đúng cho một tích khả tích, và cho $\mathbb{E}[H_{n+1} (X_{n+1} - X_n) \mid \mathcal{F}_n] = H_{n+1} \, \mathbb{E}[X_{n+1} - X_n \mid \mathcal{F}_n] = 0$.
:::

::: solution exr:mart-polya
Một dãy $n$ lần rút với $k - 1$ bi đỏ và $n - k + 1$ bi xanh có xác suất $\frac{(k - 1)! \, (n - k + 1)!}{(n + 1)!}$ theo mỗi thứ tự, vì các tử số chạy qua $1, \ldots, k - 1$ và $1, \ldots, n - k + 1$, còn các mẫu số chạy qua $2, \ldots, n + 1$. Có $\binom{n}{k - 1}$ thứ tự, nên $\mathbb{P}(R_n = k) = \frac{n!}{(n + 1)!} = \frac{1}{n + 1}$. Khi đó $\mathbb{E}[R_n] = \frac{n + 2}{2}$ và $\operatorname{Var}(R_n) = \frac{(n + 1)^2 - 1}{12} = \frac{n(n + 2)}{12}$. Chia cho $n + 2$ và $(n + 2)^2$. Với $n = 1000$, các giá trị đúng $0.5$ và $0.08317$ khớp với lần chạy, $0.50021$ và $0.08296$.
:::

::: solution exr:mart-ruin-drift
1. Cho $\rho = q/p > 1$, và cho $\tau$ là thời điểm đầu tiên ở $b$. Martingale $\rho^{S_{\tau \wedge n}}$ nằm trong $(0, \rho^b]$. Trên $\{\tau < \infty\}$ nó dần tới $\rho^b$. Trên $\{\tau = \infty\}$, $S_n / n \to p - q < 0$ theo luật mạnh, nên $S_n \to -\infty$ và $\rho^{S_n} \to 0$. Định lý hội tụ bị chặn cho $1 = \rho^b \, \mathbb{P}(\tau < \infty)$.
2. Cho $\sigma$ là thời điểm đầu tiên ở $-1$. Vì $S_n - (p - q)n$ là một martingale và $S_{\sigma \wedge n} \ge -1$, phần 1 của @thm:mart-optional-stopping cho $(q - p) \, \mathbb{E}[\sigma \wedge n] = -\mathbb{E}[S_{\sigma \wedge n}] \le 1$. Định lý hội tụ đơn điệu cho $\mathbb{E}[\sigma] < \infty$. Khi đó @thm:mart-wald cho $-1 = (p - q) \, \mathbb{E}[\sigma]$.
:::

::: solution exr:mart-lundberg
$M_k = e^{R W_k}$ là tích của các nhân tử độc lập cùng phân phối $e^{R Z_j} \ge 0$ với trung bình $1$, nên nó là một martingale với $M_0 = 1$ theo phần 3 của @prop:mart-examples. Cho $\tau = \min\{k : W_k > u\}$. Phần 1 của @thm:mart-optional-stopping tại thời điểm bị chặn $\tau \wedge n$ cho
$$ 1 = \mathbb{E}[M_{\tau \wedge n}] \ge \mathbb{E}\big[M_\tau \mathbf{1}\{\tau \le n\}\big] \ge e^{Ru} \, \mathbb{P}(\tau \le n) , $$
vì $M \ge 0$ và $M_\tau > e^{Ru}$. Cho $n \to \infty$.
:::

::: solution exr:mart-azuma-lcs
$L_n$ là một hàm của $2n$ chữ cái độc lập. Nếu một chữ cái thay đổi, một dãy con chung có độ dài $L$ mất nhiều nhất một cặp khớp, nên $L_n$ mới ít nhất là $L - 1$. Do tính đối xứng, $L_n$ thay đổi nhiều nhất $1$. Phần 2 của @prop:mart-azuma với $2n$ tọa độ và $c_k = 1$ cho $e^{-s^2/(4n)}$ với mỗi đuôi.
:::

::: solution exr:mart-doob-l1
1. $\sup_n M_n \ge m$ đúng khi bước ngẫu nhiên xuất phát từ $1$ chạm $m$ trước $0$, điều này có xác suất $\frac1m$ theo @prop:mart-gambler-ruin. Vì $\sup_n M_n$ nhận giá trị nguyên, $\mathbb{E}[\sup_n M_n] = \sum_{m \ge 1} \frac1m = \infty$.
2. $M_n \ge 0$ và $\mathbb{E}[M_n] = 1$ với mỗi $n$. Theo định lý hội tụ đơn điệu, $\mathbb{E}[\max_{k \le n} M_k] \to \infty$, nên không có hằng số $C$ nào dùng được cho mọi $n$.
:::

::: solution exr:mart-mcdiarmid
1. Vì $\mathbb{E}[D_k \mid \mathcal{F}_{k-1}] = 0$, ta có $A_k \le 0 \le A_k + c_k$ hầu chắc chắn. Với $x \in [A_k, A_k + c_k]$, tính lồi cho $e^{\theta x} \le \frac{A_k + c_k - x}{c_k} e^{\theta A_k} + \frac{x - A_k}{c_k} e^{\theta (A_k + c_k)}$. Thay $x = D_k$ và lấy $\mathbb{E}[\,\cdot \mid \mathcal{F}_{k-1}]$. Vế phải trở thành hàm mà chứng minh của bổ đề Hoeffding chặn bởi $e^{\theta^2 c_k^2/8}$, với mỗi giá trị của $A_k$. Phép quy nạp của @prop:mart-azuma cho $\mathbb{E}[e^{\theta(M_n - M_0)}] \le e^{\theta^2 v/8}$ với $v = \sum_k c_k^2$, và $\theta = 4s/v$ trong bất đẳng thức Markov cho $e^{-2s^2/v}$.
2. Cho $A_k = \min_y g_k(\xi_1, \ldots, \xi_{k-1}, y) - M_{k-1}$, một cực tiểu của hữu hạn hàm đo được. Khi đó $D_k = g_k(\xi_1, \ldots, \xi_k) - M_{k-1}$ nằm trong $[A_k, A_k + c_k]$, vì các giá trị của $g_k$ tại những điểm chỉ khác nhau ở tọa độ thứ $k$ sai khác nhau không quá $c_k$. Áp dụng phần 1.
:::

::: solution exr:mart-exponential-hitting
1. $M_n = e^{\theta S_n} / \cosh(\theta)^n$ là một martingale theo phần 3 của @prop:mart-examples. Vì $S_{\tau \wedge n} \le 1$, $0 < M_{\tau \wedge n} \le e^\theta$. Trên $\{\tau < \infty\}$, $M_{\tau \wedge n} \to e^\theta \cosh(\theta)^{-\tau}$. Trên $\{\tau = \infty\}$, $M_n \le e^\theta \cosh(\theta)^{-n} \to 0$. Định lý hội tụ bị chặn cho $\mathbb{E}[\cosh(\theta)^{-\tau}] = e^{-\theta}$, với quy ước $s^\infty = 0$. Đặt $s = 1/\cosh \theta$. Khi đó $e^\theta = \frac{1 + \sqrt{1 - s^2}}{s}$ và $e^{-\theta} = \frac{1 - \sqrt{1 - s^2}}{s}$.
2. Cho $s \uparrow 1$: định lý hội tụ đơn điệu cho $\mathbb{P}(\tau < \infty) = 1$. Ngoài ra $\frac{1 - s^\tau}{1 - s} = 1 + s + \cdots + s^{\tau - 1}$ tăng tới $\tau$. Trung bình của nó là $\frac{1}{s}\Big(\sqrt{\frac{1 + s}{1 - s}} - 1\Big)$, đại lượng này dần tới $\infty$.
:::

::: solution exr:mart-ville1939
1. Martingale của Ville là vốn của một con bạc đặt cược với tỉ lệ cược công bằng vào lần tung kế tiếp, với tiền cược phụ thuộc vào các lần tung trước đó, và không bao giờ mắc nợ. Vốn sau $n$ lần tung là trung bình của hai giá trị của nó sau lần tung kế tiếp. Đây là một martingale không âm đối với bộ lọc tự nhiên của các lần tung đồng xu cân đối.
2. Cho $\tau = \min\{n : M_n \ge \lambda\}$. Phần 1 của @thm:mart-optional-stopping cho martingale trên, cùng với $M \ge 0$, cho $\mathbb{E}[M_0] \ge \mathbb{E}[M_{\tau \wedge n}] \ge \lambda \, \mathbb{P}(\tau \le n)$. Cho $n \to \infty$.
3. Ville lấy một họ đếm được bất kỳ các quy tắc chọn. Ông dựng một dãy gồm $0$ và $1$ trong đó tần suất của $1$ dần tới $\frac12$ dọc theo mỗi dãy con được chọn, nhưng luôn ít nhất là $\frac12$ trong mỗi đoạn đầu. Các dãy như vậy lập thành một biến cố có xác suất $0$, và một martingale đặt cược vào $1$ tăng không bị chặn trên biến cố đó. Vậy các hệ thống đặt cược với tiền cược thay đổi kiểm tra tính ngẫu nhiên tốt hơn các quy tắc chọn.
:::

::: solution exr:mart-doob1953
1. “Semi-martingale” của Doob thỏa mãn $\mathbb{E}[X_{n+1} \mid \mathcal{F}_n] \ge X_n$, nên nó là martingale dưới của ta. “Lower semi-martingale” của ông là martingale trên của ta.
2. Với các thời điểm dừng bị chặn, định lý của Doob là phần 1. Với các thời điểm không bị chặn, ông đòi hỏi $X_\tau$ khả tích và $\liminf_n \mathbb{E}\big[\lvert X_n \rvert \mathbf{1}\{\tau > n\}\big] = 0$. Cả hai điều kiện của phần 2 đều cho điều này. Với (b), $\lvert X_n \rvert \le K$ trên $\{\tau > n\}$. Với (a), $\lvert X_n \rvert \le \lvert X_0 \rvert + c\tau$ trên $\{\tau > n\}$, và định lý hội tụ bị trội áp dụng được.
3. Bất đẳng thức của Doob là $\lambda \, \mathbb{P}(\max_{k \le n} X_k \ge \lambda) \le \mathbb{E}[X_n \mathbf{1}\{\max_{k \le n} X_k \ge \lambda\}]$, giống như @thm:mart-doob-maximal, và ông suy ra bất đẳng thức $L^p$ từ nó như trong @thm:mart-doob-lp.
:::

::: solution exr:mart-waiting-compute
1. HHH và TTT: $14$. HTH và THT: $10$. HHT, HTT, THH và TTH: $8$.
2. GATTACA chỉ có độ chồng $7$, nên trung bình là $4^7 = 16\,384$.
3. HHHHH và TTTTT có các độ chồng $1, \ldots, 5$ và trung bình $62$. Mười hai từ, trong đó có HHHHT và HHTHT, chỉ có độ chồng $5$ và có trung bình nhỏ nhất, $32$.
:::

::: solution exr:mart-lean-optional
Bất đẳng thức martingale dưới cho $X$ cho một chiều. Với chiều kia, áp dụng nó cho $-X$, và đưa dấu trừ ra ngoài các tích phân.

```lean
open MeasureTheory

example {Ω : Type*} [mΩ : MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {𝒢 : Filtration ℕ mΩ} {X : ℕ → Ω → ℝ} {τ σ : Ω → WithTop ℕ}
    (hX : Martingale X 𝒢 μ) (hτ : IsStoppingTime 𝒢 τ) (hσ : IsStoppingTime 𝒢 σ)
    (hle : τ ≤ σ) {N : ℕ} (hbdd : ∀ ω, σ ω ≤ N) :
    ∫ ω, stoppedValue X τ ω ∂μ = ∫ ω, stoppedValue X σ ω ∂μ := by
  apply le_antisymm (hX.submartingale.expected_stoppedValue_mono hτ hσ hle hbdd)
  have h := hX.neg.submartingale.expected_stoppedValue_mono hτ hσ hle hbdd
  have e : ∀ ρ : Ω → WithTop ℕ, stoppedValue (-X) ρ = -stoppedValue X ρ := fun ρ => rfl
  simp only [e, Pi.neg_apply, integral_neg] at h
  linarith
```
:::
