---
title: "Hai đa thức bằng nhau"
source: content/S17-functions-and-graphs/08-remainder-factor/04-rft-identity.md
source_hash: "b969e9e1"
translator: agent
reviewed_by: ""
---

Trong S15, Chương 3 ta đã đặt một câu hỏi. Hai đa thức ở dạng chuẩn có cùng các hệ số thì có cùng giá trị tại mọi số. Nếu hai đa thức có cùng giá trị tại mọi số, thì chúng có cùng các hệ số không? S15 đã chứng minh điều này cho các đa thức bậc nhất, và cho các đa thức bậc hai nhờ Chương 6 (@exr:poly-equal-quadratic). Nó đã nêu rằng câu trả lời là có với mọi đa thức, nhưng không chứng minh trường hợp tổng quát. Bây giờ ta có thể chứng minh điều đó, và ta cần ít hơn nhiều: các giá trị bằng nhau tại một vài số là đủ.

## Định lý về hằng đẳng thức

::: theorem thm:rft-identity (Các đa thức bằng nhau tại đủ nhiều số)
Cho $p$ và $q$ là các đa thức, mỗi đa thức bằng 0 hoặc có bậc nhiều nhất là $n$. Giả sử $p(a) = q(a)$ với $n + 1$ số $a$ khác nhau. Khi đó $p$ và $q$ có cùng các hệ số. Nói riêng, hai đa thức có cùng giá trị tại mọi số thì có cùng các hệ số.
:::

::: proof
Đặt $d = p - q$. Theo @prop:poly-degree-sum, $d$ bằng 0 hoặc có bậc nhiều nhất là $n$. Tại mỗi số trong $n + 1$ số $a$ ta có $d(a) = p(a) - q(a) = 0$. Vậy $d$ có $n + 1$ nghiệm khác nhau, nhiều hơn $n$. Theo @cor:rft-zero, $d$ là đa thức không. Vậy mỗi hệ số của $p$ trừ đi hệ số tương ứng của $q$ đều bằng 0, và các hệ số bằng nhau.

Với câu cuối cùng, gọi $n$ là bậc lớn hơn trong hai bậc, hoặc 0 nếu cả hai đa thức đều bằng 0. Các giá trị bằng nhau tại mọi số cho các giá trị bằng nhau tại $n + 1$ số khác nhau, chẳng hạn $0, 1, \ldots, n$.
:::

Một đẳng thức như $(x + 1)^2 = x^2 + 2x + 1$, đúng với mọi số $x$, là một *hằng đẳng thức*. Định lý nói rằng một hằng đẳng thức giữa các đa thức cũng chính là sự bằng nhau của các hệ số. Vậy một đa thức chỉ có một dạng chuẩn: ta không thể viết cùng một hàm số với hai danh sách hệ số khác nhau.

Số $n + 1$ không thể nhỏ hơn. Hai đa thức có bậc nhiều nhất là $n$ có thể bằng nhau tại $n$ số mà vẫn khác nhau.

::: example ex:rft-agree
Đây là một phản ví dụ. Các đa thức $x^3$ và $x$ có cùng giá trị tại $-1$, 0 và 1 (@fig:rft-agree). Chúng có các hệ số khác nhau. Không có mâu thuẫn nào: chúng có bậc nhiều nhất là 3, nên định lý cần bốn số, và tại số thứ tư là 2 ta được $8 \ne 2$. Tương tự, $x^2$ và $3x - 2$ bằng nhau tại 1 và 2, và chúng là hai đa thức khác nhau có bậc nhiều nhất là 2.
:::

::: figure fig:rft-agree {fig=s17-rft-agree width=0.8}
Đồ thị của $y = x^3$ và $y = x$. Chúng gặp nhau tại ba điểm, ứng với $-1$, 0 và 1, và không gặp nhau ở đâu khác. Hai đa thức có bậc nhiều nhất là 3 bằng nhau tại ba số vẫn có thể khác nhau.
:::

## So sánh các hệ số

Định lý cho ta một phương pháp tìm các số chưa biết. Giả sử ta muốn viết một đa thức theo một dạng cho trước với các hệ số chưa biết. Ta khai triển dạng đó, và định lý về hằng đẳng thức nói rằng các hệ số của mỗi lũy thừa của $x$ phải bằng nhau. Điều này cho một phương trình với mỗi lũy thừa.

::: definition def:rft-undetermined (Phương pháp hệ số bất định)
**Phương pháp hệ số bất định** tìm các số chưa biết trong một hằng đẳng thức giữa các đa thức. Hãy viết cả hai vế ở dạng chuẩn, và cho các hệ số của mỗi lũy thừa của $x$ bằng nhau. Thay vì so sánh một hệ số, ta cũng có thể so sánh các giá trị tại những số được chọn.
:::

