---
title: Tích phân lượng giác
source: content/N5-complex-analysis/06-residues/03-res-trigonometric.md
source_hash: "c818646c"
translator: agent
reviewed_by: ""
---

Một tích phân trên một chu kỳ đầy đủ của một hàm hữu tỉ theo $\cos \theta$ và $\sin \theta$ thực chất là một tích phân chu tuyến trên đường tròn đơn vị. Trên đường tròn $z = e^{i\theta}$,
$$ \cos \theta = \frac12 \Big( z + \frac1z \Big) , \qquad \sin \theta = \frac{1}{2i} \Big( z - \frac1z \Big) , \qquad d\theta = \frac{dz}{iz} . $$ {#eq:res-circle-substitution}

::: proposition prop:res-trigonometric (Tích phân lượng giác) {lean="none: rests on thm:res-residue-theorem"}
Cho $R(x, y)$ là một hàm hữu tỉ hai biến không có cực điểm trên đường tròn $x^2 + y^2 = 1$. Đặt
$$ F(z) = \frac1z R\Big( \frac12 \Big( z + \frac1z \Big), \frac{1}{2i} \Big( z - \frac1z \Big) \Big) . $$
Khi đó
$$ \int_0^{2\pi} R(\cos \theta, \sin \theta) \, d\theta = 2\pi \sum_{|a| < 1} \operatorname{Res}(F, a) , $$ {#eq:res-trigonometric}
trong đó tổng chạy trên các cực điểm của $F$ trong đĩa đơn vị mở.
:::

::: proof
Theo @eq:res-circle-substitution và định nghĩa của tích phân chu tuyến (@def:cint-contour-integral), vế trái là $\oint_{C(0, 1)} \frac{1}{i} F(z) \, dz$. Hàm $F$ hữu tỉ, nên nó có hữu hạn cực điểm, và theo giả thiết về $R$ không cực điểm nào nằm trên đường tròn. Theo @eq:res-inside, tích phân bằng $\frac{1}{i} \cdot 2\pi i$ nhân với tổng các thặng dư bên trong.
:::

::: example ex:res-two-plus-cos (Tích phân của $1/(2 + \cos \theta)$)
Ở đây $F(z) = \frac1z \cdot \frac{1}{2 + \frac12 (z + 1/z)} = \frac{2}{z^2 + 4z + 1}$. Các cực điểm là các nghiệm $a = -2 + \sqrt3 \approx -0.268$ và $b = -2 - \sqrt3 \approx -3.732$, và chỉ $a$ nằm trong đĩa đơn vị. Theo @eq:res-simple-pole, $\operatorname{Res}(F, a) = \frac{2}{2a + 4} = \frac{2}{2\sqrt3} = \frac{1}{\sqrt3}$. Vậy
$$ \int_0^{2\pi} \frac{d\theta}{2 + \cos \theta} = \frac{2\pi}{\sqrt3} \approx 3.6276 . $$
:::

@fig:res-trigonometric cho thấy hai cực điểm và đường tròn. Tích các nghiệm của $z^2 + 4z + 1$ bằng $1$, nên một nghiệm nằm trong đường tròn và nghiệm kia nằm ngoài. Điều tương tự đúng với $\frac{1}{a + \cos \theta}$ với mọi $a > 1$, trường hợp mà @exr:res-trig-a xử lý.

::: figure fig:res-trigonometric {fig=n5-res-trigonometric width=0.9 panels=2}
(a) Đường tròn đơn vị và các cực điểm của $F(z) = \frac{2}{z^2 + 4z + 1}$: cực điểm $-2 + \sqrt3 \approx -0.268$ nằm bên trong và đóng góp thặng dư $\frac{1}{\sqrt3}$ của nó, còn cực điểm $-2 - \sqrt3 \approx -3.732$ nằm bên ngoài. (b) Hàm dưới dấu tích phân $\frac{1}{2 + \cos \theta}$ trên $[0, 2\pi]$, nằm giữa $\frac13$ và $1$. Diện tích dưới đồ thị là $\frac{2\pi}{\sqrt3} \approx 3.628$.
:::

Một nhân tử $\cos n\theta$ trong hàm dưới dấu tích phân sẽ cho một cực điểm cấp $n + 1$ tại $0$ qua $\frac12 (z^n + z^{-n})$. Tốt hơn là viết $\cos n\theta = \operatorname{Re} e^{in\theta}$ và lấy tích phân $z^n$ thay vào đó.

::: example ex:res-cos-two-theta (Một hệ số Fourier)
Ta tính $I = \int_0^{2\pi} \frac{\cos 2\theta}{5 - 4\cos \theta} \, d\theta$. Tích phân $J = \int_0^{2\pi} \frac{e^{2i\theta}}{5 - 4\cos \theta} \, d\theta$ thỏa mãn $I = \operatorname{Re} J$. Với $J$, hàm là
$$ F(z) = \frac1z \cdot \frac{z^2}{5 - 2(z + 1/z)} = \frac{-z^2}{2z^2 - 5z + 2} = \frac{-z^2}{(2z - 1)(z - 2)} . $$
Cực điểm $\frac12$ nằm trong đường tròn, với thặng dư $\frac{-1/4}{2 \, (\frac12 - 2)} = \frac{1}{12}$. Vậy $J = \frac{2\pi}{12} = \frac{\pi}{6}$. Số này là số thực, nên $I = \frac{\pi}{6}$ và $\int_0^{2\pi} \frac{\sin 2\theta}{5 - 4\cos \theta} \, d\theta = 0$.
:::

Phương pháp cần một chu kỳ đầy đủ. Một hàm dưới dấu tích phân chẵn trên $[0, \pi]$, như $\frac{1}{2 + \cos \theta}$, cho một nửa tích phân trên $[0, 2\pi]$, nhờ phép đổi biến $\theta \mapsto 2\pi - \theta$ trên $[\pi, 2\pi]$.

::: check chk:res-trigonometric
1. Viết $\int_0^{2\pi} \frac{d\theta}{3 + \sin \theta}$ dưới dạng tích phân của một hàm hữu tỉ trên $C(0, 1)$.
2. Tính nó bằng @prop:res-trigonometric.
3. Tính $\int_0^{\pi} \frac{d\theta}{2 + \cos \theta}$.
:::
