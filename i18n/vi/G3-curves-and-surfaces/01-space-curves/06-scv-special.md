---
title: Các đường cong đặc biệt
source: content/G3-curves-and-surfaces/01-space-curves/06-scv-special.md
source_hash: "f508098f"
translator: agent
reviewed_by: ""
---

Các phương trình tự nhiên cho phép mô tả các lớp đường cong bằng những điều kiện trên $\kappa$ và $\tau$. Mục này làm điều đó cho bốn lớp. Đó là các đường cong trên một mặt cầu, các đường cong có vectơ tiếp tuyến luôn tạo một góc cố định với một phương, các đường cong có chung các đường pháp tuyến chính với một đường cong thứ hai, và các đường thân khai cùng các đường túc bế. Trong toàn bộ mục, $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị với $\kappa > 0$, thuộc lớp $C^4$ ở những chỗ ta lấy đạo hàm của $\kappa$ và $\tau$.

## Các đường cong trên mặt cầu

::: definition def:scv-spherical-curve (Đường cong cầu)
Một đường cong là một **đường cong cầu** nếu vết của nó nằm trên một mặt cầu $\lVert \mathbf{x} - \mathbf{c} \rVert = r$ với $r > 0$.
:::

::: lean def:scv-spherical-curve
:::

Một đường tròn trên mặt cầu có độ cong hằng không nhỏ hơn $1/r$, và một đường tròn lớn có độ cong $1/r$. Với các đường cong cầu khác, độ cong thay đổi, và độ xoắn phải khớp theo. Viết $\rho = 1/\kappa$ cho bán kính cong và $\sigma = 1/\tau$ ở những chỗ $\tau \ne 0$.

::: theorem thm:scv-spherical (Các đường cong trên mặt cầu)
Giả sử $\tau \ne 0$ trên khoảng xác định của $\boldsymbol{\beta}$. Khi đó $\boldsymbol{\beta}$ là một đường cong cầu khi và chỉ khi
$$ \rho\tau + (\rho'\sigma)' = 0 . $$ {#eq:scv-spherical}
Khi đó tâm của mặt cầu là $\mathbf{c} = \boldsymbol{\beta} + \rho\mathbf{N} + \rho'\sigma\mathbf{B}$, và bán kính của nó là $r$ với $r^2 = \rho^2 + (\rho'\sigma)^2$.
:::

::: proof
Cho $\boldsymbol{\beta}$ nằm trên mặt cầu tâm $\mathbf{c}$ bán kính $r$, và đặt $\mathbf{y} = \boldsymbol{\beta} - \mathbf{c}$. Lấy đạo hàm $\mathbf{y} \cdot \mathbf{y} = r^2$ ba lần bằng các phương trình Frenet:
$$ \mathbf{T} \cdot \mathbf{y} = 0 , \qquad \kappa\,\mathbf{N} \cdot \mathbf{y} + 1 = 0 , \qquad \tau\,\mathbf{B} \cdot \mathbf{y} = -\rho' . $$
Trong phương trình thứ ba ta đã dùng $(\mathbf{N} \cdot \mathbf{y})' = (-\kappa\mathbf{T} + \tau\mathbf{B}) \cdot \mathbf{y} + \mathbf{N} \cdot \mathbf{T}$ và $\mathbf{N} \cdot \mathbf{y} = -\rho$. Vậy $\mathbf{y} = -\rho\mathbf{N} - \rho'\sigma\mathbf{B}$, và điều này cho tâm và bán kính. Lấy đạo hàm $\mathbf{B} \cdot \mathbf{y} = -\rho'\sigma$ thêm một lần: $-\tau\,\mathbf{N} \cdot \mathbf{y} = -(\rho'\sigma)'$, tức là $\tau\rho = -(\rho'\sigma)'$.

