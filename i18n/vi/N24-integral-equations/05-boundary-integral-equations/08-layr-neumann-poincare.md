---
title: "Phổ của toán tử lớp kép"
source: content/N24-integral-equations/05-boundary-integral-equations/08-layr-neumann-poincare.md
source_hash: "5cfaeb01"
translator: agent
reviewed_by: ""
---

Các toán tử $K$ và $K'$ là hai dạng của **toán tử Neumann-Poincaré** của $\Gamma$. Các trị riêng của chúng cho ta biết toán tử $K - \lambda$ khả nghịch với những $\lambda$ nào, và phép lặp $\varphi \mapsto 2K\varphi - 2f$ hội tụ nhanh đến mức nào, nếu phép lặp ấy hội tụ. Với phần lớn các đường cong, $k(x, y) \ne k(y, x)$, nên $K$ không tự liên hợp trong $L^2(\Gamma)$. Một tích vô hướng thứ hai khắc phục khuyết điểm này.

::: theorem thm:layr-symmetrization (Phép đối xứng hóa Plemelj) {lean="none: thư viện không có thế vị của các lớp và không có toán tử chỉ đối xứng đối với một tích vô hướng thứ hai"}
1. Trên $C(\Gamma)$, ta có $S_0 K' = K S_0$.
2. Cho $\psi \in C(\Gamma)$ và $\int_\Gamma \psi \, ds = 0$. Khi đó
$$ \int_\Gamma \psi \; \overline{S_0\psi} \, ds = \int_{\mathbb{R}^2} |\nabla S_0\psi|^2 \, dx , $$ {#eq:layr-energy}
và số này dương nếu $\psi \ne 0$.
3. Trên không gian $X_0' = \{ \psi \in C(\Gamma) : \int_\Gamma \psi \, ds = 0 \}$, công thức $\langle \varphi, \psi \rangle = \int_\Gamma \varphi \; \overline{S_0\psi} \, ds$ là một tích vô hướng. Toán tử $K'$ biến $X_0'$ thành một tập con của $X_0'$, và $\langle K'\varphi, \psi \rangle = \langle \varphi, K'\psi \rangle$ với $\varphi, \psi \in X_0'$.
:::

::: proof
*Phần 1.* Cho $\psi \in C(\Gamma)$ và đặt $v = S_0\psi$. Hàm $v$ điều hòa trong $\Omega$ với $\partial_n^{\mathrm{in}} v = K'\psi + \frac12 \psi$. Theo @thm:layr-representation,
$$ v(x) = S_0 \big( K'\psi + \tfrac12 \psi \big)(x) - D(v|_\Gamma)(x) , \qquad x \in \Omega . $$
Cho $x$ tiến tới một điểm của $\Gamma$. Theo @thm:layr-single-jump và @thm:layr-double-jump, trên $\Gamma$ ta được
$$ S_0\psi = S_0K'\psi + \tfrac12 S_0\psi - \big( K S_0\psi - \tfrac12 S_0\psi \big) , $$
tức là $S_0K'\psi = KS_0\psi$.

*Phần 2.* Ta cộng hai đồng nhất thức trong @eq:layr-energy-single. Các số hạng chứa $K'\psi$ triệt tiêu, và tổng là $\int_{\mathbb{R}^2} |\nabla v|^2 \, dx = \int_\Gamma \bar v \, \psi \, ds$, vì $\Gamma$ có diện tích 0. Nếu tổng này bằng 0, thì $\nabla v = 0$ bên ngoài $\Gamma$. Khi đó cả hai đạo hàm theo pháp tuyến của $v$ bằng 0, và hiệu $\psi$ của chúng bằng 0.

*Phần 3.* Nhân $\Phi(x - y)$ là thực và đối xứng, nên $\langle \varphi, \psi \rangle = \overline{\langle \psi, \varphi \rangle}$, và phần 2 nói rằng $\langle \psi, \psi \rangle > 0$ với $\psi \ne 0$. Nếu $\int_\Gamma \psi \, ds = 0$, thì $\int_\Gamma K'\psi \, ds = 0$, theo @eq:layr-adjoint-charge. Nhân của $K$ là thực, nên theo @eq:layr-pairing và phần 1,
$$ \langle K'\varphi, \psi \rangle = \int_\Gamma \varphi \; K \overline{S_0\psi} \, ds = \int_\Gamma \varphi \; \overline{K S_0\psi} \, ds = \int_\Gamma \varphi \; \overline{S_0 K'\psi} \, ds = \langle \varphi, K'\psi \rangle .$$
:::

Phương pháp này là **phép đối xứng hóa Plemelj**. Tích vô hướng này đo năng lượng của trường do một mật độ điện tích sinh ra. Không gian $X_0'$ không đầy đủ đối với tích vô hướng này, nên ta không thể dùng ngay định lý phổ cho toán tử tự liên hợp compact. Ta không cần đến định lý ấy. Lý thuyết phổ của các toán tử compact trong $C(\Gamma)$ cho ta các trị riêng, và tích vô hướng cho ta vị trí của chúng.

::: theorem thm:layr-spectrum (Phổ của $K$) {lean="none: thư viện không có thế vị của các lớp"}
Các toán tử $K$ và $K'$ trên $C(\Gamma)$ có cùng các trị riêng $\lambda \ne 0$, và các không gian riêng tương ứng có cùng số chiều hữu hạn.

1. Mọi trị riêng của $K$ và của $K'$ là số thực và thuộc khoảng $[-\frac12, \frac12)$.
2. Trị riêng $-\frac12$ là đơn: hạt nhân của $K + \frac12$ có số chiều 1, và $(K + \frac12)^2$ có cùng hạt nhân ấy. Điều tương tự đúng với $K'$.
3. Nếu $\lambda \ne 0$ là một trị riêng khác, thì $(K - \lambda)^2$ và $K - \lambda$ có cùng hạt nhân. Điều tương tự đúng với $K'$.
:::

::: proof
Khẳng định đầu tiên là phần 1 của @thm:fdet-alternative cho nhân $\frac{1}{\lambda} k$.

*Phần 1.* Cho $K'\psi = \lambda\psi$ với $\psi \ne 0$ và $\lambda \ne -\frac12$. Ta lấy tích phân trên $\Gamma$ và dùng @eq:layr-adjoint-charge. Ta được $(\lambda + \frac12) \int_\Gamma \psi \, ds = 0$, nên tổng điện tích bằng 0. Đặt $v = S_0\psi$ và $E = \int_\Gamma \bar v \, \psi \, ds$. Theo @eq:layr-energy-single,
$$ \int_\Omega |\nabla v|^2 \, dx = \big( \lambda + \tfrac12 \big) E , \qquad \int_{\Omega'} |\nabla v|^2 \, dx = \big( \tfrac12 - \lambda \big) E , $$ {#eq:layr-two-energies}
và $E > 0$ theo @eq:layr-energy. Vậy $\lambda + \frac12$ và $\frac12 - \lambda$ là số thực và không âm. Theo bước 3 trong chứng minh của @thm:layr-dirichlet, $\frac12$ không phải là trị riêng. Vậy $-\frac12 < \lambda < \frac12$. Điều này chứng minh khẳng định cho $K'$ và cho mỗi trị riêng $\lambda \ne 0$ của $K$, còn 0 thì thuộc khoảng này.

*Phần 2 cho $K'$.* Hạt nhân của $K' + \frac12$ có số chiều 1, theo @thm:layr-neumann. Cho $(K' + \frac12)^2 \psi = 0$ và đặt $\eta = (K' + \frac12)\psi$. Khi đó $\eta = a\psi_0$ với một số $a$. Theo @eq:layr-adjoint-charge, $\int_\Gamma \eta \, ds = 0$. Vậy $a = 0$ và $\eta = 0$.

*Phần 3 cho $K'$.* Cho $(K' - \lambda)^2 \psi = 0$. Ta lấy tích phân và được $(-\frac12 - \lambda)^2 \int_\Gamma \psi \, ds = 0$, nên $\psi \in X_0'$. Khi đó $\eta = (K' - \lambda)\psi$ cũng thuộc $X_0'$. Vì $\lambda$ là số thực, phần 3 của @thm:layr-symmetrization cho $\langle \eta, \eta \rangle = \langle (K' - \lambda)^2 \psi, \psi \rangle = 0$. Vậy $\eta = 0$.

