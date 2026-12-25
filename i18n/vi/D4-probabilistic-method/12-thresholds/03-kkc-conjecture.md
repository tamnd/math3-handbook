---
title: "Giả thuyết và dạng phân số của nó"
source: content/D4-probabilistic-method/12-thresholds/03-kkc-conjecture.md
source_hash: "bd5f411b"
translator: agent
reviewed_by: ""
---

@thm:kkc-q-le-pc cho $q(\mathcal{F}) \le p_c(\mathcal{F})$, và @prop:kkc-log-gap cho thấy $p_c$ có thể lớn hơn $q$ một thừa số cỡ $\ln \ell$. Kahn và Kalai đoán rằng một thừa số lôgarit là trường hợp xấu nhất.

::: remark rem:kkc-conjecture (Giả thuyết Kahn và Kalai, dạng mạnh)
Năm 2007, Kahn và Kalai đưa ra giả thuyết rằng $p_c(\mathcal{F}) \le K \, q(\mathcal{F}) \, \ln |X|$ với một hằng số $K$, khi $|X| \ge 2$ [@kahnkalai2007]. Dạng được dùng ngày nay có đại lượng nhỏ hơn $\ell(\mathcal{F})$ ở chỗ của $|X|$. Nó nói rằng có một hằng số $K$ với tính chất sau. Với mỗi tập hữu hạn $X$ và mỗi họ tăng không tầm thường $\mathcal{F}$ gồm các tập con của $X$ có $\ell(\mathcal{F}) \ge 2$,
$$ p_c(\mathcal{F}) \le K \, q(\mathcal{F}) \, \ln \ell(\mathcal{F}) . $$
Hằng số này không phụ thuộc vào $X$ hay vào $\mathcal{F}$.
:::

Điều kiện $\ell \ge 2$ chỉ để tránh $\ln 1 = 0$. Nếu $\ell = 1$, các phần tử tối tiểu là các điểm của một tập $A$ có $a$ điểm, và $\mathcal{F}$ là họ các tập giao với $A$. Khi đó $q = 1/(2a)$ và $p_c = 1 - 2^{-1/a} \le (\ln 2)/a = 2 \ln 2 \cdot q$. Cả hai trường hợp đều khớp với dạng $p_c \le K q \big( \lfloor \log_2 \ell \rfloor + 1 \big)$ của @sec:kkc-park-pham.

Giả thuyết này mạnh vì $q$ thường dễ tìm sai khác một thừa số hằng. Với các cặp ghép hoàn hảo của phần mở đầu, các bộ ba tại một đỉnh tạo thành một phủ, nên $q \ge 1/\big((n - 1)(n - 2)\big)$, và @sec:kkc-consequences cho thấy $q$ nhiều nhất là cỡ $n^{-2}$. Vậy giả thuyết cho ngay một cận cỡ $\ln n / n^2$ cho $p_c$, tức là kết quả của Johansson, Kahn và Vu. Phần khó là một cận trên cho $p_c$ mà không cần biết gì về cấu trúc của $\mathcal{F}$.

## Phủ yếu

M. Talagrand đề xuất một dạng của giả thuyết với một đại lượng lớn hơn ở chỗ của $q$ [@talagrand2010]. Một phủ dùng mỗi tập một lần. Một phủ yếu có thể dùng một tập với một trọng số phân số.

::: definition def:kkc-fractional (Phủ yếu, ngưỡng kỳ vọng phân số)
Cho $\mathcal{F}$ là một họ tăng không tầm thường với họ các phần tử tối tiểu $\mathcal{H}$. Một *phủ yếu* của $\mathcal{F}$ là một hàm $g$ từ các tập con của $X$ vào $[0, \infty)$ sao cho
$$ \sum_{T \subseteq S} g(T) \ge 1 \quad \text{với mỗi } S \in \mathcal{H} . $$
Chi phí của nó tại $p$ là $\sum_{T \subseteq X} g(T) \, p^{|T|}$. Họ tăng là *$p$-nhỏ yếu* khi nó có một phủ yếu với chi phí tại $p$ nhiều nhất là $1/2$. **Ngưỡng kỳ vọng phân số** $q_f(\mathcal{F})$ là cận trên đúng của các $p \in [0, 1]$ mà tại đó $\mathcal{F}$ là $p$-nhỏ yếu.
:::

::: lean def:kkc-fractional
:::

Chi phí của một phủ yếu cố định không giảm theo $p$. Vậy nếu $\mathcal{F}$ là $p$-nhỏ yếu thì nó là $p'$-nhỏ yếu với mỗi $p' \le p$. Hàm chỉ thị của một phủ $\mathcal{G}$, tức là hàm bằng $1$ trên $\mathcal{G}$ và bằng $0$ ở chỗ khác, là một phủ yếu có cùng chi phí. Vậy mỗi họ tăng $p$-nhỏ đều là $p$-nhỏ yếu.

