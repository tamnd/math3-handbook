---
title: "Phương trình thử và miền ổn định"
source: content/C1-numerical-analysis/12-stiffness/02-stf-regions.md
source_hash: "4bc58474"
translator: agent
reviewed_by: ""
---

Phép tuyến tính hóa @eq:stf-linearized đưa câu hỏi về tính ổn định về các hệ tuyến tính $e' = J e$. Nếu $J$ chéo hóa được, một phép đổi biến tách hệ như vậy thành các phương trình vô hướng $w' = \lambda w$, mỗi phương trình cho một trị riêng. Vì vậy trước hết ta nghiên cứu một phương pháp trên một phương trình vô hướng.

::: definition def:stf-test-equation (Phương trình thử)
**Phương trình thử** của Dahlquist là
$$ y' = \lambda y , \qquad y(0) = 1 , \qquad \lambda \in \mathbb{C} , $$ {#eq:stf-test}
với nghiệm $y(t) = e^{\lambda t}$. Nghiệm suy giảm khi $\operatorname{Re} \lambda < 0$.
:::

::: lean def:stf-test-equation
:::

Số $\lambda$ là số phức, vì các ma trận thực có thể có trị riêng phức, chẳng hạn $\pm i \omega$ cho một bộ dao động. Một phương pháp áp dụng cho @eq:stf-test với bước $h$ chỉ phụ thuộc vào $h$ và $\lambda$ qua tích $z = h \lambda$. Ta muốn các giá trị tính được suy giảm, hoặc ít nhất vẫn bị chặn, khi nghiệm chính xác suy giảm.

## Hàm ổn định

