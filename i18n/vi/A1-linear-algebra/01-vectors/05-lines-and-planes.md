---
title: Đường thẳng và mặt phẳng
source: content/A1-linear-algebra/01-vectors/05-lines-and-planes.md
source_hash: "65621d90"
translator: agent
reviewed_by: ""
---

Một chiếc thuyền xuất phát tại điểm $\mathbf{p} = (1, 3)$ và mỗi giờ di chuyển một đoạn $\mathbf{d} = (2, -1)$. Sau $t$ giờ, nó ở tại $\mathbf{p} + t\mathbf{d} = (1 + 2t, 3 - t)$. Với $t$ âm, ta thấy nó đã ở đâu trước lúc xuất phát. @fig:line-parametric đánh dấu các vị trí ứng với $t = -1, 0, 1, 2, 3$; tất cả đều nằm trên một đường thẳng.

::: figure fig:line-parametric {fig=a1-line-parametric width=0.7}
Đường thẳng qua $\mathbf{p} = (1, 3)$ theo hướng $\mathbf{d} = (2, -1)$. Các chấm là các điểm $\mathbf{p} + t\mathbf{d}$ với $t = -1, 0, 1, 2, 3$. Cũng đường thẳng này là tập nghiệm của $x + 2y = 7$.
:::

::: definition def:line (Đường thẳng)
Cho $\mathbf{p}$ và $\mathbf{d}$ là các vectơ trong $\mathbb{R}^n$ với $\mathbf{d} \neq \mathbf{0}$. **Đường thẳng** qua $\mathbf{p}$ theo hướng $\mathbf{d}$ là tập hợp
$$ \{\, \mathbf{p} + t\mathbf{d} : t \in \mathbb{R} \,\} . $$
Công thức $\mathbf{x} = \mathbf{p} + t\mathbf{d}$ là một [phương trình tham số]{.idx} của đường thẳng, với [tham số]{.idx} $t$.
:::

::: lean def:line
:::

Đường thẳng qua gốc tọa độ theo hướng $\mathbf{d}$ là $\operatorname{span}(\mathbf{d})$, như ở @sec:linear-combinations. Mọi đường thẳng khác là một bao tuyến tính được dời khỏi gốc tọa độ một đoạn $\mathbf{p}$. Một đường thẳng có nhiều phương trình tham số: điểm nào của nó cũng có thể đóng vai trò $\mathbf{p}$, và bội khác không nào của $\mathbf{d}$ cũng có thể làm hướng.

Ở phổ thông, đường thẳng của chiếc thuyền được viết bằng một phương trình. Điểm $(x, y) = (1 + 2t, 3 - t)$ thỏa mãn $x + 2y = 1 + 2t + 6 - 2t = 7$ với mọi $t$. Hãy đọc vế trái như một tích vô hướng: $x + 2y = (1, 2) \cdot (x, y)$. Vectơ $(1, 2)$ trực giao với hướng $(2, -1)$, vì $2 - 2 = 0$. Vậy phương trình nói rằng đường thẳng là tập hợp các điểm $\mathbf{x}$ thỏa mãn $(1, 2) \cdot \mathbf{x} = 7$.

## Phương trình pháp tuyến của mặt phẳng

Trong không gian, một phương trình dạng này cho một mặt phẳng. Hãy hình dung một mặt bàn và một cây bút chì dựng đứng trên đó. Mọi mũi tên nằm trên mặt bàn đều trực giao với cây bút chì. Vậy một điểm $\mathbf{x}$ nằm trên mặt phẳng qua $\mathbf{p}$ khi và chỉ khi $\mathbf{n} \cdot (\mathbf{x} - \mathbf{p}) = 0$, trong đó $\mathbf{n}$ là hướng của cây bút chì. Đây là phương trình $\mathbf{n} \cdot \mathbf{x} = c$ với số $c = \mathbf{n} \cdot \mathbf{p}$.

::: definition def:plane (Mặt phẳng)
Cho $\mathbf{n}$ là một vectơ trong $\mathbb{R}^3$ với $\mathbf{n} \neq \mathbf{0}$ và $c$ là một số thực. **Mặt phẳng** có phương trình $\mathbf{n} \cdot \mathbf{x} = c$ là tập hợp
$$ \{\, \mathbf{x} \in \mathbb{R}^3 : \mathbf{n} \cdot \mathbf{x} = c \,\} . $$
Vectơ $\mathbf{n}$ là một **vectơ pháp tuyến** của mặt phẳng, và $\mathbf{n} \cdot \mathbf{x} = c$ là một [phương trình pháp tuyến]{.idx} của mặt phẳng.
:::

::: lean def:plane
:::

