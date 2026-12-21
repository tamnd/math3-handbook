---
title: "Độ dài và góc"
source: content/G3-curves-and-surfaces/04-first-fundamental-form/02-ffm-lengths-angles.md
source_hash: "6765f661"
translator: agent
reviewed_by: ""
---

Độ dài của một đường cong trên một mặt và góc giữa hai đường cong được đo trong $\mathbb{R}^3$. Trong một bản đồ, cả hai đều đến từ $E$, $F$ và $G$, và không cần biết gì thêm về bản đồ.

## Độ dài của đường cong

Cho $\boldsymbol{\alpha}(t) = \mathbf{x}(u(t), v(t))$, $a \le t \le b$, là một đường cong trong ảnh của một bản đồ. Theo @eq:rsf-velocity, vận tốc của nó là $\boldsymbol{\alpha}' = u'\,\mathbf{x}_u + v'\,\mathbf{x}_v$, nên @eq:ffm-efg cho tốc độ của nó.

::: definition def:ffm-length (Độ dài của một đường cong trên một mặt)
Độ dài của đường cong $\boldsymbol{\alpha}$ trên $S$ là [[arc-length|độ dài cung]] của nó trong $\mathbb{R}^3$,
$$ L(\boldsymbol{\alpha}) = \int_a^b \lVert \boldsymbol{\alpha}'(t) \rVert \, dt = \int_a^b \sqrt{E\,u'^2 + 2F\,u'v' + G\,v'^2} \, dt , $$ {#eq:ffm-length}
với $E$, $F$, $G$ lấy tại $(u(t), v(t))$.
:::

::: lean def:ffm-length
:::

Tích phân thứ nhất không nhắc đến bản đồ nào, nên tích phân thứ hai cho cùng một số trong mọi bản đồ chứa đường cong. Một đường cong rời khỏi ảnh của một bản đồ thì được cắt thành các mảnh, và độ dài của các mảnh được cộng lại. Với một kinh tuyến $\theta = \theta_0$ của mặt cầu từ vĩ độ $\varphi_0$ đến $\varphi_1$, @eq:ffm-sphere cho $\int_{\varphi_0}^{\varphi_1} \sqrt{G}\,d\varphi = \varphi_1 - \varphi_0$. Với một vĩ tuyến $\varphi = \varphi_0$, độ dài bằng $\cos\varphi_0$ nhân với độ thay đổi của kinh độ.

## Góc

