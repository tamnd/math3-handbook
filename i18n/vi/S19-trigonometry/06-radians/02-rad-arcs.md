---
title: "Cung, hình quạt và bánh xe quay"
source: content/S19-trigonometry/06-radians/02-rad-arcs.md
source_hash: "f04f65d1"
translator: agent
reviewed_by: ""
---

Với đơn vị độ, cung của một đường tròn có độ dài $\frac{\pi a}{180}\, r$, và một hình quạt có diện tích $\frac{a}{360}\pi r^2$. Với radian, cả hai quy tắc đều mất đi các thừa số khó chịu của chúng. Trong mục này, ta dùng chúng cho các cung trên Trái Đất, cho các miếng bánh pizza và cho các bánh xe quay.

## Cung và hình quạt

::: proposition prop:rad-arc-sector (Cung và hình quạt theo radian)
Cho một hình quạt của một đường tròn bán kính $r$ có góc ở tâm là $\theta$, tính bằng radian, với $0 < \theta \le 2\pi$. Khi đó cung của nó có độ dài $s$ và hình quạt có diện tích $A$, trong đó
$$ s = r\theta, \qquad A = \frac12 r^2 \theta = \frac12 r s . $$
:::

::: proof
Cho góc có số đo $a$ độ, vậy theo @prop:rad-convert, $\theta = \frac{\pi a}{180}$. Theo @prop:rad-arc-degrees, $s = \frac{\pi a}{180}\, r = r\theta$. Theo @prop:disc-sector, với giá trị chính xác $\pi$ thay cho 3,14, diện tích là $A = \frac{a}{360} \pi r^2 = \frac12 \cdot \frac{\pi a}{180} \cdot r^2 = \frac12 r^2\theta$. Cuối cùng, $\frac12 r^2\theta = \frac12 r \cdot r\theta = \frac12 rs$.
:::

@fig:rad-sector vẽ ba số $r$, $\theta$ và $s$. Quy tắc $A = \frac12 rs$ trông giống diện tích của một tam giác có đáy $s$ và chiều cao $r$. Hãy cắt hình quạt thành nhiều hình quạt mỏng. Mỗi hình quạt mỏng gần như là một tam giác có chiều cao $r$, và tổng các đáy của chúng bằng cung $s$.

::: figure fig:rad-sector {fig=s19-rad-sector width=0.4}
Một hình quạt có bán kính $r$ và góc $\theta$. Cung là $s = r\theta$ và diện tích là $A = \frac12 r^2\theta$.
:::

::: example ex:rad-pendulum (Con lắc)
Con lắc ở @fig:rad-opening có $r = 1$ m và $\theta = 20^\circ = \frac{\pi}{9}$. Quả nặng đi được $s = 1 \cdot \frac{\pi}{9} \approx 0.349$ m từ điểm thấp nhất đến đầu bên phải. Trong một lần dao động trọn, từ đầu bên trái đến đầu bên phải, nó đi được $2 \cdot 0.349 \approx 0.698$ m.
:::

::: example ex:rad-pizza (Một miếng pizza)
Một chiếc bánh pizza có bán kính 15 cm, và một miếng bánh có góc ở tâm 0,8. Phần vỏ bánh của miếng đó dài $15 \cdot 0.8 = 12$ cm. Diện tích của miếng bánh là $\frac12 \cdot 15^2 \cdot 0.8 = 90\ \text{cm}^2$.
:::

Quy tắc này cũng dùng được theo chiều ngược lại: một cung $s$ trên một đường tròn bán kính $r$ ứng với góc $\theta = \frac{s}{r}$.

::: example ex:rad-earth (Khoảng cách trên Trái Đất)
Trái Đất gần như là một quả cầu bán kính 6371 km. Hà Nội nằm ở vĩ độ $21^\circ$ bắc. Góc tại tâm Trái Đất giữa Hà Nội và điểm trên xích đạo cùng kinh tuyến là $21^\circ = \frac{21\pi}{180}$. Vậy theo kinh tuyến, Hà Nội cách xích đạo khoảng $6371 \cdot \frac{21\pi}{180} \approx 2335$ km. Một độ vĩ tuyến dài khoảng $6371 \cdot \frac{\pi}{180} \approx 111$ km.

Một con đường có một khúc cua là một cung của đường tròn bán kính 200 m. Cung đó dài 150 m. Con đường đổi hướng một góc $\frac{150}{200} = 0.75$, khoảng $42.97^\circ$.
:::

