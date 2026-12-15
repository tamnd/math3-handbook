---
title: "Nhận ra các hằng đẳng thức đáng nhớ"
source: content/S15-polynomials-and-quadratic-equations/05-factoring/04-fac-special.md
source_hash: "fa21bd07"
translator: agent
reviewed_by: ""
---

Các tấm của $x^2 + 6x + 9$ tạo thành một hình vuông: một tấm $x^2$, ba dải trên mỗi cạnh trong hai cạnh, và chín hình vuông đơn vị ở góc (@fig:fac-perfect). Cạnh của nó là $x + 3$, nên $x^2 + 6x + 9 = (x + 3)^2$. Các tấm của $x^2 + 6x + 8$ gần như tạo thành cùng hình vuông đó, nhưng thiếu một hình vuông đơn vị. Thay vào đó, chúng tạo thành một hình chữ nhật $(x + 2)(x + 4)$.

::: figure fig:fac-perfect {fig=s15-fac-perfect width=0.9}
(a) Các tấm của $x^2 + 6x + 9$ tạo thành một hình vuông cạnh $x + 3$. (b) Các tấm của $x^2 + 6x + 8$ không tạo thành một hình vuông: ở cùng vị trí đó thiếu một hình vuông đơn vị (nét đứt). Chúng tạo thành hình chữ nhật $(x + 2)(x + 4)$.
:::

Mỗi hằng đẳng thức đáng nhớ của Chương 4, đọc từ phải sang trái, là một quy tắc phân tích thành nhân tử. Trong mục này, ta học cách nhận ra khi nào một quy tắc dùng được.

## Tam thức chính phương

::: definition def:fac-perfect-square (Tam thức chính phương)
Một **tam thức chính phương** là một tam thức có dạng $A^2 + 2AB + B^2$ hoặc $A^2 - 2AB + B^2$, trong đó $A$ và $B$ là các đơn thức. Nó được phân tích thành $(A + B)^2$ hoặc $(A - B)^2$.
:::

Để kiểm tra một tam thức, hãy đặt ba câu hỏi. Hạng tử đầu có phải là một bình phương $A^2$ không? Hạng tử cuối có phải là một bình phương $B^2$ không? Hạng tử ở giữa có phải là $2AB$ hoặc $-2AB$ không? Nếu cả ba câu trả lời đều là có, thì tam thức là một tam thức chính phương.

::: example ex:fac-perfect
(a) $9x^2 - 12x + 4$. Ở đây $9x^2 = (3x)^2$ và $4 = 2^2$, và $2 \cdot 3x \cdot 2 = 12x$. Hạng tử ở giữa là $-12x$, nên $9x^2 - 12x + 4 = (3x - 2)^2$.

(b) $4a^2 + 20ab + 25b^2 = (2a)^2 + 2 \cdot 2a \cdot 5b + (5b)^2 = (2a + 5b)^2$.

(c) $x^4 - 2x^2 + 1 = \left(x^2\right)^2 - 2 \cdot x^2 \cdot 1 + 1^2 = \left(x^2 - 1\right)^2 = (x - 1)^2(x + 1)^2$.
:::

::: example ex:fac-not-perfect
$4x^2 + 10x + 25$ không phải là một tam thức chính phương. Hạng tử đầu và hạng tử cuối của nó là bình phương của $2x$ và $5$, nhưng $2 \cdot 2x \cdot 5 = 20x$, còn hạng tử ở giữa là $10x$. Một phép thử bằng cách tách của Mục 3 cho biết thêm: $ac = 100$, các cặp có tích 100 với cả hai số dương có tổng 101, 52, 29, 25 và 20, và không tổng nào bằng 10. Vậy $4x^2 + 10x + 25$ hoàn toàn không phân tích được với các số nguyên.
:::

::: pitfall pit:fac-square-sign
Hạng tử cuối của một tam thức chính phương luôn dương, vì nó là một bình phương. Vậy $x^2 - 6x - 9$ không phải là $(x - 3)^2$: khai triển của $(x - 3)^2$ là $x^2 - 6x + 9$.
:::

## Hiệu hai bình phương