::: proposition prop:kkc-fractional (Ngưỡng phân số nằm ở giữa) {lean="none: `q_f ≤ p_c` needs a duality argument; the proof is long"}
Với mỗi họ tăng không tầm thường $\mathcal{F}$, ta có $q(\mathcal{F}) \le q_f(\mathcal{F}) \le p_c(\mathcal{F})$.
:::

::: proof
Họ tăng là $q$-nhỏ tại $q = q(\mathcal{F})$, nên nó là $q$-nhỏ yếu, và $q \le q_f$ theo định nghĩa của cận trên đúng.

Với cận thứ hai, cho $g$ là một phủ yếu có chi phí tại $p$ nhiều nhất là $1/2$, và đặt $Y = \sum_{T \subseteq X_p} g(T)$. Nếu $X_p \in \mathcal{F}$ thì $X_p$ chứa một $S \in \mathcal{H}$ nào đó, và $Y \ge \sum_{T \subseteq S} g(T) \ge 1$, vì $g \ge 0$. Theo bất đẳng thức Markov (@thm:markov-inequality),
$$ \mu_p(\mathcal{F}) \le \mathbb{P}(Y \ge 1) \le \mathbb{E}[Y] = \sum_{T \subseteq X} g(T) \, \mathbb{P}(T \subseteq X_p) = \sum_{T \subseteq X} g(T) \, p^{|T|} \le \frac{1}{2} . $$
Vậy $p \le p_c(\mathcal{F})$, vì $\mu_p(\mathcal{F})$ tăng ngặt. Điều này đúng với mỗi $p$ mà tại đó $\mathcal{F}$ là $p$-nhỏ yếu, nên cận trên đúng $q_f(\mathcal{F})$ nhiều nhất là $p_c(\mathcal{F})$.
:::

Talagrand đưa ra giả thuyết về cận $p_c \le K q_f \ln \ell$. Vì $q \le q_f$, giả thuyết này yếu hơn giả thuyết Kahn và Kalai. Nó được chứng minh trước, năm 2019, bởi K. Frankston, J. Kahn, B. Narayanan và J. Park [@frankston2021]. Trong @sec:kkc-park-pham, nó là một hệ quả của định lý mạnh hơn.

## Độ đo trải

Một cận trên cho $q_f$, và do đó cho $q$, đến từ một phần tử tối tiểu ngẫu nhiên không ưu tiên tập nhỏ nào. Chứng minh của @prop:kkc-log-gap đã dùng tập ngang ngẫu nhiên đều theo cách này.

::: definition def:kkc-spread (Độ đo trải)
Cho $\mathcal{H}$ là một họ khác rỗng các tập con của $X$, và cho $\tau > 0$. Một độ đo xác suất $\nu$ trên $\mathcal{H}$ là một **độ đo trải** với tham số $\tau$, hay $\tau$-trải, khi
$$ \nu \big( \{ S \in \mathcal{H} : T \subseteq S \} \big) \le \tau^{|T|} \quad \text{với mỗi } T \subseteq X . $$
Họ $\mathcal{H}$ là $\tau$-trải khi độ đo đều trên $\mathcal{H}$ là $\tau$-trải.
:::

::: lean def:kkc-spread
:::

Với $T = \emptyset$, điều kiện trở thành $1 \le 1$. Với một điểm $x$, nó nói rằng một phần tử ngẫu nhiên chứa $x$ với xác suất nhiều nhất là $\tau$. Với $T$ lớn hơn, cận giảm theo $|T|$, như với một tập có các điểm được chọn độc lập với xác suất $\tau$.

::: proposition prop:kkc-spread-bound (Một độ đo trải chặn các ngưỡng) {lean="none: a double count with the spread measure; the proof is long"}
Cho $\mathcal{F}$ là một họ tăng không tầm thường mà họ các phần tử tối tiểu $\mathcal{H}$ của nó mang một độ đo $\tau$-trải. Khi đó mọi phủ yếu của $\mathcal{F}$ có chi phí ít nhất là $1$ tại mỗi $p \ge \tau$. Nói riêng, $q_f(\mathcal{F}) \le \tau$ và $q(\mathcal{F}) < \tau$.
:::

