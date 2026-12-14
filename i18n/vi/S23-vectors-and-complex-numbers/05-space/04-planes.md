---
title: Mặt phẳng
source: content/S23-vectors-and-complex-numbers/05-space/04-planes.md
source_hash: "ecfb354b"
translator: agent
reviewed_by: ""
---

Một người thợ dùng dây dọi để kiểm tra mặt bàn có nằm ngang hay không. Mặt bàn nằm ngang khi sợi dây dọi vuông góc với nó. Đây là ý tưởng của Mục 2 trong Chương 4, nâng lên một chiều. Ở đó, một điểm và một vectơ pháp tuyến xác định một đường thẳng trong mặt phẳng. Ở đây, một điểm và một vectơ pháp tuyến xác định một mặt phẳng trong không gian.

## Phương trình của mặt phẳng

Từ hình học, ta lấy một sự kiện. Cho $A$ là một điểm và $\mathbf{n}$ là một vectơ khác vectơ không. Các điểm $P$ có $\overrightarrow{AP}$ vuông góc với $\mathbf{n}$, cùng với $A$, tạo thành một [[plane>|mặt phẳng]]: mặt phẳng đi qua $A$ và vuông góc với $\mathbf{n}$. Ta gọi $\mathbf{n}$ là một [[normal-vector>|vectơ pháp tuyến]] của mặt phẳng. Một dây dọi đặt theo $\mathbf{n}$ qua $A$ thì vuông góc với mọi đường thẳng của mặt phẳng đi qua $A$.

