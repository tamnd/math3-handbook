---
title: Nhận biết hình từ độ dài
source: content/S12-geometry-and-transformations/10-distance-in-the-plane/04-dist-shapes.md
source_hash: "338a27e1"
translator: agent
reviewed_by: ""
---

Với công thức khoảng cách, bạn có thể tìm mọi cạnh của một hình từ tọa độ các đỉnh của nó. Sau đó các định lý của những chương trước cho bạn biết hình đó thuộc loại nào. Thường thì bạn không cần các căn: bình phương của các độ dài là đủ.

## Một góc vuông không cần thước đo góc

Theo định lý Pythagore đảo (@thm:pyth-converse), một tam giác có $AB^2 + BC^2 = AC^2$ thì có một góc vuông tại $B$. Bình phương của các cạnh đến thẳng từ công thức khoảng cách, không cần căn nào.

::: example ex:dist-right-test (Có góc vuông không?)
Chỉ ra rằng tam giác có các đỉnh $A(-1, 0)$, $B(3, 2)$ và $C(1, 6)$ có một góc vuông, và nó là tam giác cân. Tìm diện tích của nó.

Lời giải. Tìm bình phương của ba cạnh.
$$
AB^2 = 4^2 + 2^2 = 20, \qquad BC^2 = (-2)^2 + 4^2 = 20, \qquad AC^2 = 2^2 + 6^2 = 40 .
$$
Vì $20 + 20 = 40$, góc đối diện $AC$ là một góc vuông theo @thm:pyth-converse. Đó là góc tại $B$. Vì $AB^2 = BC^2$, các cạnh $AB$ và $BC$ bằng nhau theo @thm:sqr-one-root, nên tam giác là tam giác cân. Các cạnh góc vuông $AB$ và $BC$ vuông góc với nhau, nên diện tích là $\frac{1}{2} \cdot AB \cdot BC = \frac{1}{2} \cdot 20 = 10$. @fig:dist-right-test vẽ tam giác.
:::

::: figure fig:dist-right-test {fig=s12-dist-right-test width=0.4}
Tam giác $A(-1, 0)$, $B(3, 2)$, $C(1, 6)$. Bình phương của các cạnh là 20, 20 và 40, nên góc tại $B$ là một góc vuông và $AB = BC$.
:::

Trong ví dụ, tích $AB \cdot BC$ bằng $\sqrt{20} \cdot \sqrt{20} = 20$. Bạn có thể kiểm tra bằng một hình chữ nhật bao quanh tam giác. Hình chữ nhật từ $(-1, 0)$ đến $(3, 6)$ có diện tích 24, và ba tam giác vuông bên ngoài $ABC$ có diện tích 4, 4 và 6. Vậy diện tích của $ABC$ là $24 - 14 = 10$.

## Các điểm cách đều

Theo @thm:cng-equidistant của Chương 5, các điểm cách đều $A$ và $B$ là các điểm của đường trung trực của $AB$. Với tọa độ, bạn có thể tìm những điểm như vậy bằng một phương trình.

::: example ex:dist-equal (Một điểm trên trục)
Tìm điểm $P$ trên trục $x$ cách đều $A(1, 3)$ và $B(5, 1)$.

Lời giải. Viết $P(x, 0)$. Điều kiện $PA = PB$ giống như $PA^2 = PB^2$, vì cả hai độ dài đều dương. Vậy
$$
(x - 1)^2 + 3^2 = (x - 5)^2 + 1^2 .
$$
Khai triển: $x^2 - 2x + 1 + 9 = x^2 - 10x + 25 + 1$. Các số hạng $x^2$ ở hai vế triệt tiêu nhau, và $8x = 16$. Vậy $x = 2$ và $P = (2, 0)$. Kiểm tra: $PA^2 = 1 + 9 = 10$ và $PB^2 = 9 + 1 = 10$.
:::

Các bình phương $x^2$ luôn triệt tiêu nhau trong một phương trình như vậy. Đây là lý do các điểm cách đều hai điểm tạo thành một đường thẳng.

## Đỉnh thứ tư của một hình bình hành

Trong một hình bình hành, hai đường chéo cắt nhau tại trung điểm của mỗi đường (@thm:cng-parallelogram). Vậy hai đường chéo có cùng trung điểm. Với công thức trung điểm, sự kiện này cho đỉnh thứ tư.

::: example ex:dist-parallelogram (Đỉnh thứ tư)
Các điểm $A(-2, -1)$, $B(3, 0)$ và $D(0, 3)$ là ba đỉnh của một hình bình hành $ABCD$. Tìm đỉnh $C$.

Lời giải. Đường chéo $BD$ có trung điểm $M\left(\frac{3 + 0}{2}, \frac{0 + 3}{2}\right) = M(1.5, 1.5)$. Đường chéo $AC$ phải có cùng trung điểm. Vậy $C$ là đầu mút kia của đoạn thẳng từ $A$ đi qua $M$, như trong @ex:dist-other-end và @fig:dist-parallelogram:
$$
C = (2 \cdot 1.5 - (-2), \ 2 \cdot 1.5 - (-1)) = (5, 4) .
$$
Kiểm tra đáp số. Từ $A$ đến $B$, bạn đi 5 sang phải và 1 lên trên. Từ $D$ đến $C$, bạn cũng đi 5 sang phải và 1 lên trên. Vậy $DC$ là ảnh của $AB$ qua một phép tịnh tiến, và hai cạnh này bằng nhau và song song. Theo @prop:cng-para-test, $ABCD$ là một hình bình hành. Các độ dài khớp nhau: $AB^2 = DC^2 = 26$ và $AD^2 = BC^2 = 4 + 16 = 20$.
:::

::: figure fig:dist-parallelogram {fig=s12-dist-parallelogram width=0.5}
Hình bình hành có các đỉnh $A(-2, -1)$, $B(3, 0)$, $C(5, 4)$ và $D(0, 3)$. Các đường chéo $AC$ và $BD$ có cùng trung điểm $M(1.5, 1.5)$.
:::

Thứ tự của các chữ cái là quan trọng. Nếu ba đỉnh là $A$, $B$ và $C$ với $B$ ở giữa thì đỉnh còn thiếu nằm đối diện $B$, và bạn dùng trung điểm của $AC$.

::: check chk:dist-shapes
1. Tam giác có các đỉnh $(0, 0)$, $(4, 1)$ và $(3, 5)$ có một góc vuông không? Dùng bình phương của các cạnh.
2. Chỉ ra rằng tam giác có các đỉnh $(1, 1)$, $(7, 1)$ và $(4, 5)$ là tam giác cân.
3. Các điểm $P(1, 1)$, $Q(4, 2)$ và $S(2, 5)$ là ba đỉnh của một hình bình hành $PQRS$. Tìm $R$.
:::
