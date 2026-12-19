---
title: Định lý Vitali và bổ đề Scheffé
source: content/P3-probability-theory/02-expectation-integral/05-pexp-vitali.md
source_hash: "85001ddf"
translator: agent
reviewed_by: ""
---

Tính khả tích đều chính là điều kiện biến hội tụ theo xác suất thành hội tụ của các kỳ vọng. Trước khi phát biểu định lý, ta xét một trường hợp mà khoảng cách theo trung bình tính được chính xác.

::: example ex:pexp-coin-mean (Tỉ lệ mặt ngửa, xét theo trung bình)
Cho $\bar X_n$ là tỉ lệ mặt ngửa trong $n$ lần tung một đồng xu cân đối. Luật yếu số lớn của P1 nói rằng $\bar X_n \to \frac12$ theo xác suất. Các biến bị chặn bởi $1$, nên họ này khả tích đều. Khoảng cách theo trung bình $\mathbb{E}|\bar X_n - \frac12|$, tính bằng cách lấy tổng theo phân phối nhị thức, là

| $n$ | $\mathbb{E}\lvert \bar X_n - \frac12\rvert$ | chặn $\frac{1}{2\sqrt{n}}$ | $\sqrt{n} \, \mathbb{E}\lvert \bar X_n - \frac12\rvert$ |
| --- | --- | --- | --- |
| $10$ | $0.1230$ | $0.1581$ | $0.3891$ |
| $100$ | $0.0398$ | $0.0500$ | $0.3979$ |
| $1000$ | $0.0126$ | $0.0158$ | $0.3988$ |

Chặn trên đến từ bất đẳng thức Lyapunov, $\mathbb{E}|\bar X_n - \frac12| \le \sqrt{\operatorname{Var}(\bar X_n)} = \frac{1}{2\sqrt{n}}$. Cột cuối tiến tới $\frac12 \sqrt{2/\pi} \approx 0.3989$, kỳ vọng của $\frac12 |Z|$ với $Z$ chuẩn tắc. Ở đây ta thấy định lý giới hạn trung tâm của Chương 7 đang vận hành.
:::

## Định lý Vitali

N6 chứng minh định lý Vitali trên một không gian có độ đo hữu hạn (@thm:mct-vitali). Sau đây là dạng của nó cho các biến ngẫu nhiên, với hội tụ theo xác suất. Ta viết $X_n \to X$ trong $L^1$ khi $\mathbb{E}|X_n - X| \to 0$; @sec:pexp-modes định nghĩa kiểu hội tụ này trong trường hợp tổng quát.

::: theorem thm:pexp-vitali (Định lý hội tụ Vitali)
Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên khả tích với $X_n \to X$ theo xác suất. Khi đó hai khẳng định sau tương đương:

1. họ $(X_n)$ khả tích đều;
2. $X$ khả tích và $\mathbb{E}|X_n - X| \to 0$.

Nếu chúng đúng thì $\mathbb{E}[X_n] \to \mathbb{E}[X]$.
:::

::: proof
Ta chứng minh 1 kéo theo 2. Chiều ngược lại là @exr:pexp-vitali-converse.

Trước hết, $X$ khả tích. Theo định lý Riesz trong N6 (@prop:lsp-riesz-subsequence), có một dãy con $X_{n_k}$ tiến tới $X$ hầu chắc chắn. Theo bổ đề Fatou, $\mathbb{E}|X| \le \liminf_k \mathbb{E}|X_{n_k}| \le \sup_n \mathbb{E}|X_n|$, và đại lượng này hữu hạn theo @prop:pexp-ui-forms.

