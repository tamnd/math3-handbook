---
title: Lời giải
source: content/S23-vectors-and-complex-numbers/04-lines/solutions.md
source_hash: "2f72287f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vector-equation
1. $\mathbf{r} = (1, -2) + t(3, 5)$. Giá trị $t = -1$ cho điểm $(-2, -7)$.
2. Với vectơ chỉ phương $(2, 0) - (0, 4) = (2, -4)$: $x = 2t$ và $y = 4 - 4t$. Điểm $(1, 2)$ ứng với $t = \tfrac{1}{2}$.
3. Có. $(-2, 2) = -2(1, -1)$, và $(3, -1) = (1, 1) + 2(1, -1)$, nên áp dụng được @prop:line-same-line.
4. $2\sqrt{5} \approx 4.47$ km, vì $t$ chạy từ 0 đến 2 và $\lVert \mathbf{d} \rVert = \sqrt{5}$.
:::

::: answer chk:normal-vector
1. Một vectơ pháp tuyến là $(5, -2)$, và một vectơ chỉ phương là $(2, 5)$.
2. Một vectơ pháp tuyến là $(3, -1)$, và $c = (3, -1) \cdot (2, -1) = 7$. Vậy đường thẳng là $3x - y = 7$.
3. Song song. Đường thẳng thứ hai có pháp tuyến $(3, -2)$, nên có vectơ chỉ phương $(2, 3)$. Điểm $(0, 0)$ không nằm trên đường thẳng thứ hai, nên hai đường thẳng không trùng nhau.
4. Các vectơ chỉ phương $(1, 1)$ và $(1, 0)$: $\cos\theta = 1 / \sqrt{2}$, nên $\theta = 45^\circ$.
:::

::: answer chk:intersections
1. $t = 4 - s$ và $t = s$, nên $t = s = 2$, và giao điểm là $(2, 2)$.
2. Không. Các vectơ chỉ phương cùng phương, vì $(-4, 2) = -2(2, -1)$. Điểm $(0, 3)$ không nằm trên đường thẳng thứ nhất: $x = 0$ đòi hỏi $t = -\tfrac{1}{2}$, và khi đó $y = \tfrac{1}{2}$.
3. Thay $x = t$ và $y = 2 + t$ vào phương trình: $t + 6 + 3t = 10$, nên $t = 1$, và giao điểm là $(1, 3)$.
:::

::: answer chk:distance
1. $|4 \cdot 2 - 3 \cdot 3 - 5| / 5 = 6/5$.
2. $t_0 = (1, 2) \cdot (0, 5) / 5 = 2$, nên $F = (2, 4)$. Kiểm tra: $(0, 5) - (2, 4) = (-2, 1)$ vuông góc với $(1, 2)$.
3. $P$ nằm trên đường thẳng.
:::

## Bài tập

::: solution exr:line-points-on
(a) $(2, -1)$, $(5, 1)$ và $(-4, -5)$.

(b) $(8, 3)$: từ $2 + 3t = 8$ ta được $t = 2$, và khi đó $-1 + 2 \cdot 2 = 3$. Vậy $(8, 3)$ nằm trên $\ell$. $(5, 2)$: từ $2 + 3t = 5$ ta được $t = 1$, và khi đó $y = 1 \ne 2$. Vậy $(5, 2)$ không nằm trên $\ell$.
:::

::: solution exr:line-through-two
$\mathbf{b} - \mathbf{a} = (2, -6)$, nên $\mathbf{r} = (1, 4) + t(2, -6)$, tức là $x = 1 + 2t$ và $y = 4 - 6t$. Trung điểm ứng với $t = \tfrac{1}{2}$; đó là điểm $(2, 1)$. Giá trị $t = 2$ cho điểm $(5, -8)$.
:::

::: solution exr:line-normal-read
Một vectơ pháp tuyến là $(2, -5)$. Một vectơ chỉ phương là $(5, 2)$, vì $(2, -5) \cdot (5, 2) = 0$. Điểm $(1, -1)$ nằm trên đường thẳng, vì $2 + 5 = 7$. Vậy $\mathbf{r} = (1, -1) + t(5, 2)$. Theo @prop:line-same-line, các đáp án khác cũng có thể đúng.
:::

::: solution exr:line-to-normal-form
(a) Một vectơ pháp tuyến là $(1, 3)$, và $c = (1, 3) \cdot (1, 2) = 7$: đường thẳng là $x + 3y = 7$.

(b) Một vectơ pháp tuyến là $(4, -1)$, và $c = (4, -1) \cdot (0, -2) = 2$: đường thẳng là $4x - y = 2$.
:::

