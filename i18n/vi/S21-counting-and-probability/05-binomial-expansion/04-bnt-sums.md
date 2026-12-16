---
title: "Tổng của các hệ số nhị thức"
source: content/S21-counting-and-probability/05-binomial-expansion/04-bnt-sums.md
source_hash: "1491e1c8"
translator: agent
reviewed_by: ""
---

Định lý nhị thức đúng với mọi số $a$ và $b$. Khi ta thay vào các số đặc biệt, chẳng hạn $a = b = 1$, vế trái trở thành một số đơn giản, và vế phải trở thành một tổng của các hệ số nhị thức. Mỗi tổng như vậy cũng có một chứng minh bằng cách đếm.

## Tổng của một hàng

::: proposition prop:bnt-row-sum (Tổng của một hàng)
Với mọi số tự nhiên $n \ge 0$,
$$ \binom{n}{0} + \binom{n}{1} + \binom{n}{2} + \dots + \binom{n}{n} = 2^n. $$
:::

::: proof
Đặt $a = b = 1$ trong @thm:bnt-binomial. Vế trái là $(1 + 1)^n = 2^n$, và mỗi số hạng ở vế phải là $\binom{n}{k} \cdot 1 \cdot 1$.
:::

Chứng minh bằng cách đếm xét một tập có $n$ phần tử. Theo Chương 1, tập đó có $2^n$ tập con. Hãy phân loại các tập con theo số phần tử của chúng. Có $\binom{n}{k}$ tập con có đúng $k$ phần tử, và mỗi tập con có đúng một cỡ từ 0 đến $n$. Vậy tổng của các $\binom{n}{k}$ là số tất cả các tập con, tức là $2^n$. Chẳng hạn, tổng của hàng 10 trong @fig:bnt-row-ten là $2^{10} = 1024$.

## Chẵn và lẻ

::: proposition prop:bnt-alternating (Tổng có dấu đan xen)
Với mọi số tự nhiên $n \ge 1$,
$$ \binom{n}{0} - \binom{n}{1} + \binom{n}{2} - \dots + (-1)^n \binom{n}{n} = 0. $$
Vậy một tập có $n \ge 1$ phần tử có số tập con với số phần tử chẵn bằng số tập con với số phần tử lẻ, cụ thể là $2^{n-1}$ tập con mỗi loại.
:::

::: proof
Đặt $a = 1$ và $b = -1$ trong @thm:bnt-binomial. Vế trái là $(1 - 1)^n = 0^n = 0$, vì $n \ge 1$, và vế phải là tổng có dấu đan xen. Chuyển các số hạng có $k$ lẻ sang vế kia. Khi đó tổng của các $\binom{n}{k}$ có $k$ chẵn bằng tổng có $k$ lẻ. Theo @prop:bnt-row-sum, hai tổng này cộng lại bằng $2^n$, nên mỗi tổng bằng $2^{n-1}$.
:::

Với $n = 3$, tập $\{1, 2, 3\}$ có các tập con chẵn $\{\ \}$, $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ và các tập con lẻ $\{1\}$, $\{2\}$, $\{3\}$, $\{1, 2, 3\}$: mỗi loại bốn tập, và $1 - 3 + 3 - 1 = 0$.

## Một ban có một trưởng ban

::: proposition prop:bnt-chair (Mỗi hệ số nhân với $k$ của nó)
Với mọi số tự nhiên $n \ge 1$,
$$ 1 \cdot \binom{n}{1} + 2 \cdot \binom{n}{2} + 3 \cdot \binom{n}{3} + \dots + n \cdot \binom{n}{n} = n \cdot 2^{n-1}. $$
:::

::: proof
Một câu lạc bộ có $n$ thành viên. Ta đếm số cách lập một ban từ các thành viên và chọn một thành viên của ban làm trưởng ban. Ta đếm theo hai cách.

