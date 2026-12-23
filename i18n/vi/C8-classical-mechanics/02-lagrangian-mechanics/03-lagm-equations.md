---
title: "Các phương trình Lagrange"
source: content/C8-classical-mechanics/02-lagrangian-mechanics/03-lagm-equations.md
source_hash: "055dbae7"
translator: agent
reviewed_by: ""
---

Nguyên lý d'Alembert cho $n$ phương trình với $n$ tọa độ. Ở dạng này mỗi phương trình cần gia tốc của mọi điểm. Lagrange tìm ra rằng động năng và thế năng là đủ [@lagrange1788].

## Từ nguyên lý đến các phương trình

Cho các lực đã biết có một thế năng, $\mathbf{F} = -\nabla U(\mathbf{x}, t)$, với gradient theo $\mathbf{x}$. Cho $\mathbf{x} = \mathbf{X}(q, t)$, trong đó với mỗi $t$ cố định ánh xạ $\mathbf{X}(\cdot, t)$ là nghịch đảo của một bản đồ của $Q_t$. Với một ràng buộc không chuyển động, $\mathbf{X}$ không phụ thuộc vào $t$. Vận tốc của một chuyển động $q(t)$ là $\mathbf{x}' = \mathbf{V}(q, q', t)$ với
$$ \mathbf{V}(q, v, t) = \sum_{i=1}^n v^i \frac{\partial\mathbf{X}}{\partial q^i}(q, t) + \frac{\partial\mathbf{X}}{\partial t}(q, t) . $$ {#eq:lagm-velocity}
Vậy động năng trở thành một hàm $T(q, v, t) = \frac12\mathbf{V} \cdot m\mathbf{V}$, và thế năng thành một hàm $U(q, t) = U(\mathbf{X}(q, t), t)$. Ở đây $q$ và $v$ là $2n$ biến độc lập.

::: proposition prop:lagm-lagrange-equations (Các phương trình Lagrange)
Cho $L(q, v, t) = T(q, v, t) - U(q, t)$. Với mỗi đường cong trơn $q(t)$ và $\mathbf{x}(t) = \mathbf{X}(q(t), t)$,
$$ (m\mathbf{x}'' + \nabla U) \cdot \frac{\partial\mathbf{X}}{\partial q^i} = \frac{d}{dt}\frac{\partial L}{\partial v^i}(q, q', t) - \frac{\partial L}{\partial q^i}(q, q', t) , \qquad i = 1, \dots, n . $$ {#eq:lagm-identity}
Vậy $\mathbf{x}(t)$ là một chuyển động với ràng buộc lý tưởng khi và chỉ khi $q(t)$ thỏa mãn
$$ \frac{d}{dt}\frac{\partial L}{\partial v^i}(q, q', t) = \frac{\partial L}{\partial q^i}(q, q', t) , \qquad i = 1, \dots, n . $$ {#eq:lagm-lagrange}
:::

::: proof
Kế hoạch: hai đẳng thức chuyển phép lấy đạo hàm từ $\mathbf{x}''$ sang $T$.

Theo @eq:lagm-velocity, $\partial\mathbf{V}/\partial v^i = \partial\mathbf{X}/\partial q^i$. Ngoài ra, dọc theo đường cong,
$$ \frac{d}{dt}\frac{\partial\mathbf{X}}{\partial q^i} = \sum_j \frac{\partial^2\mathbf{X}}{\partial q^j \partial q^i}(q^j)' + \frac{\partial^2\mathbf{X}}{\partial t \, \partial q^i} = \frac{\partial\mathbf{V}}{\partial q^i}(q, q', t) . $$
Vậy $\partial T/\partial v^i = m\mathbf{x}' \cdot \partial\mathbf{X}/\partial q^i$ và $\partial T/\partial q^i = m\mathbf{x}' \cdot \partial\mathbf{V}/\partial q^i$, và quy tắc tích cho
$$ \frac{d}{dt}\frac{\partial T}{\partial v^i} = m\mathbf{x}'' \cdot \frac{\partial\mathbf{X}}{\partial q^i} + m\mathbf{x}' \cdot \frac{\partial\mathbf{V}}{\partial q^i} = m\mathbf{x}'' \cdot \frac{\partial\mathbf{X}}{\partial q^i} + \frac{\partial T}{\partial q^i} . $$
Theo quy tắc dây chuyền $\nabla U \cdot \partial\mathbf{X}/\partial q^i = \partial U/\partial q^i$, và $\partial U/\partial v^i = 0$. Cộng hai kết quả để được @eq:lagm-identity. Khẳng định cuối là phần 3 của @thm:lagm-dalembert, tại mỗi thời điểm cố định với một ràng buộc chuyển động.
:::

::: lean prop:lagm-lagrange-equations
:::

Các phương trình @eq:lagm-lagrange là các **phương trình Lagrange**. Chúng không cần lực ràng buộc và không cần gia tốc. Nếu có các lực khác $\mathbf{F}_1$ tác động mà không có thế năng, cùng chứng minh đó đặt $\mathbf{F}_1 \cdot \partial\mathbf{X}/\partial q^i$ vào vế phải.

Phương pháp có bốn bước. Chọn các tọa độ $q$. Tính các vị trí, rồi các vận tốc, rồi $T$ và $U$. Đặt $L = T - U$. Viết một phương trình cho mỗi tọa độ.

## Bốn hệ

::: example ex:lagm-pendulum (Con lắc)
Từ $\mathbf{X}(q) = \ell(\sin q, -\cos q)$ ta được $\mathbf{x}' = \ell q'(\cos q, \sin q)$. Vậy
$$ L = \frac12 m\ell^2 v^2 + mg\ell\cos q , \qquad \frac{d}{dt}(m\ell^2 q') = -mg\ell\sin q , \qquad q'' = -\frac{g}{\ell}\sin q . $$
Đây là phương trình của Chương 1. Lực căng của thanh không hề xuất hiện.
:::

::: example ex:lagm-double-pendulum (Con lắc kép)
Cho cả hai khối lượng bằng $m$ và cả hai thanh dài $\ell$. Với @eq:lagm-pendulum-charts, $\mathbf{x}_1' = \ell\theta_1'(\cos\theta_1, \sin\theta_1)$ và $\mathbf{x}_2' = \mathbf{x}_1' + \ell\theta_2'(\cos\theta_2, \sin\theta_2)$. Hai vectơ đơn vị tạo với nhau góc $\theta_1 - \theta_2$, nên
$$ \begin{aligned} T &= \tfrac12 m\lvert\mathbf{x}_1'\rvert^2 + \tfrac12 m\lvert\mathbf{x}_2'\rvert^2 = m\ell^2\bigl( \theta_1'^2 + \tfrac12\theta_2'^2 + \theta_1'\theta_2'\cos(\theta_1 - \theta_2) \bigr) , \\ U &= -mg\ell(2\cos\theta_1 + \cos\theta_2) . \end{aligned} $$
Ta chia $L$ cho $m\ell^2$, điều này không làm thay đổi các phương trình, và chọn đơn vị thời gian sao cho $g/\ell = 1$:
$$ L = \theta_1'^2 + \tfrac12\theta_2'^2 + \theta_1'\theta_2'\cos(\theta_1 - \theta_2) + 2\cos\theta_1 + \cos\theta_2 . $$ {#eq:lagm-double-l}
Cho $\Delta = \theta_1 - \theta_2$. Với $\theta_1$ ta có
$$ \frac{d}{dt}\bigl( 2\theta_1' + \theta_2'\cos\Delta \bigr) = 2\theta_1'' + \theta_2''\cos\Delta - \theta_2'(\theta_1' - \theta_2')\sin\Delta , \qquad \frac{\partial L}{\partial\theta_1} = -\theta_1'\theta_2'\sin\Delta - 2\sin\theta_1 . $$
Các tích $\theta_1'\theta_2'\sin\Delta$ triệt tiêu nhau. Phương trình cho $\theta_2$ tương tự, và cả hai là
$$ \begin{aligned} 2\theta_1'' + \cos\Delta \, \theta_2'' &= -\sin\Delta \, \theta_2'^2 - 2\sin\theta_1 , \\ \cos\Delta \, \theta_1'' + \theta_2'' &= \sin\Delta \, \theta_1'^2 - \sin\theta_2 . \end{aligned} $$ {#eq:lagm-double-equations}
Với các góc nhỏ đây là các phương trình tuyến tính $2\theta_1'' + \theta_2'' = -2\theta_1$ và $\theta_1'' + \theta_2'' = -\theta_2$. Với $\theta_2 = \mp\sqrt2\,\theta_1$ chúng có các nghiệm với các tần số $\sqrt{2 \pm \sqrt2}$, tức là $1.847759$ và $0.765367$. Chương 4 tìm các tần số như vậy cho mọi vị trí cân bằng.
:::

::: example ex:lagm-spherical-pendulum (Con lắc cầu)
Trong các tọa độ $\theta, \varphi$ của @eq:lagm-pendulum-charts các vectơ $\partial\mathbf{X}/\partial\theta$ và $\partial\mathbf{X}/\partial\varphi$ trực giao, với các độ dài $\ell$ và $\ell\sin\theta$. Vậy
$$ L = \tfrac12 m\ell^2\bigl( \theta'^2 + \sin^2\theta \, \varphi'^2 \bigr) + mg\ell\cos\theta , $$ {#eq:lagm-spherical-l}
và các phương trình Lagrange là
$$ \theta'' = \sin\theta\cos\theta \, \varphi'^2 - \frac{g}{\ell}\sin\theta , \qquad \frac{d}{dt}\bigl( m\ell^2\sin^2\theta \, \varphi' \bigr) = 0 . $$ {#eq:lagm-spherical}
Góc $\varphi$ không xuất hiện trong $L$, nên đại lượng $m\ell^2\sin^2\theta \, \varphi'$ là hằng số. Nó là mômen động lượng đối với trục thẳng đứng. Chương 5 cho thấy mỗi phép đối xứng của $L$ cho một hằng số như vậy.
:::

::: example ex:lagm-hoop-equation (Hạt cườm trên một vòng quay)
Một hạt cườm trượt trên một vòng trơn nhẵn có bán kính $R$, và một động cơ quay vòng quanh đường kính thẳng đứng của nó với tốc độ quay không đổi $\Omega$. Với góc $q$ từ điểm thấp nhất,
$$ \mathbf{X}(q, t) = R(\sin q\cos\Omega t, \sin q\sin\Omega t, -\cos q) . $$
Ràng buộc này chuyển động. Vận tốc có phần $Rq'$ dọc theo vòng và phần $R\Omega\sin q$ ngang qua nó, nên
$$ L = \tfrac12 mR^2\bigl( v^2 + \Omega^2\sin^2 q \bigr) + mgR\cos q , \qquad q'' = \Omega^2\sin q\cos q - \frac{g}{R}\sin q . $$ {#eq:lagm-hoop}
Với $\Omega = 0$ đây là một con lắc. @sec:lagm-rotating tìm các vị trí cân bằng mới mà một vòng quay nhanh có.
:::

::: check chk:lagm-equations
1. Một điểm có khối lượng $m$ chuyển động trong mặt phẳng với $U = U(r)$. Viết $L$ trong các tọa độ cực $(r, \theta)$ và tìm các phương trình Lagrange.
2. Trong @ex:lagm-double-pendulum, kiểm tra phương trình cho $\theta_2$ trong @eq:lagm-double-equations.
3. Trong @ex:lagm-spherical-pendulum quả nặng xuất phát với $\varphi' = 0$ và $\theta \ne 0$. Chuyển động nào xảy ra?
:::
