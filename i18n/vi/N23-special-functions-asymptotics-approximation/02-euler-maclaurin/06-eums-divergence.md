---
title: "Khi nào thì dừng"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/06-eums-divergence.md
source_hash: "84897f02"
translator: agent
reviewed_by: ""
---

## Chuỗi phân kỳ

Nếu số các số hạng là một số $m$ cố định thì sai số của công thức Stirling tiến tới 0 khi $z \to \infty$. Điều gì xảy ra với một $z$ cố định khi số các số hạng tăng?

::: proposition prop:eums-divergence (Sự phân kỳ và số hạng nhỏ nhất) {lean="none: Mathlib không có kết quả tiệm cận nào cho các số Bernoulli"}
1. Khi $j \to \infty$, ta có $|B_{2j}| \Big/ \dfrac{2 (2j)!}{(2\pi)^{2j}} \to 1$. Chuỗi Stirling $\sum_{j \ge 1} \frac{B_{2j}}{2j (2j - 1) z^{2j-1}}$ phân kỳ với mỗi $z \ne 0$, và các số hạng của nó không bị chặn.
2. Với $x > 0$, gọi $A(x) = \min_{j \ge 1} \frac{|B_{2j}|}{2j(2j - 1) x^{2j-1}}$ là giá trị tuyệt đối nhỏ nhất của một số hạng. Khi đó
$$ A(x) \Big/ \frac{e^{-2\pi x}}{\pi \sqrt x} \to 1 \qquad (x \to \infty) . $$ {#eq:eums-least-term}
:::

::: proof
*Phần 1.* Theo @eq:eums-bernoulli-size, thương này là $\zeta(2j)$, và $\zeta(2j) \to 1$. Vậy giá trị tuyệt đối của số hạng thứ $j$ là, với $r = |z|$ và $u = 2j - 1$,
$$ \frac{2 (2j)! \, \zeta(2j)}{(2\pi)^{2j} \, 2j (2j - 1) \, r^{2j-1}} = \frac{\zeta(2j)}{\pi} \, b_u , \qquad b_u = \frac{(u - 1)!}{y^u} , \quad y = 2\pi r . $$ {#eq:eums-term-size}
Thương $b_{u+1} / b_u = u/y$ tiến tới vô cùng, nên $b_u \to \infty$.

*Phần 2.* Kế hoạch là tìm giá trị nhỏ nhất của $b_u$ trên mọi số nguyên $u \ge 1$, rồi chuyển sang các $u$ lẻ và xét thừa số $\zeta(2j)$. Lấy $r = x$.

*Giá trị nhỏ nhất của $b_u$.* Từ $b_{u+1} = \frac uy b_u$, ta thấy $b_u$ giảm chừng nào $u < y$ và không giảm từ đó trở đi. Vậy giá trị nhỏ nhất đạt tại $v = \lceil y \rceil$. Viết $v = y + s$ với $0 \le s < 1$. Theo @thm:eums-stirling với $m = 1$, ta có $(v - 1)! = \Gamma(v) = \sqrt{2\pi / v} \, v^v e^{-v} (1 + O(\frac1v))$, nên
$$ b_v = \sqrt{\frac{2\pi}{v}} \Big( 1 + \frac sy \Big)^{y+s} e^{-y-s} \Big( 1 + O \Big( \frac1y \Big) \Big) . $$
Ở đây $(1 + \frac sy)^{y+s} = e^{s + O(1/y)}$, đều với $0 \le s < 1$. Do đó $b_v = \sqrt{2\pi / y} \, e^{-y} (1 + O(\frac1y))$, và với $y = 2\pi x$, biểu thức này là $\frac{1}{\sqrt x} e^{-2\pi x} (1 + O(\frac1x))$.

*Chỉ số $u$ lẻ và thừa số.* Một trong hai số $v$ và $v + 1$ là số lẻ. Ta gọi số lẻ đó là $u_0 = 2j_0 - 1$. Theo công thức của thương, $b_{u_0} \le \frac{v}{y} b_v \le (1 + \frac1y) b_v$. Vì $\zeta(2j) \ge 1$ với mọi $j$,
$$ \frac{b_v}{\pi} \le A(x) \le \frac{\zeta(2j_0)}{\pi} \, b_{u_0} \le \frac{\zeta(2j_0)}{\pi} \Big( 1 + \frac1y \Big) b_v . $$
Khi $x \to \infty$ thì $j_0 \to \infty$ và $\zeta(2j_0) \to 1$. Cả hai đầu của dãy bất đẳng thức, khi chia cho $\frac{e^{-2\pi x}}{\pi \sqrt x}$, đều tiến tới 1.
:::

Chứng minh còn cho thấy số hạng nhỏ nhất nằm ở đâu: $2j - 1$ xấp xỉ bằng $2\pi x$, nên $j$ xấp xỉ bằng $\pi x$. Cho đến vị trí này các số hạng giảm, và sau đó chúng tăng không bị chặn. @fig:eums-terms cho thấy các số hạng với ba giá trị của $x$.

::: figure fig:eums-terms {fig=n23-eums-terms width=0.85}
Giá trị tuyệt đối của các số hạng $\frac{B_{2j}}{2j(2j-1) x^{2j-1}}$ của chuỗi Stirling với $x = 1$, $x = 3$ và $x = 10$, trên thang lôgarit. Các số hạng nhỏ nhất ở $j = 4$, $j = 10$ và $j = 32$. Độ lớn của chúng là $6.0 \cdot 10^{-4}$, $1.2 \cdot 10^{-9}$ và $5.2 \cdot 10^{-29}$.
:::

## Chỗ dừng tốt nhất

Với $x > 0$, sai số sau $n$ số hạng nằm giữa 0 và số hạng thứ $n + 1$ (@thm:eums-stirling). Vậy một quy tắc an toàn là: cộng các số hạng chừng nào chúng còn giảm, và dừng ngay trước số hạng nhỏ nhất. Khi đó sai số có giá trị tuyệt đối không vượt quá độ lớn của số hạng nhỏ nhất, và độ lớn này xấp xỉ bằng $e^{-2\pi x}/(\pi \sqrt x)$. Thêm nhiều số hạng hơn thì cận xấu đi, và chẳng bao lâu kết quả cũng xấu đi.

::: example ex:eums-best-stop (Chuỗi Stirling tại 1, 3 và 10)
Ta tính $\ln \Gamma(x)$ bằng $n$ số hạng của chuỗi với từng $n$, dùng 50 chữ số, và tìm $n$ cho sai số nhỏ nhất. Sai số vẫn là giá trị đúng trừ đi giá trị xấp xỉ.

| $x$ | $n$ tốt nhất | Sai số | Số hạng nhỏ nhất | Độ lớn của nó | $e^{-2\pi x}/(\pi \sqrt x)$ |
| --- | --- | --- | --- | --- | --- |
| 1 | 3 | $-2.88 \cdot 10^{-4}$ | $j = 4$ | $5.952 \cdot 10^{-4}$ | $5.944 \cdot 10^{-4}$ |
| 3 | 10 | $5.89 \cdot 10^{-10}$ | $j = 10$ | $1.198 \cdot 10^{-9}$ | $1.197 \cdot 10^{-9}$ |
| 10 | 32 | $2.58 \cdot 10^{-29}$ | $j = 32$ | $5.193 \cdot 10^{-29}$ | $5.192 \cdot 10^{-29}$ |

Tại $x = 1$, giá trị đúng là $\ln \Gamma(1) = 0$. Các sai số với $1, 2, 3, 4, 5$ và 6 số hạng là $-2.3 \cdot 10^{-3}$, $5.1 \cdot 10^{-4}$, $-2.9 \cdot 10^{-4}$, $3.1 \cdot 10^{-4}$, $-5.3 \cdot 10^{-4}$ và $1.4 \cdot 10^{-3}$. Không có cách chọn $n$ nào cho bốn chữ số thập phân đúng của $\ln \Gamma(1)$. Tại $x = 10$, sai số với 31 số hạng là $-2.61 \cdot 10^{-29}$. Vậy dừng ngay trước số hạng nhỏ nhất cũng cho kết quả tốt gần bằng như thế.
:::

Trong mỗi hàng, sai số tốt nhất xấp xỉ bằng một nửa số hạng nhỏ nhất. Lý do là ở gần số hạng nhỏ nhất, các số hạng liên tiếp có độ lớn gần như nhau và trái dấu. Khi đó giá trị đúng gần như ở chính giữa hai tổng riêng liên tiếp.

Nếu số hạng nhỏ nhất không đủ nhỏ thì thêm số hạng cũng không giúp được gì, nhưng một đối số lớn hơn thì có. Từ $\Gamma(z + 1) = z \Gamma(z)$, trước hết với $z > 0$ rồi trên mặt phẳng có vết cắt theo @thm:cif-identity,
$$ \operatorname{Log} \Gamma(z) = \operatorname{Log} \Gamma(z + n) - \sum_{k=0}^{n-1} \operatorname{Log}(z + k) . $$ {#eq:eums-shift}
Với $z = 1$ và $n = 9$, ta dùng chuỗi tại $10$, và thu được $\ln \Gamma(1)$ với sai số $3 \cdot 10^{-29}$. Một phép dịch chuyển tốn $n$ lôgarit, và nó nhân số hạng nhỏ nhất với khoảng $e^{-2\pi n}$, tức là gần ba chữ số thập phân cho mỗi đơn vị dịch. Mọi chương trình tốt tính $\Gamma$ bằng chuỗi Stirling đều làm theo cách này.

Các chuỗi khác của chương này có dáng điệu giống như vậy. Với các số hạng hiệu chỉnh $B_{2j}/N^{2j+1}$ của @ex:eums-basel, độ lớn vào khoảng $2 (2j)! / ((2\pi)^{2j} N^{2j+1})$, và số hạng nhỏ nhất ở gần $j = \pi N$. Bảng của @ex:eums-basel dừng từ rất lâu trước đó.

::: check chk:eums-divergence
1. Chuỗi Stirling có thể cho khoảng bao nhiêu chữ số thập phân của $\ln \Gamma(5)$ mà không cần phép dịch chuyển?
2. Tính thương của các số hạng với $j = 3$ và $j = 4$ tại $x = 1$ từ @eq:eums-stirling-series. Thương đó cho biết gì về vị trí của số hạng nhỏ nhất?
3. Sự phân kỳ của chuỗi có mâu thuẫn với @thm:eums-stirling không?
:::
