---
title: "Tính một phép quay"
source: content/C8-classical-mechanics/06-rigid-bodies/08-rigb-computing.md
source_hash: "c2e78840"
translator: agent
reviewed_by: ""
---

Một chương trình ngắn giải các phương trình của chương này. Phép quay $R$ cần cẩn thận, vì nó phải ở trong nhóm.

## Các phương trình Euler

::: algorithm alg:rigb-euler (Các phương trình Euler với hai phép kiểm tra)
1. đầu vào: các mômen $I_1, I_2, I_3 > 0$, điểm xuất phát $\boldsymbol{\Omega}_0$, bước $h > 0$ và số bước $n$
2. tính $E$ và $\lvert\mathbf{M}\rvert^2$ của $\boldsymbol{\Omega}_0$ theo @eq:rigb-integrals
3. với $k = 0, 1, \dots, n - 1$:
4. $\quad$ tìm $\boldsymbol{\Omega}_{k+1}$ bằng một bước của @alg:foe-rk4 cho $\boldsymbol{\Omega}' = \mathbb{I}^{-1}(\mathbb{I}\boldsymbol{\Omega} \times \boldsymbol{\Omega})$
5. $\quad$ tính $E$ và $\lvert\mathbf{M}\rvert^2$ của $\boldsymbol{\Omega}_{k+1}$, và ghi lại các thay đổi lớn nhất
6. trả về $\boldsymbol{\Omega}_0, \dots, \boldsymbol{\Omega}_n$ và hai thay đổi lớn nhất
:::

Gói Go `rigidbody` có bước này trong `EulerStep`. Với $I = (1, 2, 3)$, $\boldsymbol{\Omega}_0 = (1, 1, 1)$ và $h = 10^{-3}$, cả hai hằng số thay đổi ít hơn $10^{-11}$ trong thời gian $100$. Với $h = 0.1$ năng lượng thay đổi $3.3 \cdot 10^{-5}$, và với $h = 0.05$ là $1.0 \cdot 10^{-6}$. Các phép kiểm tra này không thấy một sai số dọc theo đường polhode, là một sai số về thời gian.

## Một bước ở trong nhóm

Một bước Runge-Kutta cho chín phần tử của $R' = R\hat{\boldsymbol{\Omega}}$ cộng các ma trận. Một tổng của các phép quay nói chung không là một phép quay, nên kết quả ra khỏi $SO(3)$. Với $h = 0.1$ trong thời gian $100$, một phần tử của $R^{\mathsf T}R - I$ tăng đến $4.4 \cdot 10^{-4}$. Cách tốt hơn là nhân.

::: algorithm alg:rigb-lie-step (Một bước trong nhóm)
1. đầu vào: các mômen, $\boldsymbol{\Omega}_k$, $R_k \in SO(3)$ và bước $h > 0$
2. tìm $\bar{\boldsymbol{\Omega}}$ bằng một bước cỡ $h/2$ của @alg:rigb-euler từ $\boldsymbol{\Omega}_k$, và $\boldsymbol{\Omega}_{k+1}$ bằng một bước thứ hai từ $\bar{\boldsymbol{\Omega}}$
3. đặt $\mathbf{w} = h\bar{\boldsymbol{\Omega}}$ và $r = \lvert\mathbf{w}\rvert$
4. đặt $\alpha = \frac{\sin r}{r}$ và $\beta = \frac{1 - \cos r}{r^2}$ nếu $r > 0$, và $\alpha = 1$, $\beta = \frac12$ nếu $r = 0$
5. đặt $R_{k+1} = R_k\bigl(I + \alpha\hat{\mathbf{w}} + \beta\hat{\mathbf{w}}^2\bigr)$
6. trả về $\boldsymbol{\Omega}_{k+1}$ và $R_{k+1}$
:::

Theo @prop:lgp-rodrigues thừa số trong bước 5 là phép quay $e^{\hat{\mathbf{w}}}$, mà @alg:lgp-exp tính cho một nhóm tổng quát. Vậy $R_{k+1}$ là một tích của các phép quay, và chỉ sai số làm tròn mới có thể đưa nó ra khỏi $SO(3)$. Hàm `Exp` tính thừa số này, với $1 - \cos r = 2\sin^2(r/2)$, không mất chữ số nào khi $r$ nhỏ.

```go file=examples/C8/rigidbody/rigidbody.go region=lie
// LieStep moves w and R by the time h: R is multiplied by the rotation with
// the angular velocity w(t + h/2) of the middle of the step.
func LieStep(I, w Vec, r Mat, h float64) (Vec, Mat) {
    mid := EulerStep(I, w, h/2)
    r = r.Mul(Exp(Vec{h * mid[0], h * mid[1], h * mid[2]}))
    return EulerStep(I, mid, h/2), r
}
```

