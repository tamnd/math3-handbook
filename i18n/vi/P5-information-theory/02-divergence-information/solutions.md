---
title: "Lời giải"
source: content/P5-information-theory/02-divergence-information/solutions.md
source_hash: "3ce96776"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mutu-opening
1. Giá trị đó là $\frac12 \log 1.5 + \frac12 \log 0.5 = -0.208$.
2. Mặt sấp đầu tiên lấy hết tiền của người đó, nên lôgarit trở thành $-\infty$. Cái giá có số hạng $0.5 \log \frac{0.5}0 = \infty$. Không đặt gì vào một mặt có thể xảy ra là sai lầm tệ nhất.
:::

::: answer chk:mutu-divergence
1. Ta có $D(p \,\Vert\, q) = 2 \cdot \frac12 \log 2 = 1$. Theo chiều kia, $q$ dương ở vị trí thứ ba còn $p$ bằng $0$ ở đó, nên $D(q \,\Vert\, p) = \infty$.
2. Với $x \in A$, thương $p_A(x)/p(x)$ bằng $1/p(A)$. Vậy $D(p_A \,\Vert\, p) = \log \frac1{p(A)}$.
3. Dấu bằng đòi hỏi $a_i n = a$ với mọi $i$. Vậy mọi $a_i$ bằng nhau, và điều kiện này gồm cả trường hợp mọi $a_i$ bằng $0$.
:::

::: answer chk:mutu-information
1. Biến $Y$ là một hàm của $X$, nên $H(Y \mid X) = 0$ và $I(X; Y) = H(Y) = 1$.
2. Theo @thm:entr-bounds, $I(X; Y) \le H(Y) \le 20$ bit. Thông tin này bằng $20$ nếu giá trị băm có phân phối đều trên các từ gồm $20$ bit.
3. Ta có $I(X_1; Y) = 0$ và $I(X_2; Y \mid X_1) = 0$, vì $X_3$ làm cho $Y$ là một bit cân đối dù $X_1$ và $X_2$ nhận giá trị nào. Nếu biết $X_1$ và $X_2$ thì $Y$ cho $X_3$, nên $I(X_3; Y \mid X_1, X_2) = 1$. Toàn bộ thông tin đến cùng bit cuối.
:::

::: answer chk:mutu-convexity
1. Cho $U$ là một bit với $\mathbb{P}(U = 1) = \lambda$, và cho $X$ có phân phối $p_1$ nếu $U = 1$ và $p_2$ nếu $U = 0$. Khi đó $X$ có phân phối $p$. Theo @eq:mutu-mean-divergence, vế trái là $I(U; X)$, và $I(U; X) \le H(U) = h(\lambda)$.
2. Cả hai kênh đều cho $1$ bit, vì từ đầu ra có thể tìm lại đầu vào. Hỗn hợp của hai kênh có đầu ra là một bit cân đối với mỗi đầu vào, nên thông tin của kênh này bằng $0$.
:::

::: answer chk:mutu-data-processing
1. Thông tin này nằm giữa $0$ và $0.1$. Giá trị của thông tin không vượt quá số nhỏ hơn trong hai số đã cho, và giá trị $0$ có thể xảy ra.
2. Hai phân phối sau $k + 1$ bước là $p_k W$ và $q_k W$, trong đó $W$ là kênh của một bước. @thm:mutu-divergence-processing cho $D(p_{k+1} \,\Vert\, q_{k+1}) \le D(p_k \,\Vert\, q_k)$.
3. Cho $X$ và $R$ là các bit cân đối độc lập, $Y = (X, R)$ và $Z = g(Y) = X$. Cả hai số đều bằng $1$. Phần $R$ của $Y$ không nói gì về $X$.
:::

::: answer chk:mutu-contraction
1. Hai nhiễu cùng nhau đảo bit với xác suất $0.1 * 0.2 = 0.26$. Ta có $(1 - 0.52)^2 = 0.2304$, và số này bằng $0.64 \cdot 0.36$.
2. Như trong @ex:mutu-three-bits, $I(U; Y^n) = 1 - h(p_n)$ với $1 - 2p_n = (1 - 2p)^n$. Thông tin này không vượt quá $(1 - 2p)^{2n}$, còn định lý cho $(1 - 2p)^2$. Với $n$ lớn, tính chẵn lẻ mất gần như tất cả.
3. Đó là bước dùng sự độc lập của $X_n$ và $X^{n-1}$, tức là @eq:mutu-independent-condition. Với $U = X_1 = X_2$, ta có $J = I(U; X_1 \mid X_2) = 0$, nhưng $I(U; Y_1) > 0$.
:::

