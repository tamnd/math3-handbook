---
title: "Tỉ số vàng"
source: content/S20-sequences-and-series/07-recursion-fibonacci/05-rcs-golden.md
source_hash: "a9c945d2"
translator: agent
reviewed_by: ""
---

Các số Fibonacci tăng nhanh, nhưng chúng tăng một cách đều đặn. Hãy chia mỗi số Fibonacci cho số đứng trước nó. Bảng sau cho các tỉ số $F_{n+1} / F_n$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $F_{n+1} / F_n$ | $\frac11$ | $\frac21$ | $\frac32$ | $\frac53$ | $\frac85$ | $\frac{13}{8}$ | $\frac{21}{13}$ | $\frac{34}{21}$ | $\frac{55}{34}$ | $\frac{89}{55}$ |
| số thập phân | 1 | 2 | 1,5 | 1,6667 | 1,6 | 1,625 | 1,6154 | 1,6190 | 1,6176 | 1,6182 |

Các tỉ số nhảy lên nhảy xuống, và các bước nhảy nhỏ dần. @fig:rcs-ratios cho thấy các tỉ số ổn định gần số 1,618.

::: figure fig:rcs-ratios {fig=s20-rcs-ratios width=0.75}
Các tỉ số $F_{n+1} / F_n$ với $n = 1$ đến $12$. Chúng nằm ở hai phía của đường nét đứt tại $\phi \approx 1.618$, lần lượt ở trên và ở dưới, và chúng tiến gần đường đó hơn sau mỗi bước.
:::

## Số mà các tỉ số tiến gần tới

Đặt $x_n = F_{n+1} / F_n$. Chia quy tắc $F_{n+2} = F_{n+1} + F_n$ cho $F_{n+1}$:
$$ x_{n+1} = \frac{F_{n+2}}{F_{n+1}} = 1 + \frac{F_n}{F_{n+1}} = 1 + \frac{1}{x_n}. $$
Vậy chính các tỉ số cũng tuân theo một công thức truy hồi: chúng là các phép lặp của hàm số $g(x) = 1 + \frac1x$, từ điểm bắt đầu $x_1 = 1$. Nếu các tỉ số ổn định gần một số $x$, thì $x$ phải là một điểm bất động của $g$, với $x = 1 + \frac1x$. Nhân với $x$:
$$ x^2 = x + 1, \qquad x^2 - x - 1 = 0. $$
Theo @thm:qf-formula, [[quadratic-equation]] này có các nghiệm $\frac{1 + \sqrt5}{2}$ và $\frac{1 - \sqrt5}{2}$. Các tỉ số đều dương, nên chỉ nghiệm thứ nhất có thể là giới hạn của chúng.

::: definition def:rcs-golden (Tỉ số vàng)
**Tỉ số vàng** là số
$$ \phi = \frac{1 + \sqrt5}{2} \approx 1.6180339887. $$
Đó là nghiệm dương của $x^2 = x + 1$. Ta viết $\psi = \frac{1 - \sqrt5}{2} \approx -0.6180339887$ cho nghiệm còn lại.
:::

Hai nghiệm có tổng $\phi + \psi = 1$ và tích $\phi\psi = -1$. Vậy $\psi = -\frac{1}{\phi}$ và $\phi - 1 = \frac{1}{\phi}$. Ở dạng thập phân, $\frac{1}{\phi} \approx 0.618$ và $\phi^2 = \phi + 1 \approx 2.618$: ba số này có cùng các chữ số sau dấu phẩy.

Một hình chữ nhật có các cạnh theo tỉ số $\phi : 1$ là một hình chữ nhật vàng. Cắt bỏ một hình vuông khỏi nó, và hình chữ nhật còn lại có các cạnh $1$ và $\phi - 1 = \frac1\phi$. Tỉ số của nó lại là $\phi : 1$. @fig:rcs-rectangle cho thấy các lần cắt. Các hình chữ nhật ghép từ hình vuông trong @fig:rcs-squares gần với hình chữ nhật vàng: $\frac{13}{8} = 1.625$.

::: figure fig:rcs-rectangle {fig=s20-rcs-rectangle width=0.5}
Một hình chữ nhật vàng với các cạnh $\phi$ và 1. Cắt bỏ một hình vuông cạnh 1 khỏi nó. Hình chữ nhật còn lại lại là hình chữ nhật vàng, và như vậy ta có thể cắt mãi.
:::

Cái tên trẻ hơn con số. Euclid, trong Quyển VI của bộ *Cơ sở*, đã chia một đoạn thẳng theo “tỉ số cực và trung”: cả đoạn so với phần dài hơn bằng phần dài hơn so với phần ngắn hơn. Tỉ số này là $\phi$. Kepler viết trong một bức thư năm 1609 rằng các tỉ số của hai số Fibonacci kề nhau tiến gần tới tỉ số này. Thuật ngữ “lát cắt vàng” xuất hiện trên sách in vào năm 1835, trong một cuốn sách của Martin Ohm [@oconnor2001gr].

## Công thức Binet

