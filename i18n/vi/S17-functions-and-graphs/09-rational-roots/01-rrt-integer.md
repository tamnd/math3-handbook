---
title: "Nghiệm nguyên"
source: content/S17-functions-and-graphs/09-rational-roots/01-rrt-integer.md
source_hash: "06a785a0"
translator: agent
reviewed_by: ""
---

Hãy tìm các nghiệm nguyên của $f(x) = x^3 - 7x - 6$. Giả sử một số nguyên $r$ là một nghiệm. Khi đó $r^3 - 7r - 6 = 0$, nên
$$ r\left(r^2 - 7\right) = 6. $$
Số $r^2 - 7$ là một số nguyên, nên $r$ là một ước của 6. Các ước của 6 là $\pm 1$, $\pm 2$, $\pm 3$ và $\pm 6$. Chỉ tám số nguyên này có thể là nghiệm, và ta thử chúng:
$$ f(-1) = -1 + 7 - 6 = 0, \qquad f(-2) = -8 + 14 - 6 = 0, \qquad f(3) = 27 - 21 - 6 = 0. $$
Vậy $-1$, $-2$ và 3 là các nghiệm. Bậc là 3, nên theo @thm:rft-at-most-n không có nghiệm nào khác, và $f(x) = (x + 1)(x + 2)(x - 3)$. @fig:rrt-integer cho thấy đồ thị. Trong mục này ta làm cho lập luận này đúng với mọi đa thức có các hệ số là số nguyên.

::: figure fig:rrt-integer {fig=s17-rrt-integer width=0.8}
Đồ thị của $f(x) = x^3 - 7x - 6$. Các ước của 6 từ $-3$ đến 3 được đánh dấu trên trục $x$. Đồ thị cắt trục tại $-2$, $-1$ và 3. Tại ước 2, giá trị là $f(2) = -12$, nên 2 không phải là một nghiệm.
:::

## Đa thức với hệ số nguyên

Trong chương này ta dùng chữ $f$ cho một đa thức. Các chữ $p$ và $q$ dành cho tử số và mẫu số của một phân số.

::: definition def:rrt-integer-poly (Đa thức với hệ số nguyên)
Một **đa thức với hệ số nguyên** là một đa thức
$$ f(x) = a_nx^n + a_{n-1}x^{n-1} + \cdots + a_1x + a_0 $$
trong đó mọi hệ số $a_n, a_{n-1}, \ldots, a_1, a_0$ đều là số nguyên.
:::

Chẳng hạn, $2x^3 + 3x^2 - 8x + 3$, $x^2 - 2$ và $x^3 - 7x - 6$ có hệ số nguyên. Các đa thức $x^2 - \frac{5}{2}x + 1$ và $x^2 - \sqrt{2}\,x$ thì không.

Một đa thức với hệ số hữu tỉ dễ dàng được đổi thành một đa thức với hệ số nguyên. Hãy nhân nó với một mẫu số chung của các hệ số. Chẳng hạn,
$$ 6\left(x^2 - \tfrac{5}{6}x + \tfrac{1}{6}\right) = 6x^2 - 5x + 1. $$
Một số $a$ là nghiệm của $f$ khi và chỉ khi nó là nghiệm của $6f$, vì $6f(a) = 0$ khi và chỉ khi $f(a) = 0$. Vậy hai đa thức có cùng các nghiệm. Do đó mỗi kết quả của chương này cũng áp dụng được cho các đa thức với hệ số hữu tỉ, sau bước đầu tiên này.

Giá trị của một đa thức với hệ số nguyên tại một số nguyên là một số nguyên, vì tổng và tích của các số nguyên là số nguyên.

## Định lý về nghiệm nguyên

Lập luận của ví dụ mở đầu đúng với mọi đa thức với hệ số nguyên. Hãy chuyển hạng tử tự do sang một vế, và đặt nhân tử $r$ ra ngoài các hạng tử còn lại.

::: theorem thm:rrt-integer (Nghiệm nguyên là ước của hạng tử tự do)
Cho $f(x) = a_nx^n + \cdots + a_1x + a_0$ là một đa thức với hệ số nguyên, với $n \ge 1$ và $a_0 \ne 0$. Nếu một số nguyên $r$ là một nghiệm của $f$, thì $r$ là ước của $a_0$.
:::

::: proof
Từ $f(r) = 0$ ta được
$$ a_0 = -\left(a_nr^n + a_{n-1}r^{n-1} + \cdots + a_1r\right) = -r\left(a_nr^{n-1} + a_{n-1}r^{n-2} + \cdots + a_1\right). $$
Số trong ngoặc cuối cùng là một số nguyên, vì nó được tạo ra từ các số nguyên bằng phép cộng và phép nhân. Gọi nó là $m$. Khi đó $a_0 = -rm = r \cdot (-m)$, nên $r$ là ước của $a_0$.
:::

Định lý cần $a_0 \ne 0$. Nếu $a_0 = 0$, thì 0 là một nghiệm, và $x$ là một nhân tử: $f(x) = x\,g(x)$. Mọi số nguyên đều là ước của 0, nên định lý sẽ không cho thông tin gì. Trong trường hợp này ta đặt nhân tử $x$ ra ngoài, nhiều lần nhất có thể, và dùng định lý cho thương. Chẳng hạn, $x^4 - 3x^3 + 2x^2 = x^2\left(x^2 - 3x + 2\right)$, và các nghiệm nguyên của thương là ước của 2.

