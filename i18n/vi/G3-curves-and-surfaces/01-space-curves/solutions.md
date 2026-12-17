---
title: Lời giải
source: content/G3-curves-and-surfaces/01-space-curves/solutions.md
source_hash: "e247601a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:scv-any-parameter
1. $\boldsymbol{\gamma}' = (-2\sin t, 2\cos t, 1)$, $\boldsymbol{\gamma}'' = (-2\cos t, -2\sin t, 0)$ và $\boldsymbol{\gamma}''' = (2\sin t, -2\cos t, 0)$. Vậy $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (2\sin t, -2\cos t, 4)$, với $\lVert \cdot \rVert^2 = 20$, và định thức bằng $4$. Khi đó $\kappa = \sqrt{20}/5^{3/2} = 2/5$ và $\tau = 4/20 = 1/5$. @ex:cur-helix-frenet với $r = 2$ và $c = 1$ cho $r/(r^2 + c^2) = 2/5$ và $c/(r^2 + c^2) = 1/5$.
2. Với $\boldsymbol{\delta}(t) = \boldsymbol{\gamma}(2t)$, $\boldsymbol{\delta}' = 2\boldsymbol{\gamma}'$ và $\boldsymbol{\delta}'' = 4\boldsymbol{\gamma}''$, nên $\boldsymbol{\delta}' \times \boldsymbol{\delta}'' = 8\,\boldsymbol{\gamma}' \times \boldsymbol{\gamma}''$. Trùng pháp tuyến không đổi, và thừa số $8$ triệt tiêu với $\lVert \boldsymbol{\delta}' \rVert^3 = 8\lVert \boldsymbol{\gamma}' \rVert^3$ trong $\kappa$.
3. Tại $t = \pi/4$: $\boldsymbol{\gamma}' = (-\tfrac{\sqrt2}{2}, \tfrac{\sqrt2}{2}, -2)$, $\boldsymbol{\gamma}'' = (-\tfrac{\sqrt2}{2}, -\tfrac{\sqrt2}{2}, 0)$, $\boldsymbol{\gamma}''' = (\tfrac{\sqrt2}{2}, -\tfrac{\sqrt2}{2}, 8)$. Tích có hướng là $(-\sqrt{2}, \sqrt{2}, 1)$, có bình phương chuẩn bằng $5$, và tích vô hướng của nó với $\boldsymbol{\gamma}'''$ là $-1 - 1 + 8 = 6$. Vậy $\tau = 6/5$.
:::

::: answer chk:scv-canonical
1. Tại $t = 0$ điểm là $(1, 0, 0)$, $\boldsymbol{\gamma}' = (0, 1, 1)$ và $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (0, -1, 1)$. Mặt phẳng pháp là $y + z = 0$, và mặt phẳng mật tiếp là $z = y$.
2. Theo @eq:scv-canonical, tọa độ theo $\mathbf{B}$ của $\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)$ là $\kappa\tau s^3/6 + O(s^4)$. Nó âm với $s > 0$ nhỏ, nên điểm nằm ở phía mà $-\mathbf{B}$ chỉ vào.
3. Khoảng cách đến tiếp tuyến là độ dài của phần trực giao với $\mathbf{T}$, tức là của $(\kappa s^2/2 + O(s^3))\mathbf{N} + O(s^3)\mathbf{B}$. Độ dài này là $\kappa s^2/2 + O(s^3)$.
:::

::: answer chk:scv-rigid-motions
1. Ánh xạ thứ nhất có ma trận với các hàng $(0, 1, 0)$, $(1, 0, 0)$, $(0, 0, 1)$, có định thức $-1$, nên nó là phép dời hình nghịch. Ánh xạ thứ hai là một phép quay góc $\pi$ quanh trục $z$, có định thức $1$, theo sau là một phép tịnh tiến, nên nó là phép dời hình thuận.
2. Không. Ánh xạ $M(\mathbf{x}) = \lVert \mathbf{x} \rVert\,\mathbf{e}_1$ giữ nguyên chuẩn, nhưng $M(\mathbf{e}_1) = M(\mathbf{e}_2)$ trong khi $\lVert \mathbf{e}_1 - \mathbf{e}_2 \rVert = \sqrt{2}$.
3. Đường cong là ảnh của đường bậc ba xoắn qua phép đối xứng $(x, y, z) \mapsto (-x, y, z)$, là một phép dời hình nghịch. Theo @prop:scv-invariance, độ xoắn của nó tại $t = 0$ là $-3$, số đối của giá trị trong @ex:scv-twisted-cubic.
:::

::: answer chk:scv-linear-ode
1. $y_0 = 1$, $y_1 = 1 + s^2$, $y_2 = 1 + s^2 + s^4/2$, $y_3 = 1 + s^2 + s^4/2 + s^6/6$. Đây là các tổng riêng của $e^{s^2}$, và $(e^{s^2})' = 2se^{s^2}$.
2. Hàm $\mathbf{0}$ là một nghiệm, và theo @thm:scv-linear-ode nó là nghiệm duy nhất.
3. $Z = X - Y$ là nghiệm của $Z' = A(s)Z$ với $Z(s_1) = \mathbf{0}$. Áp dụng phần 2 với $s_0 = s_1$.
:::

::: answer chk:scv-fundamental
1. Theo @cor:scv-helix-unique, các đường cong với $\kappa = 2$ và $\tau = 0$ là các đường tròn bán kính $1/2$, đi với tốc độ đơn vị. Các đường cong với $\kappa = 1$ và $\tau = -1$ là các đường đinh ốc với $r = 1/2$ và $c = -1/2$, xoắn sang trái, sai khác một phép dời hình thuận.
2. Nó cho $F(F')^{\mathsf T} = FF^{\mathsf T}K^{\mathsf T} = -PK$. Nếu không có nó, hệ là $P' = KP + PK^{\mathsf T}$, và $I$ là nghiệm chỉ khi $K + K^{\mathsf T} = 0$.
3. Độ xoắn nhảy tại $0$, nên định lý không áp dụng được trên $\mathbb{R}$. Áp dụng nó trên $(-\infty, 0]$ và trên $[0, \infty)$, với cùng điểm và hệ khung tại $0$. Với $s \le 0$ đường cong chạy quanh một đường tròn đơn vị. Với $s \ge 0$ nó rời mặt phẳng của đường tròn theo một đường đinh ốc với $r = c = 1/2$, tiếp xúc với đường tròn tại chỗ nối. Đường cong thuộc lớp $C^2$ nhưng không thuộc lớp $C^3$ tại $0$.
:::

::: answer chk:scv-special
1. Khi đó $\rho' = 0$. Ở những chỗ $\tau \ne 0$, @eq:scv-spherical cho $\rho\tau = 0$, điều này sai. Vậy $\tau = 0$ ở mọi nơi, đường cong nằm trong một mặt phẳng, và nó là một đường tròn trong mặt phẳng đó. Bán kính $1/\kappa$ của nó không lớn hơn $r$.
2. Không. Theo @ex:scv-twisted-cubic, $\tau/\kappa$ bằng $3/2$ tại $t = 0$ và bằng $3 \cdot 14^{3/2}/(38\sqrt{19}) \approx 0.95$ tại $t = 1$, nên nó không phải hằng (@thm:scv-lancret).
3. Mọi tâm cong đều là tâm của đường tròn, nên đường túc bế là một điểm. Điều này phù hợp với @prop:scv-evolute-centres, vì điều kiện $\kappa' \ne 0$ của nó không thỏa mãn.
:::

::: answer chk:scv-numeric
1. $\mathbf{B}$ đã tính, sau khi chuẩn hóa, chưa chắc trực giao với $\mathbf{T}$ và $\mathbf{N}$. Vectơ $\mathbf{T} \times \mathbf{N}$ là một vectơ đơn vị trực giao với cả hai, và nó làm cho hệ khung là hệ khung thuận.
2. Ở đây $\omega = 1$ và $L = 10^6 \cdot 0.01 = 10^4$, nên độ trôi vào khoảng $10^4 \cdot 10^{-10}/72 \approx 1.4 \times 10^{-8}$.
:::

## Lời giải

::: solution exr:scv-three-curves
1. $\boldsymbol{\gamma}' = 3(1 - t^2, 2t, 1 + t^2)$ có độ dài $3\sqrt{2}(1 + t^2)$, và $\kappa = \tau = 1/(3(1 + t^2)^2)$.
2. $\boldsymbol{\gamma}' = (e^t, -e^{-t}, \sqrt{2})$ có độ dài $e^t + e^{-t} = 2\cosh t$, và $\kappa = \sqrt{2}/(4\cosh^2 t)$, $\tau = -\kappa$.
3. $\boldsymbol{\gamma}' = (\sinh t, \cosh t, 1)$ có độ dài $\sqrt{2}\cosh t$, và $\kappa = \tau = 1/(2\cosh^2 t)$.

Trong mỗi trường hợp, $\tau/\kappa = \pm 1$ là hằng, nên cả ba đều là đường đinh ốc tổng quát, với $\theta = \pi/4$ hoặc $3\pi/4$. Các trục là $(0, 0, 1)$, $(1, -1, 0)/\sqrt{2}$ và $(0, 1, 0)$: chẳng hạn, trong trường hợp thứ ba $\mathbf{T} \cdot (0, 1, 0) = 1/\sqrt{2}$.
:::

::: solution exr:scv-twisted-cubic-planes
Tại $t = 1$ điểm là $(1, 1, 1)$, $\boldsymbol{\gamma}' = (1, 2, 3)$ và $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (6, -6, 2)$. Vậy $\mathbf{T} \parallel (1, 2, 3)$, $\mathbf{B} \parallel (3, -3, 1)$ và $\mathbf{N} \parallel \mathbf{B} \times \mathbf{T} \parallel (-11, -8, 9)$. Mặt phẳng mật tiếp là $3x - 3y + z = 1$, mặt phẳng pháp là $x + 2y + 3z = 6$, và mặt phẳng trực đạc là $11x + 8y - 9z = 10$.
:::

::: solution exr:scv-rigid-matrix
1. Ma trận $Q$ có các cột $\mathbf{T}$, $\mathbf{N}$, $\mathbf{B}$ mang $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ thành chúng. Vậy $M(x, y, z) = (z + 1, \, x + 2, \, y + 3)$. Ma trận $Q$ hoán vị vòng quanh các tọa độ, và $\det Q = 1$.
2. Đặt $Q = F_2^{\mathsf T}F_1$. Nó là tích của các ma trận trực giao, nên nó trực giao, và $\det Q = \det F_2 \det F_1 = 1$ vì cả hai hệ khung đều thuận. Vectơ $F_1\mathbf{T}_1$ có các thành phần $\mathbf{T}_1 \cdot \mathbf{T}_1$, $\mathbf{N}_1 \cdot \mathbf{T}_1$, $\mathbf{B}_1 \cdot \mathbf{T}_1$, nên nó là $\mathbf{e}_1$, và $Q\mathbf{T}_1 = F_2^{\mathsf T}\mathbf{e}_1 = \mathbf{T}_2$. Tương tự $Q\mathbf{N}_1 = \mathbf{N}_2$ và $Q\mathbf{B}_1 = \mathbf{B}_2$, và $M(\mathbf{p}_1) = \mathbf{p}_2$. Theo @prop:scv-rigid-form, mọi phép dời hình có dạng $\mathbf{x} \mapsto Q'\mathbf{x} + \mathbf{b}$. Ảnh của một cơ sở xác định $Q'$, và khi đó ảnh của $\mathbf{p}_1$ xác định $\mathbf{b}$, nên $M$ là duy nhất.
:::

::: solution exr:scv-evolute-parabola
Với $\boldsymbol{\gamma}(t) = (t, t^2/2)$, $\boldsymbol{\gamma}' = (1, t)$ và $\boldsymbol{\gamma}'' = (0, 1)$, nên $\kappa = (1 + t^2)^{-3/2}$ và $\mathbf{N} = (-t, 1)/\sqrt{1 + t^2}$. Khi đó
$$ \mathbf{e} = (t, t^2/2) + (1 + t^2)(-t, 1) = (-t^3, \, 1 + 3t^2/2) . $$
Từ $x = -t^3$ ta có $t^2 = \lvert x \rvert^{2/3}$, nên $y = 1 + \tfrac32\lvert x \rvert^{2/3}$. Vì $\mathbf{e}' = (-3t^2, 3t)$ nên đường túc bế chỉ không chính quy tại $t = 0$, nơi nó có một điểm lùi tại $(0, 1)$. Đây là tâm cong của đỉnh, nơi $\kappa' = 0$.
:::

::: solution exr:scv-planar-det
1. Theo @thm:scv-any-parameter, độ xoắn bằng $0$ ở mọi nơi, và hệ khung xác định ở mọi nơi. Theo các phương trình Frenet với tham số $t$, $\mathbf{B}' = -\tau v\mathbf{N} = \mathbf{0}$, nên $\mathbf{B}$ là một vectơ hằng $\mathbf{B}_0$. Khi đó $(\boldsymbol{\gamma} \cdot \mathbf{B}_0)' = \boldsymbol{\gamma}' \cdot \mathbf{B}_0 = 0$, và $\boldsymbol{\gamma}$ nằm trong một mặt phẳng trực giao với $\mathbf{B}_0$.
2. Mọi đạo hàm của $e^{-1/t^2}$ dần tới $0$ khi $t \to 0$, nên $\boldsymbol{\gamma}$ thuộc lớp $C^\infty$ với $\boldsymbol{\gamma}^{(k)}(0) = \mathbf{0}$ với $k \ge 2$. Tọa độ thứ nhất của nó là $t$, nên nó chính quy. Với $t > 0$ ba đạo hàm nằm trong mặt phẳng $z = 0$, và với $t < 0$ chúng nằm trong mặt phẳng $y = 0$, nên định thức bằng $0$ ở đó. Tại $t = 0$ đạo hàm cấp hai là $\mathbf{0}$. Các điểm $(1, e^{-1}, 0)$, $(2, e^{-1/4}, 0)$ và $\mathbf{0}$ căng ra mặt phẳng $z = 0$, vì $e^{-1/4} \ne 2e^{-1}$, và $(-1, 0, e^{-1})$ không nằm trong mặt phẳng đó. Giả thiết của phần 1 không thỏa mãn tại $t = 0$, nơi $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = \mathbf{0}$.
:::

::: solution exr:scv-cone-helix
Ở đây $\boldsymbol{\gamma}' = (\cos t - t\sin t, \, \sin t + t\cos t, \, 1)$ và $\lVert \boldsymbol{\gamma}' \rVert^2 = 2 + t^2$. Các công thức của @thm:scv-any-parameter cho
$$ \kappa = \frac{\sqrt{t^4 + 5t^2 + 8}}{(t^2 + 2)^{3/2}} , \qquad \tau = \frac{t^2 + 6}{t^4 + 5t^2 + 8} . $$
Tại $t = 0$, $\tau/\kappa = 3/4$, và tại $t = 1$ nó bằng $\tfrac12 \cdot 3^{3/2}/\sqrt{14} \approx 0.69$. Theo @thm:scv-lancret, đường cong không phải là một đường đinh ốc tổng quát.
:::

::: solution exr:scv-log-spiral
Viết $\mathbf{T} = (\cos\theta, \sin\theta)$. Khi đó $\mathbf{T}' = \theta'(-\sin\theta, \cos\theta)$, nên một đường cong rẽ sang trái có $\kappa = \theta'$. Với $\theta(1) = 0$ điều này cho $\theta = \ln s$. Lấy tích phân ta được
$$ \boldsymbol{\beta}(s) = \frac{s}{2}\big(\cos\ln s + \sin\ln s, \, \sin\ln s - \cos\ln s\big) = \frac{s}{\sqrt2}\big(\cos(\ln s - \tfrac{\pi}{4}), \, \sin(\ln s - \tfrac{\pi}{4})\big) , $$
và đạo hàm là $(\cos\ln s, \sin\ln s)$, với $\boldsymbol{\beta}(1) = \tfrac12(1, -1)$. Trong tọa độ cực, $r = s/\sqrt{2}$ và $\varphi = \ln s - \pi/4$, nên $r = (e^{\pi/4}/\sqrt{2})\,e^{\varphi}$. Theo @thm:scv-fundamental với $\tau = 0$, đây là đường cong duy nhất như vậy trong mặt phẳng.
:::

::: solution exr:scv-sphere-curvature
Đặt $\mathbf{y} = \boldsymbol{\beta} - \mathbf{c}$. Như trong chứng minh của @thm:scv-spherical, $\mathbf{T} \cdot \mathbf{y} = 0$ và $\mathbf{N} \cdot \mathbf{y} = -\rho$. Vậy $r^2 = \rho^2 + (\mathbf{B} \cdot \mathbf{y})^2 \ge \rho^2$, và $\kappa \ge 1/r$. Nếu $\kappa = 1/r$ ở mọi nơi thì $\mathbf{B} \cdot \mathbf{y} = 0$ và $\mathbf{c} = \boldsymbol{\beta} + r\mathbf{N}$. Lấy đạo hàm, $\mathbf{0} = \mathbf{T} + r(-\kappa\mathbf{T} + \tau\mathbf{B}) = r\tau\mathbf{B}$, nên $\tau = 0$. Đường cong là một đường tròn bán kính $r$ trong một mặt phẳng đi qua $\mathbf{c}$, tức là một đường tròn lớn. Một đường tròn lớn có $\kappa = 1/r$.
:::

::: solution exr:scv-exp-skew
Chuyển vị của chuỗi là chuỗi của $K^{\mathsf T} = -K$, nên $\exp(K)^{\mathsf T} = \exp(-K)$. Vì $K$ và $-K$ giao hoán nên $\exp(K)\exp(-K) = \exp(0) = I$ (@exr:dyn-exp-sum). Vậy $\exp(K)$ trực giao. Hàm $t \mapsto \det\exp(tK)$ liên tục trên $[0, 1]$, nhận các giá trị $\pm 1$ và bằng $1$ tại $t = 0$, nên nó bằng $1$ tại $t = 1$. Chuỗi có thể lấy đạo hàm từng số hạng, và điều này cho $F' = K\exp((s - s_0)K)F_0 = KF$.

Với $\kappa$ và $\tau$ hằng, đặt $\omega = \sqrt{\kappa^2 + \tau^2}$. Khi đó $K^3 = -\omega^2 K$, và tổng của chuỗi là
$$ \exp(uK) = I + \frac{\sin\omega u}{\omega}K + \frac{1 - \cos\omega u}{\omega^2}K^2 . $$
Hàng đầu tiên của $K^2$ là $(-\kappa^2, 0, \kappa\tau)$. Vậy vectơ tiếp tuyến của đường đinh ốc là
$$ \mathbf{T}(s) = \mathbf{T}_0 + \frac{\kappa\sin\omega u}{\omega}\mathbf{N}_0 + \frac{1 - \cos\omega u}{\omega^2}(-\kappa^2\mathbf{T}_0 + \kappa\tau\mathbf{B}_0) , \qquad u = s - s_0 , $$
và vectơ $\tau\mathbf{T} + \kappa\mathbf{B}$, nhân của $K$, là hằng: nó là phương của trục.
:::

::: solution exr:scv-cylinder
Vì $(\boldsymbol{\beta} \cdot \mathbf{u})' = \cos\theta$ nên $\boldsymbol{\beta} \cdot \mathbf{u} = s\cos\theta + c_0$. Khi đó $\boldsymbol{\beta}_\perp' = \mathbf{T} - \cos\theta\,\mathbf{u}$, có độ dài $\sqrt{1 - \cos^2\theta} = \sin\theta$, và $\boldsymbol{\beta}_\perp'' = \kappa\mathbf{N}$, vì $\mathbf{N} \cdot \mathbf{u} = 0$. Hai vectơ này trực giao, nên độ cong của $\boldsymbol{\beta}_\perp$ là $\kappa\sin\theta/\sin^3\theta = \kappa/\sin^2\theta$. Bây giờ $\boldsymbol{\beta} = \boldsymbol{\beta}_\perp + (s\cos\theta + c_0)\mathbf{u}$ nằm trên mặt trụ đi qua đường cong phẳng $\boldsymbol{\beta}_\perp$ với phương $\mathbf{u}$. Nếu $\kappa$ là hằng thì $\boldsymbol{\beta}_\perp$ có độ cong hằng, nên nó là một đường tròn, và $\boldsymbol{\beta}$ là một đường đinh ốc tròn.
:::

::: solution exr:scv-osculating-sphere
Đặt $\mathbf{y} = \boldsymbol{\beta} - \mathbf{c}$. Khi đó $f' = 2\mathbf{T} \cdot \mathbf{y}$, $f'' = 2(\kappa\mathbf{N} \cdot \mathbf{y} + 1)$ và $f''' = 2(\kappa'\mathbf{N} \cdot \mathbf{y} - \kappa^2\mathbf{T} \cdot \mathbf{y} + \kappa\tau\mathbf{B} \cdot \mathbf{y})$. Tại $s_0$ cả ba bằng $0$ đúng khi $\mathbf{T} \cdot \mathbf{y} = 0$, $\mathbf{N} \cdot \mathbf{y} = -\rho$ và $\mathbf{B} \cdot \mathbf{y} = \kappa'\rho/(\kappa\tau)$. Với $\kappa' = -\rho'\kappa^2$, giá trị cuối là $-\rho'\sigma$. Vậy $\mathbf{y} = -\rho\mathbf{N} - \rho'\sigma\mathbf{B}$, đó là điều cần chứng minh.
:::

::: solution exr:scv-bertrand
1. Cho $\bar{\boldsymbol{\beta}} = \boldsymbol{\beta} + a\mathbf{N}$ là một đường cong bạn. Như trong bài, $a$ là hằng và $\bar{\boldsymbol{\beta}}' = (1 - a\kappa)\mathbf{T} + a\tau\mathbf{B}$. Vậy $\bar{\mathbf{T}}$ nằm trong mặt phẳng của $\mathbf{T}$ và $\mathbf{B}$, và $\bar{\mathbf{T}}'$ song song với $\bar{\mathbf{N}} = \pm\mathbf{N}$. Khi đó $(\mathbf{T} \cdot \bar{\mathbf{T}})' = \kappa\mathbf{N} \cdot \bar{\mathbf{T}} + \mathbf{T} \cdot \bar{\mathbf{T}}' = 0$. Vậy $\bar{\mathbf{T}} = \cos\varphi\,\mathbf{T} + \sin\varphi\,\mathbf{B}$ với $\varphi$ là hằng, và $(1 - a\kappa)\sin\varphi = a\tau\cos\varphi$. Nếu $\sin\varphi = 0$ thì $a\tau = 0$, điều này sai. Vậy $a\kappa + b\tau = 1$ với $b = a\cot\varphi$. Ngược lại, giả sử $a\kappa + b\tau = 1$ và $\bar{\boldsymbol{\beta}} = \boldsymbol{\beta} + a\mathbf{N}$. Khi đó $\bar{\boldsymbol{\beta}}' = \tau(b\mathbf{T} + a\mathbf{B})$, nên $\bar{\mathbf{T}} = \pm(b\mathbf{T} + a\mathbf{B})/\sqrt{a^2 + b^2}$, và $\bar{\mathbf{T}}'$ là một bội của $(b\kappa - a\tau)\mathbf{N}$. Ở những chỗ $b\kappa \ne a\tau$, $\bar\kappa > 0$ và $\bar{\mathbf{N}} = \pm\mathbf{N}$.
2. Với một đường đinh ốc, $\kappa$ và $\tau$ là hằng. Mỗi $a \ne 0$ cho $b = (1 - a\kappa)/\tau$, và $b\kappa \ne a\tau$ trừ khi $a = \kappa/(\kappa^2 + \tau^2) = r$. Với $a = r$, đường cong $\boldsymbol{\beta} + r\mathbf{N}$ là trục của đường đinh ốc, một đường thẳng. Mọi $a \ne 0$ khác cho một đường cong bạn, là một đường đinh ốc đồng trục.
:::

::: solution exr:scv-unique-direct
Theo các phương trình Frenet cho cả hai đường cong,
$$ f' = \kappa\mathbf{N}_1 \cdot \mathbf{T}_2 + \kappa\mathbf{T}_1 \cdot \mathbf{N}_2 + (-\kappa\mathbf{T}_1 + \tau\mathbf{B}_1) \cdot \mathbf{N}_2 + \mathbf{N}_1 \cdot (-\kappa\mathbf{T}_2 + \tau\mathbf{B}_2) - \tau\mathbf{N}_1 \cdot \mathbf{B}_2 - \tau\mathbf{B}_1 \cdot \mathbf{N}_2 , $$
và các số hạng triệt tiêu từng cặp. Vậy $f = f(s_0) = 3$. Mỗi tích vô hướng trong ba tích vô hướng của các vectơ đơn vị không lớn hơn $1$, nên mỗi tích bằng $1$, và $\mathbf{T}_1 = \mathbf{T}_2$, $\mathbf{N}_1 = \mathbf{N}_2$, $\mathbf{B}_1 = \mathbf{B}_2$. Khi đó $\boldsymbol{\beta}_1' = \boldsymbol{\beta}_2'$, và hai đường cong trùng nhau tại $s_0$, nên chúng bằng nhau.
:::

::: solution exr:scv-rebuild-compute
Tại $t = 0$ điểm là $(1, 0, 0)$ và hệ khung là $\mathbf{T} = (0, 1, 1)/\sqrt2$, $\mathbf{N} = (1, 0, 0)$, $\mathbf{B} = (0, 1, -1)/\sqrt2$. Điểm cuối $s = 5$ ứng với $t = \operatorname{arsinh}(5/\sqrt2)$, là điểm $(3.674235, 3.535534, 1.975437)$. Phép thử `TestRebuildCatenaryHelix` cho các sai số sau ở điểm cuối.

| $n$ | $h$ | sai số |
| --- | --- | --- |
| $25$ | $0.2$ | $4.84 \times 10^{-6}$ |
| $50$ | $0.1$ | $3.16 \times 10^{-7}$ |
| $100$ | $0.05$ | $2.02 \times 10^{-8}$ |

Các tỉ số là $15.3$ và $15.7$, gần với $2^4$, nên phương pháp có bậc $4$.
:::

::: solution exr:scv-lean
Hai phần đầu là tính trực giao trong @prop:cross-orthogonal, mà Mathlib phát biểu dưới dạng `dot_self_cross` và `dot_cross_self`. Phần thứ ba dùng `cross_dot_cross`, hằng đẳng thức $(\mathbf{a} \times \mathbf{b}) \cdot (\mathbf{c} \times \mathbf{d}) = (\mathbf{a} \cdot \mathbf{c})(\mathbf{b} \cdot \mathbf{d}) - (\mathbf{a} \cdot \mathbf{d})(\mathbf{b} \cdot \mathbf{c})$:

```lean
open Matrix

example (T N : Fin 3 → ℝ) (hT : T ⬝ᵥ T = 1) (hN : N ⬝ᵥ N = 1) (hTN : T ⬝ᵥ N = 0) :
    (T ⨯₃ N) ⬝ᵥ T = 0 ∧ (T ⨯₃ N) ⬝ᵥ N = 0 ∧ (T ⨯₃ N) ⬝ᵥ (T ⨯₃ N) = 1 := by
  refine ⟨?_, ?_, ?_⟩
  · rw [dotProduct_comm]
    exact dot_self_cross T N
  · rw [dotProduct_comm]
    exact dot_cross_self T N
  · rw [cross_dot_cross, hT, hN, dotProduct_comm N T, hTN]
    ring
```

Với $\mathbf{a} = \mathbf{c} = \mathbf{T}$ và $\mathbf{b} = \mathbf{d} = \mathbf{N}$, đó là phần 2 của @prop:cross-orthogonal: $\lVert \mathbf{T} \times \mathbf{N} \rVert^2 = 1 \cdot 1 - 0^2 = 1$.
:::

::: solution exr:scv-frenet-paper
Frenet viết $a, b, c$ cho các côsin của tiếp tuyến, $\lambda, \mu, \nu$ cho các côsin của pháp tuyến chính và $\alpha, \beta, \gamma$ cho các côsin của trục của mặt phẳng mật tiếp, tức là trùng pháp tuyến của chúng ta. Các góc $\omega$ và $u$ của ông là góc giữa hai tiếp tuyến lân cận và góc giữa hai mặt phẳng mật tiếp lân cận. Ông tìm được $d\lambda = \alpha u - a\omega$, và tương tự với $\mu, b, \beta$ và $\nu, c, \gamma$. Với $\omega = ds/\rho$ và $u = ds/r$, trong đó $\rho$ và $r$ là bán kính của độ cong thứ nhất và độ cong thứ hai, đây là $\mathbf{N}' = -\kappa\mathbf{T} + \tau\mathbf{B}$. Ông thêm rằng $d\lambda^2 + d\mu^2 + d\nu^2 = \omega^2 + u^2$, điều mà Lancret đã tìm ra theo một cách khác. Theo ký hiệu của chúng ta, nó nói rằng $\lVert \mathbf{N}' \rVert^2 = \kappa^2 + \tau^2$. Bài báo cũng tìm tâm và bán kính của mặt cầu mật tiếp, như trong @exr:scv-osculating-sphere.
:::

::: solution exr:scv-serret-paper
Serret viết $d\varepsilon$ và $d\eta$ cho góc tiếp liên và góc xoắn, và $\rho = ds/d\varepsilon$, $r = ds/d\eta$ cho bán kính cong và bán kính xoắn. Ông tìm được $d\cos\alpha = \cos\xi\,ds/\rho$, $d\cos\lambda = \cos\xi\,ds/r$ và $d\cos\xi = -(\cos\alpha\,d\varepsilon + \cos\lambda\,d\eta)$, cùng các công thức tương tự cho hai trục kia. Vậy $\mathbf{T}' = \mathbf{N}/\rho$, $\mathbf{B}' = \mathbf{N}/r$ và $\mathbf{N}' = -\mathbf{T}/\rho - \mathbf{B}/r$. Đây là các phương trình Frenet với $\tau = -1/r$: độ xoắn của ông có dấu ngược với dấu của chúng ta. Ông cũng chứng minh rằng $d\cos\lambda/d\cos\alpha = \rho/r$ với mọi đường thẳng cố định, là tỉ số của độ cong thứ nhất với độ cong thứ hai. Ông nói rằng một số kết quả đã có trong một bức thư gửi Liouville, viết khoảng hai năm trước đó. Liouville đã in bức thư trong các ghi chú của ông cho lần xuất bản thứ năm cuốn *Application de l'Analyse à la Géométrie* của Monge.
:::

::: solution exr:scv-bertrand-paper
Các mặt có các đường sinh là pháp tuyến chính của vô số đường cong là các mặt đinh ốc có mặt phẳng chỉ phương. Một mặt như vậy được quét bởi một đường thẳng cắt một trục theo góc vuông trong khi nó quay và đi lên đều. Các đường cong của chúng là các đường đinh ốc có trục và bước xoắn đó, như trong phần 2 của @exr:scv-bertrand. Bertrand tìm ra rằng một đường cong có đường cong bạn đúng khi có một hệ thức tuyến tính với các hệ số hằng giữa $1/\rho$ và $1/R$, hai độ cong của ông, và $a$ là khoảng cách không đổi giữa hai đường cong bạn. Đây là $a\kappa + b\tau = 1$. Khi hằng số của ông bằng $0$, hệ thức trở thành $\rho = a$: các đường cong có độ cong hằng có đường cong bạn, và đường cong bạn là đường cong gồm các tâm cong của chúng. Ông ghi công trường hợp này cho Bouquet. Ông cũng chứng tỏ rằng các pháp tuyến chính của một đường cong không bao giờ tạo thành một mặt bậc hai.
:::
