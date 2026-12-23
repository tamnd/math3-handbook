---
title: Độ dài của đường tròn
source: content/N2-multivariable-calculus/03-curves/06-cur-circle.md
source_hash: "78f9f3c8"
translator: agent
reviewed_by: ""
---

N1 đã định nghĩa sin và côsin bằng chuỗi lũy thừa (@def:sin, @def:cos), và số $\pi$ là hai lần không điểm dương đầu tiên của côsin (@def:pi). Ở trường phổ thông, $\pi$ là tỉ số giữa chu vi của một đường tròn và đường kính của nó, và một góc tính bằng radian là một độ dài cung. N1 đã hứa rằng hai cách nhìn này khớp nhau. Với độ dài cung, giờ ta có thể chứng minh điều đó.

::: proposition prop:circle-arc-length (Độ dài cung trên đường tròn đơn vị)
Với $0 \le \theta \le 2\pi$, cung của đường tròn đơn vị $\mathbf{c}(t) = (\cos t, \sin t)$, $0 \le t \le \theta$, từ $(1, 0)$ đến $(\cos\theta, \sin\theta)$ có độ dài $\theta$. Đặc biệt, đường tròn đơn vị có chu vi $2\pi$.
:::

::: proof
Theo @thm:sin-cos-derivatives vận tốc là $\mathbf{c}'(t) = (-\sin t, \cos t)$, và theo @prop:sin-sq-add-cos-sq chuẩn của nó là $\sqrt{\sin^2 t + \cos^2 t} = 1$. Đường cong thuộc lớp $C^1$, nên @thm:arc-length-integral cho độ dài $\int_0^\theta 1 \, dt = \theta$. Theo @prop:elem-circle ánh xạ $t \mapsto \mathbf{c}(t)$ trên $[0, 2\pi)$ đi qua mỗi điểm của đường tròn đơn vị đúng một lần. Vậy với $\theta = 2\pi$ đường cong chạy một vòng quanh đường tròn, và độ dài $2\pi$ của nó là chu vi.
:::

::: lean prop:circle-arc-length
:::

Vậy đường cong $(\cos t, \sin t)$ đã có tốc độ đơn vị: tham số $t$ là độ dài cung tính từ $(1, 0)$. Số $t$ của @prop:elem-circle là góc tính bằng radian theo nghĩa ở trường phổ thông, độ dài của cung mà nó cắt ra từ đường tròn đơn vị, như trong @fig:cur-circle-arc (a). Đường tròn bán kính $r$, $(r\cos t, r\sin t)$, có tốc độ $r$, nên cung của nó ứng với góc $\theta$ có độ dài $r\theta$ và chu vi của nó là $2\pi r$. Tỉ số giữa chu vi và đường kính bằng $\pi$ với mọi đường tròn.

Góc giữa hai vectơ của A1 (@def:angle) cũng là một độ dài. Nếu $\mathbf{u}$ và $\mathbf{v}$ là các vectơ đơn vị trong mặt phẳng tạo với nhau góc $\theta \in [0, \pi]$, một phép quay đưa $\mathbf{u}$ tới $(1, 0)$ và $\mathbf{v}$ tới $(\cos\theta, \pm\sin\theta)$. Vậy cung ngắn hơn của đường tròn đơn vị từ $\mathbf{u}$ đến $\mathbf{v}$ có độ dài $\theta$.

::: figure fig:cur-circle-arc {fig=n2-circle-arc width=0.9}
(a) Cung của đường tròn đơn vị từ $(1, 0)$ đến $(\cos 2, \sin 2)$ có độ dài 2, là tham số của điểm cuối của nó, cùng với một đường gấp khúc nội tiếp có 4 cạnh. (b) Lục giác đều và thập nhị giác đều nội tiếp trong đường tròn đơn vị, với chu vi 6 và khoảng 6.21. Chu vi của các $n$-giác đều nội tiếp tăng tới $2\pi \approx 6.28$.
:::

## Các đa giác trong đường tròn

Định nghĩa độ dài cung bằng đường gấp khúc giờ cho ta phương pháp của Archimedes. Đa giác đều $n$ cạnh nội tiếp trong đường tròn đơn vị có các đỉnh $\mathbf{c}(2\pi k/n)$, $k = 0, \dots, n$. Mỗi cạnh chắn góc $2\pi/n$, nên độ dài của nó là
$$ \lVert \mathbf{c}(2\pi/n) - \mathbf{c}(0) \rVert = \sqrt{(1 - \cos(2\pi/n))^2 + \sin^2(2\pi/n)} = \sqrt{2 - 2\cos(2\pi/n)} = 2\sin(\pi/n) . $$
Vậy chu vi là $p_n = 2n\sin(\pi/n)$. Theo định nghĩa độ dài cung, $p_n \le 2\pi$, và theo chứng minh của @thm:arc-length-integral, $p_n$ dần tới $2\pi$ khi đường kính $2\pi/n$ của phân hoạch dần tới 0. N1 đã cho cùng hai sự kiện này từ $\sin x < x$ và từ $\sin x / x \to 1$.

Archimedes cũng dùng các đa giác ngoại tiếp đường tròn, có chu vi $2n\tan(\pi/n)$, và N1 đã chứng minh $n\sin(\pi/n) < \pi < n\tan(\pi/n)$ (@prop:elem-sin-x-tan). Bảng cho hai cận của $\pi$ từ các $n$-giác mà Archimedes đã dùng, từ lục giác đến 96-giác.

| $n$ | $n\sin(\pi/n)$ | $n\tan(\pi/n)$ |
| --- | --- | --- |
| 6 | 3.0000 | 3.4641 |
| 12 | 3.1058 | 3.2154 |
| 24 | 3.1326 | 3.1597 |
| 48 | 3.1394 | 3.1461 |
| 96 | 3.1410 | 3.1427 |

Từ các 96-giác, Archimedes tìm được $3\tfrac{10}{71} < \pi < 3\tfrac{1}{7}$, tức là $3.1408 < \pi < 3.1429$. Khoảng cách giữa hai cận co lại khoảng 4 lần mỗi khi $n$ tăng gấp đôi, giống như sai số của đường gấp khúc trong @alg:arc-length.

::: check chk:cur-circle
1. Độ dài của cung của đường tròn bán kính 3 từ $(3, 0)$ đến $(0, 3)$, đi ngược chiều kim đồng hồ, là bao nhiêu?
2. Hình vuông nội tiếp của đường tròn đơn vị có chu vi $p_4$. Hãy tính $p_4$ và so sánh nó với $2\pi$.
:::
