---
title: "Phép chia theo cột"
source: content/S17-functions-and-graphs/07-dividing-polynomials/01-pdiv-long.md
source_hash: "cec71f14"
translator: agent
reviewed_by: ""
---

Để chia 2857 cho 13 bằng bút và giấy, ta làm từ trái sang. Trước hết, 28 chia cho 13 được 2. Ta viết chữ số 2, lấy 28 trừ đi $2 \cdot 13 = 26$, và hạ chữ số tiếp theo xuống: được 25. Tiếp theo, 25 chia cho 13 được 1, và $25 - 13 = 12$; cùng với chữ số tiếp theo ta được 127. Cuối cùng, 127 chia cho 13 được 9, và $127 - 117 = 10$. Vậy
$$ 2857 = 13 \cdot 219 + 10. $$
Mỗi bước tìm một chữ số của thương, nhân, rồi trừ. Số mà ta còn phải chia nhỏ đi sau mỗi bước, và ta dừng khi nó nhỏ hơn 13. Trong mục này ta làm điều tương tự với các đa thức.

## Phép chia theo cột đầu tiên

Ta hãy chia $p(x) = 2x^3 + 3x^2 - x + 5$ cho $d(x) = x + 2$. Với đa thức, hạng tử cao nhất đóng vai trò của các chữ số đầu tiên.

Bước 1. Chia hạng tử cao nhất của $p$ cho hạng tử cao nhất của $d$: $2x^3 \div x = 2x^2$. Đây là hạng tử đầu tiên của thương. Nhân nó với đa thức chia, $2x^2(x + 2) = 2x^3 + 4x^2$, rồi trừ đi tích đó:
$$ \left(2x^3 + 3x^2 - x + 5\right) - \left(2x^3 + 4x^2\right) = -x^2 - x + 5. $$

Bước 2. Làm như vậy với $-x^2 - x + 5$. Hạng tử cao nhất của nó chia cho $x$ được $-x$. Tích là $-x(x + 2) = -x^2 - 2x$, và
$$ \left(-x^2 - x + 5\right) - \left(-x^2 - 2x\right) = x + 5. $$

Bước 3. Hạng tử cao nhất $x$ chia cho $x$ được 1. Tích là $1 \cdot (x + 2) = x + 2$, và $(x + 5) - (x + 2) = 3$.

Số 3 có bậc 0, nhỏ hơn bậc 1 của $x + 2$, nên ta dừng. Thương là tổng của ba hạng tử mới, $2x^2 - x + 1$, và còn dư 3:
$$ 2x^3 + 3x^2 - x + 5 = (x + 2)\left(2x^2 - x + 1\right) + 3. $$
Ta kiểm tra bằng phép nhân: $(x + 2)\left(2x^2 - x + 1\right) = 2x^3 - x^2 + x + 4x^2 - 2x + 2 = 2x^3 + 3x^2 - x + 2$, và $2 + 3 = 5$ cho hạng tử tự do của $p$.

Trên giấy, ta viết các bước theo cột, mỗi cột cho một lũy thừa của $x$, như trong @fig:pdiv-opening. Đây là cùng công việc đó nhưng không có thương ở trên. Mỗi dòng có dấu trừ ở phía trước là một tích mà ta trừ đi, và mỗi dòng dưới một vạch kẻ là kết quả của phép trừ:
$$ \begin{array}{rrrrr} & 2x^3 & +\,3x^2 & -\,x & +\,5 \\ - & 2x^3 & +\,4x^2 & & \\ \hline & & -x^2 & -\,x & +\,5 \\ - & & -x^2 & -\,2x & \\ \hline & & & x & +\,5 \\ - & & & x & +\,2 \\ \hline & & & & 3 \end{array} $$

Đa thức dưới mỗi vạch kẻ là phần của $p$ mà ta còn phải chia. Ta gọi nó là *dư tạm thời*. @fig:pdiv-steps cho thấy các hệ số của nó sau mỗi bước. Ở mỗi bước, hệ số cao nhất trở thành 0, và bậc giảm xuống.

::: figure fig:pdiv-steps {fig=s17-pdiv-steps width=1}
Các hệ số của dư tạm thời trong phép chia $2x^3 + 3x^2 - x + 5$ cho $x + 2$, được vẽ thành các cột trên các lũy thừa $x^3$, $x^2$, $x$ và 1. Cột được đánh dấu là hệ số cao nhất. Mỗi bước biến nó thành 0.
:::

