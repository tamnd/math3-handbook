---
title: Giá trị của một biểu thức
source: content/S11-expressions-and-equations/01-letters/03-value-of-an-expression.md
source_hash: "f9503163"
translator: agent
reviewed_by: ""
---

Biểu thức $3n + 2$ giống như một cỗ máy. Một số đi vào, máy nhân số đó với 3 rồi cộng 2, và một số đi ra. @fig:let-machine đưa 5 vào máy: $5 \cdot 3 = 15$, rồi $15 + 2 = 17$.

::: figure fig:let-machine {fig=s11-let-machine width=0.6}
Biểu thức $3n + 2$ như một cỗ máy có hai bước. Khi $5$ đi vào thì $17$ đi ra: $17$ là giá trị của $3n + 2$ tại $n = 5$.
:::

::: definition def:let-value (Thay số và giá trị) {lean="none: a word of school algebra; in Lean the value is a computation"}
**Thay số** vào một chữ là viết số đó vào mọi chỗ có chữ ấy. Khi bạn thay số vào mỗi chữ của một biểu thức rồi tính, số bạn nhận được là **giá trị của biểu thức** tại các số đó.
:::

Vậy giá trị của $3n + 2$ tại $n = 5$ là $17$, và giá trị của nó tại $n = 10$ là $32$. Một biểu thức có nhiều giá trị, mỗi giá trị ứng với một số mà bạn thay vào. Biểu thức $7$ có cùng một giá trị với mọi $n$.

## Thay số kèm dấu ngoặc

Khi thay số, hãy viết số đó trong dấu ngoặc. Dấu ngoặc giữ số đó lại thành một khối, và chúng quan trọng nhất với số âm và với lũy thừa. Sau đó tính theo thứ tự quen thuộc: trong ngoặc, lũy thừa, nhân và chia, cộng và trừ.

::: example ex:let-value-steps (Tính giá trị theo từng bước có tên)
Tìm giá trị của $2a^2 - 3a + 1$ tại $a = 4$ và tại $a = -2$.

Tại $a = 4$:

$$
\begin{aligned} 2a^2 - 3a + 1 &= 2 \cdot (4)^2 - 3 \cdot (4) + 1 && \text{thay số kèm dấu ngoặc} \\ &= 2 \cdot 16 - 3 \cdot 4 + 1 && \text{lũy thừa trước} \\ &= 32 - 12 + 1 && \text{rồi đến tích} \\ &= 21 && \text{rồi đến tổng, từ trái sang phải} \end{aligned}
$$

Tại $a = -2$:

$$
\begin{aligned} 2a^2 - 3a + 1 &= 2 \cdot (-2)^2 - 3 \cdot (-2) + 1 && \text{thay số kèm dấu ngoặc} \\ &= 2 \cdot 4 + 6 + 1 && \text{lũy thừa và tích} \\ &= 15 && \text{rồi đến tổng} \end{aligned}
$$

Hãy che phần bên phải của mỗi dòng và làm lại các bước trên giấy.
:::

Một biểu thức có thể có nhiều hơn một chữ. Khi đó bạn cần một số cho mỗi chữ.

::: example ex:let-two-letters (Hai chữ)
Chu vi của một hình chữ nhật có các cạnh $a$ và $b$ là $2a + 2b$. Với $a = 7$ và $b = 4$, giá trị là $2 \cdot 7 + 2 \cdot 4 = 14 + 8 = 22$. Với $a = 2.5$ và $b = 1.5$, giá trị là $5 + 3 = 8$.
:::

## Lũy thừa đi trước tích

Trong $2n^2$, lũy thừa chỉ thuộc về $n$, không thuộc về $2n$. Vậy $2n^2$ nghĩa là $2 \cdot n \cdot n$. Để bình phương $2n$, bạn viết dấu ngoặc: $(2n)^2 = 2n \cdot 2n$. @fig:let-powers cho thấy sự khác nhau khi $n = 3$.

::: figure fig:let-powers {fig=s11-let-powers width=0.6}
Với $n = 3$: $2n^2$ là hai hình vuông, mỗi hình có $9$ ô vuông nhỏ, tất cả là $18$ ô. $(2n)^2$ là một hình vuông cạnh $6$, có $36$ ô vuông nhỏ.
:::

::: pitfall pit:let-digits (3n không phải là một dãy chữ số)
Với $n = 5$, giá trị của $3n$ là $3 \cdot 5 = 15$, không phải $35$. Cách viết gọn $3n$ đã giấu đi một dấu nhân. Khi thay số, hãy đặt lại dấu đó: $3n = 3 \cdot (5)$.
:::

::: pitfall pit:let-minus-square (Số âm cần dấu ngoặc)
Với $x = -3$, giá trị của $x^2$ là $(-3)^2 = 9$. Nếu bạn viết $-3^2$ mà không có dấu ngoặc, thứ tự thực hiện phép tính sẽ bình phương số 3 trước và cho $-9$. Hãy luôn thay số kèm dấu ngoặc.
:::

::: pitfall pit:let-equals-chain (Dấu “=” không có nghĩa là “kết quả tiếp theo là”)
Để tìm $3n + 2$ tại $n = 5$, một số bạn viết $3 \cdot 5 = 15 + 2 = 17$. Hãy đọc từ đầu: dòng đó nói rằng $3 \cdot 5$ bằng $17$, điều này sai. Dấu “$=$” nói rằng các biểu thức ở hai bên của nó có cùng giá trị. Nó không có nghĩa là “và đáp số là”. Hãy viết mỗi bước thành một biểu thức mới bằng biểu thức trước nó: $3 \cdot 5 + 2 = 15 + 2 = 17$. Ở đây mỗi dấu “$=$” đều đúng.
:::

::: check chk:let-value
1. Tìm giá trị của $4x - 7$ tại $x = 3$ và tại $x = -1$.
2. Tìm giá trị của $5n^2$ và của $(5n)^2$ tại $n = 2$.
3. Tìm giá trị của $ab - a$ tại $a = 6$ và $b = 3$.
4. Dòng $2 \cdot 4 = 8 + 1 = 9$ có đúng không? Hãy viết lại cho đúng.
:::
