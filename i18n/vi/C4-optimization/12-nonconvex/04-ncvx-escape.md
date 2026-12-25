---
title: "Thoát khỏi điểm yên ngựa"
source: content/C4-optimization/12-nonconvex/04-ncvx-escape.md
source_hash: "cf16ba5d"
translator: agent
reviewed_by: ""
---

Trên @eq:ncvx-saddle, phương pháp hạ gradient từ một điểm xuất phát ngẫu nhiên đã đến được một điểm cực tiểu. Mục này phát biểu định lý tổng quát, đưa ra một phương pháp thoát khỏi điểm yên ngựa trong một số bước bị chặn, và chỉ ra rằng điểm yên ngựa hút phương pháp Newton.

## Điểm xuất phát ngẫu nhiên tránh được yên ngựa ngặt

J. D. Lee, M. Simchowitz, M. I. Jordan và B. Recht đã chứng minh điều này năm 2016 [@lee2016].

::: theorem thm:ncvx-saddle-measure-zero (Phương pháp hạ gradient tránh được yên ngựa ngặt) {lean="none: Mathlib không có định lý đa tạp ổn định"}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^2$ với gradient L-Lipschitz, và cho $0 < t < 1/L$. Cho $x^*$ là một điểm yên ngựa ngặt của $f$. Tập các điểm xuất phát $x_0$ mà từ đó phương pháp hạ gradient với bước $t$ hội tụ về $x^*$ có độ đo Lebesgue không. Nếu các điểm tới hạn của $f$ là cô lập, thì với một điểm xuất phát được chọn ngẫu nhiên theo một mật độ xác suất, các điểm lặp hội tụ về một điểm yên ngựa ngặt với xác suất $0$.
:::

Kế hoạch chứng minh gồm ba bước, với ánh xạ $g(x) = x - t \nabla f(x)$ của một bước.

1. Ánh xạ $g$ là một vi phôi từ $\mathbb{R}^n$ lên ảnh của nó. Nó là đơn ánh: nếu $g(x) = g(y)$, thì $\lVert x - y \rVert = t \lVert \nabla f(x) - \nabla f(y) \rVert \le tL \lVert x - y \rVert$, và $tL < 1$ buộc $x = y$. Đạo hàm $I - t \nabla^2 f(x)$ của nó có các trị riêng $1 - t \lambda_i \ge 1 - tL > 0$, nên nó khả nghịch. Do đó $g^{-1}$ thuộc lớp $C^1$ trên ảnh, và nghịch ảnh qua $g$ của một tập có [[measure-zero|độ đo không]] cũng có độ đo không.
2. Đạo hàm $Dg(x^*) = I - t \nabla^2 f(x^*)$ có trị riêng $1 - t \lambda_{\min} > 1$. Định lý đa tạp tâm-ổn định cho ánh xạ cho một quả cầu $B$ quanh $x^*$ và một đĩa nhúng $W$ có số chiều nhỏ hơn $n$ chứa mọi điểm có quỹ đạo thuận nằm lại trong $B$. Khi không có trị riêng nào của $Dg(x^*)$ bằng $1$, điểm $x^*$ là một điểm bất động hyperbolic của $g$. Khi đó N10 chứng minh rằng tập ổn định địa phương của nó là đồ thị của một ánh xạ trên không gian con ổn định (@thm:stm-unstable-manifold).
3. Nếu $x_k \to x^*$, thì $x_k \in B$ với mọi $k \ge K$, nên $x_K = g^K(x_0) \in W$. Tập các $x_0$ như vậy nằm trong hợp đếm được $\bigcup_{K \ge 0} g^{-K}(W)$ của các tập có độ đo không. Các điểm tới hạn cô lập là đếm được, và một hợp đếm được của các tập có độ đo không cũng có độ đo không.

Định lý không nói rằng các điểm lặp hội tụ, cũng không nói chúng mất bao lâu. Năm 2017, S. S. Du, C. Jin, J. D. Lee, M. I. Jordan, A. Singh và B. Póczos đã xây dựng một hàm trơn trên $\mathbb{R}^d$ với $d$ điểm yên ngựa nối thành một chuỗi. Trên hàm này, phương pháp hạ gradient từ một điểm xuất phát ngẫu nhiên trong một quả cầu mất thời gian hàm mũ theo $d$ để vượt qua chúng, còn hạ gradient có nhiễu loạn mất thời gian đa thức theo $d$ [@du2017]. Đường đi rời mỗi điểm yên ngựa ở gần đa tạp ổn định của điểm kế tiếp.

