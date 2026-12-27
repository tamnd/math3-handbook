---
title: Tổng Riemann
source: content/N1-calculus/10-riemann-integral/07-ri-riemann-sums.md
source_hash: "ad3473a3"
translator: agent
reviewed_by: ""
---

Tổng dưới và tổng trên cần cận dưới đúng và cận trên đúng của $f$ trên mỗi đoạn con, và với hầu hết các hàm, những số này khó tính. Thay vào đó, một máy tính, hay một người có bảng giá trị, lấy một giá trị của $f$ trên mỗi đoạn con. Đây là dạng tích phân của chính Riemann, từ năm 1854.

::: definition def:riemann-sum (Tổng Riemann)
Cho $P = \{x_0, \dots, x_n\}$ là một phân hoạch của $[a, b]$. Một cách chọn các điểm $t_k \in [x_{k-1}, x_k]$, mỗi đoạn con một điểm, là một bộ điểm đánh dấu, và $P$ cùng với các điểm đánh dấu $t = (t_1, \dots, t_n)$ là một **phân hoạch có đánh dấu**. **Tổng Riemann** của $f$ ứng với phân hoạch có đánh dấu này là
$$ S(f, P, t) = \sum_{k=1}^{n} f(t_k) \, \Delta x_k . $$
:::

::: lean def:riemann-sum
:::

