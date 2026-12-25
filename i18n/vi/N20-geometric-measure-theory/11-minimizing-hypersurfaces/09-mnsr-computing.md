---
title: "Tính toán"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/09-mnsr-computing.md
source_hash: "f37dec3c"
translator: agent
reviewed_by: ""
---

## Phương pháp Newton cho một đồ thị cực tiểu

Ta tìm một hàm $u$ trên một hình vuông với các giá trị cho trước trên các cạnh và thỏa mãn
$$ R(u) = (1 + u_y^2) \, u_{xx} - 2 u_x u_y u_{xy} + (1 + u_x^2) \, u_{yy} = 0 . $$ {#eq:mnsr-residual}
Trên một lưới với bước $h$, ta thay các đạo hàm bằng các sai phân trung tâm. Đạo hàm của $R$ tại $u$ theo hướng $d$ là
$$ (1 + u_y^2) \, d_{xx} - 2 u_x u_y d_{xy} + (1 + u_x^2) \, d_{yy} + 2 (u_x u_{yy} - u_y u_{xy}) \, d_x + 2 (u_y u_{xx} - u_x u_{xy}) \, d_y . $$ {#eq:mnsr-linearized}

::: algorithm alg:mnsr-newton (Phương pháp Newton cho phương trình mặt cực tiểu)
Đầu vào: các giá trị trên các cạnh của một lưới vuông, và $\tau > 0$. Đầu ra: một hàm trên lưới $u$ có các giá trị này và là một không điểm gần đúng của $R$.

1. Cho $u$ là hàm điều hòa rời rạc với các giá trị cho trước.
2. Giải hệ tuyến tính trong đó @eq:mnsr-linearized bằng $-R(u)$ tại mỗi điểm lưới bên trong, với $d = 0$ trên các cạnh.
3. Thay $u$ bằng $u + d$. Nếu $\max |d| < \tau$ thì dừng. Nếu không, trở lại bước 2.
:::

```go file=examples/N20/minimizers/minimizers.go region=stencil
// stencil returns the numbers w[a+1][b+1] with which the change of u at
// (i+a, j+b) enters the linear equation at (i, j).
func (f *Film) stencil(i, j int, k Kind) (w [3][3]float64) {
    h := 2 * f.L / float64(f.N)
    p, q, r, s, t := f.Jet(i, j)
    a, b, c, d, e := 1+q*q, -2*p*q, 1+p*p, 0.0, 0.0
    if k == Harmonic {
        a, b, c = 1, 0, 1
    }
    if k == Newton { // the derivatives of the residual in p and in q
        d, e = 2*p*t-2*q*s, 2*q*r-2*p*s
    }
    w[1][1] = -2 * (a + c) / (h * h)
    w[2][1], w[0][1] = a/(h*h)+d/(2*h), a/(h*h)-d/(2*h)
    w[1][2], w[1][0] = c/(h*h)+e/(2*h), c/(h*h)-e/(2*h)
    w[2][2], w[0][0] = b/(4*h*h), b/(4*h*h)
    w[2][0], w[0][2] = -b/(4*h*h), -b/(4*h*h)
    return w
}
```

Hàm `Jet` trả về các sai phân cho $u_x$, $u_y$, $u_{xx}$, $u_{xy}$ và $u_{yy}$. Loại `Frozen` bỏ đi hai số hạng cuối của @eq:mnsr-linearized. Đây là một phép lặp với các hệ số đóng băng, giống như @alg:eql-frozen. Phép thử là mặt Scherk trên $[-1, 1]^2$, nơi gradient của nó bị chặn. Ta dừng với $\tau = 10^{-10}$.

| $h$ | sai số lớn nhất | thương | số bước Newton | số bước đóng băng |
| --- | --- | --- | --- | --- |
| $1/4$ | $0.000691$ | | $4$ | $10$ |
| $1/8$ | $0.000182$ | $3.80$ | $4$ | $11$ |
| $1/16$ | $0.000047$ | $3.84$ | $4$ | $12$ |

Sai số giảm theo hệ số gần bằng $4$ khi ta chia đôi $h$, nên bậc là khoảng $2$. Với $h = \frac1{16}$, các thay đổi trong các bước Newton là $4 \cdot 10^{-2}$, $9 \cdot 10^{-4}$, $4 \cdot 10^{-7}$ và nhỏ hơn $10^{-12}$. Các bước đóng băng cho cùng một hàm, nhưng mỗi bước chỉ làm sai số giảm theo một hệ số không đổi.

Với các dữ liệu không có công thức, như trong @fig:mnsr-newton, ta chỉ có chương trình.

::: figure fig:mnsr-newton {fig=n20-mnsr-newton width=0.95}
Nghiệm của phương trình mặt cực tiểu trên $[-1, 1]^2$ với các giá trị $x^2 - y^2$ trên các cạnh, được tính với $h = \frac{1}{16}$. (a) Mặt đó. (b) Các đường mức của nó. Màng phẳng hơn mặt yên ngựa: tại $(\frac12, 0)$, độ cao của màng là $0.167$, còn mặt yên ngựa có $0.25$.
:::

## Các điểm góc trong một lát cắt cực tiểu

Một lát cắt cực tiểu (@alg:fper-min-cut) tìm một tập có chi phí nhỏ nhất trên một lưới. Chi phí của một cạnh trên mỗi đơn vị độ dài là khoảng $\varphi_4(\nu)$ hoặc $\varphi_8(\nu)$ từ @eq:fper-grid-norms, với bốn và với tám điểm ảnh kề. Chi phí nhỏ nhất có cắt các góc của dữ liệu không? Ta lặp lại phép so sánh của Mục 11.1 với các giá này. Hai cạnh của góc có các hướng $0°$ và $\theta$.

```go file=examples/N20/minimizers/minimizers.go region=saving
// Saving returns what a cut through a corner saves per unit of the distance
// from the vertex. The sides have the directions phi and phi + theta.
func Saving(price Norm, phi, theta float64) float64 {
    a, b := math.Cos(phi), math.Sin(phi)
    c, d := math.Cos(phi+theta), math.Sin(phi+theta)
    return price(a, b) + price(c, d) - price(c-a, d-b)
}
```

| $\theta$ | độ dài thật | bốn điểm ảnh kề | tám điểm ảnh kề |
| --- | --- | --- | --- |
| $45°$ | $1.23463$ | $1.41421$ | $1.17157$ |
| $90°$ | $0.58579$ | $0$ | $0.58579$ |
| $135°$ | $0.15224$ | $0$ | $0$ |
| $157.5°$ | $0.03843$ | $0$ | $0$ |

Phần tiết kiệm $0$ là chính xác. Trên đường đi dọc theo hai cạnh, hướng thay đổi từ $180°$ tới $\theta$. Giá $\varphi_4$ là tuyến tính trên mỗi góc phần tư của các hướng, còn $\varphi_8$ là tuyến tính trên mỗi hình quạt giữa hai bội liền kề của $45°$. Nếu cả hai hướng nằm trong một hình quạt như vậy thì đường đi dọc theo hai cạnh tốn bằng dây cung, và theo bất đẳng thức tam giác cho giá, không đường đi nào tốn ít hơn. Vậy với bốn điểm ảnh kề, một góc vuông có các cạnh dọc theo các trục vẫn còn, và với tám điểm ảnh kề, một góc $135°$ có một cạnh dọc theo một trục vẫn còn, nhưng không góc vuông nào còn lại. *Một lát cắt cực tiểu có thể có những điểm góc mà không tập cực tiểu hóa nào có*. Một lưới mịn hơn không loại bỏ chúng, vì các giá không phụ thuộc vào $h$.

::: check chk:mnsr-computing
1. Những số hạng nào của @eq:mnsr-linearized bằng không tại một điểm có $\nabla u = 0$?
2. Quay góc vuông đi $45°$, sao cho các cạnh của nó có các hướng $45°$ và $135°$. Một nhát cắt tiết kiệm được gì với bốn điểm ảnh kề?
3. Vì sao ta kiểm tra bậc trên $[-1, 1]^2$ mà không phải trên cả hình vuông $Q$ của @ex:mnsr-scherk?
:::