## Hạ gradient có nhiễu loạn

Một cú hích ngẫu nhiên nhỏ tại một điểm ε-dừng đẩy điểm lặp ra khỏi đa tạp ổn định một khoảng không quá nhỏ, và việc thoát ra khi đó mất một thời gian bị chặn. Nếu $f$ không giảm sau cú hích, thì điểm đó đã ở gần một điểm dừng bậc hai.

::: algorithm alg:ncvx-perturbed (Hạ gradient có nhiễu loạn) {lean="none: thủ tục rút các nhiễu ngẫu nhiên, nên kết quả của nó là ngẫu nhiên và không có giá trị chính xác để chứng minh"}
Đầu vào: $f$ và gradient của nó, một điểm xuất phát $x_0$, một bước $t$, một dung sai $\varepsilon$, một bán kính $r$, một mức giảm $f_{\mathrm{drop}}$ và một thời gian chờ $T$.
1. đặt $x = x_0$, và ghi nhận rằng chưa có nhiễu loạn nào
2. với $k = 0, 1, 2, \dots$:
3. | nếu đã qua $T$ bước kể từ nhiễu loạn gần nhất, tại điểm $\tilde x$, và $f(x) > f(\tilde x) - f_{\mathrm{drop}}$, trả về $\tilde x$
4. | nếu $\lVert \nabla f(x) \rVert \le \varepsilon$ và đã qua hơn $T$ bước kể từ nhiễu loạn gần nhất:
5. | | đặt $\tilde x = x$, rút $u$ đều từ quả cầu đơn vị, và đặt $x = \tilde x + r u$
6. | ngược lại đặt $x = x - t \nabla f(x)$
:::

Hàm `Run` của kiểu `PGD` thực hiện một lượt của các dòng 3 đến 6. Nó rút $u$ bằng phương pháp loại bỏ từ khối lập phương $[-1, 1]^n$:

```go file=examples/C4/nonconvex/nonconvex.go region=perturbed
if k-last == p.Wait && f(x) > fbase-p.Drop {
    return base, k, kicks // the perturbation did not help: base is nearly second-order stationary
}
g := grad(x)
if Norm(g) <= p.Eps && k-last > p.Wait {
    base, fbase, last = append([]float64(nil), x...), f(x), k
    kicks++
    u := make([]float64, n)
    for { // a uniform point of the unit ball, by rejection from the cube
        for i := range u {
            u[i] = r.Uniform()
        }
        if Norm(u) <= 1 {
            break
        }
    }
    for i := range x {
        x[i] += p.Radius * u[i]
    }
    continue
}
for i := range x {
    x[i] -= p.Step * g[i]
}
```

Trên @eq:ncvx-saddle, lấy $t = \frac18$, $\varepsilon = 10^{-3}$, $r = 10^{-2}$, $f_{\mathrm{drop}} = 10^{-4}$ và $T = 200$, với hạt giống $3$ (`TestPerturbed`). Từ $(0, 0)$, phương pháp hạ gradient thông thường đứng yên tại điểm yên ngựa, và từ $(1, 0)$ trên đa tạp ổn định nó đi đến điểm yên ngựa. Hạ gradient có nhiễu loạn hích tại điểm yên ngựa, rời khỏi nó, và đến được điểm cực tiểu. Tại đó nó hích lần thứ hai, $f$ không giảm được $f_{\mathrm{drop}}$ trong vòng $200$ bước, và phương pháp trả về $(0, 1.00000)$, sau lần lượt $401$ và $453$ bước, mỗi lần chạy với $2$ nhiễu loạn.

Phân tích của C. Jin, R. Ge, P. Netrapalli, S. M. Kakade và M. I. Jordan đặt các tham số là hàm của $L$, $\rho$, $\varepsilon$, số chiều $n$ và một xác suất thất bại $\delta$ [@jin2017]. Cú hích rơi vào một lớp mỏng quanh đa tạp ổn định với xác suất nhỏ, và từ ngoài lớp mỏng đó, độ cong âm làm $f$ giảm $f_{\mathrm{drop}}$ trong vòng $T$ bước. Vì tổng cộng $f$ chỉ có thể giảm nhiều nhất $f(x_0) - f_{\inf}$, nên có ít cú hích.