::: answer chk:mutu-pinsker
1. Khoảng cách biến phân toàn phần không vượt quá $\sqrt{0.001 \cdot \frac{\ln 2}2} = 0.0186$. Vậy xác suất nằm giữa $0.281$ và $0.319$.
2. Chỉ với $a = \frac12$. Với $a \ne \frac12$, đạo hàm @eq:mutu-pinsker-derivative có dấu ngặt với mọi $b$ nằm giữa $a$ và $\frac12$, trừ $b = \frac12$. Vậy giá trị tại $b = \frac12$ lớn hơn giá trị $0$ tại $b = a$.
3. Cả hai cách đều được phép, vì khoảng cách biến phân toàn phần là đối xứng. Số $D(q \,\Vert\, p) = 0.02905$ nhỏ hơn $D(p \,\Vert\, q) = 0.02945$ một chút, nên cho cận tốt hơn là $n \ge 81$ chứ không phải $n \ge 80$.
:::

::: answer chk:mutu-testing
1. Báo động giả là sai số dưới $p$, còn những người bệnh bị bỏ sót là sai số dưới $q$. Vậy số mũ là $D(p \,\Vert\, q)$, độ phân kỳ của phân phối của người khỏe mạnh so với phân phối của người bệnh.
2. Số $10^{-6}$ bằng $2^{-19.9}$. Vậy $n$ vào khoảng $\frac{19.9}{0.5} \approx 40$, sai khác một số hạng cỡ $\sqrt n$.
3. Dưới $p$, mỗi từ trong $2^n$ từ chỉ dùng hai chữ cái đầu có xác suất $2^{-n}$, và mỗi từ đó có xác suất $4^{-n}$ dưới $q$. Ta cần $\lceil 0.99 \cdot 2^n \rceil$ từ như vậy, nên $\beta_n = \lceil 0.99 \cdot 2^n \rceil 4^{-n} \approx 0.99 \cdot 2^{-n}$. Ở đây $D = 1$ và $\sigma = 0$. Các cận là $n$ và $n + \log \frac2{0.99} = n + 1.01$, còn giá trị đúng vào khoảng $n + 0.01$.
:::

::: answer chk:mutu-max-entropy
1. Phân phối đều có trung bình $1$ và có entropy lớn nhất trong mọi phân phối trên ba chữ cái. Với trung bình $2$ chỉ có thể có một phân phối, với toàn bộ xác suất đặt tại chữ cái $2$.
2. Đó là phân phối của hai bit độc lập. Các phân phối của $X$ và $Y$ đã cố định, và $H(X, Y) = H(X) + H(Y) - I(X; Y)$. Vậy hai số hạng đầu cố định. Giá trị lớn nhất có $I(X; Y) = 0$.
3. Trong phần chứng minh tính duy nhất, ở đó trung điểm phải thuộc $C$, và trong bước có $p_t \in C$. Phần chứng minh sự tồn tại không dùng tính lồi.
:::

## Bài tập

::: solution exr:mutu-loaded-dice
1. Các lôgarit của $p(x)/q(x)$ là $-1, 0, 0, 1, 2, 2$. Vậy $D(p \,\Vert\, q) = -\frac14 + \frac18 + \frac28 + \frac28 = 0.375$. Theo chiều kia các dấu đổi, và $D(q \,\Vert\, p) = \frac12 - \frac1{16} - \frac2{32} - \frac2{32} = 0.3125$.
2. Các số câu hỏi là $\log \frac1{q(x)}$, nên theo @eq:mutu-cross trung bình là $H(p) + D(p \,\Vert\, q)$. Ở đây $H(p) = 2 \cdot \frac14 \cdot 2 + 4 \cdot \frac18 \cdot 3 = 2.5$. Người đó cần $2.875$ câu hỏi. Với $2, 2, 3, 3, 3, 3$ câu hỏi thì trung bình là $2.5$.
:::

