---
title: Dạng chính tắc địa phương
source: content/G3-curves-and-surfaces/01-space-curves/02-scv-canonical.md
source_hash: "b14a6a0e"
translator: agent
reviewed_by: ""
---

Một đường cong trông như thế nào gần một điểm của nó? Hệ khung Frenet tại điểm đó là hệ trục tự nhiên cho câu hỏi này, và khai triển Taylor của đường cong theo các trục này trả lời nó. Câu trả lời có ba phần, mỗi phần cho một mặt phẳng tọa độ của hệ khung, và đường bậc ba xoắn của @fig:scv-twisted-cubic đã cho thấy cả ba.

## Ba mặt phẳng

::: definition def:scv-osculating-plane (Các mặt phẳng của hệ khung)
Cho $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị với $\kappa(s) > 0$, và cho $\mathbf{T}, \mathbf{N}, \mathbf{B}$ là hệ khung của nó tại $s$. Mặt phẳng đi qua $\boldsymbol{\beta}(s)$ sinh bởi $\mathbf{T}$ và $\mathbf{N}$ là **mặt phẳng mật tiếp** của đường cong tại $s$. Mặt phẳng đi qua $\boldsymbol{\beta}(s)$ sinh bởi $\mathbf{N}$ và $\mathbf{B}$ là **mặt phẳng pháp** của nó, và mặt phẳng đi qua $\boldsymbol{\beta}(s)$ sinh bởi $\mathbf{T}$ và $\mathbf{B}$ là **mặt phẳng trực đạc** của nó.
:::

::: lean def:scv-osculating-plane
:::

Vậy mặt phẳng mật tiếp là tập các điểm $\mathbf{x}$ với $(\mathbf{x} - \boldsymbol{\beta}(s)) \cdot \mathbf{B} = 0$, mặt phẳng pháp có vectơ pháp tuyến $\mathbf{T}$ và mặt phẳng trực đạc có vectơ pháp tuyến $\mathbf{N}$. Đường tròn mật tiếp của N2 (@def:osculating-circle) nằm trong mặt phẳng mật tiếp. Với một đường cong có tham số bất kỳ, @eq:scv-frame-any cho thấy mặt phẳng mật tiếp tại $t$ là mặt phẳng đi qua $\boldsymbol{\gamma}(t)$ sinh bởi $\boldsymbol{\gamma}'(t)$ và $\boldsymbol{\gamma}''(t)$, với vectơ pháp tuyến $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}''$.

## Khai triển

