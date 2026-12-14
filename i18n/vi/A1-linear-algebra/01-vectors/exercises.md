---
title: Bài tập
source: content/A1-linear-algebra/01-vectors/exercises.md
source_hash: "48b2800f"
translator: agent
reviewed_by: ""
---

::: exercise exr:vector-arithmetic {level=1}
Cho $\mathbf{u} = (1, 2, -1)$ và $\mathbf{v} = (3, 0, 2)$. Tính $\mathbf{u} + \mathbf{v}$, $2\mathbf{u} - 3\mathbf{v}$, $\mathbf{u} \cdot \mathbf{v}$, $\lVert \mathbf{u} \rVert$ và $\lVert \mathbf{v} \rVert$.
:::

::: exercise exr:angles-given {level=1}
Tìm góc giữa hai vectơ trong mỗi cặp sau.

1. $(1, 1, 0)$ và $(0, 1, 1)$.
2. $(1, 2)$ và $(-2, 1)$.
3. $(2, -1)$ và $(-4, 2)$.
:::

::: exercise exr:unit-vectors {level=1}
1. Tìm vectơ đơn vị theo hướng của $(3, 4, 12)$.
2. Tìm vectơ có độ dài 2 và ngược hướng với $(1, -2, 2)$.
:::

::: exercise exr:combination-2d {level=1}
Viết $(5, 3)$ và $(0, 7)$ thành tổ hợp tuyến tính của $(1, 2)$ và $(3, -1)$. Vẽ cả hai tổ hợp thành các lộ trình mũi tên.
:::

::: exercise exr:line-plane-equations {level=1}
1. Viết một phương trình tham số của đường thẳng qua $(2, -1, 3)$ và $(4, 0, 1)$.
2. Viết phương trình pháp tuyến của mặt phẳng qua $(1, 0, 2)$ có vectơ pháp tuyến $(3, -1, 4)$.
:::

::: exercise exr:cross-compute {level=1}
Tính $(1, 2, 3) \times (4, 5, 6)$. Kiểm tra rằng kết quả trực giao với cả hai thừa số, và tìm diện tích hình bình hành dựng trên $(1, 2, 3)$ và $(4, 5, 6)$.
:::

::: exercise exr:plane-through-points {level=2}
Tìm phương trình pháp tuyến của mặt phẳng qua $(1, 0, 0)$, $(0, 1, 0)$ và $(1, 1, 1)$. Điểm $(2, 3, 4)$ có nằm trên mặt phẳng này không?
:::

::: exercise exr:distances {level=2}
1. Tìm khoảng cách từ điểm $(2, 1, 3)$ đến mặt phẳng $x + y - z = 1$.
2. Hai mặt phẳng $x + 2y + 2z = 3$ và $x + 2y + 2z = 12$ có cùng vectơ pháp tuyến. Tìm khoảng cách giữa chúng.
:::

::: exercise exr:span-a-plane {level=2}
Với số $h$ nào thì ba vectơ $(1, 2, 0)$, $(0, 1, 1)$ và $(2, h, 1)$ cùng nằm trong một mặt phẳng qua gốc tọa độ? Với giá trị $h$ đó, hãy viết $(2, h, 1)$ thành tổ hợp tuyến tính của hai vectơ còn lại.
:::

::: exercise exr:point-line-distance {level=2}
Tìm điểm trên đường thẳng $\{\, t(1, 2) : t \in \mathbb{R} \,\}$ gần $(4, 1)$ nhất, và khoảng cách từ $(4, 1)$ đến đường thẳng. Vẽ hình.
:::

::: exercise exr:triangle-equality-case {level=2}
Cho $\mathbf{u}$ và $\mathbf{v}$ là các vectơ trong $\mathbb{R}^n$. Chứng minh rằng $\lVert \mathbf{u} + \mathbf{v} \rVert = \lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$ khi và chỉ khi một trong hai vectơ bằng $c$ lần vectơ kia với $c \geq 0$.
:::

::: exercise exr:rhombus-diagonals {level=2}
Cho $\mathbf{u}$ và $\mathbf{v}$ là các cạnh của một hình bình hành, khi đó hai đường chéo của nó là $\mathbf{u} + \mathbf{v}$ và $\mathbf{u} - \mathbf{v}$. Chứng minh rằng hai đường chéo trực giao khi và chỉ khi $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$, tức là khi hình bình hành là hình thoi.
:::

::: exercise exr:cs-discriminant {level=3 lean=true}
Hãy đưa ra một chứng minh thứ hai cho @thm:cauchy-schwarz. Với các vectơ $\mathbf{u}$ và $\mathbf{v}$ trong $\mathbb{R}^n$ và $\mathbf{v} \neq \mathbf{0}$, xét hàm số $f(t) = \lVert \mathbf{u} + t\mathbf{v} \rVert^2$ của biến thực $t$. Viết $f(t)$ thành một tam thức bậc hai theo $t$, và dùng tính chất $f(t) \geq 0$ với mọi $t$.
:::