Tích trong của hai vectơ tiếp xúc $\mathbf{w}_i = a_i\,\mathbf{x}_u + b_i\,\mathbf{x}_v$ là
$$ \langle \mathbf{w}_1, \mathbf{w}_2 \rangle = E\,a_1 a_2 + F\,(a_1 b_2 + a_2 b_1) + G\,b_1 b_2 . $$ {#eq:ffm-inner}
Hai đường cong chính quy trên $S$ đi qua $\mathbf{p}$ với các vận tốc $\mathbf{w}_1$ và $\mathbf{w}_2$ cắt nhau dưới [[angle|góc]] $\vartheta \in [0, \pi]$ với
$$ \cos\vartheta = \frac{\langle \mathbf{w}_1, \mathbf{w}_2 \rangle}{\lVert \mathbf{w}_1 \rVert \, \lVert \mathbf{w}_2 \rVert} . $$ {#eq:ffm-angle}
@fig:ffm-angles cho thấy góc này trong mặt phẳng tiếp xúc. Các đường tọa độ $v = \text{const}$ và $u = \text{const}$ có các vận tốc $\mathbf{x}_u$ và $\mathbf{x}_v$. Vậy chúng cắt nhau dưới góc với $\cos\vartheta = F/\sqrt{EG}$, và chúng [[orthogonal|trực giao]] tại mọi điểm đúng khi $F = 0$. Mọi bản đồ của @sec:ffm-definition đều có $F = 0$. Trên một mặt tròn xoay, các kinh tuyến và các vĩ tuyến cắt nhau dưới góc vuông.

::: figure fig:ffm-angles {fig=g3-ffm-angles width=0.75}
Hai đường cong trên một mặt đi qua một điểm $\mathbf{p}$, các vận tốc $\mathbf{w}_1$, $\mathbf{w}_2$ của chúng trong mặt phẳng tiếp xúc $T_{\mathbf{p}}S$, và góc $\vartheta$ giữa chúng.
:::

## Đường tà hành

Một con tàu giữ một hướng la bàn cố định thì cắt mọi kinh tuyến dưới cùng một góc. Đường đi của nó trên mặt cầu là một **đường tà hành**, một đường cong cắt mọi kinh tuyến dưới một góc cố định $\beta$. Các trường hợp $\beta = 0$ và $\beta = \pi/2$ cho các kinh tuyến và các vĩ tuyến, và ta lấy $0 < \beta < \pi/2$.

::: proposition prop:ffm-loxodrome (Phương trình của đường tà hành)
Trong bản đồ @eq:rsf-spherical, một đường tà hành với góc $\beta$ là một đường cong
$$ \theta = \theta_0 + \tan\beta \, \psi(\varphi) , \qquad \psi(\varphi) = \ln\tan\Big( \frac{\pi}{4} + \frac{\varphi}{2} \Big) , \qquad -\frac{\pi}{2} < \varphi < \frac{\pi}{2} , $$ {#eq:ffm-loxodrome}
hoặc ảnh đối xứng của nó $\theta = \theta_0 - \tan\beta\,\psi(\varphi)$.
:::

::: proof
Đường cong không phải là một vĩ tuyến, nên ta có thể dùng vĩ độ làm tham số của nó, $\varphi \mapsto (\theta(\varphi), \varphi)$. Vận tốc của nó là $\theta'\,\mathbf{x}_\theta + \mathbf{x}_\varphi$, và kinh tuyến đi qua điểm đó có vận tốc $\mathbf{x}_\varphi$. Theo @eq:ffm-sphere và @eq:ffm-angle,
$$ \cos\beta = \frac{1}{\sqrt{\cos^2\varphi\,\theta'^2 + 1}} , \qquad \text{nên} \qquad \cos\varphi \, \lvert \theta' \rvert = \tan\beta . $$
Hàm $\theta'$ liên tục và không bao giờ bằng $0$, nên nó có một dấu. Với dấu $+$ ta được $\theta' = \tan\beta / \cos\varphi$. Đạo hàm của $\psi$ là
$$ \psi'(\varphi) = \frac{1}{2\sin(\pi/4 + \varphi/2)\cos(\pi/4 + \varphi/2)} = \frac{1}{\sin(\pi/2 + \varphi)} = \frac{1}{\cos\varphi} , $$
nên $\theta - \tan\beta\,\psi$ là hằng số. Dấu $-$ cho ảnh đối xứng.
:::

Khi $\varphi \to \pi/2$, hàm $\psi(\varphi)$ tiến tới $\infty$. Vậy đường tà hành quay quanh cực bắc vô hạn lần, như @fig:ffm-loxodrome cho thấy, và điều tương tự xảy ra ở cực nam. Dù vậy, độ dài của nó vẫn hữu hạn: @exr:ffm-loxodrome-length chứng minh rằng độ dài từ cực này đến cực kia là $\pi/\cos\beta$. Hàm $\psi$ là độ cao trên bản đồ Mercator, và @sec:ffm-conformal chứng minh rằng bản đồ đó biến mỗi đường tà hành thành một đường thẳng.

::: figure fig:ffm-loxodrome {fig=g3-ffm-loxodrome width=1.0}
Bên trái: đường tà hành với $\beta = 75^\circ$ trên mặt cầu, cắt các kinh tuyến dưới một góc cố định và quay quanh cả hai cực. Bên phải: hình nhìn từ phía trên cực bắc.
:::

## Tính độ dài bằng máy tính

Khi $E$, $F$, $G$ không có dạng đóng, một chương trình tính chúng từ bản đồ rồi tính tích phân @eq:ffm-length.

::: algorithm alg:ffm-coefficients (Các hệ số và độ dài)
Đầu vào: một bản đồ $\mathbf{x}$, một đường cong $t \mapsto (u(t), v(t))$ trên $[a, b]$, một số bước $n$ và một bước $h$.

1. Tại một điểm $(u, v)$, tính $\mathbf{x}_u$ và $\mathbf{x}_v$ bằng sai phân trung tâm như trong @alg:rsf-surface, và trả về $E = \mathbf{x}_u \cdot \mathbf{x}_u$, $F = \mathbf{x}_u \cdot \mathbf{x}_v$, $G = \mathbf{x}_v \cdot \mathbf{x}_v$.
2. Tại các trung điểm $t_i$ của $n$ bước bằng nhau của $[a, b]$, tính $u'(t_i)$, $v'(t_i)$ bằng sai phân trung tâm và tốc độ $\sqrt{E u'^2 + 2F u'v' + G v'^2}$.
3. Trả về tổng các tốc độ nhân với $(b - a)/n$.
:::

::: lean alg:ffm-coefficients
:::

```go file=examples/G3/surface/form.go region=coefficients
// FirstForm returns the coefficients E = x_u.x_u, F = x_u.x_v and G = x_v.x_v at (u, v), from the central
// differences of Partials with the step h.
func FirstForm(x Patch, u, v, h float64) (e, f, g float64) {
    xu, xv := Partials(x, u, v, h)
    return xu.Dot(xu), xu.Dot(xv), xv.Dot(xv)
}
```

```go file=examples/G3/surface/form.go region=length
// CurveLength returns the length of the curve t -> x(u(t), v(t)) for a <= t <= b by the midpoint rule with n
// steps, with the integrand sqrt(E u'^2 + 2F u'v' + G v'^2) and u', v' by central differences.
func CurveLength(x Patch, c func(t float64) (u, v float64), a, b float64, n int, h float64) float64 {
    dt := (b - a) / float64(n)
    sum := 0.0
    for i := 0; i < n; i++ {
        t := a + (float64(i)+0.5)*dt
        u, v := c(t)
        u1, v1 := c(t + h)
        u0, v0 := c(t - h)
        du, dv := (u1-u0)/(2*h), (v1-v0)/(2*h)
        e, f, g := FirstForm(x, u, v, h)
        sum += math.Sqrt(e*du*du + 2*f*du*dv + g*dv*dv)
    }
    return sum * dt
}
```

Các bài kiểm thử của gói so sánh các hệ số với @eq:ffm-sphere trên mặt cầu và với @prop:ffm-revolution trên mặt xuyến, tới $10^{-8}$. Đường tà hành với $\beta = \pi/3$ giữa các vĩ độ $\pm 1.4$ có độ dài $2.8/\cos\beta = 5.6$, và $4000$ bước cho giá trị này chính xác tới $10^{-5}$.

::: check chk:ffm-lengths-angles
1. Trên mặt xuyến của @prop:ffm-revolution, tìm độ dài của vĩ tuyến $v = v_0$ và của kinh tuyến $u = u_0$.
2. Đường cong $\theta = \varphi$ trên mặt cầu cắt xích đạo dưới góc nào?
:::
