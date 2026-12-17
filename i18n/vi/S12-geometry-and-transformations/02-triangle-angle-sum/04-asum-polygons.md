---
title: Các góc của một đa giác
source: content/S12-geometry-and-transformations/02-triangle-angle-sum/04-asum-polygons.md
source_hash: "27372dec"
translator: agent
reviewed_by: ""
---

Ở S7, một đường chéo cắt một hình bốn cạnh thành hai tam giác, nên các góc của nó có tổng bằng $360^\circ$ (@prop:prot-four-sides). Trong mục này, ta làm điều tương tự cho một đa giác với số cạnh bất kỳ.

## Góc trong và đa giác lồi

::: definition def:asum-interior (Góc trong của đa giác)
**Góc trong của đa giác** tại một đỉnh là góc giữa hai cạnh tại đỉnh đó, ở phía bên trong đa giác. **Tổng các góc trong của đa giác** là tổng các góc trong của nó.
:::

Một đa giác là đa giác lồi nếu mỗi góc trong của nó nhỏ hơn $180^\circ$. Ở S7 ta đã nói rằng không góc nào của một đa giác lồi chĩa vào trong. Với một đa giác lồi, mỗi đường chéo nằm bên trong đa giác. Trong mục này, mọi đa giác đều lồi, cho đến phần cuối cùng.

## Cắt thành các tam giác

@fig:asum-diagonals cho thấy một tứ giác, một ngũ giác và một lục giác. Trong mỗi hình, ta vẽ tất cả các đường chéo xuất phát từ một đỉnh.

::: figure fig:asum-diagonals {fig=s12-asum-diagonals width=0.95}
Các đường chéo xuất phát từ một đỉnh cắt một đa giác có 4, 5 hoặc 6 cạnh thành 2, 3 hoặc 4 tam giác.
:::

Một đa giác có $n$ cạnh thì có $n$ đỉnh. Từ đỉnh $A_1$ không có đường chéo nào đến chính $A_1$ và đến hai đỉnh kề nó là $A_2$ và $A_n$. Vì vậy có $n - 3$ đường chéo xuất phát từ $A_1$. Chúng cắt đa giác thành $n - 2$ tam giác.

::: theorem thm:asum-polygon-sum (Tổng các góc trong của một đa giác)
Các góc trong của một đa giác lồi có $n$ cạnh có tổng bằng
$$(n - 2) \times 180^\circ.$$
:::

::: proof
Gọi đa giác là $A_1 A_2 \ldots A_n$. Vẽ các đường chéo từ $A_1$ đến $A_3$, $A_4$, và cứ thế đến $A_{n-1}$. Chúng cắt đa giác thành $n - 2$ tam giác $A_1 A_2 A_3$, $A_1 A_3 A_4$, cho đến $A_1 A_{n-1} A_n$.

Mỗi góc của một tam giác là một góc trong của đa giác hoặc một phần của một góc trong. Tại $A_1$, các góc của tất cả các tam giác nằm cạnh nhau và lấp đầy góc trong tại $A_1$. Tại mỗi đỉnh khác, các góc của một hoặc hai tam giác lấp đầy góc trong. Vì vậy các góc của $n - 2$ tam giác cùng nhau tạo nên các góc trong của đa giác, không thừa gì. Theo @thm:asum-triangle-sum, mỗi tam giác cho $180^\circ$. Vì vậy tổng bằng $(n - 2) \times 180^\circ$.
:::

| Số cạnh $n$ | Số tam giác $n - 2$ | Tổng các góc | Mỗi góc, nếu đều |
| --- | --- | --- | --- |
| 3 | 1 | $180^\circ$ | $60^\circ$ |
| 4 | 2 | $360^\circ$ | $90^\circ$ |
| 5 | 3 | $540^\circ$ | $108^\circ$ |
| 6 | 4 | $720^\circ$ | $120^\circ$ |
| 8 | 6 | $1080^\circ$ | $135^\circ$ |
| 10 | 8 | $1440^\circ$ | $144^\circ$ |
| 12 | 10 | $1800^\circ$ | $150^\circ$ |

