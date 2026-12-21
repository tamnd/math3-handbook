---
title: "Bài toán Plateau"
source: content/G3-curves-and-surfaces/11-minimal-surfaces/06-msf-plateau.md
source_hash: "a414f509"
translator: agent
reviewed_by: ""
---

Một khung dây nhúng vào nước xà phòng khi nhấc ra có một màng trên nó, và màng đó là một mặt cực tiểu. Mục này phát biểu định lý Douglas và Radó rằng mọi đường cong đóng đều bao một mặt như vậy, nghiên cứu màng giữa hai vòng tròn, phát biểu định lý Bernstein, và tính các đồ thị cực tiểu bằng phép nới lỏng.

## Màng xà phòng

Sức căng bề mặt của một màng xà phòng là một lực trên một đơn vị độ dài trong màng, như nhau theo mọi hướng. Năng lượng của màng bằng sức căng này nhân với diện tích của nó. Ở trạng thái cân bằng, diện tích là tới hạn đối với mọi biến dạng nhỏ giữ khung cố định, nên màng là cực tiểu theo @cor:msf-critical. Áp suất là như nhau ở hai phía của một màng hở. Một bong bóng xà phòng có áp suất bên trong cao hơn, và nó có độ cong trung bình hằng khác $0$.

Plateau làm nhiều thí nghiệm như vậy và công bố chúng năm 1873 [@plateau1873]. Câu hỏi mang tên ông có từ trước đó; Lagrange đã đặt ra nó cho các đồ thị.

::: definition def:msf-plateau-problem (Bài toán Plateau)
**Bài toán Plateau** hỏi, với một đường cong đóng đơn $\Gamma$ cho trước trong $\mathbb{R}^3$, về một mặt cực tiểu dạng đĩa có biên $\Gamma$.
:::

::: lean def:msf-plateau-problem
:::

Với một đường cong nằm trong một mặt phẳng, câu trả lời là miền phẳng bên trong nó. Với một đường cong trong không gian, nói chung không có công thức nào. Douglas và Radó giải bài toán năm 1930 và 1931 ở dạng sau [@douglas1931; @rado1930].

::: theorem thm:msf-douglas-rado (Douglas và Radó)
Cho $\Gamma$ là một đường cong đóng đơn trong $\mathbb{R}^3$ có độ dài hữu hạn. Có một ánh xạ liên tục $\mathbf{x}$ từ đĩa đơn vị đóng vào $\mathbb{R}^3$ ánh xạ đường tròn đơn vị một đối một lên $\Gamma$. Các tọa độ của nó điều hòa trong đĩa mở, và ở đó $E = G$ và $F = 0$. Trong mọi ánh xạ như vậy của đĩa với biên $\Gamma$, nó có diện tích nhỏ nhất.
:::

Ánh xạ có thể không chính quy tại các điểm cô lập của đĩa mở, nơi $E = G = 0$. Theo @eq:msf-laplace nó là một mặt cực tiểu ở ngoài các điểm này. Các công trình sau đó cho thấy một nghiệm có diện tích nhỏ nhất không có điểm nào như vậy bên trong đĩa. Chứng minh của Douglas cực tiểu hóa năng lượng $\frac12 \iint (\lVert \mathbf{x}_u \rVert^2 + \lVert \mathbf{x}_v \rVert^2) \, du \, dv$ thay cho diện tích, và @exr:msf-douglas-source giải thích vì sao.

## Hai vòng tròn