::: proposition prop:scv-canonical-form (Dạng chính tắc địa phương)
Cho $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị lớp $C^3$ với $\kappa(0) > 0$, và viết $\kappa, \kappa', \tau$ và $\mathbf{T}, \mathbf{N}, \mathbf{B}$ cho các giá trị của chúng tại $s = 0$. Khi đó
$$ \boldsymbol{\beta}(s) - \boldsymbol{\beta}(0) = \Big(s - \frac{\kappa^2 s^3}{6}\Big)\mathbf{T} + \Big(\frac{\kappa s^2}{2} + \frac{\kappa' s^3}{6}\Big)\mathbf{N} + \frac{\kappa\tau s^3}{6}\,\mathbf{B} + \mathbf{R}(s) , $$ {#eq:scv-canonical}
với $\lVert \mathbf{R}(s) \rVert / |s|^3 \to 0$ khi $s \to 0$.
:::

::: proof
Vì $\boldsymbol{\beta}$ thuộc lớp $C^3$, định lý Taylor trên từng tọa độ cho $\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0) = s\boldsymbol{\beta}'(0) + \frac{s^2}{2}\boldsymbol{\beta}''(0) + \frac{s^3}{6}\boldsymbol{\beta}'''(0) + \mathbf{R}(s)$ với $\lVert \mathbf{R}(s) \rVert/|s|^3 \to 0$. Ở đây $\boldsymbol{\beta}' = \mathbf{T}$ và $\boldsymbol{\beta}'' = \mathbf{T}' = \kappa\mathbf{N}$. Gần $0$ độ cong $\kappa = \lVert \mathbf{T}' \rVert$ dương và thuộc lớp $C^1$, nên $\mathbf{N} = \mathbf{T}'/\kappa$ thuộc lớp $C^1$, và các phương trình Frenet cho
$$ \boldsymbol{\beta}''' = (\kappa\mathbf{N})' = \kappa'\mathbf{N} + \kappa(-\kappa\mathbf{T} + \tau\mathbf{B}) = -\kappa^2\mathbf{T} + \kappa'\mathbf{N} + \kappa\tau\mathbf{B} . $$
Ta đưa ba đạo hàm này tại $s = 0$ vào khai triển và gom các số hạng dọc theo $\mathbf{T}$, $\mathbf{N}$ và $\mathbf{B}$.
:::

Cho $x, y, z$ là các tọa độ của $\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)$ trong cơ sở $\mathbf{T}, \mathbf{N}, \mathbf{B}$. Bỏ qua các số hạng cấp cao hơn, @eq:scv-canonical nói rằng
$$ x \approx s , \qquad y \approx \frac{\kappa}{2}s^2 , \qquad z \approx \frac{\kappa\tau}{6}s^3 . $$
Ba hàm số này mô tả các hình chiếu của đường cong lên ba mặt phẳng của hệ khung, như trong @fig:scv-canonical.

- Trên mặt phẳng mật tiếp, hình chiếu gần với parabol $y = \kappa x^2/2$. Đường cong uốn về phía $\mathbf{N}$, và đường tròn mật tiếp, với $y = \kappa x^2/2 + O(x^4)$, bám theo nó tốt nhất.
- Trên mặt phẳng trực đạc, hình chiếu gần với đường bậc ba $z = \kappa\tau x^3/6$. Nếu $\tau \ne 0$, nó có một điểm uốn tại gốc tọa độ.
- Trên mặt phẳng pháp, $y \approx \kappa s^2/2$ và $z \approx \kappa\tau s^3/6$, nên $z^2 \approx \frac{2\tau^2}{9\kappa}y^3$. Hình chiếu có một điểm lùi, một điểm nhọn, với mũi nhọn tại gốc tọa độ và hai nhánh dọc theo $\mathbf{N}$.

::: figure fig:scv-canonical {fig=g3-scv-canonical width=1.0}
Đường đinh ốc $(\cos(s/\sqrt2), \sin(s/\sqrt2), s/\sqrt2)$, với $\kappa = \tau = 1/2$, gần $s = 0$ trong hệ khung Frenet của nó tại đó: các hình chiếu lên mặt phẳng mật tiếp, mặt phẳng trực đạc và mặt phẳng pháp (nét liền) và các đường cong của dạng chính tắc (nét đứt). Trục đứng của ô giữa và cả hai trục của ô bên phải được kéo giãn.
:::

Với đường bậc ba xoắn tại $t = 0$, các xấp xỉ này là chính xác. Tại đó hệ khung là cơ sở chính tắc, $s'(0) = 1$, $\kappa = 2$ và $\tau = 3$, và các bóng của @fig:scv-twisted-cubic là $y = x^2 = \frac{\kappa}{2}x^2$, $z = x^3 = \frac{\kappa\tau}{6}x^3$ và $z^2 = y^3 = \frac{2\tau^2}{9\kappa}y^3$.

## Đi xuyên qua mặt phẳng mật tiếp

Tọa độ $z$ là khoảng cách có dấu từ $\boldsymbol{\beta}(s)$ đến mặt phẳng mật tiếp tại $\boldsymbol{\beta}(0)$. Khai triển so sánh mặt phẳng này với mọi mặt phẳng khác đi qua điểm đó.

::: proposition prop:scv-osculating-contact (Mặt phẳng mật tiếp có tiếp xúc chặt nhất)
Cho $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị lớp $C^3$ với $\kappa(0) > 0$, và cho $P$ là một mặt phẳng đi qua $\boldsymbol{\beta}(0)$ với pháp tuyến đơn vị $\mathbf{u}$. Khoảng cách $d(s) = |(\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)) \cdot \mathbf{u}|$ thỏa mãn $d(s)/s^2 \to 0$ khi $s \to 0$ khi và chỉ khi $P$ là mặt phẳng mật tiếp. Trong trường hợp đó
$$ (\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)) \cdot \mathbf{B} = \frac{\kappa\tau}{6}s^3 + o(s^3) , $$
nên nếu $\tau(0) \ne 0$, đường cong đi xuyên qua mặt phẳng mật tiếp của nó tại $\boldsymbol{\beta}(0)$: nó nằm về phía của $\tau(0)\mathbf{B}$ với $s > 0$ nhỏ và về phía kia với $s < 0$ nhỏ.
:::

::: proof
Theo @eq:scv-canonical, $(\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)) \cdot \mathbf{u} = s(\mathbf{T} \cdot \mathbf{u}) + \frac{\kappa}{2}s^2(\mathbf{N} \cdot \mathbf{u}) + O(s^3)$. Chia cho $s^2$, biểu thức này dần tới $0$ khi và chỉ khi $\mathbf{T} \cdot \mathbf{u} = 0$ và $\kappa\,\mathbf{N} \cdot \mathbf{u} = 0$. Vì $\kappa > 0$, điều đó nghĩa là $\mathbf{u} = \pm\mathbf{B}$, nên $P$ là mặt phẳng mật tiếp. Với $\mathbf{u} = \mathbf{B}$ khai triển cho công thức, và số hạng chính $\kappa\tau s^3/6$ của nó có dấu của $\tau s$.
:::

Vậy một tiếp tuyến chạm đường cong đến cấp một. Mọi mặt phẳng chứa tiếp tuyến chạm nó đến cấp hai từ một phía, và chỉ có mặt phẳng mật tiếp chạm nó đến cấp hai và cắt xuyên qua nó. @fig:scv-osculating-cross cho thấy một đường đinh ốc đi xuyên qua mặt phẳng mật tiếp của nó. Một đường cong với $\tau = 0$ gần một điểm thì nằm yên trong mặt phẳng mật tiếp của nó ở đó, theo @prop:cur-torsion-zero-planar.

::: figure fig:scv-osculating-cross {fig=g3-scv-osculating-cross width=0.6}
Đường đinh ốc $(\cos t, \sin t, t/2)$ và mặt phẳng mật tiếp của nó tại $(1, 0, 0)$. Đường cong đến từ phía của $-\mathbf{B}$ (nét đứt, phía sau mặt phẳng), chạm mặt phẳng dọc theo $\mathbf{T}$ và rời đi về phía của $\mathbf{B}$, vì $\tau > 0$.
:::

Giờ đây dấu của độ xoắn có một hình ảnh. Nếu $\tau > 0$, đường cong đi xuyên qua mặt phẳng mật tiếp của nó theo hướng của $\mathbf{B}$, nên nó leo lên như một con vít thông thường. Nếu $\tau < 0$ nó đi qua theo chiều ngược lại.

::: check chk:scv-canonical
1. Tìm phương trình của mặt phẳng pháp và của mặt phẳng mật tiếp của đường đinh ốc $(\cos t, \sin t, t)$ tại $t = 0$.
2. Một đường cong có $\tau(0) < 0$. Với $s > 0$ nhỏ, $\boldsymbol{\beta}(s)$ nằm về phía nào của mặt phẳng mật tiếp của nó tại $\boldsymbol{\beta}(0)$?
3. Dùng @eq:scv-canonical để chứng tỏ rằng khoảng cách từ $\boldsymbol{\beta}(s)$ đến tiếp tuyến tại $\boldsymbol{\beta}(0)$ là $\frac{\kappa}{2}s^2 + O(s^3)$.
:::