::: solution exr:line-parallel-perp
Các vectơ chỉ phương: $\ell_1$ có $(2, 3)$; $\ell_2$ có pháp tuyến $(3, -2)$, nên có vectơ chỉ phương $(2, 3)$; $\ell_3$ có $(-3, 2)$; $\ell_4$ có pháp tuyến $(2, 3)$, nên có vectơ chỉ phương $(-3, 2)$. Vậy $\ell_1$ và $\ell_2$ song song, và $\ell_3$ và $\ell_4$ song song. Vì $(2, 3) \cdot (-3, 2) = 0$, mỗi đường thẳng $\ell_1$, $\ell_2$ vuông góc với mỗi đường thẳng $\ell_3$, $\ell_4$. Không có hai đường thẳng nào trùng nhau: $(0, 1)$ không nằm trên $\ell_2$, và $(4, 0)$ không nằm trên $\ell_4$.
:::

::: solution exr:line-distance-compute
(a) $|5 - 24 - 6| / \sqrt{25 + 144} = 25 / 13$.

(b) $|0 + 0 - 4| / \sqrt{2} = 4 / \sqrt{2} = 2\sqrt{2}$.
:::

::: solution exr:line-meet-compute
Các phương trình là $1 + t = s$ và $2t = 5 - s$. Khi đó $2t = 5 - 1 - t$, nên $t = \tfrac{4}{3}$ và $s = \tfrac{7}{3}$. Giao điểm là $(1, 0) + \tfrac{4}{3}(1, 2) = (\tfrac{7}{3}, \tfrac{8}{3})$. Kiểm tra: $(0, 5) + \tfrac{7}{3}(1, -1) = (\tfrac{7}{3}, \tfrac{8}{3})$.
:::

::: solution exr:line-same-or-not
(a) Vectơ chỉ phương $(-4, 2) = -2(2, -1)$ cùng phương, và $(5, -1) = (1, 1) + 2(2, -1)$ nằm trên $\ell$. Theo @prop:line-same-line, đường thẳng này chính là $\ell$.

(b) Vectơ chỉ phương cùng phương. Điểm $(3, 1)$ không nằm trên $\ell$: $x = 3$ đòi hỏi $t = 1$, và khi đó $y = 0$. Vậy đường thẳng này song song với $\ell$ và không trùng với nó.

(c) Các vectơ chỉ phương $(2, -1)$ và $(1, 1)$ không cùng phương, nên hai đường thẳng cắt nhau tại một điểm. Từ $1 + 2t = 3 + s$ và $1 - t = 1 + s$ ta được $s = -t$ và $t = \tfrac{2}{3}$. Giao điểm là $(\tfrac{7}{3}, \tfrac{1}{3})$.
:::

::: solution exr:line-angle-compute
Giả sử hai đường thẳng có các pháp tuyến $\mathbf{n}$ và $\mathbf{m}$. Khi đó $\mathbf{d} = (-n_2, n_1)$ và $\mathbf{e} = (-m_2, m_1)$ là các vectơ chỉ phương, với $\lVert \mathbf{d} \rVert = \lVert \mathbf{n} \rVert$, $\lVert \mathbf{e} \rVert = \lVert \mathbf{m} \rVert$ và $\mathbf{d} \cdot \mathbf{e} = n_2 m_2 + n_1 m_1 = \mathbf{n} \cdot \mathbf{m}$. Vậy @eq:line-angle cho cùng một giá trị $\cos\theta$ khi dùng các pháp tuyến cũng như khi dùng các vectơ chỉ phương.

Với hai đường thẳng đã cho, $\mathbf{n} = (1, -2)$ và $\mathbf{m} = (3, 1)$, nên $\cos\theta = |3 - 2| / (\sqrt{5}\,\sqrt{10}) = 1 / \sqrt{50} \approx 0.141$ và $\theta \approx 81.9^\circ$.
:::

::: solution exr:line-ship-speed
(a) Lúc 14:30, $t = 2.5$: $(2, -1) + 2.5(3, 4) = (9.5, 9)$.

(b) $\lVert (3, 4) \rVert = 5$, nên tốc độ là 5 km/h.

(c) $-1 + 4t = 11$ cho $t = 3$, nên tàu đến bờ lúc 15:00, tại điểm $(11, 11)$.

(d) Vectơ đơn vị $\tfrac{1}{5}(3, 4) = (0.6, 0.8)$ cho $\mathbf{r} = (2, -1) + s(0.6, 0.8)$, trong đó $s$ là quãng đường tính bằng km kể từ điểm xuất phát.
:::

