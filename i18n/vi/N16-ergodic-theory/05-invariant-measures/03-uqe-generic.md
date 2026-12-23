---
title: "Các điểm điển hình và các quỹ đạo tuần hoàn"
source: content/N16-ergodic-theory/05-invariant-measures/03-uqe-generic.md
source_hash: "c59b6b8f"
translator: agent
reviewed_by: ""
---

Độ đo $\frac1N \sum_{n < N} \delta_{T^n x}$ đặt khối lượng $\frac1N$ lên mỗi điểm trong $N$ điểm đầu tiên của quỹ đạo của $x$, tính cả các lần lặp lại. Tích phân của $f$ đối với độ đo này là $A_N f(x)$.

::: definition def:uqe-generic (Điểm điển hình)
Cho $X$ là một không gian mêtric compact, $T : X \to X$ liên tục và $\mu$ là một độ đo xác suất Borel trên $X$. Một điểm $x$ là một **điểm điển hình của một độ đo** $\mu$ nếu $A_N f(x) \to \int f \, d\mu$ với mỗi $f \in C(X)$.
:::

Một điểm có thể là điểm điển hình của nhiều nhất một độ đo. Độ đo ấy bất biến, vì $A_N (f \circ T)(x) - A_N f(x) = \frac1N (f(T^N x) - f(x)) \to 0$.

Biên $\partial B$ là tập các điểm thuộc cả bao đóng của $B$ lẫn bao đóng của phần bù của nó.

::: lemma lem:uqe-boundary (Các tập có biên nhỏ)
Cho $x$ là một điểm điển hình của $\mu$, và cho $B$ là một tập Borel với $\mu(\partial B) = 0$. Khi đó $A_N 1_B(x) \to \mu(B)$.
:::

::: proof
Nếu $B$ rỗng thì không có gì phải chứng minh. Nếu không, đặt $g_j(y) = \max(1 - j \, d(y, \overline{B}), 0)$. Các hàm liên tục này giảm dần tới $1_{\overline{B}}$. Vậy giới hạn trên của $A_N 1_B(x)$ nhiều nhất là $\int g_j \, d\mu$ với mỗi $j$, và tích phân này dần tới $\mu(\overline{B}) = \mu(B)$. Cùng cận đó cho phần bù của $B$ cho ta giới hạn dưới.
:::

::: theorem thm:uqe-generic (Hầu mọi điểm là điểm điển hình)
Cho $X$ là một không gian mêtric compact và $T : X \to X$ liên tục. Nếu $\mu \in M(X, T)$ là ergodic, thì hầu mọi $x$ đối với $\mu$ là điểm điển hình của $\mu$.
:::

::: proof
Với một hàm $f$ ta có $A_N f \to \int f \, d\mu$ bên ngoài một tập không $E_f$, theo @thm:bkh-birkhoff. Tập các hàm là không đếm được, nên ta dùng một tập con đếm được của nó. Theo @cor:sw-separable có một tập đếm được trù mật $D \subseteq C(X)$. Tập $E = \bigcup_{f \in D} E_f$ là một tập không.

Cho $x \notin E$, $f \in C(X)$ và $\varepsilon > 0$. Chọn $g \in D$ với $\lVert f - g \rVert_\infty < \varepsilon$. Khi đó $A_N f(x)$ khác $A_N g(x)$ một lượng nhỏ hơn $\varepsilon$, và các tích phân của $f$ và $g$ cũng vậy. Vậy giới hạn trên của $\lvert A_N f(x) - \int f \, d\mu \rvert$ nhiều nhất là $2\varepsilon$, với mỗi $\varepsilon$.
:::

::: example ex:uqe-doubling (Các điểm điển hình của một ánh xạ)
Cho $T$ là ánh xạ nhân đôi. Điểm $0$ là điểm điển hình của $\delta_0$, và $\frac13$ là điểm điển hình của $\frac12(\delta_{1/3} + \delta_{2/3})$. Một số là điểm điển hình của $m$ khi và chỉ khi nó [[normal-number|chuẩn tắc]] trong cơ số $2$. Một chiều đúng vì mỗi hàm liên tục là một giới hạn đều của các hàm bậc thang trên các khoảng nhị phân, và chiều kia là @lem:uqe-boundary.

Viết $x$ trong cơ số $2$ với các chữ số độc lập, mỗi chữ số bằng $1$ với xác suất $\frac14$. Phân phối của $x$ là một độ đo ergodic khác (@exr:uqe-uncountable). Phần bên phải của @fig:uqe-generic cho thấy phần đầu của một quỹ đạo với các chữ số như vậy.
:::

::: figure fig:uqe-generic {fig=n16-uqe-generic width=0.95}
Hình vẽ lấy $10^5$ điểm đầu tiên của mỗi quỹ đạo trong hai quỹ đạo của ánh xạ nhân đôi, xếp vào $32$ khoảng. Các chữ số nhị phân của điểm xuất phát là ngẫu nhiên. Trái: chữ số $1$ có xác suất $\frac12$. Phải: nó có xác suất $\frac14$. Các đường đen là phân phối: độ cao $1$ ở bên trái, và ở bên phải $32 \cdot (\frac14)^j (\frac34)^{5 - j}$ với một từ có độ dài $5$ và có $j$ chữ số một.
:::

