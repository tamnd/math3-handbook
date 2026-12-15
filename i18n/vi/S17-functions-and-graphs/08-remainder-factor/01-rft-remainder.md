---
title: "Định lí Bézout"
source: content/S17-functions-and-graphs/08-remainder-factor/01-rft-remainder.md
source_hash: "6cd1d24b"
translator: agent
reviewed_by: ""
---

Ở cuối Chương 7 ta đã thấy một mối liên hệ giữa hai phép tính. Chia $p(x) = 2x^3 - 5x^2 + x - 4$ cho $x - 3$ bằng sơ đồ Horner cho hàng dưới cùng $2, 1, 4, 8$, và số cuối cùng 8 là dư (@thm:pdiv-synthetic). Sơ đồ Horner của S15, Chương 3 tính giá trị $p(3)$ với đúng những bước đó, và nó cũng kết thúc bằng 8 (@ex:poly-value). Vậy dư của $p$ khi chia cho $x - 3$ là giá trị $p(3)$. Trong mục này ta chứng minh rằng điều này đúng với mọi đa thức và mọi số, bằng một chứng minh dài hai dòng.

## Định lí

Theo định lí về phép chia (@thm:pdiv-division), một đa thức $p$ và số chia $x - a$ cho một thương $q$ và một dư $r$ với
$$ p(x) = (x - a)\,q(x) + r. $$
Dư bằng 0 hoặc có bậc nhỏ hơn 1, nên nó là một số. Bây giờ hãy thay $x = a$ vào đẳng thức này.

::: theorem thm:rft-remainder (Định lí Bézout)
Cho $p$ là một đa thức và $a$ là một số. Khi đó dư của phép chia $p$ cho $x - a$ là giá trị $p(a)$. Nói cách khác, có một đa thức $q$ sao cho
$$ p(x) = (x - a)\,q(x) + p(a). $$
Mệnh đề này là **định lí Bézout**.
:::

::: proof
Theo @thm:pdiv-division, có một đa thức $q$ và một dư $r$ sao cho $p(x) = (x - a)\,q(x) + r$, trong đó $r = 0$ hoặc bậc của $r$ nhỏ hơn 1. Vậy $r$ là một số. Hai đa thức bằng nhau thì có cùng giá trị tại mỗi số, nên ta có thể thay $x = a$ vào cả hai vế:
$$ p(a) = (a - a)\,q(a) + r = 0 \cdot q(a) + r = r. $$
Vậy dư $r$ là $p(a)$.
:::

Chứng minh này không cho ta biết thương $q$. Để có thương, ta vẫn cần làm phép chia. Nhưng để có dư, ta chỉ cần một giá trị, và một giá trị thường dễ tìm hơn một phép chia.

@fig:rft-shift minh họa định lí với $p(x) = x^3 - 4x^2 + x + 6$ và $a = 4$. Dư là $p(4) = 10$, và $p(x) - 10 = (x - 4)\left(x^2 + 1\right)$. Vậy nếu ta dịch đồ thị của $p$ xuống dưới 10 đơn vị, thì đồ thị mới cắt trục $x$ tại 4.

::: figure fig:rft-shift {fig=s17-rft-shift width=0.8}
Đồ thị của $p(x) = x^3 - 4x^2 + x + 6$ và đồ thị của $p(x) - 10 = (x - 4)\left(x^2 + 1\right)$. Mỗi điểm của đồ thị phía trên nằm cao hơn điểm tương ứng của đồ thị phía dưới 10 đơn vị. Đồ thị phía dưới cắt trục $x$ tại 4, và 10 là dư $p(4)$.
:::

::: example ex:rft-remainder-examples
(a) Dư của $x^{100} - 2x^{51} + 3$ khi chia cho $x - 1$ là giá trị tại 1: $1 - 2 + 3 = 2$. Phép chia sẽ cần 100 bước.

(b) Dư của cùng đa thức đó khi chia cho $x + 1$ là giá trị tại $-1$, vì $x + 1 = x - (-1)$. Ở đây $(-1)^{100} = 1$ và $(-1)^{51} = -1$, nên dư là $1 - 2(-1) + 3 = 6$.

(c) Dư của $2x^3 - 5x^2 + x - 4$ khi chia cho $x - 3$ là $p(3) = 54 - 45 + 3 - 4 = 8$, như trong sơ đồ Horner.

(d) Dư của $x^3 - 4x^2 + x + 6$ khi chia cho $x$ là $p(0) = 6$, hạng tử tự do. Tổng quát, dư của một đa thức khi chia cho $x$ là hạng tử tự do của nó.
:::

## Chia cho $ax - b$

Với số chia $ax - b$ trong đó $a \ne 0$, ta dùng @prop:pdiv-linear-divisor của Chương 7. Dư khi chia cho $ax - b$ là cùng một số với dư khi chia cho $x - \frac{b}{a}$.

::: corollary cor:rft-linear (Dư khi chia cho một đa thức bậc nhất)
Cho $a \ne 0$. Dư của phép chia một đa thức $p$ cho $ax - b$ là $p\left(\frac{b}{a}\right)$.
:::

::: proof
Theo @prop:pdiv-linear-divisor, dư khi chia cho $ax - b$ là dư khi chia cho $x - \frac{b}{a}$. Theo @thm:rft-remainder, dư này là $p\left(\frac{b}{a}\right)$.
:::

