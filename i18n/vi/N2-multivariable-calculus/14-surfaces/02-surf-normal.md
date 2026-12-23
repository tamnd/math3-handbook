---
title: Vectơ pháp tuyến và mặt phẳng tiếp xúc
source: content/N2-multivariable-calculus/14-surfaces/02-surf-normal.md
source_hash: "724d75c8"
translator: agent
reviewed_by: ""
---

Tại một điểm của một đường cong, vận tốc $\boldsymbol{\gamma}'(t)$ cho phương của tiếp tuyến. Tại một điểm của một mặt, có hai vận tốc, $\mathbf{r}_u$ và $\mathbf{r}_v$, mỗi vận tốc dọc theo một đường tọa độ. Khi chúng không song song, chúng sinh ra một mặt phẳng, và tích có hướng của chúng trực giao với mặt phẳng này.

::: definition def:normal-vector (Vectơ pháp tuyến của một mảnh)
Cho $\mathbf{r}$ là một mặt tham số hóa với miền tham số $D$. **Vectơ pháp tuyến của mảnh** tại $(u, v) \in D$ là
$$ \mathbf{N}(u, v) = \mathbf{r}_u(u, v) \times \mathbf{r}_v(u, v) . $$
:::

::: lean def:normal-vector
:::

Theo @prop:cross-orthogonal, vectơ $\mathbf{N}$ trực giao với $\mathbf{r}_u$ và với $\mathbf{r}_v$, và độ dài của nó là diện tích của hình bình hành dựng trên $\mathbf{r}_u$ và $\mathbf{r}_v$. Cũng mệnh đề đó nói rằng $\mathbf{N} = \mathbf{0}$ đúng khi $\mathbf{r}_u$ và $\mathbf{r}_v$ song song, tức là khi một vectơ là bội của vectơ kia. Trong tọa độ,
$$ \mathbf{N} = \big( y_u z_v - z_u y_v, \ z_u x_v - x_u z_v, \ x_u y_v - y_u x_v \big) . $$ {#eq:surf-normal-coordinates}
Mỗi tọa độ là một định thức $2 \times 2$ của hai hàng của ma trận Jacobi của $\mathbf{r}$, nên $\mathbf{N} \ne \mathbf{0}$ đúng khi ma trận $3 \times 2$ này có hạng 2.

## Mảnh chính quy

Một phép tham số hóa có thể có $\mathbf{N} = \mathbf{0}$ tại một số điểm, và nó có thể phủ một điểm hai lần. Ta cho phép cả hai điều này trên biên của $D$, nơi chúng xảy ra với mặt cầu và mặt xuyến, nhưng không cho phép bên trong $D$.

::: definition def:regular-surface-patch (Mảnh mặt chính quy)
Một mặt tham số hóa $\mathbf{r}$ với miền tham số $D$ là một **mảnh mặt chính quy** nếu $\mathbf{r}$ là đơn ánh trên phần trong của $D$ và $\mathbf{N}(u, v) \ne \mathbf{0}$ với mỗi $(u, v)$ thuộc phần trong của $D$.
:::

::: lean def:regular-surface-patch
:::

Biên của $D$ có thể tích không, nên nó không làm thay đổi các tích phân của các mục tiếp theo. Đó là lý do ta cho phép các điểm xấu ở đó.

::: definition def:surf-tangent-plane (Mặt phẳng tiếp xúc của một mảnh)
Cho $\mathbf{r}$ là một mảnh mặt chính quy, cho $(u_0, v_0)$ là một điểm trong của $D$, và cho $\mathbf{p} = \mathbf{r}(u_0, v_0)$ và $\mathbf{N} = \mathbf{N}(u_0, v_0)$. [Mặt phẳng tiếp xúc của mảnh]{.idx} tại $\mathbf{p}$ là mặt phẳng đi qua $\mathbf{p}$ sinh bởi $\mathbf{r}_u(u_0, v_0)$ và $\mathbf{r}_v(u_0, v_0)$. Phương trình của nó là
$$ \mathbf{N} \cdot (\mathbf{x} - \mathbf{p}) = 0 . $$
:::

::: lean def:surf-tangent-plane
:::

Hai cách mô tả cho cùng một mặt phẳng. Cả hai vectơ $\mathbf{r}_u$ và $\mathbf{r}_v$ đều trực giao với $\mathbf{N}$, nên các điểm $\mathbf{p} + s\mathbf{r}_u + t\mathbf{r}_v$ thỏa phương trình. Ngược lại, mặt phẳng $\mathbf{N} \cdot (\mathbf{x} - \mathbf{p}) = 0$ có hai chiều, và nó chứa mặt phẳng sinh bởi $\mathbf{r}_u$ và $\mathbf{r}_v$, mặt phẳng này có hai chiều vì $\mathbf{N} \ne \mathbf{0}$.

Mặt phẳng tiếp xúc chứa vận tốc của mỗi đường cong trên mặt đi qua $\mathbf{p}$. Cho $t \mapsto (u(t), v(t))$ là một đường cong thuộc lớp $C^1$ trong $D$ với $(u(0), v(0)) = (u_0, v_0)$. Theo quy tắc dây chuyền (@thm:chain-rule-rn), đường cong $\boldsymbol{\gamma}(t) = \mathbf{r}(u(t), v(t))$ trên mặt có vận tốc
$$ \boldsymbol{\gamma}'(0) = u'(0) \, \mathbf{r}_u(u_0, v_0) + v'(0) \, \mathbf{r}_v(u_0, v_0) , $$ {#eq:surf-curve-velocity}
một tổ hợp của $\mathbf{r}_u$ và $\mathbf{r}_v$. @fig:surf-tangent-vectors cho thấy hai vận tốc, hình bình hành mà chúng sinh ra, và vectơ pháp tuyến.

::: figure fig:surf-tangent-vectors {fig=n2-tangent-vectors width=0.65}
Paraboloid $z = 2 - (x^2 + y^2)/2$ như một đồ thị. Tại điểm $\mathbf{p} = \mathbf{r}(0.6, 0.4)$, các vận tốc $\mathbf{r}_x = (1, 0, -0.6)$ và $\mathbf{r}_y = (0, 1, -0.4)$ của hai đường tọa độ sinh ra một mảnh của mặt phẳng tiếp xúc. Tích có hướng của chúng $\mathbf{N} = (0.6, 0.4, 1)$ trực giao với cả hai.
:::

## Ví dụ

::: example ex:surf-graph-normal (Pháp tuyến của một đồ thị)
Với đồ thị $\mathbf{r}(x, y) = (x, y, f(x, y))$, ta có $\mathbf{r}_x = (1, 0, f_x)$ và $\mathbf{r}_y = (0, 1, f_y)$, và @eq:surf-normal-coordinates cho
$$ \mathbf{N} = \mathbf{r}_x \times \mathbf{r}_y = \big( -f_x, \ -f_y, \ 1 \big) . $$ {#eq:surf-graph-normal}
Tọa độ thứ ba bằng 1, nên $\mathbf{N} \ne \mathbf{0}$ ở mọi nơi, và ánh xạ là đơn ánh vì nó giữ nguyên $x$ và $y$. Vậy mỗi đồ thị của một hàm thuộc lớp $C^1$ là một mảnh mặt chính quy. Vectơ $\mathbf{N}$ hướng lên trên, và nó bằng $-1$ nhân với pháp tuyến $(f_x, f_y, -1)$ của @def:tangent-plane, nên mặt phẳng tiếp xúc của mảnh là mặt phẳng tiếp xúc của Chương 4.
:::

::: example ex:surf-sphere-normal (Pháp tuyến của mặt cầu)
Với mặt cầu của @ex:surf-sphere,
$$ \mathbf{r}_\varphi = (a \cos\varphi \cos\theta, \ a \cos\varphi \sin\theta, \ -a \sin\varphi) , \qquad \mathbf{r}_\theta = (-a \sin\varphi \sin\theta, \ a \sin\varphi \cos\theta, \ 0) . $$
Theo @eq:surf-normal-coordinates,
$$ \mathbf{N} = \big( a^2 \sin^2\varphi \cos\theta, \ a^2 \sin^2\varphi \sin\theta, \ a^2 \sin\varphi \cos\varphi \big) = a \sin\varphi \, \mathbf{r}(\varphi, \theta) . $$ {#eq:surf-sphere-normal}
Vậy $\mathbf{N}$ là một bội của vectơ vị trí, và $\lVert \mathbf{N} \rVert = a \sin\varphi \cdot a = a^2 \sin\varphi$. Với $0 < \varphi < \pi$, ta có $\sin\varphi > 0$: pháp tuyến khác $\mathbf{0}$ và hướng ra ngoài mặt cầu. Tại các cực $\varphi = 0$ và $\varphi = \pi$, nó bằng $\mathbf{0}$, vì ở đó cả cạnh của hình chữ nhật đi đến một điểm và $\mathbf{r}_\theta = \mathbf{0}$. Các điểm này nằm trên biên của miền, nên mặt cầu là một mảnh mặt chính quy.
:::

::: example ex:surf-torus-normal (Pháp tuyến của mặt xuyến)
Với mặt xuyến @eq:surf-torus, đặt $w = R + a \cos v$. Khi đó
$$ \mathbf{r}_u = (-w \sin u, \ w \cos u, \ 0) , \qquad \mathbf{r}_v = (-a \sin v \cos u, \ -a \sin v \sin u, \ a \cos v) , $$
và
$$ \mathbf{N} = a w \, \big( \cos u \cos v, \ \sin u \cos v, \ \sin v \big) . $$
Vectơ trong ngoặc có độ dài 1, nên $\lVert \mathbf{N} \rVert = a (R + a \cos v)$, ít nhất là $a(R - a) > 0$. Mặt xuyến là một mảnh mặt chính quy, và pháp tuyến của nó không bao giờ bằng $\mathbf{0}$, kể cả trên biên của hình vuông.
:::

::: example ex:surf-revolution-normal (Pháp tuyến của một mặt tròn xoay)
Với mặt tròn xoay @eq:surf-revolution, $\mathbf{r}_t = (g' \cos\theta, \ g' \sin\theta, \ h')$ và $\mathbf{r}_\theta = (-g \sin\theta, \ g \cos\theta, \ 0)$, nên
$$ \mathbf{N} = g \, \big( -h' \cos\theta, \ -h' \sin\theta, \ g' \big) , \qquad \lVert \mathbf{N} \rVert = g \sqrt{g'^2 + h'^2} . $$ {#eq:surf-revolution-normal}
Pháp tuyến bằng $\mathbf{0}$ tại nơi đường cong sinh gặp trục ($g = 0$) hoặc dừng lại ($g' = h' = 0$). Mặt nón của @ex:surf-cylinder-cone có $g(s) = h(s) = s$, nên $\mathbf{N} = (-s \cos\theta, -s \sin\theta, s)$. Nó bằng $\mathbf{0}$ tại đỉnh, nơi mặt nón không có mặt phẳng tiếp xúc.
:::

::: pitfall pit:surf-bad-parameters (Pháp tuyến thuộc về ánh xạ)
Một pháp tuyến bằng không có thể đến từ một cách chọn tham số tồi chứ không phải từ mặt. Ánh xạ $\mathbf{r}(u, v) = (u^3, v, 0)$ trên $[-1, 1]^2$ tham số hóa một hình vuông trong mặt phẳng $xy$, nhưng $\mathbf{r}_u = (3u^2, 0, 0)$ bằng $\mathbf{0}$ với $u = 0$, nên $\mathbf{N} = \mathbf{0}$ trên cả một đường thẳng bên trong miền. Ánh xạ $\mathbf{r}(u, v) = (u, v, 0)$ tham số hóa cùng hình vuông đó với $\mathbf{N} = (0, 0, 1)$. Ngược lại, tại đỉnh của một mặt nón, không phép tham số hóa nào giúp được, vì mặt nón không có mặt phẳng tiếp xúc ở đó.
:::

## Điểm trơn của một mặt

Một mặt $S$ theo nghĩa của @sec:surf-parametrized có thể được phủ bởi nhiều mảnh, và một điểm có thể nằm trên biên của một miền và nằm bên trong một miền khác. Với mặt cầu, các điểm của nửa đường tròn $\theta = 0$ nằm trên biên của miền của @ex:surf-sphere, nhưng chúng nằm bên trong miền của cùng ánh xạ đó với $\theta$ trong $[-\pi, \pi]$.

Ta gọi một điểm $\mathbf{p}$ của $S$ là một [điểm trơn]{.idx} nếu có một mảnh mặt chính quy $\mathbf{r}$ phủ mọi điểm của $S$ gần $\mathbf{p}$ và $\mathbf{p} = \mathbf{r}(u_0, v_0)$ với một điểm trong $(u_0, v_0)$ của miền của nó. Khi đó $S$ có mặt phẳng tiếp xúc của @def:surf-tangent-plane tại $\mathbf{p}$. Hai mảnh như vậy cho cùng một mặt phẳng tiếp xúc, như ta chứng minh trong @sec:surf-reparametrization, nên mặt phẳng tiếp xúc thuộc về $S$. Mỗi điểm của một mặt cầu hoặc một mặt xuyến là một điểm trơn. Đỉnh của một mặt nón và các điểm trên các cạnh của một hình lập phương thì không.

::: check chk:surf-normal
1. Tính $\mathbf{N}$ với $\mathbf{r}(u, v) = (u, \ v, \ u^2 - v^2)$ tại $(1, 1)$, và cho phương trình của mặt phẳng tiếp xúc tại đó.
2. Chứng minh rằng mặt trụ của @ex:surf-cylinder-cone có $\mathbf{N} = (a \cos\theta, a \sin\theta, 0)$. Nó hướng vào trong mặt trụ hay ra ngoài?
:::