Theo tọa độ, với $\mathbf{n} = (a, b, d)$, phương trình có dạng $ax + by + dz = c$. Hai điểm $\mathbf{x}$ và $\mathbf{y}$ của mặt phẳng cho $\mathbf{n} \cdot (\mathbf{x} - \mathbf{y}) = c - c = 0$: mọi mũi tên nối hai điểm của mặt phẳng đều trực giao với $\mathbf{n}$.

::: example ex:plane-three-points (Mặt phẳng qua ba điểm)
Tìm mặt phẳng qua $P = (3, 0, 0)$, $Q = (0, 2, 0)$ và $R = (0, 0, 1)$. Các mũi tên $Q - P = (-3, 2, 0)$ và $R - P = (-3, 0, 1)$ nằm trong mặt phẳng, nên một vectơ pháp tuyến $\mathbf{n} = (a, b, d)$ phải thỏa mãn
$$ -3a + 2b = 0, \qquad -3a + d = 0 . $$
Chọn $a = 2$; khi đó $b = 3$ và $d = 6$, nên $\mathbf{n} = (2, 3, 6)$. Số $c$ bằng $\mathbf{n} \cdot P = 6$. Mặt phẳng là $2x + 3y + 6z = 6$, được vẽ trên @fig:plane-normal. Kiểm tra: $Q$ cho $6$ và $R$ cho $6$.
:::

::: figure fig:plane-normal {fig=a1-plane-normal width=0.65}
Mặt phẳng $2x + 3y + 6z = 6$ qua $P = (3, 0, 0)$, $Q = (0, 2, 0)$ và $R = (0, 0, 1)$, cùng với vectơ pháp tuyến $\mathbf{n} = (2, 3, 6)$ của nó. Vectơ pháp tuyến trực giao với các mũi tên từ $P$ đến $Q$ và từ $P$ đến $R$.
:::

Mặt phẳng cũng có dạng tham số. Trong @ex:plane-three-points, mọi điểm của mặt phẳng có dạng $P + s(Q - P) + t(R - P)$ với các số thực $s$ và $t$. Tổng quát, mặt phẳng qua $\mathbf{p}$ chứa các hướng $\mathbf{a}$ và $\mathbf{b}$, trong đó không vectơ nào là bội của vectơ kia, là tập hợp các điểm $\mathbf{p} + s\mathbf{a} + t\mathbf{b}$. Để chuyển từ dạng tham số sang dạng pháp tuyến, ta cần một vectơ trực giao với cả $\mathbf{a}$ và $\mathbf{b}$; @sec:cross-product cho một công thức tính vectơ đó.

Trong $\mathbb{R}^3$, một phương trình theo $x$, $y$, $z$ mô tả một mặt phẳng, kể cả khi thiếu một biến. Phương trình $x + 2y = 7$ trong $\mathbb{R}^3$ là mặt phẳng có vectơ pháp tuyến $(1, 2, 0)$: nó dựng đứng trên đường thẳng của @fig:line-parametric, và $z$ nhận giá trị tùy ý.

## Khoảng cách từ một điểm đến một mặt phẳng

Điểm $\mathbf{q} = (1, 1, 1)$ cách mặt phẳng $2x + 3y + 6z = 6$ bao xa? Điểm gần nhất của mặt phẳng là chân đường vuông góc hạ từ $\mathbf{q}$, nên ta đi từ $\mathbf{q}$ theo vectơ pháp tuyến cho đến khi chạm mặt phẳng. Trên @fig:point-plane-distance, khoảng cách cũng là độ dài bóng của $\mathbf{q} - \mathbf{p}$ trên vectơ pháp tuyến, với $\mathbf{p}$ là một điểm của mặt phẳng.

::: proposition prop:point-plane-distance (Khoảng cách từ một điểm đến một mặt phẳng)
Cho $H$ là mặt phẳng $\mathbf{n} \cdot \mathbf{x} = c$ trong $\mathbb{R}^3$, với $\mathbf{n} \neq \mathbf{0}$, và $\mathbf{q}$ là một vectơ trong $\mathbb{R}^3$. Đặt
$$ \mathbf{f} = \mathbf{q} - \frac{\mathbf{n} \cdot \mathbf{q} - c}{\lVert \mathbf{n} \rVert^2} \, \mathbf{n} . $$
Khi đó $\mathbf{f}$ thuộc $H$, và với mọi điểm $\mathbf{x}$ của $H$,
$$ \lVert \mathbf{q} - \mathbf{x} \rVert \geq \lVert \mathbf{q} - \mathbf{f} \rVert = \frac{|\mathbf{n} \cdot \mathbf{q} - c|}{\lVert \mathbf{n} \rVert} . $$
:::