::: example ex:rrt-integer-examples (Tìm các nghiệm nguyên)
(a) Cho $f(x) = x^4 - 5x^2 + 4$. Một nghiệm nguyên là ước của 4, nên nó là một trong các số $\pm 1$, $\pm 2$ và $\pm 4$. Chỉ có các lũy thừa chẵn xuất hiện, nên $f(-r) = f(r)$. Ở đây $f(1) = 1 - 5 + 4 = 0$, $f(2) = 16 - 20 + 4 = 0$ và $f(4) = 256 - 80 + 4 = 180$. Vậy các nghiệm nguyên là $\pm 1$ và $\pm 2$. Đây là bốn nghiệm của một đa thức bậc 4, nên
$$ x^4 - 5x^2 + 4 = (x - 1)(x + 1)(x - 2)(x + 2). $$

(b) Cho $f(x) = x^3 + 2x^2 + 3x + 6$. Một nghiệm nguyên là ước của 6. Mọi hệ số đều dương, nên $f(r) > 0$ với mọi $r > 0$, và ta chỉ thử các ước âm. Ở đây $f(-1) = -1 + 2 - 3 + 6 = 4$ và $f(-2) = -8 + 8 - 6 + 6 = 0$. Chia cho $x + 2$ bằng sơ đồ Horner cho
$$ x^3 + 2x^2 + 3x + 6 = (x + 2)\left(x^2 + 3\right). $$
Thương $x^2 + 3$ luôn lớn hơn hoặc bằng 3, nên nó không có nghiệm. Vậy $-2$ là nghiệm duy nhất.
:::

## Khi danh sách không chứa nghiệm nào

Danh sách có thể không chứa nghiệm nào cả. Khi đó đa thức không có nghiệm nguyên, nhưng nó vẫn có thể có những nghiệm khác.

::: example ex:rrt-no-integer (Không có nghiệm nguyên)
Cho $f(x) = x^2 - 2$. Một nghiệm nguyên là ước của 2, nên nó là một trong các số $\pm 1$ và $\pm 2$. Nhưng
$$ f(\pm 1) = 1 - 2 = -1, \qquad f(\pm 2) = 4 - 2 = 2. $$
Không giá trị nào bằng 0, nên $x^2 - 2$ không có nghiệm nguyên. Đồ thị trong @fig:rrt-no-integer vẫn cắt trục $x$ hai lần, tại $\pm\sqrt{2}$. Vậy $\sqrt{2}$ không phải là một số nguyên. Ta đã biết điều này, vì $1 < \sqrt{2} < 2$. Trong Mục 4, cùng phương pháp này chứng minh được nhiều hơn hẳn: $\sqrt{2}$ cũng không phải là một phân số.
:::

::: figure fig:rrt-no-integer {fig=s17-rrt-no-integer width=0.8}
Parabol $y = x^2 - 2$. Các giá trị tại bốn nghiệm khả dĩ $\pm 1$ và $\pm 2$ là $-1$ và 2, nên không số nào trong chúng là nghiệm. Parabol cắt trục $x$ tại $\pm\sqrt{2}$, nằm giữa các nghiệm khả dĩ.
:::

## Các hệ số phải là số nguyên

::: example ex:rrt-not-integer-coeffs (Một phản ví dụ: hệ số là phân số)
Cho $f(x) = x^2 - \frac{5}{2}x + 1$. Khi đó $f(2) = 4 - 5 + 1 = 0$, nên 2 là một nghiệm. Nhưng 2 không phải là ước của hạng tử tự do 1. Điều này không mâu thuẫn với định lý, vì hệ số $-\frac{5}{2}$ không phải là số nguyên.

Để dùng định lý, trước hết hãy nhân với 2. Đa thức $2x^2 - 5x + 2$ có cùng các nghiệm và có hệ số nguyên. Hạng tử tự do của nó là 2, và 2 là ước của 2. Thật ra $2x^2 - 5x + 2 = (x - 2)(2x - 1)$. Nghiệm thứ hai $\frac{1}{2}$ không phải là số nguyên, nên định lý không nói gì về nó.
:::

::: pitfall pit:rrt-negative (Các ước âm)
Các ước của 6 không chỉ là 1, 2, 3 và 6. Các số âm $-1$, $-2$, $-3$ và $-6$ cũng là ước của 6, và chúng là các nghiệm khả dĩ. Trong @ex:rrt-integer-examples (b), nghiệm duy nhất là $-2$. Một danh sách chỉ gồm các ước dương sẽ bỏ sót nó, và khi đó ta sẽ kết luận sai rằng không có nghiệm nguyên.
:::

::: check chk:rrt-integer
1. Liệt kê các số nguyên có thể là nghiệm của $x^3 - 4x^2 + x + 6$. Sau đó tìm tất cả các nghiệm của nó.
2. 4 có thể là một nghiệm của $x^3 + 5x - 10$ không? Hãy trả lời mà không tính giá trị.
3. Chứng minh rằng $x^3 - x + 3$ không có nghiệm nguyên.
:::
