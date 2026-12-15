---
title: "Chứng minh tính vô tỉ"
source: content/S17-functions-and-graphs/09-rational-roots/04-rrt-irrational.md
source_hash: "2b175c07"
translator: agent
reviewed_by: ""
---

Trong F1 ta đã chứng minh rằng $\sqrt{2}$ là vô tỉ (@thm:no-rational-square-two). Chứng minh đó dùng số chẵn và số lẻ, và nó chỉ đúng cho số 2. Bây giờ hãy nhìn $\sqrt{2}$ theo một cách khác. Nó là một nghiệm của đa thức $x^2 - 2$, một đa thức monic với hệ số nguyên. Theo @cor:rrt-monic, một nghiệm hữu tỉ của $x^2 - 2$ là một số nguyên là ước của 2, nên nó là $\pm 1$ hoặc $\pm 2$. Bình phương của các số này là 1 và 4, không phải 2. Vậy $x^2 - 2$ không có nghiệm hữu tỉ, và $\sqrt{2}$ là vô tỉ.

Chứng minh này chỉ có ba dòng, và nó đúng cho nhiều số. Để chứng minh một số là vô tỉ, ta tìm một đa thức với hệ số nguyên nhận số đó làm nghiệm. Sau đó ta kiểm tra rằng không nghiệm khả dĩ nào là nghiệm.

## Số đại số

::: definition def:rrt-algebraic (Số đại số)
Một số thực $\alpha$ là một **số đại số** khi nó là một nghiệm của một đa thức với hệ số nguyên khác đa thức không.
:::

Chữ $\alpha$ là chữ cái Hy Lạp alpha. Mỗi số hữu tỉ $\frac{p}{q}$ là số đại số, vì nó là một nghiệm của $qx - p$. Các số $\sqrt{2}$ và $\sqrt[3]{5}$ là số đại số, vì là nghiệm của $x^2 - 2$ và $x^3 - 5$. Trong các ví dụ tiếp theo ta sẽ thấy $\sqrt{2} + \sqrt{3}$ và $1 + \sqrt{2}$ cũng là số đại số. Có những số thực không phải là số đại số. Chẳng hạn, có một định lý nói rằng $\pi$ không phải là số đại số, nhưng chứng minh của nó vượt xa phạm vi cuốn sách này.

Vậy với một số đại số ta có một phép thử: nếu một đa thức với hệ số nguyên nhận số đó làm nghiệm, và không nghiệm khả dĩ nào của đa thức này là nghiệm, thì số đó là vô tỉ.

## Căn của các số tự nhiên

::: theorem thm:rrt-roots (Căn của các số tự nhiên)
Cho $m \ge 2$ và $n \ge 1$ là các số tự nhiên. Khi đó số dương $\sqrt[m]{n}$ hoặc là một số nguyên, hoặc là vô tỉ.
:::

::: proof
Số $\alpha = \sqrt[m]{n}$ thỏa mãn $\alpha^m = n$, nên nó là một nghiệm của $x^m - n$. Đa thức này là monic với hệ số nguyên. Nếu $\alpha$ là hữu tỉ, thì theo @cor:rrt-monic nó là một số nguyên. Vậy $\alpha$ hoặc là một số nguyên, hoặc không phải là số hữu tỉ.
:::

Vậy để quyết định $\sqrt[m]{n}$ có hữu tỉ hay không, ta chỉ cần kiểm tra xem $n$ có phải là lũy thừa bậc $m$ của một số tự nhiên hay không.

::: example ex:rrt-roots-examples (Căn bậc hai và căn bậc ba)
(a) $\sqrt{5}$ là vô tỉ. Ta có $2^2 = 4 < 5 < 9 = 3^2$, nên $2 < \sqrt{5} < 3$, và $\sqrt{5}$ không phải là một số nguyên. Theo @thm:rrt-roots nó là vô tỉ.

(b) $\sqrt[3]{10}$ là vô tỉ, vì $2^3 = 8 < 10 < 27 = 3^3$.

(c) $\sqrt{49} = 7$ và $\sqrt[3]{64} = 4$ là các số nguyên, nên chúng là hữu tỉ.

(d) Các căn bậc hai $\sqrt{2}, \sqrt{3}, \ldots, \sqrt{17}$ đều vô tỉ, trừ $\sqrt{4} = 2$, $\sqrt{9} = 3$ và $\sqrt{16} = 4$. Từ 2 đến 17 chỉ có ba số chính phương.
:::

@fig:rrt-roots minh họa ý tưởng bằng đồ thị. Một parabol $y = x^2 - n$ cắt trục $x$ tại các số nguyên chỉ khi $n$ là một số chính phương. Đồ thị của $x^3 - 2$ cắt trục một lần, giữa các nghiệm khả dĩ 1 và 2.

::: figure fig:rrt-roots {fig=s17-rrt-roots width=1}
(a) Các parabol $y = x^2 - n$ với $n = 2, 3, 4, 5$. Chỉ có parabol ứng với $n = 4$ cắt trục $x$ tại các số nguyên, tại $\pm 2$. (b) Đồ thị của $y = x^3 - 2$, với các giá trị tại các nghiệm khả dĩ $\pm 1$ và $\pm 2$. Không giá trị nào bằng 0, và nghiệm thực duy nhất $\sqrt[3]{2}$ là vô tỉ.
:::

## Tổng của các căn

