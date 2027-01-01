---
title: "Mặc cả bằng đề nghị luân phiên"
source: content/C21-game-theory/05-extensive-games/06-exgm-bargaining.md
source_hash: "61a1786a"
translator: agent
reviewed_by: ""
---

Hai người chơi phải chia một đô la. Nếu họ không đồng ý được, không ai nhận được gì, nên mỗi cách chia đô la là một kết cục cân bằng Nash, như trong trò chơi tối hậu thư. Mô hình của Rubinstein thêm thời gian vào. Các người chơi lần lượt đưa ra các đề nghị, một đề nghị bị từ chối làm mất một kỳ, và cả hai đều thích một đô la hôm nay hơn một đô la ngày mai. Khi đó tính hoàn hảo trò chơi con chọn ra đúng một kết cục.

## Trò chơi

Người chơi 1 đề nghị trong các kỳ $t = 0, 2, 4, \dots$ và người chơi 2 trong các kỳ $t = 1, 3, 5, \dots$. Một đề nghị là một cách chia $(x, 1 - x)$ với $x \in [0, 1]$, trong đó $x$ là phần của người chơi 1. Người chơi kia chấp nhận, và trò chơi kết thúc, hoặc từ chối, và kỳ tiếp theo bắt đầu với một đề nghị của người chơi đã từ chối. Một cách chia $(x_1, x_2)$ được đồng ý trong kỳ $t$ cho người chơi $i$ lợi ích $\delta_i^t x_i$, trong đó $0 < \delta_i < 1$ là *hệ số chiết khấu* của người chơi $i$. Nếu các người chơi không bao giờ đồng ý, cả hai nhận $0$. Trò chơi **mặc cả bằng đề nghị luân phiên** này là một trò chơi thông tin hoàn hảo không có nước đi may rủi. Các lịch sử của nó là các danh sách các đề nghị và các câu trả lời cho đến lúc đó, và mỗi đề nghị có thể là một số bất kỳ trong $[0, 1]$.