::: theorem thm:stf-stability-function (Hàm ổn định của một phương pháp Runge-Kutta)
Cho một phương pháp Runge-Kutta có bảng $A$, $b$, $c$ với $s$ nấc, và cho $\mathbb{1} = (1, \dots, 1)^{T} \in \mathbb{R}^{s}$. Một bước của phương pháp trên @eq:stf-test từ $y_0$ cho $y_1 = R(z) \, y_0$, $z = h \lambda$, mỗi khi $I - z A$ khả nghịch, với
$$ R(z) = 1 + z \, b^{T} (I - z A)^{-1} \mathbb{1} = \frac{\det (I - z A + z \mathbb{1} b^{T})}{\det (I - z A)} . $$ {#eq:stf-stability-function}
Vậy $R$ là một hàm hữu tỉ có tử và mẫu bậc không quá $s$. Với một phương pháp hiện, $R$ là một đa thức bậc không quá $s$. Nếu phương pháp có bậc $p$ thì $R(z) = e^{z} + O(z^{p + 1})$ khi $z \to 0$.
:::

::: proof
Viết $K_i = h k_i$ cho các nấc của @eq:osm-runge-kutta. Trên $f(t, y) = \lambda y$, chúng thỏa $K_i = z (y_0 + \sum_j a_{ij} K_j)$, tức là $(I - z A) K = z y_0 \mathbb{1}$. Khi đó $y_1 = y_0 + b^{T} K = (1 + z b^{T} (I - z A)^{-1} \mathbb{1}) \, y_0$. Với dạng thứ hai, bổ đề định thức ma trận $\det (M + u v^{T}) = \det M \, (1 + v^{T} M^{-1} u)$ với $M = I - z A$, $u = z \mathbb{1}$ và $v = b$ cho thương. Mỗi định thức là một đa thức bậc không quá $s$ theo $z$, vì mỗi phần tử có bậc không quá 1. Với một phương pháp hiện, $A$ là tam giác dưới ngặt, nên $\det (I - z A) = 1$. Một phương pháp bậc $p$ có sai số địa phương $O(h^{p + 1})$ trên bài toán trơn @eq:stf-test với $\lambda$ cố định. Vì $y(h) = e^{z}$, điều này cho $R(z) - e^{z} = O(z^{p + 1})$.
:::

::: lean thm:stf-stability-function
:::

::: definition def:stf-stability-function (Hàm ổn định)
Hàm hữu tỉ $R$ của @eq:stf-stability-function là **hàm ổn định** của phương pháp Runge-Kutta.
:::

::: lean def:stf-stability-function
:::

Với phương pháp Euler hiện, $R(z) = 1 + z$, chính là @eq:stf-euler-factor với $z = -50 h$. Với phương pháp Euler ẩn, $R(z) = 1/(1 - z)$, và với phương pháp hình thang, $R(z) = (1 + z/2)/(1 - z/2)$. Với một phương pháp hiện có $s$ nấc và bậc $p = s \le 4$, đa thức $R$ trùng với $e^{z}$ đến $z^{s}$, nên nó là đa thức Taylor $1 + z + \dots + z^{s}/s!$. Với RK4, đó là
$$ R(z) = 1 + z + \frac{z^{2}}{2} + \frac{z^{3}}{6} + \frac{z^{4}}{24} . $$ {#eq:stf-rk4}
Chương trình tính $R(z)$ cho một bảng bất kỳ. Nó giải hệ tuyến tính phức $(I - z A) k = \mathbb{1}$ bằng phép khử Gauss và lập $1 + z \, b^{T} k$.

```go file=examples/C1/stiff/stiff.go region=stability-function
s := len(m.B)
M := make([][]complex128, s) // I - zA
one := make([]complex128, s)
for i := range M {
    M[i] = make([]complex128, s)
    for j := range M[i] {
        M[i][j] = -z * complex(m.A[i][j], 0)
    }
    M[i][i]++
    one[i] = 1
}
k := csolve(M, one) // the stages: (I - zA) k = 1
r := complex(1, 0)
for i := range k {
    r += z * complex(m.B[i], 0) * k[i]
}
return r
```

## Miền ổn định tuyệt đối

::: definition def:stf-region (Miền ổn định tuyệt đối)
**Miền ổn định tuyệt đối** của một phương pháp Runge-Kutta với hàm ổn định $R$ là
$$ \mathcal{S} = \{ z \in \mathbb{C} : \lvert R(z) \rvert \le 1 \} . $$ {#eq:stf-region}
Với một phương pháp đa bước tuyến tính @eq:lmm-method, $\mathcal{S}$ là tập các $z$ với $\alpha_k - z \beta_k \ne 0$ sao cho đa thức $\rho(\zeta) - z \sigma(\zeta)$ thỏa điều kiện nghiệm của @def:lmm-root-condition.
:::

::: lean def:stf-region
:::

Với $z \in \mathcal{S}$, các giá trị $y_n = R(z)^{n}$ vẫn bị chặn. Khi $\lvert R(z) \rvert > 1$, chúng tăng như $\lvert R(z) \rvert^{n}$, trong khi nghiệm chính xác có thể suy giảm. @sec:stf-multistep-regions giải thích trường hợp đa bước. Các hình của chương này tính $\mathcal{S}$ trên một lưới: chương trình kiểm tra một điều kiện tại mỗi điểm lưới, và biên của miền được vẽ như một đường mức của $\lvert R \rvert = 1$.

```go file=examples/C1/stiff/stiff.go region=region-grid
g := make([][]bool, ny)
for j := range g {
    g[j] = make([]bool, nx)
    y := y0 + float64(j)*(y1-y0)/float64(ny-1)
    for i := range g[j] {
        x := x0 + float64(i)*(x1-x0)/float64(nx-1)
        g[j][i] = stable(complex(x, y))
    }
}
return g
```

@fig:stf-rk-regions cho thấy các miền của năm phương pháp hiện. Miền của phương pháp Euler hiện là hình tròn $\lvert 1 + z \rvert \le 1$, tâm $-1$ và bán kính 1. Cả năm miền đều bị chặn, như phải vậy với các đa thức, và chúng lớn lên chậm theo số nấc: trên trục thực âm, chúng đến $-2$, $-2$, $-2.51$, $-2.79$ và $-3.31$. RK3 và RK4 chứa một đoạn của trục ảo, đến $\sqrt{3}$ và $2 \sqrt{2}$, điều này quan trọng với các dao động không tắt dần. Phương pháp Euler hiện và phương pháp Heun không chứa điểm nào của trục ảo ngoài 0, vì $\lvert 1 + i y \rvert^{2} = 1 + y^{2}$ và $\lvert 1 + i y - y^{2}/2 \rvert^{2} = 1 + y^{4}/4$.

::: figure fig:stf-rk-regions {fig=c1-stf-rk-regions width=0.8}
Các miền ổn định tuyệt đối của phương pháp Euler hiện, phương pháp Heun, RK3, RK4 và phương pháp Dormand-Prince bậc 5 (tô bóng). Trên trục thực âm, chúng kết thúc tại $-2$, $-2$, $-2.51$, $-2.79$ và $-3.31$. Miền của Dormand-Prince có hai đảo nhỏ gần $0.95 \pm 3.6 i$, và nó không chứa miền của RK4.
:::

## Hệ tuyến tính

Các miền vô hướng quyết định tính ổn định của các hệ tuyến tính với một ma trận chéo hóa được. Ở đây $\kappa(V) = \lVert V \rVert_2 \lVert V^{-1} \rVert_2$ là [[condition-number|số điều kiện]] của $V$.

::: proposition prop:stf-linear-system (Tính ổn định cho một hệ tuyến tính) {lean="none: chứng minh cần chuẩn phổ của ma trận V và số điều kiện của nó, và nó dài"}
Cho $J = V \Lambda V^{-1}$ với $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_m)$, và áp dụng một phương pháp Runge-Kutta với bước $h$ cho $y' = J y$. Khi đó
$$ \lVert y_n \rVert_2 \le \kappa(V) \, \max_i \lvert R(h \lambda_i) \rvert^{n} \, \lVert y_0 \rVert_2 . $$ {#eq:stf-system-bound}
Đặc biệt, nếu $h \lambda_i \in \mathcal{S}$ với mọi $i$ thì $\lVert y_n \rVert_2 \le \kappa(V) \lVert y_0 \rVert_2$ với mọi $n$.
:::

::: proof
Đặt $w = V^{-1} y$. Phương pháp giao hoán với phép đổi biến tuyến tính: nếu $k_1, \dots, k_s$ là các nấc cho $y' = J y$ từ $y_n$ thì $V^{-1} k_i$ là các nấc cho $w' = \Lambda w$ từ $V^{-1} y_n$. Điều này đúng vì mỗi phương trình nấc của @eq:osm-runge-kutta là tuyến tính theo các nấc và các giá trị. Hệ $w' = \Lambda w$ là $m$ phương trình thử, mỗi phương trình cho một thành phần. Vậy $w_{n, i} = R(h \lambda_i)^{n} w_{0, i}$, và $\lVert w_n \rVert_2 \le \max_i \lvert R(h \lambda_i) \rvert^{n} \lVert w_0 \rVert_2$. Khi đó $\lVert y_n \rVert_2 = \lVert V w_n \rVert_2 \le \lVert V \rVert_2 \lVert w_n \rVert_2$ và $\lVert w_0 \rVert_2 \le \lVert V^{-1} \rVert_2 \lVert y_0 \rVert_2$.
:::

Với một ma trận chuẩn tắc, $V$ là unita và $\kappa(V) = 1$. Với một ma trận xa chuẩn tắc, thừa số $\kappa(V)$ có thể lớn, và các trị riêng cho dáng điệu khi $n$ lớn nhưng không cho sự tăng tạm thời. Một nguồn điển hình của các hệ cứng lớn là phương pháp đường. Thay $u_t = u_{xx}$ trên $[0, 1]$, với $u = 0$ ở hai đầu, bằng các giá trị $u_i(t) \approx u(i \Delta x, t)$ trên một lưới với $\Delta x = 1/(N + 1)$ và sai phân cấp hai theo $x$:
$$ u_i' = \frac{u_{i - 1} - 2 u_i + u_{i + 1}}{\Delta x^{2}} \qquad (i = 1, \dots, N) , $$ {#eq:stf-heat}
với $u_0 = u_{N + 1} = 0$. Ma trận của hệ này đối xứng, với các trị riêng
$$ \lambda_k = -\frac{4}{\Delta x^{2}} \sin^{2} \frac{k \pi \Delta x}{2} \qquad (k = 1, \dots, N) , $$
từ $-\pi^{2}$ đến khoảng $-4/\Delta x^{2}$. Với $N = 20$, chúng nằm trong $[-1754, -9.85]$. Theo @prop:stf-linear-system, RK4 ổn định khi $h \le 2.79/1754 \approx 1.59 \cdot 10^{-3}$, và @fig:stf-eigenvalues cho thấy hai phía của giới hạn này. Chia đôi $\Delta x$ thì bước ổn định giảm 4 lần, trong khi mode chậm nhất, chính là mode ta cần, không thay đổi.

::: figure fig:stf-eigenvalues {fig=c1-stf-eigenvalues width=0.95}
Hệ @eq:stf-heat với $N = 20$ và RK4. (a) Các điểm $h \lambda_k$ so với miền của RK4 (màu xám): với $h = 1.5 \cdot 10^{-3}$ (vẽ phía trên trục), tất cả nằm bên trong; với $h = 2 \cdot 10^{-3}$ (phía dưới), sáu điểm lớn nhất về độ lớn nằm bên ngoài, điểm cuối tại $-3.51$. (b) $\lvert u_i \rvert$ lớn nhất với $u_i(0) = 1$ đến $t = 0.1$, thang lôgarit. Bước nhỏ hơn kết thúc tại $0.47$; với bước lớn hơn, $\lvert R(-3.51) \rvert = 2.76$, và các giá trị tăng đến khoảng $10^{18}$.
:::

::: check chk:stf-regions
1. Tính $R(z)$ cho phương pháp Heun từ bảng của nó bằng @eq:stf-stability-function.
2. $z = -1 + i$ có nằm trong miền của phương pháp Euler hiện không? $z = -2.5$ có nằm trong miền của RK4 không?
3. Với $N = 40$ trong @eq:stf-heat, bước ổn định lớn nhất của RK4 là bao nhiêu?
:::
