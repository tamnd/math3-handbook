---
title: Hai số từ toán tử hình dạng
source: content/G3-curves-and-surfaces/06-gauss-curvature/01-gcv-definitions.md
source_hash: "083d9848"
translator: agent
reviewed_by: ""
---

Cho $S$ là một mặt chính quy định hướng với trường pháp tuyến đơn vị $\mathbf{N}$, và cho $W_{\mathbf{p}} = -d\mathbf{N}_{\mathbf{p}}$ là toán tử hình dạng của nó tại $\mathbf{p}$ (@def:gmap-shape-operator). Nó là một ánh xạ tự liên hợp của mặt phẳng $T_{\mathbf{p}}S$, và các trị riêng của nó là các độ cong chính $k_1 \ge k_2$ (@def:gmap-principal-curvatures). Một ánh xạ tuyến tính của một mặt phẳng có hai số không phụ thuộc vào cơ sở: định thức và vết của nó.

## Các định nghĩa

::: definition def:gcv-gauss-curvature (Độ cong Gauss)
**Độ cong Gauss** của $S$ tại $\mathbf{p}$ là $K(\mathbf{p}) = \det W_{\mathbf{p}} = k_1 k_2$.
:::

::: lean def:gcv-gauss-curvature
:::

::: definition def:gcv-mean-curvature (Độ cong trung bình)
**Độ cong trung bình** của $S$ tại $\mathbf{p}$ là $H(\mathbf{p}) = \frac{1}{2}\operatorname{tr} W_{\mathbf{p}} = \frac{1}{2}(k_1 + k_2)$.
:::

::: lean def:gcv-mean-curvature
:::

Vậy một điểm là eliptic khi $K > 0$, hyperbolic khi $K < 0$, và parabolic hoặc dẹt khi $K = 0$ (@def:gmap-point-types). Khi ta đổi $\mathbf{N}$ thành $-\mathbf{N}$, toán tử hình dạng đổi thành $-W_{\mathbf{p}}$. Định thức của một ma trận $2 \times 2$ không thay đổi khi ma trận đổi dấu, còn vết thì đổi dấu. Vậy $K$ không phụ thuộc vào định hướng, và nó được xác định trên mỗi mặt chính quy, định hướng hay không. Độ cong trung bình đổi dấu cùng với $\mathbf{N}$, và chỉ $\lvert H \rvert$ được xác định mà không cần chọn pháp tuyến.

Một phép vị tự $\mathbf{p} \mapsto \lambda\mathbf{p}$ với $\lambda > 0$ chia các độ cong chính cho $\lambda$, như với một mặt cầu bán kính $\lambda r$. Vậy nó chia $H$ cho $\lambda$ và $K$ cho $\lambda^2$. Độ cong trung bình có đơn vị là nghịch đảo của độ dài, và độ cong Gauss có đơn vị là nghịch đảo của diện tích.

## Các công thức trong một bản đồ

