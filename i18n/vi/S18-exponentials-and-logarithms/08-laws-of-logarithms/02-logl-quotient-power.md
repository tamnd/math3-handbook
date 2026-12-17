---
title: Thương và lũy thừa
source: content/S18-exponentials-and-logarithms/08-laws-of-logarithms/02-logl-quotient-power.md
source_hash: "5aba8922"
translator: agent
reviewed_by: ""
---

Một tích trở thành một tổng. Cũng vậy, một thương trở thành một hiệu, và một lũy thừa trở thành một tích. Mỗi quy tắc trong hai quy tắc này lại là một quy tắc tính lũy thừa đọc theo chiều ngược lại.

## Quy tắc thương

::: theorem thm:logl-quotient (Quy tắc thương)
Cho $b > 0$ với $b \ne 1$, và cho $x > 0$ và $y > 0$. Khi đó
$$ \log_b \frac{x}{y} = \log_b x - \log_b y. $$
:::

::: proof
Viết $x = \frac{x}{y} \cdot y$. Cả hai thừa số đều dương, nên quy tắc tích (@thm:logl-product) cho $\log_b x = \log_b \frac{x}{y} + \log_b y$. Trừ $\log_b y$ ở cả hai vế.
:::

Một chứng minh thứ hai đi theo cách của @sec:logl-product. Đặt $m = \log_b x$ và $n = \log_b y$. Khi đó $\frac{x}{y} = \frac{b^m}{b^n} = b^{m - n}$ theo @thm:rexp-laws, nên $\log_b \frac{x}{y} = m - n$.

::: example ex:logl-quotient (Một thương)
Tính $\log_2 96 - \log_2 3$ mà không dùng máy tính.

Theo quy tắc thương, $\log_2 96 - \log_2 3 = \log_2 \frac{96}{3} = \log_2 32 = 5$. Cả $\log_2 96$ lẫn $\log_2 3$ đều không phải là số tự nhiên, nhưng hiệu của chúng thì là số tự nhiên.
:::

## Quy tắc lũy thừa

Quy tắc thứ ba đưa một số mũ xuống đứng trước lôgarit.

::: theorem thm:logl-power (Quy tắc lũy thừa)
Cho $b > 0$ với $b \ne 1$, cho $x > 0$, và cho $r$ là một số thực. Khi đó
$$ \log_b \left(x^r\right) = r \log_b x. $$
:::

::: proof
Đặt $m = \log_b x$, nên $b^m = x$. Theo quy tắc lũy thừa của lũy thừa với số mũ thực (@thm:rexp-laws),
$$ x^r = \left(b^m\right)^r = b^{rm}. $$
Vậy $rm$ là số mũ cho ra $x^r$ từ cơ số $b$, và $\log_b \left(x^r\right) = rm = r \log_b x$.
:::

Với số tự nhiên $r = k$, quy tắc lũy thừa là quy tắc tích với $k$ thừa số bằng nhau: $\log_b x^k = \log_b x + \dots + \log_b x = k \log_b x$. Nhưng định lý đúng với mọi số thực $r$. Với $r = \frac12$ nó cho lôgarit của một căn bậc hai, và với $r = -1$ nó lại cho @prop:logl-reciprocal.

::: example ex:logl-root (Căn và lũy thừa)
Tính $\log_3 \sqrt{27}$ và $\log 0.001^5$.

Vì $\sqrt{27} = 27^{1/2}$, $\log_3 \sqrt{27} = \frac12 \log_3 27 = \frac{3}{2}$. Tiếp theo, $\log 0.001^5 = 5 \log 0.001 = 5 \cdot (-3) = -15$.
:::

@fig:logl-power cho thấy quy tắc lũy thừa với $r = 2$. Đồ thị của $y = \log_2 (x^2)$ với $x > 0$ là đồ thị của $y = \log_2 x$ giãn theo phương thẳng đứng với hệ số 2.

::: figure fig:logl-power {fig=s18-logl-power width=0.75}
Quy tắc lũy thừa trên đồ thị. Đường cong $y = \log_2 (x^2)$ và đường cong $y = 2 \log_2 x$ là một đường cong khi $x > 0$: tại mỗi $x$ độ cao của $\log_2 x$ được nhân đôi. Đường cong nét đứt là $y = \log_2 x$. Tại $x = 4$ các độ cao là 2 và 4.
:::

## Ba quy tắc cùng nhau

