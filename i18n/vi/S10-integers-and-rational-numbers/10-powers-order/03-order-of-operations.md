---
title: "Thứ tự thực hiện các phép tính"
source: content/S10-integers-and-rational-numbers/10-powers-order/03-order-of-operations.md
source_hash: "d10afa08"
translator: agent
reviewed_by: ""
---

Quay lại câu hỏi ở phần mở đầu: $2 + 3 \times 4$ bằng 20 hay bằng 14? Hãy nghĩ đến một cửa hàng. Bạn mua 2 cây bút giá 1 mỗi cây và 3 hộp giá 4 mỗi hộp. Tổng số tiền là $2 + 3 \times 4$, và người bán hàng nào cũng tính ra 14: 3 hộp có giá 12 tất cả, rồi cộng thêm 2 cho các cây bút. Một tích là một lượng, nên ta tính nó trước khi cộng. Toán học thống nhất điều này, và thêm một vài quy tắc nữa.

::: definition def:pwr-order (Thứ tự thực hiện các phép tính) {lean="none: a convention of school notation for reading expressions; in Lean the parser fixes the precedence of + and * and ^, and Mathlib gives each expression a tree"}
Để tìm giá trị của một biểu thức, hãy làm theo thứ tự này:

1. Tính phần bên trong mỗi cặp dấu ngoặc trước.
2. Sau đó tính các lũy thừa.
3. Sau đó nhân và chia, từ trái sang phải.
4. Cuối cùng, cộng và trừ, từ trái sang phải.
:::

@fig:pwr-levels cho thấy bốn bước này. Thứ tự này là một quy ước, một thỏa thuận giữa tất cả những người viết toán. Nhờ nó, mỗi biểu thức có đúng một giá trị, và người đọc tính ra cùng một số với người viết. Dấu ngoặc đứng đầu để người viết luôn có thể buộc một thứ tự khác: $(2 + 3) \times 4 = 20$.

::: figure fig:pwr-levels {fig=s10-pwr-levels width=0.75}
Thứ tự thực hiện các phép tính, từ trên xuống. Trong bước 3 và bước 4, tính từ trái sang phải.
:::

::: example ex:pwr-order (Dùng thứ tự)
1. $2 + 3 \times 4 = 2 + 12 = 14$.
2. $20 - 4 \times 3 + 2 = 20 - 12 + 2 = 8 + 2 = 10$.
3. $2 \times 3^{2} = 2 \times 9 = 18$. Lũy thừa được tính trước, nên đây không phải là $6^{2} = 36$.
4. $12 \div 3 \times 2 = 4 \times 2 = 8$. Nhân và chia từ trái sang phải.
5. $(-4) + 6 \div (-2) = (-4) + (-3) = -7$.
:::

::: example ex:pwr-order-non (Một ví dụ sai)
Leo viết $12 \div 3 \times 2 = 12 \div 6 = 2$. Bạn ấy nhân trước vì “phép nhân đứng trước phép chia”. Nhưng phép nhân và phép chia ở cùng một bước, và chúng được tính từ trái sang phải. Vậy $12 \div 3 = 4$ được tính trước, rồi $4 \times 2 = 8$. Cũng vậy, $10 - 4 + 3 = 9$, không phải $10 - 7 = 3$.
:::

## Dấu âm đứng trước một lũy thừa

$-3^{2}$ bằng bao nhiêu? Một dấu âm đứng trước một số cho ta số đối của nó, và số đối của một số bằng số đó nhân với $-1$, như Chương 5 đã cho thấy. Vậy dấu âm là một phép nhân trá hình, và lũy thừa được tính trước nó.

::: proposition prop:pwr-minus-power (Dấu âm đứng trước một lũy thừa)
Với mọi số $a$ và mọi số tự nhiên $n \ge 1$, $-a^{n} = (-1) \times a^{n}$, tức là số đối của $a^{n}$. Đặc biệt, $-a^{2}$ không bao giờ là số dương, còn $(-a)^{2} = a^{2}$.
:::

::: proof
Theo Chương 5, $-b = (-1) \times b$ với mọi số $b$. Trong $-a^{n}$, các phép tính là một lũy thừa và một phép nhân với $-1$. Lũy thừa được tính trước, nên $-a^{n} = (-1) \times a^{n}$. Bình phương $a^{2}$ không bao giờ là số âm, nên số đối $-a^{2}$ của nó không bao giờ là số dương. Trong $(-a)^{2}$, dấu ngoặc được tính trước, và $(-a) \times (-a) = a \times a = a^{2}$.
:::

Vậy $-3^{2} = -9$, nhưng $(-3)^{2} = 9$. Dấu ngoặc quyết định cơ số là $3$ hay $-3$.

## Cách làm: một biểu thức dài

::: example ex:pwr-method-order (Tính theo thứ tự)
Tìm $5 + 2 \times (-3)^{2} - 8 \div 4$.

Bước 1. Dấu ngoặc: dấu ngoặc chỉ chứa $-3$, nên không có gì để tính bên trong nó.

Bước 2. Lũy thừa: $(-3)^{2} = 9$. Biểu thức bây giờ là $5 + 2 \times 9 - 8 \div 4$.

Bước 3. Nhân và chia, từ trái sang phải: $2 \times 9 = 18$ và $8 \div 4 = 2$. Biểu thức bây giờ là $5 + 18 - 2$.

Bước 4. Cộng và trừ, từ trái sang phải: $5 + 18 = 23$ và $23 - 2 = 21$. Vậy giá trị là 21.
:::

::: pitfall pit:pwr-minus-square (Âm ba bình phương)
$-3^{2} = -9$, vì bình phương được tính trước dấu âm. Để bình phương $-3$, hãy viết dấu ngoặc: $(-3)^{2} = 9$. Nhiều người, và một số máy tính bỏ túi, đọc $-3^{2}$ theo những cách khác nhau, nên hãy viết dấu ngoặc khi bạn muốn nói $(-3)^{2}$.
:::

::: check chk:pwr-order-of-operations
1. Tìm $18 - 6 \times 2$ và $(18 - 6) \times 2$.
2. Tìm $3 \times 2^{3}$ và $(3 \times 2)^{3}$.
3. Tìm $-4^{2}$, $(-4)^{2}$ và $-(-4)^{2}$.
4. Tìm $24 \div 4 \div 2$ và $24 \div (4 \div 2)$.
:::