::: proof
Đặt $s = (\mathbf{n} \cdot \mathbf{q} - c) / \lVert \mathbf{n} \rVert^2$, khi đó $\mathbf{f} = \mathbf{q} - s\mathbf{n}$. Ta có $\mathbf{n} \cdot \mathbf{f} = \mathbf{n} \cdot \mathbf{q} - s\, \mathbf{n} \cdot \mathbf{n} = \mathbf{n} \cdot \mathbf{q} - (\mathbf{n} \cdot \mathbf{q} - c) = c$, nên $\mathbf{f}$ thuộc $H$. Lấy $\mathbf{x}$ thuộc $H$. Khi đó $\mathbf{n} \cdot (\mathbf{f} - \mathbf{x}) = c - c = 0$, nên $\mathbf{q} - \mathbf{f} = s\mathbf{n}$ trực giao với $\mathbf{f} - \mathbf{x}$. Theo @prop:pythagoras,
$$ \lVert \mathbf{q} - \mathbf{x} \rVert^2 = \lVert \mathbf{q} - \mathbf{f} \rVert^2 + \lVert \mathbf{f} - \mathbf{x} \rVert^2 \geq \lVert \mathbf{q} - \mathbf{f} \rVert^2 . $$
Cuối cùng, $\lVert \mathbf{q} - \mathbf{f} \rVert = |s| \, \lVert \mathbf{n} \rVert = |\mathbf{n} \cdot \mathbf{q} - c| / \lVert \mathbf{n} \rVert$ theo @prop:length-rules.
:::

Số $|\mathbf{n} \cdot \mathbf{q} - c| / \lVert \mathbf{n} \rVert$ là [khoảng cách từ một điểm đến một mặt phẳng]{.idx}, và $\mathbf{f}$ là [chân đường vuông góc]{.idx}. Chứng minh trên cho thấy $\mathbf{f}$ là điểm gần nhất duy nhất: bất đẳng thức trở thành đẳng thức chỉ khi $\mathbf{f} - \mathbf{x} = \mathbf{0}$.

::: example ex:point-plane-distance (Một khoảng cách)
Với $\mathbf{q} = (1, 1, 1)$ và mặt phẳng $2x + 3y + 6z = 6$: $\mathbf{n} \cdot \mathbf{q} = 11$ và $\lVert \mathbf{n} \rVert = \sqrt{4 + 9 + 36} = 7$, nên khoảng cách là $|11 - 6| / 7 = \tfrac57$. Chân đường vuông góc là
$$ \mathbf{f} = (1, 1, 1) - \tfrac{5}{49}(2, 3, 6) = \left( \tfrac{39}{49}, \tfrac{34}{49}, \tfrac{19}{49} \right) , $$
và quả thật $2 \cdot 39 + 3 \cdot 34 + 6 \cdot 19 = 294 = 6 \cdot 49$. Khoảng cách từ gốc tọa độ đến cùng mặt phẳng đó là $|0 - 6| / 7 = \tfrac67$.
:::

::: figure fig:point-plane-distance {fig=a1-point-plane-distance width=0.65}
Khoảng cách $\tfrac57$ từ $\mathbf{q} = (1, 1, 1)$ đến mặt phẳng $2x + 3y + 6z = 6$. Đoạn thẳng từ $\mathbf{q}$ đến chân đường vuông góc song song với $\mathbf{n}$. Độ dài của nó bằng độ dài bóng của $\mathbf{q} - \mathbf{p}$ trên $\mathbf{n}$, với điểm $\mathbf{p} = P$ của mặt phẳng.
:::

::: lean prop:point-plane-distance
:::

::: pitfall
Các số trong phương trình pháp tuyến không phải là tọa độ của một điểm thuộc mặt phẳng. Mặt phẳng $2x + 3y + 6z = 6$ không chứa $(2, 3, 6)$: vectơ đó cho $4 + 9 + 36 = 49$. Các hệ số cho một hướng, đó là vectơ pháp tuyến.
:::

::: pitfall
Đừng quên chia cho $\lVert \mathbf{n} \rVert$. Số $|\mathbf{n} \cdot \mathbf{q} - c|$ thay đổi khi bạn nhân phương trình với 2, nhưng khoảng cách thì không.
:::

::: check chk:lines-and-planes
1. Viết một phương trình tham số của đường thẳng qua $(1, 0, 2)$ và $(3, 1, 0)$.
2. Điểm $(1, 1, 1)$ có nằm trên mặt phẳng $x - 2y + z = 0$ không? Cho một vectơ pháp tuyến của mặt phẳng này.
3. Tìm khoảng cách từ gốc tọa độ đến mặt phẳng $x + 2y + 2z = 9$.
:::
