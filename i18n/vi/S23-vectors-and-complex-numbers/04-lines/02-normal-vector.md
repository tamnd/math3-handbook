---
title: Vectơ pháp tuyến
source: content/S23-vectors-and-complex-numbers/04-lines/02-normal-vector.md
source_hash: "d2a81935"
translator: agent
reviewed_by: ""
---

Một người thợ mộc dùng dây dọi để kiểm tra xem một tấm kệ có nằm ngang không. Tấm kệ nằm ngang khi nó vuông góc với sợi dây dọi, sợi dây này treo thẳng xuống. Vậy người thợ mộc xác định hướng của tấm kệ bằng một vectơ cắt ngang nó, không phải một vectơ dọc theo nó. Tương tự, một đường thẳng trong mặt phẳng được xác định bởi một điểm của nó và một vectơ vuông góc với nó. Điều này cho các phương trình quen thuộc như $3x + 4y = 12$ một ý nghĩa bằng vectơ.

## Phương trình của đường thẳng với một vectơ pháp tuyến

Một vectơ $\mathbf{n}$ khác vectơ không vuông góc với một đường thẳng khi nó vuông góc với một vectơ chỉ phương $\mathbf{d}$ của đường thẳng, tức là khi $\mathbf{n} \cdot \mathbf{d} = 0$. Một vectơ như vậy là một [[normal-vector>|vectơ pháp tuyến]] của đường thẳng, gọi tắt là một [pháp tuyến]{.idx}. Theo Chương 3, [[dot-product>|tích vô hướng]] bằng $0$ khi và chỉ khi hai vectơ vuông góc. Mọi đường thẳng đều có vectơ pháp tuyến: nếu $\mathbf{d} = (d_1, d_2)$ thì $\mathbf{n} = (-d_2, d_1)$ khác $\mathbf{0}$, và
$$ \mathbf{n} \cdot \mathbf{d} = -d_2 d_1 + d_1 d_2 = 0. $$
Vectơ $(-d_2, d_1)$ là ảnh của $\mathbf{d}$ qua phép quay một phần tư vòng ngược chiều kim đồng hồ.

