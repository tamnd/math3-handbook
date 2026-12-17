---
title: "Dần tới một số nghĩa là gì"
source: content/S24-precalculus/08-sequence-limits/02-sql-tends.md
source_hash: "66088e51"
translator: agent
reviewed_by: ""
---

“Các số hạng tiến sát về 1” là một lời mô tả, không phải một định nghĩa. Ta cần một phép thử mà một dãy số vượt qua hoặc không, không cần hình vẽ và không cần bảng số. Đó là phép thử mà S20 đã dùng cho tổng của một chuỗi trong @def:inf-sum. Từ một lúc nào đó trở đi, mọi số hạng phải nằm trong một dung sai cho trước quanh giới hạn, dù dung sai nhỏ đến đâu.

## Định nghĩa

::: definition def:sql-limit (Giới hạn của dãy số)
Một số $L$ là **giới hạn của dãy số** $a_1, a_2, a_3, \dots$ nếu với mọi dung sai $\varepsilon > 0$ có một số tự nhiên $N$ sao cho
$$ |a_n - L| < \varepsilon \quad \text{với mọi } n \ge N. $$
Khi đó ta nói dãy số *dần tới* $L$, hay *hội tụ về* $L$, và ta viết
$$ \lim_{n \to \infty} a_n = L \qquad \text{hoặc} \qquad a_n \to L. $$
Một dãy số có giới hạn là dãy *hội tụ*, và một dãy không có giới hạn là dãy *phân kỳ*.
:::

Ký hiệu $\varepsilon$ là chữ cái Hy Lạp epsilon. Theo @sec:ieq-absolute, bất đẳng thức $|a_n - L| < \varepsilon$ nói rằng $a_n$ nằm trong khoảng mở từ $L - \varepsilon$ đến $L + \varepsilon$. Trong một hình vẽ các chấm, khoảng này là một dải nằm ngang quanh độ cao $L$. Định nghĩa nói rằng: với mọi dải quanh $L$, dù mỏng đến đâu, các chấm từ một chỉ số nào đó trở đi đều nằm bên trong nó. Chỉ số $N$ có thể phụ thuộc vào $\varepsilon$, và một dải mỏng hơn thường cần một $N$ lớn hơn. Dấu $\infty$ trong $\lim_{n \to \infty}$ không phải là một số. Nó là một phần của cụm từ “khi $n$ tăng lên không ngừng”.

Ta nên nghĩ về định nghĩa như một trò chơi giữa hai người. Một người chọn một dung sai $\varepsilon$, nhỏ bao nhiêu tùy thích. Người kia phải trả lời bằng một $N$ thỏa mãn. Giới hạn là $L$ nếu người thứ hai luôn trả lời được.

::: example ex:sql-one-over-n (Dãy 1/n)
Ta chứng minh rằng $\frac{1}{n} \to 0$. Cho $\varepsilon > 0$. Chọn một số tự nhiên $N > \frac{1}{\varepsilon}$. Với mọi $n \ge N$,
$$ \left|\frac1n - 0\right| = \frac1n \le \frac1N < \varepsilon. $$
Với $\varepsilon = 0.001$, câu trả lời $N = 1001$ thỏa mãn, và với $\varepsilon = 10^{-6}$, câu trả lời $N = 1\,000\,001$ thỏa mãn.
:::

Tương tự, $\frac{1}{\sqrt n} \to 0$: chọn $N > \frac{1}{\varepsilon^2}$, để $\sqrt{n} \ge \sqrt N > \frac{1}{\varepsilon}$ khi $n \ge N$. Và một dãy hằng $a_n = c$ dần tới $c$, với $N = 1$ cho mọi $\varepsilon$.

::: example ex:sql-rational (Một thương dần tới 2)
Cho $a_n = \frac{2n + 1}{n + 3}$. Các số hạng đầu là $0.75$, $1$, $1.17$, $1.29$, và với $n$ lớn, tử số xấp xỉ gấp đôi mẫu số. Ta chứng minh rằng $a_n \to 2$. Trước hết tính khoảng cách đến 2:
$$ a_n - 2 = \frac{2n + 1 - 2(n + 3)}{n + 3} = -\frac{5}{n + 3}, \qquad \text{nên} \qquad |a_n - 2| = \frac{5}{n + 3}. $$
Cho $\varepsilon > 0$. Khi đó $\frac{5}{n + 3} < \varepsilon$ đúng khi $n + 3 > \frac{5}{\varepsilon}$. Vậy mọi số tự nhiên $N > \frac{5}{\varepsilon} - 3$ đều thỏa mãn. Với $\varepsilon = 0.1$ ta cần $n > 47$, nên $N = 48$, như @fig:sql-band cho thấy.
:::

::: figure fig:sql-band {fig=s24-sql-band width=0.9}
Các số hạng $a_n = \frac{2n + 1}{n + 3}$ và dải từ $1.9$ đến $2.1$. Số hạng $a_{47} = 1.9$ nằm trên mép của dải, và mọi số hạng từ $N = 48$ trở đi đều nằm bên trong nó.
:::

