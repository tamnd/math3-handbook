---
title: Chứng minh bằng chữ
source: content/S11-expressions-and-equations/04-same-expressions/04-proofs-with-letters.md
source_hash: "94324e11"
translator: agent
reviewed_by: ""
---

Hai bạn đếm số que diêm trong một hàng gồm $n$ hình vuông. Sara đếm 4 que cho mỗi hình vuông, được $4n$. Sau đó bạn ấy thấy rằng mỗi cạnh chung bị đếm hai lần. Có $n - 1$ cạnh chung, nên bạn ấy bớt chúng đi một lần và được $4n - (n - 1)$. Tom đếm 1 que cho cạnh bên trái và thêm 3 que cho mỗi hình vuông, được $3n + 1$. @fig:sam-shared minh họa trường hợp $n = 4$.

::: figure fig:sam-shared {fig=s11-sam-shared width=0.45}
Một hàng gồm 4 hình vuông. Cách đếm $4 \cdot 4$ tính mỗi que chung hai lần. Bớt $4 - 1 = 3$ que chung đi một lần thì được 13, là số que diêm trong hàng.
:::

Cả hai cách đếm đều cho 13 khi $n = 4$. Hai biểu thức có tương đương không? Cả hai đều là bậc nhất, nên phép thử hai giá trị dùng được. Một chứng minh bằng chữ thì dùng được cho mọi biểu thức, bậc nhất hay không, nên ở đây ta dùng cách đó.

## Một chuỗi biểu thức bằng nhau

Ta bắt đầu từ một biểu thức và biến đổi nó từng bước. Mỗi bước dùng một tính chất của phép toán, nên mỗi biểu thức mới tương đương với biểu thức trước nó. Khi đó biểu thức cuối cùng tương đương với biểu thức đầu tiên.

$$
\begin{aligned} 4n - (n - 1) &= 4n - n + 1 && \text{dấu trừ trước dấu ngoặc đổi cả hai dấu} \\ &= 3n + 1 && \text{thu gọn các hạng tử đồng dạng} \end{aligned}
$$

Vậy $4n - (n - 1)$ và $3n + 1$ tương đương, và Sara với Tom đếm được cùng một số que diêm với mọi hàng.

::: example ex:sam-chain (Chứng minh trong hai bước)
Chứng minh rằng $3(x + 2) + 2(x - 1)$ tương đương với $5x + 4$.

Bước 1. [[expand|Khai triển]] cả hai dấu ngoặc bằng tính chất phân phối: $3x + 6 + 2x - 2$.

Bước 2. Thu gọn các [[like-terms|hạng tử đồng dạng]]: $3x + 2x = 5x$ và $6 - 2 = 4$. Ta được $5x + 4$.

@fig:sam-chain kiểm tra chuỗi này tại hai số. Mỗi dòng của chuỗi có cùng một giá trị, đúng như phải có.
:::

::: figure fig:sam-chain {fig=s11-sam-chain width=0.65}
Từng dòng của chuỗi, kèm bước biến đổi và giá trị của nó tại $x = 5$ và $x = -1$. Các giá trị trong mỗi cột tô đậm bằng nhau.
:::

Kiểm tra bằng giá trị không chứng minh được chuỗi, nhưng nó tìm ra hầu hết các lỗi trong chuỗi. Nếu hai dòng của một chuỗi có giá trị khác nhau tại một số, thì có một bước sai.

## Bình phương của một tổng

Bây giờ ta có thể tìm quy tắc đúng cho $(a + b)^2$.

::: proposition prop:sam-square-of-sum (Bình phương của một tổng)
Với mọi số $a$ và $b$, $(a + b)^2 = a^2 + 2ab + b^2$.
:::

::: proof
$(a + b)^2$ có nghĩa là $(a + b)(a + b)$. Dùng tính chất phân phối cho dấu ngoặc thứ nhất: $(a + b)(a + b) = a(a + b) + b(a + b)$. Dùng tính chất đó một lần nữa cho từng phần: $a(a + b) = a^2 + ab$ và $b(a + b) = ba + b^2$. Vì $ba = ab$, tổng là $a^2 + ab + ab + b^2$. Thu gọn các hạng tử đồng dạng $ab + ab = 2ab$ và bạn được $a^2 + 2ab + b^2$. Mỗi bước đều đúng với mọi số, nên kết quả đúng với mọi số.
:::

::: lean prop:sam-square-of-sum
:::

@fig:sam-area-letters minh họa chứng minh này với các độ dài $a$ và $b$. Đó chính là @fig:sam-square-sum, với chữ thay cho số.

::: figure fig:sam-area-letters {fig=s11-sam-area-letters width=0.4}
Mô hình diện tích của một hình vuông cạnh $a + b$. Nó gồm bốn phần: $a^2$, hai hình chữ nhật $ab$ và $b^2$.
:::

Trò chơi ở Chương 1 cũng là một chuỗi. Nghĩ một số $n$, nhân đôi, cộng thêm 6, chia đôi, rồi bớt đi $n$. Viết bằng chữ, đó là $\frac{2n + 6}{2} - n$. Chia đôi $2n + 6$ được $n + 3$, và $n + 3 - n = 3$. Vậy biểu thức này tương đương với $3$, với mọi số $n$.

::: pitfall pit:sam-minus-bracket (Dấu trừ trước dấu ngoặc)
Một người học viết $4n - (n - 1) = 4n - n - 1 = 3n - 1$. Kiểm tra tại $n = 1$: biểu thức thứ nhất bằng $4 - 0 = 4$, nhưng $3n - 1$ bằng $2$. Dấu trừ trước dấu ngoặc bớt đi toàn bộ $n - 1$. Bớt đi $-1$ cũng giống như cộng thêm $1$, nên dòng đúng là $4n - n + 1$.
:::

Máy tính có thể kiểm tra những chứng minh như thế này. Trong trợ lý chứng minh Lean, thư viện Mathlib có một lệnh tên là `ring` chứng minh được một sự tương đương như $(a + b)^2 = a^2 + 2ab + b^2$ từ các tính chất của phép toán [@mathlib2026].

::: check chk:sam-proofs
1. Chứng minh rằng $2(x + 4) + 3x$ tương đương với $5x + 8$. Nêu tên từng bước.
2. Chứng minh rằng $(x + 1)^2 = x^2 + 2x + 1$, và kiểm tra kết quả tại $x = 3$.
3. Tìm lỗi sai: $10 - (x + 2) = 10 - x + 2 = 12 - x$.
:::