Tiếp theo, cố định $\varepsilon > 0$. Họ $(X_n)$ và biến đơn lẻ $X$ đều khả tích đều, nên theo phần 2 của @prop:pexp-ui-forms có $\delta > 0$ sao cho $\mathbb{E}[|X_n| \mathbf{1}_A] < \varepsilon$ và $\mathbb{E}[|X| \mathbf{1}_A] < \varepsilon$ với mọi $n$ và mọi biến cố $A$ có $\mathbb{P}(A) < \delta$. Đặt $A_n = \{|X_n - X| > \varepsilon\}$. Khi đó
$$ \mathbb{E}|X_n - X| \le \varepsilon + \mathbb{E}\big[|X_n - X| \mathbf{1}_{A_n}\big] \le \varepsilon + \mathbb{E}\big[|X_n| \mathbf{1}_{A_n}\big] + \mathbb{E}\big[|X| \mathbf{1}_{A_n}\big] . $$
Vì $X_n \to X$ theo xác suất nên $\mathbb{P}(A_n) < \delta$ với mọi $n$ đủ lớn, và khi đó vế phải nhỏ hơn $3\varepsilon$. Cuối cùng, $|\mathbb{E}[X_n] - \mathbb{E}[X]| \le \mathbb{E}|X_n - X|$.
:::

Định lý Vitali chứa định lý hội tụ bị trội, nhờ phần 2 của @prop:pexp-bounded-lp-ui, và nó lại chỉ cần hội tụ theo xác suất. Với các gai, $X_n \to 0$ hầu chắc chắn, nhưng $\mathbb{E}|X_n - 0| = 1$ không tiến tới $0$: định lý nói rằng họ này không thể khả tích đều, điều ta đã thấy trong @ex:pexp-ui-three-families. Với các gai nhỏ hơn, $\mathbb{E}|X_n| = 1/\sqrt{n} \to 0$, đúng như định lý dự đoán.

::: pitfall pit:pexp-vitali-means (Kỳ vọng hội tụ không kéo theo tính khả tích đều)
Sự hội tụ của các kỳ vọng $\mathbb{E}[X_n] \to \mathbb{E}[X]$ yếu hơn khẳng định 2. Đặt $X_n = n \, \mathbf{1}\{U < 1/n\} - n \, \mathbf{1}\{U > 1 - 1/n\}$. Khi đó $\mathbb{E}[X_n] = 0$ với mọi $n$ và $X_n \to 0$ hầu chắc chắn, nhưng $\mathbb{E}|X_n| = 2$. Hai gai ngược dấu triệt tiêu nhau trong kỳ vọng. Với các biến không âm, sự triệt tiêu này không xảy ra được, và bổ đề Scheffé dưới đây làm cho nhận xét này trở nên chính xác.
:::

## Bổ đề Scheffé

Với các biến không âm, sự hội tụ của các kỳ vọng là đủ. Cùng lập luận đó áp dụng được cho các hàm mật độ, và khi đó nó cho một dạng mạnh của sự hội tụ của các phân phối. Cả hai dạng đều được gọi là **bổ đề Scheffé**.