Phương pháp của ví dụ này dùng được cho nhiều dãy số. Viết $|a_n - L|$ dưới một dạng ngắn gọn, chặn trên nó bằng một biểu thức dễ làm cho nhỏ, rồi giải theo $n$. $N$ không cần là số nhỏ nhất thỏa mãn. Mọi $N$ thỏa mãn đều là một câu trả lời đúng, và một số lớn hơn thường dễ tìm hơn.

::: pitfall pit:sql-closer (Tiến gần hơn là chưa đủ)
Các số hạng của $\frac1n$ tiến gần $-1$ hơn sau mỗi bước, vì $\frac1n + 1$ giảm. Thế nhưng $-1$ không phải là giới hạn: khoảng cách đến $-1$ không bao giờ xuống dưới 1. Định nghĩa đòi hỏi khoảng cách xuống dưới mọi dung sai, chứ không chỉ là nó co lại. Hơn nữa, giới hạn không nhất thiết được tiến đến từng bước một. Dãy $\frac{1 + (-1)^n}{n}$ là $0, 1, 0, \frac12, 0, \frac13, \dots$, và nó dần tới 0, dù nó đi ra xa 0 ở mỗi bước chẵn và đạt 0 ở mỗi bước lẻ.
:::

## Giới hạn là duy nhất

Một dãy số có thể tiến sát về hai số cùng một lúc không? Hình vẽ nói không: hai độ cao khác nhau có những dải không gặp nhau, và các chấm không thể nằm trong cả hai. Bất đẳng thức tam giác biến điều này thành một chứng minh.

::: proposition prop:sql-unique (Một dãy số có nhiều nhất một giới hạn)
Nếu $a_n \to L$ và $a_n \to M$ thì $L = M$.
:::

::: proof
Giả sử $L \ne M$, và đặt $\varepsilon = \frac{|L - M|}{2} > 0$. Có một $N_1$ với $|a_n - L| < \varepsilon$ khi $n \ge N_1$, và một $N_2$ với $|a_n - M| < \varepsilon$ khi $n \ge N_2$. Lấy $n$ lớn hơn cả hai. Theo @thm:ieq-triangle,
$$ |L - M| = |(L - a_n) + (a_n - M)| \le |a_n - L| + |a_n - M| < 2\varepsilon = |L - M|, $$
điều này không thể xảy ra. Vậy $L = M$.
:::

Vì thế ta có thể nói về *giới hạn* của dãy. Cùng lập luận đó chỉ ra rằng một số dãy không có giới hạn nào.

::: example ex:sql-alternating (Dãy (-1) mũ n không có giới hạn)
Giả sử $(-1)^n \to L$. Lấy $\varepsilon = 1$. Từ một $N$ nào đó trở đi, mọi số hạng đều cách $L$ không quá 1. Trong các số hạng này có 1 và $-1$, nên $|1 - L| < 1$ và $|-1 - L| < 1$. Khi đó theo @thm:ieq-triangle
$$ 2 = |(1 - L) + (L + 1)| \le |1 - L| + |L + 1| < 2, $$
điều này không thể xảy ra. Vậy $(-1)^n$ phân kỳ.
:::

## Một dãy hội tụ thì bị chặn

Một dãy số là *bị chặn* nếu có một số $B$ với $|a_n| \le B$ cho mọi $n$, để mọi chấm của nó nằm trong một dải quanh trục.

::: proposition prop:sql-bounded (Dãy hội tụ thì bị chặn)
Mọi dãy hội tụ đều bị chặn.
:::

::: proof
Cho $a_n \to L$. Lấy $\varepsilon = 1$: có một $N$ với $|a_n - L| < 1$ khi $n \ge N$. Với những $n$ này, @thm:ieq-triangle cho $|a_n| \le |a_n - L| + |L| < 1 + |L|$. Chỉ còn lại hữu hạn số hạng $a_1, \dots, a_{N-1}$. Gọi $B$ là số lớn nhất trong các số $|a_1|, \dots, |a_{N-1}|$ và $1 + |L|$. Khi đó $|a_n| \le B$ với mọi $n$.
:::

Mệnh đề đảo là sai: $(-1)^n$ bị chặn bởi 1 và không có giới hạn. Nhưng mệnh đề cho một phép thử nhanh về tính phân kỳ. Dãy $\sqrt{n}$ không bị chặn, nên nó không có giới hạn.

::: check chk:sql-tends
1. Với $a_n = \frac{3}{n}$, tìm một $N$ sao cho $|a_n| < 0.01$ với mọi $n \ge N$.
2. Chứng minh rằng $\frac{n}{n + 1} \to 1$. Với $\varepsilon = 0.05$, $N$ nhỏ nhất thỏa mãn là bao nhiêu?
3. Dãy $1, 0, 1, 0, \dots$ có giới hạn không? Dùng lập luận của @ex:sql-alternating.
4. Cho một dãy bị chặn không có giới hạn, và một dãy không bị chặn.
:::