Một đa thức có hai hạng tử là một bình phương trừ một bình phương được phân tích bằng $A^2 - B^2 = (A + B)(A - B)$. Hãy tìm các bình phương ở cả hai hạng tử, và một dấu trừ giữa chúng.

::: example ex:fac-difference
(a) $25x^2 - 49 = (5x)^2 - 7^2 = (5x + 7)(5x - 7)$.

(b) $x^4 - 16 = \left(x^2\right)^2 - 4^2 = \left(x^2 + 4\right)\left(x^2 - 4\right) = \left(x^2 + 4\right)(x + 2)(x - 2)$. Nhân tử $x^2 - 4$ lại là một hiệu hai bình phương.

(c) $(x + 1)^2 - 9 = (x + 1 + 3)(x + 1 - 3) = (x + 4)(x - 2)$. Ở đây $A$ là biểu thức trong ngoặc $x + 1$.

(d) $(2a - b)^2 - (a + b)^2 = \left((2a - b) + (a + b)\right)\left((2a - b) - (a + b)\right) = 3a(a - 2b)$.

(e) $3x^2 - 12 = 3\left(x^2 - 4\right) = 3(x + 2)(x - 2)$. Trước hết hãy đặt nhân tử chung 3 ra ngoài.
:::

Một tổng hai bình phương, như $x^2 + 4$, không phân tích được với các số nguyên. Nếu $x^2 + 4 = (x + p)(x + q)$, thì $p + q = 0$ và $pq = 4$ theo @prop:fac-monic. Vậy $q = -p$ và $-p^2 = 4$, mà không số nào có bình phương âm.

## Tổng và hiệu hai lập phương

Với hai hạng tử là các lập phương, các hằng đẳng thức của Chương 4 cho
$$ A^3 + B^3 = (A + B)\left(A^2 - AB + B^2\right), \qquad A^3 - B^3 = (A - B)\left(A^2 + AB + B^2\right). $$
Một cách giúp ghi nhớ: dấu trong ngoặc ngắn là dấu giữa hai lập phương, và dấu ở giữa trong ngoặc dài là dấu ngược lại.

::: example ex:fac-cubes
(a) $8x^3 - 27 = (2x)^3 - 3^3 = (2x - 3)\left(4x^2 + 6x + 9\right)$.

(b) $x^3 + 125 = (x + 5)\left(x^2 - 5x + 25\right)$.

(c) $a^6 - b^6$. Là một hiệu hai bình phương, $a^6 - b^6 = \left(a^3 + b^3\right)\left(a^3 - b^3\right)$. Sau đó mỗi ngoặc là một tổng hoặc một hiệu hai lập phương:
$$ a^6 - b^6 = (a + b)\left(a^2 - ab + b^2\right)(a - b)\left(a^2 + ab + b^2\right). $$
:::

## Thừa số của số tự nhiên

Các quy tắc đó cũng phân tích được các số lớn gần với một bình phương hoặc một lập phương.

::: example ex:fac-numbers
(a) $899 = 900 - 1 = 30^2 - 1^2 = 31 \cdot 29$.

(b) $1001 = 10^3 + 1^3 = 11 \cdot (100 - 10 + 1) = 11 \cdot 91 = 7 \cdot 11 \cdot 13$.

(c) $2021 = 2025 - 4 = 45^2 - 2^2 = 47 \cdot 43$.

(d) $9991 = 10000 - 9 = 103 \cdot 97$.
:::

Thoạt nhìn các số này giống số nguyên tố, nhưng mỗi số là một hiệu hai bình phương hoặc một tổng hai lập phương. Ý tưởng này là cơ sở của một phương pháp của Fermat để tìm các thừa số của các số lớn (@exr:fac-fermat).

::: check chk:fac-special
1. Tam thức nào là tam thức chính phương? Hãy phân tích các tam thức đó: $x^2 - 14x + 49$, $9a^2 + 6a + 4$, $16x^2 + 40xy + 25y^2$.
2. Phân tích $81 - x^2$ và $(x - 2)^2 - 25$ thành nhân tử.
3. Phân tích $x^3 - 8$ và $27a^3 + 1$ thành nhân tử.
4. Viết 391 thành một hiệu hai bình phương, và phân tích nó thành thừa số.
:::