::: solution exr:mutu-three-bits-sum
Phân phối của $S$ là $(\frac18, \frac38, \frac38, \frac18)$, với $H(S) = 1.811$. Nếu biết $X_1$ thì $S - X_1$ là tổng của hai bit cân đối, có entropy $1.5$. Vậy $I(X_1; S) = 0.311$. Nếu biết $X_1$ và $X_2$ thì còn lại một bit cân đối, nên $I(X_1, X_2; S) = 0.811$. Khi biết $X_2$, tổng $S$ cho biết đúng những gì $X_1 + X_3$ cho biết, nên $I(X_1; S \mid X_2) = 0.5$ theo @ex:mutu-two-bits. Kết quả này phù hợp với quy tắc dây chuyền: $I(X_2; S) + I(X_1; S \mid X_2) = 0.311 + 0.5$.
:::

::: solution exr:mutu-infinite
1. Ta có $D(p \,\Vert\, q) = \infty$, vì $q$ cho chữ cái thứ hai xác suất $0$. Theo chiều kia, $D(q \,\Vert\, p) = \log \frac1{0.9} = 0.152$.
2. Hãy nói “$p$” khi và chỉ khi chữ cái thứ hai xuất hiện. Dưới $q$ việc này không bao giờ xảy ra. Từ còn lại duy nhất là từ có chữ cái thứ nhất ở mọi vị trí, và từ này có xác suất $1$ dưới $q$, nên không được thuộc $A$. Sai số dưới $p$ là $0.9^n$. Sai số này không vượt quá $0.01$ với $n \ge \frac{\ln 100}{\ln(1/0.9)} = 43.7$, tức là từ $n = 44$ trở đi.
:::

::: solution exr:mutu-self
Dùng $I(X; Y) = H(Y) - H(Y \mid X)$. Với $Y = X$ và với $Y = g(X)$, số hạng thứ hai bằng $0$. Vậy các giá trị là $H(X)$ và $H(g(X))$.

Vì $I(X; Y) = H(X) - H(X \mid Y)$, nên đẳng thức $I(X; Y) = H(X)$ đúng khi và chỉ khi $H(X \mid Y) = 0$. Điều kiện này có nghĩa là với mỗi $y$ có xác suất dương, phân phối của $X$ khi biết $Y = y$ tập trung tại một điểm. Vậy $X = g(Y)$ với xác suất $1$, với một hàm $g$ nào đó.
:::

::: solution exr:mutu-markov-condition
1. Đây là dòng đầu tiên của chứng minh của @thm:mutu-data-processing: $I(X; Y) + 0 = I(X; Z) + I(X; Y \mid Z)$. Vậy $I(X; Y \mid Z) \le I(X; Y)$.
2. Dãy $X_0 \to X_1 \to X_2$ là một bộ ba Markov. Vậy giá trị cần tìm là $I(X_0; X_1) - I(X_0; X_2) = 0.531 - 0.320 = 0.211$.
:::

::: solution exr:mutu-entropy-concave
Cho $0 < \lambda < 1$ và đặt $s = \lambda p + (1 - \lambda) r$. Với $x$ cố định, dùng bổ đề cho $a_1 = \lambda p(x)$, $a_2 = (1 - \lambda) r(x)$, $b_1 = \lambda$ và $b_2 = 1 - \lambda$. Khi đó $b = 1$, và
$$ \lambda p(x) \log p(x) + (1 - \lambda) r(x) \log r(x) \ge s(x) \log s(x) . $$
Cộng theo $x$ rồi đổi dấu. Dấu bằng xảy ra khi và chỉ khi có dấu bằng với mỗi $x$, tức là khi $a_1 = b_1 a$. Đẳng thức này là $\lambda p(x) = \lambda s(x)$, nên $p(x) = s(x)$ và do đó $p(x) = r(x)$. Vậy dấu bằng xảy ra khi và chỉ khi $p = r$.
:::