::: proposition prop:line-normal-equation (Phương trình pháp tuyến của đường thẳng)
Cho $\ell$ là đường thẳng đi qua điểm $A$ và có vectơ pháp tuyến $\mathbf{n} = (n_1, n_2)$. Điểm $P$ nằm trên $\ell$ khi và chỉ khi
$$ \mathbf{n} \cdot (\mathbf{p} - \mathbf{a}) = 0. $$ {#eq:line-normal}
Theo thành phần, với $\mathbf{p} = (x, y)$ và $c = \mathbf{n} \cdot \mathbf{a}$, đây là phương trình $n_1 x + n_2 y = c$. Ngược lại, với mỗi vectơ $\mathbf{n}$ khác vectơ không và mỗi số $c$, các điểm $(x, y)$ thỏa mãn $n_1 x + n_2 y = c$ tạo thành một đường thẳng có vectơ pháp tuyến $\mathbf{n}$.
:::

::: proof
Trước hết ta chứng minh một tính chất của các vectơ $\mathbf{w}$ thỏa mãn $\mathbf{n} \cdot \mathbf{w} = 0$: mỗi vectơ như vậy là một bội của $\mathbf{m} = (-n_2, n_1)$. Nếu $n_1 \ne 0$, đặt $k = w_2 / n_1$. Từ $n_1 w_1 + n_2 w_2 = 0$ ta có $w_1 = -n_2 w_2 / n_1 = -k n_2$, nên $\mathbf{w} = k\mathbf{m}$. Nếu $n_1 = 0$ thì $n_2 \ne 0$, nên $w_2 = 0$, và $\mathbf{w} = k\mathbf{m}$ với $k = -w_1 / n_2$.

Gọi $\mathbf{d}$ là một vectơ chỉ phương của $\ell$. Vì $\mathbf{n} \cdot \mathbf{d} = 0$, tính chất trên cho $\mathbf{d} = k\mathbf{m}$ với $k \ne 0$, nên $\mathbf{m}$ cũng là một vectơ chỉ phương của $\ell$. Nếu $P$ nằm trên $\ell$ thì $\mathbf{p} - \mathbf{a} = t\mathbf{m}$ với một số $t$ nào đó, và $\mathbf{n} \cdot (\mathbf{p} - \mathbf{a}) = t\,\mathbf{n} \cdot \mathbf{m} = 0$. Nếu $\mathbf{n} \cdot (\mathbf{p} - \mathbf{a}) = 0$, tính chất trên cho $\mathbf{p} - \mathbf{a} = t\mathbf{m}$ với một số $t$ nào đó, nên $P$ nằm trên $\ell$. Theo thành phần, $\mathbf{n} \cdot \mathbf{p} = n_1 x + n_2 y$, nên @eq:line-normal là $n_1 x + n_2 y = \mathbf{n} \cdot \mathbf{a} = c$.

Để chứng minh chiều ngược lại, ta tìm một điểm $A$ thỏa mãn $n_1 a_1 + n_2 a_2 = c$. Nếu $n_1 \ne 0$, lấy $A = (c / n_1, 0)$; nếu $n_1 = 0$, lấy $A = (0, c / n_2)$. Khi đó $n_1 x + n_2 y = c$ nghĩa là $\mathbf{n} \cdot \mathbf{p} = \mathbf{n} \cdot \mathbf{a}$, chính là @eq:line-normal. Theo phần đầu, các điểm này tạo thành đường thẳng đi qua $A$ theo hướng $\mathbf{m}$, và $\mathbf{n}$ là một vectơ pháp tuyến của nó.
:::

::: lean prop:line-normal-equation
:::

@fig:line-normal cho thấy ý nghĩa của @eq:line-normal. Một điểm $P$ của đường thẳng cho một mũi tên $\overrightarrow{AP}$ dọc theo đường thẳng, vuông góc với $\mathbf{n}$. Một điểm $Q$ nằm ngoài đường thẳng cho một mũi tên $\overrightarrow{AQ}$ không vuông góc với $\mathbf{n}$.

::: figure fig:line-normal {fig=s23-line-normal width=0.55}
Một đường thẳng đi qua $A$ có vectơ pháp tuyến $\mathbf{n}$. Với điểm $P$ trên đường thẳng, $\overrightarrow{AP}$ vuông góc với $\mathbf{n}$. Với điểm $Q$ nằm ngoài đường thẳng, $\overrightarrow{AQ}$ thì không.
:::

Vậy các số đứng trước $x$ và $y$ trong phương trình của một đường thẳng là các thành phần của một vectơ pháp tuyến. Bạn đọc được ngay một pháp tuyến, và thêm một bước nữa là được một vectơ chỉ phương.

::: example ex:line-normal-equation
Phương trình $3x + 4y = 12$ mô tả một đường thẳng có vectơ pháp tuyến $\mathbf{n} = (3, 4)$. Một vectơ chỉ phương là $\mathbf{d} = (-4, 3)$, vì $\mathbf{n} \cdot \mathbf{d} = -12 + 12 = 0$. Để có một điểm, cho $y = 0$: khi đó $x = 4$. Vậy đường thẳng có phương trình vectơ $\mathbf{r} = (4, 0) + t(-4, 3)$. @fig:line-normal-equation vẽ đường thẳng cùng với $\mathbf{n}$ và $\mathbf{d}$.

Theo chiều ngược lại, lấy đường thẳng $\mathbf{r} = (1, 1) + t(2, 1)$ của con tàu. Một vectơ pháp tuyến là $(-1, 2)$, hoặc bội $\mathbf{n} = (1, -2)$ của nó. Khi đó $c = \mathbf{n} \cdot \mathbf{a} = 1 - 2 = -1$, và đường thẳng là $x - 2y = -1$, như trong @ex:line-ship.
:::

::: figure fig:line-normal-equation {fig=s23-line-normal-equation width=0.5}
Đường thẳng $3x + 4y = 12$ cắt các trục tại $(4, 0)$ và $(0, 3)$. Tại điểm $(2, 1.5)$ của nó, ta vẽ vectơ pháp tuyến $\mathbf{n} = (3, 4)$ và vectơ chỉ phương $\mathbf{d} = (-4, 3)$, cả hai đều được vẽ ngắn lại.
:::

::: pitfall pit:line-normal-not-direction (Các số của phương trình cho một pháp tuyến)
Với đường thẳng $3x + 4y = 12$, vectơ $(3, 4)$ vuông góc với đường thẳng, chứ không nằm dọc theo nó. Đường thẳng đi lên 3 đơn vị khi sang trái 4 đơn vị, tức là theo hướng $(-4, 3)$. Nếu bạn lấy $(3, 4)$ làm hướng, bạn sẽ được một đường thẳng vuông góc với đường thẳng đúng. Kiểm tra bằng hệ số góc: hệ số góc của $3x + 4y = 12$ là $-\tfrac{3}{4}$, và $(-4, 3)$ có hệ số góc này.
:::

## Hai đường thẳng song song và hai đường thẳng vuông góc

Hai đường thẳng song song khi các vectơ chỉ phương của chúng cùng phương, và vuông góc khi các vectơ chỉ phương của chúng vuông góc. Với vectơ pháp tuyến, các cách kiểm tra này vẫn đúng, vì một pháp tuyến là ảnh của một vectơ chỉ phương qua phép quay một phần tư vòng. Chẳng hạn, $3x + 4y = 12$ và $6x + 8y = 5$ song song, vì $(6, 8) = 2(3, 4)$. Các đường thẳng $3x + 4y = 12$ và $4x - 3y = 1$ vuông góc, vì $(3, 4) \cdot (4, -3) = 0$.

## Góc giữa hai đường thẳng

Hai đường thẳng cắt nhau tạo thành bốn góc tại giao điểm: hai góc bằng nhau $\theta$ và hai góc bằng nhau $180^\circ - \theta$. Góc giữa hai đường thẳng là góc không lớn hơn $90^\circ$. [[angle>|Góc]] giữa hai vectơ ở Chương 3 có thể lớn hơn $90^\circ$, nên ta phải cẩn thận.

::: proposition prop:line-angle (Góc giữa hai đường thẳng)
Cho hai đường thẳng có vectơ chỉ phương $\mathbf{d}$ và $\mathbf{e}$. [Góc giữa hai đường thẳng]{.idx sub="giữa hai đường thẳng"} là góc $\theta$ thỏa mãn $0^\circ \le \theta \le 90^\circ$ và
$$ \cos\theta = \frac{|\mathbf{d} \cdot \mathbf{e}|}{\lVert \mathbf{d} \rVert \, \lVert \mathbf{e} \rVert}. $$ {#eq:line-angle}
Đặc biệt, hai đường thẳng vuông góc khi và chỉ khi $\mathbf{d} \cdot \mathbf{e} = 0$.
:::

::: proof
Gọi $\varphi$ là góc giữa hai vectơ $\mathbf{d}$ và $\mathbf{e}$, khi đó $\cos\varphi = \mathbf{d} \cdot \mathbf{e} / (\lVert \mathbf{d} \rVert \, \lVert \mathbf{e} \rVert)$ theo Chương 3. Các mũi tên của $\mathbf{d}$ và $\mathbf{e}$ vẽ từ giao điểm nằm dọc theo hai đường thẳng, nên $\varphi$ là một trong các góc giữa hai đường thẳng. Nếu $\mathbf{d} \cdot \mathbf{e} \ge 0$ thì $\varphi \le 90^\circ$, nên $\theta = \varphi$ và $\cos\theta = |\mathbf{d} \cdot \mathbf{e}| / (\lVert \mathbf{d} \rVert \, \lVert \mathbf{e} \rVert)$. Nếu $\mathbf{d} \cdot \mathbf{e} < 0$ thì $\theta = 180^\circ - \varphi$, và $\cos\theta = -\cos\varphi$, ta lại được @eq:line-angle. Hai đường thẳng vuông góc khi $\theta = 90^\circ$, tức là khi $\cos\theta = 0$, tức là khi $\mathbf{d} \cdot \mathbf{e} = 0$.
:::

::: lean prop:line-angle
:::

@fig:line-angle cho thấy hai trường hợp. Với $\mathbf{d} = (3, 1)$ và $\mathbf{e} = (-2, 3)$ ta có $\mathbf{d} \cdot \mathbf{e} = -6 + 3 = -3$, nên góc giữa hai vectơ lớn hơn $90^\circ$. Công thức @eq:line-angle cho $\cos\theta = 3 / (\sqrt{10}\,\sqrt{13}) = 3 / \sqrt{130}$, nên $\theta \approx 74.7^\circ$. Đây cũng là góc giữa $\mathbf{d}$ và $-\mathbf{e}$, một vectơ chỉ phương khác của đường thẳng thứ hai.

::: figure fig:line-angle {fig=s23-line-angle width=0.7}
Góc giữa hai đường thẳng. (a) Các vectơ chỉ phương $\mathbf{d}$ và $\mathbf{e}$ tạo thành một góc khoảng $105.3^\circ$. (b) Khi dùng $-\mathbf{e}$ thay cho $\mathbf{e}$, góc là khoảng $74.7^\circ$, và đây là góc giữa hai đường thẳng.
:::

::: pitfall pit:line-angle-acute (Góc giữa hai đường thẳng không lớn hơn góc vuông)
Công thức tính góc giữa hai vectơ, khi không có giá trị tuyệt đối, có thể cho một góc lớn hơn $90^\circ$. Đó là góc giữa hai vectơ chỉ phương được chọn, không phải góc giữa hai đường thẳng. Nếu bạn được một góc $\varphi > 90^\circ$, thì góc giữa hai đường thẳng là $180^\circ - \varphi$.
:::

::: check chk:normal-vector
1. Cho một vectơ pháp tuyến và một vectơ chỉ phương của đường thẳng $5x - 2y = 7$.
2. Viết đường thẳng $\mathbf{r} = (2, -1) + t(1, 3)$ dưới dạng phương trình $n_1 x + n_2 y = c$.
3. Các đường thẳng $\mathbf{r} = (0, 0) + t(2, 3)$ và $3x - 2y = 4$ song song, vuông góc, hay không phải cả hai?
4. Dùng @eq:line-angle để tìm góc giữa hai đường thẳng $y = x$ và $y = 0$.
:::