Cho hai đường tròn bán kính $1$ nằm trong các mặt phẳng $z = -c$ và $z = c$ với trục $z$ là trục chung của chúng. Mặt tròn xoay của một đường dây xích $r = a\cosh(z/a)$ chứa cả hai đường tròn khi $a\cosh(c/a) = 1$. Với $t = c/a$ điều này là
$$ \frac{t}{\cosh t} = c . $$ {#eq:msf-rings}
Hàm $t/\cosh t$ tăng từ $0$ tới giá trị lớn nhất của nó tại nghiệm $t^* \approx 1.1997$ của $t\tanh t = 1$, rồi giảm về $0$. Giá trị lớn nhất của nó là $c^* = t^*/\cosh t^* \approx 0.6627$. Vậy với $c < c^*$ có hai mặt dây xích đi qua hai vòng tròn, với $c = c^*$ có một, và với $c > c^*$ không có mặt nào (@exr:msf-critical-distance). Khi đó theo @thm:msf-catenoid không có mặt cực tiểu tròn xoay nào nối hai vòng tròn.

::: algorithm alg:msf-catenoid (Các mặt dây xích qua hai vòng tròn)
Đầu vào: nửa khoảng cách $c > 0$ của hai vòng tròn bán kính $1$.

1. Tìm nghiệm $t^*$ của $t\tanh t = 1$ trong $[0.5, 2]$ bằng phương pháp chia đôi, và đặt $c^* = t^*/\cosh t^*$.
2. Nếu $c > c^*$, báo rằng không có mặt dây xích nào nối hai vòng tròn.
3. Ngược lại tìm các nghiệm $t_1 \le t^* \le t_2$ của @eq:msf-rings bằng phương pháp chia đôi trong $[0, t^*]$ và trong $[t^*, 50]$, và trả về $a_1 = c/t_1$ và $a_2 = c/t_2$.
:::

::: lean alg:msf-catenoid
:::

```go file=examples/G3/minimal/minimal.go region=catenoid
// Critical returns the root t* of t tanh t = 1 and the largest half distance c* = t*/cosh t* of two rings of
// radius 1 that a catenoid can join, by bisection.
func Critical() (t, c float64) {
    lo, hi := 0.5, 2.0
    for k := 0; k < 100; k++ {
        m := (lo + hi) / 2
        if m*math.Tanh(m) < 1 {
            lo = m
        } else {
            hi = m
        }
    }
    t = (lo + hi) / 2
    return t, t / math.Cosh(t)
}

// Catenoids returns the parameters a1 > a2 of the two catenoids r = a cosh(z/a) through the rings r = 1 at
// z = -c and z = c. It solves t/cosh t = c for t = c/a on each side of t*, by bisection. The result ok is
// false when c > c*, and then no catenoid joins the rings.
func Catenoids(c float64) (a1, a2 float64, ok bool) {
    ts, cs := Critical()
    if c <= 0 || c > cs {
        return 0, 0, false
    }
    root := func(lo, hi float64, up bool) float64 {
        for k := 0; k < 200; k++ {
            m := (lo + hi) / 2
            if (m/math.Cosh(m) < c) == up {
                lo = m
            } else {
                hi = m
            }
        }
        return (lo + hi) / 2
    }
    t1 := root(0, ts, true)
    t2 := root(ts, 50, false)
    return c / t1, c / t2, true
}

// CatenoidArea returns the area pi a (2c + a sinh(2c/a)) of the catenoid r = a cosh(z/a) for -c <= z <= c.
func CatenoidArea(a, c float64) float64 {
    return math.Pi * a * (2*c + a*math.Sinh(2*c/a))
}
```

Các phép thử tìm được $t^* = 1.199679$ và $c^* = 0.662743$. Với $c = 0.5$ chúng tìm được $a_1 = 0.848338$ và $a_2 = 0.235095$, và sai phân trung tâm cho $\lvert H \rvert < 10^{-5}$ trên cả hai mặt dây xích. Diện tích của mảnh giữa hai vòng tròn là $\pi a(2c + a\sinh(2c/a))$, vì $\sqrt{EG - F^2} = a\cosh^2(z/a)$ trong bản đồ @eq:msf-revolution. Với $c = 0.5$ mặt dây xích rộng có diện tích $5.9918$ và mặt hẹp có diện tích $6.8457$.

Cả hai mặt dây xích đều là cực tiểu, nhưng chỉ mặt rộng có thể là một màng xà phòng. Màng cũng có thể là hai đĩa phẳng, mỗi đĩa trong một vòng tròn, với diện tích $2\pi$. Ba diện tích được vẽ trong @fig:msf-catenoid-break. Với $c$ dưới $c_G \approx 0.5277$ mặt dây xích rộng có diện tích nhỏ hơn hai đĩa. Giữa $c_G$ và $c^*$ nó là tới hạn và ổn định, nhưng hai đĩa có diện tích nhỏ hơn. Khi hai vòng tròn rời xa nhau quá $c^*$, màng trở nên mỏng ở chỗ eo và vỡ ra, và còn lại hai đĩa.

::: figure fig:msf-catenoid-break {fig=g3-msf-catenoid-break width=0.7}
Diện tích của mặt dây xích rộng, của mặt dây xích hẹp và của hai đĩa, theo nửa khoảng cách $c$ của hai vòng tròn. Mặt dây xích rộng có diện tích nhỏ nhất khi $c < c_G \approx 0.5277$. Hai mặt dây xích gặp nhau tại $c^* \approx 0.6627$, và sau đó chỉ còn lại hai đĩa.
:::

## Định lý Bernstein

Các hàm điều hòa trên toàn mặt phẳng có thể tăng theo nhiều cách, như $x^2 - y^2$ hay $e^x\cos y$. Các nghiệm của phương trình mặt cực tiểu trên toàn mặt phẳng thì không thể.

::: theorem thm:msf-bernstein (Định lý Bernstein)
Cho $h$ là một hàm trơn trên toàn bộ $\mathbb{R}^2$ có đồ thị là cực tiểu. Khi đó $h$ là afin, và đồ thị là một mặt phẳng.
:::

Bernstein chứng minh điều này năm 1915 [@bernstein1915]. **Định lý Bernstein** cần toàn bộ mặt phẳng. Mặt Scherk là một đồ thị cực tiểu trên $(-\pi/2, \pi/2)^2$ không phải là mặt phẳng. Cùng câu hỏi trong số chiều cao hơn hỏi liệu một đồ thị cực tiểu trên toàn bộ $\mathbb{R}^n$ có phải là một siêu phẳng không. Câu trả lời là có với $n \le 7$, và năm 1969 Bombieri, De Giorgi và Giusti chứng minh rằng câu trả lời là không với $n \ge 8$ [@bombieri1969].

Với các mặt cực tiểu đầy đủ được nhúng và có độ cong toàn phần hữu hạn, mặt phẳng và mặt dây xích là những ví dụ duy nhất được biết trong hai thế kỷ. Năm 1984 Costa tìm ra một mặt mới có giống một với ba đầu [@costa1984], và Hoffman và Meeks chứng minh rằng nó không tự cắt [@hoffman1985]. Từ đó nhiều mặt như vậy đã được tìm ra, và @exr:msf-costa-source tính độ cong toàn phần của mặt Costa.

## Đồ thị cực tiểu bằng phép nới lỏng

Với một khung là một đồ thị trên biên của một hình vuông, ta có thể tìm màng dưới dạng một đồ thị $z = h(x, y)$ là nghiệm của @eq:msf-minimal-equation với các giá trị biên cho trước. Trên một lưới bước $d$, các sai phân trung tâm thay thế $h_x$, $h_y$, $h_{xx}$, $h_{yy}$ và $h_{xy}$. Giải phương trình nhận được tại điểm lưới $(i, j)$ theo $h_{ij}$, với các giá trị khác cố định. Với $p$, $q$ và $d^2 h_{xy}$ lấy từ các điểm lân cận, $A = 1 + q^2$ và $C = 1 + p^2$, ta được
$$ h_{ij} = \frac{A(h_{i+1,j} + h_{i-1,j}) + C(h_{i,j+1} + h_{i,j-1}) - 2pq \, d^2 h_{xy}}{2(A + C)} . $$ {#eq:msf-relax}
Với $p = q = 0$ đây là trung bình của bốn điểm lân cận, công thức năm điểm của @prop:hder-five-point cho toán tử Laplace.

::: algorithm alg:msf-relax (Một đồ thị cực tiểu bằng phép nới lỏng)
Đầu vào: các giá trị của $h$ trên biên của một lưới $(n + 1) \times (n + 1)$ điểm bước $d$, một giá trị đoán ban đầu bên trong, và số lượt quét.

1. Trong mỗi lượt quét, đi qua các điểm bên trong theo thứ tự, và thay $h_{ij}$ bằng vế phải của @eq:msf-relax với các giá trị hiện tại của các điểm lân cận.
2. Ghi lại thay đổi lớn nhất của một giá trị trong lượt quét.
3. Trả về lưới và danh sách các thay đổi.
:::

::: lean alg:msf-relax
:::

```go file=examples/G3/minimal/minimal.go region=relax
// Relax solves the minimal surface equation (1 + h_y^2) h_xx - 2 h_x h_y h_xy + (1 + h_x^2) h_yy = 0 on the
// grid of (n+1) x (n+1) points (x0 + i d, y0 + j d) of a square of side n d. The grid h holds the boundary
// values on its edges and a first guess inside. Each sweep visits the inner points in order and sets h[i][j]
// to the value that solves the equation of central differences at that point, with h_x, h_y and h_xy taken
// from the neighbours. Relax runs the given number of sweeps and returns, after each sweep, the largest
// change of a value in that sweep.
func Relax(h [][]float64, d float64, sweeps int) []float64 {
    n := len(h) - 1
    changes := make([]float64, 0, sweeps)
    for s := 0; s < sweeps; s++ {
        worst := 0.0
        for i := 1; i < n; i++ {
            for j := 1; j < n; j++ {
                p := (h[i+1][j] - h[i-1][j]) / (2 * d)
                q := (h[i][j+1] - h[i][j-1]) / (2 * d)
                pq := (h[i+1][j+1] - h[i+1][j-1] - h[i-1][j+1] + h[i-1][j-1]) / 4
                a, c := 1+q*q, 1+p*p
                next := (a*(h[i+1][j]+h[i-1][j]) + c*(h[i][j+1]+h[i][j-1]) - 2*p*q*pq) / (2 * (a + c))
                worst = math.Max(worst, math.Abs(next-h[i][j]))
                h[i][j] = next
            }
        }
        changes = append(changes, worst)
    }
    return changes
}
```

Các phép thử lấy các giá trị biên của mặt Scherk trên hình vuông $[-1.2, 1.2]^2$ và bắt đầu từ $0$ bên trong. Với $n = 16$ sai số lớn nhất so với @eq:msf-scherk là $1.20 \cdot 10^{-3}$, và với $n = 32$ là $3.03 \cdot 10^{-4}$. Tỉ số $3.94$ cho thấy một sai số cấp $d^2$. Số lượt quét tăng theo $n$: thay đổi lớn nhất giảm xuống dưới $10^{-10}$ sau $647$ lượt quét với $n = 16$ và sau $1968$ lượt quét với $n = 32$. Đồ thị trong @fig:msf-relaxation cho thấy sai số giảm ra sao.

::: figure fig:msf-relaxation {fig=g3-msf-relaxation width=0.7}
Sai số lớn nhất so với mặt Scherk (nét liền) và thay đổi lớn nhất trong một lượt quét (nét đứt) theo số lượt quét, với $n = 8$, $16$ và $32$ trên hình vuông $[-1.2, 1.2]^2$. Sai số dừng lại ở sai số của các sai phân, cấp $d^2$, trong khi thay đổi tiếp tục giảm.
:::

::: check chk:msf-plateau
1. Bài toán Plateau cho gì với một đường tròn trong một mặt phẳng? Với hai đường tròn trong hai mặt phẳng song song, câu trả lời có dạng đĩa không?
2. Với $c = 0.6$, cái nào có diện tích nhỏ hơn: mặt dây xích rộng hay hai đĩa?
3. Vì sao @eq:msf-relax rút về trung bình của bốn điểm lân cận khi $h$ là hằng số gần điểm đó?
:::
