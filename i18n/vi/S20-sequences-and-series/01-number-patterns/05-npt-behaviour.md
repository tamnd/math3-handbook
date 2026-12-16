---
title: "Tăng, giảm, hay không tăng không giảm"
source: content/S20-sequences-and-series/01-number-patterns/05-npt-behaviour.md
source_hash: "1870b122"
translator: agent
reviewed_by: ""
---

Các số hạng của một dãy số có thể đi lên ở mỗi bước, đi xuống ở mỗi bước, hoặc lúc lên lúc xuống. Chúng cũng có thể tiến lại ngày càng gần một số. Trong mục này ta đặt tên cho các kiểu biến thiên đó, và ta học cách chứng minh chúng.

## Dãy số tăng và dãy số giảm

::: definition def:npt-monotone (Tăng và giảm)
Một dãy số $(a_n)$ là một **dãy số tăng** khi $a_{n+1} > a_n$ với mọi $n$. Nó là một **dãy số giảm** khi $a_{n+1} < a_n$ với mọi $n$.
:::

@fig:npt-kinds cho thấy bốn dãy số. Các số chính phương chia cho 8 tăng, và $\frac8n$ giảm. Dãy số $2(-1)^n$ nhảy qua lại giữa $-2$ và 2, nên nó không tăng cũng không giảm. Dãy số cuối cùng lúc lên lúc xuống, nên nó không tăng cũng không giảm, nhưng các số hạng của nó tiến lại ngày càng gần 2.

::: figure fig:npt-kinds {fig=s20-npt-kinds width=1}
Bốn dãy số với $n = 1, \dots, 8$. (a) $\frac{n^2}{8}$ tăng. (b) $\frac8n$ giảm. (c) $2(-1)^n$ nhảy qua lại giữa $-2$ và 2. (d) $2 + \frac{2(-1)^n}{n}$ lúc lên lúc xuống, ngày càng gần đường nét đứt ở độ cao 2.
:::

Một dãy số không đổi, như $3, 3, 3, \dots$, không phải là dãy số tăng cũng không phải là dãy số giảm theo nghĩa của ta.

Ở S17, một [[increasing-function]] so sánh hai đầu vào bất kỳ: $x_1 < x_2$ cho $f(x_1) < f(x_2)$. Định nghĩa của ta chỉ so sánh mỗi số hạng với số hạng tiếp theo. Với dãy số, như vậy là đủ.

::: proposition prop:npt-chain (Chỉ cần so sánh hai số hạng liền nhau)
Cho $(a_n)$ là một dãy số tăng. Khi đó $a_m < a_n$ với mọi vị trí $m < n$. Cũng vậy, một dãy số giảm có $a_m > a_n$ với mọi $m < n$.
:::

::: proof
Cho $m < n$. Các số hạng từ $a_m$ đến $a_n$ tạo thành một chuỗi gồm $n - m$ bước:
$$ a_m < a_{m+1} < a_{m+2} < \dots < a_n. $$
Theo định nghĩa, mỗi bước đều đi lên. Vậy số hạng cuối lớn hơn số hạng đầu, $a_m < a_n$. Với một dãy số giảm, mỗi bước đều đi xuống, và $a_m > a_n$.
:::

Vậy một dãy số tăng, khi xem là một hàm số trên $1, 2, 3, \dots$, là một hàm số đồng biến, và điều tương tự đúng với một dãy số giảm và một [[decreasing-function]].

## Hai phép thử

Để chứng minh một dãy số tăng, ta chỉ ra rằng mỗi hiệu $a_{n+1} - a_n$ đều dương. Để chứng minh nó giảm, ta chỉ ra rằng mỗi hiệu đều âm. Đây là phép thử hiệu.

::: example ex:npt-fraction-down
Chứng minh rằng $a_n = \frac{n + 1}{n}$ là một dãy số giảm.

Viết $a_n = 1 + \frac1n$. Khi đó
$$ a_n - a_{n+1} = \frac1n - \frac{1}{n + 1} = \frac{(n + 1) - n}{n(n + 1)} = \frac{1}{n(n + 1)} > 0. $$
Vậy $a_{n+1} < a_n$ với mọi $n$, và dãy số giảm.
:::

