---
title: "Vận tốc góc"
source: content/C8-classical-mechanics/06-rigid-bodies/02-rigb-angular-velocity.md
source_hash: "adf8ec89"
translator: agent
reviewed_by: ""
---

Vận tốc của vị trí $R(t)$ là ma trận $R'(t)$ có chín phần tử. Chỉ ba trong số chúng là tự do, vì $SO(3)$ có số chiều $3$. Mục này tìm ra ba con số đó. Nhắc lại từ G4 ma trận phản đối xứng $\hat{\mathbf{w}}$ với $\hat{\mathbf{w}}\mathbf{x} = \mathbf{w} \times \mathbf{x}$ (@prop:lgp-so3-cross).

## Hai vectơ cho một vận tốc

::: proposition prop:rigb-angular-velocity (Hai vận tốc góc)
Cho $R(t) \in SO(3)$ trơn. Khi đó $R^{\mathsf T}R'$ và $R'R^{\mathsf T}$ là phản đối xứng. Vậy có đúng một $\boldsymbol{\Omega}(t)$ và một $\boldsymbol{\Omega}_s(t)$ trong $\mathbb{R}^3$ với
$$ R' = R\,\hat{\boldsymbol{\Omega}} = \hat{\boldsymbol{\Omega}}_s\,R , \qquad \text{và} \qquad \boldsymbol{\Omega}_s = R\,\boldsymbol{\Omega} . $$ {#eq:rigb-angular-velocity}
:::

::: lean prop:rigb-angular-velocity
:::

