---
title: Hạt nhân và ảnh
source: content/A1-linear-algebra/06-linear-maps/02-kernel-and-image.md
source_hash: "dee3c338"
translator: agent
reviewed_by: ""
---

Chương 4 đã gắn với mỗi ma trận hai không gian con: không gian null $N(A)$, gồm các nghiệm của $A\mathbf{x} = \mathbf{0}$, và không gian cột $C(A)$, gồm các vectơ $A\mathbf{x}$. Hai không gian con này có ở mọi ánh xạ tuyến tính. Chúng cho biết ánh xạ làm mất thông tin nào và có thể đạt tới những vectơ nào.

::: definition def:kernel (Hạt nhân)
Cho $T \colon V \to W$ là ánh xạ tuyến tính. **Hạt nhân** của $T$ là tập các vectơ mà $T$ biến thành không,
$$ \ker T = \{\, \mathbf{v} \in V \mid T\mathbf{v} = \mathbf{0} \,\} . $$
:::

::: definition def:image (Ảnh)
Cho $T \colon V \to W$ là ánh xạ tuyến tính. **Ảnh** của $T$ là tập các giá trị của $T$,
$$ \operatorname{im} T = \{\, T\mathbf{v} \mid \mathbf{v} \in V \,\} . $$
:::

::: lean def:image
:::

Hạt nhân nằm trong tập nguồn $V$, còn ảnh nằm trong tập đích $W$. Với ánh xạ của ma trận $A$, hạt nhân là không gian null và ảnh là không gian cột: $\ker A = N(A)$ và $\operatorname{im} A = C(A)$. Một số sách gọi ảnh là miền giá trị của $T$, và một số sách gọi hạt nhân là không gian null của $T$.

::: proposition prop:kernel-image-subspaces (Hạt nhân và ảnh là không gian con)
Cho $T \colon V \to W$ là ánh xạ tuyến tính. Khi đó $\ker T$ là một không gian con của $V$, và $\operatorname{im} T$ là một không gian con của $W$.
:::

::: proof
Ta dùng @thm:subspace-test. Theo @prop:linear-map-rules, $T\mathbf{0} = \mathbf{0}$, nên $\mathbf{0}$ thuộc cả hai tập. Nếu $T\mathbf{u} = \mathbf{0}$ và $T\mathbf{v} = \mathbf{0}$ thì $T(\mathbf{u} + \mathbf{v}) = \mathbf{0} + \mathbf{0} = \mathbf{0}$ và $T(c\mathbf{u}) = c\mathbf{0} = \mathbf{0}$, nên hạt nhân đóng với phép cộng và phép nhân với số. Với ảnh, tổng của $T\mathbf{u}$ và $T\mathbf{v}$ là $T(\mathbf{u} + \mathbf{v})$, và $c\,T\mathbf{u} = T(c\mathbf{u})$, nên tổng và bội của các giá trị vẫn là giá trị.
:::

::: lean prop:kernel-image-subspaces
:::

@fig:kernel-image vẽ cả hai không gian con của một ánh xạ từ $\mathbb{R}^3$ vào chính nó. Ánh xạ này ép dẹt không gian lên một mặt phẳng, và cả một đường thẳng các vectơ bị biến về gốc tọa độ.

::: figure fig:kernel-image {fig=a1-kernel-image width=0.95}
Hạt nhân và ảnh của ánh xạ của $A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 2 \end{bmatrix}$. (a) Trong tập nguồn, hạt nhân là đường thẳng qua $(1, 1, -1)$; $A$ biến mọi điểm của nó thành $\mathbf{0}$. (b) Trong tập đích, ảnh là mặt phẳng $z = x + y$, sinh bởi các ảnh $A\mathbf{e}_1$, $A\mathbf{e}_2$, $A\mathbf{e}_3$, tức các cột của $A$.
:::