Bước này chính xác khi $\boldsymbol{\Omega}$ không đổi. Nói chung sai số của nó là $O(h^3)$. Để thấy điều này, đặt $S(\tau) = R(t_0)^{\mathsf T}R(t_0 + \tau)$ với điểm giữa $t_0$ của bước. Khi đó $S(\tau) = I + \tau\hat{\boldsymbol{\Omega}} + \frac12\tau^2(\hat{\boldsymbol{\Omega}}^2 + \hat{\boldsymbol{\Omega}}') + O(\tau^3)$ với các giá trị tại $t_0$. Một phép tính ngắn cho $S(h/2) = S(-h/2)e^{h\hat{\boldsymbol{\Omega}}} + O(h^3)$. Một phép quay không làm thay đổi độ lớn của các sai số của các bước trước, nên $n$ bước trong một thời gian cố định có sai số $O(nh^3) = O(h^2)$.

Vectơ $R_k\mathbb{I}\boldsymbol{\Omega}_k$ phải không đổi, nên nó kiểm tra $R$. Với điểm xuất phát $(1, 1, 1)$ và thời gian $100$ sai số lớn nhất của nó là $8.6 \cdot 10^{-3}$ với $h = 0.1$ và $2.1 \cdot 10^{-3}$ với $h = 0.05$. Sau $10^5$ bước với $h = 0.01$ mọi phần tử của $R^{\mathsf T}R - I$ ở dưới $10^{-12}$.

## Các quaternion đơn vị

Cách thứ hai dùng phủ kép $\rho$ của @thm:lgp-su2-so3. Cho $R(t) = \rho(q(t))$ với một quaternion đơn vị $q$, và đọc $\boldsymbol{\Omega}$ như một quaternion thuần ảo. Vì $d\rho_1(\mathbf{w}) = 2\hat{\mathbf{w}}$, phương trình $R' = R\hat{\boldsymbol{\Omega}}$ trở thành $q' = \frac12q\,\boldsymbol{\Omega}$. Bước 5 trở thành $q_{k+1} = q_k\bigl(\cos\frac r2 + \sin\frac r2\,\frac{\mathbf{w}}{r}\bigr)$, và với $r = 0$ thừa số là $1$. Một phép chia $q_{k+1}$ cho độ dài của nó loại bỏ sai số làm tròn của độ dài. Các quaternion $q$ và $-q$ cho cùng một phép quay, nên đừng so sánh hai quaternion theo từng thành phần. Hàm `QuatStep` thực hiện bước này.

## Con quay

::: algorithm alg:rigb-top (Con quay Lagrange theo các góc Euler)
1. đầu vào: $I_1$, $I_3$, $mgl$, điểm xuất phát $\varphi, \theta, \psi$ với $0 < \theta < \pi$, các tốc độ $\theta'$, $\varphi'$, $\psi'$, bước $h > 0$ và số bước $n$
2. tính các hằng số $M_3$ và $M_z$ theo @eq:rigb-top-integrals, và dừng nếu $\lvert M_z\rvert = \lvert M_3\rvert$
3. lặp lại $n$ lần: một bước của @alg:foe-rk4 cho $(\varphi, \theta, \psi, \theta')$ với @eq:rigb-top-rates và $I_1\theta'' = -U_{\mathrm{eff}}'(\theta)$
4. trả về các trạng thái và thay đổi lớn nhất của $E_*$
:::

Theo @prop:rigb-top-reduction góc $\theta$ ở giữa hai đường tròn, nên $\sin\theta$ không đến gần $0$ trong chuyển động chính xác. Nếu $\lvert M_z\rvert$ gần $\lvert M_3\rvert$, thì trục có thể đi qua sát phương thẳng đứng, và các bước ở đó phải nhỏ. Với một con quay ngủ, hãy dùng @eq:rigb-heavy trong vật và @alg:rigb-lie-step.

::: check chk:rigb-computing
1. Vì sao thừa số mới trong bước 5 của @alg:rigb-lie-step phải đứng bên phải $R_k$?
2. Hãy tính quaternion $q_{k+1}$ với $\mathbf{w} = \pi\mathbf{e}_3$ và $q_k = 1$. Nó là phép quay nào?
3. Một chương trình giữ $E$ và $\lvert\mathbf{M}\rvert^2$ với độ chính xác $10^{-12}$. Điều này có cho thấy $\boldsymbol{\Omega}(100)$ đúng đến $10^{-12}$ không?
:::