*Từ $K'$ sang $K$.* Ta có $(K - \lambda)^2 = \lambda^2 (I - L)$ với $L = \frac2\lambda K - \frac{1}{\lambda^2} K^2$. Toán tử $L$ có nhân liên tục. Nhân chuyển vị là nhân của $\frac2\lambda K' - \frac{1}{\lambda^2} K'^2$. Vậy hạt nhân của $(K - \lambda)^2$ và hạt nhân của $(K' - \lambda)^2$ có cùng số chiều, theo @thm:fdet-alternative, và đối với $K - \lambda$ và $K' - \lambda$ cũng vậy. Với $K'$, hai số chiều bằng nhau, nên với $K$, hai số chiều cũng bằng nhau. Hạt nhân của $K - \lambda$ là tập con của hạt nhân của $(K - \lambda)^2$, nên hai hạt nhân này là một.
:::

Chứng minh cũng giải thích ý nghĩa của số $\lambda$. Theo @eq:layr-two-energies, $\lambda + \frac12$ là tỉ lệ của phần năng lượng ở bên trong $\Gamma$ trong toàn bộ năng lượng của $v$. Nếu năng lượng ở hai phía bằng nhau, thì $\lambda = 0$. Trên một đường tròn thì luôn như vậy (@exr:layr-circle-spectrum).