::: exercise exr:parallelogram-norms {level=3}
1. Chứng minh rằng $\mathbf{u} \cdot \mathbf{v} = \tfrac14 \left( \lVert \mathbf{u} + \mathbf{v} \rVert^2 - \lVert \mathbf{u} - \mathbf{v} \rVert^2 \right)$ với mọi $\mathbf{u}$, $\mathbf{v}$ trong $\mathbb{R}^n$. Vậy độ dài xác định tích vô hướng.
2. Các hàm số $N_1(x, y) = |x| + |y|$ và $N_\infty(x, y) = \max(|x|, |y|)$ cũng đo một kiểu kích thước của vectơ trong $\mathbb{R}^2$. Chứng tỏ rằng không hàm nào trong hai hàm này thỏa mãn đẳng thức hình bình hành của @prop:parallelogram-law.
3. Cho $N$ là một hàm số từ $\mathbb{R}^2$ vào tập các số $\geq 0$ thỏa mãn $N(\mathbf{u} + \mathbf{v})^2 + N(\mathbf{u} - \mathbf{v})^2 = 2N(\mathbf{u})^2 + 2N(\mathbf{v})^2$ với mọi $\mathbf{u}$, $\mathbf{v}$. Định nghĩa $\langle \mathbf{u}, \mathbf{v} \rangle = \tfrac14 \left( N(\mathbf{u} + \mathbf{v})^2 - N(\mathbf{u} - \mathbf{v})^2 \right)$. Chứng minh rằng $N(\mathbf{0}) = 0$, rằng $\langle \mathbf{u}, \mathbf{v} \rangle = \langle \mathbf{v}, \mathbf{u} \rangle$, rằng $\langle \mathbf{u}, \mathbf{u} \rangle = N(\mathbf{u})^2$, và rằng $\langle \mathbf{u} + \mathbf{w}, \mathbf{v} \rangle + \langle \mathbf{u} - \mathbf{w}, \mathbf{v} \rangle = 2\langle \mathbf{u}, \mathbf{v} \rangle$.
:::

::: exercise exr:lagrange-cs {level=3}
Dùng đồng nhất thức Lagrange, tức phần 2 của @prop:cross-orthogonal, để đưa ra một chứng minh thứ hai cho @thm:cauchy-schwarz với các vectơ trong $\mathbb{R}^3$, kể cả trường hợp đẳng thức.
:::

::: exercise exr:double-cross {level=3}
Cho $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ là các vectơ trong $\mathbb{R}^3$.

1. Chứng minh rằng $\mathbf{u} \times (\mathbf{v} \times \mathbf{w}) = (\mathbf{u} \cdot \mathbf{w})\mathbf{v} - (\mathbf{u} \cdot \mathbf{v})\mathbf{w}$.
2. Suy ra $\mathbf{u} \times (\mathbf{v} \times \mathbf{w}) + \mathbf{v} \times (\mathbf{w} \times \mathbf{u}) + \mathbf{w} \times (\mathbf{u} \times \mathbf{v}) = \mathbf{0}$.
3. Dùng phần 1 để giải thích ví dụ về tính không kết hợp ở @sec:cross-product.
:::

::: exercise exr:cube-diagonals {level=4 source=hefferon2020}
Hình lập phương $[-1, 1]^n$ trong $\mathbb{R}^n$ có $2^n$ đỉnh, đó là các vectơ có mọi thành phần bằng $1$ hoặc $-1$. Một đường chéo chính nối một đỉnh $\mathbf{c}$ với đỉnh đối diện $-\mathbf{c}$.

1. Tìm mọi góc có thể có giữa hai đường chéo chính, dưới dạng hàm số của $n$.
2. Chứng minh rằng có hai đường chéo chính trực giao với nhau khi và chỉ khi $n$ chẵn.
3. Tìm giới hạn, khi $n$ tăng, của góc khác không nhỏ nhất giữa hai đường chéo chính, và của góc giữa một đường chéo chính với một cạnh.
:::

::: exercise exr:heron {level=4 source=heath1921}
Một tam giác có các cạnh dài $a$, $b$, $c$ và diện tích $A$. Đặt một đỉnh tại gốc tọa độ và hai đỉnh còn lại tại $\mathbf{u}$ và $\mathbf{v}$ trong $\mathbb{R}^3$, với $\lVert \mathbf{u} \rVert = a$, $\lVert \mathbf{v} \rVert = b$ và $\lVert \mathbf{u} - \mathbf{v} \rVert = c$. Dùng @prop:cross-orthogonal để chứng minh công thức Heron
$$ 16A^2 = (a + b + c)(-a + b + c)(a - b + c)(a + b - c) . $$
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao hai vectơ $(1, 2)$ và $(2, 4)$ không đến được mọi điểm của mặt phẳng, còn $(1, 2)$ và $(2, 3)$ thì đến được. Hãy dùng hình vẽ, không dùng công thức.
- Thảo luận với một người cùng học: trong $\mathbb{R}^{100}$ bạn không vẽ được góc. Vì sao góc giữa hai vectơ vẫn có nghĩa ở đó, và cần định lý nào của chương này để nó có nghĩa?
- Giảng giải tích vô hướng cho một người khác bằng lời của bạn, như “một độ dài nhân với một cái bóng”. Sau đó nhờ họ tính tích vô hướng của hai danh sách mua hàng với một bảng giá, rồi cùng bàn xem con số đó có nghĩa là gì.
- Một dự án nhỏ: viết một chương trình đọc hai danh sách số có cùng độ dài và in ra tích vô hướng, độ dài của chúng và góc giữa chúng. Áp dụng chương trình cho hai dòng của một bảng số liệu mà bạn quan tâm, chẳng hạn số bước chân mỗi ngày hay điểm số của hai tuần, rồi chia sẻ kết quả với người khác.
