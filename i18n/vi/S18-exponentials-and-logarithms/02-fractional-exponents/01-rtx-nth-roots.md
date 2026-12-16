---
title: "Căn ở mọi bậc"
source: content/S18-exponentials-and-logarithms/02-fractional-exponents/01-rtx-nth-roots.md
source_hash: "05afabd1"
translator: agent
reviewed_by: ""
---

Trong S12, Chương 7, bạn đã gặp [[cube-root|căn bậc ba]]. Mọi số thực $a$ có đúng một căn bậc ba $\sqrt[3]{a}$ (@thm:sqr-one-cube-root), kể cả khi $a$ âm: $\sqrt[3]{-8} = -2$. Căn bậc hai làm ngược lại phép bình phương, và căn bậc ba làm ngược lại phép lập phương. Lũy thừa bậc bốn, lũy thừa bậc năm và mọi lũy thừa bậc cao hơn cũng có căn của chúng. Số nào có lũy thừa bậc bốn bằng 81? Cả 3 và $-3$ đều như vậy. Số nào có lũy thừa bậc năm bằng $-32$? Chỉ có $-2$. Các lũy thừa bậc chẵn giống như bình phương, và các lũy thừa bậc lẻ giống như lập phương. @fig:rtx-even-odd cho thấy vì sao.

::: figure fig:rtx-even-odd {fig=s18-rtx-even-odd width=1}
(a) Các lũy thừa bậc chẵn $y = x^2$ và $y = x^4$. Chúng đối xứng qua trục $y$, và một đường thẳng $y = c$ với $c > 0$ cắt mỗi đồ thị tại hai điểm. (b) Các lũy thừa bậc lẻ $y = x^3$ và $y = x^5$. Chúng đi lên từ trái sang phải, và mọi đường thẳng nằm ngang cắt mỗi đồ thị tại một điểm.
:::

## Lũy thừa giữ nguyên thứ tự

::: proposition prop:rtx-power-order (Lũy thừa giữ nguyên thứ tự)
Cho $n \ge 1$ là một số tự nhiên.

1. Nếu $0 \le a < b$, thì $a^n < b^n$.
2. Nếu $n$ lẻ và $a < b$, thì $a^n < b^n$ với mọi số thực $a$ và $b$.
3. Nếu $n$ chẵn, thì $(-a)^n = a^n$ với mọi số thực $a$.
:::

::: proof
1. Với $n = 1$ thì không có gì phải chứng minh. Giả sử $a^k < b^k$ với một số $k$ nào đó. Nhân bất đẳng thức này với $a \ge 0$, và nhân $a < b$ với $b^k > 0$. Ta được $a^{k+1} \le a b^k < b^{k+1}$. Vậy mệnh đề truyền từ $k$ sang $k + 1$, nên nó đúng với mọi $n$.
2. Nếu $0 \le a < b$, hãy dùng phần 1. Nếu $a < b \le 0$, thì $0 \le -b < -a$, nên $(-b)^n < (-a)^n$ theo phần 1. Với $n$ lẻ, điều này nói rằng $-b^n < -a^n$, nên $a^n < b^n$. Nếu $a < 0 < b$, thì $a^n < 0 < b^n$, vì một lũy thừa bậc lẻ có cùng dấu với cơ số của nó.
3. $(-a)^n = (-1)^n a^n$, và $(-1)^n = 1$ khi $n$ chẵn.
:::

Phần 1 nói rằng $x \mapsto x^n$ là một [[increasing-function|hàm số đồng biến]] trên các số $x \ge 0$. Vậy hai số bằng 0 hoặc dương không bao giờ có cùng lũy thừa bậc $n$. Chỉ một sự kiện này cho ta mọi quy tắc của mục sau.

## Căn bậc $n$

::: definition def:rtx-nth-root (Căn bậc $n$)
Cho $n \ge 2$ là một số tự nhiên.

1. Với $a \ge 0$, **căn bậc n** của $a$ là số bằng 0 hoặc dương mà lũy thừa bậc $n$ của nó bằng $a$.
2. Với $n$ lẻ và mọi số thực $a$, căn bậc $n$ của $a$ là số thực mà lũy thừa bậc $n$ của nó bằng $a$.

Ta viết nó là $\sqrt[n]{a}$. Số $n$ là **chỉ số căn**, và một biểu thức có dấu căn, chẳng hạn $\sqrt[4]{5}$ hay $2\sqrt[3]{x}$, là một **căn thức**.
:::

Với $n = 2$ ta viết $\sqrt{a}$ chứ không viết $\sqrt[2]{a}$: đây là căn bậc hai của S15. Với $n = 3$ ta được căn bậc ba của S12. Theo @prop:rtx-power-order, số trong định nghĩa là duy nhất. Cũng như với căn bậc hai, sự tồn tại của nó đến từ trục số thực. Với $n$ chẵn và $a < 0$, căn $\sqrt[n]{a}$ không có nghĩa, vì một lũy thừa bậc chẵn không bao giờ âm.