::: example ex:kernel-image (Hạt nhân và ảnh)
1. Với phép lấy đạo hàm $D \colon \mathcal{P}_n \to \mathcal{P}_n$, hạt nhân là tập các đa thức hằng, vì $p' = 0$ khi và chỉ khi $p$ là hằng số. Ảnh là $\mathcal{P}_{n-1}$: mỗi đa thức bậc không quá $n - 1$ là đạo hàm của một đa thức bậc không quá $n$, và không đạo hàm nào có bậc $n$.
2. Với phép lấy giá trị tại $a$, hạt nhân là tập các đa thức có $p(a) = 0$. Đó là các bội $(x - a)q$ của $x - a$. Ảnh là toàn bộ $\mathbb{R}$, vì đa thức hằng $c$ có giá trị $c$.
3. Với vết trên $\mathbb{R}^{2 \times 2}$, hạt nhân là tập các ma trận $\begin{bmatrix} a & b \\ c & -a \end{bmatrix}$, và ảnh là $\mathbb{R}$.
4. Với ánh xạ không $V \to W$, hạt nhân là $V$ và ảnh là $\{\mathbf{0}\}$. Với ánh xạ đồng nhất, hạt nhân là $\{\mathbf{0}\}$ và ảnh là $V$.
:::

## Đơn ánh và toàn ánh

Ánh xạ $T \colon V \to W$ là [đơn ánh]{.idx} nếu các vectơ khác nhau có ảnh khác nhau: $T\mathbf{u} = T\mathbf{v}$ chỉ khi $\mathbf{u} = \mathbf{v}$. Nó là [toàn ánh]{.idx} nếu mỗi vectơ của $W$ đều là một ảnh, tức là nếu $\operatorname{im} T = W$. Một ánh xạ vừa là đơn ánh vừa là toàn ánh là một [song ánh]{.idx}. Các khái niệm này có nghĩa với mọi [[function>|hàm số]]. Với ánh xạ tuyến tính, hạt nhân quyết định khái niệm thứ nhất.

::: proposition prop:kernel-injective (Đơn ánh)
Ánh xạ tuyến tính $T$ là đơn ánh khi và chỉ khi $\ker T = \{\mathbf{0}\}$.
:::

::: proof
Giả sử $T$ là đơn ánh, và $T\mathbf{v} = \mathbf{0}$. Vì cũng có $T\mathbf{0} = \mathbf{0}$, tính đơn ánh cho $\mathbf{v} = \mathbf{0}$. Vậy hạt nhân là $\{\mathbf{0}\}$. Ngược lại, giả sử $\ker T = \{\mathbf{0}\}$ và $T\mathbf{u} = T\mathbf{v}$. Khi đó $T(\mathbf{u} - \mathbf{v}) = T\mathbf{u} - T\mathbf{v} = \mathbf{0}$, nên $\mathbf{u} - \mathbf{v}$ thuộc hạt nhân, và $\mathbf{u} = \mathbf{v}$.
:::

::: lean prop:kernel-injective
:::

Với một hàm số tổng quát, tính đơn ánh đòi hỏi xét mọi cặp điểm. Với một ánh xạ tuyến tính, chỉ cần xét các điểm bị biến thành $\mathbf{0}$. Phép lấy đạo hàm trên $\mathcal{P}_n$ không là đơn ánh, vì $D1 = D0 = 0$. Phép lấy tích phân $J \colon \mathcal{P}_n \to \mathcal{P}_{n+1}$ là đơn ánh: nếu $Jp = 0$ thì $p = DJp = 0$. Nó không là toàn ánh, vì mỗi giá trị $Jp$ đều có $(Jp)(0) = 0$, nên đa thức hằng $1$ không phải là một giá trị.

## Nghiệm của $T\mathbf{v} = \mathbf{w}$

Chương 2 đã chỉ ra rằng các nghiệm của $A\mathbf{x} = \mathbf{b}$ là một nghiệm riêng cộng với các nghiệm của $A\mathbf{x} = \mathbf{0}$ (@thm:solution-structure). Chứng minh ở đó chỉ dùng tính tuyến tính, nên kết quả đúng với mọi ánh xạ tuyến tính.

::: proposition prop:fibers (Nghiệm của một phương trình tuyến tính)
Cho $T \colon V \to W$ là ánh xạ tuyến tính, và $T\mathbf{v}_0 = \mathbf{w}$. Khi đó $T\mathbf{v} = \mathbf{w}$ khi và chỉ khi $\mathbf{v} - \mathbf{v}_0$ thuộc $\ker T$. Vậy các nghiệm của $T\mathbf{v} = \mathbf{w}$ là các vectơ $\mathbf{v}_0 + \mathbf{k}$ với $\mathbf{k}$ thuộc $\ker T$.
:::