## Phương pháp

::: definition def:pdiv-long (Phép chia đa thức theo cột)
Cho $p$ và $d$ là các đa thức, với $d \ne 0$. **Phép chia đa thức** $p$ cho $d$ theo cột là phương pháp sau. Bắt đầu với thương $q = 0$ và dư tạm thời $r = p$. Chừng nào $r \ne 0$ và bậc của $r$ còn lớn hơn hoặc bằng bậc của $d$, hãy làm ba bước sau:

1. Chia hạng tử cao nhất của $r$ cho hạng tử cao nhất của $d$. Gọi kết quả là $m$.
2. Cộng $m$ vào thương: thay $q$ bằng $q + m$.
3. Trừ đi $m$ nhân với đa thức chia: thay $r$ bằng $r - m\,d$.

Khi phương pháp dừng, $q$ là kết quả của phép chia và $r$ là phần còn dư.
:::

Ở bước 1, gọi $ax^k$ và $bx^n$ là các hạng tử cao nhất của $r$ và $d$. Vì $k \ge n$, kết quả $m = \frac{a}{b}x^{k - n}$ là một đơn thức.

::: example ex:pdiv-long-examples
(a) Chia $x^3 - 1$ cho $x - 1$. Ta viết $x^3 - 1 = x^3 + 0x^2 + 0x - 1$, để mỗi lũy thừa có cột của nó. Trước hết $x^3 \div x = x^2$, và $\left(x^3 + 0x^2 + 0x - 1\right) - \left(x^3 - x^2\right) = x^2 + 0x - 1$. Sau đó $x^2 \div x = x$, và $\left(x^2 + 0x - 1\right) - \left(x^2 - x\right) = x - 1$. Cuối cùng, $x \div x = 1$, và $(x - 1) - (x - 1) = 0$. Vậy $x^3 - 1 = (x - 1)\left(x^2 + x + 1\right)$.

(b) Chia $2x^3 - 3x^2 + 4$ cho $x^2 + 1$. Trước hết $2x^3 \div x^2 = 2x$, và $\left(2x^3 - 3x^2 + 0x + 4\right) - \left(2x^3 + 2x\right) = -3x^2 - 2x + 4$. Sau đó $-3x^2 \div x^2 = -3$, và $\left(-3x^2 - 2x + 4\right) - \left(-3x^2 - 3\right) = -2x + 7$. Bậc của $-2x + 7$ là 1, nhỏ hơn 2, nên ta dừng:
$$ 2x^3 - 3x^2 + 4 = \left(x^2 + 1\right)(2x - 3) + (7 - 2x). $$
Ở đây phần còn dư không phải là một số. Nó là một đa thức bậc 1.

(c) Chia $x^2 + 1$ cho $2x + 1$. Trước hết $x^2 \div 2x = \frac{1}{2}x$, và $\left(x^2 + 0x + 1\right) - \left(x^2 + \frac{1}{2}x\right) = -\frac{1}{2}x + 1$. Sau đó $-\frac{1}{2}x \div 2x = -\frac{1}{4}$, và $\left(-\frac{1}{2}x + 1\right) - \left(-\frac{1}{2}x - \frac{1}{4}\right) = \frac{5}{4}$. Vậy
$$ x^2 + 1 = (2x + 1)\left(\tfrac{1}{2}x - \tfrac{1}{4}\right) + \tfrac{5}{4}. $$
Các hệ số của thương là phân số, mặc dù $x^2 + 1$ và $2x + 1$ có hệ số nguyên. Mục 2 cho thấy khi nào điều này không thể xảy ra.
:::

Không phải mọi đẳng thức đúng có dạng “đa thức bị chia = đa thức chia nhân với một thứ gì đó, cộng với một thứ gì đó” đều là kết thúc của một phép chia theo cột.

::: example ex:pdiv-not-finished
Đẳng thức
$$ 2x^3 + 3x^2 - x + 5 = (x + 2) \cdot 2x^2 + \left(-x^2 - x + 5\right) $$
đúng với mọi $x$. Nhưng nó không phải là kết quả của phép chia theo cột $2x^3 + 3x^2 - x + 5$ cho $x + 2$. Phần $-x^2 - x + 5$ có bậc 2, không nhỏ hơn bậc 1 của $x + 2$, nên phương pháp chưa dừng ở đây. Đó là trạng thái sau bước 1.
:::

