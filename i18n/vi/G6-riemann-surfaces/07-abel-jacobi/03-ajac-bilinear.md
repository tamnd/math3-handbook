---
title: "Các hệ thức song tuyến"
source: content/G6-riemann-surfaces/07-abel-jacobi/03-ajac-bilinear.md
source_hash: "45841a09"
translator: agent
reviewed_by: ""
---

Mục này tính $\int_X \theta \wedge \eta$ từ các chu kỳ của $\theta$ và $\eta$. Với các vi phân chỉnh hình, kết quả là một đẳng thức và một bất đẳng thức giữa các chu kỳ, và chúng dẫn tới ma trận chu kỳ.

## Công thức

Cho $X$ là một mặt Riemann compact giống $g$ với một cơ sở đồng điều chính tắc $a_1, b_1, \dots, a_g, b_g$. Với một $1$-dạng đóng $\theta$, viết $A_i(\theta) = \int_{a_i} \theta$ và $B_i(\theta) = \int_{b_i} \theta$. Đây là các *A-chu kỳ* và các *B-chu kỳ* của $\theta$.

::: theorem thm:ajac-bilinear (Các hệ thức song tuyến Riemann) {lean="none: chứng minh lấy tích phân các vi phân trên một cơ sở chính tắc và dùng định lý Stokes trên mặt đã cắt, và Mathlib không có dạng vi phân trên đa tạp"}
1. Với các $1$-dạng phức đóng $\theta$ và $\eta$ trên $X$,
$$ \int_X \theta \wedge \eta = \sum_{i=1}^g \big( A_i(\theta) B_i(\eta) - B_i(\theta) A_i(\eta) \big) . $$ {#eq:ajac-bilinear}
2. Với $\omega, \omega' \in \Omega(X)$, tổng $\sum_i \big( A_i(\omega) B_i(\omega') - B_i(\omega) A_i(\omega') \big)$ bằng $0$.
3. Với $\omega \in \Omega(X)$ và $\omega \neq 0$,
$$ \operatorname{Im} \sum_{i=1}^g \overline{A_i(\omega)} \, B_i(\omega) = \frac{i}{2} \int_X \omega \wedge \bar\omega > 0 . $$ {#eq:ajac-positivity}
:::

::: proof
1. Cho $\eta_c$ là các dạng của @eq:ajac-dual-form, và đặt $\theta' = \sum_j \big( A_j(\theta) \, \eta_{b_j} - B_j(\theta) \, \eta_{a_j} \big)$. Chu kỳ của $\eta_c$ dọc theo $a$ là $a \cdot c$. Vậy @eq:ajac-canonical-table cho $\int_{a_i} \theta' = A_i(\theta)$ và $\int_{b_i} \theta' = - B_i(\theta) \, (b_i \cdot a_i) = B_i(\theta)$. Các dạng $\theta$ và $\theta'$ có cùng các chu kỳ, nên $\theta - \theta' = dF$ với một hàm trơn $F$ (@thm:sdf-period-map). Theo định lý Stokes, $\int_X dF \wedge \eta = \int_X d(F \eta) = 0$. Do đó
$$ \int_X \theta \wedge \eta = \sum_j \Big( A_j(\theta) \int_X \eta_{b_j} \wedge \eta - B_j(\theta) \int_X \eta_{a_j} \wedge \eta \Big) , $$
và theo @eq:ajac-dual-form, hai tích phân ở vế phải là $B_j(\eta)$ và $A_j(\eta)$.

2. Trong một bản đồ, $\omega \wedge \omega' = f f' \, dz \wedge dz = 0$.

3. Các chu kỳ của $\bar\omega$ là liên hợp của các chu kỳ của $\omega$. Vậy phần 1 cho $\int_X \omega \wedge \bar\omega = \sum_i (A_i \bar B_i - B_i \bar A_i) = - 2i \operatorname{Im} \sum_i \bar A_i B_i$, với $A_i = A_i(\omega)$ và $B_i = B_i(\omega)$. Nhân với $\frac{i}{2}$. Kết quả là dương theo @thm:sdf-positivity.
:::

Các phần 2 và 3 là **các hệ thức song tuyến Riemann**. Trên xuyến $\mathbb{C}/(\mathbb{Z} + i \mathbb{Z})$ với các chu trình $a$ và $b$ của Mục 7.2, lấy $\theta = dx$ và $\eta = dy$. Khi đó $\int_X dx \wedge dy = 1$, $A(\theta) = B(\eta) = 1$ và $B(\theta) = A(\eta) = 0$, điều này xác nhận dấu trong @eq:ajac-bilinear.

## Hình ảnh của mặt bị cắt

Riemann tìm ra công thức bằng cách cắt mở mặt. Giả sử các chu trình $a_i, b_i$ là các đường cong trơn từng khúc trên $X$ cắt nó thành một đa giác $P$ có $4g$ cạnh, như trong @fig:ajac-cut-open. Đa giác này đơn liên, nên $\theta = dF$ trên $P$, và theo định lý Stokes, $\int_X \theta \wedge \eta = \int_{\partial P} F \eta$.

Các giá trị của $F$ tại các điểm được dán của $a_i$ và $a_i^{-1}$ sai khác nhau $B_i(\theta)$, và tại các điểm được dán của $b_i$ và $b_i^{-1}$ sai khác nhau $- A_i(\theta)$. Vậy bốn cạnh này cho $A_i(\theta) B_i(\eta) - B_i(\theta) A_i(\eta)$, và tổng theo $i$ là @eq:ajac-bilinear. @exr:ajac-cut-open trình bày chi tiết.

Lập luận này cần các đường cong trơn, còn phép đồng phôi của $X$ với đa giác chỉ là liên tục. Chứng minh của ta chỉ dùng các lớp của các chu trình.

::: figure fig:ajac-cut-open {fig=g6-ajac-cut-open width=0.62}
Một phần biên của mặt bị cắt $P$, với các cạnh $a_i$, $b_i$, $a_i^{-1}$, $b_i^{-1}$. Các điểm $x$ và $x'$ là cùng một điểm của $X$, và $y$ và $y'$ cũng vậy. Hàm $F$ với $dF = \theta$ tăng thêm $B_i(\theta)$ từ $x$ tới $x'$ và tăng thêm $- A_i(\theta)$ từ $y$ tới $y'$.
:::

## Ma trận chu kỳ

::: proposition prop:ajac-normalized (Cơ sở chuẩn hóa) {lean="none: chứng minh dùng các hệ thức song tuyến Riemann, mà Mathlib không có"}
Ánh xạ $\Omega(X) \to \mathbb{C}^g$, $\omega \mapsto (A_1(\omega), \dots, A_g(\omega))$, là một đẳng cấu. Vậy $\Omega(X)$ có đúng một cơ sở $\omega_1, \dots, \omega_g$ với
$$ A_k(\omega_j) = \int_{a_k} \omega_j = \delta_{kj} . $$ {#eq:ajac-normalized}
:::

::: proof
Nếu mọi $A_i(\omega)$ bằng $0$ thì vế trái của @eq:ajac-positivity bằng $0$, nên $\omega = 0$. Do đó ánh xạ là đơn ánh, và cả hai không gian đều có số chiều $g$ (@thm:hodg-dimension).
:::

::: definition def:ajac-period-matrix (Ma trận chu kỳ) {lean="none: định nghĩa dùng các chu kỳ của các vi phân chỉnh hình trên một cơ sở chính tắc, mà Mathlib không có"}
Cho $\omega_1, \dots, \omega_g$ là cơ sở chuẩn hóa @eq:ajac-normalized ứng với một cơ sở đồng điều chính tắc của $X$. **Ma trận chu kỳ** của $X$ ứng với cơ sở đồng điều này là ma trận $Z$ cỡ $g \times g$ với các phần tử $Z_{kj} = B_k(\omega_j) = \int_{b_k} \omega_j$.
:::

Chỉ số thứ nhất là chu trình, và chỉ số thứ hai là vi phân. Trong thực hành, ta bắt đầu với một cơ sở bất kỳ $\omega'_1, \dots, \omega'_g$ của $\Omega(X)$ và tính các ma trận $\mathcal{A} = (A_k(\omega'_j))$ và $\mathcal{B} = (B_k(\omega'_j))$. Nếu $\omega_j = \sum_i \omega'_i M_{ij}$ là cơ sở chuẩn hóa thì $\mathcal{A} M = I$, nên $M = \mathcal{A}^{-1}$ và $Z = \mathcal{B} \mathcal{A}^{-1}$.

::: proposition prop:ajac-symmetric (Tính đối xứng) {lean="none: chứng minh dùng các hệ thức song tuyến Riemann, mà Mathlib không có"}
Ma trận chu kỳ là đối xứng, $Z_{kj} = Z_{jk}$.
:::

::: proof
Phần 2 của @thm:ajac-bilinear cho $\omega_k$ và $\omega_j$ nói rằng $0 = \sum_i (\delta_{ik} Z_{ij} - Z_{ik} \delta_{ij}) = Z_{kj} - Z_{jk}$.
:::

::: proposition prop:ajac-positive (Phần ảo dương) {lean="none: chứng minh dùng các hệ thức song tuyến Riemann, mà Mathlib không có"}
Ma trận đối xứng thực $\operatorname{Im} Z$ là xác định dương.
:::

::: proof
Cho $t \in \mathbb{R}^g$ với $t \neq 0$, và $\omega = \sum_j t_j \omega_j \neq 0$. Khi đó $A_k(\omega) = t_k$ và $B_k(\omega) = \sum_j Z_{kj} t_j$. Theo @eq:ajac-positivity, $0 < \operatorname{Im} \sum_{k, j} t_k Z_{kj} t_j = t^{\mathsf T} (\operatorname{Im} Z) \, t$.
:::

Khi $g = 1$, ma trận là một số $\tau$ với $\operatorname{Im} \tau > 0$. Nó phụ thuộc vào cơ sở đồng điều. Nếu $a' = pa + qb$ và $b' = ra + sb$ với $ps - qr = 1$ thì các chu kỳ của $\omega_1$ dọc theo $a'$ và $b'$ là $p + q\tau$ và $r + s\tau$, nên
$$ \tau' = \frac{s \tau + r}{q \tau + p} . $$ {#eq:ajac-change}
Đây là tác động của $\operatorname{SL}_2(\mathbb{Z})$ lên nửa mặt phẳng trên.

::: example ex:ajac-fifth-periods (Ma trận chu kỳ của $y^2 = x^5 - 1$)
Cho $\zeta = e^{2\pi i/5}$, và lấy $\omega'_1 = dx/y$, $\omega'_2 = x \, dx/y$ cùng các đường cong $c_1, \dots, c_4$ của @fig:ajac-hyperelliptic-basis. Tự đẳng cấu $\rho(x, y) = (\zeta x, y)$ thỏa $\rho^* \omega'_j = \zeta^j \omega'_j$. Nó chuyển $c_k$ thành một đường cong trên đoạn kế tiếp, tức là thành $\pm c_{k+1}$. Nó bảo toàn các số giao. Đặt $\varepsilon = c_1 \cdot \rho(c_1) = \pm 1$. Khi đó $c_{k+1} = \varepsilon \rho(c_k)$ với $k = 1, 2, 3$ là một cách chọn có $c_k \cdot c_{k+1} = 1$. Với $P_j = \int_{c_1} \omega'_j$ và $t_j = \varepsilon \zeta^j$, ta được $\int_{c_k} \omega'_j = t_j^{k-1} P_j$, nên với $a_1 = c_1$, $b_1 = c_2$, $a_2 = c_1 + c_3$ và $b_2 = c_4$,
$$ \mathcal{A} = \begin{pmatrix} P_1 & P_2 \\ (1 + t_1^2) P_1 & (1 + t_2^2) P_2 \end{pmatrix} , \qquad \mathcal{B} = \begin{pmatrix} t_1 P_1 & t_2 P_2 \\ t_1^3 P_1 & t_2^3 P_2 \end{pmatrix} . $$ {#eq:ajac-fifth-ab}
Tính dương @eq:ajac-positivity cho $\omega'_1$ là $|P_1|^2 \operatorname{Im}(2 t_1 + t_1^3) > 0$, và $\operatorname{Im}(2\zeta + \zeta^3) = 2 \sin 72^\circ - \sin 36^\circ > 0$. Vậy $P_1 \neq 0$ và $\varepsilon = 1$. Ngoài ra $P_2 \neq 0$, vì $\mathcal{A}$ khả nghịch theo @prop:ajac-normalized. Trong $Z = \mathcal{B} \mathcal{A}^{-1}$ các số $P_j$ triệt tiêu, và
$$ Z = \begin{pmatrix} 2i \sin 36^\circ & \dfrac{1}{\zeta + \zeta^2} \\[2ex] \dfrac{1}{\zeta + \zeta^2} & - \zeta^4 \end{pmatrix} \approx \begin{pmatrix} 1.17557 \, i & -0.19098 - 0.58779 \, i \\ -0.19098 - 0.58779 \, i & -0.30902 + 0.95106 \, i \end{pmatrix} . $$ {#eq:ajac-fifth-matrix}
Ma trận này đối xứng. Phần ảo có vết dương $2.12663$ và định thức $0.77254$, nên nó xác định dương.
:::

## Tính các chu kỳ

Trên đường cong $c_k$ của @eq:ajac-circle ta có $dx = - r_k \sin \varphi \, d\varphi$, nên thừa số $\sin \varphi$ triệt tiêu và
$$ \int_{c_k} \frac{x^{j-1} \, dx}{y} = i \int_0^{2\pi} \frac{x^{j-1}}{s_k(x)} \, d\varphi , \qquad x = m_k + r_k \cos \varphi . $$ {#eq:ajac-circle-period}
Hàm dưới dấu tích phân là một hàm chỉnh hình của $w = e^{i \varphi}$ trong một vành quanh đường tròn đơn vị. Với những hàm như vậy, công thức hình thang với $n$ bước bằng nhau có sai số giảm theo cấp số nhân theo $n$.

::: algorithm alg:ajac-periods (Ma trận chu kỳ của $y^2 = h(x)$) {lean="none: chứng minh rằng phương pháp đúng cần các cận sai số cho phép cầu phương dọc các chu trình, mà Mathlib không có"}
Đầu vào: các nghiệm phân biệt $e_1, \dots, e_N$ của $h$, với $N = 2g + 1$ hoặc $2g + 2$, được đánh số như trong Mục 7.2, và một số chẵn $n$ các nút. Số này đủ lớn để cách chọn trong bước 1 đi theo căn liên tục $s_k$.

Đầu ra: các ma trận $\mathcal{A}$ và $\mathcal{B}$ cho các vi phân $x^{j-1} dx/y$, và $Z$.

1. Với $k = 1, \dots, 2g$, tính $x_\nu = m_k + r_k \cos(2\pi\nu/n)$ với $0 \leq \nu < n$, và các căn bậc hai $s_\nu$ của $q_k(x_\nu)$. Với $\nu \geq 1$, lấy $s_\nu$ là căn gần $s_{\nu - 1}$ hơn.
2. Nếu $k \geq 2$, tính $u$ từ đường cong $c_{k-1}$ và $v$ từ $c_k$ theo @eq:ajac-directions. Nếu $\operatorname{Im}(\bar u v) < 0$, đổi dấu mọi $s_\nu$.
3. Đặt $C_{kj} = \frac{2 \pi i}{n} \sum_\nu x_\nu^{j-1}/s_\nu$ với $1 \leq j \leq g$.
4. Hàng $i$ của $\mathcal{A}$ là tổng các hàng $1, 3, \dots, 2i - 1$ của $C$, và hàng $i$ của $\mathcal{B}$ là hàng $2i$ của $C$.
5. Trả về $\mathcal{A}$, $\mathcal{B}$ và $Z = \mathcal{B} \mathcal{A}^{-1}$.
:::

Hàm `Circles` của gói `periodmatrix` thực hiện các bước 1 đến 3, với $s_0$ tại nghiệm $e_{k+1}$ và $s_{n/2}$ tại nghiệm $e_k$.

```go file=examples/G6/periodmatrix/periodmatrix.go region=circles
// Circles carries out steps 1 to 3 of the algorithm for y^2 = h(x). The
// slice e holds the 2g+1 or 2g+2 distinct roots of h, in the order of the
// text. Row k of the result holds the integrals of x^j dx/y, 0 <= j < g,
// along the curve over the segment from e[k] to e[k+1]. The signs are such
// that neighbours have the intersection number +1. The number n is even.
func Circles(e []complex128, n int) [][]complex128 {
    g := (len(e) - 1) / 2
    c := make([][]complex128, 2*g)
    var u complex128 // direction of the last curve at its end e[k]
    for k := range c {
        m, r := (e[k]+e[k+1])/2, (e[k+1]-e[k])/2
        x, s := make([]complex128, n), make([]complex128, n)
        for i := range x {
            x[i] = m + r*complex(math.Cos(2*math.Pi*float64(i)/float64(n)), 0)
            q := complex(1, 0)
            for l, root := range e {
                if l != k && l != k+1 {
                    q *= x[i] - root
                }
            }
            s[i] = cmplx.Sqrt(q)
            if i > 0 && cmplx.Abs(s[i]-s[i-1]) > cmplx.Abs(s[i]+s[i-1]) {
                s[i] = -s[i]
            }
        }
        sign := complex(1, 0)
        v := -1i * r * s[n/2]
        if k > 0 && imag(cmplx.Conj(u)*v) < 0 {
            sign = -1
        }
        u = sign * 1i * r * s[0]
        c[k] = make([]complex128, g)
        for i := range x {
            term := sign * complex(0, 2*math.Pi/float64(n)) / s[i]
            for j := range c[k] {
                c[k][j] += term
                term *= x[i]
            }
        }
    }
    return c
}
```

Với $y^2 = x^3 - x$ có các nghiệm $-1, 0, 1$, chương trình tìm được các chu kỳ $5.24411510\ldots$ và $5.24411510\ldots \, i$ của @eq:sdf-agm-period, nên $Z = i$. Với $y^2 = x^5 - 1$, kết quả khớp với @eq:ajac-fifth-matrix tới $10^{-12}$.

::: check chk:ajac-bilinear
1. Kiểm tra @eq:ajac-bilinear trên $\mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$ với $\theta = dz$ và $\eta = d\bar z$, với các chu trình $a = [0, 1]$ và $b = [0, \tau]$.
2. Một $\omega \in \Omega(X)$ khác không có thể chỉ có các chu kỳ thực không? Mọi A-chu kỳ của nó có thể là số thực không?
3. Một chương trình trả về $Z = \left( \begin{smallmatrix} i & 2 \\ 2 & -i \end{smallmatrix} \right)$. Chứng minh rằng đây không phải là một ma trận chu kỳ.
:::
