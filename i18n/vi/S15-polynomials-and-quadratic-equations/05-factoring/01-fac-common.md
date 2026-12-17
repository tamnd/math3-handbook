---
title: "Nhân tử chung và nhóm hạng tử"
source: content/S15-polynomials-and-quadratic-equations/05-factoring/01-fac-common.md
source_hash: "a4a770ae"
translator: agent
reviewed_by: ""
---

Một hình chữ nhật có diện tích $6x^2 + 9x$ và một cạnh $3x$. Cạnh kia dài bao nhiêu? Ta cần một đa thức $q$ sao cho $3x \cdot q = 6x^2 + 9x$. Vì $3x \cdot 2x = 6x^2$ và $3x \cdot 3 = 9x$, nên tính chất phân phối cho
$$ 6x^2 + 9x = 3x(2x + 3). $$
Vậy cạnh kia là $2x + 3$ (@fig:fac-common).

::: figure fig:fac-common {fig=s15-fac-common width=0.75}
Một hình chữ nhật có diện tích $6x^2 + 9x$ và cạnh $3x$. Nó được chia thành một phần $3x \cdot 2x = 6x^2$ và một phần $3x \cdot 3 = 9x$. Cạnh kia là $2x + 3$.
:::

*Phân tích* một đa thức *thành nhân tử* là viết nó thành tích của hai hay nhiều đa thức. Ta muốn các nhân tử đơn giản hơn đa thức ban đầu: mỗi nhân tử không phải là một số có bậc thấp hơn. Cách làm này đã có từ các năm trước, khi ta viết $12 = 2 \cdot 2 \cdot 3$ và $2a + 2b = 2(a + b)$.

## Nhân tử chung lớn nhất

Trong $6x^2 + 9x$, mỗi hạng tử là một bội của $3x$. Một đơn thức chia hết mỗi hạng tử của một đa thức là một *nhân tử chung* của các hạng tử.

::: definition def:fac-gcf (Nhân tử chung lớn nhất)
Cho các hạng tử của một đa thức có hệ số nguyên. *Nhân tử chung lớn nhất* của chúng là đơn thức có hệ số bằng ước chung lớn nhất của các hệ số, và có lũy thừa của mỗi chữ với số mũ nhỏ nhất của chữ đó trong các hạng tử.
:::

Với $6x^2 + 9x$, ước chung lớn nhất của 6 và 9 là 3, và lũy thừa nhỏ nhất của $x$ là $x^1$. Vậy nhân tử chung lớn nhất là $3x$. Để đặt nó ra ngoài, hãy chia mỗi hạng tử cho nó, và viết các thương trong một dấu ngoặc.

::: example ex:fac-gcf
(a) $10a^3 - 15a^2 = 5a^2(2a - 3)$.

(b) $4x^3y - 6x^2y^2 + 2x^2y = 2x^2y\left(2x - 3y + 1\right)$. Hạng tử cuối $2x^2y$ chính là nhân tử chung, nên thương của nó là 1.

(c) $-3x^2 + 12x = -3x(x - 4)$. Khi hệ số cao nhất âm, ta thường đặt một nhân tử âm ra ngoài, để biểu thức trong ngoặc bắt đầu bằng một hạng tử dương.

Hãy kiểm tra mỗi đáp số bằng khai triển. Với (b): $2x^2y \cdot 2x - 2x^2y \cdot 3y + 2x^2y \cdot 1 = 4x^3y - 6x^2y^2 + 2x^2y$.
:::

::: pitfall pit:fac-lost-one
Khi một hạng tử bằng nhân tử chung, vị trí của nó trong ngoặc là 1, không phải 0. Đẳng thức $2x^2y\left(2x - 3y\right) = 4x^3y - 6x^2y^2 + 2x^2y$ là sai: khai triển của vế trái chỉ có hai hạng tử. Một phép đếm giúp ích: biểu thức trong ngoặc phải có số hạng tử bằng số hạng tử của đa thức.
:::

Ý tưởng này cũng dùng được cho các số tự nhiên. Để tính $17 \cdot 23 + 17 \cdot 77$, hãy đặt 17 ra ngoài: $17(23 + 77) = 17 \cdot 100 = 1700$.

## Nhân tử chung là một biểu thức trong ngoặc

Một nhân tử chung có thể là một đa thức có nhiều hơn một hạng tử. Trong
$$ x(y + 2) - 3(y + 2) $$
cả hai hạng tử đều chứa biểu thức trong ngoặc $y + 2$. Ta xem nó như một khối, và đặt nó ra ngoài:
$$ x(y + 2) - 3(y + 2) = (y + 2)(x - 3). $$
Đây là tính chất phân phối $xB - 3B = B(x - 3)$ với $B = y + 2$.

Đôi khi các biểu thức trong ngoặc chỉ khác nhau về dấu. Vì $2 - x = -(x - 2)$, ta có thể làm cho chúng bằng nhau:
$$ 5(x - 2) + y(2 - x) = 5(x - 2) - y(x - 2) = (x - 2)(5 - y). $$

::: pitfall pit:fac-sign-bracket
Các biểu thức $a - b$ và $b - a$ không bằng nhau: chúng đối nhau. Trước khi đặt một biểu thức trong ngoặc ra ngoài, hãy kiểm tra rằng nó giống nhau ở mỗi hạng tử, và đổi dấu bằng $b - a = -(a - b)$ ở chỗ cần thiết.
:::

## Phân tích thành nhân tử bằng cách nhóm hạng tử