Chứng minh là @exr:rigb-angular-velocity. Nó lấy đạo hàm $R^{\mathsf T}R = I$, và dùng quy tắc
$$ R(\mathbf{a} \times \mathbf{b}) = R\mathbf{a} \times R\mathbf{b} \qquad \text{với } R \in SO(3) . $$ {#eq:rigb-cross-rotation}
Quy tắc này đúng vì hai vế có cùng tích vô hướng với mỗi $R\mathbf{c}$: hai tích đó là $\det(\mathbf{a}, \mathbf{b}, \mathbf{c})$ và $\det(R\mathbf{a}, R\mathbf{b}, R\mathbf{c})$, và $\det R = 1$.

::: definition def:rigb-angular-velocity (Vận tốc góc)
Vectơ $\boldsymbol{\Omega}$ của @eq:rigb-angular-velocity là **vận tốc góc** trong vật, và $\boldsymbol{\Omega}_s = R\boldsymbol{\Omega}$ là vận tốc góc trong không gian.
:::

::: lean def:rigb-angular-velocity
:::

Chúng là các thành phần của cùng một mũi tên trong hai hệ quy chiếu. Nếu $R(t) = R(\mathbf{n}, \nu t)$ quay quanh một trục cố định, thì $\boldsymbol{\Omega} = \boldsymbol{\Omega}_s = \nu\mathbf{n}$ theo công thức Rodrigues. Đây là vectơ của một hệ quy chiếu quay trong Chương 2.

::: proposition prop:rigb-velocities (Các vận tốc trong vật)
Điểm $\mathbf{x} = R\mathbf{b}$ của vật có vận tốc $\mathbf{x}' = \boldsymbol{\Omega}_s \times \mathbf{x}$ trong hệ quy chiếu không gian. Các thành phần trong vật của vận tốc này là $R^{\mathsf T}\mathbf{x}' = \boldsymbol{\Omega} \times \mathbf{b}$.
:::

::: proof
Theo @eq:rigb-angular-velocity, $\mathbf{x}' = R'\mathbf{b} = \hat{\boldsymbol{\Omega}}_sR\mathbf{b} = \boldsymbol{\Omega}_s \times \mathbf{x}$, và $\mathbf{x}' = R\hat{\boldsymbol{\Omega}}\mathbf{b} = R(\boldsymbol{\Omega} \times \mathbf{b})$.
:::

::: lean prop:rigb-velocities
:::

Vậy tại mỗi thời điểm có $\boldsymbol{\Omega}_s \ne \mathbf{0}$, các điểm đứng yên là các điểm trên đường thẳng của $\boldsymbol{\Omega}_s$, gọi là trục quay tức thời. Các điểm khác chuyển động vuông góc với nó, với một tốc độ tăng tỉ lệ với khoảng cách đến nó.

## Vận tốc góc theo các góc Euler

Cho $R$ như trong @eq:rigb-euler-angles. Quy tắc tích cho $R^{\mathsf T}R'$ có ba số hạng, mỗi góc một số hạng. Với $R_1 = R(\mathbf{e}_1, \theta)$ và $R_3 = R(\mathbf{e}_3, \psi)$ nó cho $\boldsymbol{\Omega} = \varphi' R_3^{\mathsf T}R_1^{\mathsf T}\mathbf{e}_3 + \theta' R_3^{\mathsf T}\mathbf{e}_1 + \psi'\mathbf{e}_3$. Ở đây $R_1^{\mathsf T}\mathbf{e}_3 = (0, \sin\theta, \cos\theta)$, nên
$$ \boldsymbol{\Omega} = \begin{pmatrix} \varphi'\sin\theta\sin\psi + \theta'\cos\psi \\ \varphi'\sin\theta\cos\psi - \theta'\sin\psi \\ \varphi'\cos\theta + \psi' \end{pmatrix} . $$ {#eq:rigb-euler-omega}
Nói riêng $\Omega_1^2 + \Omega_2^2 = \theta'^2 + \varphi'^2\sin^2\theta$, không chứa $\psi$. Ta dùng điều này cho con quay.

## Một điểm chuyển động trong vật

Một con kiến đi trên vật đang quay, nên vị trí $\mathbf{b}(t)$ của nó trong hệ quy chiếu gắn với vật phụ thuộc vào $t$.

::: proposition prop:rigb-coriolis (Vận tốc và gia tốc trong một hệ quy chiếu quay)
Cho $\mathbf{x}(t) = R(t)\mathbf{b}(t)$ với $R$ và $\mathbf{b}$ trơn. Khi đó
$$ \begin{aligned} \mathbf{x}' &= R\bigl(\mathbf{b}' + \boldsymbol{\Omega} \times \mathbf{b}\bigr) , \\ \mathbf{x}'' &= R\bigl(\mathbf{b}'' + 2\,\boldsymbol{\Omega} \times \mathbf{b}' + \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{b}) + \boldsymbol{\Omega}' \times \mathbf{b}\bigr) . \end{aligned} $$ {#eq:rigb-coriolis}
:::

::: proof
Với mỗi $\mathbf{c}(t)$ trơn, quy tắc tích và @eq:rigb-angular-velocity cho $(R\mathbf{c})' = R(\mathbf{c}' + \boldsymbol{\Omega} \times \mathbf{c})$. Với $\mathbf{c} = \mathbf{b}$ đây là công thức thứ nhất. Dùng lại nó với $\mathbf{c} = \mathbf{b}' + \boldsymbol{\Omega} \times \mathbf{b}$. Khi đó $\mathbf{c}' = \mathbf{b}'' + \boldsymbol{\Omega}' \times \mathbf{b} + \boldsymbol{\Omega} \times \mathbf{b}'$, và $\boldsymbol{\Omega} \times \mathbf{c}$ thêm vào hai số hạng còn lại.
:::

::: lean prop:rigb-coriolis
:::

Cho $m\mathbf{x}'' = \mathbf{F}_s$, và đặt $\mathbf{F} = R^{\mathsf T}\mathbf{F}_s$ là lực trong hệ quy chiếu gắn với vật. Khi đó $m\mathbf{b}''$ là $\mathbf{F}$ trừ đi ba số hạng cuối nhân với $m$. Với $\boldsymbol{\Omega}$ không đổi đây là @eq:lagm-frame-equation, với lực Coriolis $-2m\,\boldsymbol{\Omega} \times \mathbf{b}'$ và lực ly tâm. Số hạng mới $-m\,\boldsymbol{\Omega}' \times \mathbf{b}$ xuất hiện khi chính chuyển động quay thay đổi [@arnold1989, §27].

::: pitfall pit:rigb-derivative (Hãy lấy đạo hàm trong một hệ quy chiếu)
Với một vectơ có các thành phần trong vật là $\mathbf{c}$ và các thành phần trong không gian là $\mathbf{c}_s = R\mathbf{c}$, các thành phần của $\mathbf{c}_s'$ trong vật là $\mathbf{c}' + \boldsymbol{\Omega} \times \mathbf{c}$ chứ không phải $\mathbf{c}'$. Một vectơ cố định trong không gian có $\mathbf{c}' = \mathbf{c} \times \boldsymbol{\Omega}$. Vận tốc góc thì đặc biệt: $\boldsymbol{\Omega}_s' = R\boldsymbol{\Omega}'$, vì $\boldsymbol{\Omega} \times \boldsymbol{\Omega} = \mathbf{0}$.
:::

::: check chk:rigb-angular-velocity
1. Cho $R(t) = R(\mathbf{e}_3, t)R(\mathbf{e}_1, t)$. Hãy tìm $\boldsymbol{\Omega}_s$ và $\boldsymbol{\Omega}$ tại $t = 0$ và tại $t = \pi/2$.
2. Thay $R(t)$ bằng $BR(t)$ với một phép quay không đổi $B$. $\boldsymbol{\Omega}$ và $\boldsymbol{\Omega}_s$ thay đổi thế nào?
3. Một vật quay với $\theta$ không đổi và $\psi' = 0$. Những thành phần nào của $\boldsymbol{\Omega}$ bằng không với mọi $t$, nếu có?
:::