::: solution exr:line-foot-compute
Ở đây $\mathbf{p} - \mathbf{a} = (5, -1)$ và $\mathbf{d} = (1, 1)$, nên $t_0 = 4 / 2 = 2$ và $F = (2, 3)$. Khi đó $\overrightarrow{FP} = (3, -3)$, vuông góc với $(1, 1)$, và $PF = \sqrt{18} = 3\sqrt{2}$. Dùng công thức: một pháp tuyến là $(1, -1)$, và $c = (1, -1) \cdot (0, 1) = -1$, nên đường thẳng là $x - y = -1$. Khoảng cách là $|5 - 0 + 1| / \sqrt{2} = 6 / \sqrt{2} = 3\sqrt{2}$.
:::

::: solution exr:line-parallel-distance
(a) Điểm $(2, -1)$ nằm trên đường thẳng thứ nhất, vì $6 - 4 = 2$. Khoảng cách từ nó đến đường thẳng thứ hai là $|6 - 4 - 17| / 5 = 3$.

(b) Cho $P$ là một điểm của đường thẳng thứ nhất, khi đó $\mathbf{n} \cdot \mathbf{p} = c_1$. Theo @thm:distance-point-line, khoảng cách từ điểm này đến đường thẳng thứ hai là $|\mathbf{n} \cdot \mathbf{p} - c_2| / \lVert \mathbf{n} \rVert = |c_1 - c_2| / \lVert \mathbf{n} \rVert$, và số này như nhau với mọi điểm $P$.
:::

::: solution exr:line-reflect
Theo @exr:line-foot-compute, đường thẳng $x - y = -1$ chính là đường thẳng của bài tập đó, và chân đường vuông góc hạ từ $P$ là $F = (2, 3)$. Khi đó $\overrightarrow{FP} = (3, -3)$, và $\mathbf{p}' = \mathbf{f} - (3, -3) = (-1, 6)$. Kiểm tra: $-1 - 6 = -7$, nên $P'$ nằm ở phía bên kia, cách đường thẳng một khoảng $|-7 + 1| / \sqrt{2} = 3\sqrt{2}$.
:::

::: hint exr:line-two-ships
Ở câu (a), dùng hai tham số khác nhau cho hai đường đi. Ở câu (c), xét vectơ đi từ tàu 1 đến tàu 2 tại thời điểm $t$. Vectơ này bằng $\mathbf{w}_0 + t\mathbf{v}$ với hai vectơ cố định, nên điểm cuối của nó chạy trên một đường thẳng, và bạn cần tìm điểm của đường thẳng đó gần gốc tọa độ nhất.
:::

::: solution exr:line-two-ships
(a) Giải $(3t, t) = (6 + s, -2 + 3s)$. Thành phần thứ hai cho $t = -2 + 3s$, và thành phần thứ nhất cho $3(-2 + 3s) = 6 + s$, nên $s = \tfrac{3}{2}$ và $t = \tfrac{5}{2}$. Hai đường đi cắt nhau tại $(7.5, 2.5)$.

(b) Không. Tàu 1 đến chỗ giao nhau lúc 14:30, còn tàu 2 đến đó lúc 13:30.

(c) Vectơ đi từ tàu 1 đến tàu 2 là $(6, -2) + t(-2, 2)$. Theo @prop:line-foot với $\mathbf{a} = (6, -2)$, $\mathbf{d} = (-2, 2)$ và $\mathbf{p} = \mathbf{0}$, thời điểm gần nhau nhất là $t_0 = (-2, 2) \cdot (-6, 2) / 8 = 16/8 = 2$. Lúc 14:00 hai tàu ở $(6, 2)$ và $(8, 4)$, cách nhau $\lVert (2, 2) \rVert = 2\sqrt{2} \approx 2.83$ km.
:::

::: hint exr:line-bisectors
Viết trục $x$ dưới dạng $0x + 1y = 0$ và cho hai khoảng cách theo @thm:distance-point-line bằng nhau. Phương trình $|u| = |v|$ có nghĩa là $u = v$ hoặc $u = -v$.
:::

::: solution exr:line-bisectors
Điểm $(x, y)$ cách đường thẳng thứ nhất một khoảng $|3x + 4y - 12| / 5$ và cách trục $x$ một khoảng $|y|$. Hai khoảng cách bằng nhau khi $3x + 4y - 12 = 5y$ hoặc $3x + 4y - 12 = -5y$, tức là trên đường thẳng $3x - y = 12$ hoặc trên đường thẳng $x + 3y = 4$. Các pháp tuyến $(3, -1)$ và $(1, 3)$ có tích vô hướng $3 - 3 = 0$, nên hai đường thẳng này vuông góc. Chúng cắt nhau tại $(4, 0)$, cũng là giao điểm của hai đường thẳng đã cho.
:::

::: hint exr:line-triangle-area
Ở câu (b), đường thẳng $AB$ có pháp tuyến $(u_2, -u_1)$. Dùng @eq:distance-point-line dưới dạng $|\mathbf{n} \cdot (\mathbf{c} - \mathbf{a})| / \lVert \mathbf{n} \rVert$.
:::