Số $\frac{b}{a}$ là nghiệm của số chia $ax - b$. Vậy trong mọi trường hợp, dư khi chia cho một đa thức bậc nhất là giá trị của $p$ tại nghiệm của số chia.

::: example ex:rft-linear
Tìm dư của $p(x) = 4x^3 - 2x^2 + 6x - 1$ khi chia cho $2x - 1$. Nghiệm của $2x - 1$ là $\frac{1}{2}$, nên dư là
$$ p\left(\tfrac{1}{2}\right) = 4 \cdot \tfrac{1}{8} - 2 \cdot \tfrac{1}{4} + 6 \cdot \tfrac{1}{2} - 1 = \tfrac{1}{2} - \tfrac{1}{2} + 3 - 1 = 2. $$
:::

## Hệ số chưa biết

Định lí cũng dùng được theo chiều ngược lại. Nếu ta biết một dư, thì ta biết một giá trị của $p$, và điều này cho một phương trình để tìm một hệ số chưa biết.

::: example ex:rft-find-k
Với số $k$ nào thì $x^3 + kx + 4$ chia cho $x - 2$ có dư 10? Theo @thm:rft-remainder, dư là giá trị tại 2:
$$ 2^3 + 2k + 4 = 12 + 2k. $$
Vậy $12 + 2k = 10$, và $k = -1$. Kiểm tra: chia $x^3 + 0x^2 - x + 4$ cho $x - 2$ bằng sơ đồ Horner cho hàng dưới cùng $1, 2, 3, 10$.
:::

## Số chia có bậc cao hơn

Định lí Bézout nói về một số chia bậc 1. Với một số chia bậc 2, nói chung dư không phải là một số, và nó không phải là một giá trị của $p$.

::: example ex:rft-not-number
Đây là một phản ví dụ. Dư của $x^3$ khi chia cho $x^2 - 1$ không phải là một số. Phép chia dài cho
$$ x^3 = x\left(x^2 - 1\right) + x, $$
và dư là $x$, có bậc 1. Các nghiệm của $x^2 - 1$ là 1 và $-1$, và các giá trị $p(1) = 1$ và $p(-1) = -1$ là hai số khác nhau. Vậy câu “dư là giá trị tại nghiệm” không có nghĩa ở đây.
:::

Các giá trị tại các nghiệm vẫn cho ta biết nhiều điều. Giả sử ta biết $p(1) = 3$ và $p(2) = 5$ với một đa thức $p$, và ta muốn tìm dư của nó khi chia cho $(x - 1)(x - 2)$. Số chia có bậc 2, nên dư là $cx + d$ với các số $c$ và $d$ nào đó:
$$ p(x) = (x - 1)(x - 2)\,q(x) + cx + d. $$
Tại $x = 1$ và $x = 2$, tích đầu tiên bằng 0. Vậy $c + d = p(1) = 3$ và $2c + d = p(2) = 5$. Lấy phương trình thứ hai trừ phương trình thứ nhất: $c = 2$, và khi đó $d = 1$. Dư là $2x + 1$.

::: example ex:rft-two-remainders
Với $p(x) = x^3 - 3x^2 + 4x + 1$ ta có $p(1) = 1 - 3 + 4 + 1 = 3$ và $p(2) = 8 - 12 + 8 + 1 = 5$. Theo phép tính ở trên, dư của nó khi chia cho $(x - 1)(x - 2) = x^2 - 3x + 2$ là $2x + 1$. Phép chia dài cho cùng kết quả:
$$ x^3 - 3x^2 + 4x + 1 = x\left(x^2 - 3x + 2\right) + 2x + 1. $$
Trong @fig:rft-two-remainders, đường thẳng $y = 2x + 1$ đi qua các điểm $(1, 3)$ và $(2, 5)$ của đồ thị của $p$.
:::

::: figure fig:rft-two-remainders {fig=s17-rft-two-remainders width=0.8}
Đồ thị của $p(x) = x^3 - 3x^2 + 4x + 1$ và đường thẳng $y = 2x + 1$, dư của $p$ khi chia cho $(x - 1)(x - 2)$. Đường thẳng đi qua các điểm của đồ thị ứng với 1 và 2.
:::

Vậy với một số chia $(x - a)(x - b)$ trong đó $a \ne b$, dư là đường thẳng đi qua các điểm $(a, p(a))$ và $(b, p(b))$. Mục 5 mở rộng ý tưởng này cho nhiều điểm hơn.

::: pitfall pit:rft-sign
Số chia $x + 2$ là $x - (-2)$, nên dư của $p$ khi chia cho $x + 2$ là $p(-2)$, không phải $p(2)$. Tương tự, dư khi chia cho $3x + 1$ là $p\left(-\frac{1}{3}\right)$. Trước khi thay số, hãy giải phương trình “số chia $= 0$” và dùng nghiệm của nó.
:::

::: check chk:rft-remainder
1. Tìm dư của $x^4 - 3x^2 + 5$ khi chia cho $x - 2$ và khi chia cho $x + 2$.
2. Tìm dư của $x^{20} + x^{10} + 1$ khi chia cho $x + 1$.
3. Tìm dư của $3x^2 - x + 2$ khi chia cho $3x - 2$.
4. Đa thức $x^2 + kx - 3$ chia cho $x - 2$ có dư 7. Tìm $k$.
:::