Cả hai dạng của phương pháp đều dựa trên @thm:rft-identity. Các hệ số bằng nhau cho cùng một đa thức. Các giá trị bằng nhau tại đủ nhiều số cũng cho cùng một đa thức.

::: example ex:rft-shift-form
Viết $x^2 + 5x + 7$ theo các lũy thừa của $x + 1$, tức là dưới dạng $a(x + 1)^2 + b(x + 1) + c$. Khai triển:
$$ a(x + 1)^2 + b(x + 1) + c = a\,x^2 + (2a + b)\,x + (a + b + c). $$
Các hệ số phải là các hệ số của $x^2 + 5x + 7$, nên
$$ a = 1, \qquad 2a + b = 5, \qquad a + b + c = 7. $$
Vậy $a = 1$, $b = 3$ và $c = 3$, và $x^2 + 5x + 7 = (x + 1)^2 + 3(x + 1) + 3$.
:::

So sánh các giá trị thường nhanh hơn. Ở đây $x = -1$ làm cho hai hạng tử bằng 0 và cho ngay $c = (-1)^2 + 5(-1) + 7 = 3$.

::: example ex:rft-partial
Tìm các số $A$ và $B$ sao cho
$$ \frac{1}{x(x + 1)} = \frac{A}{x} + \frac{B}{x + 1} \quad \text{với mọi } x \ne 0, -1. $$
Nhân với $x(x + 1)$: ta cần $1 = A(x + 1) + Bx$ với mọi $x \ne 0, -1$. Cả hai vế đều bằng 0 hoặc có bậc nhiều nhất là 1, và chúng bằng nhau tại rất nhiều số, nên theo @thm:rft-identity chúng là cùng một đa thức. Bây giờ chúng bằng nhau tại mọi số, cả tại 0 và $-1$. Tại $x = 0$ ta được $1 = A$. Tại $x = -1$ ta được $1 = -B$, nên $B = -1$. Vậy
$$ \frac{1}{x(x + 1)} = \frac{1}{x} - \frac{1}{x + 1}. $$
:::

Bước “bây giờ chúng bằng nhau tại mọi số” cần đến định lý. Lúc đầu, đẳng thức $1 = A(x + 1) + Bx$ chỉ đúng với $x \ne 0, -1$. Không có định lý về hằng đẳng thức, ta không thể thay $x = 0$ vào nó.

Dạng này có ích cho các tổng. Chẳng hạn,
$$ \frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \cdots + \frac{1}{99 \cdot 100} = \left(1 - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \cdots + \left(\frac{1}{99} - \frac{1}{100}\right) = 1 - \frac{1}{100}. $$
Mọi hạng tử ở giữa triệt tiêu nhau, và tổng bằng $\frac{99}{100}$.

::: example ex:rft-cubic-form
Tìm các số $a$, $b$, $c$ và $d$ sao cho $x^3 = a(x - 1)^3 + b(x - 1)^2 + c(x - 1) + d$. Đặt $t = x - 1$, khi đó $x = t + 1$:
$$ (t + 1)^3 = t^3 + 3t^2 + 3t + 1. $$
Cả hai vế đều là đa thức theo $t$, và định lý về hằng đẳng thức cho $a = 1$, $b = 3$, $c = 3$ và $d = 1$. Kiểm tra tại $x = 2$: $1 + 3 + 3 + 1 = 8 = 2^3$.
:::

## Hằng đẳng thức và phương trình

Một hằng đẳng thức đúng tại mọi số, còn một phương trình đúng tại một số số. Phương pháp so sánh hệ số chỉ dùng cho một hằng đẳng thức.

::: pitfall pit:rft-compare
Phương trình $x^2 = 3x - 2$ đúng với $x = 1$ và $x = 2$. Đừng so sánh các hệ số ở đây: $1 = 0$ với $x^2$ là sai, nhưng phương trình vẫn có nghiệm. Chỉ so sánh các hệ số khi hai vế phải bằng nhau tại mọi số, hoặc tại nhiều số hơn bậc.
:::

::: check chk:rft-identity
1. Tìm $a$, $b$ và $c$ sao cho $a(x - 2)^2 + b(x - 2) + c = x^2 - x + 1$ với mọi $x$.
2. Hai đa thức có bậc nhiều nhất là 4 bằng nhau tại 0, 1, 2, 3 và 4. Chúng có bằng nhau không? Nếu chúng chỉ bằng nhau tại 0, 1, 2 và 3 thì sao?
3. Tìm $A$ và $B$ sao cho $\frac{3}{x(x + 3)} = \frac{A}{x} + \frac{B}{x + 3}$.
:::