Ngược lại, giả sử @eq:scv-spherical đúng và đặt $\mathbf{c} = \boldsymbol{\beta} + \rho\mathbf{N} + \rho'\sigma\mathbf{B}$. Theo các phương trình Frenet,
$$ \mathbf{c}' = \mathbf{T} + \rho'\mathbf{N} + \rho(-\kappa\mathbf{T} + \tau\mathbf{B}) + (\rho'\sigma)'\mathbf{B} - \rho'\sigma\tau\mathbf{N} = \big(\rho\tau + (\rho'\sigma)'\big)\mathbf{B} = \mathbf{0} . $$
Vậy $\mathbf{c}$ là một điểm cố định, và $\lVert \boldsymbol{\beta} - \mathbf{c} \rVert^2 = \rho^2 + (\rho'\sigma)^2$. Đạo hàm của vế phải là $2\rho\rho' + 2\rho'\sigma(\rho'\sigma)' = 2\rho\rho' - 2\rho'\sigma\rho\tau = 0$. Vậy khoảng cách đến $\mathbf{c}$ là hằng.
:::

Mặt cầu đi qua bốn điểm gần nhau của một đường cong dần tới mặt cầu có tâm $\boldsymbol{\beta} + \rho\mathbf{N} + \rho'\sigma\mathbf{B}$, gọi là [mặt cầu mật tiếp]{.idx} (@exr:scv-osculating-sphere). Định lý nói rằng một đường cong nằm trên một mặt cầu khi mặt cầu mật tiếp của nó không di chuyển. Tâm của mặt cầu này nằm trên đường thẳng đi qua tâm cong $\boldsymbol{\beta} + \rho\mathbf{N}$ theo phương $\mathbf{B}$, gọi là [trục cực]{.idx}.

::: example ex:scv-viviani-sphere (Đường cong Viviani trên mặt cầu của nó)
Đường cong Viviani của @ex:scv-viviani nằm trên mặt cầu $x^2 + y^2 + z^2 = 4$, vì $(1 + \cos t)^2 + \sin^2 t + 4\sin^2(t/2) = 2 + 2\cos t + 2 - 2\cos t = 4$. Tại $t = 1.2$, @fig:scv-spherical vẽ $\rho\mathbf{N}$ và $\rho'\sigma\mathbf{B}$ xuất phát từ điểm đó. Tổng của chúng kết thúc tại gốc tọa độ, tâm của mặt cầu. Công thức đúng ở những chỗ $\tau \ne 0$, tức là xa $t = \pi$. Tại $t = \pi$ độ xoắn bằng $0$, và $\rho'$ cũng vậy, vì $\kappa$ đạt cực đại tại đó.
:::

::: figure fig:scv-spherical {fig=g3-scv-spherical width=0.62}
Đường cong Viviani trên mặt cầu bán kính $2$. Từ điểm tại $t = 1.2$, vectơ $\rho\mathbf{N}$ đi tới tâm cong, và vectơ $\rho'\sigma\mathbf{B}$ đi tiếp tới tâm của mặt cầu.
:::

## Các đường đinh ốc tổng quát

::: definition def:scv-generalized-helix (Đường đinh ốc tổng quát)
Một đường cong là một **đường đinh ốc tổng quát** nếu có một vectơ đơn vị $\mathbf{u}$ và một hằng số $c$ với $\mathbf{T} \cdot \mathbf{u} = c$ tại mọi điểm: vectơ tiếp tuyến tạo một góc không đổi với một phương cố định.
:::

::: lean def:scv-generalized-helix
:::

Một đường đinh ốc tròn với trục $\mathbf{u}$ là một đường đinh ốc tổng quát. Một ví dụ khác là một đường cong quấn quanh một mặt trụ bất kỳ có trục $\mathbf{u}$ và đi lên theo một góc không đổi. Lancret phát biểu dấu hiệu nhận biết các đường cong này vào năm 1802, công bố năm 1806 [@lancret1806].

::: theorem thm:scv-lancret (Định lý Lancret)
Một đường cong tốc độ đơn vị với $\kappa > 0$ là một đường đinh ốc tổng quát khi và chỉ khi $\tau/\kappa$ là hằng.
:::

