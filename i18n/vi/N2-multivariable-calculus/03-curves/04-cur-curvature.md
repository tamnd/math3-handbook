---
title: Độ cong
source: content/N2-multivariable-calculus/03-curves/04-cur-curvature.md
source_hash: "a9aaac17"
translator: agent
reviewed_by: ""
---

Một đường thẳng không uốn, một đường tròn nhỏ uốn gắt, và một đường tròn lớn uốn nhẹ. Độ cong gán một con số cho điều này. Với một đường cong tốc độ đơn vị, vận tốc là vectơ tiếp tuyến đơn vị, và độ cong là tốc độ quay của vectơ tiếp tuyến đơn vị khi ta di chuyển dọc theo đường cong.

## Độ cong của một đường cong tốc độ đơn vị

Cho $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị lớp $C^2$, và viết $\mathbf{T}(s) = \boldsymbol{\beta}'(s)$ cho vectơ tiếp tuyến đơn vị của nó. Vì $\mathbf{T} \cdot \mathbf{T} = 1$, quy tắc tích @eq:cur-product-rules cho $2\mathbf{T} \cdot \mathbf{T}' = 0$. Vậy gia tốc $\mathbf{T}' = \boldsymbol{\beta}''$ của một đường cong tốc độ đơn vị trực giao với đường cong: nó đổi hướng của chuyển động mà không đổi tốc độ.

::: definition def:curvature (Độ cong)
**Độ cong** của một đường cong tốc độ đơn vị $\boldsymbol{\beta}$ lớp $C^2$ là $\kappa(s) = \lVert \boldsymbol{\beta}''(s) \rVert = \lVert \mathbf{T}'(s) \rVert$. Độ cong của một đường cong chính quy $\boldsymbol{\gamma}$ lớp $C^2$ tại $t$ là độ cong của tham số hóa lại theo độ dài cung của nó (@thm:arc-length-parametrization) tại điểm $s(t)$.
:::

::: lean def:curvature
:::

Hai tham số hóa tốc độ đơn vị sai khác nhau bởi $s \mapsto \pm s + c$, nên chúng có cùng $\boldsymbol{\beta}''$ nếu không kể thứ tự các điểm, và độ cong không phụ thuộc vào cách chọn. Nếu ta đảo hướng, $\mathbf{T}$ đổi dấu nhưng $\lVert \mathbf{T}' \rVert$ thì không.

::: example ex:cur-line-circle (Đường thẳng và đường tròn)
1. Đường thẳng $\boldsymbol{\beta}(s) = \mathbf{a} + s\mathbf{u}$ với $\lVert \mathbf{u} \rVert = 1$ có $\boldsymbol{\beta}'' = \mathbf{0}$, nên độ cong của nó bằng 0. Ngược lại, nếu $\kappa = 0$ trên một khoảng, thì $\mathbf{T}' = \mathbf{0}$, nên $\mathbf{T}$ không đổi theo @prop:zero-derivative-constant, và đường cong là một mảnh của một đường thẳng.
2. Đường tròn bán kính $r$ theo độ dài cung là $\boldsymbol{\beta}(s) = (r\cos(s/r), r\sin(s/r))$. Khi đó $\boldsymbol{\beta}''(s) = -\tfrac{1}{r}(\cos(s/r), \sin(s/r))$, và độ cong bằng $1/r$ tại mỗi điểm. Một đường tròn nhỏ có độ cong lớn.
:::

## Công thức cho mọi tham số

Tham số độ dài cung hiếm khi tường minh (@pit:cur-arc-length-explicit), nên ta cần độ cong theo tham số đã cho. Trong $\mathbb{R}^3$ tích có hướng cho một công thức, và một đường cong phẳng là một đường cong trong không gian có tọa độ thứ ba bằng 0.