## Elip

::: proposition prop:layr-ellipse (Các trị riêng của một elip) {lean="none: thư viện không có thế vị của các lớp"}
Cho $\Gamma$ là elip $\gamma(t) = (a \cos t, b \sin t)$ với $a \ge b > 0$, và đặt $q = \frac{a - b}{a + b}$. Xem như các hàm của $t$, ta có
$$ K 1 = - \tfrac12 , \qquad K \cos nt = - \tfrac12 q^n \cos nt , \qquad K \sin nt = \tfrac12 q^n \sin nt , \qquad n \ge 1 . $$ {#eq:layr-ellipse-spectrum}
Không có trị riêng $\lambda \ne 0$ nào khác.
:::

::: proof
Đặt $a = (1 + q) c$ và $b = (1 - q) c$ với $c = \frac{a + b}{2}$. Khi đó $ab = (1 - q^2) c^2$, $a^2 + b^2 = 2(1 + q^2) c^2$ và $a^2 - b^2 = 4q c^2$. Vậy nhân @eq:layr-ellipse-kernel là $p(t + \tau)$ với
$$ p(\theta) = - \frac{1}{4\pi} \cdot \frac{1 - q^2}{1 - 2q \cos\theta + q^2} = - \frac{1}{4\pi} \Big( 1 + 2 \sum_{n \ge 1} q^n \cos n\theta \Big) . $$ {#eq:layr-ellipse-fourier}
Dạng thứ hai là phần thực của chuỗi hình học $1 + 2\sum_{n \ge 1} z^n = \frac{1 + z}{1 - z}$ với $z = q e^{i\theta}$, và chuỗi hội tụ đều, vì $0 \le q < 1$. Ta thay chuỗi này vào $\int_0^{2\pi} p(t + \tau) \, \varphi(\tau) \, d\tau$. Với $\varphi = \cos n\tau$, chỉ có số hạng ứng với cùng số $n$ là khác 0, và
$$ \int_0^{2\pi} \cos n(t + \tau) \, \cos n\tau \, d\tau = \pi \cos nt , \qquad \int_0^{2\pi} \cos n(t + \tau) \, \sin n\tau \, d\tau = - \pi \sin nt . $$
Từ đó ta được @eq:layr-ellipse-spectrum.

Cho $K\varphi = \lambda\varphi$, trong đó $\lambda \ne 0$ không có trong danh sách. Nhân $p(t + \tau)$ đối xứng theo $t$ và $\tau$. Vậy với $e = \cos nt$ hoặc $\sin nt$ có trị riêng $\mu$, ta có $\lambda \int \varphi e \, dt = \int (K\varphi) e \, dt = \int \varphi (Ke) \, dt = \mu \int \varphi e \, dt$. Do đó mọi hệ số Fourier của $\varphi$ bằng 0, và $\varphi = 0$.
:::

::: example ex:layr-ellipse-eigenvalues (Elip có các bán trục 2 và 1)
Ở đây $q = \frac13$, và các trị riêng là $-\frac12$, $\pm\frac16$, $\pm\frac{1}{18}$, $\pm\frac{1}{54}$, v.v. Với các trị riêng âm, trường của một hàm riêng của $K'$ có năng lượng ở bên trong ít hơn ở bên ngoài, còn với các trị riêng dương thì năng lượng ở bên trong nhiều hơn. Với một đường tròn, $q = 0$, và chỉ còn lại $-\frac12$ và 0. Khi $b \to 0$, mọi trị riêng tiến tới $\pm\frac12$, và đường giới hạn không còn là một đường cong kín (@fig:layr-spectrum).
:::

::: figure fig:layr-spectrum {fig=n24-layr-spectrum width=0.8}
Các trị riêng $\pm\frac12 q^n$ với $n = 1, \dots, 8$ và trị riêng $-\frac12$ của các elip có $a = 1$, xem như các hàm của $b$. Tại $b = 1$, mọi trị riêng khác $-\frac12$ đều bằng 0. Các chấm nằm tại $b = \frac12$, ở đó các trị riêng là $\pm\frac16$, $\pm\frac1{18}$ và $\pm\frac1{54}$.
:::

Với các đường cong khác, chương trình tính các trị riêng. Chương trình dùng phép đối xứng hóa dưới dạng ma trận. Nếu $c(\Gamma) < 1$, thì toán tử $S_0$ là dương (@exr:layr-positive). Vậy với $N$ lớn, ma trận $M$ của toán tử này xác định dương, và $M = LL^{\mathsf T}$ với một ma trận tam giác $L$. Ma trận $L^{-1}(MK')L^{-\mathsf T}$ có cùng các trị riêng như ma trận $K'$. Ma trận này đối xứng, sai khác sai số của công thức cầu phương, và chương trình lấy phần đối xứng của nó. Điều kiện về dung lượng không gây khó khăn gì, vì $K$ không đổi khi ta thu nhỏ đường cong.

```go file=examples/N24/layers/spectrum.go region=spectrum
// Spectrum returns the eigenvalues of the discretized Neumann-Poincare
// operator, in rising order. The capacity of the curve must be less than 1.
// Then for many nodes the matrix m of S_0 is positive definite, m = l l^T. The
// matrix l^{-1} (S_0 K') l^{-T} has the eigenvalues of K'. It is symmetric up
// to the error of the rule, and jacobi takes its symmetric part.
func (q Nodes) Spectrum() []float64 {
    m := q.LogMatrix()
    n := len(m)
    b := make([][]float64, n)
    for i := range b {
        b[i] = make([]float64, n)
        for j := range b[i] {
            for k := range n {
                b[i][j] += m[i][k] * q.Speed[k] * q.Kernel(j, k) * q.W[j] / q.Speed[j]
            }
        }
    }
    l := cholesky(m)
    forward(l, b)
    b = transpose(b)
    forward(l, b)
    return jacobi(b)
}
```

Với đường cong hình sao $r = 1 + .3 \cos 5\theta$, chương trình tìm được $-\frac12$, hai trị riêng bội hai $\pm .2863$ và hai trị riêng bội hai $\pm .2433$, rồi các trị riêng bội hai $\pm .0749$, các trị riêng đơn $\pm .0693$ và các trị riêng bội hai $\pm .0644$. Các số này xuất hiện thành từng cặp $\pm\lambda$, như đối với elip.

## Chuỗi Neumann

Nếu $\Omega$ lồi, thì với $x, y \in \Gamma$, vectơ $x - y$ hướng về phía trong của tiếp tuyến tại $y$, nên $k(x, y) \le 0$. Nhân $-2k(x, y)$ không âm, và tích phân của nhân này theo $y$ bằng 1. Vậy $-2K\varphi$ là một trung bình của các giá trị của $\varphi$. Carl Neumann đã nhận ra điều này, và ông giải bài toán Dirichlet bằng cách lấy trung bình của các trung bình. Phương trình $\varphi = 2K\varphi - 2f$ gợi ý chuỗi $\varphi = -2 \sum_j (2K)^j f$. Nhưng $2K$ có trị riêng $-1$ với các hàm riêng là hằng số, và với $f = 1$, các số hạng là $-2, +2, -2, \dots$. Vì vậy trước hết ta tách một hằng số ra khỏi $f$. Hằng số thích hợp là
$$ m(f) = \int_\Gamma f \psi_0 \, ds , $$ {#eq:layr-mean}
tức là giá trị ở vô cực của nghiệm bị chặn ở miền ngoài (@thm:layr-exterior).

::: theorem thm:layr-neumann-series (Chuỗi Neumann) {lean="none: thư viện không có thế vị của các lớp"}
Gọi $q_\Gamma$ là giá trị lớn nhất của $2|\lambda|$ trên các trị riêng $\lambda \ne -\frac12$ của $K$, hoặc là 0 nếu không có $\lambda$ như vậy. Khi đó $q_\Gamma < 1$. Với $f \in C(\Gamma)$, nghiệm của $(K - \frac12)\varphi = f$ là
$$ \varphi = - m(f) - 2 \sum_{j = 0}^\infty (2K)^j \big( f - m(f) \big) . $$ {#eq:layr-neumann-series}
Với mỗi $\rho$ sao cho $q_\Gamma < \rho < 1$, có một số $A$ sao cho sai số của tổng đến $j = J$ không vượt quá $A \rho^J \lVert f \rVert$ trên $\Gamma$, với mọi $f$ và $J$.
:::

::: proof
Theo phần 1 của @thm:layr-spectrum, mọi trị riêng $\lambda \ne -\frac12$ thỏa mãn $2|\lambda| < 1$. Theo @thm:fred-spectrum, với mỗi $\varepsilon > 0$ cho trước, chỉ có hữu hạn trị riêng thỏa mãn $2|\lambda| \ge \varepsilon$. Vậy có một giá trị lớn nhất $q_\Gamma$, và giá trị này nhỏ hơn 1.

Đặt $X_0 = \{ h \in C(\Gamma) : m(h) = 0 \}$. Đây là một không gian con đóng của $C(\Gamma)$. Theo @eq:layr-pairing,
$$ m(Kh) = \int_\Gamma (Kh) \, \psi_0 \, ds = \int_\Gamma h \, K'\psi_0 \, ds = - \tfrac12 \, m(h) , $$
nên $K$ biến $X_0$ thành một tập con của $X_0$. Gọi $T$ là hạn chế của $2K$ trên $X_0$. Đây là một toán tử compact trên không gian Banach $X_0$. Theo @thm:fred-spectrum, mỗi $z \ne 0$ thuộc phổ của $T$ là một trị riêng của $T$, nên $\frac z2$ là một trị riêng của $K$ có một hàm riêng thuộc $X_0$. Trị riêng này khác $-\frac12$, vì các hàm riêng ứng với $-\frac12$ là các hằng số, và $m(1) = 1$. Vậy bán kính phổ của $T$ không vượt quá $q_\Gamma$. Theo công thức Gelfand (@thm:sptr-gelfand), $\lVert T^j \rVert \le A_1 \rho^j$ với mọi $j$, trong đó $A_1$ là một số nào đó.

Bây giờ đặt $h = f - m(f)$. Khi đó $h \in X_0$, và chuỗi $\varphi_0 = -2 \sum_{j \ge 0} T^j h$ hội tụ trong $X_0$. Hàm $\varphi_0$ thỏa mãn $\varphi_0 - T\varphi_0 = -2h$, nên $(K - \frac12)\varphi_0 = h$. Mặt khác, $(K - \frac12)(-m(f)) = m(f)$. Vậy $\varphi = \varphi_0 - m(f)$ là nghiệm của $(K - \frac12)\varphi = f$. Phần còn lại của chuỗi sau $j = J$ không vượt quá $2 A_1 \sum_{j > J} \rho^j \lVert h \rVert$, và $\lVert h \rVert \le (1 + \int_\Gamma \psi_0 \, ds) \lVert f \rVert = 2 \lVert f \rVert$.
:::

::: example ex:layr-neumann-series (Chuỗi Neumann trên elip)
Cho $f = e^{x_1} \cos x_2$ trên elip có các bán trục 2 và 1. Mật độ cân bằng thỏa mãn $\psi_0 \, ds = \frac{dt}{2\pi}$, nên $m(f)$ là trung bình của $f(\gamma(t))$ trên một chu kỳ, và $m(f) = 1.902910$. Bảng dưới đây ghi sai số lớn nhất tại các nút của tổng đến $j = J$.

| $J$ | 0 | 1 | 2 | 3 | 4 | 5 | 10 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sai số | 1.80 | .512 | .162 | .0532 | .0176 | .00587 | $2.4 \cdot 10^{-5}$ | $4.1 \cdot 10^{-10}$ |

Mỗi bước chia sai số cho một số gần bằng 3. Điều này phù hợp với $q_\Gamma = 2 \cdot \frac16 = \frac13$. Nếu ta không tách $m(f)$ ra, thì phép lặp $\varphi_{j+1} = 2K\varphi_j - 2f$ từ $\varphi_0 = 0$ có các sai số 3.70, 2.42, 2.07, 1.96, 1.92, 1.91 với $j = 1, \dots, 6$. Các sai số này tiến tới $m(f)$ chứ không tiến tới 0, vì phép lặp dao động qua lại giữa $\varphi + m(f)$ và $\varphi - m(f)$.
:::

Hằng số $m(f)$ đã xuất hiện trong @sec:layr-neumann. Với một mật độ $\psi$ có tổng điện tích bằng 0, ta có $m(S_0\psi) = \int_\Gamma (S_0\psi) \, \psi_0 \, ds = \int_\Gamma \psi \, (S_0\psi_0) \, ds = V \int_\Gamma \psi \, ds = 0$. Vậy trong mọi nghiệm của bài toán Neumann trong, $S_0\psi$ là nghiệm có $m = 0$. Vì thế chương trình ở đó đã tìm được $e^{x_1} \cos x_2 - 1.90291$.

::: check chk:layr-neumann-poincare
1. Một elip có các bán trục 3 và 1. Ba trị riêng nào của $K$ có môđun lớn nhất? Trong mỗi bước, sai số của chuỗi Neumann giảm đi bao nhiêu lần?
2. Cho $\Gamma$ là một đường tròn. Có bao nhiêu số hạng của chuỗi @eq:layr-neumann-series khác 0? So sánh với @ex:layr-disc-poisson.
3. Chứng minh phần 1 của @thm:layr-spectrum dùng ở chỗ nào việc tổng điện tích của $\psi$ bằng 0?
:::
