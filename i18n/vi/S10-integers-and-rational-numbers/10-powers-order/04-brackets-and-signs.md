---
title: "Dấu ngoặc và dấu"
source: content/S10-integers-and-rational-numbers/10-powers-order/04-brackets-and-signs.md
source_hash: "a6de1472"
translator: agent
reviewed_by: ""
---

Tìm giá trị của $3^{2} + 2 \times (5 - 7)$. Dấu ngoặc được tính trước: $5 - 7 = -2$. Rồi đến lũy thừa: $3^{2} = 9$. Rồi đến tích: $2 \times (-2) = -4$. Cuối cùng là tổng: $9 + (-4) = 5$. @fig:pwr-tree cho thấy bốn bước này dưới dạng một cây. Mỗi ô lấy giá trị của các ô bên dưới nó, nên một ô chỉ có thể tính được sau khi đã tính các ô ở dưới.

::: figure fig:pwr-tree {fig=s10-pwr-tree width=0.8}
Các bước của $3^{2} + 2 \times (5 - 7) = 5$. Dấu ngoặc và lũy thừa được tính trước, rồi đến tích, và tổng tính sau cùng.
:::

Dấu ngoặc có thể nằm bên trong dấu ngoặc. Khi đó hãy tính từ trong ra ngoài. Chẳng hạn, $2 \times (10 - (3 + 4)) = 2 \times (10 - 7) = 6$. Một số sách viết dấu ngoặc bên ngoài là dấu ngoặc vuông, $2 \times [10 - (3 + 4)]$, để các cặp ngoặc dễ nhìn hơn. Cả hai loại dấu ngoặc đều có cùng một nghĩa.

## Dấu âm đứng trước dấu ngoặc

Ta thường muốn bỏ dấu ngoặc thay vì tính phần bên trong trước. Với dấu cộng đứng trước dấu ngoặc, việc này dễ dàng: $a + (b + c) = a + b + c$ theo tính chất kết hợp. Dấu âm đứng trước dấu ngoặc thì cần cẩn thận hơn.

::: proposition prop:pwr-minus-bracket (Dấu âm đứng trước dấu ngoặc)
Với mọi số $a$ và $b$,
$$-(a + b) = -a - b \quad \text{và} \quad -(a - b) = -a + b.$$
Vậy một dấu âm đứng trước dấu ngoặc đổi dấu mỗi số hạng bên trong nó.
:::

::: proof
Theo Chương 5, $-(a + b) = (-1) \times (a + b)$. Theo tính chất phân phối, biểu thức này bằng $(-1) \times a + (-1) \times b = (-a) + (-b)$, tức là $-a - b$. Với quy tắc thứ hai, $a - b = a + (-b)$ theo Chương 4. Vậy $-(a - b) = -a - (-b)$ theo quy tắc thứ nhất, và $-(-b) = b$ theo Chương 2. Vậy $-(a - b) = -a + b$.
:::

::: example ex:pwr-brackets (Dấu ngoặc và dấu)
1. $10 - (3 - 8) = 10 - (-5) = 15$. Không tính bên trong trước: $10 - 3 + 8 = 15$.
2. $7 - (2 + 6) = 7 - 2 - 6 = -1$.
3. $-(4 - 9) = -4 + 9 = 5$.
4. $4 \times [(-2) - (1 - 6)] = 4 \times [(-2) - (-5)] = 4 \times 3 = 12$.
:::

::: example ex:pwr-brackets-non (Một ví dụ sai)
Leo viết $10 - (3 - 8) = 10 - 3 - 8 = -1$. Bạn ấy bỏ dấu ngoặc nhưng giữ nguyên dấu của số 8. Dấu âm đứng trước dấu ngoặc đổi mọi dấu bên trong, nên $-(3 - 8) = -3 + 8$. Giá trị đúng là $10 - 3 + 8 = 15$, giống như $10 - (-5)$.
:::

## Gạch phân số và máy tính bỏ túi

Một gạch phân số là một phép chia, và nó cũng là một dấu ngoặc. Trong $\tfrac{6 + 4}{7 - 2}$, bạn tính tử số và mẫu số trước, rồi mới chia: $\tfrac{10}{5} = 2$. Vậy $\tfrac{6 + 4}{7 - 2}$ có nghĩa là $(6 + 4) \div (7 - 2)$. Không có dấu ngoặc, $6 + 4 \div 7 - 2$ là một số khác.

Một chiếc máy tính bỏ túi tuân theo thứ tự thực hiện các phép tính thì không nhìn thấy gạch phân số. Bạn phải gõ các dấu ngoặc mà gạch phân số che đi. Cũng vậy, để tìm $(-3)^{2}$, bạn phải gõ dấu ngoặc quanh $-3$.

## Cách làm: một biểu thức bất kỳ

::: example ex:pwr-method-brackets (Một biểu thức có dấu ngoặc và lũy thừa)
Tìm giá trị của
$$\frac{(-2)^{3} + 4 \times (1 - 3)}{-4}.$$

Bước 1. Gạch phân số là một dấu ngoặc, nên hãy tính tử số trước. Bên trong dấu ngoặc: $1 - 3 = -2$.

Bước 2. Lũy thừa: $(-2)^{3} = -8$. Tử số bây giờ là $(-8) + 4 \times (-2)$.

Bước 3. Tích: $4 \times (-2) = -8$. Tử số là $(-8) + (-8) = -16$.

Bước 4. Chia cho mẫu số: $(-16) \div (-4) = 4$. Hai số cùng dấu, nên thương là số dương. Giá trị là 4.
:::

::: pitfall pit:pwr-calculator (Hãy gõ các dấu ngoặc bị che đi)
Để tìm $\tfrac{12 + 18}{2 + 3}$ trên máy tính bỏ túi, các phím $12 + 18 \div 2 + 3$ cho $12 + 9 + 3 = 24$. Kết quả đó sai. Hãy gõ $(12 + 18) \div (2 + 3)$ để được giá trị đúng là 6. Hãy ước lượng trước, để bạn nhận ra một đáp số sai.
:::

::: check chk:pwr-brackets-and-signs
1. Tìm $15 - (4 - 11)$ theo hai cách: tính bên trong trước, và bỏ dấu ngoặc.
2. Bỏ dấu ngoặc: $-(a + 3)$ và $-(5 - b)$, với các số $a$ và $b$.
3. Tìm $\tfrac{3^{2} - 1}{(-2)^{2}}$.
4. Những phím nào cho $\tfrac{20}{4 + 6}$ trên máy tính bỏ túi?
:::