::: pitfall pit:rad-arc-degrees (Dùng độ trong công thức radian)
Các quy tắc $s = r\theta$ và $A = \frac12 r^2\theta$ chỉ đúng khi $\theta$ tính bằng radian. Nếu lấy $\theta = 20$ cho một góc $20^\circ$, con lắc sẽ đi 20 m trên một sợi dây dài 1 m. Hãy đổi độ sang radian trước.
:::

## Tốc độ góc

Một bánh xe quay đều thì quay được những góc bằng nhau trong những khoảng thời gian bằng nhau. Mọi điểm của bánh xe quay cùng một góc, nhưng những điểm ở xa tâm đi được quãng đường dài hơn.

::: definition def:rad-angular-speed (Tốc độ góc)
Một bánh xe quay đều quanh tâm của nó. Nếu nó quay được góc $\theta$, tính bằng radian, trong thời gian $t$, thì **tốc độ góc** của nó là $\omega = \frac{\theta}{t}$.
:::

Tốc độ góc có đơn vị là radian trên giây, hoặc radian trên phút, hoặc radian trên giờ. Một bánh xe quay $n$ vòng mỗi phút có tốc độ góc $2\pi n$ radian trên phút.

::: proposition prop:rad-speed (Tốc độ của một điểm trên bánh xe)
Một điểm cách tâm của một bánh xe có tốc độ góc $\omega$ một khoảng $r$ chuyển động trên đường tròn của nó với tốc độ $v = r\omega$.
:::

::: proof
Trong thời gian $t$, bánh xe quay một góc $\omega t$. Theo @prop:rad-arc-sector, điểm đó đi được cung $r \cdot \omega t$ dọc theo đường tròn của nó. Tốc độ của nó là quãng đường chia cho thời gian, $\frac{r\omega t}{t} = r\omega$.
:::

::: example ex:rad-bicycle (Bánh xe đạp)
Bánh của một chiếc xe đạp có bán kính 0,35 m và quay 3 vòng mỗi giây. Tốc độ góc của nó là $\omega = 3 \cdot 2\pi = 6\pi \approx 18.85$ radian trên giây. Lốp xe tiếp xúc với mặt đường, nên xe đạp chuyển động với tốc độ của một điểm trên lốp: $v = 0.35 \cdot 6\pi \approx 6.60$ m mỗi giây, khoảng 23,8 km mỗi giờ.
:::

::: example ex:rad-rotation (Trái Đất quay)
Trái Đất quay một vòng quanh trục của nó trong khoảng 24 giờ, nên $\omega = \frac{2\pi}{24} \approx 0.262$ radian mỗi giờ. Một điểm trên xích đạo chuyển động trên một đường tròn bán kính 6371 km, với tốc độ $6371 \cdot \frac{2\pi}{24} \approx 1668$ km mỗi giờ. Hà Nội chuyển động trên một đường tròn nhỏ hơn. Theo @prop:uci-point, khoảng cách từ Hà Nội tới trục là $6371\cos 21^\circ$, nên tốc độ của nó khoảng $6371 \cos 21^\circ \cdot \frac{2\pi}{24} \approx 1557$ km mỗi giờ.
:::

Một sợi xích hoặc một dây đai nối hai bánh xe, như ở @fig:rad-gears, chuyển động với một tốc độ $v$. Mỗi bánh xe quay sao cho các điểm trên vành của nó chuyển động với tốc độ này. Vậy $r_1\omega_1 = r_2\omega_2 = v$, và bánh xe nhỏ quay nhanh hơn.

::: figure fig:rad-gears {fig=s19-rad-gears width=0.62}
Xích xe đạp nối một đĩa trước có bán kính $r_1$ với một líp sau có bán kính $r_2$. Xích chuyển động với tốc độ $v = r_1\omega_1 = r_2\omega_2$.
:::

::: check chk:rad-arcs
1. Một đường tròn có bán kính 6 cm. Tìm cung và diện tích của hình quạt có góc $\frac{2\pi}{3}$.
2. Một cung dài 10 cm nằm trên một đường tròn bán kính 4 cm. Tìm góc của nó tính bằng radian và bằng độ.
3. Một chiếc quạt quay 900 vòng mỗi phút, và cánh quạt dài 20 cm. Tìm tốc độ góc tính bằng radian trên giây, và tốc độ của đầu cánh quạt.
:::