**Các quy tắc lôgarit** là ba quy tắc của chương này, đặt cạnh các quy tắc tính lũy thừa dùng để chứng minh chúng. Trong bảng, $b > 0$ với $b \ne 1$, các số $x$ và $y$ dương, và $r$ là số thực.

| quy tắc lôgarit | quy tắc tính lũy thừa đứng sau nó |
|---|---|
| $\log_b (xy) = \log_b x + \log_b y$ | $b^m b^n = b^{m+n}$ |
| $\log_b \frac{x}{y} = \log_b x - \log_b y$ | $\frac{b^m}{b^n} = b^{m-n}$ |
| $\log_b \left(x^r\right) = r \log_b x$ | $\left(b^m\right)^r = b^{mr}$ |

Với ba quy tắc, ta có thể mở lôgarit của một biểu thức dài thành một tổng các số hạng đơn giản. Đây là việc “khai triển” một lôgarit.

::: example ex:logl-expand (Khai triển một lôgarit)
Khai triển $\log_2 \dfrac{8x^3}{\sqrt{y}}$ với $x > 0$ và $y > 0$.

Trước hết là thương, rồi đến tích, rồi đến các lũy thừa:
$$ \log_2 \frac{8x^3}{\sqrt{y}} = \log_2 \left(8x^3\right) - \log_2 y^{1/2} = \log_2 8 + \log_2 x^3 - \frac12 \log_2 y = 3 + 3\log_2 x - \frac12 \log_2 y. $$
:::

Theo chiều ngược lại, ta gộp một tổng các lôgarit thành một lôgarit. Các quy tắc là những đẳng thức, nên ta có thể đọc chúng từ phải sang trái. Trước hết dùng quy tắc lũy thừa để đưa mỗi số đứng trước một lôgarit lên số mũ. Rồi gộp lại bằng quy tắc tích và quy tắc thương.

::: example ex:logl-combine (Gộp các lôgarit)
Viết $2\log 5 + \log 12 - \log 3$ thành một lôgarit, và tính nó.

Theo quy tắc lũy thừa, $2 \log 5 = \log 25$. Khi đó
$$ \log 25 + \log 12 - \log 3 = \log \frac{25 \cdot 12}{3} = \log 100 = 2. $$
:::

## Những lũy thừa lớn

Quy tắc lũy thừa trả lời những câu hỏi về các số quá lớn đối với một máy tính bỏ túi.

::: example ex:logl-digits (Bao nhiêu chữ số?)
$2^{100}$ có bao nhiêu chữ số? Nó bắt đầu bằng chữ số nào?

Theo quy tắc lũy thừa, $\log 2^{100} = 100 \log 2 \approx 30.103$. Vậy $2^{100} = 10^{30.103} = 10^{0.103} \cdot 10^{30}$. Vì $10^{0.103} \approx 1.27$, số đó vào khoảng $1.27 \cdot 10^{30}$. Nó có 31 chữ số, và chữ số đầu tiên của nó là 1.
:::

Trong Chương 1 bàn cờ chứa $2^{64} - 1$ hạt gạo. Cùng cách đó cho $\log 2^{64} = 64 \log 2 \approx 19.27$, nên $2^{64} \approx 1.8 \cdot 10^{19}$, một số có 20 chữ số.

Tổng quát, một số tự nhiên $N \ge 1$ có $k$ chữ số khi $10^{k-1} \le N < 10^k$, tức là khi $k - 1 \le \log N < k$. Số chữ số bằng phần nguyên của $\log N$, cộng thêm 1. Với các lũy thừa $N = 2^n$, phần nguyên này đi theo đường thẳng $y = n \log 2$, như @fig:logl-digits cho thấy.

::: figure fig:logl-digits {fig=s18-logl-digits width=0.75}
Số chữ số của $2^n$ với $n = 1, \dots, 40$ (các chấm). Các chấm leo lên một cái cầu thang, mỗi bậc ứng với 3 hoặc 4 giá trị của $n$, và chúng nằm giữa các đường thẳng $y = n \log 2$ và $y = n \log 2 + 1$.
:::

::: check chk:logl-quotient-power
1. Tính $\log_6 72 - \log_6 2$.
2. Tính $\log_2 \sqrt[3]{16}$ và $\log 10^{-4.5}$.
3. Khai triển $\ln \dfrac{x^2 y}{e^3}$ với $x > 0$ và $y > 0$.
4. Viết $3 \log_2 6 - \log_2 27$ thành một lôgarit, và tính nó.
5. $3^{50}$ có bao nhiêu chữ số? Dùng $\log 3 \approx 0.4771$.
:::