Các lũy thừa của $\phi$ và $\psi$ tuân theo quy tắc Fibonacci. Từ $\phi^2 = \phi + 1$, nhân với $\phi^n$ ta được $\phi^{n+2} = \phi^{n+1} + \phi^n$. Điều tương tự đúng với $\psi$. Điều này cho một công thức tường minh cho các số Fibonacci.

::: theorem thm:rcs-binet (Công thức Binet)
Với mọi $n \ge 1$,
$$ F_n = \frac{\phi^n - \psi^n}{\sqrt5}. $$
:::

::: proof
Đặt $G_n = \frac{\phi^n - \psi^n}{\sqrt5}$. Khi đó $G_1 = \frac{\phi - \psi}{\sqrt5} = \frac{\sqrt5}{\sqrt5} = 1$. Ngoài ra $\phi^2 - \psi^2 = (\phi - \psi)(\phi + \psi) = \sqrt5 \cdot 1$, nên $G_2 = 1$. Và
$$ G_{n+1} + G_n = \frac{(\phi^{n+1} + \phi^n) - (\psi^{n+1} + \psi^n)}{\sqrt5} = \frac{\phi^{n+2} - \psi^{n+2}}{\sqrt5} = G_{n+2}. $$
Vậy $(G_n)$ có hai số hạng đầu là 1 và 1 và tuân theo quy tắc Fibonacci. Theo @prop:rcs-two-start, $G_n = F_n$ với mọi $n$. Chương 8 viết lập luận này dưới dạng một chứng minh quy nạp.
:::

Công thức này gây bất ngờ: các căn của 5 triệt tiêu nhau, và mỗi $G_n$ là một số tự nhiên. Jacques Binet công bố công thức này vào năm 1843, trong một công trình về phương trình sai phân tuyến tính [@binet1843]. Abraham de Moivre đã biết nó sớm hơn, vào năm 1718 [@oconnor2015bi].

Vì $|\psi| < 1$, các lũy thừa $\psi^n$ nhỏ đi rất nhanh: $|\psi^n| / \sqrt5 < \frac12$ với mọi $n \ge 1$. Vậy $F_n$ là số tự nhiên gần $\frac{\phi^n}{\sqrt5}$ nhất. @fig:rcs-binet cho thấy chúng gần nhau đến mức nào.

::: figure fig:rcs-binet {fig=s20-rcs-binet width=0.75}
Các số Fibonacci $F_n$ với $n = 1$ đến $10$, biểu diễn bằng các ô vuông trên trục, và các số $\frac{\phi^n}{\sqrt5}$, biểu diễn bằng các chấm, ở độ cao $\frac{\phi^n}{\sqrt5} - F_n$ phía trên hoặc phía dưới các ô vuông. Các khoảng cách này đổi dấu ở mỗi bước và nhỏ dần.
:::

::: example ex:rcs-f30 (Một số Fibonacci từ một lũy thừa)
Trên máy tính cầm tay, $\phi^{30} / \sqrt5 \approx 832\,040.0000002$. Số nguyên gần nhất là $F_{30} = 832\,040$. Quy tắc Fibonacci cho cùng số đó sau 28 phép cộng.
:::

Công thức Binet cũng cho ta biết vì sao các tỉ số ổn định gần $\phi$. @exr:rcs-gap chứng minh rằng $F_{n+1} - \phi F_n = \psi^n$. Chia cho $F_n$:
$$ \frac{F_{n+1}}{F_n} - \phi = \frac{\psi^n}{F_n}. $$
Các lũy thừa $\psi^n$ nhỏ dần và các số $F_n$ lớn dần, nên khoảng cách tới $\phi$ nhỏ dần. Dấu của $\psi^n$ đổi ở mỗi bước. Vậy các tỉ số lần lượt ở trên và ở dưới $\phi$, như trong @fig:rcs-ratios.

::: pitfall pit:rcs-rounding (Đừng làm tròn tỉ số vàng quá sớm)
Với $\phi \approx 1.618$, giá trị của $\phi^{30} / \sqrt5$ vào khoảng $831\,516$, và số tự nhiên gần nhất không phải là $F_{30}$. Việc làm tròn thay đổi $\phi$ khoảng $0.002\,\%$ độ lớn của nó. Lũy thừa $\phi^{30}$ nhân 30 thừa số $\phi$, nên sự thay đổi tăng lên khoảng $0.06\,\%$, tức là khoảng 500 ở đây. Để tìm $F_{30}$ bằng công thức, hãy dùng $\phi$ với ít nhất 8 chữ số sau dấu phẩy.
:::

::: check chk:rcs-golden
1. Tính $F_{13} / F_{12}$ với bốn chữ số thập phân. Nó lớn hơn hay nhỏ hơn $\phi$?
2. Chứng minh rằng $\phi^2 = \phi + 1$ bằng cách bình phương $\frac{1 + \sqrt5}{2}$.
3. Dùng $\phi^2 = \phi + 1$ để viết $\phi^3$ và $\phi^4$ dưới dạng $a\phi + b$.
4. Dùng công thức Binet với máy tính cầm tay để tính $F_{20}$.
:::
