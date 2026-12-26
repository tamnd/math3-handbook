---
title: "Các nguồn Markov"
source: content/P5-information-theory/04-equipartition/07-aepr-markov.md
source_hash: "df80d11e"
translator: agent
reviewed_by: ""
---

Xích Markov là nguồn có nhớ đơn giản nhất: chữ cái tiếp theo chỉ phụ thuộc vào quá khứ thông qua chữ cái hiện tại. P1 đánh số các thời điểm của một xích từ $0$. Ở đây các thời điểm bắt đầu từ $1$, nên một xích là $X_1, X_2, \ldots$, và ta viết $P(x, y)$ cho xác suất chuyển từ $x$ sang $y$. Nếu $X_1$ có phân phối $\mu$, thì theo @prop:markov-path
$$ p(x^n) = \mu(x_1) \, P(x_1, x_2) \, P(x_2, x_3) \cdots P(x_{n-1}, x_n) . $$ {#eq:aepr-chain-word}
Cho $\pi$ là một phân phối dừng của xích (@def:stationary-distribution). Nếu $X_1$ có phân phối $\pi$, thì $X_2$ cũng có phân phối đó. Vậy theo @eq:aepr-chain-word, mỗi từ có cùng xác suất dù bắt đầu từ vị trí $2$ hay từ vị trí $1$, và xích là một nguồn dừng.

::: theorem thm:aepr-markov-rate (Tốc độ entropy của một xích Markov) {lean="none: chưa có trong Mathlib"}
Cho $X_1, X_2, \ldots$ là một xích Markov trên tập hữu hạn $\mathcal{X}$ với ma trận chuyển $P$, và giả sử $X_1$ có một phân phối dừng $\pi$. Khi đó
$$ \overline H = H(X_2 \mid X_1) = \sum_{x \in \mathcal{X}} \pi(x) \, H(P(x, \cdot)) , $$ {#eq:aepr-markov-rate}
trong đó $P(x, \cdot)$ là hàng của $x$, một phân phối trên $\mathcal{X}$. Nếu xích tối giản, thì có đúng một phân phối dừng, và $\overline H$ chỉ phụ thuộc vào $P$.
:::

::: proof
Cho $n \ge 2$. Khi biết $X^{n-1} = x^{n-1}$, một từ có xác suất dương, chữ cái $X_n$ có phân phối $P(x_{n-1}, \cdot)$. Phân phối này chỉ phụ thuộc vào chữ cái cuối cùng $x_{n-1}$. Theo định nghĩa của entropy có điều kiện (@def:entr-conditional), $H(X_n \mid X^{n-1})$ là trung bình của $H(P(X_{n-1}, \cdot))$. Vì $X_{n-1}$ có phân phối $\pi$, nên trung bình này là tổng trong @eq:aepr-markov-rate, với mỗi $n \ge 2$. Vậy giới hạn cũng là số này, theo @thm:aepr-rate-exists. Khẳng định cuối cùng là @thm:stationary-exists-unique.
:::

::: example ex:aepr-chain (Hai trạng thái)
Cho các hàng của $P$ là $(0.9, 0.1)$ và $(0.4, 0.6)$. Phân phối dừng thỏa mãn $\pi(0) \cdot 0.1 = \pi(1) \cdot 0.4$, nên $\pi = (0.8, 0.2)$. Tốc độ entropy là
$$ \overline H = 0.8 \cdot h(0.1) + 0.2 \cdot h(0.4) = 0.8 \cdot 0.4690 + 0.2 \cdot 0.9710 = 0.569 . $$
Một nguồn gồm các chữ cái độc lập có cùng các xác suất $0.8$ và $0.2$ có entropy $h(0.2) = 0.722$. Vậy bộ nhớ tiết kiệm $0.153$ bit cho mỗi chữ cái. Một khối gồm $n$ chữ cái có $H(X^n) = 0.722 + (n - 1) \cdot 0.569$, và trung bình cho mỗi chữ cái vượt tốc độ entropy một lượng $\frac{0.153}n$.
:::

## Tính chất phân hoạch đều cho xích

Bây giờ ta theo một quỹ đạo. Theo @eq:aepr-chain-word, lôgarit của xác suất của quỹ đạo lại là một tổng, nhưng các số hạng của tổng ứng với các cặp chữ cái:
$$ \log \frac1{p(X^n)} = \log \frac1{\mu(X_1)} + \sum_{i=1}^{n-1} \log \frac1{P(X_i, X_{i+1})} . $$ {#eq:aepr-pair-sum}
Vậy ta cần một luật số lớn cho các cặp. Chính các cặp lập thành một xích. @fig:aepr-chain cho thấy xích này trong trường hợp hai trạng thái: từ cặp $01$, cặp tiếp theo là $10$ hoặc $11$, vì chữ cái ở giữa là chung.

::: figure fig:aepr-chain {fig=p5-aepr-chain width=1.0 panels=2}
Bên trái: xích của @ex:aepr-chain với các xác suất chuyển. Bên phải: xích của các cặp $(X_i, X_{i+1})$. Mỗi mũi tên đi từ $xy$ đến $yz$ và có xác suất $P(y, z)$.
:::

::: theorem thm:aepr-markov-aep (Phân hoạch đều cho xích Markov) {lean="none: chưa có trong Mathlib"}
Cho $X_1, X_2, \ldots$ là một xích Markov tối giản trên tập hữu hạn $\mathcal{X}$ với ma trận chuyển $P$ và với một phân phối $\mu$ bất kỳ của $X_1$, chẳng hạn một chữ cái đầu tiên cố định. Gọi $\overline H$ là số trong @eq:aepr-markov-rate ứng với phân phối dừng $\pi$. Khi đó, với xác suất một,
$$ \frac1n \log \frac1{p(X^n)} \to \overline H \qquad (n \to \infty) . $$ {#eq:aepr-markov-aep}
Xích được phép có chu kỳ.
:::

::: proof
Gọi $E$ là tập các cặp $(x, y)$ có $P(x, y) > 0$. Với xác suất một, mọi cặp $Z_i = (X_i, X_{i+1})$ nằm trong $E$, và $\mu(X_1) > 0$.

*Các cặp lập thành một xích tối giản trên $E$.* Theo @eq:aepr-chain-word, xác suất của $Z_1 = (x_1, x_2), \ldots, Z_n = (x_n, x_{n+1})$ là $\mu(x_1) P(x_1, x_2)$ nhân với $\prod_{i=2}^n P(x_i, x_{i+1})$. Đây là dạng của một xích Markov đi từ $(x, y)$ đến $(y, z)$ với xác suất $P(y, z)$, và đến mọi cặp khác với xác suất $0$. Cho $(x, y)$ và $(u, v)$ thuộc $E$. Xích $X$ tối giản, nên có một đường đi $y \to \cdots \to u$ gồm các bước có xác suất dương. Đường đi này không có bước nào nếu $y = u$. Hãy nối tiếp nó bằng bước $u \to v$. Các cặp dọc theo $x \to y \to \cdots \to u \to v$ dẫn từ $(x, y)$ đến $(u, v)$ với xác suất dương.

*Phân phối dừng của xích các cặp.* Đặt $\pi_2(x, y) = \pi(x) P(x, y)$ với $(x, y) \in E$. Đây là một phân phối trên $E$. Xác suất để ở $(y, z)$ sau một bước là $\sum_x \pi(x) P(x, y) P(y, z) = \pi(y) P(y, z)$. Vậy $\pi_2$ là phân phối dừng, và theo @thm:stationary-exists-unique, đó là phân phối dừng duy nhất.

*Giới hạn.* Hàm $f(x, y) = \log \frac1{P(x, y)}$ hữu hạn trên $E$. Theo định lý ergodic cho xích Markov (@thm:markov-ergodic), với xác suất một,
$$ \frac1{n - 1} \sum_{i=1}^{n-1} f(X_i, X_{i+1}) \to \sum_{(x, y) \in E} \pi(x) P(x, y) \log \frac1{P(x, y)} = \sum_x \pi(x) H(P(x, \cdot)) = \overline H . $$
Trong @eq:aepr-pair-sum, số hạng thứ nhất là một số hữu hạn cố định, nên khi chia cho $n$ nó tiến tới $0$. Và $\frac{n-1}n \to 1$.
:::

Chứng minh của @thm:markov-ergodic trong P1 có một bước dùng luật mạnh số lớn tổng quát, luật mà P1 phát biểu nhưng không chứng minh. Với một xích hữu hạn thì không cần đến luật này: các cuộc đi ra và trở về có độ dài độc lập với nhau và có cùng phân phối, và theo @lem:markov-geometric-tail các độ dài này có mômen bậc bốn hữu hạn, nên @thm:strong-law-fourth-moment là đủ.

Sự hội tụ với xác suất một kéo theo sự hội tụ theo xác suất. Vậy @rem:aepr-transfer áp dụng được cho xích. Có khoảng $2^{n \overline H}$ từ điển hình, và $\frac1n \log N_n(\delta) \to \overline H$ với mỗi $\delta$ trong $(0, 1)$. Với xích của @ex:aepr-chain và $n = 1000$, điều này có nghĩa là khoảng $2^{569}$ từ, trong khi các chữ cái độc lập có cùng xác suất cần khoảng $2^{722}$ từ.

## Quan sát có nhiễu về một xích

Thường thì ta không thấy trạng thái của xích. Ta chỉ thấy một hàm $Y_i = f(X_i)$ của trạng thái đó. Một ví dụ là một xích có hai trạng thái mà ta đọc qua một kênh có nhiễu. Trạng thái $S_i$ tuân theo @ex:aepr-chain, và $Y_i$ là $S_i$ sau một lần lật bit có xác suất $0.1$. Các lần lật độc lập với nhau và với các trạng thái. Gọi $N_i$ là bit cho biết lần lật có xảy ra hay không. Khi đó $X_i = (S_i, N_i)$ là một xích có bốn trạng thái, và $Y_i = S_i + N_i$ modulo $2$ là một hàm của $X_i$.

Các chữ cái $Y_1, Y_2, \ldots$ nói chung không lập thành một xích Markov, và công thức @eq:aepr-markov-rate không áp dụng được cho chúng. Nhưng có các cận từ cả hai phía, và chúng gặp nhau. Cận trên là độ bất định của chữ cái tiếp theo. Để có cận dưới, ta giả sử có người cho ta biết trạng thái lúc bắt đầu.

::: proposition prop:aepr-hidden (Tốc độ entropy của một hàm của một xích) {lean="none: chưa có trong Mathlib"}
Cho $X_1, X_2, \ldots$ là một xích Markov dừng trên một tập hữu hạn $\mathcal{X}$, cho $f : \mathcal{X} \to \mathcal{Y}$ là một hàm, và đặt $Y_i = f(X_i)$. Nguồn $Y_1, Y_2, \ldots$ là nguồn dừng. Gọi $\overline H$ là tốc độ entropy của nguồn này. Với mọi $n \ge 1$
$$ H(Y_n \mid Y^{n-1}, X_1) \le \overline H \le H(Y_n \mid Y^{n-1}) . $$ {#eq:aepr-hidden}
Vế trái không giảm theo $n$, vế phải không tăng, và hiệu của chúng không vượt quá $\frac1n H(X_1)$.
:::

::: proof
Các từ của $Y$ là hàm của các từ của $X$, nên $Y$ là nguồn dừng. Cận trên là phần 2 của @thm:aepr-rate-exists. Viết $u_n$ cho vế phải và $l_n$ cho vế trái.

*Vế trái không giảm.* Theo tính chất Markov, khi biết $X_2$, cặp $(X_1, Y_1)$ độc lập với $X_3, X_4, \ldots$, và do đó độc lập với $Y_3, \ldots, Y_{n+1}$. Khi biết $X_2$, ta biết chữ cái $Y_2$. Vậy với $n \ge 2$, ta có thể thêm $X_1$ và $Y_1$ vào điều kiện hoặc bỏ chúng đi:
$$ l_n = H(Y_{n+1} \mid Y_2^n, X_2) = H(Y_{n+1} \mid Y_1^n, X_1, X_2) \le H(Y_{n+1} \mid Y_1^n, X_1) = l_{n+1} . $$ {#eq:aepr-lower-grows}
Bước đầu tiên là phép dịch chuyển đi một vị trí, và bất đẳng thức là @thm:entr-conditioning. Với $n = 1$ ta có $l_1 = H(f(X_1) \mid X_1) = 0 \le l_2$.

*Vế trái là một cận dưới.* Cho $m \ge 1$. Tương tự, với phép dịch chuyển đi $m$ vị trí,
$$ l_n = H(Y_{m+n} \mid Y_{m+1}^{m+n-1}, X_{m+1}) = H(Y_{m+n} \mid Y_1^{m+n-1}, X_1^{m+1}) \le H(Y_{m+n} \mid Y_1^{m+n-1}) = u_{m+n} . $$
Khi $m \to \infty$, vế phải tiến tới $\overline H$.

*Hiệu của hai vế.* Theo quy tắc dây chuyền, một lần không có và một lần có điều kiện $X_1$,
$$ \sum_{k=1}^n (u_k - l_k) = H(Y^n) - H(Y^n \mid X_1) = H(X_1) - H(X_1 \mid Y^n) \le H(X_1) . $$ {#eq:aepr-gap}
Các số hạng $u_k - l_k$ ít nhất là $0$ và không tăng theo $k$. Vậy $n(u_n - l_n) \le H(X_1)$.
:::

Với quan sát có nhiễu về hai trạng thái, chương trình lấy tổng trên tất cả các từ $y^n$ và cho bảng sau.

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $H(Y_n \mid Y^{n-1})$ | $0.8267$ | $0.7789$ | $0.7750$ | $0.7748$ | $0.7748$ | $0.7748$ |
| $H(Y_n \mid Y^{n-1}, X_1)$ | $0.0000$ | $0.7404$ | $0.7725$ | $0.7746$ | $0.7748$ | $0.7748$ |
| hiệu | $0.8267$ | $0.0386$ | $0.0025$ | $0.0002$ | $1.2 \cdot 10^{-5}$ | $7.6 \cdot 10^{-7}$ |

Vậy $\overline H = 0.7748$ với bốn chữ số thập phân. Nhiễu làm cho nguồn khó đoán trước hơn: xích không có nhiễu có tốc độ entropy $0.569$. Hiệu giảm nhanh hơn nhiều so với cận $\frac{1.191}n$ từ @eq:aepr-gap: ở mỗi bước, hiệu nhỏ đi từ $14$ đến $22$ lần. @exr:aepr-exponential chứng minh một tốc độ như vậy cho mỗi xích có các xác suất chuyển dương.

::: check chk:aepr-markov
1. Một xích có ba trạng thái đi vòng $1 \to 2 \to 3 \to 1$ với xác suất $0.75$ ở mỗi bước, và đứng yên với xác suất $0.25$. Tìm tốc độ entropy của xích.
2. Với những xích nào thì $\overline H = 0$?
3. Trong @prop:aepr-hidden, cho $f$ là đơn ánh. Hai vế của @eq:aepr-hidden là gì khi $n = 2$?
:::