Cách thứ nhất, phân loại theo cỡ $k$ của ban. Có $\binom{n}{k}$ ban có $k$ thành viên, và mỗi ban có $k$ cách chọn trưởng ban. Vậy có $k \binom{n}{k}$ cách với một ban cỡ $k$, và vế trái đếm tất cả các cách.

Cách thứ hai, chọn trưởng ban trước, có $n$ cách. Sau đó mỗi thành viên trong $n - 1$ thành viên còn lại ở trong ban hoặc không, nên có $2^{n-1}$ cách chọn phần còn lại của ban. Ta được $n \cdot 2^{n-1}$ cách. Cả hai cách đếm cùng đếm các lựa chọn giống nhau, nên chúng bằng nhau.
:::

Với $n = 4$: $1 \cdot 4 + 2 \cdot 6 + 3 \cdot 4 + 4 \cdot 1 = 32 = 4 \cdot 2^3$. @thm:bdi-mean dùng tổng này để tìm kỳ vọng của phân phối nhị thức.

## Các lũy thừa của 11

Bây giờ ta có thể trả lời câu hỏi ở đầu chương. Theo @cor:bnt-special với $x = 10$,
$$ 11^n = (1 + 10)^n = \binom{n}{0} + \binom{n}{1} 10 + \binom{n}{2} 10^2 + \dots + \binom{n}{n} 10^n. $$
Vậy $11^n$ là số có các “chữ số” $\binom{n}{n}, \dots, \binom{n}{1}, \binom{n}{0}$, đọc từ trái sang. Với $n \le 4$, tất cả các hệ số đều nhỏ hơn 10, nên chúng là các chữ số thật, và $11^4 = 14641$. Ở hàng 5, hai số 10 không vừa một hàng chữ số, và ta phải nhớ sang hàng bên trái:
$$ 11^5 = 1 \cdot 10^5 + 5 \cdot 10^4 + 10 \cdot 10^3 + 10 \cdot 10^2 + 5 \cdot 10 + 1 = 161\,051. $$
Quy luật không bị phá vỡ. Nó bị che đi bởi các phép nhớ.

## Lũy thừa tăng nhanh

Khi tất cả các số hạng đều dương, ta có thể bỏ đi một số số hạng và được một bất đẳng thức.

::: proposition prop:bnt-lower (Một chặn dưới cho một lũy thừa)
Với mọi số $x \ge 0$ và mọi số tự nhiên $n \ge 2$,
$$ (1 + x)^n \ge 1 + nx + \frac{n(n - 1)}{2} x^2 \ge 1 + nx. $$
:::

::: proof
Theo @cor:bnt-special, $(1 + x)^n = 1 + nx + \binom{n}{2} x^2 + \dots + x^n$, và $\binom{n}{2} = \frac{n(n - 1)}{2}$. Với $x \ge 0$, mỗi số hạng đều không nhỏ hơn 0. Bỏ đi tất cả các số hạng sau số hạng thứ ba, rồi bỏ cả số hạng thứ ba.
:::

Chẳng hạn, $1.01^{100} \ge 1 + 100 \cdot 0.01 = 2$. Vậy với lãi suất 1%, một khoản tiền ít nhất tăng gấp đôi trong 100 năm. Với $x = 1$, mệnh đề cho $2^n \ge 1 + n + \frac{n(n - 1)}{2} > \frac{n^2}{2}$. Vậy $\frac{n}{2^n} < \frac{2}{n}$, và $\frac{n}{2^n}$ nhỏ tùy ý khi $n$ đủ lớn: $2^n$ tăng nhanh hơn $n$ rất nhiều.

::: check chk:bnt-sums
1. Tính $\binom{7}{0} + \binom{7}{1} + \dots + \binom{7}{7}$ và $\binom{7}{0} + \binom{7}{2} + \binom{7}{4} + \binom{7}{6}$.
2. Kiểm tra @prop:bnt-chair với $n = 3$.
3. Tính $101^3$ bằng định lý nhị thức.
4. Chứng tỏ rằng $1.1^{20} \ge 3$ bằng @prop:bnt-lower.
:::
