---
title: "Bổ đề thứ nhất của Le Cam"
source: content/P7-mathematical-statistics/10-contiguity/03-cgla-first-lemma.md
source_hash: "a5fd88b2"
translator: agent
reviewed_by: ""
---

Chỉ xét tỉ số hợp lý dưới một phân phối, làm thế nào để biết hai dãy có liền kề hay không?

## Các phân phối giới hạn của tỉ số

Ta xét hai biến ngẫu nhiên: tỉ số $dQ_n/dP_n$ dưới $P_n$, và tỉ số $dP_n/dQ_n$ dưới $Q_n$. Theo @eq:cgla-mean-ratio, kỳ vọng của mỗi biến không vượt quá $1$. Vì vậy bất đẳng thức Markov cho ta, với mọi $n$ và $K > 0$,
$$ P_n \Big( \frac{dQ_n}{dP_n} > K \Big) \le \frac1K , \qquad Q_n \Big( \frac{dP_n}{dQ_n} > K \Big) \le \frac1K . $$ {#eq:cgla-tight}
Vậy hai dãy phân phối này trên $[0, \infty)$ là chặt. Theo @thm:wconv-prokhorov, mỗi dãy con có một dãy con nữa mà dọc theo đó các tỉ số hội tụ theo phân phối. Một *phân phối giới hạn* của các tỉ số là một giới hạn theo phân phối dọc theo một dãy con nào đó.

Kỳ vọng của $dQ_n/dP_n$ có thể bằng $1$ với mọi $n$ mà kỳ vọng của một phân phối giới hạn vẫn nhỏ hơn. Khi đó một phần của $Q_n$ nằm ở nơi tỉ số ngày càng lớn.

::: example ex:cgla-lost-mass (Một nửa khối lượng chạy ra xa)
Cho $P_n = N(0, 1)$ và cho $Q_n$ là phân phối có mật độ $\frac12 \varphi_0(x - 1) + \frac12 \varphi_0(x - n)$. Tỉ số là
$$ \frac{dQ_n}{dP_n}(x) = \tfrac12 e^{x - 1/2} + \tfrac12 e^{n x - n^2/2} . $$
Số hạng thứ hai tiến tới $0$ với mọi $x$. Vậy dưới $P_n$, tỉ số hội tụ theo phân phối tới $V = \frac12 e^{X - 1/2}$ với $X \sim N(0, 1)$, và $E V = \frac12$. Nửa khối lượng còn lại của $Q_n$ nằm gần $x = n$ (@fig:cgla-first-lemma). Các tập $A_n = \{x > \frac n2\}$ cho thấy $Q_n$ không liền kề với $P_n$.
:::

::: figure fig:cgla-first-lemma {fig=p7-cgla-first-lemma width=0.98 panels=2}
Khối lượng bị mất trong @ex:cgla-lost-mass. (a) Mật độ của $P_n$ (đường liền) và mật độ của $Q_n$ với $n = 5$ (đường nét đứt). (b) Xác suất dưới $Q_n$ để $dQ_n/dP_n$ không vượt quá $K$, theo $\ln K$, với $n = 3$ (đường chấm) và $n = 5$ (đường nét đứt). Đường liền là giới hạn khi $n \to \infty$. Nó luôn ở dưới $\frac12$, là kỳ vọng của phân phối giới hạn $V$.
:::

## Bổ đề

Định lý tiếp theo là **bổ đề thứ nhất của Le Cam**.

::: theorem thm:cgla-first-lemma (Bổ đề thứ nhất của Le Cam) {lean="none: không có trong Mathlib; ở đó chưa có định nghĩa tính liền kề"}
Các khẳng định sau tương đương với nhau.

1. Dãy $Q_n$ liền kề với $P_n$.
2. Mỗi phân phối giới hạn $U$ của $dP_n/dQ_n$ dưới $Q_n$ không có khối lượng tại $0$, tức là $P(U = 0) = 0$.
3. Mỗi phân phối giới hạn $V$ của $dQ_n/dP_n$ dưới $P_n$ có kỳ vọng $E V = 1$.
4. Với mọi $m$ và mọi dãy thống kê $T_n$ nhận giá trị trong $\mathbb{R}^m$: nếu $T_n \to 0$ theo xác suất dưới $P_n$ thì $T_n \to 0$ theo xác suất dưới $Q_n$.
:::

::: proof
Cho $p_n$ và $q_n$ là các mật độ của $P_n$ và $Q_n$ đối với $P_n + Q_n$, và đặt $L_n = dQ_n/dP_n$ và $M_n = dP_n/dQ_n$.

Chứng minh $1 \Rightarrow 2$. Cho $M_n \Rightarrow U$ dưới $Q_n$ dọc theo một dãy con. Với $j = 1, 2, \ldots$, tập $[0, \frac1j)$ mở trong $[0, \infty)$. Vậy theo @thm:wconv-portmanteau có các số $n_1 < n_2 < \cdots$ sao cho $Q_n(M_n < \frac1j) \ge P(U = 0) - \frac1j$ với mọi $n \ge n_j$ thuộc dãy con. Với $n$ thuộc dãy con và $n_j \le n < n_{j + 1}$, đặt $A_n = \{ q_n > 0, \, p_n < \frac1j q_n \}$. Với mọi $n$ khác, đặt $A_n = \emptyset$. Khi đó $P_n(A_n) \le \frac1j Q_n(A_n) \le \frac1j$, nên $P_n(A_n) \to 0$. Do tính liền kề, $Q_n(A_n) \to 0$. Nhưng $Q_n(A_n) \ge P(U = 0) - \frac1j$ với $n$ thuộc dãy con. Vậy $P(U = 0) = 0$.

Chứng minh $2 \Rightarrow 3$. Khối lượng của $Q_n$ ở nơi $L_n$ lớn chính là khối lượng ở nơi $M_n$ nhỏ. Cho $L_n \Rightarrow V$ dưới $P_n$ dọc theo một dãy con. Ta lấy một dãy con nữa mà dọc theo đó cũng có $M_n \Rightarrow U$ dưới $Q_n$. Theo @eq:cgla-split,
$$ E_{P_n} \big[ L_n \, \mathbf{1} \{ L_n > K \} \big] = Q_n \big( 0 < M_n < \tfrac1K \big) \le Q_n \big( M_n \le \tfrac1K \big) . $$
Tập $[0, \frac1K]$ đóng. Vậy giới hạn trên của vế phải không vượt quá $P(U \le \frac1K)$. Khi $K \to \infty$, số này tiến tới $P(U = 0) = 0$. Mỗi biến $L_n$ riêng lẻ đều khả tích, nên các $L_n$ trong dãy con khả tích đều. Tương tự, $E_{P_n} L_n = 1 - Q_n(M_n = 0) \to 1$. Theo @prop:wconv-ui-means, $E V = \lim E_{P_n} L_n = 1$.

Chứng minh $3 \Rightarrow 1$. Giả sử $P_n(A_n) \to 0$, nhưng $Q_n(A_n)$ không tiến tới $0$. Khi đó có $\varepsilon > 0$ và một dãy con với $Q_n(A_n) \ge \varepsilon$, và một dãy con nữa mà dọc theo đó $L_n \Rightarrow V$ dưới $P_n$. Với mọi $K > 0$, @eq:cgla-split cho ta
$$ \begin{aligned} Q_n(A_n) &= 1 - Q_n(A_n^c) \le 1 - E_{P_n} \big[ \mathbf{1}_{A_n^c} \min(L_n, K) \big] \\ &\le 1 - E_{P_n} \min(L_n, K) + K P_n(A_n) . \end{aligned} $$
Hàm $\min(x, K)$ bị chặn và liên tục. Vậy vế phải tiến tới $1 - E \min(V, K)$. Khi $K \to \infty$, số này tiến tới $1 - E V = 0$ theo định lý hội tụ đơn điệu. Điều này mâu thuẫn với $Q_n(A_n) \ge \varepsilon$.

Chứng minh $1 \Leftrightarrow 4$. Nếu $Q_n$ liền kề với $P_n$ và $P_n(\lvert T_n \rvert > \varepsilon) \to 0$ thì $Q_n(\lvert T_n \rvert > \varepsilon) \to 0$. Để chứng minh chiều ngược lại, cho $P_n(A_n) \to 0$ và đặt $T_n = \mathbf{1}_{A_n}$. Khi đó $T_n \to 0$ theo xác suất dưới $P_n$, nên điều đó cũng đúng dưới $Q_n$, tức là $Q_n(A_n) \to 0$.
:::

Một phân phối giới hạn trả lời câu hỏi theo cả hai chiều. Nếu $dQ_n/dP_n \Rightarrow V$ dưới $P_n$, thì khẳng định 3, cùng với khẳng định 2 sau khi đổi vai trò của hai dãy, nói rằng:

- dãy $Q_n$ liền kề với $P_n$ khi và chỉ khi $E V = 1$;
- dãy $P_n$ liền kề với $Q_n$ khi và chỉ khi $P(V > 0) = 1$.

Trong @ex:cgla-lost-mass, ta có $V > 0$ nhưng $E V = \frac12$. Vậy $P_n$ liền kề với $Q_n$, còn chiều ngược lại thì sai. Với các phân phối đều của @ex:cgla-not-contiguous, tỉ số là hằng số $(1 + \frac hn)^{-n}$ dưới $P_n$, nên $V = e^{-h}$.

Khẳng định 4 nói rằng một sai số $o_P(1)$ dưới $P_n$ cũng là một sai số $o_P(1)$ dưới $Q_n$. Ở đây $o_P(1)$ là ký hiệu cho một vectơ ngẫu nhiên bất kỳ tiến tới $0$ theo xác suất.

## Trường hợp chuẩn

Với các mẫu lớn, lôgarit của tỉ số thường có phân phối gần chuẩn. Ta viết $\ln 0 = - \infty$. Nếu $\ln (dQ_n/dP_n)$ hội tụ theo phân phối tới một biến ngẫu nhiên có giá trị hữu hạn thì xác suất dưới $P_n$ của biến cố $dQ_n/dP_n = 0$ tiến tới $0$.

::: corollary cor:cgla-log-normal (Lôgarit có giới hạn chuẩn) {lean="none: dựa trên thm:cgla-first-lemma"}
Cho $\ln \frac{dQ_n}{dP_n} \Rightarrow N(\mu, \sigma^2)$ dưới $P_n$, với $\sigma \ge 0$.

1. Dãy $P_n$ liền kề với $Q_n$, và $\mu \le - \frac12 \sigma^2$.
2. Dãy $Q_n$ liền kề với $P_n$ khi và chỉ khi $\mu = - \frac12 \sigma^2$. Trong trường hợp này, hai dãy liền kề lẫn nhau.
:::

::: proof
Hàm mũ liên tục, nên $dQ_n/dP_n \Rightarrow V = e^W$ với $W \sim N(\mu, \sigma^2)$. Vì $V > 0$ nên $P_n$ liền kề với $Q_n$. Kỳ vọng là $E V = e^{\mu + \sigma^2/2}$, kể cả khi $\sigma = 0$. Ta có $E \min(V, K) = \lim_n E_{P_n} \min(L_n, K) \le 1$ với mọi $K$, nên $E V \le 1$. Đó là bất đẳng thức trong phần 1. Hơn nữa, $E V = 1$ khi và chỉ khi $\mu = - \frac12 \sigma^2$.
:::

::: example ex:cgla-coin (Lôgarit trong trường hợp đồng xu)
Cho $P_n$ là phân phối của $n$ lần tung một đồng xu cân đối, và $Q_n$ là phân phối của $n$ lần tung với xác suất ngửa $\frac12 + \frac{h}{\sqrt n}$. Với số mặt ngửa $S$ và $\delta = 2h/\sqrt n$, lôgarit của tỉ số là $S \ln (1 + \delta) + (n - S) \ln (1 - \delta)$. Với $Z_n = (S - \frac n2)/(\frac12 \sqrt n)$, biểu thức này bằng
$$ \ln \frac{dQ_n}{dP_n} = \frac n2 \ln \big( 1 - \delta^2 \big) + \frac{\sqrt n}{2} Z_n \ln \frac{1 + \delta}{1 - \delta} . $$
Số hạng thứ nhất tiến tới $-2 h^2$, và hệ số của $Z_n$ tiến tới $2h$. Theo định lý giới hạn trung tâm và @thm:wconv-slutsky, lôgarit này hội tụ theo phân phối tới $2 h Z - 2 h^2$ với $Z \sim N(0, 1)$. Đó là phân phối $N(-2h^2, 4h^2)$. Vậy hai dãy liền kề lẫn nhau. Với $n = 100$ và $h = 1$, lôgarit này có kỳ vọng $-2.041$ và độ lệch chuẩn $2.027$, gần với các giới hạn $-2$ và $2$.
:::

::: check chk:cgla-first-lemma
1. Cho $dQ_n/dP_n \Rightarrow V$ dưới $P_n$, trong đó $V$ bằng $0$ hoặc $2$, mỗi giá trị có xác suất $\frac12$. Hai dãy liền kề theo những chiều nào?
2. Cho $\ln (dQ_n/dP_n) \Rightarrow N(-1, 1)$ dưới $P_n$. Bao nhiêu khối lượng bị mất trong giới hạn?
3. Bước $2 \Rightarrow 3$ dùng khẳng định 2 ở chỗ nào?
:::