::: theorem thm:gcv-formulas (Độ cong Gauss và độ cong trung bình trong một bản đồ)
Cho $\mathbf{x}$ là một bản đồ với pháp tuyến bản đồ, và cho $E$, $F$, $G$ và $e$, $f$, $g$ là các hệ số của hai dạng cơ bản. Khi đó
$$ K = \frac{eg - f^2}{EG - F^2} , \qquad H = \frac{eG - 2fF + gE}{2\,(EG - F^2)} . $$ {#eq:gcv-formulas}
Cả hai là các hàm trơn trên ảnh của bản đồ.
:::

::: proof
Theo @thm:gmap-weingarten, ma trận của $W$ trong cơ sở $\mathbf{x}_u$, $\mathbf{x}_v$ là $M^{-1}B$, với $M$ của @eq:ffm-matrix và $B$ của @eq:gmap-matrix. Định thức của $M^{-1}B$ là $\det B/\det M = (eg - f^2)/(EG - F^2)$. Với $M^{-1} = \frac{1}{EG - F^2}\begin{pmatrix} G & -F \\ -F & E \end{pmatrix}$, các phần tử đường chéo của $M^{-1}B$ là $(Ge - Ff)/(EG - F^2)$ và $(-Ff + Eg)/(EG - F^2)$, và tổng của chúng bằng hai lần công thức của $H$. Đây là @eq:gmap-det-trace. Sáu hệ số đều trơn và $EG - F^2 > 0$, nên $K$ và $H$ trơn.
:::

::: lean thm:gcv-formulas
:::

Các độ cong chính là nghiệm của một phương trình bậc hai, nên chúng không nhất thiết trơn tại những chỗ chúng bằng nhau. Ta có thể lấy lại chúng từ $K$ và $H$.

::: proposition prop:gcv-principal-from-kh (Các độ cong chính từ K và H)
Tại mỗi điểm $H^2 \ge K$, với dấu bằng xảy ra đúng tại các điểm rốn, và
$$ k_{1,2} = H \pm \sqrt{H^2 - K} . $$ {#eq:gcv-principal-from-kh}
Vậy $k_1$ và $k_2$ là các hàm liên tục trên $S$. Chúng trơn trên tập mở nơi $H^2 > K$, tức là tập các điểm không phải là điểm rốn.
:::

::: proof
[[characteristic-polynomial|Đa thức đặc trưng]] của $W_{\mathbf{p}}$ là $\lambda^2 - (\operatorname{tr} W_{\mathbf{p}})\lambda + \det W_{\mathbf{p}} = \lambda^2 - 2H\lambda + K$. Các nghiệm của nó là $k_1$ và $k_2$, và chúng bằng $H \pm \sqrt{H^2 - K}$. Ngoài ra $H^2 - K = \frac14 (k_1 + k_2)^2 - k_1k_2 = \frac14 (k_1 - k_2)^2 \ge 0$, và nó bằng $0$ đúng khi $k_1 = k_2$, tại một điểm rốn (@def:gmap-umbilical). Các hàm $H$ và $K$ trơn theo @thm:gcv-formulas, hàm căn bậc hai liên tục trên $[0, \infty)$ và trơn trên $(0, \infty)$, và tập $H^2 > K$ là mở.
:::

::: lean prop:gcv-principal-from-kh
:::

::: example ex:gcv-basic (Năm mặt)
1. Một mặt phẳng có $W = 0$, nên $K = H = 0$.
2. Mặt cầu bán kính $r$ với pháp tuyến hướng ra ngoài có $W = -\frac1r\,\mathrm{id}$ (@ex:gmap-forms). Vậy $K = 1/r^2$ và $H = -1/r$ tại mọi điểm.
3. Mặt trụ bán kính $r$ với pháp tuyến hướng ra ngoài có $k_1 = 0$ và $k_2 = -1/r$. Vậy $K = 0$ và $H = -1/(2r)$.
4. Mặt yên ngựa $z = (x^2 - y^2)/2$ có $k_{1,2} = \pm 1$ tại gốc tọa độ. Vậy $K = -1$ và $H = 0$ tại đó.
5. Mặt xuyến của @eq:gmap-torus có, theo @eq:gcv-formulas,
$$ K = \frac{\cos v}{R\,(A + R\cos v)} , \qquad H = -\frac{A + 2R\cos v}{2R\,(A + R\cos v)} . $$ {#eq:gcv-torus}
:::

Với pháp tuyến hướng ra ngoài, mặt cầu có độ cong trung bình âm. Nhiều sách chọn pháp tuyến hướng vào trong trên các mặt đóng, để mặt cầu có $H = 1/r$. Dấu của $H$ là một quy ước, còn dấu của $K$ thì không.

## Tính các độ cong bằng máy tính

Gói `examples/G3/surface` của Chương 5 tính hai dạng cơ bản bằng sai phân trung tâm. Khi đó @eq:gcv-formulas cho $K$ và $H$.

::: algorithm alg:gcv-curvatures (Độ cong Gauss và độ cong trung bình trong một bản đồ)
Đầu vào: một bản đồ $\mathbf{x}$, một điểm $(u, v)$ và một bước $h$.

1. Tính $E$, $F$, $G$ như trong @alg:ffm-coefficients và $e$, $f$, $g$ như trong @alg:gmap-principal.
2. Trả về $K = (eg - f^2)/(EG - F^2)$ và $H = (eG - 2fF + gE)/(2(EG - F^2))$.
:::

::: lean alg:gcv-curvatures
:::

```go file=examples/G3/surface/curvature.go region=curvatures
// Curvatures returns the Gauss curvature K = (eg - f^2) / (EG - F^2) and the mean curvature
// H = (eG - 2fF + gE) / (2(EG - F^2)) of x at (u, v), for the chart normal x_u x x_v / |x_u x x_v|. The six
// coefficients come from FirstForm and SecondForm with the step h. K does not depend on the normal; H changes sign
// with it.
func Curvatures(x Patch, u, v, h float64) (K, H float64) {
    E, F, G := FirstForm(x, u, v, h)
    e, f, g := SecondForm(x, u, v, h)
    det := E*G - F*F
    return (e*g - f*f) / det, (e*G - 2*f*F + g*E) / (2 * det)
}
```

Khác với @alg:gmap-principal, thuật toán này không cần căn bậc hai, nên nó không gặp khó khăn tại các điểm rốn. Các bài kiểm thử của gói kiểm tra mặt cầu đơn vị, mặt trụ bán kính $2$ và mặt xuyến tại năm giá trị của $v$. Chúng cũng kiểm tra mặt dây xích và mặt đinh ốc của @ex:ffm-catenoid, một đồ thị, và ellipsoid với các bán trục $3$, $2$, $1$. Tất cả đều khớp với các giá trị chính xác tới $10^{-5}$ hoặc tốt hơn.

::: check chk:gcv-definitions
1. Tại một điểm, các độ cong chính là $3$ và $-1$. Tìm $K$ và $H$, và tìm lại chúng với pháp tuyến ngược lại.
2. Tại một điểm $K = 4$ và $H = -2$. Chứng tỏ rằng điểm đó là một điểm rốn, và tìm $W_{\mathbf{p}}$.
:::
