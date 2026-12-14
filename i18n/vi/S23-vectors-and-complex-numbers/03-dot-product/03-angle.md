---
title: Góc giữa hai vectơ
source: content/S23-vectors-and-complex-numbers/03-dot-product/03-angle.md
source_hash: "bde0c58f"
translator: agent
reviewed_by: ""
---

Cho $\mathbf{u}$ và $\mathbf{v}$ là hai vectơ khác $\mathbf{0}$. Vẽ các mũi tên của chúng từ cùng một điểm $O$, đến các điểm $A$ và $B$. [[angle>|Góc]] $\theta$ giữa $\mathbf{u}$ và $\mathbf{v}$ là góc $AOB$, với $0^\circ \le \theta \le 180^\circ$. Góc này không phụ thuộc vào điểm $O$, vì các mũi tên vẽ từ một điểm khác là ảnh của các mũi tên này qua một phép tịnh tiến. Định lý sau liên hệ góc này với tích vô hướng.

::: theorem thm:dot-cosine (Tích vô hướng và góc)
Cho $\mathbf{u}$ và $\mathbf{v}$ là hai vectơ khác $\mathbf{0}$, và gọi $\theta$ là góc giữa chúng. Khi đó
$$ \mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta. $$ {#eq:dot-cosine}
:::

Ý tưởng chứng minh: tính cạnh thứ ba của tam giác $OAB$ theo hai cách, một lần bằng định lý côsin và một lần bằng các quy tắc của tích vô hướng, rồi so sánh.

::: proof
Trước hết, giả sử $\mathbf{u}$ và $\mathbf{v}$ không cùng phương. Khi đó $O$, $A$ và $B$ tạo thành một tam giác với $\overrightarrow{OA} = \mathbf{u}$, $\overrightarrow{OB} = \mathbf{v}$ và $\overrightarrow{AB} = \mathbf{v} - \mathbf{u}$ (@fig:dot-cosine-rule). Định lý côsin cho góc $\theta$ tại $O$ cho ta
$$ \lVert \mathbf{v} - \mathbf{u} \rVert^2 = \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2 - 2\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta. $$
Theo @eq:dot-square-difference, vế trái cũng bằng $\lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2 - 2\,\mathbf{u} \cdot \mathbf{v}$. So sánh hai biểu thức, ta được $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$.

Bây giờ giả sử $\mathbf{v} = t\mathbf{u}$ với $t \ne 0$. Nếu $t > 0$ thì $\theta = 0^\circ$, và cả hai vế của @eq:dot-cosine đều bằng $t\lVert \mathbf{u} \rVert^2$. Nếu $t < 0$ thì $\theta = 180^\circ$, và cả hai vế lại bằng $t\lVert \mathbf{u} \rVert^2$, vì $\lVert \mathbf{v} \rVert = -t\lVert \mathbf{u} \rVert$ và $\cos 180^\circ = -1$.
:::

::: figure fig:dot-cosine-rule {fig=s23-dot-cosine-rule width=0.5}
Tam giác $OAB$ với các cạnh $\mathbf{u}$, $\mathbf{v}$ và $\mathbf{v} - \mathbf{u}$, và góc $\theta$ tại $O$. Định lý côsin cho tam giác này cho ta @thm:dot-cosine.
:::

::: lean thm:dot-cosine
:::

Vậy tích vô hướng có một ý nghĩa không phụ thuộc vào các trục: nó là tích của hai độ dài và côsin của góc. Nói riêng, công của một lực bằng $\lVert \mathbf{F} \rVert \, \lVert \mathbf{d} \rVert \cos\theta$ với độ dời theo hướng bất kỳ, như ta đã hứa ở @sec:work.

## Tính góc

Giải @eq:dot-cosine theo côsin:
$$ \cos\theta = \frac{\mathbf{u} \cdot \mathbf{v}}{\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert}. $$ {#eq:dot-angle}
Vì $\theta$ nằm giữa $0^\circ$ và $180^\circ$, côsin xác định góc.

::: example ex:dot-angle
Tìm góc giữa $\mathbf{u} = (3, 1)$ và $\mathbf{v} = (1, 2)$.

Ta có $\mathbf{u} \cdot \mathbf{v} = 3 + 2 = 5$, $\lVert \mathbf{u} \rVert = \sqrt{10}$ và $\lVert \mathbf{v} \rVert = \sqrt{5}$. Vậy $\cos\theta = 5 / \sqrt{50} = 1/\sqrt{2}$, và $\theta = 45^\circ$.

Với $\mathbf{u} = (2, 1)$ và $\mathbf{w} = (-3, 1)$, ta được $\mathbf{u} \cdot \mathbf{w} = -5$ và $\cos\theta = -5/\sqrt{50} = -1/\sqrt{2}$, nên $\theta = 135^\circ$.
:::

Các độ dài trong @eq:dot-angle đều dương, nên dấu của côsin là dấu của tích vô hướng. Từ đó có một phép thử nhanh (@fig:dot-sign): góc là góc nhọn khi $\mathbf{u} \cdot \mathbf{v} > 0$, góc vuông khi $\mathbf{u} \cdot \mathbf{v} = 0$, và góc tù khi $\mathbf{u} \cdot \mathbf{v} < 0$.

::: figure fig:dot-sign {fig=s23-dot-sign width=0.95}
Dấu của tích vô hướng với $\mathbf{u} = (3, 0)$. (a) $\mathbf{v} = (2, 2)$, góc nhọn, $\mathbf{u} \cdot \mathbf{v} = 6$. (b) $\mathbf{v} = (0, 2.5)$, góc vuông, $\mathbf{u} \cdot \mathbf{v} = 0$. (c) $\mathbf{v} = (-2, 2)$, góc tù, $\mathbf{u} \cdot \mathbf{v} = -6$.
:::

## Góc vuông

Trường hợp góc vuông là trường hợp có ích nhất.

::: corollary cor:dot-perpendicular (Phép thử góc vuông)
Hai vectơ $\mathbf{u}$ và $\mathbf{v}$ khác $\mathbf{0}$ vuông góc với nhau khi và chỉ khi $\mathbf{u} \cdot \mathbf{v} = 0$.
:::

::: proof
Theo @eq:dot-cosine, $\mathbf{u} \cdot \mathbf{v} = 0$ khi và chỉ khi $\cos\theta = 0$, vì cả hai độ dài đều dương. Với $0^\circ \le \theta \le 180^\circ$, điều này chỉ xảy ra khi $\theta = 90^\circ$.
:::

::: lean cor:dot-perpendicular
:::

Hai vectơ vuông góc còn được gọi là [[orthogonal>|trực giao]]. Ta cũng coi vectơ không là trực giao với mọi vectơ, vì $\mathbf{0} \cdot \mathbf{v} = 0$. Nhờ vậy phép thử “tích vô hướng bằng 0” không có ngoại lệ.

::: example ex:dot-right-angle
Ở @ex:coord-triangle-sides của Chương 2, ta đã tìm ra góc vuông tại $A$ của tam giác $A = (1, 1)$, $B = (5, 3)$, $C = (0, 3)$ bằng cách tính ba độ dài. Với tích vô hướng, chỉ một dòng là đủ: $\overrightarrow{AB} \cdot \overrightarrow{AC} = (4, 2) \cdot (-1, 2) = -4 + 4 = 0$.
:::

Để quay một vectơ một góc vuông, hãy đổi chỗ hai thành phần của nó và đổi dấu một thành phần. Vectơ $(-b, a)$ có cùng độ dài với $(a, b)$, và $(a, b) \cdot (-b, a) = -ab + ba = 0$. Đó là ảnh của $(a, b)$ qua phép quay $90^\circ$ ngược chiều kim đồng hồ (@fig:dot-turn), còn $(b, -a)$ là ảnh qua phép quay cùng chiều kim đồng hồ.

::: figure fig:dot-turn {fig=s23-dot-turn width=0.5}
Vectơ $(4, 1)$ và các ảnh của nó qua phép quay $90^\circ$: $(-1, 4)$ khi quay ngược chiều kim đồng hồ và $(1, -4)$ khi quay cùng chiều kim đồng hồ. Cả ba vectơ đều có độ dài $\sqrt{17}$.
:::

Truyền thống Hy Lạp gán định lý sau cho Thales xứ Miletus. Ở đây ta chứng minh nó bằng tích vô hướng.

::: theorem thm:dot-thales (Góc nội tiếp chắn nửa đường tròn)
Cho $AB$ là một đường kính của một đường tròn, và $P$ là một điểm của đường tròn khác $A$ và $B$. Khi đó góc $APB$ là góc vuông.
:::

::: proof
Đặt gốc tọa độ tại tâm đường tròn, và gọi $r$ là bán kính (@fig:dot-thales). Khi đó $\mathbf{b} = -\mathbf{a}$, và $\lVert \mathbf{a} \rVert = \lVert \mathbf{p} \rVert = r$. Theo @eq:dot-square-difference,
$$ \overrightarrow{PA} \cdot \overrightarrow{PB} = (\mathbf{a} - \mathbf{p}) \cdot (-\mathbf{a} - \mathbf{p}) = -(\mathbf{a} - \mathbf{p}) \cdot (\mathbf{a} + \mathbf{p}) = -(\lVert \mathbf{a} \rVert^2 - \lVert \mathbf{p} \rVert^2) = 0. $$
Hai vectơ này khác $\mathbf{0}$, vì $P \ne A$ và $P \ne B$. Theo @cor:dot-perpendicular, chúng vuông góc với nhau.
:::

::: lean thm:dot-thales
:::

::: figure fig:dot-thales {fig=s23-dot-thales width=0.55}
Định lý Thales. Với gốc tọa độ ở tâm, $\mathbf{b} = -\mathbf{a}$ và $\lVert \mathbf{p} \rVert = \lVert \mathbf{a} \rVert$, nên $\overrightarrow{PA} \cdot \overrightarrow{PB} = 0$ với mọi điểm $P$ của đường tròn.
:::

## Góc của một tam giác

Để tìm góc của một tam giác tại một đỉnh, cả hai mũi tên phải bắt đầu tại đỉnh đó (@fig:dot-tails).

::: pitfall pit:dot-tails (Cả hai mũi tên bắt đầu tại đỉnh)
Góc của tam giác $ABC$ tại $B$ là góc giữa $\overrightarrow{BA}$ và $\overrightarrow{BC}$. Nếu bạn dùng $\overrightarrow{AB}$ và $\overrightarrow{BC}$ thì hai mũi tên nối đuôi nhau, và @eq:dot-angle cho $180^\circ$ trừ đi góc tại $B$. Dấu của côsin đổi, nên một góc nhọn trông như một góc tù.
:::

::: figure fig:dot-tails {fig=s23-dot-tails width=0.85}
Góc tại $B$. (a) Đúng: $\overrightarrow{BA}$ và $\overrightarrow{BC}$ cùng bắt đầu tại $B$, và góc giữa chúng là góc của tam giác. (b) Sai: $\overrightarrow{AB}$ và $\overrightarrow{BC}$ nối đuôi nhau, và góc giữa chúng là góc ngoài tại $B$.
:::

::: remark rem:dot-bound
Vì $|\cos\theta| \le 1$, @eq:dot-cosine cho $|\mathbf{u} \cdot \mathbf{v}| \le \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$ với mọi vectơ $\mathbf{u}$ và $\mathbf{v}$. Đây là bất đẳng thức Cauchy-Schwarz. Trong A1 Đại số tuyến tính, bất đẳng thức này được chứng minh mà không dùng góc, rồi được dùng để định nghĩa góc trong các không gian có số chiều bất kỳ. @exr:dot-sum-of-squares và @exr:dot-triangle-inequality dùng đến nó.
:::

::: check chk:dot-angle
1. Tìm góc giữa $(1, 0)$ và $(-1, 1)$.
2. Với giá trị nào của $k$ thì $(k, 2)$ và $(3, -6)$ vuông góc với nhau?
3. Góc giữa $(5, -2)$ và $(1, 3)$ là góc nhọn, góc vuông hay góc tù?
4. Quay $(2, -5)$ một góc $90^\circ$ ngược chiều kim đồng hồ.
:::