::: solution exr:line-triangle-area
(a) $\overrightarrow{AB} = (4, 1)$, nên $AB = \sqrt{17}$. Một pháp tuyến của đường thẳng $AB$ là $(1, -4)$, và $c = 1 - 4 = -3$, nên đường thẳng là $x - 4y = -3$. Khoảng cách từ $C$ là $|2 - 24 + 3| / \sqrt{17} = 19 / \sqrt{17}$. Diện tích là $\tfrac{1}{2} \sqrt{17} \cdot 19 / \sqrt{17} = \tfrac{19}{2}$.

(b) Với $\mathbf{n} = (u_2, -u_1)$, có $\lVert \mathbf{n} \rVert = \lVert \overrightarrow{AB} \rVert$, chiều cao hạ từ $C$ là $|u_2 v_1 - u_1 v_2| / \lVert \overrightarrow{AB} \rVert$. Diện tích bằng nửa tích của đáy với chiều cao, tức là $\tfrac{1}{2}|u_1 v_2 - u_2 v_1|$. Với câu (a), $u = (4, 1)$ và $v = (1, 5)$ cho $\tfrac{1}{2}|20 - 1| = \tfrac{19}{2}$.
:::

::: hint exr:line-sides
Đoạn thẳng $PQ$ là $\mathbf{r} = \mathbf{p} + t(\mathbf{q} - \mathbf{p})$ với $0 \le t \le 1$. Chứng minh rằng $g(t) = \mathbf{n} \cdot \mathbf{r} - c$ bằng $(1 - t)g(0) + t\,g(1)$.
:::

::: solution exr:line-sides
Theo gợi ý, $g(t) = \mathbf{n} \cdot \mathbf{p} - c + t\,\mathbf{n} \cdot (\mathbf{q} - \mathbf{p}) = (1 - t)g(0) + t\,g(1)$, trong đó $g(0) = \mathbf{n} \cdot \mathbf{p} - c$ và $g(1) = \mathbf{n} \cdot \mathbf{q} - c$. Cả hai số này đều khác 0, vì $P$ và $Q$ không nằm trên $\ell$. Nếu chúng cùng dấu thì với $0 \le t \le 1$, số $g(t)$ là tổng của hai số hạng, mỗi số hạng bằng 0 hoặc có dấu đó, và không phải cả hai đều bằng 0. Vậy $g(t) \ne 0$, và đoạn thẳng không cắt $\ell$. Nếu chúng trái dấu thì $t = g(0) / (g(0) - g(1))$ nằm giữa 0 và 1 và cho $g(t) = 0$. Vậy đoạn thẳng cắt $\ell$.
:::

::: hint exr:line-perp-bisector
$PA = PB$ có nghĩa là $\lVert \mathbf{r} - \mathbf{a} \rVert^2 = \lVert \mathbf{r} - \mathbf{b} \rVert^2$. Khai triển hai vế bằng các quy tắc của tích vô hướng.
:::

::: solution exr:line-perp-bisector
Khai triển, ta được $\mathbf{r} \cdot \mathbf{r} - 2\mathbf{a} \cdot \mathbf{r} + \mathbf{a} \cdot \mathbf{a} = \mathbf{r} \cdot \mathbf{r} - 2\mathbf{b} \cdot \mathbf{r} + \mathbf{b} \cdot \mathbf{b}$, tức là $2(\mathbf{b} - \mathbf{a}) \cdot \mathbf{r} = \lVert \mathbf{b} \rVert^2 - \lVert \mathbf{a} \rVert^2$. Vì $\mathbf{b} - \mathbf{a} \ne \mathbf{0}$, theo @prop:line-normal-equation đây là một đường thẳng có pháp tuyến $\mathbf{b} - \mathbf{a}$, nên nó vuông góc với $AB$. Trung điểm $\tfrac{1}{2}(\mathbf{a} + \mathbf{b})$ thỏa mãn phương trình, vì $(\mathbf{b} - \mathbf{a}) \cdot (\mathbf{a} + \mathbf{b}) = \lVert \mathbf{b} \rVert^2 - \lVert \mathbf{a} \rVert^2$. Với $A = (1, 2)$ và $B = (5, 4)$: $2(4x + 2y) = 41 - 5$, tức là $2x + y = 9$. Trung điểm $(3, 3)$ nằm trên đường thẳng này.
:::

::: hint exr:bisectors-meet
Dùng các phương trình của @exr:line-perp-bisector cho các cạnh $AB$ và $BC$. Hai đường thẳng này không song song, nên chúng cắt nhau tại một điểm $M$. Cộng hai phương trình, rồi so sánh tổng với phương trình ứng với cạnh $CA$.
:::
