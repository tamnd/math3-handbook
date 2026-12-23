---
title: Định hướng và thông lượng
source: content/N2-multivariable-calculus/14-surfaces/05-surf-flux.md
source_hash: "e4aff902"
translator: agent
reviewed_by: ""
---

Cho một chất lỏng chảy trong không gian với trường vận tốc $\mathbf{F}$, và giữ một tấm lưới phẳng nhỏ có diện tích $\Delta S$ trong dòng chảy. Bao nhiêu chất lỏng đi qua tấm lưới trong một khoảng thời gian ngắn $\Delta t$? Nếu $\mathbf{F}$ không đổi, chất lỏng đi qua lấp đầy một lăng trụ xiên có đáy là tấm lưới và cạnh bên là $\mathbf{F} \, \Delta t$. Cho $\mathbf{n}$ là một vectơ pháp tuyến đơn vị của tấm lưới. Chiều cao của lăng trụ là thành phần $|\mathbf{F} \cdot \mathbf{n}| \, \Delta t$ của cạnh bên theo $\mathbf{n}$, nên thể tích của nó là $|\mathbf{F} \cdot \mathbf{n}| \, \Delta t \, \Delta S$.

Dấu của $\mathbf{F} \cdot \mathbf{n}$ cho ta biết chiều. Nó dương khi chất lỏng đi qua về phía mà $\mathbf{n}$ hướng tới, và âm khi nó đi qua theo chiều ngược lại. Vậy tốc độ chảy qua tấm lưới là $(\mathbf{F} \cdot \mathbf{n}) \, \Delta S$, có kể dấu, và tốc độ chảy qua một mặt cong là tích phân của $\mathbf{F} \cdot \mathbf{n}$. Số này phụ thuộc vào cách chọn $\mathbf{n}$, nên trước hết ta phải chọn một phía của mặt.

## Định hướng

::: definition def:orientation-surface (Định hướng của một mặt)
Cho $S$ là một mặt. Một **định hướng** của $S$ là một ánh xạ liên tục $\mathbf{n}$ gán cho mỗi điểm trơn $\mathbf{p}$ của $S$ một vectơ đơn vị $\mathbf{n}(\mathbf{p})$ trực giao với mặt phẳng tiếp xúc của $S$ tại $\mathbf{p}$. Một mặt cùng với một định hướng là một [mặt định hướng]{.idx}, và một mặt có một định hướng là [định hướng được]{.idx}.
:::

::: lean def:orientation-surface
:::

Tại mỗi điểm trơn, có hai vectơ đơn vị trực giao với mặt phẳng tiếp xúc, và một định hướng chọn một trong hai vectơ đó một cách liên tục. Nếu $\mathbf{n}$ là một định hướng, thì $-\mathbf{n}$ cũng vậy.

Một mảnh mặt chính quy $\mathbf{r}$ cho một định hướng của các điểm $\mathbf{r}(u, v)$ với $(u, v)$ nằm trong $D$:
$$ \mathbf{n} = \frac{\mathbf{r}_u \times \mathbf{r}_v}{\lVert \mathbf{r}_u \times \mathbf{r}_v \rVert} . $$
Ta gọi nó là định hướng của mảnh. Với mặt cầu của @ex:surf-sphere-normal, đó là vectơ pháp tuyến đơn vị hướng ra ngoài $\mathbf{r}/a$, và công thức này liên tục trên toàn bộ mặt cầu, nên mặt cầu định hướng được. Điều tương tự đúng với mặt xuyến. Với một đồ thị, định hướng của mảnh $(x, y, f(x, y))$ hướng lên trên, theo @eq:surf-graph-normal. Với một mặt kín, chẳng hạn một mặt cầu, một mặt xuyến hoặc biên của một hình lập phương, ta dùng [pháp tuyến hướng ra ngoài]{.idx} trừ khi có nói khác.

## Dải Möbius