::: solution exr:mutu-sufficient
1. Với $u$ và $t$ sao cho $\mathbb{P}(U = u, T = t) > 0$, ta có $\mathbb{P}(T = t \mid U = u) = g(t, u) \sum_{x' : T(x') = t} k(x')$. Vậy với $T(x) = t$,
$$ \mathbb{P}(X = x \mid T = t, U = u) = \frac{k(x)}{\sum_{x' : T(x') = t} k(x')} . $$
Vế phải không phụ thuộc vào $u$, nên $U \to T \to X$. Vì $T$ là một hàm của $X$, nên cũng có $U \to X \to T$. Theo trường hợp dấu bằng trong @thm:mutu-data-processing, $I(U; T) = I(U; X)$.

2. Một từ có $n_j$ lần gieo ra mặt $j$ có xác suất $\prod_j u(j)^{n_j}$. Đây là một hàm của $u$ và của $T = (n_1, \ldots, n_6)$, và $k = 1$. Vậy sáu số $n_j$ không làm mất gì.
:::

::: solution exr:mutu-binomial
1. Gọi $p^n$ và $q^n$ là các phân phối của các từ với hai đồng xu. Khi đó $D(p^n \,\Vert\, q^n) = n \, d(a \,\Vert\, b)$ theo @prop:mutu-divergence-chain. Số mặt ngửa là một hàm của từ, nên $D(B_{n,a} \,\Vert\, B_{n,b}) \le n \, d(a \,\Vert\, b)$. Thương của hai xác suất của một từ là $\frac{a^k (1 - a)^{n - k}}{b^k (1 - b)^{n - k}}$ nếu có $k$ mặt ngửa. Thương này như nhau với mọi từ có $k$ mặt ngửa, nên $B_{n,a}(k)/B_{n,b}(k)$ cũng là số đó. Do đó cả hai độ phân kỳ là trung bình của cùng một lôgarit, nên hai độ phân kỳ này bằng nhau.
2. Giá trị là $100 \cdot 0.02945 = 2.945$ bit.
:::

::: solution exr:mutu-chi-square
1. Hàm lôgarit lõm trên $(0, \infty)$. Theo @prop:jensen-finite, áp dụng cho $-\log$ và các điểm $x$ có $p(x) > 0$,
$$ \sum_x p(x) \log \frac{p(x)}{q(x)} \le \log \sum_x \frac{p(x)^2}{q(x)} . $$
Vì $\frac{(p - q)^2}q = \frac{p^2}q - 2p + q$ tại mỗi điểm, nên $\sum_x \frac{p(x)^2}{q(x)} = 1 + \chi^2(p, q)$. Bất đẳng thức thứ hai là $\ln(1 + t) \le t$.

2. Đặt $t = d_{TV}(p, q)$. Mỗi số $\lvert p(x) - q(x) \rvert$ không vượt quá $t$, và tổng của các số này là $2t$. Vậy $\sum_x (p(x) - q(x))^2 \le 2t^2$ và $\chi^2(p, q) \le 2t^2/q_0$. Dùng phần 1.

3. Ở đây $\chi^2 = 2 \cdot \frac{0.01}{0.5} = 0.04$. Các cận là $\log 1.04 = 0.0566$ và $\frac{0.04}{\ln 2} = 0.0577$. Độ phân kỳ là $0.0290$, và bất đẳng thức Pinsker cho ít nhất $0.0289$. Vậy các cận của phần 1 gấp khoảng hai lần giá trị đúng.
:::

::: solution exr:mutu-uniform-chain
Gọi $u$ là phân phối đều, vậy $uW = u$. Theo @thm:mutu-divergence-processing, $D(p_{k+1} \,\Vert\, u) = D(p_k W \,\Vert\, uW) \le D(p_k \,\Vert\, u)$. Vì $D(p \,\Vert\, u) = \log m - H(p)$, nên bất đẳng thức này nói rằng $H(p_{k+1}) \ge H(p_k)$.
:::

::: solution exr:mutu-stationary
1. Ta có $\pi W = \pi$. Vậy $D(p_{k+1} \,\Vert\, \pi) = D(p_k W \,\Vert\, \pi W) \le D(p_k \,\Vert\, \pi)$.
2. Từ $0.1 \pi_1 = 0.4 \pi_2$ ta được $\pi = (0.8, 0.2)$. Các phân phối là $(0, 1)$, $(0.4, 0.6)$, $(0.6, 0.4)$ và $(0.7, 0.3)$. Các độ phân kỳ là $2.322$, $0.551$, $0.151$ và $0.041$. Các entropy là $0$, $0.971$, $0.971$ và $0.881$. Entropy lúc đầu tăng và về sau giảm, nên trong @exr:mutu-uniform-chain cần giả thiết phân phối dừng là phân phối đều.
:::

::: solution exr:mutu-erasure
Đặt $E = 1$ nếu chữ cái bị xóa và $E = 0$ trong trường hợp ngược lại. Biến $E$ là một hàm của $Y$, và độc lập với $(U, X)$. Vậy $I(U; Y) = I(U; E, Y) = I(U; E) + I(U; Y \mid E) = I(U; Y \mid E)$. Khi biết $E = 1$, biến $Y = e$ là hằng số và thông tin bằng $0$. Khi biết $E = 0$, ta có $Y = X$, và điều kiện này không làm thay đổi phân phối của $(U, X)$, nên thông tin là $I(U; X)$. Trung bình là $(1 - \alpha) I(U; X)$.
:::

::: solution exr:mutu-small-tilt
Cho $\lvert g \rvert \le M$ và $\lvert \varepsilon \rvert M \le \frac12$. Khi đó mọi $q_\varepsilon(x) \ge 0$, và tổng của các số này là $1$.

1. Ta có $D(p \,\Vert\, q_\varepsilon) = -\frac1{\ln 2} \sum_x p(x) \ln(1 + \varepsilon g(x))$. Theo @thm:taylor-lagrange, $\ln(1 + t) = t - \frac{t^2}2 + O(t^3)$ với $\lvert t \rvert \le \frac12$. Các số hạng bậc nhất có tổng bằng $0$, vì $\sum_x p(x) g(x) = 0$. Các số hạng bậc hai cho khẳng định.
2. Ta có $D(q_\varepsilon \,\Vert\, p) = \frac1{\ln 2} \sum_x p(x) (1 + \varepsilon g(x)) \ln(1 + \varepsilon g(x))$, và $(1 + t) \ln(1 + t) = t + \frac{t^2}2 + O(t^3)$. Các số hạng bậc nhất lại có tổng bằng $0$.
:::

::: solution exr:mutu-chernoff
1. Với $0 \le \lambda \le 1$, đặt $r_\lambda(x) = p(x)^\lambda q(x)^{1 - \lambda} 2^{-\varphi(\lambda)}$, đây là một phân phối, và đặt $v(x) = \log \frac{p(x)}{q(x)}$. Vì $p^\lambda q^{1 - \lambda} = q \, 2^{\lambda v}$, nên phép tính dẫn đến @eq:mutu-mean-derivative ở đây cho
$$ \varphi'(\lambda) = \sum_x r_\lambda(x) v(x) , \qquad \varphi''(\lambda) = \ln 2 \cdot \Big( \sum_x r_\lambda(x) v(x)^2 - \varphi'(\lambda)^2 \Big) . $$
Biểu thức trong ngoặc là phương sai của $v$ dưới $r_\lambda$. Nếu $v$ là hằng số thì $p$ là một bội của $q$, nên $p = q$. Do đó $\varphi'' > 0$, và $\varphi$ lồi ngặt.

   Ta cũng có $\varphi(0) = \varphi(1) = 0$. Vậy giá trị nhỏ nhất là số âm và đạt được tại một điểm $\lambda^* \in (0, 1)$ với $\varphi'(\lambda^*) = 0$. Đặt $r = r_{\lambda^*}$. Từ $\log \frac{r}{q} = \lambda^* v + C$ và $\log \frac rp = (\lambda^* - 1) v + C$ và $\sum_x r(x) v(x) = 0$, ta được $D(r \,\Vert\, q) = C = D(r \,\Vert\, p)$.

2. Gọi $A$ là tập các từ có $p^n(x^n) > q^n(x^n)$. Trên $A$ ta có $q^n \le (p^n)^{\lambda^*} (q^n)^{1 - \lambda^*}$, và ở ngoài $A$ cận này cũng đúng cho $p^n$. Tổng của $(p^n)^{\lambda^*} (q^n)^{1 - \lambda^*}$ trên mọi từ là $\big( \sum_x p(x)^{\lambda^*} q(x)^{1 - \lambda^*} \big)^n = 2^{-nC}$. Vậy $q^n(A) \le 2^{-nC}$ và $p^n(A^c) \le 2^{-nC}$.

3. Cho $A$ là một kiểm định bất kỳ. Khi đó $r^n(A) \ge \frac12$ hoặc $r^n(A^c) \ge \frac12$. Trong trường hợp thứ nhất, dùng nửa bên phải của @eq:mutu-stein cho cặp $(r, q)$ và $\varepsilon = \frac12$. Ta được $q^n(A) \ge 2^{-nC - 2\sigma \sqrt n - 2}$, trong đó $\sigma^2$ là phương sai của $\log \frac{r}{q}$ dưới $r$. Trong trường hợp thứ hai, cặp $(r, p)$ cho một cận cùng loại cho $p^n(A^c)$. Gọi $c$ là số lớn hơn trong hai số $2 \sigma$.

Với các đồng xu $0.5$ và $0.6$ ta được $C = 0.0073$. Số này bằng một phần tư của $D(p \,\Vert\, q)$: để cả hai sai số cùng nhỏ thì cần số mẫu gấp khoảng bốn lần.
:::

::: solution exr:mutu-best-constant
Khi biết $U$, bit $X$ có các xác suất $\frac12 \pm \delta$, còn $Y$ có các xác suất $\frac12 \pm (1 - 2p) \delta$ theo @eq:mutu-star. Các bit $X$ và $Y$ cân đối. Vậy $I(U; X) = d(\frac12 + \delta \,\Vert\, \frac12)$ và $I(U; Y) = d(\frac12 + (1 - 2p) \delta \,\Vert\, \frac12)$. Theo bước cuối của chứng minh của @thm:mutu-pinsker, $d(\frac12 + \varepsilon \,\Vert\, \frac12)/\varepsilon^2 \to \frac2{\ln 2}$. Vậy thương cần xét tiến tới $(1 - 2p)^2$, và không có hệ số nhỏ hơn nào đúng cho mọi $\delta$.
:::

::: solution exr:mutu-tree
Đặt $\eta = (1 - 2p)^2$. Mọi bit của cây đều cân đối, theo quy nạp theo độ sâu.

1. Đặt $S' = S + N$ modulo $2$, với nhiễu $N$ độc lập với $S$. Với mọi $s', z$ ta có $\mathbb{P}(S' = s', N = z) = \mathbb{P}(S = s' + z) \, \mathbb{P}(N = z) = \frac12 \mathbb{P}(N = z)$, trong đó $s' + z$ lấy modulo $2$. Vậy $N$ độc lập với $S'$, và $S = S' + N$ là một bản sao có nhiễu của $S'$. Các bit của $L'$ được tạo ra từ $S'$ và từ các nhiễu nằm dưới nút con. Các nhiễu này độc lập với $(S', N)$, nên $N$ độc lập với $(S', L')$. Do đó $L' \to S' \to S$, trong đó bước thứ hai là kênh đối xứng nhị phân. @thm:mutu-contraction với $U = L'$, $X = S'$ và $Y = S$ cho $I(S; L') \le \eta \, I(S'; L')$.

2. Gọi $L^{(1)}, \ldots, L^{(b)}$ là các phần của $L_n$ nằm dưới $b$ nút con. Khi biết $S$, các phần này độc lập. Vậy
$$ I(S; L_n) = H(L_n) - H(L_n \mid S) \le \sum_{i=1}^b H(L^{(i)}) - \sum_{i=1}^b H(L^{(i)} \mid S) = \sum_{i=1}^b I(S; L^{(i)}) , $$
theo @cor:entr-subadditivity và quy tắc dây chuyền cho entropy. Theo phần 1, mỗi số hạng không vượt quá $\eta$ nhân với thông tin giữa một nút con và các bit ở độ sâu $n - 1$ bên dưới nút đó. Thông tin này là $I(S; L_{n-1})$, vì cây nằm dưới một nút con là một cây cùng loại. Vậy $I(S; L_n) \le b \eta \, I(S; L_{n-1})$. Với $I(S; L_0) = H(S) = 1$, khẳng định được suy ra bằng quy nạp.

   @thm:mutu-contraction-many cần các bit độc lập trước khi có nhiễu. Các bit ở độ sâu $n - 1$ không độc lập, vì chúng đến từ cùng một gốc. Một nút có $b$ nút con cho $b$ bit bằng nhau trước khi có nhiễu. Với độ sâu $1$ và $b = 2$, đây là ví dụ về hai lần nhìn có nhiễu trong @sec:mutu-contraction, ở đó hệ số $\eta$ quá nhỏ.

3. Thông tin $I(S; L_n)$ là độ phân kỳ của phân phối đồng thời của $(S, L_n)$ so với tích của các phân phối biên. Biến cố $\{(s, l) : g(l) = s\}$ có xác suất $\frac12$ dưới phân phối tích, vì dưới phân phối đó $S$ là một bit cân đối độc lập với $L_n$. Theo @thm:mutu-pinsker, $I(S; L_n) \ge \frac2{\ln 2} \big( \mathbb{P}(g(L_n) = S) - \frac12 \big)^2$, và đó là khẳng định. Với $b \eta < 1$, thông tin tiến tới $0$, và mỗi cách đoán đúng với xác suất không vượt quá $\frac12 + o(1)$. Số lá tăng lên, nhưng thông tin về gốc bị mất. Chẳng hạn, $b = 2$ và $p = 0.2$ cho $b \eta = 0.72$, và với $n = 10$ mỗi cách đoán đúng với xác suất không vượt quá $0.614$.
:::

::: solution exr:mutu-four-bits
1. Với cả năm nhiễu, giá trị lớn nhất là $1 - h(p)$. Các giá trị đó là $0.9192$, $0.7136$, $0.5310$, $0.1887$ và $0.0290$. Chỉ có tám hàm $x_i$ và $1 - x_i$ đạt được giá trị này. Chương trình là `All` trong `examples/P5/divergence/`, và phép kiểm tra của chương trình xác nhận kết quả này.
2. Các giá trị lớn thứ hai là $0.8947$, $0.6687$, $0.4810$, $0.1606$ và $0.0241$. Với cả năm nhiễu, các giá trị này thuộc về cùng $128$ hàm: những hàm khác với một hàm $x_i$ hoặc $1 - x_i$ tại đúng một từ. Một ví dụ là hàm bằng $1$ tại mọi từ có $x_4 = 0$ trừ một từ.
:::

::: solution exr:mutu-lean-log-sum
Với $t > 0$, bổ đề `Real.log_le_sub_one_of_pos` tại $\frac{bt}a$ cho $a - bt \le a \ln \frac ab - a \ln t$. Với hai số hạng và $t = (a_1 + a_2)/(b_1 + b_2)$, các vế trái có tổng bằng $0$.

```lean
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

theorem log_sum_term {a b t : ℝ} (ha : 0 < a) (hb : 0 < b) (ht : 0 < t) :
    a - b * t ≤ a * Real.log (a / b) - a * Real.log t := by
  have h := Real.log_le_sub_one_of_pos (show 0 < b * t / a by positivity)
  rw [Real.log_div (mul_pos hb ht).ne' ha.ne', Real.log_mul hb.ne' ht.ne'] at h
  rw [Real.log_div ha.ne' hb.ne']
  have ha0 : a ≠ 0 := ha.ne'
  have h1 : a * (b * t / a) = b * t := by
    field_simp
  have h2 := mul_le_mul_of_nonneg_left h ha.le
  rw [mul_sub a (b * t / a), h1] at h2
  linarith

theorem log_sum_two {a₁ a₂ b₁ b₂ : ℝ} (ha₁ : 0 < a₁) (ha₂ : 0 < a₂)
    (hb₁ : 0 < b₁) (hb₂ : 0 < b₂) :
    (a₁ + a₂) * Real.log ((a₁ + a₂) / (b₁ + b₂)) ≤
      a₁ * Real.log (a₁ / b₁) + a₂ * Real.log (a₂ / b₂) := by
  have ht : 0 < (a₁ + a₂) / (b₁ + b₂) := by positivity
  have h₁ := log_sum_term ha₁ hb₁ ht
  have h₂ := log_sum_term ha₂ hb₂ ht
  have h₃ : b₁ * ((a₁ + a₂) / (b₁ + b₂)) + b₂ * ((a₁ + a₂) / (b₁ + b₂)) = a₁ + a₂ := by
    have hb : b₁ + b₂ ≠ 0 := by positivity
    rw [← add_mul]
    field_simp
  linarith
```
:::