::: proposition prop:space-plane-equation (Phương trình của mặt phẳng)
Cho $A$ là một điểm và $\mathbf{n} = (n_1, n_2, n_3)$ là một vectơ khác vectơ không. Điểm $P$ nằm trên mặt phẳng đi qua $A$ có vectơ pháp tuyến $\mathbf{n}$ khi và chỉ khi
$$ \mathbf{n} \cdot (\mathbf{p} - \mathbf{a}) = 0. $$ {#eq:space-plane}
Với $\mathbf{p} = (x, y, z)$ và $c = \mathbf{n} \cdot \mathbf{a}$, đây là phương trình $n_1 x + n_2 y + n_3 z = c$. Ngược lại, với mỗi $\mathbf{n}$ khác vectơ không và mỗi số $c$, các điểm có $n_1 x + n_2 y + n_3 z = c$ tạo thành một mặt phẳng có vectơ pháp tuyến $\mathbf{n}$.
:::

::: proof
Phần thứ nhất chính là sự kiện hình học nói trên: theo @prop:space-angle, $\overrightarrow{AP} = \mathbf{p} - \mathbf{a}$ vuông góc với $\mathbf{n}$ khi và chỉ khi tích vô hướng bằng $0$, và với $P = A$ tích vô hướng cũng bằng $0$. Viết theo thành phần, $\mathbf{n} \cdot \mathbf{p} = n_1 x + n_2 y + n_3 z$, nên @eq:space-plane trở thành $n_1 x + n_2 y + n_3 z = \mathbf{n} \cdot \mathbf{a} = c$.

Để chứng minh phần đảo, ta tìm một điểm $A$ có $\mathbf{n} \cdot \mathbf{a} = c$. Có một thành phần của $\mathbf{n}$ khác $0$, chẳng hạn $n_1$; khi đó $A = (c / n_1, 0, 0)$ thỏa mãn, và các trường hợp khác làm tương tự. Phương trình $\mathbf{n} \cdot \mathbf{p} = c$ khi đó là $\mathbf{n} \cdot \mathbf{p} = \mathbf{n} \cdot \mathbf{a}$, tức là @eq:space-plane. Theo phần thứ nhất, các điểm của nó tạo thành mặt phẳng đi qua $A$ có vectơ pháp tuyến $\mathbf{n}$.
:::

::: lean prop:space-plane-equation
:::

@fig:space-plane-normal vẽ một phần của một mặt phẳng cùng với vectơ pháp tuyến của nó. Giống như trong mặt phẳng, bạn đọc được một vectơ pháp tuyến ngay từ phương trình: mặt phẳng $2x - y + 3z = 6$ có vectơ pháp tuyến $(2, -1, 3)$.

::: figure fig:space-plane-normal {fig=s23-space-plane-normal width=0.55}
Một mặt phẳng đi qua $A$ có vectơ pháp tuyến $\mathbf{n}$. Với mọi điểm $P$ của mặt phẳng, $\overrightarrow{AP}$ vuông góc với $\mathbf{n}$.
:::

::: example ex:space-plane-intercepts
Mặt phẳng $2x + 3y + 6z = 12$ cắt trục $x$ tại điểm có $y = z = 0$, tức là tại $(6, 0, 0)$. Tương tự, nó cắt trục $y$ tại $(0, 4, 0)$ và cắt trục $z$ tại $(0, 0, 2)$. Ba điểm này giúp vẽ nhanh mặt phẳng (@fig:space-plane-intercepts). Một vectơ pháp tuyến là $(2, 3, 6)$, có độ dài $\sqrt{4 + 9 + 36} = 7$.
:::

::: figure fig:space-plane-intercepts {fig=s23-space-plane-intercepts width=0.55}
Mặt phẳng $2x + 3y + 6z = 12$ cắt ba trục tại $(6, 0, 0)$, $(0, 4, 0)$ và $(0, 0, 2)$. Tam giác tô màu là phần của mặt phẳng nằm phía trước ba mặt phẳng tọa độ; các phần nét đứt của các trục nằm phía sau nó.
:::

::: pitfall pit:space-equation-is-plane (Trong không gian, một phương trình là một mặt phẳng)
Trong mặt phẳng, $x = 2$ là một đường thẳng. Trong không gian, $x = 2$ là một mặt phẳng: tập hợp mọi điểm $(2, y, z)$, một bức tường song song với mặt phẳng $yz$. Tương tự, $y = 3x$ trong không gian không phải là một đường thẳng mà là một mặt phẳng thẳng đứng, vì $z$ có thể nhận giá trị bất kỳ. Trước khi vẽ một phương trình, hãy tự hỏi bạn đang làm việc trong mặt phẳng hay trong không gian.
:::

Vectơ pháp tuyến của mặt phẳng đi qua ba điểm không thẳng hàng $A$, $B$ và $C$ phải vuông góc với $\overrightarrow{AB}$ và với $\overrightarrow{AC}$. Vậy nó là nghiệm của hai phương trình, và bạn có thể giải chúng bằng tay (@exr:space-plane-normal). Trong A1 Đại số tuyến tính, tích có hướng cho một vectơ pháp tuyến như vậy chỉ trong một bước.

## Giao điểm của đường thẳng và mặt phẳng

Thay các phương trình tham số @eq:space-line của đường thẳng vào phương trình của mặt phẳng. Ta được một phương trình ẩn $t$, như trong @ex:line-meet-normal của Chương 4.

::: example ex:space-line-meets-plane
Đường thẳng $\mathbf{r} = (1, 1, 0) + t(1, 1, 2)$ cắt mặt phẳng $x - y + 2z = 4$ tại đâu? Thay $x = 1 + t$, $y = 1 + t$ và $z = 2t$ vào phương trình:
$$ (1 + t) - (1 + t) + 4t = 4, \qquad t = 1. $$
Giao điểm là $(2, 2, 2)$ (@fig:space-line-plane).
:::

::: figure fig:space-line-plane {fig=s23-space-line-plane width=0.55}
Đường thẳng $\mathbf{r} = (1, 1, 0) + t(1, 1, 2)$ đi xuyên qua mặt phẳng $x - y + 2z = 4$ tại điểm $(2, 2, 2)$, ứng với $t = 1$. Phần nét đứt của đường thẳng nằm phía sau mặt phẳng.
:::

Phương trình ẩn $t$ luôn có dạng $(\mathbf{n} \cdot \mathbf{d})\,t = c - \mathbf{n} \cdot \mathbf{a}$. Nếu $\mathbf{n} \cdot \mathbf{d} \ne 0$, phương trình có đúng một nghiệm, và đường thẳng đi xuyên qua mặt phẳng. Nếu $\mathbf{n} \cdot \mathbf{d} = 0$, vectơ chỉ phương nằm dọc theo mặt phẳng. Khi đó đường thẳng nằm trong mặt phẳng nếu $A$ nằm trong mặt phẳng, và không có điểm chung với mặt phẳng trong trường hợp ngược lại.

## Khoảng cách từ một điểm đến một mặt phẳng

Công thức của Chương 4 cho khoảng cách từ một điểm đến một đường thẳng có một công thức song sinh trong không gian. Chứng minh vẫn như cũ, với ba thành phần.

::: theorem thm:space-distance-plane (Khoảng cách từ một điểm đến một mặt phẳng)
Cho $\Pi$ là mặt phẳng $n_1 x + n_2 y + n_3 z = c$ với $\mathbf{n} \ne \mathbf{0}$, và cho $P = (x_0, y_0, z_0)$. Khoảng cách từ $P$ đến $\Pi$, tức là khoảng cách nhỏ nhất từ $P$ đến một điểm của $\Pi$, bằng
$$ \frac{|n_1 x_0 + n_2 y_0 + n_3 z_0 - c|}{\sqrt{n_1^2 + n_2^2 + n_3^2}} = \frac{|\mathbf{n} \cdot \mathbf{p} - c|}{\lVert \mathbf{n} \rVert}. $$ {#eq:space-distance-plane}
:::

::: proof
Đặt $k = (\mathbf{n} \cdot \mathbf{p} - c) / (\mathbf{n} \cdot \mathbf{n})$, và gọi $F$ là điểm có $\mathbf{f} = \mathbf{p} - k\mathbf{n}$. Khi đó $\mathbf{n} \cdot \mathbf{f} = \mathbf{n} \cdot \mathbf{p} - k\,\mathbf{n} \cdot \mathbf{n} = c$, nên $F$ nằm trên $\Pi$. Với mỗi điểm $Q$ của $\Pi$, ta có $\mathbf{n} \cdot \mathbf{q} = c$, do đó
$$ \overrightarrow{FP} \cdot \overrightarrow{FQ} = k\mathbf{n} \cdot (\mathbf{q} - \mathbf{f}) = k(c - c) = 0. $$
Tam giác $PFQ$ vuông tại $F$, và $PQ^2 = PF^2 + FQ^2 \ge PF^2$. Vậy khoảng cách là $PF = |k| \, \lVert \mathbf{n} \rVert = |\mathbf{n} \cdot \mathbf{p} - c| / \lVert \mathbf{n} \rVert$.
:::

::: lean thm:space-distance-plane
:::

Khung ở trên trình bày định lý đúng như trợ lý chứng minh Lean phát biểu nó.

Điểm $F$ trong chứng minh là chân đường vuông góc hạ từ $P$ xuống mặt phẳng. Từ $P$, bạn đến được nó bằng cách đi dọc theo vectơ pháp tuyến.

::: example ex:space-distance-plane
Tìm khoảng cách từ $P = (3, 3, 3)$ đến mặt phẳng $-x + 2y + 2z = 0$. Ở đây $\mathbf{n} = (-1, 2, 2)$ có độ dài 3, và $\mathbf{n} \cdot \mathbf{p} = -3 + 6 + 6 = 9$. Vậy khoảng cách là $9 / 3 = 3$. Trong chứng minh, $k = 9 / 9 = 1$, và chân đường vuông góc là $F = (3, 3, 3) - (-1, 2, 2) = (4, 1, 1)$. Kiểm tra: $-4 + 2 + 2 = 0$, nên $F$ nằm trên mặt phẳng (@fig:space-plane-distance).
:::

::: figure fig:space-plane-distance {fig=s23-space-plane-distance width=0.55}
Khoảng cách từ $P = (3, 3, 3)$ đến mặt phẳng $-x + 2y + 2z = 0$ được đo dọc theo vectơ pháp tuyến $\mathbf{n} = (-1, 2, 2)$. Chân đường vuông góc là $F = (4, 1, 1)$, và $PF = 3$.
:::

::: check chk:planes
1. Viết phương trình của mặt phẳng đi qua $(1, 2, 3)$ có vectơ pháp tuyến $(2, 0, -1)$.
2. Mặt phẳng $x + 2y + 4z = 8$ cắt ba trục tại đâu?
3. Tìm khoảng cách từ gốc tọa độ đến mặt phẳng $2x - y + 2z = 9$.
4. Đường thẳng $\mathbf{r} = (1, 0, 0) + t(1, 1, 1)$ có cắt mặt phẳng $x - 2y + z = 5$ không?
:::
