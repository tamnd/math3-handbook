---
title: "Các phương pháp Runge-Kutta ẩn"
source: content/C1-numerical-analysis/12-stiffness/06-stf-implicit-rk.md
source_hash: "bdad2e8f"
translator: agent
reviewed_by: ""
---

Rào cản thứ hai đúng với các phương pháp đa bước tuyến tính. Các phương pháp Runge-Kutta với ma trận $A$ đầy thoát khỏi nó: chúng có thể A-ổn định với bậc bất kỳ. Cách đơn giản nhất để dựng chúng là collocation, cách này biến một lựa chọn các nút thành một phương pháp.

## Collocation

::: definition def:stf-collocation (Phương pháp collocation)
Cho $c_1, \dots, c_s$ là các số phân biệt trong $[0, 1]$. **Phương pháp collocation** với các nút này lấy đa thức $u$ bậc không quá $s$ với
$$ u(t_0) = y_0 , \qquad u'(t_0 + c_i h) = f\big( t_0 + c_i h, \, u(t_0 + c_i h) \big) \quad (i = 1, \dots, s) , $$ {#eq:stf-collocation}
và đặt $y_1 = u(t_0 + h)$.
:::

::: lean def:stf-collocation
:::

Đa thức thỏa phương trình vi phân tại $s$ nút của bước. Một phương pháp collocation là một phương pháp Runge-Kutta. Cho $\ell_1, \dots, \ell_s$ là cơ sở Lagrange của các nút, bậc $s - 1$. Vì $u'$ có bậc không quá $s - 1$, nó là đa thức nội suy của chính nó: $u'(t_0 + \tau h) = \sum_j k_j \ell_j(\tau)$ với $k_j = u'(t_0 + c_j h)$. Lấy tích phân từ 0 đến $c_i$ và từ 0 đến 1:
$$ u(t_0 + c_i h) = y_0 + h \sum_{j = 1}^{s} a_{ij} k_j , \qquad y_1 = y_0 + h \sum_{j = 1}^{s} b_j k_j , \qquad a_{ij} = \int_0^{c_i} \ell_j(\tau) \, d\tau , \quad b_j = \int_0^{1} \ell_j(\tau) \, d\tau . $$ {#eq:stf-collocation-tableau}
Khi đó các điều kiện @eq:stf-collocation là các phương trình nấc của @eq:osm-runge-kutta với bảng này. Các $b_j$ là các trọng số của công thức cầu phương nội suy với các nút $c_j$ trên $[0, 1]$. Với $s = 1$ và $c_1 = 1$, ta được phương pháp Euler ẩn. Với $c_1 = \frac{1}{2}$, ta được công thức trung điểm ẩn $y_1 = y_0 + h f(t_0 + \frac{1}{2} h, \frac{1}{2} (y_0 + y_1))$. Với $s = 2$ và các nút 0 và 1, ta được phương pháp hình thang.

Trên phương trình thử, hàm ổn định của một phương pháp collocation có một dạng tường minh. Đặt
$$ M(\tau) = \prod_{i = 1}^{s} (\tau - c_i) , \qquad D(z) = \sum_{j = 0}^{s} M^{(j)}(0) \, z^{s - j} , \qquad N(z) = \sum_{j = 0}^{s} M^{(j)}(1) \, z^{s - j} . $$ {#eq:stf-mnd}

::: theorem thm:stf-collocation-order (Hàm ổn định và bậc của một phương pháp collocation) {lean="none: chứng minh cần hàm ổn định của một phương pháp collocation như thương của hai đa thức, và nó dài"}
Phương pháp collocation với các nút $c_1, \dots, c_s$ có hàm ổn định $R = N/D$, và
$$ R(z) - e^{z} = -\frac{z^{s + 1}}{D(z)} \int_0^{1} e^{z (1 - \tau)} M(\tau) \, d\tau . $$ {#eq:stf-collocation-error}
Nếu $\int_0^{1} M(\tau) \tau^{m} \, d\tau = 0$ với $m = 0, \dots, r - 1$ thì $R(z) = e^{z} + O(z^{s + r + 1})$, nên phương pháp có bậc $s + r$ trên phương trình thử.
:::

::: proof
Cho $y_0 = 1$ và $v(\tau) = u(t_0 + \tau h)$, một đa thức bậc không quá $s$ theo $\tau$. Trên $y' = \lambda y$, các điều kiện @eq:stf-collocation thành $v'(c_i) = z v(c_i)$. Vậy $v' - z v$ có bậc không quá $s$ và triệt tiêu tại $s$ nút, do đó $v' - z v = \kappa M$ với một hằng số $\kappa$. Với $z \ne 0$, nghiệm đa thức của phương trình này là
$$ v = -\kappa \sum_{j = 0}^{s} \frac{M^{(j)}}{z^{j + 1}} , $$
như ta kiểm tra bằng cách áp dụng $\frac{d}{d\tau} - z$: tổng co lại thành $\kappa M$, vì $M^{(s + 1)} = 0$. Khi đó $v(0) = -\kappa D(z)/z^{s + 1} = 1$ cho $\kappa = -z^{s + 1}/D(z)$, và $R(z) = v(1) = -\kappa N(z)/z^{s + 1} = N(z)/D(z)$. Với sai số, $d(\tau) = v(\tau) - e^{z \tau}$ thỏa $d' - z d = \kappa M$ với $d(0) = 0$, nên $d(1) = \kappa \int_0^{1} e^{z (1 - \tau)} M(\tau) \, d\tau$, chính là @eq:stf-collocation-error. Khai triển $e^{z (1 - \tau)} = \sum_m z^{m} (1 - \tau)^{m}/m!$. Các số hạng với $m < r$ triệt tiêu theo giả thiết, nên tích phân là $O(z^{r})$. Vì $D(0) = M^{(s)}(0) = s! \ne 0$, thừa số phía trước là $O(z^{s + 1})$.
:::

Bậc trên phương trình thử là bậc của phương pháp trên mọi bài toán trơn: một phương pháp collocation có các nút cho một công thức cầu phương bậc $s + r$ thì có bậc $s + r$ [@hairer1993, Section II.7]. Chứng minh cho các bài toán phi tuyến cần thêm công cụ, và ta lấy nó từ tài liệu gốc. Các nút tốt nhất làm $M$ trực giao với mọi đa thức bậc nhỏ hơn $s$.

## Các phương pháp Gauss

**Phương pháp Gauss** với $s$ nấc là phương pháp collocation có các nút là các không điểm của đa thức Legendre bậc $s$, được chuyển về $[0, 1]$. Khi đó $M$ trực giao với các đa thức bậc nhỏ hơn $s$, và theo @thm:stf-collocation-order, phương pháp có bậc $2 s$, bậc cao nhất có thể với $s$ nấc. Các $b_j$ là các trọng số của [[gaussian-quadrature|cầu phương Gauss]] @def:qdr-gauss trên $[0, 1]$, vốn dương theo @prop:qdr-gauss-weights-positive. Phương pháp Gauss một nấc là công thức trung điểm ẩn. Với hai nấc, $c_{1, 2} = \frac{1}{2} \mp \frac{\sqrt{3}}{6}$, và bảng cùng hàm ổn định là
$$ \begin{array}{c|cc} \frac{1}{2} - \frac{\sqrt{3}}{6} & \frac{1}{4} & \frac{1}{4} - \frac{\sqrt{3}}{6} \\ \frac{1}{2} + \frac{\sqrt{3}}{6} & \frac{1}{4} + \frac{\sqrt{3}}{6} & \frac{1}{4} \\ \hline & \frac{1}{2} & \frac{1}{2} \end{array} \qquad\qquad R(z) = \frac{1 + \frac{1}{2} z + \frac{1}{12} z^{2}}{1 - \frac{1}{2} z + \frac{1}{12} z^{2}} . $$ {#eq:stf-gauss2}
J. C. Butcher nghiên cứu các phương pháp này năm 1964 [@butcher1964a].

::: theorem thm:stf-gauss-a-stable (Các phương pháp Gauss là A-ổn định) {lean="none: chứng minh cần hàm ổn định của các phương pháp Gauss và các không điểm của đa thức Legendre, và nó dài"}
Với mọi $s \ge 1$, phương pháp Gauss với $s$ nấc là A-ổn định. Hàm ổn định của nó là $R(z) = D(-z)/D(z)$, và $\lvert R(i y) \rvert = 1$ với mọi $y$ thực.
:::

::: proof
Cho $\operatorname{Re} z \le 0$ với $D(z) \ne 0$, và cho $v$ là đa thức collocation trong chứng minh của @thm:stf-collocation-order. Khi đó
$$ \lvert v(1) \rvert^{2} - \lvert v(0) \rvert^{2} = \int_0^{1} 2 \operatorname{Re} \big( \overline{v(\tau)} \, v'(\tau) \big) \, d\tau . $$
Hàm dưới dấu tích phân là một đa thức thực theo $\tau$ bậc không quá $2 s - 1$. Cầu phương Gauss với $s$ nút là chính xác với các đa thức như vậy (@thm:qdr-gauss-exact), nên tích phân bằng
$$ \sum_{j = 1}^{s} b_j \, 2 \operatorname{Re} \big( \overline{v(c_j)} \, v'(c_j) \big) = 2 \operatorname{Re} z \sum_{j = 1}^{s} b_j \lvert v(c_j) \rvert^{2} \le 0 , $$
vì $v'(c_j) = z v(c_j)$ và $b_j > 0$. Vậy $\lvert R(z) \rvert = \lvert v(1) \rvert \le 1$. Điều này đúng trên $\mathbb{C}^{-}$ trừ tại hữu hạn không điểm của $D$. Một cực điểm của $R$ trong $\mathbb{C}^{-}$ sẽ làm $\lvert R \rvert$ không bị chặn tại các điểm gần đó của $\mathbb{C}^{-}$, nên $R$ không có cực điểm ở đó, và $\lvert R \rvert \le 1$ trên toàn bộ $\mathbb{C}^{-}$ theo tính liên tục.

Các nút Gauss đối xứng, $c_{s + 1 - i} = 1 - c_i$, nên $M(1 - \tau) = (-1)^{s} M(\tau)$. Lấy đạo hàm $j$ lần và đặt $\tau = 0$ cho $M^{(j)}(1) = (-1)^{s - j} M^{(j)}(0)$. Khi đó $N(z) = \sum_j M^{(j)}(0) (-z)^{s - j} = D(-z)$. Vì $D$ có hệ số thực, $D(-i y)$ là liên hợp phức của $D(i y)$, và $\lvert R(i y) \rvert = 1$.
:::

Chứng minh là một lập luận năng lượng: trên phương trình thử với $\operatorname{Re} \lambda \le 0$, $\lvert y \rvert^{2}$ chính xác không tăng, và cầu phương Gauss giữ được tính chất này. Cái giá là $R(\infty) = 1$ khi $s$ chẵn và $-1$ khi $s$ lẻ, nên các phương pháp Gauss không L-ổn định, và @fig:stf-l-stability cho thấy chúng làm tắt dần các thành phần nhanh kém.

## Các phương pháp Radau IIA

**Phương pháp Radau IIA** với $s$ nấc là phương pháp collocation có các nút là các không điểm của
$$ M(\tau) = \frac{s!}{(2 s - 1)!} \, \frac{d^{s - 1}}{d\tau^{s - 1}} \Big( \tau^{s - 1} (\tau - 1)^{s} \Big) . $$ {#eq:stf-radau-nodes}
Lấy tích phân từng phần $s - 1$ lần cho thấy $M$ trực giao với các đa thức bậc không quá $s - 2$. Các số hạng biên triệt tiêu, vì $\tau^{s - 1} (\tau - 1)^{s}$ có không điểm cấp $s - 1$ tại 0 và cấp $s$ tại 1. Theo định lý Rolle, các không điểm là thực, nằm trong $(0, 1]$, và không điểm cuối cùng là $c_s = 1$. Vậy phương pháp có bậc $2 s - 1$ theo @thm:stf-collocation-order. Với một nấc, nó là phương pháp Euler ẩn. Với hai nấc, $c = (\frac{1}{3}, 1)$, và
$$ \begin{array}{c|cc} \frac{1}{3} & \frac{5}{12} & -\frac{1}{12} \\ 1 & \frac{3}{4} & \frac{1}{4} \\ \hline & \frac{3}{4} & \frac{1}{4} \end{array} \qquad\qquad R(z) = \frac{1 + \frac{1}{3} z}{1 - \frac{2}{3} z + \frac{1}{6} z^{2}} . $$ {#eq:stf-radau2}
Phương pháp ba nấc có bậc 5. Đó là phương pháp của các chương trình Go và của chương trình Radau5 của Hairer và Wanner [@hairer1996, Section IV.8].

::: proposition prop:stf-radau-l-stable (Các phương pháp Radau IIA) {lean="none: chứng minh cần các nút của các phương pháp Radau IIA với mọi s, từ các không điểm của một đa thức Jacobi, và nó dài"}
Với mọi $s$, phương pháp Radau IIA có $a_{sj} = b_j$ với mọi $j$, nên $y_1$ bằng giá trị nấc cuối cùng, và $R(\infty) = 0$. Các phương pháp với $s = 1$ và $s = 2$ là A-ổn định, và do đó L-ổn định.
:::

::: proof
Vì $c_s = 1$, @eq:stf-collocation-tableau cho $a_{sj} = \int_0^{1} \ell_j = b_j$, và $y_1 = u(t_0 + c_s h)$. Hệ số của $z^{s}$ trong $N$ là $M(1) = 0$, nên $N$ có bậc không quá $s - 1$, trong khi hệ số của $z^{s}$ trong $D$ là $M(0) = \prod_i (-c_i) \ne 0$, vì mọi nút đều dương. Do đó $R(z) \to 0$ khi $z \to \infty$. Với $s = 1$, $R(z) = 1/(1 - z)$ và @prop:stf-trapezoid-a-stable áp dụng được. Với $s = 2$, các cực điểm của @eq:stf-radau2 là $2 \pm i \sqrt{2}$, nằm trong nửa mặt phẳng phải, và
$$ \lvert D(i y) \rvert^{2} - \lvert N(i y) \rvert^{2} = \Big( 1 + \frac{y^{2}}{9} + \frac{y^{4}}{36} \Big) - \Big( 1 + \frac{y^{2}}{9} \Big) = \frac{y^{4}}{36} \ge 0 , $$
với $D$ và $N$ là mẫu số và tử số của @eq:stf-radau2. Vậy $\lvert R(i y) \rvert \le 1$, và @prop:stf-maximum-principle cho tính A-ổn định.
:::

Các phương pháp Radau IIA là A-ổn định với mọi $s$, theo một lập luận dài hơn với cùng phép thử [@hairer1996, Section IV.5]. @fig:stf-implicit-regions cho thấy các miền của bốn phương pháp ẩn. Với phương pháp hình thang và phương pháp Gauss, miền đúng bằng nửa mặt phẳng trái đóng. Với phương pháp Euler ẩn và Radau IIA, miền lớn hơn: tập không ổn định là một phần bị chặn của nửa mặt phẳng phải, nơi nghiệm chính xác tăng.

::: figure fig:stf-implicit-regions {fig=c1-stf-implicit-regions width=0.95}
Các miền của bốn phương pháp ẩn (tô bóng) trong cửa sổ $[-3, 7] \times [-5, 5]$. Phương pháp Euler ẩn có tập không ổn định $\lvert z - 1 \rvert < 1$. Phương pháp hình thang và phương pháp Gauss hai nấc đều có miền $\operatorname{Re} z \le 0$. Tập không ổn định của Radau IIA hai nấc đến 6 trên trục thực và lên đến $3.9$, quanh các cực điểm $2 \pm i \sqrt{2}$.
:::

## Chi phí của một bước

Với một hệ $n$ phương trình, $s$ nấc là $s n$ ẩn, liên kết với nhau bởi các phương trình phi tuyến. Viết $Z_i = Y_i - y_0$ cho các giá trị nấc $Y_i = y_0 + h \sum_j a_{ij} k_j$. Khi đó
$$ Z_i = h \sum_{j = 1}^{s} a_{ij} f(t_0 + c_j h, y_0 + Z_j) \qquad (i = 1, \dots, s) . $$ {#eq:stf-stage-system}
Phép lặp điểm bất động thất bại trên các bài toán cứng vì lý do của @sec:osm-implicit: nó chỉ hội tụ khi $h$ nhân với hằng số Lipschitz là nhỏ, và đó chính là giới hạn bước mà ta muốn tránh. Phương pháp Newton cho @eq:stf-stage-system cần ma trận Jacobi của toàn hệ, một ma trận cỡ $s n$ được dựng từ $s$ ma trận Jacobi $\partial f/\partial y$ tại các nấc. Phương pháp Newton đơn giản hóa thay tất cả chúng bằng một ma trận $J \approx \partial f/\partial y (t_0, y_0)$. Ma trận của phép lặp khi đó là $I - h A \otimes J$, với các khối $\delta_{ij} I - h a_{ij} J$. Nó không thay đổi trong bước, nên một phân tích LU với chi phí khoảng $\frac{2}{3} (s n)^{3}$ dùng được cho mọi lần lặp, và thậm chí có thể giữ $J$ qua nhiều bước. Chương trình dựng ma trận này và lặp đến khi các hiệu chỉnh ở mức làm tròn.

```go file=examples/C1/stiff/stiff.go region=radau-iia
J := jac(t, y)
M := make([][]float64, s*n) // I - h (A kron J)
for i := 0; i < s; i++ {
    for p := 0; p < n; p++ {
        M[i*n+p] = make([]float64, s*n)
        for j := 0; j < s; j++ {
            for q := 0; q < n; q++ {
                M[i*n+p][j*n+q] = -h * m.A[i][j] * J[p][q]
            }
        }
        M[i*n+p][i*n+p]++
    }
}
Z := make([]float64, s*n) // the stage increments Z_i = Y_i - y, from 0
evals := 0
for it := 0; it < 10; it++ {
    F := make([][]float64, s)
    for j := 0; j < s; j++ {
        Y := make([]float64, n)
        for p := range Y {
            Y[p] = y[p] + Z[j*n+p]
        }
        F[j] = f(t+m.C[j]*h, Y)
    }
    evals += s
    G := make([]float64, s*n) // minus the residual of Z = h (A kron I) F
    for i := 0; i < s; i++ {
        for p := 0; p < n; p++ {
            g := Z[i*n+p]
            for j := 0; j < s; j++ {
                g -= h * m.A[i][j] * F[j][p]
            }
            G[i*n+p] = -g
        }
    }
    d := solve(M, G)
    small := true
    for i := range Z {
        Z[i] += d[i]
        if math.Abs(d[i]) > 1e-12*(1+ode.Norm(y)) {
            small = false
        }
    }
    if small {
        z := make([]float64, n)
        for p := range z {
            z[p] = y[p] + Z[(s-1)*n+p] // the method is stiffly accurate: y_1 = Y_s
        }
        return z, evals, true
    }
}
```

Các chương trình dùng trong sản xuất còn đi xa hơn. Ma trận $A$ của Radau IIA ba nấc có một trị riêng thực và một cặp trị riêng phức. Một phép đổi cơ sở tách $I - h A \otimes J$ thành một hệ thực và một hệ phức cỡ $n$, rẻ hơn khoảng năm lần so với hệ đầy đủ cỡ $3 n$ [@hairer1996, Section IV.8]. Hàm `Radau` của ta điều khiển bước bằng cách chia đôi bước: nó so sánh một bước với hai nửa bước, và hiệu của chúng chia cho $2^{5} - 1$ ước lượng sai số. Cách này đơn giản và an toàn, nhưng nó tốn ba bước cho mỗi bước được chấp nhận. Trên bài toán Robertson với dung sai tương đối $10^{-6}$, nó lấy 23 bước của @fig:stf-robertson.

::: check chk:stf-implicit-rk
1. Tìm bảng của phương pháp collocation với $s = 1$ và nút $c_1 = \theta$.
2. Kiểm tra bằng @eq:stf-mnd rằng $c = (\frac{1}{3}, 1)$ cho $R$ của @eq:stf-radau2.
3. Một bước của Radau IIA ba nấc có bao nhiêu ẩn với bài toán Robertson, và ma trận Newton có cỡ bao nhiêu?
:::