Vì $m_k \le f(t_k) \le M_k$ với mọi $k$, mỗi tổng Riemann nằm giữa tổng dưới và tổng trên:
$$ L(f, P) \le S(f, P, t) \le U(f, P) . $$ {#eq:ri-riemann-between}
Với một hàm tăng, chọn các đầu mút trái làm điểm đánh dấu thì được tổng dưới, và chọn các đầu mút phải thì được tổng trên. Trong trường hợp tổng quát, tổng dưới không nhất thiết là một tổng Riemann, vì cận dưới đúng không nhất thiết là một giá trị của hàm. @fig:ri-riemann-sum-tags vẽ bốn tổng Riemann ứng với một phân hoạch.

::: figure fig:ri-riemann-sum-tags {fig=n1-riemann-sum-tags width=1}
Hàm $f(x) = 0.6 + 1.2x - 0.35x^2$ trên $[0, 3]$ với năm đoạn con bằng nhau. Mỗi hình chữ nhật có chiều cao $f(t_k)$ tại điểm đánh dấu của nó, là chấm trên đồ thị. (a) Các đầu mút trái, (b) các đầu mút phải, (c) các trung điểm, (d) các điểm đánh dấu nằm ở các tỉ lệ $0.15$, $0.8$, $0.45$, $0.9$, $0.3$ của các đoạn con. Tích phân bằng $4.05$, và bốn tổng là $3.8520$, $4.1220$, $4.0815$ và $3.9950$.
:::

Bốn tổng khác nhau, nhưng cả bốn đều cách tích phân $4.05$ không quá $0.2$; Chương 11 sẽ tính tích phân này. Tổng theo trung điểm gần nhất, với sai số $0.0315$. Với $x^2$ trên $[0, 1]$ và $n$ đoạn con bằng nhau, tổng theo trung điểm là
$$ \frac1n \sum_{k=1}^{n} \Big( \frac{k - \tfrac12}{n} \Big)^2 = \frac13 - \frac{1}{12 n^2} , $$
và các bài kiểm thử của chương trình Go kiểm tra điều này với $n \le 40$. Sai số của nó giảm như $1/n^2$, còn sai số của tổng dưới và tổng trên giảm như $1/n$. Chương 13 giải thích sự khác biệt này.

Để nói rằng các tổng Riemann “dần tới tích phân khi các đoạn con nhỏ dần”, ta cần một số đo cho kích thước của các đoạn con.

::: definition def:mesh (Đường kính của phân hoạch)
Ta gọi **đường kính** của một phân hoạch $P$ là độ rộng của đoạn con rộng nhất của nó:
$$ \operatorname{mesh}(P) = \max \{ \Delta x_k : k = 1, \dots, n \} . $$
:::

::: lean def:mesh
:::

Một phân hoạch mịn hơn có đường kính không lớn hơn. Phân hoạch chia thành $n$ đoạn con bằng nhau có đường kính $(b - a)/n$. Đòi hỏi đường kính nhỏ mạnh hơn đòi hỏi độ chênh nhỏ cho một phân hoạch: nó yêu cầu mọi đoạn con đều ngắn, dù chúng nằm ở đâu.

::: theorem thm:riemann-sums-converge (Tổng Riemann hội tụ về tích phân)
Cho $f$ bị chặn trên $[a, b]$, và cho $I$ là một số thực. Các điều sau tương đương.

1. Hàm $f$ khả tích trên $[a, b]$, và $\int_a^b f = I$.
2. Với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho $|S(f, P, t) - I| < \varepsilon$ với mọi phân hoạch $P$ có $\operatorname{mesh}(P) < \delta$ và mọi cách chọn điểm đánh dấu $t$.
:::

::: proof
Trước hết, 1 kéo theo 2. Cho $\varepsilon > 0$. Theo @thm:riemann-criterion, có một phân hoạch $P_0 = \{y_0, \dots, y_N\}$ với $U(f, P_0) - L(f, P_0) < \varepsilon/2$. Cho $B > 0$ là một cận với $|f(x)| \le B$ trên $[a, b]$, và đặt
$$ \delta = \frac{\varepsilon}{8NB} . $$
Cho $P$ là một phân hoạch với $\operatorname{mesh}(P) < \delta$, và đặt $P' = P \cup P_0$. Ta so sánh $U(f, P)$ với $U(f, P')$. Một đoạn con của $P$ không chứa điểm nào của $P_0$ ở bên trong, không kể hai đầu mút, cũng là một đoạn con của $P'$, và nó cho cùng một số hạng trong cả hai tổng. Một đoạn con của $P$ có chứa điểm của $P_0$ ở bên trong bị cắt thành những đoạn con nhỏ hơn trong $P'$. Số hạng $M_k \Delta x_k$ của nó trong $U(f, P)$ và tổng các số hạng của những đoạn con nhỏ hơn trong $U(f, P')$ đều nằm trong $[-B \Delta x_k, B \Delta x_k]$, nên chúng chênh nhau không quá $2B \Delta x_k < 2B\delta$. Chỉ $N - 1$ điểm trong $y_1, \dots, y_{N-1}$ của $P_0$ mới có thể nằm bên trong một đoạn con của $P$, và mỗi điểm nằm bên trong nhiều nhất một đoạn con, nên có nhiều nhất $N - 1$ đoạn con của $P$ bị cắt. Do đó
$$ U(f, P) < U(f, P') + 2NB\delta \le U(f, P_0) + 2NB\delta , $$
trong đó bước thứ hai dùng @lem:ri-refinement. Tương tự, $L(f, P) > L(f, P_0) - 2NB\delta$. Trừ hai bất đẳng thức:
$$ U(f, P) - L(f, P) < U(f, P_0) - L(f, P_0) + 4NB\delta < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon . $$
Cả $I$ và $S(f, P, t)$ đều nằm trong $[L(f, P), U(f, P)]$, theo @prop:ri-lower-le-upper và @eq:ri-riemann-between, nên $|S(f, P, t) - I| < \varepsilon$.

Tiếp theo, 2 kéo theo 1. Cho $\varepsilon > 0$, lấy $\delta$ như trong 2, và cố định một phân hoạch $P$ với $\operatorname{mesh}(P) < \delta$. Trên mỗi đoạn con, $M_k - \varepsilon/(b - a)$ không phải là một cận trên của các giá trị, nên có một điểm đánh dấu $t_k$ với $f(t_k) > M_k - \varepsilon/(b - a)$ (@prop:reals-sup-approx). Với các điểm đánh dấu này,
$$ S(f, P, t) > \sum_{k=1}^{n} \Big( M_k - \frac{\varepsilon}{b - a} \Big) \Delta x_k = U(f, P) - \varepsilon , $$
nên $U(f, P) < S(f, P, t) + \varepsilon < I + 2\varepsilon$. Tương tự, với các điểm đánh dấu gần các cận dưới đúng, $L(f, P) > I - 2\varepsilon$. Vậy $U(f, P) - L(f, P) < 4\varepsilon$, và $f$ khả tích theo @thm:riemann-criterion. Tích phân của nó nằm trong $[L(f, P), U(f, P)] \subseteq (I - 2\varepsilon, I + 2\varepsilon)$ với mọi $\varepsilon > 0$, nên nó bằng $I$.
:::

::: lean thm:riemann-sums-converge
:::

Định lý nói rằng định nghĩa của Darboux, bằng tổng dưới và tổng trên, và định nghĩa của Riemann, bằng các tổng có đánh dấu với đường kính nhỏ, cho cùng các hàm khả tích và cùng các tích phân. Dạng thứ nhất dễ dùng hơn cho chứng minh, và dạng thứ hai dễ dùng hơn cho tính toán. Viết bằng dãy, định lý có dạng sau.

::: corollary cor:ri-riemann-sequence (Giới hạn của tổng Riemann)
Cho $f$ khả tích trên $[a, b]$, và cho $(P_n, t^{(n)})$ là các phân hoạch có đánh dấu với $\operatorname{mesh}(P_n) \to 0$. Khi đó $S(f, P_n, t^{(n)}) \to \int_a^b f$. Đặc biệt, với các đoạn con bằng nhau và các đầu mút phải làm điểm đánh dấu,
$$ \lim_{n \to \infty} \frac{b - a}{n} \sum_{k=1}^{n} f\Big( a + k \, \frac{b - a}{n} \Big) = \int_a^b f . $$
:::

::: proof
Cho $\varepsilon > 0$ và lấy $\delta$ từ @thm:riemann-sums-converge. Vì $\operatorname{mesh}(P_n) \to 0$, có một $N$ với $\operatorname{mesh}(P_n) < \delta$ khi $n \ge N$, và khi đó $|S(f, P_n, t^{(n)}) - \int f| < \varepsilon$.
:::

::: lean cor:ri-riemann-sequence
:::

Hệ quả này biến một số giới hạn của tổng thành tích phân. Mẹo là nhìn ra tổng đó là một tổng Riemann.

::: example ex:ri-limit-of-sum (Một giới hạn viết thành tích phân)
Tìm $\lim_{n \to \infty} \sum_{k=1}^{n} \frac{k^2}{n^3}$. Viết số hạng thành $\frac1n \big( \frac kn \big)^2$. Đây là tổng Riemann của $x^2$ trên $[0, 1]$ với $n$ đoạn con bằng nhau và các đầu mút phải làm điểm đánh dấu, nên giới hạn bằng $\int_0^1 x^2 \, dx = \tfrac13$.

Tương tự,
$$ \frac{1}{n + 1} + \frac{1}{n + 2} + \dots + \frac{1}{2n} = \frac1n \sum_{k=1}^{n} \frac{1}{1 + k/n} \to \int_0^1 \frac{dx}{1 + x} = \int_1^2 \frac{dt}{t} . $$
Hàm $1/(1 + x)$ liên tục, nên giới hạn tồn tại. Chương 11 chỉ ra rằng tích phân này bằng $\ln 2 \approx 0.693$; Chương 16 xây dựng hàm $\ln$.
:::

::: pitfall pit:ri-one-sequence
Sự hội tụ của các tổng Riemann theo một dãy phân hoạch với các điểm đánh dấu cố định không chứng minh được tính khả tích. Với hàm Dirichlet của @sec:ri-not-integrable, với các đoạn con bằng nhau và các đầu mút phải làm điểm đánh dấu, mọi điểm đánh dấu đều hữu tỉ, và mỗi tổng bằng 1, nên các tổng hội tụ. Những cách chọn điểm đánh dấu khác cho những giới hạn khác. Phần 2 của @thm:riemann-sums-converge đòi hỏi mọi phân hoạch có đường kính nhỏ và mọi cách chọn điểm đánh dấu.
:::

::: check chk:ri-riemann-sums
1. Tính tổng Riemann của $f(x) = x^2$ trên $[0, 2]$ ứng với $P = \{0, \tfrac12, 1, 2\}$, với các trung điểm làm điểm đánh dấu.
2. Đường kính của phân hoạch $\{0, 0.1, 0.5, 0.6, 1\}$ là bao nhiêu? Cho một phân hoạch mịn hơn có đường kính $0.2$.
3. Viết $\lim_{n \to \infty} \sum_{k=1}^{n} \frac{n + k}{n^2}$ thành một tích phân và tính nó.
:::
