---
title: "Thông tin không đầy đủ một phía"
source: content/C21-game-theory/07-repeated-games/08-rpgm-cav-u.md
source_hash: "a8f54ec1"
translator: agent
reviewed_by: ""
---

Trong các trò chơi cho đến giờ, cả hai người chơi đều biết trò chơi giai đoạn. Bây giờ cho một người chơi biết nhiều hơn. Hai người chơi chơi một trò chơi ma trận tổng bằng không nhiều lần, và chỉ người chơi 1 biết đó là ma trận nào. Mỗi hành động mà người chơi 1 thực hiện có thể cho người chơi 2 biết một điều gì đó về ma trận. Nếu người chơi 1 dùng hiểu biết của mình, anh có thể để lộ nó; nếu anh giấu nó, anh không thể dùng nó. Ta tìm chính xác hiểu biết của anh có giá trị bao nhiêu trong một trò chơi dài. Câu trả lời là một hàm lõm, và chứng minh của nó dùng các martingale.

## Trò chơi

::: definition def:rpgm-incomplete (Trò chơi lặp với thông tin không đầy đủ một phía) {lean="none: không dự định nối với Lean"}
Cho $K$, $I$ và $J$ là các tập hữu hạn, cho $G^k \in \mathbb{R}^{I \times J}$ là một ma trận với mỗi $k \in K$, và cho $p \in \Delta(K)$. Trò chơi lặp với **thông tin không đầy đủ một phía** $\Gamma_n(p)$ được chơi như sau.

- May rủi chọn $k \in K$ theo luật $p$. Người chơi 1 được cho biết $k$, còn người chơi 2 thì không.
- Trong mỗi kỳ $t = 1, \dots, n$, các người chơi chọn $i_t \in I$ và $j_t \in J$ cùng một lúc. Sau đó cả hai thấy $(i_t, j_t)$. Không ai thấy các lợi ích.
- Người chơi 2 trả cho người chơi 1 số tiền $\frac1n \sum_{t = 1}^n G^k_{i_t j_t}$.
:::

Một lịch sử có độ dài $t$ là $h = (i_1, j_1, \dots, i_t, j_t)$. Một chiến lược hành vi của người chơi 1 là một họ $\sigma = (\sigma^k)_{k \in K}$ các ánh xạ từ các lịch sử vào $\Delta(I)$, và một chiến lược hành vi của người chơi 2 là một ánh xạ $\tau$ từ các lịch sử vào $\Delta(J)$. Trò chơi là một trò chơi dạng mở rộng hữu hạn (@def:exgm-extensive-game) trong đó cả hai người chơi đều có nhớ hoàn hảo. Định lý minimax (@thm:zsum-minimax), áp dụng cho dạng chiến lược hữu hạn của nó, cho một giá trị $v_n(p)$. Theo định lý Kuhn (@thm:exgm-kuhn), các chiến lược hỗn hợp và các chiến lược hành vi cho cùng các lợi ích, nên
$$ v_n(p) = \max_\sigma \min_\tau \gamma_n(\sigma, \tau) = \min_\tau \max_\sigma \gamma_n(\sigma, \tau) , $$
trong đó $\gamma_n$ là khoản trả kỳ vọng và $\sigma$ và $\tau$ chạy trên các chiến lược hành vi.

Một chiến lược $\sigma$ là **không tiết lộ** nếu $\sigma^k(h)$ không phụ thuộc vào $k$, với mọi $k$ có $p^k > 0$. Khi đó các hành động của người chơi 1 không cho người chơi 2 biết gì. Nếu người chơi 1 dùng một chiến lược không tiết lộ, thực chất anh chơi *trò chơi trung bình*
$$ D(p) = \sum_{k \in K} p^k G^k \in \mathbb{R}^{I \times J} $$
trong mỗi kỳ. Cho $u(p) = \mathrm{val}(D(p))$ là giá trị của nó. Người chơi 1 có thể nhận $u(p)$ trong mỗi kỳ bằng cách chơi một chiến lược tối ưu $x(p)$ của $D(p)$ trong mọi kỳ, bất kể điều gì đã xảy ra trước đó, nên $v_n(p) \ge u(p)$.

