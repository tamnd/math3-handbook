---
title: Đặt nhân tử chung
source: content/S11-expressions-and-equations/03-like-terms/04-taking-out-a-factor.md
source_hash: "0a854275"
translator: agent
reviewed_by: ""
---

Một hình chữ nhật có diện tích $4x + 12$, và một cạnh dài $4$. Cạnh kia dài bao nhiêu? @fig:lik-factor-area vẽ hình chữ nhật gồm hai phần, có diện tích $4x$ và $12$. Phần có diện tích $4x$ có chiều cao $4$, nên chiều rộng của nó là $x$. Phần có diện tích $12$ có chiều cao $4$, nên chiều rộng của nó là $3$. Cạnh kia là $x + 3$, và $4x + 12 = 4(x + 3)$.

::: figure fig:lik-factor-area {fig=s11-lik-factor-area width=0.75}
Một mô hình diện tích được đọc ngược lại. Ở (a), ta biết chiều cao $4$ và các diện tích $4x$ và $12$. Ở (b), mỗi chiều rộng là diện tích chia cho $4$, nên hình chữ nhật có kích thước $4$ nhân $x + 3$.
:::

Đây là tính chất phân phối đọc từ phải sang trái: $ab + ac = a(b + c)$. Một thừa số có mặt trong mọi hạng tử được đưa ra trước một dấu ngoặc.

::: definition def:lik-factorize (Phân tích thành nhân tử) {lean="none: the name of a step of work, not a statement"}
Một **nhân tử chung** của các hạng tử của một tổng là một số hoặc một chữ là thừa số của mỗi hạng tử. **Phân tích thành nhân tử** một tổng là viết tổng đó thành một tích. Ở đây ta phân tích thành nhân tử bằng cách đặt nhân tử chung: $ab + ac = a(b + c)$.
:::

::: example ex:lik-factor (Đặt nhân tử chung)
Phân tích $6a - 9$ thành nhân tử.

Bước 1. Tìm một nhân tử chung của các hạng tử: $6a = 3 \cdot 2a$ và $9 = 3 \cdot 3$, nên $3$ là một nhân tử chung.

Bước 2. Viết mỗi hạng tử thành $3$ nhân với một phần: $6a - 9 = 3 \cdot 2a - 3 \cdot 3$.

Bước 3. Dùng tính chất phân phối từ phải sang trái: $3 \cdot 2a - 3 \cdot 3 = 3(2a - 3)$.

Bước 4. Kiểm tra bằng cách khai triển: $3(2a - 3) = 6a - 9$.
:::

Các bước như vậy cũng dùng được khi nhân tử chung là một chữ:

$$
\begin{aligned} x^2 + 3x &= x \cdot x + x \cdot 3 && \text{mỗi hạng tử là } x \text{ nhân với một phần} \\ &= x(x + 3) && \text{đặt nhân tử chung } x \end{aligned}
$$

## Nhân tử chung lớn nhất

Các hạng tử của $12x + 18$ có nhiều nhân tử chung: $2$, $3$ và $6$. Mỗi nhân tử chung cho một tích:

$$
12x + 18 = 2(6x + 9) = 3(4x + 6) = 6(2x + 3)
$$

Cả ba đều đúng, nhưng trong $2(6x + 9)$, dấu ngoặc vẫn còn nhân tử chung $3$. Hãy đặt nhân tử chung lớn nhất ra ngoài, ở đây là $6$. Khi đó trong dấu ngoặc không còn nhân tử chung nào, ngoài $1$ và $-1$.

Không phải tổng nào cũng có nhân tử chung. Các hạng tử của $4x + 7$ chỉ có các nhân tử chung $1$ và $-1$, vì $7$ không phải là bội của $2$ và $4x$ không có thừa số $7$. Đặt $1$ ra ngoài được $1 \cdot (4x + 7)$, không thay đổi gì. Vậy $4x + 7$ là một tổng mà ta để nguyên.

::: pitfall pit:lik-lost-one (5x + 5 là 5(x + 1), không phải 5x)
Khi bạn đưa $5$ ra khỏi hạng tử $5$, phần còn lại là $1$, vì $5 = 5 \cdot 1$. Vậy $5x + 5 = 5(x + 1)$. Nếu bạn viết $5x$ hoặc $5(x)$ thì hạng tử $5$ bị mất: với $x = 2$, $5x + 5 = 15$, nhưng $5x = 10$. Hãy khai triển kết quả của bạn để kiểm tra.
:::

Đặt nhân tử chung cũng giúp tính tổng của các số. Trong $37 \cdot 4 + 37 \cdot 6$, thừa số $37$ là chung, nên tổng bằng $37(4 + 6) = 37 \cdot 10 = 370$.

::: check chk:lik-factor
1. Phân tích $7x + 14$ thành nhân tử.
2. Phân tích $10a - 15$ thành nhân tử với nhân tử chung lớn nhất.
3. Phân tích $y^2 - 4y$ thành nhân tử.
4. Tính nhẩm $23 \cdot 8 + 23 \cdot 2$.
:::