::: proof
Cho $\nu$ là độ đo đó, cho $S$ là một phần tử ngẫu nhiên của $\mathcal{H}$ có luật $\nu$, và cho $g$ là một phủ yếu. Mỗi giá trị của $S$ thỏa mãn $\sum_{T \subseteq S} g(T) \ge 1$. Lấy trung bình theo $S$:
$$ 1 \le \mathbb{E} \Big[ \sum_{T \subseteq S} g(T) \Big] = \sum_{T \subseteq X} g(T) \, \nu \big( \{ S : T \subseteq S \} \big) \le \sum_{T \subseteq X} g(T) \, \tau^{|T|} . $$
Vậy chi phí tại $\tau$ ít nhất là $1$, và chi phí tại $p \ge \tau$ cũng lớn ít nhất như vậy. Do đó $\mathcal{F}$ không là $p$-nhỏ yếu khi $p \ge \tau$, và $q_f(\mathcal{F}) \le \tau$. Một phủ cho một phủ yếu có cùng chi phí, nên chi phí nhỏ nhất $c(p)$ của @sec:kkc-expectation thỏa mãn $c(\tau) \ge 1 > 1/2$. Vì $\mathcal{F}$ là $q$-nhỏ tại $q = q(\mathcal{F})$, ta được $q(\mathcal{F}) \ne \tau$, và do đó $q(\mathcal{F}) < \tau$.
:::

Chiều ngược lại cũng đúng, sai khác một thừa số $2$. Theo đối ngẫu của quy hoạch tuyến tính, nếu $\mathcal{F}$ không là $p$-nhỏ yếu thì có một độ đo xác suất $\nu$ trên $\mathcal{H}$ với $\nu(\{ S : T \subseteq S \}) \le 2 p^{|T|}$ cho mỗi $T$. Vậy $q_f$ đo mức trải tốt nhất mà một độ đo trên các phần tử tối tiểu có thể đạt. Ta không dùng sự kiện này.

::: example ex:kkc-pm-spread (Các cặp ghép hoàn hảo của $K_n$ là họ trải)
Cho $n$ chẵn và cho $M$ là một cặp ghép hoàn hảo ngẫu nhiên đều của $K_n$. Một tập cạnh $T$ không phải là cặp ghép thì không nằm trong cặp ghép hoàn hảo nào. Nếu $T$ là một cặp ghép có $t$ cạnh, các cặp ghép hoàn hảo chứa $T$ là các cặp ghép hoàn hảo của $n - 2t$ đỉnh còn lại, nên
$$ \mathbb{P}(T \subseteq M) = \frac{(n - 2t - 1)!!}{(n - 1)!!} = \frac{1}{(n - 1)(n - 3) \cdots (n - 2t + 1)} . $$
Mẫu số là tích của $t$ thừa số lớn nhất trong $n/2$ thừa số của $(n - 1)!!$. Trung bình nhân của chúng ít nhất là trung bình nhân của cả $n/2$ thừa số, tức là $\big( (n - 1)!! \big)^{2/n}$. Vậy $\mathbb{P}(T \subseteq M) \le \tau^t$ với $\tau = \big( (n - 1)!! \big)^{-2/n}$, và độ đo đều là $\tau$-trải. Theo @prop:kkc-spread-bound, $q(\mathcal{F}) < \tau$ cho họ tăng $\mathcal{F}$ gồm các đồ thị có một cặp ghép hoàn hảo. Cùng với @eq:kkc-pm-q-low, điều này cho dải của @fig:kkc-gap, và @fig:kkc-spread vẽ các căn với $n$ nhỏ.
:::

::: figure fig:kkc-spread {fig=d4-kkc-spread width=1}
Độ đo đều trên các cặp ghép hoàn hảo của $K_n$ là độ đo trải. Với $n = 6$, $8$, $10$ và $12$ và một cặp ghép $T$ có $t$ cạnh, các chấm chỉ căn bậc $t$ của $\mathbb{P}(T \subseteq M)$, và đường nét đứt cùng màu là $\tau = \big( (n - 1)!! \big)^{-2/n}$. Với $n = 6$, các căn là $0.2$, $0.2582$ và $0.4055 = \tau$. Mỗi đường cong chạm đường thẳng của nó tại $t = n/2$, khi $T$ là cả một cặp ghép.
:::

Một họ là trải tốt khi không có tập nhỏ nào nằm trong một phần lớn các phần tử của họ. Trong @sec:kkc-consequences, một $\tau$ nhỏ cho các ngưỡng thông qua định lý của mục tiếp theo.

::: check chk:kkc-conjecture
1. Cho $\mathcal{H}$ là họ $\binom{m}{k}$ tập con có kích thước $k$ của một tập $m$ điểm. Tìm $\tau$ nhỏ nhất để $\mathcal{H}$ là $\tau$-trải khi $k = 2$ và $m = 4$.
2. Hãy cho một phủ yếu của họ tăng $\mathcal{F}_3$ trong @ex:kkc-three-families mà không phải là hàm chỉ thị của một phủ.
3. Cho $\mathcal{H} = \{ S \}$ với một tập $S$ có $s \ge 1$ điểm. Tìm $\tau$ nhỏ nhất để $\mathcal{H}$ là $\tau$-trải. @prop:kkc-spread-bound cho gì đối với họ tăng gồm các tập chứa $S$?
:::