Đặt $C = \max_{k, i, j} \lvert G^k_{ij} \rvert$. Mỗi phần tử của $D(p) - D(q)$ là $\sum_k (p^k - q^k) G^k_{ij}$, nên giá trị tuyệt đối của nó nhiều nhất bằng $C \lVert p - q \rVert_1$. Theo @prop:zsum-value-lipschitz,
$$ \lvert u(p) - u(q) \rvert \le C \lVert p - q \rVert_1 . $$ {#eq:rpgm-u-lipschitz}

## Phép lõm hóa

::: definition def:rpgm-cav (Phép lõm hóa) {lean="none: không dự định nối với Lean"}
Cho $f \colon \Delta(K) \to \mathbb{R}$ bị chặn. Một *phép tách* của $p$ là một họ hữu hạn các điểm $p_1, \dots, p_L \in \Delta(K)$ cùng với các trọng số $\lambda \in \Delta(\{ 1, \dots, L \})$ sao cho $\sum_l \lambda_l p_l = p$. **Phép lõm hóa** của $f$ là
$$ \operatorname{cav} f(p) = \sup \Bigl\{ \sum_{l} \lambda_l f(p_l) : (p_l, \lambda_l)_l \text{ là một phép tách của } p \Bigr\} . $$
:::

::: lemma lem:rpgm-cav (Phép lõm hóa là hàm lõm nhỏ nhất nằm trên) {lean="none: không dự định nối với Lean"}
Cho $f \colon \Delta(K) \to \mathbb{R}$ bị chặn. Khi đó $\operatorname{cav} f$ là [[concave-function|lõm]], $\operatorname{cav} f \ge f$, và $\operatorname{cav} f \le g$ với mọi hàm lõm $g \ge f$. Một hàm lõm $g$ trên $\Delta(K)$ thỏa mãn $\mathbb{E} \, g(P) \le g(\mathbb{E} P)$ với mỗi điểm ngẫu nhiên $P$ của $\Delta(K)$ có hữu hạn giá trị.
:::

::: proof
Kế hoạch là chứng minh bất đẳng thức cho các điểm ngẫu nhiên trước, rồi kết hợp các phép tách. Bất đẳng thức là mệnh đề $g(\sum_l \lambda_l p_l) \ge \sum_l \lambda_l g(p_l)$ cho các họ hữu hạn. Với hai điểm, nó là định nghĩa của tính lõm. Nếu nó đúng với $L - 1$ điểm và $\lambda_L < 1$, viết $\sum_{l \le L} \lambda_l p_l = (1 - \lambda_L) q + \lambda_L p_L$ với $q = \sum_{l < L} \lambda_l p_l / (1 - \lambda_L)$, và dùng trường hợp hai điểm rồi trường hợp $L - 1$ điểm.

Phép tách tầm thường với $L = 1$ cho $\operatorname{cav} f \ge f$. Các tổng trong định nghĩa nằm dưới $\sup f$, nên $\operatorname{cav} f$ hữu hạn. Nếu $g \ge f$ lõm và $(p_l, \lambda_l)$ là một phép tách của $p$, thì $\sum_l \lambda_l f(p_l) \le \sum_l \lambda_l g(p_l) \le g(p)$, nên $\operatorname{cav} f(p) \le g(p)$. Với tính lõm, cho $p = \theta p' + (1 - \theta) p''$ với $\theta \in [0, 1]$, và cho $\varepsilon > 0$. Chọn các phép tách của $p'$ và của $p''$ có các tổng vượt quá $\operatorname{cav} f(p') - \varepsilon$ và $\operatorname{cav} f(p'') - \varepsilon$. Các điểm của cả hai, với các trọng số được nhân với $\theta$ và với $1 - \theta$, lập thành một phép tách của $p$. Vậy $\operatorname{cav} f(p) \ge \theta \operatorname{cav} f(p') + (1 - \theta) \operatorname{cav} f(p'') - \varepsilon$ với mọi $\varepsilon > 0$.
:::

## Định lý Aumann và Maschler

::: theorem thm:rpgm-cav-u (Định lý cav u) {lean="none: không dự định nối với Lean"}
Với mỗi $n \ge 1$ và mỗi $p \in \Delta(K)$,
$$ \operatorname{cav} u(p) \le v_n(p) \le \operatorname{cav} u(p) + \frac{C}{\sqrt{n}} \sum_{k \in K} \sqrt{p^k (1 - p^k)} . $$ {#eq:rpgm-cav-u}
Nói riêng $v_n \to \operatorname{cav} u$ đều trên $\Delta(K)$ khi $n \to \infty$.
:::

Kế hoạch của chứng minh là như sau.

- Với cận dưới, người chơi 1 tách $p$ bằng một phép rút thăm riêng phụ thuộc vào $k$, rồi chơi một chiến lược không tiết lộ. Khi đó người chơi 2 tin $p_l$ với xác suất $\lambda_l$.
- Với cận trên, người chơi 2 theo dõi các niềm tin $p_t$ về $k$ và chơi tối ưu trong $D(p_t)$. Người chơi 1 chỉ được lợi hơn $u(p_t)$ đúng bằng mức anh làm dịch chuyển các niềm tin.
- Các niềm tin lập thành một martingale. Các bước dịch chuyển của nó có tổng độ lớn kỳ vọng $O(\sqrt{n})$, và $\mathbb{E} \, u(p_t) \le \operatorname{cav} u(p)$.

::: proof
*Cận dưới.* Cho $(p_l, \lambda_l)_{l \le L}$ là một phép tách của $p$ với mọi $\lambda_l > 0$. Với $k$ có $p^k > 0$, đặt $\mu^k(l) = \lambda_l p_l^k / p^k$. Các số này ít nhất bằng $0$, và tổng của chúng trên $l$ là $p^k / p^k = 1$. Cho người chơi 1, khi được cho biết $k$, rút $l$ theo luật $\mu^k$, rồi chơi $x(p_l)$ trong mọi kỳ, một cách độc lập. Khi đó may rủi và người chơi 1 chọn cặp $(k, l)$ với xác suất $p^k \mu^k(l) = \lambda_l p_l^k$. Vậy $l$ có luật $\lambda$, và khi biết $l$, trạng thái $k$ có luật $p_l$.

Cho người chơi 2 dùng một chiến lược hành vi bất kỳ $\tau$. Khi biết $l$, các hành động của cả hai người chơi được tạo từ các lần rút riêng của các người chơi, và các lần rút này không phụ thuộc vào $k$. Vậy, khi biết $l$ và một lịch sử $h$ có độ dài $t - 1$, trạng thái $k$ vẫn có luật $p_l$, và $i_t$ và $j_t$ được rút một cách độc lập theo các luật $x(p_l)$ và $\tau(h)$. Khoản trả kỳ vọng của kỳ $t$ khi biết $(l, h)$ là
$$ \sum_k p_l^k \, x(p_l)^{\mathsf T} G^k \tau(h) = x(p_l)^{\mathsf T} D(p_l) \, \tau(h) \ge u(p_l) . $$
Lấy trung bình trên $h$ và $l$: khoản trả ít nhất bằng $\sum_l \lambda_l u(p_l)$ chống lại mọi $\tau$. Vậy $v_n(p) \ge \sum_l \lambda_l u(p_l)$, và cận trên đúng trên các phép tách cho $v_n(p) \ge \operatorname{cav} u(p)$.

*Các niềm tin.* Cố định một chiến lược hành vi $\sigma$ của người chơi 1, và một chiến lược hành vi $\tau$ của người chơi 2. Với một lịch sử $h$ có độ dài $t - 1$ có xác suất dương, cho $p_t(h) \in \Delta(K)$ là luật có điều kiện của $k$ khi biết $h$, và đặt $\bar\sigma(h) = \sum_k p_t^k(h) \, \sigma^k(h)$. Vậy $p_1 = p$. Hành động $j_t$ không phụ thuộc vào $k$ khi biết $h$. Nếu $i_t = i$, quy tắc Bayes cho
$$ p_{t + 1}^k = \frac{p_t^k \, \sigma^k(h)(i)}{\bar\sigma(h)(i)} , $$
với mỗi $i$ có $\bar\sigma(h)(i) > 0$. Viết $\Delta_t^k = p_{t + 1}^k - p_t^k$. Khi biết $h$,
$$ \begin{aligned} \mathbb{E}[\Delta_t^k \mid h] &= \sum_i \bigl( p_t^k \sigma^k(h)(i) - \bar\sigma(h)(i) \, p_t^k \bigr) = 0 , \\ \mathbb{E} \bigl[ \lvert \Delta_t^k \rvert \bigm| h \bigr] &= p_t^k \, \bigl\lVert \sigma^k(h) - \bar\sigma(h) \bigr\rVert_1 . \end{aligned} $$ {#eq:rpgm-belief-moves}
Vậy với mỗi $k$, các niềm tin $p_1^k, \dots, p_{n + 1}^k$ lập thành một martingale (@def:mart-martingale) đối với các lịch sử. Mỗi $p_t$ nhận hữu hạn giá trị. Phần thứ nhất của @eq:rpgm-belief-moves làm cho các bước dịch chuyển trực giao: với $s < t$, $\Delta_s^k$ được xác định bởi lịch sử có độ dài $t - 1$, nên $\mathbb{E}[\Delta_s^k \Delta_t^k] = 0$. Đây là @eq:mconv-orthogonal trong bối cảnh hữu hạn của ta, và nó cho
$$ \sum_{t = 1}^n \mathbb{E} \bigl[ (\Delta_t^k)^2 \bigr] = \mathbb{E} \bigl[ (p_{n + 1}^k)^2 \bigr] - (p^k)^2 \le \mathbb{E} \bigl[ p_{n + 1}^k \bigr] - (p^k)^2 = p^k (1 - p^k) , $$
vì $(p^k_{n + 1})^2 \le p^k_{n + 1}$ và $\mathbb{E} \, p_{n + 1}^k = p^k$.

*Cận trên.* Cho trước $\sigma$, cho $\tau$ chơi, sau mỗi lịch sử $h$ có độ dài $t - 1$, một chiến lược tối ưu $y(p_t(h))$ của người chơi 2 trong $D(p_t(h))$. Khi biết $h$, khoản trả kỳ vọng của kỳ $t$ là
$$ \begin{aligned} \sum_k p_t^k \, \sigma^k(h)^{\mathsf T} G^k y &= \bar\sigma(h)^{\mathsf T} D(p_t) \, y + \sum_k p_t^k \bigl( \sigma^k(h) - \bar\sigma(h) \bigr)^{\mathsf T} G^k y \\ &\le u(p_t) + C \sum_k p_t^k \bigl\lVert \sigma^k(h) - \bar\sigma(h) \bigr\rVert_1 , \end{aligned} $$
với $y = y(p_t)$, vì $y$ giữ lợi ích trong $D(p_t)$ ở mức nhiều nhất $u(p_t)$. Theo @eq:rpgm-belief-moves, tổng cuối bằng $\mathbb{E}[\sum_k \lvert \Delta_t^k \rvert \mid h]$. Bây giờ $u \le \operatorname{cav} u$, và $\operatorname{cav} u$ lõm theo @lem:rpgm-cav, nên $\mathbb{E} \, u(p_t) \le \operatorname{cav} u(\mathbb{E} \, p_t) = \operatorname{cav} u(p)$. Theo bất đẳng thức Cauchy-Schwarz, dùng cho kỳ vọng rồi cho tổng trên $t$,
$$ \sum_{t = 1}^n \mathbb{E} \lvert \Delta_t^k \rvert \le \sum_{t = 1}^n \sqrt{\mathbb{E} \bigl[ (\Delta_t^k)^2 \bigr]} \le \sqrt{n} \, \sqrt{p^k (1 - p^k)} . $$
Cộng trên $t$ và chia cho $n$: $\gamma_n(\sigma, \tau) \le \operatorname{cav} u(p) + \frac{C}{\sqrt n} \sum_k \sqrt{p^k (1 - p^k)}$. Vì $v_n(p) = \max_\sigma \min_\tau \gamma_n(\sigma, \tau)$, điều này chặn $v_n(p)$.

Tổng $\sum_k \sqrt{p^k (1 - p^k)}$ nhiều nhất bằng $\lvert K \rvert / 2$, nên sự hội tụ là đều.
:::

Như vậy người chơi 1 tiết lộ thông tin của mình theo một cách đơn giản, nếu có tiết lộ: lúc bắt đầu anh tách niềm tin của người chơi 2, và sau đó anh không tiết lộ gì. Trong giới hạn, hiểu biết của anh có giá trị $\operatorname{cav} u(p) - u(p)$ mỗi kỳ. Zamir phát biểu @eq:rpgm-cav-u thành Mệnh đề 3.15 của ông và giới hạn thành Định lý 3.16, mà ông ghi công cho Aumann và Maschler (1967) [@zamir1992, pp. 124 and 125]. Ông gọi cách xây dựng cận dưới là thủ tục tách [@zamir1992, p. 118]. Renault phát biểu cùng định lý đó với một giá trị đều, và ghi năm của nó là 1966 [@renault2015].

## Ba ví dụ

Cho $K = \{ 1, 2 \}$, và viết $p$ cho $p^1$. Ba trò chơi lấy từ Zamir, người xét chúng trong phần mở đầu của ông và lại xét sau định lý [@zamir1992, pp. 111, 112, 129 and 130].

::: example ex:rpgm-cav-examples (Giấu, tiết lộ, và tiết lộ một phần)
*Giấu.* Cho $G^1 = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ và $G^2 = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$. Khi đó $D(p)$ là ma trận đường chéo với các phần tử $p$ và $1 - p$, và $u(p) = p(1 - p)$. Hàm này lõm, nên $\operatorname{cav} u = u$, và $v_n(p) \to p(1 - p)$. Trong một kỳ, người chơi 1 chơi hàng trên trong trạng thái 1 và hàng dưới trong trạng thái 2, và anh nhận $v_1(p) = \min(p, 1 - p) > p(1 - p)$ với $0 < p < 1$. Trong một trò chơi dài, cách dùng thông tin này sẽ để lộ nó, và nó không có giá trị gì trong giới hạn. Zamir cho biết rằng ở đây $v_n(p) - p(1 - p)$ là $O((\ln n)/n)$ [@zamir1992, p. 129].

*Tiết lộ.* Cho $G^1 = \begin{pmatrix} -1 & 0 \\ 0 & 0 \end{pmatrix}$ và $G^2 = \begin{pmatrix} 0 & 0 \\ 0 & -1 \end{pmatrix}$. Khi đó $u(p) = -p(1 - p)$, là hàm lồi, và $\operatorname{cav} u = 0$. Người chơi 1 nhận $0$ trong mọi kỳ bằng cách chơi hàng dưới trong trạng thái 1 và hàng trên trong trạng thái 2. Điều này tiết lộ $k$ ngay lập tức, nhưng người chơi 2 không thể dùng nó. Không khoản trả nào dương, nên $v_n = 0$ với mọi $n$.

*Tiết lộ một phần.* Cho
$$ G^1 = \begin{pmatrix} 4 & 0 & 2 \\ 4 & 0 & -2 \end{pmatrix} , \qquad G^2 = \begin{pmatrix} 0 & 4 & -2 \\ 0 & 4 & 2 \end{pmatrix} . $$
Hai cột đầu của $D(p)$ là hằng, với các phần tử $4p$ và $4 - 4p$. Cột thứ ba có các phần tử $4p - 2$ và $2 - 4p$, và khoản trả của nó là $\lvert 4p - 2 \rvert$ khi người chơi 1 chọn hàng tốt hơn. Vậy $u(p) = \min(4p, 4 - 4p, \lvert 4p - 2 \rvert)$, và
$$ \operatorname{cav} u(p) = \min(4p, \, 1, \, 4 - 4p) . $$
Tại $p = \frac12$, $u = 0$ nhưng $\operatorname{cav} u = 1$, từ phép tách thành $\frac14$ và $\frac34$ với các trọng số $\frac12$. Trong $D(\frac14)$, hàng dưới bảo đảm $1$, và trong $D(\frac34)$, hàng trên cũng vậy. Vậy theo chứng minh, người chơi 1 chơi hàng trên mãi mãi với xác suất $\frac34$ trong trạng thái 1 và $\frac14$ trong trạng thái 2, và chơi hàng dưới mãi mãi trong trường hợp còn lại. Sau kỳ đầu tiên, người chơi 2 tin trạng thái 1 với xác suất $\frac34$ hoặc $\frac14$, và người chơi 1 nhận ít nhất $1$ mỗi kỳ. Các hàm $u$ và $\operatorname{cav} u$ được vẽ trong @fig:rpgm-cav-u.
:::

::: figure fig:rpgm-cav-u {fig=c21-rpgm-cav-u width=0.6}
Trò chơi tiết lộ một phần. Hàm $u$ có bốn mảnh và bằng không tại $p = 0, \frac12, 1$. Phép lõm hóa $\operatorname{cav} u$ của nó là đường nét đứt, với giá trị $1$ trên $[\frac14, \frac34]$. Tại $p = \frac12$, phép tách tối ưu đưa niềm tin của người chơi 2 đến $\frac14$ hoặc $\frac34$.
:::

::: check chk:rpgm-cav-u
1. Trong trò chơi giấu, tính $u(\frac12)$, $v_1(\frac12)$ và cận của @eq:rpgm-cav-u cho $v_4(\frac12)$.
2. Trong trò chơi tiết lộ một phần, tại sao người chơi 1 không tiết lộ $k$ hoàn toàn tại $p = \frac12$?
:::