Một đa thức có bốn hạng tử có thể không có nhân tử nào chung cho cả bốn hạng tử, nhưng các hạng tử của nó có thể tạo thành hai nhóm, mỗi nhóm có một nhân tử chung. Hãy xem
$$ x^3 + 2x^2 + 3x + 6. $$
Hai hạng tử đầu có nhân tử chung $x^2$, và hai hạng tử cuối có nhân tử chung 3:
$$ x^3 + 2x^2 + 3x + 6 = x^2(x + 2) + 3(x + 2). $$
Bây giờ biểu thức $x + 2$ là chung cho cả hai nhóm, và ta đặt nó ra ngoài:
$$ x^2(x + 2) + 3(x + 2) = (x + 2)\left(x^2 + 3\right). $$

::: definition def:fac-grouping (Phân tích thành nhân tử bằng cách nhóm hạng tử)
**Nhóm hạng tử** là phương pháp chia các hạng tử của một đa thức thành các nhóm, và đặt một nhân tử chung của mỗi nhóm ra ngoài. Sau đó nó đặt ra ngoài một biểu thức trong ngoặc chung cho mọi nhóm.
:::

Phương pháp này đúng vì nó là khai triển của một tích được đọc theo chiều ngược lại. Với bốn hạng tử, khai triển
$$ (a + b)(x + y) = ax + ay + bx + by $$
có hai nhóm, $a(x + y)$ và $b(x + y)$. @fig:fac-grouping biểu diễn hai nhóm này bằng hai hình chữ nhật có một cạnh chung.

::: figure fig:fac-grouping {fig=s15-fac-grouping width=0.85}
(a) Hai hình chữ nhật $a(x + y)$ và $b(x + y)$, mỗi hình được chia thành hai phần. (b) Chúng có cạnh chung $x + y$, nên ghép lại chúng tạo thành một hình chữ nhật $(a + b)(x + y)$.
:::

::: example ex:fac-grouping
(a) $ax - ay + 2x - 2y = a(x - y) + 2(x - y) = (x - y)(a + 2)$.

(b) $x^3 - 3x^2 + 4x - 12 = x^2(x - 3) + 4(x - 3) = (x - 3)\left(x^2 + 4\right)$.

(c) $xy - 6 + 2x - 3y$. Hai hạng tử đầu không có nhân tử chung. Hãy đổi thứ tự: $xy + 2x - 3y - 6 = x(y + 2) - 3(y + 2) = (x - 3)(y + 2)$.

(d) $2ab - b - 10a + 5$. Nhóm hai hạng tử đầu và hai hạng tử cuối: $b(2a - 1) - 5(2a - 1) = (2a - 1)(b - 5)$. Chú ý dấu: $-10a + 5 = -5(2a - 1)$.
:::

Ở (c), cách nhóm đầu tiên không thành công, và một thứ tự mới của các hạng tử giúp ích. Nếu không có thứ tự nào của các hạng tử cho một biểu thức trong ngoặc chung, thì cách nhóm hạng tử không giúp ích.

::: example ex:fac-grouping-fail
Đa thức $x^3 + x^2 + x + 2$ không phân tích được bằng cách nhóm hạng tử. Cách nhóm $x^2(x + 1) + (x + 2)$ cho hai biểu thức trong ngoặc khác nhau. Cách nhóm $\left(x^3 + x\right) + \left(x^2 + 2\right) = x\left(x^2 + 1\right) + \left(x^2 + 2\right)$ cũng không thành công, và cách nhóm $\left(x^3 + 2\right) + \left(x^2 + x\right)$ cũng vậy. Thật ra nó không có nhân tử $x - r$ nào với $r$ là một số nguyên. Một nhân tử như vậy sẽ cho $x^3 + x^2 + x + 2 = (x - r)\left(x^2 + sx + t\right)$ với các số nguyên $s$ và $t$. Các hạng tử tự do cho $-rt = 2$, nên $r$ là ước của 2. Giá trị tại $x = r$ sẽ bằng 0. Nhưng các giá trị tại $1$, $-1$, $2$ và $-2$ là $5$, $1$, $16$ và $-4$.
:::

## Một chứng minh bằng phân tích thành nhân tử

Phân tích thành nhân tử cũng chứng minh được các sự kiện về số nguyên.

::: proposition prop:fac-three-consecutive
Với mọi số nguyên $n$, số $n^3 - n$ chia hết cho 6.
:::

::: proof
Đặt nhân tử chung $n$ ra ngoài, rồi dùng hiệu hai bình phương:
$$ n^3 - n = n\left(n^2 - 1\right) = (n - 1)n(n + 1). $$
Vậy $n^3 - n$ là tích của ba số nguyên liên tiếp. Trong hai số liên tiếp có một số chẵn, nên tích là số chẵn. Trong ba số liên tiếp có một số là bội của 3, nên tích là bội của 3. Một số là bội của 2 và của 3 thì là bội của 6.
:::

Ví dụ, $5^3 - 5 = 120 = 4 \cdot 5 \cdot 6$ và $120 = 6 \cdot 20$.

::: check chk:fac-common
1. Đặt nhân tử chung lớn nhất ra ngoài: $14x^2 - 21x$, $9a^3b^2 + 6a^2b^3 - 3a^2b^2$.
2. Phân tích thành nhân tử $3x(x - 5) + 7(x - 5)$ và $a(b - 4) - 2(4 - b)$.
3. Phân tích thành nhân tử bằng cách nhóm hạng tử: $x^3 + 5x^2 + 2x + 10$ và $ab + 3a - 2b - 6$.
4. Tính nhẩm $37 \cdot 64 + 37 \cdot 36$.
:::
