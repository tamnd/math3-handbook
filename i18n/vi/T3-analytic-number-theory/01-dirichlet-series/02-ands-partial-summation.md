---
title: "Phép lấy tổng từng phần"
source: content/T3-analytic-number-theory/01-dirichlet-series/02-ands-partial-summation.md
source_hash: "d17f9f83"
translator: agent
reviewed_by: ""
---

Bạn biết các tổng $A(x) = \sum_{n \le x} a_n$ của một dãy, và bạn muốn tìm các tổng của $a_n f(n)$ với một hàm trơn $f$. Chẳng hạn, $a_n = 1$ và $f(t) = \frac1t$ cho một tổng điều hòa. Phép tích phân từng phần làm việc này cho các tích phân. @fig:ands-partial-summation cho thấy điều tương tự với các tổng.

::: figure fig:ands-partial-summation {fig=t3-ands-partial-summation width=1}
Tổng $\sum_{n \le 6} \tau(n) f(n)$ với $f(t) = 4/(t + 1)$, xem như một diện tích. (a) Các cột có chiều rộng $\tau(n)$ và chiều cao $f(n)$ đứng cạnh nhau. (b) Cũng diện tích đó, chia thành các dải nằm ngang. Giữa hai độ cao $f(6)$ và $f(1)$, dải ở độ cao $f(t)$ có độ dài $A(t)$, và dưới $f(6)$ độ dài là $A(6)$ (màu nhạt).
:::

Trong (b), hình chữ nhật màu nhạt có diện tích $A(6) f(6)$. Phần còn lại có diện tích $\int A(t)\, \lvert f'(t) \rvert\, dt$, vì một bước nhỏ từ $t$ tới $t + dt$ làm độ cao giảm đi $\lvert f'(t) \rvert\, dt$.

::: theorem thm:ands-partial-summation (Phép lấy tổng từng phần)
Cho $m \ge 1$ là một số nguyên, cho $a_m, a_{m+1}, \dots$ là các số phức, và đặt $A(t) = \sum_{m \le n \le t} a_n$. Cho $x \ge m$ là một số thực, và cho $f \colon [m, x] \to \mathbb{C}$ có đạo hàm liên tục. Khi đó
$$ \sum_{m \le n \le x} a_n f(n) = A(x) f(x) - \int_m^x A(t) f'(t)\, dt . $$ {#eq:ands-partial-summation}
:::

::: proof
Với $m \le n \le x$ ta có $f(n) = f(x) - \int_n^x f'(t)\, dt$. Nhân với $a_n$ rồi cộng theo $n$. Các số hạng có $f(x)$ cho $A(x) f(x)$. Trong các tích phân, số hạng $n$ đóng góp $a_n f'(t)$ vào hàm dưới dấu tích phân đúng tại các điểm $t \ge n$. Vậy tổng của chúng là một tích phân trên $[m, x]$ với hàm dưới dấu tích phân $f'(t) \sum_{m \le n \le t} a_n = A(t) f'(t)$.
:::

Đây là **phép lấy tổng từng phần**. Bạn đã gặp nó trong @prop:bv-abel-summation với các số thực. Ta cần $a_n$ và $f$ phức, như với $f(t) = t^{-s}$.

## Các ước lượng và ký hiệu của chúng

Cho $g(x) > 0$. Ta viết $f(x) = O(g(x))$ với $x \ge x_0$ nếu có một hằng số $C$ sao cho $\lvert f(x) \rvert \le C g(x)$ với mọi $x \ge x_0$. Một đẳng thức như $H(x) = \log x + \gamma + O(\frac1x)$ nói rằng hiệu của $H(x)$ và $\log x + \gamma$ là $O(\frac1x)$. Ta viết $f(x) = o(g(x))$ nếu $f(x)/g(x) \to 0$, và $f(x) \sim g(x)$ nếu $f(x)/g(x) \to 1$, khi $x \to \infty$. Nếu hằng số phụ thuộc vào một chữ, ta viết chữ đó làm chỉ số. Chẳng hạn, $\log x = O_\varepsilon(x^\varepsilon)$ với $x \ge 1$ và mỗi $\varepsilon > 0$, với hằng số $\frac{1}{e\varepsilon}$.

Ba quy tắc được dùng nhiều lần. Mỗi quy tắc suy ra từ định nghĩa.

- Nếu $f(t) = O(g(t))$ với $t \ge x_0$, thì $\int_{x_0}^x f(t)\, dt = O\big( \int_{x_0}^x g(t)\, dt \big)$. Điều tương tự đúng với một tổng.
- Nếu $f(t) = O(g(t))$ với $t \ge x_0$ và $\int_{x_0}^\infty g(t)\, dt$ hội tụ, thì $\int_{x_0}^x f(t)\, dt = c + O\big( \int_x^\infty g(t)\, dt \big)$ với hằng số $c = \int_{x_0}^\infty f(t)\, dt$. Các hằng số như $\gamma$ xuất hiện theo cách này.
- Nếu $f(x) = O(g(x))$ và $g$ bị chặn, thì $e^{f(x)} = 1 + O(g(x))$.