::: proof
Giả sử $\mathbf{T} \cdot \mathbf{u} = c$. Khi đó $0 = \mathbf{T}' \cdot \mathbf{u} = \kappa\,\mathbf{N} \cdot \mathbf{u}$, nên $\mathbf{u}$ nằm trong mặt phẳng của $\mathbf{T}$ và $\mathbf{B}$: $\mathbf{u} = \cos\theta\,\mathbf{T} + \sin\theta\,\mathbf{B}$, với $\cos\theta = c$ là hằng. Nếu $\sin\theta = 0$ thì $\mathbf{T} = \pm\mathbf{u}$ là hằng và $\kappa = 0$, điều đã bị loại trừ. Lấy đạo hàm:
$$ \mathbf{0} = \mathbf{u}' = (\kappa\cos\theta - \tau\sin\theta)\,\mathbf{N} , $$
nên $\tau/\kappa = \cot\theta$ là hằng. Ngược lại, giả sử $\tau/\kappa = \cot\theta$ với $0 < \theta < \pi$, và đặt $\mathbf{u} = \cos\theta\,\mathbf{T} + \sin\theta\,\mathbf{B}$. Cùng phép tính đó cho $\mathbf{u}' = \mathbf{0}$. Vậy $\mathbf{u}$ là một vectơ đơn vị cố định, và $\mathbf{T} \cdot \mathbf{u} = \cos\theta$.
:::

Đường cong $(3t - t^3, 3t^2, 3t + t^3)$ có $\kappa = \tau$ tại mọi điểm (@exr:scv-three-curves). Nó là một đường đinh ốc tổng quát với $\theta = \pi/4$, nhưng không phải một đường đinh ốc tròn, vì độ cong của nó thay đổi.

## Các đường cong Bertrand

::: definition def:scv-bertrand-curve (Đường cong Bertrand)
Một đường cong $\boldsymbol{\beta}$ với $\kappa > 0$ là một **đường cong Bertrand** nếu có một hàm $a \ne 0$ và một đường cong chính quy thứ hai $\bar{\boldsymbol{\beta}} = \boldsymbol{\beta} + a\mathbf{N}$ với $\bar\kappa > 0$, có pháp tuyến chính tại $\bar{\boldsymbol{\beta}}(s)$ là $\pm\mathbf{N}(s)$. Đường cong $\bar{\boldsymbol{\beta}}$ là một [đường cong bạn Bertrand]{.idx} của $\boldsymbol{\beta}$.
:::

::: lean def:scv-bertrand-curve
:::

Hai đường cong có chung các đường pháp tuyến chính. Năm 1850 Bertrand đã tìm ra những đường cong nào có đường cong bạn [@bertrand1850]. Hàm $a$ là hằng, vì $\bar{\boldsymbol{\beta}}' = (1 - a\kappa)\mathbf{T} + a'\mathbf{N} + a\tau\mathbf{B}$ phải trực giao với $\mathbf{N}$. Vậy khoảng cách giữa hai đường cong bạn là hằng. @exr:scv-bertrand chứng tỏ rằng một đường cong với $\tau \ne 0$ là một đường cong Bertrand khi và chỉ khi $a\kappa + b\tau = 1$ với các hằng số $a \ne 0$ và $b$. Mọi đường đinh ốc tròn đều là một đường cong Bertrand, và nó có vô số đường cong bạn.

## Đường thân khai và đường túc bế

Quấn một sợi dây lên một đường cong rồi tháo nó ra, giữ cho dây luôn căng. Đầu sợi dây vạch ra một đường thân khai.

::: definition def:scv-involute (Đường thân khai)
Cho $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị và $c$ là một hằng số. Đường cong $\boldsymbol{\iota}(s) = \boldsymbol{\beta}(s) + (c - s)\mathbf{T}(s)$ là một **đường thân khai** của $\boldsymbol{\beta}$.
:::

::: lean def:scv-involute
:::

Sợi dây có độ dài $c - s$ tính từ tiếp điểm $\boldsymbol{\beta}(s)$, nên đầu của nó ở tại $\boldsymbol{\iota}(s)$. Vì $\boldsymbol{\iota}' = \mathbf{T} + (c - s)\kappa\mathbf{N} - \mathbf{T} = (c - s)\kappa\mathbf{N}$ nên đường thân khai cắt mỗi tiếp tuyến của $\boldsymbol{\beta}$ theo một góc vuông. Đường thân khai của đường tròn đơn vị $(\cos s, \sin s)$ với $c = 0$ là $(\cos s + s\sin s, \, \sin s - s\cos s)$, hình bên trái của @fig:scv-involute.