::: theorem thm:ncvx-perturbed (Hạ gradient có nhiễu loạn) {lean="none: khẳng định nói về một phương pháp ngẫu nhiên, và Mathlib không có kết quả về các lần chạy của nó"}
Cho $f$ L-trơn và bị chặn dưới, với ma trận Hesse $\rho$-Lipschitz. Với mỗi $\varepsilon \le L^2/\rho$ và $\delta \in (0, 1)$, có những cách chọn ngưỡng của dòng 4, của $r$, $f_{\mathrm{drop}}$ và $T$, với các hằng số như trong [@jin2017], có tính chất sau. Với bước $t = 1/L$, @alg:ncvx-perturbed trả về một điểm ε-dừng bậc hai với xác suất ít nhất $1 - \delta$, sau
$$ O \Big( \frac{L \big( f(x_0) - f_{\inf} \big)}{\varepsilon^2} \log^4 \Big( \frac{n L \big( f(x_0) - f_{\inf} \big)}{\varepsilon^2 \delta} \Big) \Big) $$ {#eq:ncvx-perturbed}
bước.
:::

Sai khác một thừa số lôgarit, đây là số bước của @thm:ncvx-gd-stationary, vốn chỉ hứa hẹn một gradient nhỏ, và số chiều chỉ xuất hiện qua thừa số lôgarit.

## Phương pháp Newton đi đến điểm yên ngựa

Phương pháp Newton giải $\nabla f(x) = 0$, và một điểm yên ngựa nghiệm đúng phương trình này cũng như một điểm cực tiểu.

::: proposition prop:ncvx-newton-saddle (Phương pháp Newton hội tụ về điểm yên ngựa) {lean="none: chứng minh cần một phân tích dài về các bước lặp Newton cho hàm này"}
Trên @eq:ncvx-saddle, phương pháp Newton $x^+ = x - \nabla^2 f(x)^{-1} \nabla f(x)$ (@def:qnwt-newton-step) hội tụ về điểm yên ngựa $(0, 0)$ từ mọi điểm xuất phát có $\lvert y_0 \rvert < 1/\sqrt5$.
:::

::: proof
Với ma trận Hesse $\operatorname{diag}(1, 3y^2 - 1)$, bước này cho $x^+ = 0$ và
$$ y^+ = y - \frac{y^3 - y}{3y^2 - 1} = \frac{2y^3}{3y^2 - 1} . $$
Với $\lvert y \rvert < 1/\sqrt5$ ta có $1 - 3y^2 > \frac25$, nên $\lvert y^+ \rvert < 5 \lvert y \rvert^3 < \lvert y \rvert$. Vậy $\lvert y_k \rvert$ giảm và nằm dưới $1/\sqrt5$, và $\lvert y_{k+1} \rvert < 5 \lvert y_k \rvert^3$ đưa nó về $0$.
:::

Miền hút của điểm yên ngựa là một dải có diện tích dương, và gần điểm yên ngựa sự hội tụ là bậc ba. Hướng Newton chỉ lên dốc theo $y$, vì ma trận Hesse không xác định.

Đây là lý do cho các cải biên của @sec:qnwt-modified. Với cách cải biên trị riêng, ma trận Hesse trở thành $\operatorname{diag}(1, \lvert 3y^2 - 1 \rvert)$, và với $\lvert y \rvert < 1/\sqrt3$ bước mới là $y^+ = y + (y - y^3)/(1 - 3y^2)$, bước này đi ra xa $0$ và làm một $\lvert y \rvert$ nhỏ tăng khoảng gấp đôi. Một phương pháp vùng tin cậy (@def:qnwt-trust-region) dùng một hướng có độ cong âm khi mô hình có hướng như vậy, và do đó nó thoát ra được ngay cả từ đa tạp ổn định.

::: check chk:ncvx-escape
Với @eq:ncvx-saddle và $t = \frac18$, tìm $Dg$ tại điểm yên ngựa và tại điểm cực tiểu $(0, 1)$, cùng các trị riêng của mỗi ma trận. Sau đó chạy hai bước của phương pháp Newton từ $(1, 0.1)$, và so sánh với hai bước của phương pháp Newton cải biên trong phần lý thuyết từ cùng điểm đó.
:::