Với $n$ lẻ, số $-\sqrt[n]{a}$ có lũy thừa bậc $n$ bằng $-a$, nên $\sqrt[n]{-a} = -\sqrt[n]{a}$. Vậy $\sqrt[4]{81} = 3$, $\sqrt[5]{-32} = -2$, $\sqrt[6]{1\,000\,000} = 10$ và $\sqrt[4]{\frac{1}{16}} = \frac{1}{2}$. Biểu thức $\sqrt[4]{-16}$ không có nghĩa.

## Phương trình $x^n = c$

::: proposition prop:rtx-equation (Các nghiệm của $x^n = c$)
Cho $n \ge 2$ là một số tự nhiên và $c$ là một số thực.

1. Nếu $n$ lẻ, phương trình $x^n = c$ có đúng một nghiệm, $x = \sqrt[n]{c}$.
2. Nếu $n$ chẵn và $c > 0$, nó có đúng hai nghiệm, $x = \sqrt[n]{c}$ và $x = -\sqrt[n]{c}$.
3. Nếu $n$ chẵn và $c = 0$, nghiệm duy nhất của nó là $x = 0$. Nếu $n$ chẵn và $c < 0$, nó vô nghiệm.
:::

::: proof
1. Số $\sqrt[n]{c}$ là một nghiệm theo định nghĩa của nó. Theo phần 2 của @prop:rtx-power-order, hai số khác nhau có các lũy thừa bậc lẻ khác nhau. Vậy không có nghiệm nào khác.
2. Đặt $r = \sqrt[n]{c} > 0$. Khi đó $r^n = c$, và $(-r)^n = r^n = c$ theo phần 3 của @prop:rtx-power-order. Nếu $x$ là một nghiệm bất kỳ, thì $|x|^n = x^n = c$, và $|x| \ge 0$. Theo phần 1, $|x| = r$. Vậy $x = r$ hoặc $x = -r$.
3. Nếu $x \ne 0$, thì $x^n = |x|^n > 0$ khi $n$ chẵn. Vậy $x^n = 0$ chỉ khi $x = 0$, và $x^n = c < 0$ không bao giờ xảy ra.
:::

Đây là @prop:surd-square-equation của S15, cho mọi $n$ chẵn. @fig:rtx-count cho thấy ba trường hợp khi $n$ chẵn.

::: figure fig:rtx-count {fig=s18-rtx-count width=0.75}
Đồ thị của $y = x^4$ cùng các đường thẳng $y = 2$, $y = 0$ và $y = -1$. Chúng cắt đồ thị tại hai điểm, một điểm và không điểm nào. Vậy $x^4 = 2$ có hai nghiệm $\pm\sqrt[4]{2}$, $x^4 = 0$ có một nghiệm, và $x^4 = -1$ vô nghiệm.
:::

::: example ex:rtx-nth-equations
Giải (a) $x^4 = 81$, (b) $x^5 + 32 = 0$, (c) $x^6 = -64$ và (d) $3x^4 = 48$.

(a) Chỉ số 4 là số chẵn và $81 > 0$, nên $x = 3$ hoặc $x = -3$.

(b) $x^5 = -32$, và 5 là số lẻ, nên $x = \sqrt[5]{-32} = -2$.

(c) Chỉ số 6 là số chẵn và $-64 < 0$. Phương trình vô nghiệm.

(d) $x^4 = 16$, nên $x = 2$ hoặc $x = -2$.
:::

## Căn của một lũy thừa

Trong S15 bạn đã chứng minh rằng $\sqrt{a^2} = |a|$. Điều này cũng đúng với mọi chỉ số chẵn, còn một chỉ số lẻ không cần giá trị tuyệt đối.

::: proposition prop:rtx-root-of-power (Căn của một lũy thừa)
Cho $n \ge 2$ là một số tự nhiên và $a$ là một số thực. Nếu $n$ chẵn, thì $\sqrt[n]{a^n} = |a|$. Nếu $n$ lẻ, thì $\sqrt[n]{a^n} = a$.
:::

::: proof
Với $n$ chẵn, số $|a|$ bằng 0 hoặc dương, và $|a|^n = a^n$ theo phần 3 của @prop:rtx-power-order. Vậy $|a|$ là căn bậc $n$ của $a^n$. Với $n$ lẻ, số $a$ có lũy thừa bậc $n$ bằng $a^n$, và căn bậc lẻ là duy nhất.
:::

Vậy $\sqrt[4]{(-3)^4} = 3$, chứ không phải $-3$, trong khi $\sqrt[3]{(-3)^3} = -3$.

::: check chk:rtx-nth-roots
1. Tính $\sqrt[4]{625}$, $\sqrt[5]{-1}$, $\sqrt[3]{-\frac{64}{27}}$ và $\sqrt[6]{0.000001}$.
2. Biểu thức nào sau đây có nghĩa: $\sqrt[4]{-1}$, $\sqrt[7]{-1}$, $\sqrt[8]{0}$?
3. Giải $x^4 = 625$, $x^3 = -0.008$ và $x^8 + 1 = 0$.
4. Rút gọn $\sqrt[6]{x^6}$ và $\sqrt[5]{x^5}$ với mọi số thực $x$.
:::