Lấy một dải giấy dài, xoắn một đầu nửa vòng, và dán hai đầu lại với nhau. Kết quả là một **dải Möbius**. Ta tham số hóa nó bằng một đoạn thẳng có độ dài 1, tâm của đoạn chạy quanh đường tròn bán kính 2 trong mặt phẳng $xy$, và đoạn quay nửa vòng trong khi tâm đi hết một vòng:
$$ \mathbf{r}(u, v) = \Big( \big( 2 + v \cos\tfrac{u}{2} \big) \cos u, \ \big( 2 + v \cos\tfrac{u}{2} \big) \sin u, \ v \sin\tfrac{u}{2} \Big) , \quad (u, v) \in [0, 2\pi] \times \big[ -\tfrac{1}{2}, \tfrac{1}{2} \big] . $$ {#eq:surf-mobius}
Với $u = 0$, đoạn thẳng nằm ngang và chạy từ $(1.5, 0, 0)$ đến $(2.5, 0, 0)$. Khi $u$ đi từ 0 đến $2\pi$, góc $u/2$ đi từ 0 đến $\pi$, nên đoạn thẳng bị lật ngược. Hai đầu của dải được dán với một chỗ xoắn: $\mathbf{r}(2\pi, v) = \mathbf{r}(0, -v)$.

Công thức xác định $\mathbf{r}$ với mọi $u$ thực, và nó lặp lại với $\mathbf{r}(u + 2\pi, v) = \mathbf{r}(u, -v)$. Vậy cùng ánh xạ đó trên $[u_0 - \pi, u_0 + \pi] \times [-\tfrac12, \tfrac12]$ cũng phủ dải, với đường nối ở phía bên kia, và mỗi điểm của dải không nằm trên mép của nó là một điểm trơn.

::: proposition prop:mobius-not-orientable (Dải Möbius không có định hướng)
Dải Möbius @eq:surf-mobius không định hướng được.
:::

::: proof
Trên đường tròn tâm $\mathbf{c}(u) = \mathbf{r}(u, 0) = (2\cos u, 2\sin u, 0)$, ta có $\mathbf{r}_u = (-2\sin u, 2\cos u, 0)$ và $\mathbf{r}_v = (\cos\tfrac{u}{2} \cos u, \ \cos\tfrac{u}{2} \sin u, \ \sin\tfrac{u}{2})$. Tích có hướng của chúng là
$$ \mathbf{N}(u, 0) = 2 \Big( \cos u \sin\tfrac{u}{2}, \ \sin u \sin\tfrac{u}{2}, \ -\cos\tfrac{u}{2} \Big) , $$
một vectơ có độ dài 2. Vậy $\mathbf{N}(0, 0) = (0, 0, -2)$, trong khi $\mathbf{N}(2\pi, 0) = (0, 0, 2)$, tại cùng một điểm $\mathbf{c}(0) = \mathbf{c}(2\pi) = (2, 0, 0)$.

Giả sử $\mathbf{n}$ là một định hướng của dải. Tại điểm $\mathbf{c}(u)$, vectơ $\mathbf{n}(\mathbf{c}(u))$ là một vectơ đơn vị trực giao với mặt phẳng tiếp xúc, nên nó bằng $\pm \mathbf{N}(u, 0)/2$. Đặt
$$ \lambda(u) = \mathbf{n}\big( \mathbf{c}(u) \big) \cdot \frac{\mathbf{N}(u, 0)}{2} , \quad 0 \le u \le 2\pi . $$
Khi đó $\lambda(u)$ bằng $1$ hoặc $-1$ với mỗi $u$, và $\lambda$ liên tục, vì $\mathbf{n}$, $\mathbf{c}$ và $\mathbf{N}$ liên tục. Theo định lý giá trị trung gian, một hàm liên tục trên một khoảng chỉ nhận các giá trị $\pm 1$ là hàm hằng. Nhưng $\mathbf{n}(\mathbf{c}(2\pi)) = \mathbf{n}(\mathbf{c}(0))$ và $\mathbf{N}(2\pi, 0) = -\mathbf{N}(0, 0)$, nên $\lambda(2\pi) = -\lambda(0)$. Đây là một mâu thuẫn.
:::

::: lean prop:mobius-not-orientable
:::

@fig:surf-mobius minh họa chứng minh: mang một vectơ pháp tuyến đi một vòng quanh đường tròn tâm, giữ cho nó liên tục, và nó quay về hướng sang phía bên kia. Dải chỉ có một phía. Một con kiến đi dọc theo đường tròn tâm trở về điểm xuất phát trong tư thế lộn ngược: nó đứng trên tờ giấy tại cùng chỗ, nhưng trên mặt giấy đã ở bên dưới nó lúc bắt đầu.

::: figure fig:surf-mobius {fig=n2-mobius width=0.75}
Dải Möbius @eq:surf-mobius. Các mũi tên cho thấy pháp tuyến $\mathbf{N}(u, 0)/2$ tại tám điểm của đường tròn tâm, với $u = 0, \pi/4, \dots, 7\pi/4$, và tại điểm cuối $u = 2\pi$. Pháp tuyến quay liên tục, và ở điểm cuối, nó hướng lên tại nơi lúc đầu nó hướng xuống. Mũi tên đậm tại $u = 0$ và mũi tên nhạt tại $u = 2\pi$ nằm tại cùng một điểm. Các phần của mũi tên nằm sau dải hiện mờ qua dải.
:::

## Thông lượng

::: definition def:flux-integral (Tích phân thông lượng)
Cho $\mathbf{r}$ là một mảnh mặt chính quy với miền tham số $D$, cho $S = \mathbf{r}(D)$, và cho $\mathbf{F}$ là một trường vectơ liên tục trên một tập mở chứa $S$. **Tích phân thông lượng** của $\mathbf{F}$ qua $S$ là
$$ \iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_D \mathbf{F}\big( \mathbf{r}(u, v) \big) \cdot \big( \mathbf{r}_u \times \mathbf{r}_v \big) \, dA . $$ {#eq:surf-flux}
Lấy một mặt định hướng gồm hữu hạn mảnh có các ảnh chỉ gặp nhau dọc theo các cạnh của chúng, và cho mỗi mảnh định hướng của mặt. Khi đó tích phân thông lượng là tổng các tích phân trên các mảnh.
:::

::: lean def:flux-integral
:::

Ký hiệu $d\mathbf{S} = (\mathbf{r}_u \times \mathbf{r}_v) \, du \, dv$ là [phần tử diện tích vectơ]{.idx}. Vì $\mathbf{r}_u \times \mathbf{r}_v = \mathbf{n} \, \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert$ bên trong $D$, trong đó $\mathbf{n}$ là định hướng của mảnh, ta có $d\mathbf{S} = \mathbf{n} \, dS$ và
$$ \iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_S \mathbf{F} \cdot \mathbf{n} \, dS . $$ {#eq:surf-flux-normal}
Thông lượng là tích phân mặt của thành phần pháp tuyến của $\mathbf{F}$, như trong hình ảnh chất lỏng ở đầu mục này. @fig:surf-flux-through-surface cho thấy một trường đi qua một mặt, và thành phần pháp tuyến của nó tại một số điểm.

::: figure fig:surf-flux-through-surface {fig=n2-flux-through-surface width=0.7}
Trường không đổi $\mathbf{F} = (0.4, 0.2, 1)$, vẽ bằng màu xám, đi qua đồ thị của $f(x, y) = 0.3 \sin(x) \cos(y)$ trên hình vuông $[-1.5, 1.5]^2$. Các mũi tên có màu là các vectơ pháp tuyến đơn vị $\mathbf{n}$ của định hướng lên trên. Thông lượng qua mặt là tích phân của $\mathbf{F} \cdot \mathbf{n}$, ở đây dương tại mỗi điểm, vì trường đi lên qua mặt ở mọi nơi.
:::

Nếu ta dùng $-\mathbf{n}$ thay cho $\mathbf{n}$, thông lượng đổi dấu. Trên một mặt định hướng được, thông lượng chỉ có ý nghĩa sau khi ta cố định định hướng. Trên dải Möbius, nó hoàn toàn không có ý nghĩa.

## Ví dụ

::: example ex:surf-radial-flux (Một trường xuyên tâm qua một mặt cầu)
Cho $\mathbf{F}(\mathbf{x}) = \mathbf{x}$, và cho $S$ là mặt cầu bán kính $a$ với pháp tuyến hướng ra ngoài. Theo @eq:surf-sphere-normal, $\mathbf{N} = a \sin\varphi \, \mathbf{r}$, nên
$$ \mathbf{F}(\mathbf{r}) \cdot \mathbf{N} = a \sin\varphi \, \lVert \mathbf{r} \rVert^2 = a^3 \sin\varphi , \qquad \iint_S \mathbf{F} \cdot d\mathbf{S} = \int_0^{2\pi} \int_0^\pi a^3 \sin\varphi \, d\varphi \, d\theta = 4\pi a^3 . $$
Với @eq:surf-flux-normal thì nhanh hơn: trên mặt cầu, $\mathbf{F} \cdot \mathbf{n} = \mathbf{x} \cdot \mathbf{x}/a = a$, nên thông lượng bằng $a$ nhân với diện tích $4\pi a^2$.
:::

::: example ex:surf-inverse-square (Một trường tỉ lệ nghịch với bình phương)
Điện trường của một điện tích điểm tại gốc tọa độ là một bội của $\mathbf{E}(\mathbf{x}) = \mathbf{x} / \lVert \mathbf{x} \rVert^3$. Độ dài $1/\lVert \mathbf{x} \rVert^2$ của nó giảm theo bình phương của khoảng cách. Trên mặt cầu bán kính $a$ với pháp tuyến hướng ra ngoài, $\mathbf{E} \cdot \mathbf{n} = (\mathbf{x}/a^3) \cdot (\mathbf{x}/a) = 1/a^2$, nên
$$ \iint_S \mathbf{E} \cdot d\mathbf{S} = \frac{1}{a^2} \cdot 4\pi a^2 = 4\pi . $$
Thông lượng như nhau với mọi bán kính. Trường yếu đi theo khoảng cách với cùng tốc độ mà diện tích của mặt cầu tăng lên. Trong Chương 15, định lý Gauss giải thích điều này, và cho thấy thông lượng bằng $4\pi$ qua mỗi mặt kín bao quanh gốc tọa độ.
:::

Với một đồ thị $z = f(x, y)$ trên $D$ với định hướng lên trên, @eq:surf-graph-normal cho thông lượng của $\mathbf{F} = (P, Q, R)$ là
$$ \iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_D \big( -P f_x - Q f_y + R \big) \, dA , $$ {#eq:surf-graph-flux}
trong đó $P$, $Q$ và $R$ được tính tại $(x, y, f(x, y))$. Mưa rơi thẳng xuống có trường $\mathbf{F} = (0, 0, -c)$, và công thức cho $-c \operatorname{area}(D)$ với mỗi mái nhà $z = f(x, y)$ trên $D$. Lượng mưa mà một mái nhà hứng được chỉ phụ thuộc vào bóng của nó, không phụ thuộc vào hình dạng của nó.

::: example ex:surf-cube-flux (Thông lượng ra khỏi một hình lập phương)
Cho $S$ là biên của hình lập phương $[0, 1]^3$ với pháp tuyến hướng ra ngoài, và cho $\mathbf{F}(x, y, z) = (x, y, z)$. Trên mỗi mặt, pháp tuyến hướng ra ngoài là một vectơ hằng $\pm \mathbf{e}_i$, và ta dùng @eq:surf-flux-normal cho từng mặt. Trên mặt $x = 1$, ta có $\mathbf{n} = \mathbf{e}_1$ và $\mathbf{F} \cdot \mathbf{n} = x = 1$, nên mặt này cho diện tích 1 của nó. Trên mặt $x = 0$, ta có $\mathbf{n} = -\mathbf{e}_1$ và $\mathbf{F} \cdot \mathbf{n} = -x = 0$. Bốn mặt còn lại hành xử tương tự, và thông lượng ra khỏi hình lập phương là $1 + 1 + 1 = 3$. Đây là 3 lần thể tích của hình lập phương. Trong Chương 15, ta sẽ thấy vì sao: số 3 là độ phân kỳ $\partial x/\partial x + \partial y/\partial y + \partial z/\partial z$ của trường này.
:::

::: check chk:surf-flux
1. Tính thông lượng của $\mathbf{F} = (0, 0, z)$ ra khỏi mặt cầu bán kính $a$. Dùng @ex:surf-sphere-z2.
2. Tính thông lượng của $\mathbf{F} = (y, -x, 0)$ ra khỏi mặt cầu bán kính $a$. Giải thích kết quả bằng hướng của trường.
:::
