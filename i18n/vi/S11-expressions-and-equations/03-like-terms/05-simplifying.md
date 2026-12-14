---
title: Thu gọn
source: content/S11-expressions-and-equations/03-like-terms/05-simplifying.md
source_hash: "b5afb82c"
translator: agent
reviewed_by: ""
---

Ana và Ben viết $3(x + 2) - 2(x - 1)$ dưới dạng ngắn hơn. Ana được $x + 8$. Ben được $x + 4$. Ai đúng? Hai bạn lập các bảng giá trị ở @fig:lik-check-table. Biểu thức của Ana trùng với biểu thức ban đầu tại mỗi số trong bảng. Biểu thức của Ben khác ở mỗi số, nên Ben đã làm sai.

::: figure fig:lik-check-table {fig=s11-lik-check-table width=0.6}
Hai lần kiểm tra bằng bảng giá trị. Ở (a), các giá trị của $3(x + 2) - 2(x - 1)$ và của $x + 8$ trùng nhau ở mỗi cột. Ở (b), các giá trị của $3(x + 2) - 2(x - 1)$ và của $x + 4$ khác nhau ở mỗi cột.
:::

Ben khai triển $-2(x - 1)$ thành $-2x - 2$. Thừa số $-2$ nhân với hạng tử $-1$ được $+2$, nên kết quả đúng là $-2x + 2$. Khi đó $3x + 6 - 2x + 2 = x + 8$, đúng như Ana tìm được.

## Biểu thức bậc nhất

Cả $x + 8$ và $x + 4$ đều có cùng một dạng: một số nhân với $x$, cộng với một số.

::: definition def:lik-linear-expression (Biểu thức bậc nhất)
**Biểu thức bậc nhất** theo $x$ là một biểu thức mà ta có thể viết dưới dạng $ax + b$, trong đó $a$ và $b$ là các số.
:::

::: lean def:lik-linear-expression
:::

Chẳng hạn, $3x - 5$, $7 - x$, $\frac{x}{2}$ và $4$ là các biểu thức bậc nhất: $7 - x = (-1)x + 7$, $\frac{x}{2} = \frac{1}{2}x + 0$ và $4 = 0x + 4$. Biểu thức $3(x + 2) - 2(x - 1)$ cũng là biểu thức bậc nhất, vì nó bằng $x + 8$.

Biểu thức $x^2 + 1$ không phải là biểu thức bậc nhất. Trong bảng giá trị của nó với $x = 0, 1, 2, 3$, các giá trị là $1, 2, 5, 10$, và các bước nhảy $1, 3, 5$ không đều. Bảng giá trị của $ax + b$ có bước nhảy đều là $a$. Biểu thức $\frac{1}{x}$ cũng không phải là biểu thức bậc nhất: nó không có giá trị khi $x = 0$, còn $ax + b$ có giá trị với mọi số.

::: definition def:lik-simplify (Thu gọn) {lean="none: the name of a step of work, not a statement"}
**Thu gọn** một biểu thức bậc nhất là viết nó dưới dạng $ax + b$, với hạng tử chứa $x$ đứng trước và hạng tử tự do đứng sau. Ta gọi $ax + b$ là **dạng thu gọn** của biểu thức đó. Hạng tử có hệ số $0$ thì được bỏ đi.
:::

## Cách thu gọn

Để thu gọn một biểu thức bậc nhất, hãy làm các bước sau:

1. Khai triển mỗi dấu ngoặc. Cẩn thận với dấu trừ đứng trước dấu ngoặc.
2. Thu gọn các hạng tử đồng dạng: các hạng tử chứa $x$, và các hạng tử tự do.
3. Viết hạng tử chứa $x$ trước và hạng tử tự do sau.
4. Kiểm tra bằng một số: thay cùng một số vào biểu thức ban đầu và vào kết quả.

::: example ex:lik-simplify (Thu gọn)
Thu gọn $5(2x - 1) - (3x - 4)$.

$$
\begin{aligned} 5(2x - 1) - (3x - 4) &= 10x - 5 - 3x + 4 && \text{khai triển mỗi dấu ngoặc} \\ &= (10x - 3x) + (-5 + 4) && \text{gộp các hạng tử đồng dạng} \\ &= 7x - 1 && \text{thu gọn} \end{aligned}
$$

Kiểm tra với $x = 1$: biểu thức ban đầu bằng $5 \cdot 1 - (-1) = 6$, và kết quả bằng $7 - 1 = 6$.
:::

Hãy dùng một số như $1$, $2$ hoặc $3$ để kiểm tra. Số $0$ che giấu các lỗi ở các hạng tử chứa $x$, vì mỗi hạng tử đó đều bằng $0$ khi $x = 0$.

## Một lần kiểm tra cho biết được gì

Kiểm tra bằng các số có thể tìm ra lỗi. Nếu các giá trị khác nhau ở một số, hai biểu thức là khác nhau, như với Ben. Nếu các giá trị trùng nhau ở một vài số, kết quả có lẽ đúng, nhưng bảng không chứng minh được điều đó: số tiếp theo có thể cho các giá trị khác nhau. Các bước làm mới chứng minh được, vì mỗi bước dùng một tính chất đúng với mọi số. Ở Chương 4, bạn sẽ học rằng với các biểu thức bậc nhất, hai số là đủ.

::: pitfall pit:lik-check-zero (Kiểm tra với 0 có thể bỏ sót lỗi)
Lina thu gọn $4(x + 1) - x$ thành $5x + 4$. Với $x = 0$, cả hai đều bằng $4$, nên phép kiểm tra không phát hiện ra lỗi. Với $x = 1$, biểu thức ban đầu bằng $8 - 1 = 7$, nhưng $5x + 4 = 9$. Kết quả đúng là $3x + 4$.
:::

::: check chk:lik-simplify
1. Thu gọn $2(3x + 4) + 5x - 1$.
2. Thu gọn $6 - 2(x - 3)$.
3. $\frac{x + 6}{2}$ có phải là biểu thức bậc nhất không? Nếu có, hãy viết nó dưới dạng $ax + b$.
4. Tom thu gọn $3(x - 2) - (x + 1)$ thành $2x - 5$. Kiểm tra kết quả của bạn ấy với $x = 1$. Bạn ấy có đúng không?
:::