Với một tổng như $\sqrt{2} + \sqrt{3}$, trước hết ta cần một đa thức. Ta loại bỏ từng căn bậc hai một, bằng cách chuyển vế và bình phương.

::: example ex:rrt-sqrt-sum (Tổng của hai căn bậc hai)
Đặt $\alpha = \sqrt{2} + \sqrt{3}$. Khi đó
$$ \alpha^2 = 2 + 2\sqrt{6} + 3 = 5 + 2\sqrt{6}, \qquad \text{nên} \qquad \alpha^2 - 5 = 2\sqrt{6}. $$
Ta bình phương lần nữa: $\left(\alpha^2 - 5\right)^2 = 24$, nên $\alpha^4 - 10\alpha^2 + 25 = 24$. Do đó $\alpha$ là một nghiệm của
$$ f(x) = x^4 - 10x^2 + 1. $$
Đa thức này là monic với hệ số nguyên. Các nghiệm khả dĩ của nó là $\pm 1$, và $f(\pm 1) = 1 - 10 + 1 = -8$. Vậy $f$ không có nghiệm hữu tỉ, và $\sqrt{2} + \sqrt{3}$ là vô tỉ. @fig:rrt-sqrt-sum cho thấy đồ thị. Các nghiệm khác là $\sqrt{2} - \sqrt{3}$, $-\sqrt{2} + \sqrt{3}$ và $-\sqrt{2} - \sqrt{3}$, và cùng lập luận đó cho thấy chúng cũng là vô tỉ.
:::

::: figure fig:rrt-sqrt-sum {fig=s17-rrt-sqrt-sum width=0.8}
Đồ thị của $f(x) = x^4 - 10x^2 + 1$. Nó cắt trục $x$ tại bốn số $\pm\sqrt{2} \pm \sqrt{3}$, gần $\pm 0.32$ và $\pm 3.15$. Nghiệm lớn nhất là $\sqrt{2} + \sqrt{3}$. Các nghiệm khả dĩ duy nhất là $\pm 1$, và giá trị tại đó là $-8$.
:::

Phép bình phương trong ví dụ có thể thêm nghiệm, nhưng nó không thể làm mất nghiệm. Nếu $\alpha$ là một nghiệm của phương trình ban đầu, thì nó cũng là một nghiệm của phương trình sau khi bình phương. Điều này đủ cho chứng minh: ta chỉ cần một đa thức nào đó nhận $\alpha$ làm nghiệm.

Với tổng của một số hữu tỉ và một số vô tỉ, ta không cần một đa thức.

::: proposition prop:rrt-sum-rational (Số hữu tỉ và số vô tỉ cùng nhau)
Cho $\alpha$ là số vô tỉ và $c$ là số hữu tỉ. Khi đó $\alpha + c$ là vô tỉ, và nếu $c \ne 0$, thì $c\alpha$ là vô tỉ.
:::

::: proof
Giả sử $\alpha + c = d$ là hữu tỉ. Khi đó $\alpha = d - c$ là hiệu của hai số hữu tỉ, nên nó là hữu tỉ. Đây là một mâu thuẫn. Tương tự, nếu $c\alpha = d$ là hữu tỉ, thì $\alpha = \frac{d}{c}$ sẽ là hữu tỉ.
:::

Chẳng hạn, $3 - \sqrt{5}$ và $\frac{\sqrt{2}}{7}$ là vô tỉ.

::: example ex:rrt-product-rational (Một phản ví dụ: hai số vô tỉ)
Tổng và tích của hai số vô tỉ có thể là hữu tỉ. Chẳng hạn,
$$ \sqrt{2} \cdot \sqrt{2} = 2, \qquad \sqrt{2} + \left(-\sqrt{2}\right) = 0, \qquad \sqrt{8} \cdot \sqrt{2} = \sqrt{16} = 4. $$
Vậy việc $\sqrt{2}$ và $\sqrt{3}$ là vô tỉ không chứng minh được rằng $\sqrt{2} + \sqrt{3}$ là vô tỉ. Ta đã cần đa thức của @ex:rrt-sqrt-sum. Trong @prop:rrt-sum-rational, một trong hai số phải là hữu tỉ.
:::

::: pitfall pit:rrt-integer-coeffs (Phép thử cần hệ số nguyên)
Số $\sqrt{2}$ là một nghiệm của $x - \sqrt{2}$, và cả 1 lẫn $-1$ đều không phải là nghiệm của đa thức này. Điều này không chứng minh được gì, vì hệ số $-\sqrt{2}$ không phải là số nguyên. Định lý về nghiệm hữu tỉ cần hệ số nguyên. Nó cũng cần thử mọi nghiệm khả dĩ. Nếu hạng tử tự do là $-9$, thì thử $\pm 1$ là chưa đủ: các nghiệm khả dĩ $\pm 3$ và $\pm 9$ cũng phải được thử.
:::

::: check chk:rrt-irrational
1. Những số nào trong $\sqrt{12}$, $\sqrt[3]{27}$, $\sqrt[3]{30}$ và $\sqrt[4]{16}$ là vô tỉ?
2. Tìm một đa thức với hệ số nguyên có nghiệm $1 + \sqrt{3}$. Chứng minh theo hai cách rằng $1 + \sqrt{3}$ là vô tỉ.
3. $\sqrt{3} \cdot \sqrt{12}$ có hữu tỉ không? $\sqrt{3} + \sqrt{12}$ có hữu tỉ không?
:::