## Đa giác đều

Một [[regular-polygon|đa giác đều]] có các cạnh bằng nhau và các góc bằng nhau. $n$ góc bằng nhau của nó chia đều tổng các góc, như trong @fig:asum-regular.

::: corollary cor:asum-regular-angle (Mỗi góc của một đa giác đều)
Mỗi góc trong của một đa giác đều có $n$ cạnh bằng
$$\frac{(n - 2) \times 180^\circ}{n}.$$
:::

::: figure fig:asum-regular {fig=s12-asum-regular width=0.95}
Một ngũ giác đều, một lục giác đều và một bát giác đều. Mỗi góc trong bằng $540^\circ \div 5 = 108^\circ$, $720^\circ \div 6 = 120^\circ$ và $1080^\circ \div 8 = 135^\circ$.
:::

::: example ex:asum-which-polygon (Từ góc đến đa giác)
(a) Mỗi góc trong của một đa giác đều bằng $140^\circ$. Nó có bao nhiêu cạnh?

$n$ góc có tổng bằng $140n$ độ, và chúng cũng có tổng bằng $(n - 2) \times 180$ độ. Vì vậy $180n - 360 = 140n$. Khi đó $40n = 360$ và $n = 9$. Đó là một đa giác đều có 9 cạnh.

(b) Có đa giác đều nào có các góc trong bằng $100^\circ$ không?

Phương trình tương tự cho $180n - 360 = 100n$, nên $80n = 360$ và $n = 4.5$. Một đa giác có số cạnh là một số tự nhiên. Vì vậy không có đa giác đều nào có các góc bằng $100^\circ$.
:::

::: pitfall pit:asum-n-triangles (Quá nhiều tam giác)
Ben nói rằng một lục giác có 6 đỉnh, nên nó được cắt thành 6 tam giác. Khi đó các góc của nó có tổng bằng $6 \times 180^\circ = 1080^\circ$. Điều đó sai. Các đường chéo xuất phát từ một đỉnh chỉ tạo ra $6 - 2 = 4$ tam giác, vì không có đường chéo nào đi đến chính đỉnh đó hoặc đến hai đỉnh kề nó. Nếu bạn cắt từ một điểm bên trong, bạn quả thật được 6 tam giác. Nhưng các góc quanh điểm đó có tổng bằng $360^\circ$, và chúng không phải là các góc của lục giác. Cả hai cách đều cho $720^\circ$.
:::

## Một góc chĩa vào trong

Một đa giác có một góc chĩa vào trong thì không lồi. Góc trong của nó tại góc đó lớn hơn $180^\circ$. @fig:asum-dart cho thấy một tứ giác như vậy, hình mũi tên, với một góc phản bằng $230^\circ$ tại $C$. Đường chéo từ $A$ đến $C$ nằm bên trong hình mũi tên và cắt nó thành hai tam giác. Vì vậy các góc của nó cũng có tổng bằng $360^\circ$: $40^\circ + 45^\circ + 230^\circ + 45^\circ = 360^\circ$.

::: figure fig:asum-dart {fig=s12-asum-dart width=0.4}
Một hình mũi tên: một tứ giác có một góc chĩa vào trong. Đường chéo $AC$ cắt nó thành hai tam giác, nên các góc của nó vẫn có tổng bằng $360^\circ$.
:::

Thật ra $(n - 2) \times 180^\circ$ đúng với mọi đa giác, lồi hay không lồi. Nhưng chứng minh cho mọi đa giác cần cẩn thận hơn, vì một đường chéo có thể đi ra ngoài. Ta không trình bày nó trong cuốn sách này.

::: check chk:asum-polygons
1. Hãy tìm tổng các góc của một đa giác có 7 cạnh.
2. Bốn góc của một ngũ giác là $100^\circ$, $110^\circ$, $95^\circ$ và $125^\circ$. Hãy tìm góc thứ năm.
3. Hãy tìm mỗi góc trong của một đa giác đều có 15 cạnh.
4. Có đa giác đều nào có các góc trong bằng $165^\circ$ không? Nếu có, nó có bao nhiêu cạnh?
:::