::: pitfall pit:ands-exponential
Bạn không thể lấy hàm mũ của một sai số không tiến tới 0. Từ $\log F(x) = G(x) + O(1)$ bạn chỉ suy ra được rằng $F(x)/e^{G(x)}$ nằm giữa hai hằng số dương. Bạn cũng không thể lấy đạo hàm một ước lượng.
:::

## Hai tổng sẽ trở lại

Bảng sau so sánh tổng điều hòa $H(x) = \sum_{n \le x} \frac1n$ với $\log x + \gamma$, và lôgarit của một giai thừa với $x \log x - x$.

| $x$ | $H(x)$ | $\log x + \gamma$ | $\log x!$ | $x \log x - x$ |
| --- | --- | --- | --- | --- |
| $10$ | 2.92897 | 2.87980 | 15.10 | 13.03 |
| $10^2$ | 5.18738 | 5.18239 | 363.74 | 360.52 |
| $10^3$ | 7.48547 | 7.48497 | 5 912.13 | 5 907.76 |

Sai số thứ nhất vào khoảng $\frac{1}{2x}$. Sai số thứ hai tăng khoảng $\frac12 \log 10$ từ dòng này sang dòng kế tiếp.

::: proposition prop:ands-basic-sums (Hai tổng cơ bản)
Với $x \ge 1$ thực
$$ \sum_{n \le x} \frac1n = \log x + \gamma + O\Big( \frac1x \Big) , $$ {#eq:ands-harmonic}
và với $x \ge 2$
$$ \log \lfloor x \rfloor ! = \sum_{n \le x} \log n = x \log x - x + O(\log x) . $$ {#eq:ands-log-factorial}
Trong công thức thứ nhất, sai số có giá trị tuyệt đối không vượt quá $\frac1x$.
:::

::: proof
Lấy $a_n = 1$, nên $A(t) = \lfloor t \rfloor = t - \{t\}$ với phần lẻ $0 \le \{t\} < 1$. Với $f(t) = \frac1t$ ta được
$$ \sum_{n \le x} \frac1n = \frac{\lfloor x \rfloor}{x} + \int_1^x \frac{\lfloor t \rfloor}{t^2}\, dt = 1 - \frac{\{x\}}{x} + \log x - \int_1^x \frac{\{t\}}{t^2}\, dt . $$
Theo @ex:bv-harmonic, $\gamma = 1 - \int_1^\infty \frac{\{t\}}{t^2}\, dt$. Vậy hiệu của tổng và $\log x + \gamma$ là $\int_x^\infty \frac{\{t\}}{t^2}\, dt - \frac{\{x\}}{x}$. Cả hai số hạng nằm giữa 0 và $\frac1x$, nên hiệu của chúng có giá trị tuyệt đối không vượt quá $\frac1x$.

Với $f(t) = \log t$ ta được
$$ \sum_{n \le x} \log n = (x - \{x\}) \log x - \int_1^x \frac{t - \{t\}}{t}\, dt = x \log x - x + 1 - \{x\} \log x + \int_1^x \frac{\{t\}}{t}\, dt . $$
Tổng của ba số hạng cuối nằm giữa $1 - \log x$ và $1 + \log x$.
:::

::: example ex:ands-theta-pi (Từ π tới θ)
Đặt $a_n = 1$ khi $n$ là số nguyên tố và $a_n = 0$ trong các trường hợp khác. Khi đó $A(t) = \pi(t)$. Với $f(t) = \log t$ và $m = 2$ ta được $\theta(x) = \sum_{p \le x} \log p = \pi(x) \log x - \int_2^x \frac{\pi(t)}{t}\, dt$.

Theo @thm:cheb-bounds, $\pi(t) \le \frac{4t}{\log t}$ với $t \ge 2$. (T1 có điều này cho các số nguyên, và từ đó suy ra cho $t$ thực.) Vậy tích phân không vượt quá $\int_2^x \frac{4\, dt}{\log t}$. Cắt nó tại $\sqrt x$. Phần thứ nhất không vượt quá $\frac{4 \sqrt x}{\log 2}$, và phần thứ hai không vượt quá $\frac{4x}{\log \sqrt x}$. Vậy $\theta(x) = \pi(x) \log x + O\big( \frac{x}{\log x} \big)$ với $x \ge 2$. Với $x = 10^6$, hai đại lượng là $\pi(x) \log x = 1\,084\,490$ và $\theta(x) = 998\,484$, và nếu bỏ tích phân thì sai số gần 9 phần trăm.
:::

::: check chk:ands-partial-summation
1. Kiểm tra @eq:ands-partial-summation bằng tay với $a_n = 1$, $f(t) = t^2$, $m = 1$ và $x = 3$.
2. Có phải $x^2 + 5x = O(x^2)$ với $x \ge 1$ không? Nó có phải là $x^2 + O(1)$ không? Có phải $x^2 + 5x \sim x^2$ không?
3. Tìm $\sum_{n \le x} \frac{\log n}{n}$ với sai số $O\big( \frac{\log x}{x} \big)$, trong đó có một hằng số mà bạn không cần tính.
:::