::: proposition prop:pexp-scheffe (Bổ đề Scheffé)
1. Cho $X_n \ge 0$ với $X_n \to X$ hầu chắc chắn và $\mathbb{E}[X_n] \to \mathbb{E}[X] < \infty$. Khi đó $\mathbb{E}|X_n - X| \to 0$.
2. Cho $\mu$ là một độ đo trên một không gian $S$, và cho $f_n$ và $f$ là các hàm mật độ xác suất đối với $\mu$ với $f_n \to f$ $\mu$-hầu khắp nơi. Khi đó $\int |f_n - f| \, d\mu \to 0$, và các phân phối $P_n = f_n \mu$ và $P = f \mu$ thỏa mãn
$$ \sup_{A} |P_n(A) - P(A)| = \frac12 \int |f_n - f| \, d\mu \to 0 . $$ {#eq:pexp-total-variation}
:::

::: proof
1. Vì $|x| = 2x^+ - x$ nên $|X - X_n| = 2(X - X_n)^+ - (X - X_n)$. Biến $(X - X_n)^+$ tiến tới $0$ hầu chắc chắn và nằm giữa $0$ và $X$, một biến khả tích. Theo định lý hội tụ bị trội, $\mathbb{E}[(X - X_n)^+] \to 0$. Ngoài ra $\mathbb{E}[X - X_n] \to 0$ theo giả thiết. Vậy $\mathbb{E}|X - X_n| \to 0$.

2. Khẳng định thứ nhất là phần 1 trên không gian đo $(S, \mu)$, với $\int f_n \, d\mu = \int f \, d\mu = 1$; chứng minh trên không dùng $\mu(S) = 1$, mà chỉ dùng việc $f$ khả tích. Với một biến cố $A$, $P_n(A) - P(A) = \int_A (f_n - f) \, d\mu$. Đại lượng này lớn nhất khi $A = \{f_n > f\}$, và khi đó nó bằng $\int (f_n - f)^+ \, d\mu$. Vì $\int (f_n - f) \, d\mu = 0$, phần dương và phần âm có tích phân bằng nhau, mỗi tích phân bằng $\frac12 \int |f_n - f| \, d\mu$. Chặn tương tự cũng đúng cho $P(A) - P_n(A)$.
:::

Vế trái của @eq:pexp-total-variation là [[total-variation-distance]] giữa $P_n$ và $P$, như trong P1, Chương 12. Nó kiểm soát xác suất của mọi biến cố cùng một lúc, nên nó mạnh hơn nhiều so với hội tụ theo phân phối của P1. Chương 5 nghiên cứu kiểu hội tụ yếu hơn này, và đó là tất cả những gì định lý giới hạn trung tâm cho ta.

::: example ex:pexp-scheffe-normal (Hai phân phối chuẩn)
Hàm mật độ của phân phối chuẩn với kỳ vọng $\frac1n$ và phương sai $1$ tiến tới hàm mật độ chuẩn tắc tại mọi điểm. Khoảng cách $\int |f_n - f| \, dx$ bằng $2\big(2\Phi(\frac{1}{2n}) - 1\big)$, trong đó $\Phi$ là hàm phân phối chuẩn tắc. Chương trình tính khoảng cách này từ công thức trên và bằng công thức trung điểm trên $[-12, 12]$ với $200\,000$ ô; hai kết quả khớp nhau tới $10^{-6}$.

| $n$ | $1$ | $2$ | $4$ | $8$ | $16$ |
| --- | --- | --- | --- | --- | --- |
| $\int \lvert f_n - f\rvert$ | $0.765850$ | $0.394825$ | $0.198953$ | $0.099671$ | $0.049860$ |

Khoảng cách xấp xỉ $\frac{0.8}{n}$ khi $n$ lớn, vì $2\Phi'(0) \cdot 2 \cdot \frac{1}{2n} = \frac{2}{\sqrt{2\pi}} \cdot \frac1n \approx \frac{0.798}{n}$.
:::

::: example ex:pexp-scheffe-uniform (Phân phối đều trên các đoạn dài hơn)
Cho $f_n$ là hàm mật độ đều trên $[0, 1 + \frac1n]$ và $f$ là hàm mật độ đều trên $[0, 1]$. Khi đó $f_n \to f$ tại mọi điểm $x \neq 1$. Trên $[0, 1]$, $f - f_n = 1 - \frac{n}{n + 1} = \frac{1}{n + 1}$, và trên $(1, 1 + \frac1n]$, $f_n - f = \frac{n}{n + 1}$. Vậy $\int |f_n - f| = \frac{1}{n + 1} + \frac1n \cdot \frac{n}{n + 1} = \frac{2}{n + 1}$, và biến cố $A = [0, 1]$ có $P(A) - P_n(A) = \frac{1}{n + 1}$, bằng một nửa khoảng cách.
:::

::: check chk:pexp-vitali
1. Cho $X_n = \bar X_n^2$, với $\bar X_n$ là tỉ lệ mặt ngửa trong $n$ lần tung đồng xu cân đối. $\mathbb{E}[X_n]$ có hội tụ không, và nếu có thì hội tụ về giá trị nào?
2. Cho $X_n \ge 0$ khả tích đều với $X_n \to 0$ theo xác suất. Hãy chứng minh rằng $\mathbb{E}[X_n] \to 0$.
3. Trong @ex:pexp-scheffe-uniform, hãy tìm khoảng cách biến phân toàn phần khi $n = 9$.
:::