::: proof
Theo tính tuyến tính, $T(\mathbf{v} - \mathbf{v}_0) = T\mathbf{v} - \mathbf{w}$. Vectơ này bằng $\mathbf{0}$ khi và chỉ khi $T\mathbf{v} = \mathbf{w}$.
:::

::: lean prop:fibers
:::

Như vậy tập nghiệm của $T\mathbf{v} = \mathbf{w}$ là tập rỗng khi $\mathbf{w}$ không thuộc ảnh, và trong trường hợp còn lại, nó là một bản sao của hạt nhân, tịnh tiến theo $\mathbf{v}_0$. @fig:fibers vẽ các bản sao đó cho một ánh xạ từ mặt phẳng vào đường thẳng. Mỗi tập nghiệm là một đường thẳng song song với hạt nhân, và các đường thẳng này phủ kín mặt phẳng mà không cắt nhau.

::: figure fig:fibers {fig=a1-fibers width=0.6}
Các tập nghiệm của $T(x, y) = x + 2y = w$ với $w = -2, -1, \dots, 3$. Hạt nhân, tức đường thẳng $x + 2y = 0$, được vẽ đậm. Mỗi tập nghiệm khác là hạt nhân tịnh tiến theo một nghiệm $\mathbf{v}_0$, ở đây $\mathbf{v}_0 = (w, 0)$.
:::

::: example ex:differential-equation (Một phương trình vi phân)
Tìm mọi đa thức $p$ thuộc $\mathcal{P}_3$ với $p' = 3x^2 + 1$. Một nghiệm là $p_0 = x^3 + x$. Hạt nhân của $D$ là tập các hằng số, nên theo @prop:fibers, các nghiệm là $x^3 + x + c$ với $c$ là số bất kỳ. Đây chính là hằng số tích phân trong giải tích. Ở đây nó xuất hiện dưới dạng hạt nhân của phép lấy đạo hàm.
:::

Bức tranh này cũng đúng với các phương trình vi phân tuyến tính của giải tích và vật lý. Mọi nghiệm của một phương trình như vậy là một nghiệm cộng với các nghiệm của phương trình thuần nhất, vì vế trái là một ánh xạ tuyến tính trên các hàm số.

::: pitfall pit:kernel-in-domain
Hạt nhân và ảnh nằm trong những không gian khác nhau. Với $T \colon \mathbb{R}^3 \to \mathbb{R}^2$, hạt nhân là một không gian con của $\mathbb{R}^3$ và ảnh là một không gian con của $\mathbb{R}^2$. Nói một vectơ thuộc cả hai tập là vô nghĩa, trừ khi $V = W$. Ngay cả với một toán tử, hai không gian con này vẫn có thể giao nhau: với $T(x, y) = (y, 0)$, cả hai đều là trục $x$.
:::

::: pitfall pit:kernel-zero
Hạt nhân $\{\mathbf{0}\}$ không phải tập rỗng: nó chứa vectơ không. Mỗi hạt nhân và mỗi ảnh đều là không gian con, nên đều chứa $\mathbf{0}$. Hạt nhân không bao giờ là tập rỗng.
:::

Thư viện Lean của cuốn sách này định nghĩa hạt nhân và ảnh là các tập hợp, chứng minh rằng chúng trùng với `LinearMap.ker` và `LinearMap.range` của Mathlib, và chứng minh @prop:kernel-image-subspaces cùng @prop:kernel-injective.

::: lean def:kernel
:::

::: check chk:kernel-and-image
1. Tìm hạt nhân và ảnh của ánh xạ $(x, y, z) \mapsto (x - y, y - z)$ từ $\mathbb{R}^3$ vào $\mathbb{R}^2$.
2. Ánh xạ $p \mapsto (p(0), p(1))$ từ $\mathcal{P}_2$ vào $\mathbb{R}^2$ có là đơn ánh không? Có là toàn ánh không?
3. Tìm mọi $p$ thuộc $\mathcal{P}_2$ với $p(0) = 2$, bằng cách dùng một nghiệm và hạt nhân của phép lấy giá trị tại $0$.
:::
