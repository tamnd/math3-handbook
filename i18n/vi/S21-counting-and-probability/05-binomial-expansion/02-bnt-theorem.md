---
title: "Định lý nhị thức"
source: content/S21-counting-and-probability/05-binomial-expansion/02-bnt-theorem.md
source_hash: "2173a6f4"
translator: agent
reviewed_by: ""
---

Một tổng của hai số hạng, như $a + b$, $x + 2$ hay $2x - 3$, được gọi là một nhị thức. Mục này cho tất cả các số hạng của một lũy thừa của một nhị thức cùng một lúc.

## Phát biểu

Theo @prop:bnt-strings, hệ số của $a^{n-k} b^k$ trong $(a + b)^n$ là số các xâu độ dài $n$ có đúng $k$ chữ cái b. Một xâu như vậy được xác định khi ta biết $k$ vị trí nào trong $n$ vị trí chứa chữ cái b, và Chương 3 đếm các cách chọn này: có $\binom{n}{k}$ cách.

::: theorem thm:bnt-binomial (Định lý nhị thức)
Với mọi số tự nhiên $n \ge 0$ và mọi số $a$ và $b$,
$$ (a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k = a^n + \binom{n}{1} a^{n-1} b + \binom{n}{2} a^{n-2} b^2 + \dots + \binom{n}{n-1} a b^{n-1} + b^n. $$
:::

Phát biểu này là **định lý nhị thức**. Tổng có $n + 1$ số hạng. Khi $k$ đi từ 0 đến $n$, lũy thừa của $a$ giảm từ $n$ xuống 0 và lũy thừa của $b$ tăng từ 0 lên $n$. Trong mỗi số hạng, tổng hai số mũ bằng $n$. Các hệ số là hàng $n$ của tam giác Pascal. Ở đây $a^0 = b^0 = 1$, kể cả khi $a$ hoặc $b$ bằng 0.

::: proof
Với $n = 0$, cả hai vế đều bằng 1. Cho $n \ge 1$. Theo @prop:bnt-strings, hệ số của $a^{n-k} b^k$ là số các xâu độ dài $n$ có đúng $k$ chữ cái b. Để tạo một xâu như vậy, chọn $k$ vị trí của các chữ cái b trong $n$ vị trí, và đặt chữ cái a vào các vị trí còn lại. Mỗi cách chọn $k$ vị trí cho đúng một xâu, và các cách chọn khác nhau cho các xâu khác nhau. Vậy có $\binom{n}{k}$ xâu như vậy, và hệ số là $\binom{n}{k}$.
:::

## Một chứng minh thứ hai, bằng quy nạp

Chứng minh thứ nhất dùng phép đếm. Chứng minh thứ hai chỉ dùng quy tắc Pascal (@thm:pas-rule) và phép quy nạp của S20. Nó giải thích tại sao các hệ số của mỗi lũy thừa đến từ các hệ số của lũy thừa trước nó, như trong các hàng của tam giác Pascal.

::: proof
Ta chứng minh phát biểu bằng quy nạp theo $n$. Với $n = 0$, cả hai vế đều bằng 1.

Giả sử phát biểu đúng với một $n \ge 0$ nào đó. Khi đó
$$ (a + b)^{n+1} = a(a + b)^n + b(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n+1-k} b^k + \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^{k+1}. $$
Trong tổng thứ hai, viết $j$ thay cho $k + 1$. Khi đó tổng này là $\sum_{j=1}^{n+1} \binom{n}{j-1} a^{n+1-j} b^j$. Bây giờ thu gọn các số hạng chứa $a^{n+1-j} b^j$:

- với $j = 0$, chỉ tổng thứ nhất cho một số hạng, với hệ số $\binom{n}{0} = 1 = \binom{n+1}{0}$;
- với $1 \le j \le n$, cả hai tổng đều cho một số hạng, và hệ số là $\binom{n}{j} + \binom{n}{j-1} = \binom{n+1}{j}$ theo quy tắc Pascal;
- với $j = n + 1$, chỉ tổng thứ hai cho một số hạng, với hệ số $\binom{n}{n} = 1 = \binom{n+1}{n+1}$.

Vậy $(a + b)^{n+1} = \sum_{j=0}^{n+1} \binom{n+1}{j} a^{n+1-j} b^j$, chính là phát biểu với $n + 1$. Theo quy nạp, phát biểu đúng với mọi $n \ge 0$.
:::

## Dùng định lý

::: example ex:bnt-x-plus-two (Khai triển $(x + 2)^5$)
Hàng 5 của tam giác Pascal là 1, 5, 10, 10, 5, 1. Đặt $a = x$ và $b = 2$:
$$ (x + 2)^5 = x^5 + 5 \cdot 2x^4 + 10 \cdot 4x^3 + 10 \cdot 8x^2 + 5 \cdot 16x + 32 = x^5 + 10x^4 + 40x^3 + 80x^2 + 80x + 32. $$
Để kiểm tra kết quả, đặt $x = 1$. Vế trái là $3^5 = 243$, và vế phải là $1 + 10 + 40 + 80 + 80 + 32 = 243$.
:::

Khi nhị thức có dấu trừ, hãy đưa dấu vào $b$. Khi đó các lũy thừa của một số $b$ âm đổi dấu: các số hạng có $k$ lẻ là số âm.

::: example ex:bnt-minus (Khai triển $(2x - 3)^4$)
Đặt $a = 2x$ và $b = -3$, và dùng hàng 4, là 1, 4, 6, 4, 1:
$$ (2x - 3)^4 = (2x)^4 + 4(2x)^3(-3) + 6(2x)^2(-3)^2 + 4(2x)(-3)^3 + (-3)^4 = 16x^4 - 96x^3 + 216x^2 - 216x + 81. $$
Kiểm tra với $x = 1$: vế trái là $(-1)^4 = 1$, và vế phải là $16 - 96 + 216 - 216 + 81 = 1$.
:::

Hai trường hợp đặc biệt được dùng thường xuyên đến mức ta viết chúng ra.

::: corollary cor:bnt-special (Hai trường hợp đặc biệt)
Với mọi số tự nhiên $n \ge 0$ và mọi số $a$, $b$ và $x$,
$$ (1 + x)^n = \sum_{k=0}^{n} \binom{n}{k} x^k \quad \text{và} \quad (a - b)^n = \sum_{k=0}^{n} (-1)^k \binom{n}{k} a^{n-k} b^k. $$
:::

::: proof
Đặt $a = 1$ và $b = x$ trong @thm:bnt-binomial, và dùng $1^{n-k} = 1$. Với công thức thứ hai, thay $b$ bằng $-b$, và dùng $(-b)^k = (-1)^k b^k$.
:::

::: pitfall pit:bnt-whole-power (Nâng cả số hạng lên lũy thừa)
Trong $(2x - 3)^4$, số hạng với $k = 1$ là $4(2x)^3(-3)$, và $(2x)^3 = 8x^3$, không phải $2x^3$. Ngoài ra $(-3)^3 = -27$, không phải 27 và không phải $-9$. Hãy đặt mỗi phần của nhị thức trong dấu ngoặc, cùng với số và dấu của nó, trước khi nâng lên lũy thừa. Sau đó kiểm tra cả khai triển với $x = 1$.
:::

::: check chk:bnt-theorem
1. Khai triển $(x + 1)^6$ bằng hàng 6 của tam giác Pascal.
2. Khai triển $(x - 2)^3$ và $(3 + y)^4$.
3. Trong chứng minh bằng quy nạp, hai số hạng nào của $(a + b)^3$ cộng lại thành số hạng $6a^2 b^2$ của $(a + b)^4$?
4. Kiểm tra đáp án của câu 2 với $x = 1$ và $y = 1$.
:::