Đặt $G_i$ là trò chơi trong đó người chơi $i$ đề nghị trước, và đặt $j$ là người chơi kia. Một trò chơi con trong đó người chơi $i$ đề nghị trong kỳ $t$ là một bản sao của $G_i$, với các lợi ích của mỗi người chơi $k$ được nhân với $\delta_k^t$. Nhân các lợi ích của một người chơi với một số dương không làm đổi các phản ứng tốt nhất của cô, nên các cân bằng hoàn hảo trò chơi con của trò chơi con đó là các cân bằng hoàn hảo trò chơi con của $G_i$. Dưới đây, ta đo các lợi ích trong một trò chơi con bắt đầu trong kỳ $t$ theo đơn vị của kỳ $t$, tức là chia cho $\delta_k^t$. Hai ván trùng nhau ở $2 T$ nước đi đầu tiên của chúng thì hoặc kết thúc với cùng một thỏa thuận, hoặc trả cho người chơi $i$ nhiều nhất $\delta_i^T$, nên trò chơi liên tục tại vô cùng (@sec:exgm-backward). Đặt
$$ x_1^* = \frac{1 - \delta_2}{1 - \delta_1 \delta_2} , \qquad x_2^* = \frac{1 - \delta_1}{1 - \delta_1 \delta_2} . $$ {#eq:exgm-rubinstein-shares}
Một phép tính ngắn cho $1 - x_i^* = \delta_j x_j^*$ với $\{ i, j \} = \{ 1, 2 \}$.

::: theorem thm:exgm-rubinstein (Định lý Rubinstein) {lean="none: không dự định nối với Lean"}
Cho $0 < \delta_1, \delta_2 < 1$. Trò chơi mặc cả bằng đề nghị luân phiên có đúng một cân bằng hoàn hảo trò chơi con trong các chiến lược thuần. Trong cân bằng đó, mỗi người chơi $i$, khi cô đề nghị, dành cho người chơi kia $j$ phần $\delta_j x_j^* = 1 - x_i^*$, và mỗi người chơi $j$, khi cô trả lời, chấp nhận một đề nghị khi và chỉ khi nó cho cô ít nhất $\delta_j x_j^*$. Người chơi 1 đề nghị $(x_1^*, 1 - x_1^*)$ trong kỳ $0$, và người chơi 2 chấp nhận.
:::

::: proof
Kế hoạch là: kiểm tra bộ chiến lược $s$ đã nêu bằng @prop:exgm-one-shot; rồi chặn các lợi ích cân bằng từ trên và từ dưới cho đến khi các cận gặp nhau; rồi đọc ra các chiến lược.

Sự tồn tại. Ta kiểm tra các chiến lược lệch một bước khỏi $s$ theo đơn vị của kỳ hiện tại. Cho người chơi $j$ trả lời một đề nghị dành cho cô phần $y$. Nếu cô chấp nhận, cô nhận $y$. Nếu cô từ chối rồi đi theo $s$, cô đề nghị trong kỳ tiếp theo, đề nghị của cô, dành cho cô phần $x_j^*$, được chấp nhận, và cô nhận $\delta_j x_j^*$. Vậy chấp nhận khi và chỉ khi $y \ge \delta_j x_j^*$ là tối ưu. Cho người chơi $i$ đề nghị. Một đề nghị cho $j$ ít nhất $\delta_j x_j^*$ được chấp nhận và cho $i$ nhiều nhất $1 - \delta_j x_j^* = x_i^*$, với dấu bằng khi phần đó là $\delta_j x_j^*$. Một đề nghị cho $j$ ít hơn bị từ chối; khi đó $j$ dành cho $i$ phần $\delta_i x_i^*$, mà $i$ chấp nhận, và $i$ nhận $\delta_i^2 x_i^* < x_i^*$. Vậy không chiến lược lệch một bước nào có lợi, và $s$ hoàn hảo trò chơi con theo @prop:exgm-one-shot.

Các cận. Đặt $M_i$ và $m_i$ là cận trên đúng và cận dưới đúng của các lợi ích của người chơi $i$ trên mọi cân bằng hoàn hảo trò chơi con của $G_i$, theo đơn vị của kỳ đầu tiên của $G_i$. Theo phần thứ nhất, áp dụng cho cả hai trò chơi, các tập này khác rỗng, và $0 \le m_i \le M_i \le 1$. Một cân bằng hoàn hảo trò chơi con cho một cân bằng hoàn hảo trò chơi con của mỗi trò chơi con. Sau một lần từ chối trong $G_i$, trò chơi con là một bản sao của $G_j$ bắt đầu muộn hơn một kỳ. Vậy, theo đơn vị của kỳ đầu tiên của $G_i$, người chơi $j$ nhận ít nhất $\delta_j m_j$ và nhiều nhất $\delta_j M_j$ sau một lần từ chối.

Khẳng định A: $m_i \ge 1 - \delta_j M_j$. Cố định một cân bằng của $G_i$ và $\varepsilon > 0$. Nếu $i$ đề nghị một cách chia cho $j$ phần $\delta_j M_j + \varepsilon \le 1$, thì $j$ phải chấp nhận, vì từ chối cho cô nhiều nhất $\delta_j M_j$ và cân bằng là một cân bằng Nash của trò chơi con sau đề nghị. Vậy $i$ có thể bảo đảm $1 - \delta_j M_j - \varepsilon$, và lợi ích của cô trong cân bằng ít nhất bằng số đó; nếu $\delta_j M_j + \varepsilon > 1$, cận này âm, và mọi lợi ích trong $[0, 1]$ thỏa mãn nó. Cho $\varepsilon \to 0$.

Khẳng định B: $M_i \le 1 - \delta_j m_j$. Cố định một cân bằng của $G_i$, và cho $i$ đề nghị một cách chia cho $j$ phần $y$ trong kỳ $0$. Nếu $j$ chấp nhận, việc chấp nhận là tối ưu đối với cô, nên $y \ge \delta_j m_j$, và $i$ nhận $1 - y \le 1 - \delta_j m_j$. Nếu $j$ từ chối, ván tiếp tục trong một bản sao của $G_j$ bắt đầu muộn hơn một kỳ. Đo theo đơn vị của kỳ đó, $j$ nhận ít nhất $m_j$ ở đó, và các lợi ích của hai người chơi có tổng nhiều nhất bằng $1$. Một thỏa thuận trong kỳ $t' \ge 0$ của bản sao cho $\delta_i^{t'} x_i + \delta_j^{t'} x_j \le x_i + x_j = 1$, và bất đồng mãi mãi cho $0$. Vậy $i$ nhận nhiều nhất $1 - m_j$ theo đơn vị của kỳ $1$, và theo đơn vị của kỳ $0$
$$ \delta_i (1 - m_j) \le 1 - m_j \le 1 - \delta_j m_j . $$
Trong cả hai trường hợp, $i$ nhận nhiều nhất $1 - \delta_j m_j$.

Kết hợp các khẳng định cho cả hai người chơi,
$$ m_1 \ge 1 - \delta_2 M_2 \ge 1 - \delta_2 (1 - \delta_1 m_1) , \qquad M_1 \le 1 - \delta_2 m_2 \le 1 - \delta_2 (1 - \delta_1 M_1) , $$
nên $m_1 (1 - \delta_1 \delta_2) \ge 1 - \delta_2 \ge M_1 (1 - \delta_1 \delta_2)$. Do đó $m_1 = M_1 = x_1^*$, và tương tự $m_2 = M_2 = x_2^*$.

Các chiến lược. Cho $s'$ là một cân bằng hoàn hảo trò chơi con bất kỳ. Xét một trò chơi con trong đó $j$ trả lời một phần $y$. Nếu cô từ chối, cô nhận đúng $\delta_j x_j^*$, vì $m_j = M_j = x_j^*$. Vậy cô chấp nhận mọi $y > \delta_j x_j^*$ và từ chối mọi $y < \delta_j x_j^*$. Giả sử cô từ chối $y = \delta_j x_j^*$ trong một trò chơi con nào đó, và xét người đề nghị $i$ trong kỳ trước đó. Mọi phần $y > \delta_j x_j^*$ được chấp nhận và cho $i$ lượng $1 - y < x_i^*$. Mọi phần $y \le \delta_j x_j^*$ bị từ chối, và sau đó $j$ nhận $x_j^*$ trong một bản sao của $G_j$, nên $i$ nhận nhiều nhất $\delta_i (1 - x_j^*) = \delta_i^2 x_i^* < x_i^*$. Vậy $i$ nhận ít hơn $x_i^*$ với mọi đề nghị, trái với $m_i = x_i^*$. Do đó $j$ chấp nhận đúng các phần $y \ge \delta_j x_j^*$, như trong $s$. Khi đó người đề nghị chỉ nhận $x_i^*$ với phần $\delta_j x_j^*$: một phần lớn hơn cho cô ít hơn, và một phần nhỏ hơn bị từ chối và cho cô nhiều nhất $\delta_i^2 x_i^*$. Vậy $s' = s$.
:::

## Các con số

Với $\delta_1 = \delta_2 = \delta$, phần của người chơi 1 là $1 / (1 + \delta)$, lớn hơn $\frac12$: đề nghị trước là một lợi thế, và lợi thế này biến mất khi $\delta \to 1$. Với $\delta = 0.9$, phần đó là $\frac{10}{19} \approx 0.526316$.

::: example ex:exgm-rubinstein-numbers (Một người chơi kiên nhẫn hơn)
Cho $\delta_1 = 0.9$ và $\delta_2 = 0.8$. Khi đó $1 - \delta_1 \delta_2 = 0.28$, và
$$ x_1^* = \frac{0.2}{0.28} = \frac57 \approx 0.714286 , \qquad x_2^* = \frac{0.1}{0.28} = \frac{5}{14} \approx 0.357143 . $$
Người chơi 1 đề nghị $(\frac57, \frac27)$ trong kỳ $0$, và người chơi 2 chấp nhận, vì từ chối cho cô $\delta_2 x_2^* = \frac27$. Nếu người chơi 2 vẫn từ chối, cô sẽ đề nghị $(\frac{9}{14}, \frac{5}{14})$ trong kỳ $1$, và người chơi 1 sẽ chấp nhận, vì $\frac{9}{14} = \delta_1 x_1^*$. Người chơi kiên nhẫn hơn nhận phần lớn hơn. Khi đổi vai, $\delta_1 = 0.8$ và $\delta_2 = 0.9$, người chơi 1 chỉ nhận $\frac{5}{14}$ dù cô đề nghị trước. @fig:exgm-rubinstein cho thấy các đề nghị.
:::

::: figure fig:exgm-rubinstein {fig=c21-exgm-rubinstein width=0.75}
Các đề nghị trong trò chơi của Rubinstein với $\delta_1 = 0.9$ và $\delta_2 = 0.8$. Các cột cho thấy đề nghị trong mỗi kỳ theo các chiến lược cân bằng, nếu mọi đề nghị trước đó đã bị từ chối. Chúng tính theo đơn vị của kỳ $0$: mỗi kỳ, đô la co lại theo hệ số $0.9$ đối với người chơi 1 và theo hệ số $0.8$ đối với người chơi 2. Trong cân bằng, người chơi 2 chấp nhận đề nghị đầu tiên.
:::

## Các kỳ ngắn

Cho một kỳ kéo dài $\Delta > 0$ đơn vị thời gian, và cho $\delta_i = e^{-r_i \Delta}$ với các tốc độ $r_i > 0$. Khi $\Delta \to 0$,
$$ x_1^* = \frac{1 - e^{-r_2 \Delta}}{1 - e^{-(r_1 + r_2) \Delta}} \to \frac{r_2}{r_1 + r_2} , $$
vì $(1 - e^{-c \Delta}) / \Delta \to c$ với mỗi $c > 0$. Giới hạn là điểm $x \in [0, 1]$ tại đó $x^{1/r_1} (1 - x)^{1/r_2}$ lớn nhất, như đạo hàm của lôgarit của nó, $\frac{1}{r_1 x} - \frac{1}{r_2 (1 - x)}$, cho thấy. Với các tốc độ bằng nhau, giới hạn là $\frac12$, và lợi thế của người đề nghị trước biến mất. Binmore, Rubinstein và Wolinsky đã chứng minh một dạng tổng quát của sự kiện này. Chương 9 định nghĩa nghiệm mặc cả Nash.

::: proposition prop:exgm-brw (Binmore, Rubinstein và Wolinsky) {lean="none: không dự định nối với Lean"}
Xét một mô hình mặc cả bằng đề nghị luân phiên, trong đó các đề nghị được đưa ra tại các thời điểm $0, \Delta, 2 \Delta, \dots$. Giả sử các ưu tiên của các người chơi trên các thỏa thuận và các thời điểm thỏa mãn các giả thiết của Binmore, Rubinstein và Wolinsky. Khi đó kết cục của cân bằng hoàn hảo duy nhất tiến tới một nghiệm mặc cả Nash của bài toán chia đô la khi $\Delta \to 0$ [@binmorerubinsteinwolinsky1986, pp. 176, 179 and 180].
:::

Ta không chứng minh @prop:exgm-brw. Giới hạn ở trên là trường hợp chiết khấu mũ.

::: check chk:exgm-bargaining
1. Kiểm tra rằng $1 - x_1^* = \delta_2 x_2^*$ trong @eq:exgm-rubinstein-shares.
2. Với $\delta_1 = \delta_2 = 0.5$, người chơi 1 đề nghị gì, và người chơi 2 sẽ đề nghị gì trong kỳ $1$?
:::