Khi mọi số hạng đều dương, ta có thể so sánh bằng phép chia. Nếu $\frac{a_{n+1}}{a_n} > 1$ thì $a_{n+1} > a_n$, và nếu $\frac{a_{n+1}}{a_n} < 1$ thì $a_{n+1} < a_n$. Đây là phép thử tỉ số. Nó có ích với các công thức có lũy thừa, vì các lũy thừa triệt tiêu nhau.

::: example ex:npt-ratio
$a_n = \frac{n}{2^n}$ có phải là một dãy số giảm không?

Mọi số hạng đều dương, và
$$ \frac{a_{n+1}}{a_n} = \frac{n + 1}{2^{n+1}} \cdot \frac{2^n}{n} = \frac{n + 1}{2n}. $$
Với $n = 1$, tỉ số bằng 1, nên $a_2 = a_1 = \frac12$. Với $n \ge 2$ ta có $n + 1 < 2n$, nên tỉ số nhỏ hơn 1. Dãy số không phải là dãy số giảm, vì hai số hạng đầu của nó bằng nhau. Nó giảm kể từ số hạng thứ hai: $\frac12 > \frac38 > \frac14 > \frac{5}{32} > \dots$
:::

Một dãy số cũng có thể đổi chiều. Các chấm của $a_n = n^2 - 6n + 10$ ở @fig:npt-dots đi xuống rồi đi lên. Theo @prop:npt-quadratic, các hiệu của nó là $2n - 5$, âm khi $n = 1, 2$ và dương khi $n \ge 3$. Vậy các số hạng giảm xuống tới $a_3 = 1$, và kể từ $a_3$ trở đi chúng tăng.

::: pitfall pit:npt-first-steps (Vài bước đầu không phải là mọi bước)
Minh tính $a_n = 30n - n^3$ với $n = 1, 2, 3$ và được $29, 52, 63$. Bạn ấy viết “dãy số tăng”. Nhưng $a_4 = 56$ và $a_5 = 25$. Phép thử bằng hiệu đòi hỏi mọi $n$, nên nó cần một công thức cho $a_{n+1} - a_n$ và một lý do cho dấu của nó. Vài số hạng chỉ gợi ý câu trả lời.
:::

## Các số hạng dần ổn định

Các số hạng của $a_n = \frac{n + 1}{n} = 1 + \frac1n$ giảm dần về phía 1, và chúng không bao giờ đạt tới 1. Chúng tiến gần tới mức nào? Khoảng cách giữa $a_n$ và 1 là $\frac1n$. Nó nhỏ hơn $0.1$ khi $n > 10$, và nhỏ hơn $0.001$ khi $n > 1000$. @fig:npt-settle cho thấy dải các độ cao từ 0,9 đến 1,1. Kể từ $n = 11$, mọi chấm đều nằm trong dải đó.

::: figure fig:npt-settle {fig=s20-npt-settle width=0.85}
Các chấm của $\frac{n + 1}{n}$ với $n = 1, \dots, 20$. Trục đứng bắt đầu từ 0,8. Dải tô màu chứa các độ cao từ 0,9 đến 1,1, và các chấm kể từ $n = 11$ nằm trong dải đó.
:::

Với mọi dải quanh 1, dù hẹp đến đâu, các chấm đi vào dải tại một vị trí nào đó và ở lại trong dải từ đó về sau. Ta nói rằng các số hạng ổn định gần 1. Dãy số $2 + \frac{2(-1)^n}{n}$ của @fig:npt-kinds ổn định gần 2 theo cùng cách đó, từ cả hai phía. Dãy số $2(-1)^n$ không ổn định, và các số chính phương lớn vượt mọi số. Chương 10 dùng ý tưởng này cho các tổng có vô hạn số hạng, và N1 Giải tích cho định nghĩa chính xác của giới hạn.

::: check chk:npt-behaviour
1. $a_n = 7 - 3n$ tăng, giảm hay không tăng không giảm? Chứng minh câu trả lời của bạn bằng phép thử hiệu.
2. Dùng phép thử tỉ số để chứng tỏ rằng $a_n = \frac{3^n}{n + 1}$ là dãy số tăng.
3. $a_n = (-1)^n n$ tăng, giảm hay không tăng không giảm?
4. Kể từ vị trí nào thì các số hạng của $1 + \frac1n$ nhỏ hơn 1,01?
:::
