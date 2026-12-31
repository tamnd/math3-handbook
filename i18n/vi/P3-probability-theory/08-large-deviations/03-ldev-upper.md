---
title: Cận trên của Cramér
source: content/P3-probability-theory/08-large-deviations/03-ldev-upper.md
source_hash: "7a3a34e6"
translator: agent
reviewed_by: ""
---

Cận Chernoff của P1 đúng với mọi phân phối có hàm sinh mômen hữu hạn. Với hàm tốc độ của @def:ldev-rate, nó có một dạng gọn gàng, và nó mở rộng từ các nửa đường thẳng sang mọi tập đóng.

## Một con xúc xắc

Cho $S_n$ là tổng của $n$ con xúc xắc cân đối, có kỳ vọng $3.5n$. Khả năng để trung bình của các con xúc xắc bằng $4$ trở lên là bao nhiêu? Hàm Go `DieTail` tính chính xác phân phối của $S_n$, bằng cách thêm từng con xúc xắc một, rồi cộng đuôi của nó. Tốc độ của xúc xắc tại $4$ là $I(4) = 0.043253$; ta tính nó trong @sec:ldev-sanov, ở đó nó hóa ra là một entropy tương đối.

| $n$ | $10$ | $100$ | $1000$ |
| --- | --- | --- | --- |
| $\mathbb{P}(S_n \ge 4n)$ | $0.20497$ | $0.0018230$ | $7.7042 \times 10^{-21}$ |
| $e^{-n I(4)}$ | $0.64886$ | $0.013229$ | $1.6420 \times 10^{-19}$ |
| $-\frac1n \log \mathbb{P}(S_n \ge 4n)$ | $0.1585$ | $0.0631$ | $0.0463$ |

Trong mỗi cột, cận nằm trên giá trị chính xác, và số mũ ở hàng cuối tiến tới $0.043253$ từ phía trên. Định lý tiếp theo chứng minh điều thứ nhất cho mọi $n$ và mọi phân phối.

## Cận cho mọi n

::: theorem thm:ldev-upper (Cận trên của Cramér)
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối với hàm sinh tích lũy $\Lambda$, trong đó $0$ thuộc phần trong của $D_\Lambda$, với kỳ vọng $m$ và hàm tốc độ $I$. Đặt $S_n = X_1 + \cdots + X_n$. Với mỗi $n \ge 1$:

1. $\mathbb{P}(S_n \ge nx) \le e^{-n I(x)}$ với mỗi $x \ge m$;
2. $\mathbb{P}(S_n \le nx) \le e^{-n I(x)}$ với mỗi $x \le m$;
3. $\mathbb{P}(S_n / n \in F) \le 2 e^{-n I(F)}$ với mỗi tập đóng $F \subseteq \mathbb{R}$, trong đó $I(F) = \inf_{x \in F} I(x)$.
:::

::: proof
1. Theo cận Chernoff (@thm:chernoff-bound), với mỗi $\theta \ge 0$,
$$ \mathbb{P}(S_n \ge nx) \le e^{-n\theta x} \, \mathbb{E}[e^{\theta X_1}]^n = e^{-n(\theta x - \Lambda(\theta))} . $$
Lấy infimum của vế phải theo $\theta \ge 0$. Theo phần 3 của @prop:ldev-rate-properties, $\sup_{\theta \ge 0} (\theta x - \Lambda(\theta)) = I(x)$ khi $x \ge m$.
2. Các biến $-X_i$ có hàm sinh tích lũy $\theta \mapsto \Lambda(-\theta)$, kỳ vọng $-m$ và hàm tốc độ $x \mapsto I(-x)$. Áp dụng phần 1 cho chúng tại điểm $-x \ge -m$.
3. Nếu $m \in F$, thì $I(F) = I(m) = 0$, và cận $2$ hiển nhiên đúng. Trong trường hợp còn lại, tập mở $\mathbb{R} \setminus F$ chứa $m$. Đặt $x_+ = \inf (F \cap [m, \infty))$ và $x_- = \sup (F \cap (-\infty, m])$, với $x_+ = \infty$ hoặc $x_- = -\infty$ khi tập tương ứng rỗng. Vì $F$ đóng, $x_+$ và $x_-$ thuộc $F$ khi chúng hữu hạn, và $F \subseteq (-\infty, x_-] \cup [x_+, \infty)$. Theo phần 1 và phần 2,
$$ \mathbb{P}(S_n / n \in F) \le \mathbb{P}(S_n \le n x_-) + \mathbb{P}(S_n \ge n x_+) \le e^{-n I(x_-)} + e^{-n I(x_+)} \le 2 e^{-n I(F)} , $$
trong đó một số hạng có đầu mút vô hạn bằng $0$.
:::

::: lean thm:ldev-upper
:::

Chứng minh ngắn, nhưng nó cho nhiều hơn một giới hạn: cận đúng với mỗi $n$, với hằng số $1$ trong phần 1 và phần 2 và hằng số $2$ trong phần 3. Vậy đây là một sự bảo đảm mà một chương trình hay một nhà thống kê có thể dùng cho một mẫu hữu hạn. Với con xúc xắc, nó nói rằng $1000$ lần gieo có trung bình bằng $4$ trở lên với xác suất không quá $1.6 \times 10^{-19}$.

Phần 3 là dạng mà nguyên lý độ lệch lớn của @sec:ldev-cramer cần. Nó nói rằng $\limsup_n \frac1n \log \mathbb{P}(S_n/n \in F) \le -I(F)$. Tốc độ $I(F)$ được quyết định bởi điểm của $F$ gần kỳ vọng nhất theo nghĩa của $I$, và các điểm khác của $F$ không làm thay đổi số mũ.

## Cận Hoeffding như một tốc độ yếu hơn

Cho $a \le X \le b$. Bổ đề Hoeffding (@lem:lln-hoeffding-lemma), áp dụng cho $X - m$, cho $\Lambda(\theta) \le \theta m + \theta^2 (b - a)^2 / 8$. Một $\Lambda$ lớn hơn cho một supremum nhỏ hơn trong @eq:ldev-rate, nên
$$ I(x) \ge \sup_\theta \Big( \theta (x - m) - \frac{\theta^2 (b - a)^2}{8} \Big) = \frac{2 (x - m)^2}{(b - a)^2} . $$ {#eq:ldev-hoeffding-rate}
Bất đẳng thức Hoeffding (@thm:hoeffding) là cận Cramér với tốc độ nhỏ hơn này. Nó chỉ cần miền giá trị $[a, b]$, không cần phân phối, và đó là điểm mạnh của nó. Với một đồng xu cân đối, hai tốc độ gần như trùng nhau: $2(0.1)^2 = 0.02$ so với $I(0.6) = 0.020136$. Với một đồng xu có xác suất ra mặt ngửa $0.1$, chúng không trùng nhau, như @exr:ldev-hoeffding-weak cho thấy.

::: check chk:ldev-upper
1. Dùng phần 1 của @thm:ldev-upper với tốc độ của phân phối Poisson để chặn trên $\mathbb{P}(N \ge 200)$ với $N$ có phân phối Poisson với kỳ vọng $100$.
2. Cho $F = (-\infty, 2] \cup [5, \infty)$ với con xúc xắc. Chứng minh của phần 3 dùng hai số $x_-$ và $x_+$ nào?
3. Vì sao định lý cần $x \ge m$ trong phần 1? Cận Chernoff cho gì khi $x < m$?
:::