@thm:uqe-generic cần một $\mu$ ergodic: với $\mu = \frac12(\delta_0 + \delta_1)$ và ánh xạ đồng nhất của $\{0, 1\}$, không có điểm nào là điểm điển hình của độ đo này. Một ánh xạ cũng có thể có những điểm không phải là điểm điển hình của độ đo nào (@exr:uqe-no-limit).

## Các quỹ đạo tuần hoàn trong một phép dịch đầy đủ

Nếu $T^q p = p$, thì $p$ là điểm điển hình của $\frac1q \sum_{n<q} \delta_{T^n p}$. Một phép quay vô tỉ không có độ đo nào như vậy. Với một phép dịch đầy đủ, các độ đo này đến gần mỗi độ đo bất biến. Về tôpô của $\Sigma_k^{\pm}$ xem @prop:symb-two-sided. [[cylinder-set|Tập trụ]] $[w]$ của một từ $w = w_0 \dots w_{l-1}$ là tập các dãy $x$ có $x_i = w_i$ với $0 \le i < l$.

::: theorem thm:uqe-periodic-dense (Các quỹ đạo tuần hoàn trù mật trong các độ đo)
Cho $X$ là không gian một phía $\Sigma_k$ hoặc không gian hai phía $\Sigma_k^{\pm}$, với phép dịch $\sigma$. Với mỗi $\mu \in M(X, \sigma)$, ergodic hay không, có một dãy các điểm tuần hoàn mà các độ đo của chúng hội tụ yếu tới $\mu$.
:::

::: proof
Ta khẳng định rằng với mỗi $L$ và $\varepsilon > 0$ có một điểm tuần hoàn $p$ mà độ đo $\mu_p$ của nó có $\lvert \mu_p([w]) - \mu([w]) \rvert < \varepsilon$ với mỗi từ $w$ có độ dài $\le L$. Điều này là đủ: cho $L \to \infty$ và $\varepsilon \to 0$. Cả hai độ đo đều bất biến, nên một tập trụ ở các vị trí khác có cùng độ đo với tập trụ ở các vị trí $0, \dots, l - 1$. Một hàm của hữu hạn tọa độ là một tổ hợp của các hàm chỉ thị của các tập trụ, nên các tích phân của nó hội tụ. Các hàm này trù mật trong $C(X)$, vì một hàm liên tục trên $X$ là liên tục đều.

*Đếm bên trong các từ dài.* Cho $n \ge L$, và cho $w$ có độ dài $l \le L$. Với một từ $u$ có độ dài $n$ gọi $\lvert u \rvert_w$ là số các vị trí mà $w$ xuất hiện trong $u$. Với mỗi $j \le n - l$ độ đo $\mu([w]) = \mu(\sigma^{-j}[w])$ là tổng của $\mu([u])$ trên các từ $u$ có độ dài $n$ mà $w$ xuất hiện trong đó ở vị trí $j$. Ta cộng theo $j$ và được $(n - l + 1) \, \mu([w]) = \sum_{u} \mu([u]) \, \lvert u \rvert_w$.

*Dán.* Chọn các số nguyên $c \ge 1$ và $c_u \ge 0$ với $\sum_u c_u = c$ và $\sum_u \lvert \frac{c_u}{c} - \mu([u]) \rvert < \frac1n$. Viết $c_u$ bản sao của mỗi từ $u$ nối tiếp nhau, và gọi $p$ là dãy tuần hoàn với khối này, có độ dài $cn$. Các lần xuất hiện của $w$ trong một chu kỳ gồm hai loại. Một loại nằm bên trong một bản sao của một $u$ nào đó, và loại kia có nhiều nhất $l - 1$ lần cho mỗi chỗ trong $c$ chỗ mà hai bản sao gặp nhau. Vậy $\mu_p([w])$ khác $\frac{1}{cn} \sum_u c_u \lvert u \rvert_w$ nhiều nhất $\frac{l - 1}{n}$. Vì $\lvert u \rvert_w \le n$, tổng này khác $\frac1n \sum_u \mu([u]) \lvert u \rvert_w$ một lượng nhỏ hơn $\frac1n$. Theo phép đếm ở trên, số cuối cùng là $\mu([w])$ với sai số nhiều nhất $\frac{l - 1}{n}$. Tổng cộng sai số nhỏ hơn $\frac{2L}{n}$, và ta lấy $n \ge \frac{2L}{\varepsilon}$.
:::

Một độ đo tuần hoàn là ergodic. Vậy trong một phép dịch đầy đủ, các đỉnh của $M(X, \sigma)$ trù mật trong nó, khác với các đỉnh trong @fig:uqe-simplex.

::: check chk:uqe-generic
1. Cho $x \in \Sigma_2$ có ký hiệu $0$ ở các vị trí $1, 2, 4, 8, \dots$ và $1$ ở các vị trí khác. Dãy $x$ là điểm điển hình của độ đo nào? Quỹ đạo của nó dành tỉ lệ thời gian bao nhiêu ở trong tập mở $U$ gồm các dãy khác $111\ldots$, và vì sao điều này không mâu thuẫn với @lem:uqe-boundary?
2. Chứng minh của @thm:uqe-generic dùng tính compact của $X$ ở chỗ nào?
3. Cho $\mu = \frac12(\delta_{000\ldots} + \delta_{111\ldots})$ trên $\Sigma_2$. Với mỗi $n$ hãy cho một điểm tuần hoàn mà độ đo của nó ở gần $\mu$.
:::
