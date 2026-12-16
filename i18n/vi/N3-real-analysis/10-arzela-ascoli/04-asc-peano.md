---
title: Định lý tồn tại Peano
source: content/N3-real-analysis/10-arzela-ascoli/04-asc-peano.md
source_hash: "690f194a"
translator: agent
reviewed_by: ""
---

Định lý Picard-Lindelöf (@thm:cmap-picard-local) giải $y' = f(t, y)$ khi $f$ thỏa một điều kiện Lipschitz theo $y$. Thiếu điều kiện đó, nghiệm vẫn tồn tại khi $f$ liên tục. Tính duy nhất có thể không còn, nên không ánh xạ co nào tìm được nghiệm. Thay vào đó, chứng minh lấy các đa giác Euler với bước ngày càng nhỏ, và dùng định lý Arzelà-Ascoli để trích ra một dãy con hội tụ.

Ta làm việc với một phương trình thực. Cho $\alpha, r > 0$, và cho $f$ liên tục trên hình chữ nhật
$$ R = [a, a + \alpha] \times [y_0 - r, y_0 + r] . $$ {#eq:asc-rectangle}
Cho $M > 0$ là một số với $|f| \le M$ trên $R$, và đặt $h = \min(\alpha, r/M)$ và $J = [a, a + h]$, như trong @thm:cmap-picard-local.

## Các đa giác Euler

Với $m \ge 1$, đặt $\tau = h/m$ và $t_i = a + i\tau$ với $i = 0, \dots, m$. Đa giác Euler $\varphi_m$ của @def:euler-method có các giá trị
$$ y_{i+1} = y_i + \tau f(t_i, y_i) \qquad (i = 0, \dots, m - 1) $$ {#eq:asc-euler-step}
tại các nút $t_i$, và nó tuyến tính giữa các nút.

::: lemma lem:asc-euler-polygons (Các đa giác Euler nằm trong hình chữ nhật)
Mỗi đa giác $\varphi_m$ xác định trên $J$, thỏa $|\varphi_m(t) - y_0| \le M(t - a) \le r$, và có độ dốc nhiều nhất là $M$:
$$ |\varphi_m(t) - \varphi_m(t')| \le M |t - t'| \qquad (t, t' \in J) . $$ {#eq:asc-euler-lipschitz}
Đặt $g_m(s) = f(t_i, y_i)$ với $t_i \le s < t_{i+1}$, và $g_m(t_m) = f(t_{m-1}, y_{m-1})$. Khi đó
$$ \varphi_m(t) = y_0 + \int_a^t g_m(s) \, ds \qquad (t \in J) . $$ {#eq:asc-euler-integral}
:::

::: proof
Ta chứng minh bằng quy nạp theo $i$ rằng $|y_i - y_0| \le M(t_i - a)$. Điều này đúng với $i = 0$. Nếu nó đúng với $i < m$, thì $|y_i - y_0| \le Mh \le r$, nên $(t_i, y_i) \in R$ và $|f(t_i, y_i)| \le M$. Khi đó @eq:asc-euler-step cho $|y_{i+1} - y_0| \le M(t_i - a) + M\tau = M(t_{i+1} - a)$. Vậy mỗi đoạn có độ dốc $f(t_i, y_i)$ với giá trị tuyệt đối nhiều nhất là $M$, điều này cho @eq:asc-euler-lipschitz và cận $|\varphi_m(t) - y_0| \le M(t - a)$. Hàm $g_m$ là độ dốc của $\varphi_m$ trên mỗi đoạn, điều này cho @eq:asc-euler-integral.
:::

@fig:asc-euler-polygons cho thấy bốn đa giác Euler của một phương trình. Chúng tiến gần tới nghiệm khi bước co lại, và tất cả đều có độ dốc nhiều nhất là $\tfrac54$.

::: figure fig:asc-euler-polygons {fig=n3-asc-euler-polygons width=0.62}
Các đa giác Euler của $y' = t - y^2$, $y(0) = 1$ trên $[0, 3]$ với $m = 2, 4, 8$ và $16$ bước, và nghiệm màu đen. Các đa giác kết thúc tại $1.375$, $1.559$, $1.639$ và $1.636$, còn nghiệm kết thúc tại $1.633$. Tất cả đều có độ dốc nhiều nhất là $\tfrac54$, nên chúng tạo thành một họ đồng liên tục.
:::

## Định lý

::: theorem thm:asc-peano (Định lý tồn tại Peano)
Cho $f$ liên tục trên hình chữ nhật $R$ của @eq:asc-rectangle, với $|f| \le M$ trên $R$. Khi đó bài toán $y' = f(t, y)$, $y(a) = y_0$ có một nghiệm $y \colon J \to [y_0 - r, y_0 + r]$ trên $J = [a, a + h]$, trong đó $h = \min(\alpha, r/M)$. Một dãy con của các đa giác Euler $\varphi_m$ hội tụ đều trên $J$ tới một nghiệm như thế.
:::

::: proof
Theo @lem:asc-euler-polygons, các đa giác thỏa $|\varphi_m| \le |y_0| + r$ và có độ dốc nhiều nhất là $M$. Vậy chúng tạo thành một tập bị chặn và đồng liên tục của $C(J)$ (@prop:asc-lipschitz-family). Theo @thm:asc-arzela-ascoli, có một dãy con $\varphi_{m_k}$ hội tụ đều trên $J$ tới một hàm $\varphi \in C(J)$. Các giá trị của nó nằm trong $[y_0 - r, y_0 + r]$, vì các giá trị của mỗi $\varphi_m$ đều như vậy.

Ta chứng minh rằng $g_{m_k}(s) \to f(s, \varphi(s))$ đều trên $J$. Hàm $f$ liên tục đều trên tập compact $R$ (@thm:mcont-heine-cantor). Cho $\varepsilon > 0$, và lấy $\eta > 0$ sao cho $|f(s, y) - f(s', y')| < \varepsilon$ mỗi khi $|s - s'| < \eta$ và $|y - y'| < \eta$. Cho $s \in J$, và cho $t_i$ là nút của $\varphi_m$ với $g_m(s) = f(t_i, y_i)$. Khi đó $|s - t_i| \le h/m$, và theo @eq:asc-euler-lipschitz
$$ |y_i - \varphi(s)| \le |\varphi_m(t_i) - \varphi_m(s)| + |\varphi_m(s) - \varphi(s)| \le \frac{Mh}{m} + \lVert \varphi_m - \varphi \rVert_\infty . $$
Với $m = m_k$ và $k$ lớn, cả hai cận đều nhỏ hơn $\eta$, đồng thời cho mọi $s$. Khi đó $|g_{m_k}(s) - f(s, \varphi(s))| < \varepsilon$ với mọi $s \in J$.

Cố định $t \in J$ và cho $k \to \infty$ trong @eq:asc-euler-integral với $m = m_k$. Vế trái dần tới $\varphi(t)$. Ở vế phải, các tích phân sai khác với $\int_a^t f(s, \varphi(s)) \, ds$ nhiều nhất là $h \sup_{s \in J} |g_{m_k}(s) - f(s, \varphi(s))|$, lượng này dần tới $0$. Vậy
$$ \varphi(t) = y_0 + \int_a^t f(s, \varphi(s)) \, ds \qquad (t \in J) . $$
Hàm dưới dấu tích phân liên tục, nên $\varphi$ là nghiệm của bài toán theo @lem:ode-integral-equation.
:::

Chứng minh không cho công thức nào và không cho tốc độ nào cho dãy con. Khi nghiệm là duy nhất, không cần đến dãy con.

::: corollary cor:asc-euler-convergence (Phương pháp Euler hội tụ)
Nếu bài toán của @thm:asc-peano có đúng một nghiệm $y$ trên $J$ với giá trị trong $[y_0 - r, y_0 + r]$, thì cả dãy $\varphi_m$ hội tụ đều tới $y$ trên $J$.
:::

::: proof
Giả sử ngược lại. Khi đó có một $\varepsilon > 0$ và các chỉ số $m_1 < m_2 < \cdots$ với $\lVert \varphi_{m_k} - y \rVert_\infty \ge \varepsilon$ với mọi $k$. Chứng minh của @thm:asc-peano, áp dụng cho các đa giác $\varphi_{m_k}$, cho một dãy con nữa hội tụ đều tới một nghiệm với giá trị trong $[y_0 - r, y_0 + r]$. Nghiệm này là $y$, mâu thuẫn với cách chọn các $m_k$.
:::

Khác với @prop:euler-method-error, hệ quả này không cần điều kiện Lipschitz. Nhưng nó cũng không cho tốc độ nào.

## Nhiều nghiệm

::: example ex:asc-sqrt-solutions (Phương trình y' = sqrt |y|)
Hàm $f(t, y) = \sqrt{|y|}$ liên tục trên $\mathbb{R}^2$, nên @thm:asc-peano áp dụng được cho mỗi giá trị ban đầu. Nó không thỏa điều kiện Lipschitz nào gần $y = 0$, vì $\sqrt{y}/y = 1/\sqrt{y}$ không bị chặn. Với $c_1 \le 0 \le c_2$, hàm
$$ y(t) = \begin{cases} -\tfrac14 (t - c_1)^2 , & t \le c_1 , \\ 0 , & c_1 \le t \le c_2 , \\ \tfrac14 (t - c_2)^2 , & t \ge c_2 \end{cases} $$ {#eq:asc-sqrt-solutions}
là nghiệm của $y' = \sqrt{|y|}$ với $y(0) = 0$. Trên $t \ge c_2$ ta có $y' = \tfrac12 (t - c_2) = \sqrt{y}$. Trên $t \le c_1$ ta có $y' = -\tfrac12 (t - c_1) = \sqrt{-y}$. Tại các chỗ nối, cả hai mảnh đều có giá trị $0$ và đạo hàm $0$. Vậy bài toán có vô số nghiệm, như trong @ex:ode-non-unique. @exr:asc-sqrt-solutions chứng minh rằng không có nghiệm nào khác.
:::

@fig:asc-peano-solutions cho thấy các nghiệm này, và các đa giác Euler xuất phát từ các giá trị ban đầu gần $0$. Từ $y(0) = 0$, mọi đa giác Euler đều bằng $0$, nên các đa giác hội tụ tới nghiệm $y = 0$. Từ $y(0) = 10^{-k}$, nghiệm là duy nhất, và các đa giác đi lên sau một khoảng trễ.

::: figure fig:asc-peano-solutions {fig=n3-asc-peano-solutions width=1}
Bài toán $y' = \sqrt{|y|}$, $y(0) = 0$. (a) Các nghiệm của @eq:asc-sqrt-solutions với $c_1 \in \{ 0, -1, -2 \}$ và $c_2 \in \{ 0, 1, 2 \}$, nghiệm ứng với $c_1 = -1$ và $c_2 = 2$ được tô màu. (b) Các đa giác Euler với bước $\tfrac1{16}$ từ $y(0) = 10^{-k}$ với $k = 2, 4, 8, 16$, và từ $y(0) = 0$, với $t^2/4$ vẽ nét đứt. Từ $0$, đa giác nằm yên trên trục. Từ $10^{-k}$, nó đi lên sau vài bước.
:::

## Một chương trình

Chứng minh gợi ý một chương trình. Chương trình chia đôi bước hết lần này tới lần khác, kiểm tra các cận của @lem:asc-euler-polygons, và báo cáo khoảng cách giữa hai đa giác liên tiếp.

::: algorithm alg:asc-euler-polygon (Các đa giác Euler với bước chia đôi)
1. cho $f$, khoảng $[a, b]$ với $b - a \le r/M$, giá trị $y_0$, các cận $r$ và $M$, số bước ban đầu $m_0$ và số mức
2. với $l = 0, 1, 2, \dots$ cho tới số mức
3. | đặt $m = 2^l m_0$ và tính đa giác Euler $\varphi_m$ theo @eq:asc-euler-step với $\tau = (b - a)/m$
4. | nếu có một giá trị $y_i$ với $|y_i - y_0| > r$, hoặc có một độ dốc vượt quá $M$, dừng lại và báo lỗi
5. | nếu $l > 0$, tính $\lVert \varphi_m - \varphi_{m/2} \rVert_\infty$ như hiệu lớn nhất tại các nút của hai đa giác
6. trả về các giá trị cuối, các độ dốc lớn nhất và các khoảng cách
:::

Hiệu của hai đa giác tuyến tính giữa các nút của cả hai, nên bước 5 chỉ cần các nút. Bước Euler là vòng lặp của @eq:asc-euler-step, trong đó chương trình gọi bước $\tau$ bằng tên `h`.

```go file=examples/N3/peano/peano.go region=step
for i := 0; i < m; i++ {
    p.T[i+1] = a + float64(i+1)*h
    p.Y[i+1] = p.Y[i] + h*f(p.T[i], p.Y[i])
}
```

Mỗi mức kiểm tra hộp và các độ dốc, và đo khoảng cách tới đa giác của mức trước.

```go file=examples/N3/peano/peano.go region=refine
p := Euler(f, a, b, y0, m)
for _, y := range p.Y {
    if math.Abs(y-y0) > r {
        return rep, ErrBox
    }
}
slope := p.MaxSlope()
if slope > bound {
    return rep, ErrSlope
}
gap := 0.0
if l > 0 {
    gap = Dist(p, prev)
}
```

Với $y' = \sqrt{|y|}$ trên $[0, 2]$ từ $y(0) = 10^{-4}$, đa giác với $10$ bước kết thúc tại $0.649$, với $160$ bước tại $0.991$, và với $20480$ bước tại $1.0199$. Nghiệm $(\tfrac{t}{2} + 10^{-2})^2$ kết thúc tại $1.0201$. Sự hội tụ chậm, vì độ dốc $\sqrt{|y|}$ thay đổi nhanh gần $y = 0$. @exr:asc-euler-compute yêu cầu chạy thêm những lần như thế.

::: pitfall
@thm:asc-peano không đúng với các phương trình trong một số không gian Banach vô hạn chiều. Trong $c_0$, đặt $f(x)_n = \sqrt{|x_n|} + \frac{1}{n + 1}$. Vì $|\sqrt{|u|} - \sqrt{|v|}| \le \sqrt{|u - v|}$, ánh xạ $c_0 \to c_0$ này liên tục. Giả sử $x \colon [0, h] \to c_0$ là nghiệm của $x' = f(x)$, $x(0) = 0$. Mỗi tọa độ thỏa $x_n' = \sqrt{|x_n|} + \frac{1}{n + 1} > 0$, nên $x_n(t) > 0$ với $t > 0$. Ở đó $(2\sqrt{x_n})' = x_n'/\sqrt{x_n} \ge 1$, điều này cho $x_n(t) \ge t^2/4$ với mỗi $n$. Điều này mâu thuẫn với $x(t) \in c_0$. Chứng minh của @thm:asc-peano đổ vỡ vì một tập bị chặn của $c_0$ không nhất thiết compact tương đối.
:::

::: check chk:asc-peano
1. Với $y' = 1 + y^2$, $y(0) = 0$ trên hình chữ nhật với $\alpha = r = 1$, hãy tìm $M$ và $h$.
2. Tính đa giác Euler của $y' = \sqrt{|y|}$, $y(0) = 1$ trên $[0, 2]$ với $m = 2$ bước.
3. Vì sao các đa giác Euler xuất phát từ $y(0) = 0$ không tìm được nghiệm $t^2/4$ của $y' = \sqrt{|y|}$?
:::