## Vì sao phương pháp dừng

Mỗi bước giữ cho một đẳng thức luôn đúng và làm giảm bậc của dư tạm thời. Vì vậy phương pháp luôn dừng với một đáp số có dạng đúng.

::: proposition prop:pdiv-stops (Phép chia theo cột luôn dừng)
Cho $p$ và $d$ là các đa thức, với $d \ne 0$. Thực hiện phép chia theo cột $p$ cho $d$.

1. Trước và sau mỗi bước, $p = d\,q + r$.
2. Mỗi bước làm cho $r$ bằng 0, hoặc làm cho bậc của $r$ nhỏ đi.
3. Phương pháp dừng. Khi kết thúc, $p = d\,q + r$, và $r = 0$ hoặc bậc của $r$ nhỏ hơn bậc của $d$.
:::

::: proof
1. Lúc bắt đầu, $q = 0$ và $r = p$, nên $d\,q + r = 0 + p = p$. Bây giờ giả sử $p = d\,q + r$ trước một bước. Bước đó thay $q$ bằng $q + m$ và $r$ bằng $r - m\,d$. Sau bước đó,
$$ d\,(q + m) + (r - m\,d) = d\,q + d\,m + r - m\,d = d\,q + r = p. $$
Vậy đẳng thức cũng đúng sau bước đó. Vì nó đúng lúc bắt đầu và mỗi bước giữ cho nó đúng, nó đúng sau mọi bước.

2. Trước một bước, giả sử $r$ có bậc $k$ và hạng tử cao nhất $ax^k$. Giả sử $d$ có bậc $n$ và hạng tử cao nhất $bx^n$. Ở đây $k \ge n$, và $m = \frac{a}{b}x^{k - n}$. Theo @prop:poly-degree-product, tích $m\,d$ có bậc $(k - n) + n = k$ và hạng tử cao nhất $\frac{a}{b} \cdot b\,x^k = ax^k$. Vậy $r$ và $m\,d$ có cùng bậc $k$ và cùng hạng tử cao nhất, và mọi hạng tử khác của chúng có bậc nhỏ hơn $k$. Trong hiệu $r - m\,d$, hai hạng tử $ax^k$ triệt tiêu nhau. Vậy $r - m\,d$ không có hạng tử nào có bậc $k$ trở lên. Nó bằng 0, hoặc bậc của nó nhỏ hơn $k$.

3. Trong khi phương pháp chạy, bậc của $r$ là một số tự nhiên lớn hơn hoặc bằng $n$. Theo phần 2, mỗi bước làm cho $r$ bằng 0 hoặc làm bậc này giảm đi ít nhất 1. Vậy sau nhiều nhất $(\text{bậc của } p) - n + 1$ bước, $r = 0$ hoặc bậc của $r$ nhỏ hơn $n$, và phương pháp dừng. Theo phần 1, khi kết thúc $p = d\,q + r$.
:::

::: pitfall pit:pdiv-zero-terms
Trước khi chia, hãy viết đa thức bị chia với một số 0 cho mỗi lũy thừa bị thiếu. Với $x^3 - 8$, hãy viết $x^3 + 0x^2 + 0x - 8$. Nếu không có các số 0, số $-8$ rất dễ bị đặt vào cột của $x$ hay $x^2$. Nguy cơ thứ hai là dấu. Hãy trừ đi toàn bộ tích: $\left(-x^2 - x + 5\right) - \left(-x^2 - 2x\right) = -x + 2x + 5 = x + 5$, chứ không phải $-3x + 5$.
:::

::: check chk:pdiv-long
1. Chia $x^2 + 7x + 10$ cho $x + 5$.
2. Chia $x^3 + 2x^2 - x + 3$ cho $x - 1$. Kiểm tra kết quả của bạn bằng phép nhân.
3. Trước khi chia $x^3 - 8$ cho $x - 2$, vì sao ta viết $x^3 + 0x^2 + 0x - 8$?
4. Một học sinh viết $x^3 + 2x^2 = (x + 1) \cdot x^2 + x^2$ và nói rằng phép chia theo cột đã xong. Có đúng như vậy không?
:::