::: proposition prop:curvature-plane-formula (Độ cong theo mọi tham số) {lean="none: chứng minh cần phép tham số hóa lại theo độ dài cung, mà thư viện này chưa phát biểu"}
Cho $\boldsymbol{\gamma}$ là một đường cong chính quy lớp $C^2$ trong $\mathbb{R}^3$. Độ cong của nó là
$$ \kappa = \frac{\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert}{\lVert \boldsymbol{\gamma}' \rVert^3} . $$ {#eq:cur-curvature-space}
Với một đường cong phẳng $\boldsymbol{\gamma}(t) = (x(t), y(t))$ công thức này là
$$ \kappa = \frac{|x'y'' - y'x''|}{(x'^2 + y'^2)^{3/2}} . $$ {#eq:cur-curvature-plane}
:::

::: proof
Cho $v = \lVert \boldsymbol{\gamma}' \rVert$ là tốc độ, đạo hàm của hàm độ dài cung $s(t)$. Ta có $\boldsymbol{\gamma}(t) = \boldsymbol{\beta}(s(t))$, trong đó $\boldsymbol{\beta}$ là tham số hóa lại tốc độ đơn vị. Theo quy tắc dây chuyền và quy tắc tích,
$$ \boldsymbol{\gamma}' = v \, \mathbf{T} , \qquad \boldsymbol{\gamma}'' = v' \, \mathbf{T} + v^2 \, \mathbf{T}' , $$
trong đó $\mathbf{T}$ và $\mathbf{T}'$ được lấy tại $s(t)$, và $\mathbf{T}'$ là đạo hàm theo $s$. Vì $\mathbf{T} \times \mathbf{T} = \mathbf{0}$ (@prop:cross-rules),
$$ \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = v^3 \, \mathbf{T} \times \mathbf{T}' . $$
Các vectơ $\mathbf{T}$ và $\mathbf{T}'$ trực giao và $\lVert \mathbf{T} \rVert = 1$, nên đồng nhất thức Lagrange của @prop:cross-orthogonal cho $\lVert \mathbf{T} \times \mathbf{T}' \rVert = \lVert \mathbf{T}' \rVert = \kappa$. Điều này chứng minh @eq:cur-curvature-space. Với đường cong phẳng ta lấy $\boldsymbol{\gamma} = (x, y, 0)$. Khi đó $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (0, 0, x'y'' - y'x'')$, và @eq:cur-curvature-space trở thành @eq:cur-curvature-plane.
:::

Đồ thị của một hàm $f$ lớp $C^2$ là đường cong $(t, f(t))$, với $x' = 1$ và $x'' = 0$. Vậy độ cong của nó là
$$ \kappa = \frac{|f''|}{(1 + f'^2)^{3/2}} . $$ {#eq:cur-curvature-graph}
Tại một điểm có $f' = 0$ độ cong bằng $|f''|$. Đạo hàm cấp hai của N1 chỉ đo độ uốn của một đồ thị ở những nơi tiếp tuyến nằm ngang; ở những nơi khác hệ số góc tham gia qua mẫu số.

::: example ex:cur-curvature-examples (Độ cong của một parabol và của một elip)
1. Với parabol $y = x^2$, @eq:cur-curvature-graph cho $\kappa = 2/(1 + 4x^2)^{3/2}$. Độ cong lớn nhất, bằng 2, tại đỉnh, và nó dần tới 0 khi parabol trở nên thẳng hơn ở xa.
2. Với elip $(a\cos t, b\sin t)$ với $a, b > 0$, $x'y'' - y'x'' = (-a\sin t)(-b\sin t) - (b\cos t)(-a\cos t) = ab$. Vậy
$$ \kappa(t) = \frac{ab}{(a^2\sin^2 t + b^2\cos^2 t)^{3/2}} . $$
Với $a > b$ độ cong lớn nhất, bằng $a/b^2$, tại các đầu $(\pm a, 0)$ của trục dài, và nhỏ nhất, bằng $b/a^2$, tại các đầu của trục ngắn. Với $a = b = r$ ta lại được đường tròn, với $\kappa = 1/r$.
:::

## Độ cong có dấu và đường tròn mật tiếp

Với một đường cong phẳng ta còn có thể biết nó uốn về phía nào. Cho $J(x, y) = (-y, x)$ là phép quay một góc vuông. Với một đường cong phẳng tốc độ đơn vị, $\mathbf{T}'$ trực giao với $\mathbf{T}$, nên nó là một bội của $J\mathbf{T}$:
$$ \mathbf{T}'(s) = k(s) \, J\mathbf{T}(s) , \qquad k = x'y'' - y'x'' . $$ {#eq:cur-signed-curvature}
Số $k$ là [độ cong có dấu]{.idx}, và $\kappa = |k|$. Nó dương ở những nơi đường cong rẽ trái, ngược chiều kim đồng hồ, và âm ở những nơi nó rẽ phải. Tại một [điểm uốn]{.idx} nó đổi dấu. Với một đường cong có tham số bất kỳ, độ cong có dấu là $(x'y'' - y'x'')/(x'^2 + y'^2)^{3/2}$, theo chứng minh của @prop:curvature-plane-formula.

Những người thiết kế đường cong cho ô tô và tàu thủy vẽ độ cong như một cái lược: tại nhiều điểm của đường cong một răng lược chĩa ra dọc theo pháp tuyến, với độ dài tỉ lệ với $|k|$, như trong @fig:cur-curvature-comb. Ở nơi các răng đổi phía, đường cong có một điểm uốn. Một bước nhảy trong độ dài các răng cho thấy một bước nhảy trong độ cong, mà mắt nhìn thấy như một khuyết tật trong ánh phản chiếu của một bề mặt được đánh bóng.

::: figure fig:cur-curvature-comb {fig=n2-curvature-comb width=0.9}
Lược độ cong của đường cong $y = x^3 - x$ với $-1.3 \le x \le 1.3$. Mỗi răng bắt đầu trên đường cong và kết thúc tại điểm $\boldsymbol{\gamma} - 0.1\,k\,J\mathbf{T}$, nên nó có độ dài $0.1\,|k|$ và chĩa về phía ngược với phía đường cong uốn tới. Các răng đổi phía tại điểm uốn $(0, 0)$, và chúng dài nhất gần hai chỗ uốn tại $x = \pm 1/\sqrt{3}$.
:::

Đường tròn khớp với một đường cong tốt nhất tại một điểm có cùng tiếp tuyến và cùng độ cong tại đó, và nó nằm về phía mà đường cong uốn tới.

::: definition def:osculating-circle (Đường tròn mật tiếp)
Cho $\boldsymbol{\gamma}$ là một đường cong chính quy lớp $C^2$ trong mặt phẳng với độ cong $\kappa(t) > 0$. Cho $\mathbf{N}(t) = \mathbf{T}'/\kappa$ là vectơ đơn vị theo hướng của $\mathbf{T}'$, đạo hàm lấy theo độ dài cung. **Đường tròn mật tiếp** của $\boldsymbol{\gamma}$ tại $t$ là đường tròn có bán kính $\rho = 1/\kappa(t)$ và tâm $\boldsymbol{\gamma}(t) + \rho \, \mathbf{N}(t)$.
:::

::: lean def:osculating-circle
:::

Số $\rho = 1/\kappa$ là [bán kính cong]{.idx}, và tâm của đường tròn mật tiếp là [tâm cong]{.idx}. Tên tiếng Anh osculating circle bắt nguồn từ chữ Latin osculari, hôn. Đường tròn đi qua $\boldsymbol{\gamma}(t)$, tiếp tuyến của nó tại đó là tiếp tuyến của đường cong, và độ cong $1/\rho$ của nó bằng độ cong của đường cong. @exr:cur-osculating-contact cho thấy không đường tròn nào khác khớp với đường cong sát như vậy. Ở khoảng cách $h$ dọc theo đường cong, khoảng cách từ đường cong tới đường tròn nhiều nhất là cỡ $h^3$. Với mỗi đường tròn khác tiếp xúc với đường cong nó là cỡ $h^2$.

::: example ex:cur-osculating-parabola (Các đường tròn mật tiếp của một parabol)
Với $y = x^2$ tại đỉnh, $\kappa = 2$, nên đường tròn mật tiếp có bán kính $1/2$ và tâm $(0, 1/2)$. Tại điểm $(1/2, 1/4)$ ta có $f' = 1$ và $f'' = 2$, nên $\kappa = 2/2^{3/2} = 1/\sqrt{2}$ và $\rho = \sqrt{2}$. Đường cong rẽ trái tại đó, nên $\mathbf{N} = J\mathbf{T} = (-1, 1)/\sqrt{2}$, và tâm là $(1/2, 1/4) + (-1, 1) = (-1/2, 5/4)$. @fig:cur-osculating-circle cho thấy cả hai đường tròn.
:::

::: figure fig:cur-osculating-circle {fig=n2-osculating-circle width=0.6}
Parabol $y = x^2$ với các đường tròn mật tiếp của nó tại đỉnh, bán kính $1/2$, và tại điểm $(1/2, 1/4)$, bán kính $\sqrt{2}$. Mỗi đường tròn có cùng tiếp tuyến và cùng độ cong với parabol tại tiếp điểm, và tâm của nó nằm trên pháp tuyến về phía mà parabol uốn tới.
:::

::: check chk:cur-curvature
1. Tìm độ cong của đường cong $y = \ln x$ tại $x = 1$, và đường tròn mật tiếp của nó tại đó.
2. Tìm độ cong của đường đinh ốc $(\cos t, \sin t, t)$ bằng @eq:cur-curvature-space.
:::