::: definition def:scv-evolute (Đường túc bế)
Cho $\boldsymbol{\beta}$ là một đường cong phẳng tốc độ đơn vị với $\kappa > 0$. Đường cong $\mathbf{e}(s) = \boldsymbol{\beta}(s) + \rho(s)\mathbf{N}(s)$ gồm các tâm cong của nó là **đường túc bế** của nó.
:::

::: lean def:scv-evolute
:::

::: proposition prop:scv-evolute-centres (Đường túc bế)
Cho $\boldsymbol{\beta}$ là một đường cong phẳng tốc độ đơn vị với $\kappa > 0$ và $\kappa' \ne 0$ trên một khoảng. Khi đó $\mathbf{e}' = \rho'\mathbf{N}$. Vậy đường túc bế là chính quy, tiếp tuyến của nó tại $\mathbf{e}(s)$ là pháp tuyến của $\boldsymbol{\beta}$ tại $\boldsymbol{\beta}(s)$, và độ dài của nó từ $s_1$ đến $s_2$ là $\lvert \rho(s_2) - \rho(s_1) \rvert$. Đường cong $\boldsymbol{\beta}$ là một đường thân khai của đường túc bế của nó.
:::

::: proof
Với một đường cong phẳng, $\mathbf{N}' = -\kappa\mathbf{T}$, nên $\mathbf{e}' = \mathbf{T} + \rho'\mathbf{N} - \rho\kappa\mathbf{T} = \rho'\mathbf{N}$. Vì $\rho' = -\kappa'/\kappa^2 \ne 0$ nên $\rho'$ có một dấu cố định và $\mathbf{e}$ chính quy với độ dài $\int_{s_1}^{s_2} \lvert\rho'\rvert = \lvert \rho(s_2) - \rho(s_1) \rvert$. Giả sử $\rho' > 0$; trường hợp kia tương tự với các dấu đổi ngược. Độ dài cung của $\mathbf{e}$ tính từ $s_1$ là $u = \rho - \rho(s_1)$, và vectơ tiếp tuyến đơn vị của nó là $\mathbf{N}$. Đường thân khai của $\mathbf{e}$ với hằng số $c = -\rho(s_1)$ là $\mathbf{e} + (c - u)\mathbf{N} = \mathbf{e} - \rho\mathbf{N} = \boldsymbol{\beta}$.
:::

::: lean prop:scv-evolute-centres
:::

Vậy đường túc bế là đường cong mà mọi pháp tuyến đều tiếp xúc, và đường cong ban đầu là vết của đầu sợi dây được tháo ra từ đường túc bế của nó. Đường túc bế có một điểm lùi ở chỗ $\kappa' = 0$, tại một đỉnh của đường cong. Với parabol $y = x^2/2$, tham số hóa bởi $x = t$, tâm cong là $(-t^3, \, 1 + 3t^2/2)$ (@exr:scv-evolute-parabola). Đây là một parabol bán lập phương có điểm lùi tại đỉnh $t = 0$, hình bên phải của @fig:scv-involute.

::: figure fig:scv-involute {fig=g3-scv-involute width=1.0}
Bên trái: đường thân khai của đường tròn đơn vị, với năm sợi dây tiếp xúc với đường tròn. Bên phải: parabol $y = x^2/2$, một số pháp tuyến của nó, và đường túc bế $(-t^3, 1 + 3t^2/2)$ của nó, mà mọi pháp tuyến đều tiếp xúc.
:::

::: check chk:scv-special
1. Một đường cong trên mặt cầu bán kính $r$ có độ cong hằng $\kappa$. Chứng tỏ rằng nó là một đường tròn, với $\kappa \ge 1/r$.
2. Đường bậc ba xoắn $(t, t^2, t^3)$ có phải là một đường đinh ốc tổng quát không?
3. Tìm đường túc bế của đường tròn bán kính $R$.
:::
