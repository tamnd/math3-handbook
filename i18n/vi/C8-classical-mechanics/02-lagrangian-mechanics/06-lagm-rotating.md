---
title: "Các hệ quy chiếu quay"
source: content/C8-classical-mechanics/02-lagrangian-mechanics/06-lagm-rotating.md
source_hash: "b196e416"
translator: agent
reviewed_by: ""
---

Các phương trình Newton đúng trong các hệ quy chiếu quán tính, còn mặt đất dưới chân bạn thì quay. Trong các phương trình Lagrange, một hệ quy chiếu quay là một phép đổi tọa độ phụ thuộc vào thời gian. Ta đặt nó vào $L$ và đọc ra các lực [@arnold1989, §27; @landau1976, §39].

## Các lực của một hệ quy chiếu quay

Cho vectơ đơn vị $\mathbf{n}$ là trục quay và $\Omega$ là tốc độ quay, và cho $\boldsymbol{\Omega} = \Omega\mathbf{n}$. Cho $A(t)$ là phép quay quanh $\mathbf{n}$ một góc $\Omega t$. Một điểm có các tọa độ $\mathbf{y}$ trong hệ quy chiếu quay thì ở $\mathbf{x} = A(t)\mathbf{y}$ trong hệ quy chiếu quán tính. Khi đó $A'(t)\mathbf{y} = A(t)(\boldsymbol{\Omega} \times \mathbf{y})$, nên
$$ \mathbf{x}' = A(t)\bigl( \mathbf{y}' + \boldsymbol{\Omega} \times \mathbf{y} \bigr) . $$ {#eq:lagm-frame-velocity}

::: proposition prop:lagm-rotating-frame (Chuyển động trong một hệ quy chiếu quay)
Cho một điểm có khối lượng $m$ có một thế năng $U(\mathbf{y})$ không phụ thuộc vào $t$ trong hệ quy chiếu quay. Lagrangian của nó trong các tọa độ $\mathbf{y}$ là
$$ L(\mathbf{y}, \mathbf{v}) = \tfrac12 m\lvert\mathbf{v} + \boldsymbol{\Omega} \times \mathbf{y}\rvert^2 - U(\mathbf{y}) , $$ {#eq:lagm-frame-l}
và các phương trình Lagrange là
$$ m\mathbf{y}'' = -\nabla U - 2m\,\boldsymbol{\Omega} \times \mathbf{y}' - m\,\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{y}) . $$ {#eq:lagm-frame-equation}
:::

::: proof
Phép quay $A(t)$ giữ nguyên độ dài, nên @eq:lagm-frame-velocity cho $T = \frac12 m\lvert\mathbf{y}' + \boldsymbol{\Omega} \times \mathbf{y}\rvert^2$. Theo @prop:lagm-lagrange-equations với $\mathbf{X}(\mathbf{y}, t) = A(t)\mathbf{y}$, các chuyển động là các nghiệm của các phương trình Lagrange của @eq:lagm-frame-l. Cho $\mathbf{u} = \mathbf{v} + \boldsymbol{\Omega} \times \mathbf{y}$. Khi đó $\partial L/\partial\mathbf{v} = m\mathbf{u}$. Với một vectơ $\mathbf{h}$, đạo hàm của $\frac12\lvert\mathbf{u}\rvert^2$ theo $\mathbf{y}$ dọc theo $\mathbf{h}$ là $\mathbf{u} \cdot (\boldsymbol{\Omega} \times \mathbf{h}) = -(\boldsymbol{\Omega} \times \mathbf{u}) \cdot \mathbf{h}$, nên $\partial L/\partial\mathbf{y} = -m\,\boldsymbol{\Omega} \times \mathbf{u} - \nabla U$. Các phương trình Lagrange là
$$ m(\mathbf{y}'' + \boldsymbol{\Omega} \times \mathbf{y}') = -m\,\boldsymbol{\Omega} \times \mathbf{y}' - m\,\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{y}) - \nabla U , $$
tức là @eq:lagm-frame-equation.
:::

::: lean prop:lagm-rotating-frame
:::

Số hạng thứ hai ở vế phải là **lực Coriolis** $-2m\,\boldsymbol{\Omega} \times \mathbf{y}'$ [@coriolis1835]. Nó chỉ tác động lên một điểm chuyển động trong hệ quy chiếu quay, và nó trực giao với vận tốc, nên nó không sinh công. Số hạng thứ ba là lực ly tâm. Nó hướng ra xa trục, có độ lớn $m\Omega^2$ nhân với khoảng cách đến trục, và bằng $\nabla\bigl( \frac12 m\lvert\boldsymbol{\Omega} \times \mathbf{y}\rvert^2 \bigr)$. Hàm năng lượng là
$$ E = \tfrac12 m\lvert\mathbf{y}'\rvert^2 + U(\mathbf{y}) - \tfrac12 m\lvert\boldsymbol{\Omega} \times \mathbf{y}\rvert^2 , $$ {#eq:lagm-frame-energy}
nên lực ly tâm có một thế năng, và lực Coriolis không xuất hiện trong $E$.

::: pitfall pit:lagm-coriolis (Lực Coriolis nhỏ ở các quy mô nhỏ)
Trên Trái đất $\Omega = 7.292 \times 10^{-5}$ mỗi giây. Một quả bóng ở tốc độ $30$ m/s nhận nhiều nhất gia tốc $2\Omega v = 0.0044$ m/s$^2$, khoảng $1/2200$ của $g$. Một cơn bão, kéo dài nhiều ngày, bị lực này làm cho xoay. Nước trong một chậu rửa thì không.
:::

## Hạt cườm trên vòng

Trong hệ quy chiếu của vòng ở @ex:lagm-hoop-equation, hạt cườm chịu trọng lực và lực ly tâm. Phương trình @eq:lagm-hoop là hệ bảo toàn $q'' = -V'(q)$ với
$$ V(q) = -\frac{g}{R}\cos q - \frac{\Omega^2}{2}\sin^2 q . $$ {#eq:lagm-hoop-potential}

::: proposition prop:lagm-hoop (Các vị trí cân bằng của hạt cườm)
1. Nếu $\Omega^2 \le g/R$, các vị trí cân bằng trong $(-\pi, \pi]$ là $0$ và $\pi$. Điểm thấp nhất $0$ ổn định, và $\pi$ không ổn định.
2. Nếu $\Omega^2 > g/R$, có thêm hai vị trí cân bằng $\pm q_*$ với $\cos q_* = g/(R\Omega^2)$. Chúng ổn định, còn $0$ và $\pi$ không ổn định. Các dao động nhỏ quanh $\pm q_*$ có tần số $\Omega\sin q_*$.
:::

::: lean prop:lagm-hoop
:::

Bạn chứng minh điều này trong @exr:lagm-hoop. Vậy điểm thấp nhất mất tính ổn định khi tốc độ quay vượt qua $\sqrt{g/R}$, và hai điểm ổn định mới rời khỏi nó. Đây là [[pitchfork-bifurcation|rẽ nhánh chĩa ba]] của N4 trong một hệ cơ học. @fig:lagm-hoop cho thấy các vị trí cân bằng với mọi tốc độ quay.

::: figure fig:lagm-hoop {fig=c8-lagm-hoop width=1.0}
(a) Hạt cườm trên vòng tại vị trí cân bằng $q_*$, với trọng lực và lực ly tâm. Tổng của chúng không có phần nào dọc theo vòng. (b) Các vị trí cân bằng theo $\Omega^2R/g$. Các đường nét liền là ổn định và các đường nét đứt là không ổn định. Các nhánh $\pm q_*$ rời khỏi $0$ tại $\Omega^2 = g/R$.
:::

::: example ex:lagm-hoop-numbers (Một vòng 25 xentimét)
Với $R = 0.25$ m và $g = 9.81$ m/s$^2$ tốc độ quay tới hạn là $\sqrt{g/R} = 6.264$ mỗi giây, tức là $59.8$ vòng mỗi phút. Dưới tốc độ đó hạt cườm nằm yên ở điểm thấp nhất. Tại $\Omega^2 = 2g/R$, tức $84.6$ vòng mỗi phút, $\cos q_* = \frac12$ và hạt cườm nằm yên ở $60$ độ. Ở mọi tốc độ quay $q_* < 90$ độ: hạt cườm không bao giờ nằm yên ở độ cao của tâm.
:::

## Con lắc Foucault

Năm 1851 Foucault cho thấy sự quay của Trái đất bằng một con lắc [@foucault1851]. Cho con lắc có một sợi dây dài với độ dài $\ell$ ở vĩ độ $\beta$, và cho các dao động của nó nhỏ. Cho $(y_1, y_2)$ là vị trí theo phương ngang trong một hệ quy chiếu trên mặt đất, với $y_1$ về phía đông và $y_2$ về phía bắc, và $\nu^2 = g/\ell$. Ở cấp một chỉ phần thẳng đứng $\Omega\sin\beta$ của $\boldsymbol{\Omega}$ là quan trọng, và lực ly tâm chỉ làm thay đổi giá trị và hướng của $g$. Vậy @eq:lagm-frame-equation trở thành
$$ y_1'' = -\nu^2y_1 + 2\Omega\sin\beta \, y_2' , \qquad y_2'' = -\nu^2y_2 - 2\Omega\sin\beta \, y_1' . $$ {#eq:lagm-foucault}
Trong @exr:lagm-foucault bạn giải các phương trình này: quả nặng dao động trong một mặt phẳng, và mặt phẳng quay với tốc độ $-\Omega\sin\beta$. Dấu trừ nghĩa là theo chiều kim đồng hồ khi nhìn từ trên xuống ở nửa bắc của Trái đất. Ở Paris, $\beta = 48.85$ độ, mặt phẳng quay $11.3$ độ mỗi giờ, và một vòng đầy đủ mất $31.8$ giờ. Ở xích đạo nó không quay. @fig:lagm-foucault cho thấy đường đi với một sự quay nhanh hơn nhiều so với thực tế, để bạn nhìn thấy được.

::: figure fig:lagm-foucault {fig=c8-lagm-foucault width=0.6}
Con lắc Foucault nhìn từ trên xuống, với $\nu = 1$ và $\Omega\sin\beta = 0.05$. Quả nặng xuất phát từ trạng thái nghỉ tại chấm. Mỗi lần đưa đều lệch về bên phải của nó, và đường đi là một hình hoa thị với các điểm lùi trên đường tròn của biên độ.
:::

::: check chk:lagm-rotating
1. Một điểm nằm yên trong một hệ quy chiếu quán tính. Mô tả chuyển động của nó trong một hệ quy chiếu quay, và kiểm tra @eq:lagm-frame-equation với $U = 0$ cho nó.
2. Một đoàn tàu chạy về phía bắc ở vĩ độ $\beta > 0$. Lực Coriolis ép nó về phía nào?
3. Ở vĩ độ nào mặt phẳng của con lắc Foucault quay một vòng trong $48$ giờ? Lấy $24$ giờ cho một vòng quay của Trái đất.
:::
