---
title: "Lược đồ Godunov"
source: content/N9-partial-differential-equations/10-conservation-laws/09-pcs-godunov.md
source_hash: "5c78fc4d"
translator: agent
reviewed_by: ""
---

Làm thế nào để tính một nghiệm có sóng xung kích với một thông lượng lồi tổng quát? Ta chia đường thẳng thành các ô $C_j = [jh, (j + 1)h]$ có độ dài $h$, và chia thời gian thành các bước $\tau$. Cho $U_j^k$ là một xấp xỉ của trung bình của $u(\cdot, k\tau)$ trên $C_j$. Ta bắt đầu với các trung bình chính xác của $g$. Phương trình cân bằng @eq:pcs-balance trên một ô cho biết trung bình thay đổi thế nào: theo thông lượng qua hai đầu mút. Vậy một lược đồ nên có dạng
$$ U_j^{k+1} = U_j^k - \frac\tau h \Big( F(U_j^k, U_{j+1}^k) - F(U_{j-1}^k, U_j^k) \Big) $$ {#eq:pcs-conservative}
với một hàm $F(a, b)$, là thông lượng qua điểm nằm giữa hai ô có giá trị $a$ và $b$, trong đó $F(a, a) = f(a)$. Một lược đồ như vậy được gọi là một [lược đồ bảo toàn]{.idx}. Những gì rời khỏi một ô sẽ đi vào ô kế tiếp.

Điều này cho tốc độ đúng của các sóng xung kích. Giả sử $U_j^k = u_-$ với mọi $j$ ở xa về bên trái và $U_j^k = u_+$ ở xa về bên phải. Ta cộng @eq:pcs-conservative trên một dãy dài các ô. Mọi thông lượng bên trong triệt tiêu nhau, và lượng $h\sum_j U_j$ tăng trong một bước đúng bằng $\tau(f(u_-) - f(u_+))$. Một mặt sóng sắc nét với tốc độ $s$ làm thay đổi lượng này một khoảng $\tau s(u_- - u_+)$. Vậy theo trung bình, mặt sóng tính được có tốc độ @eq:pcs-speed, với mọi $h$.

Một lược đồ xuất phát từ dạng $u_t + uu_x = 0$ sẽ thất bại. Với $u \ge 0$, ý tưởng ngược gió của @sec:pfo-upwind gợi ý
$$ U_j^{k+1} = U_j^k - \frac\tau h U_j^k \big( U_j^k - U_{j-1}^k \big) . $$ {#eq:pcs-wrong-scheme}
Lấy dữ kiện $1$ khi $x < 0$ và $0$ khi $x > 0$. Tại nơi $U_j^k = 0$, giá trị mới bằng $0$, và tại nơi mọi giá trị bằng $1$ thì không có gì thay đổi. Vậy bước nhảy không bao giờ dịch chuyển, với mọi $h$ và $\tau$. Với dữ kiện $1.2$ và $0.4$, mặt sóng có dịch chuyển, nhưng với $\tau = \frac h2$ nó có tốc độ $0.692$ chứ không phải $0.8$, và các ô nhỏ hơn cũng không giúp được gì. @fig:pcs-godunov minh họa điều này.

::: figure fig:pcs-godunov {fig=n9-pcs-godunov width=0.95}
Hai lược đồ cho phương trình Burgers tại thời điểm $t = 2$ với $h = \frac{1}{20}$ và $\tau = \frac h2$. Đường liền là sóng xung kích chính xác, các chấm đặc được tính bằng lược đồ Godunov và các chấm rỗng được tính bằng @eq:pcs-wrong-scheme. (a) Dữ kiện $1$ khi $x < 0$ và $0$ khi $x > 0$. (b) Dữ kiện $1.2$ và $0.4$.
:::

## Thông lượng từ bài toán Riemann

Ta nên lấy $F$ nào? Ý tưởng của Godunov là giải phương trình một cách chính xác trong một khoảng thời gian ngắn [@godunov1959]. Hàm bằng $U_j^k$ trên mỗi ô có một bài toán Riemann tại mỗi điểm nằm giữa hai ô. Nghiệm của nó chỉ phụ thuộc vào $\frac xt$, nên giá trị tại điểm đó không đổi theo thời gian, và thông lượng cũng vậy. **Lược đồ Godunov** là @eq:pcs-conservative với
$$ F(a, b) = f(w) , \qquad w = \text{giá trị tại } x = 0 \text{ của nghiệm với } u_- = a , \; u_+ = b . $$ {#eq:pcs-godunov-flux}
Cho $f$ lồi ngặt với $f'(u_*) = 0$, vậy $u_*$ là điểm cực tiểu. Với $a > b$, sóng xung kích dịch sang phải nếu $f(a) > f(b)$ và sang trái nếu $f(a) < f(b)$, nên $f(w)$ là số lớn hơn trong hai số $f(a)$ và $f(b)$. Với $a < b$, giá trị $w$ là $a$, $u_*$ hoặc $b$, tương ứng khi $u_* \le a$, $a \le u_* \le b$ hoặc $b \le u_*$. Trong mọi trường hợp,
$$ F(a, b) = \max\Big( f(\max(a, u_*)) , \; f(\min(b, u_*)) \Big) . $$ {#eq:pcs-godunov-formula}
Nếu $f' > 0$ khắp nơi thì $F(a, b) = f(a)$, và nếu $f' < 0$ khắp nơi thì $F(a, b) = f(b)$. Đây là các trường hợp $u_* = -\infty$ và $u_* = \infty$, và chứng minh dưới đây bao gồm cả chúng.

::: algorithm alg:pcs-godunov (Một bước của lược đồ Godunov)
1. đầu vào: các giá trị $U_j$, tỉ số $\frac\tau h$, và $f$ cùng với điểm cực tiểu $u_*$ của nó
2. với mỗi điểm nằm giữa hai ô, tính thông lượng $F(U_j, U_{j+1})$ theo @eq:pcs-godunov-formula
3. thay mỗi $U_j$ bằng $U_j - \frac\tau h (F(U_j, U_{j+1}) - F(U_{j-1}, U_j))$, với các giá trị cũ ở vế phải
:::

```go file=examples/N9/conservation/conservation.go region=step
func (c Convex) Flux(a, b float64) float64 {
    return math.Max(c.F(math.Max(a, c.Low)), c.F(math.Min(b, c.Low)))
}

func (c Convex) Step(u []float64, mu float64) []float64 {
    n := len(u)
    v := make([]float64, n)
    left := c.Flux(u[0], u[0])
    for j := range v {
        right := c.Flux(u[j], u[min(j+1, n-1)])
        v[j] = u[j] - mu*(right-left)
        left = right
    }
    return v
}
```

::: proposition prop:pcs-godunov (Các tính chất của lược đồ Godunov) {lean="none: needs the monotonicity of the Godunov flux with the CFL condition and a total variation bound, a long computation not done here"}
Cho $f$ lồi ngặt, cho $|U_j^0| \le B$ với mọi $j$, cho $M$ là số @eq:pcs-speed-bound, và cho $\frac\tau h M \le 1$.

1. Lược đồ là đơn điệu: nếu $V_j^0$ là một bộ dữ kiện thứ hai với $|V_j^0| \le B$ và $U_j^0 \le V_j^0$ với mọi $j$, thì $U_j^k \le V_j^k$ với mọi $j$ và $k$. Đặc biệt, mọi giá trị đều nằm giữa $\inf_j U_j^0$ và $\sup_j U_j^0$.
2. [Biến phân toàn phần]{.idx} $\sum_j |U_{j+1}^k - U_j^k|$ không tăng theo $k$.
:::

::: proof
Đặt $\mu = \frac\tau h$. Chỉ cần xét một bước.

Phần 1. Vì $f$ tăng trên $[u_*, \infty)$ và giảm trên $(-\infty, u_*]$, công thức @eq:pcs-godunov-formula cho thấy $F(a, b)$ không giảm theo $a$ và không tăng theo $b$. Vậy giá trị mới $b - \mu(F(b, c) - F(a, b))$ không giảm nếu $a$ hoặc $c$ tăng. Cho $b$ tăng từ $b_1$ lên $b_2$ ở một phía của $u_*$. Nếu $b_1 \ge u_*$ thì $F(a, b)$ không đổi, và $F(b, c)$ tăng nhiều nhất $M(b_2 - b_1)$. Nếu $b_2 \le u_*$ thì $F(b, c)$ không đổi, và $F(a, b)$ giảm nhiều nhất $M(b_2 - b_1)$. Trong cả hai trường hợp, giá trị mới không giảm, vì $\mu M \le 1$. Nếu $b$ đi qua $u_*$, ta dùng cả hai bước. Điều này chứng minh khẳng định thứ nhất. Các giá trị hằng không thay đổi trong một bước, và việc so sánh với các hằng số $\inf U_j^0$ và $\sup U_j^0$ cho khẳng định thứ hai.

Phần 2. Với $a \ne b$, đặt $p(a, b) = \frac{f(a) - F(a, b)}{b - a}$ và $q(a, b) = \frac{f(b) - F(a, b)}{b - a}$, và đặt $p = q = 0$ khi $a = b$. Vì $F(a, a) = f(a)$ và $F(b, b) = f(b)$, phần 1 cho $p, q \ge 0$. Ta có $p + q \le M$: nếu $F(a, b)$ là một trong hai số $f(a)$, $f(b)$ thì $p + q = \frac{|f(b) - f(a)|}{|b - a|}$. Nếu không thì $a < u_* < b$ và $F(a, b) = f(u_*)$, và khi đó $(b - a)(p + q) = (f(a) - f(u_*)) + (f(b) - f(u_*)) \le M(b - a)$.

Đặt $d_j = U_{j+1} - U_j$, $p_j = p(U_j, U_{j+1})$ và $q_j = q(U_j, U_{j+1})$. Ta chèn $f(U_j)$ vào giữa hai thông lượng, và giá trị mới là $U_j + \mu p_jd_j - \mu q_{j-1}d_{j-1}$. Các hiệu mới là
$$ d_j' = \big( 1 - \mu(p_j + q_j) \big) d_j + \mu p_{j+1}d_{j+1} + \mu q_{j-1}d_{j-1} . $$
Mọi hệ số đều $\ge 0$. Ta lấy giá trị tuyệt đối và cộng theo $j$. Trong tổng, $|d_j|$ có hệ số $1 - \mu(p_j + q_j) + \mu p_j + \mu q_j = 1$. Vậy $\sum |d_j'| \le \sum |d_j|$.
:::

Điều kiện $\frac\tau h M \le 1$ chính là điều kiện của Chương 2, với tốc độ lớn nhất $M$ thay cho $b$. Trong một bước, một sóng đi qua nhiều nhất một ô.

Lược đồ cũng làm co khoảng cách $h\sum_j |U_j - V_j|$, giống như các nghiệm trong @thm:pcs-kruzkov (@exr:pcs-l1-scheme). Với dữ kiện $1$ trên $[0, 1]$ tại thời điểm $t = 4$, chương trình đặt sóng xung kích cách $2\sqrt2$ không quá hai ô. Sai số theo trung bình giảm chậm hơn $h$ một chút (@exr:pcs-order). Các chứng minh hội tụ cho những lược đồ như vậy có trong [@leveque2002].

Godunov xây dựng lược đồ của mình cho các phương trình của chất khí, một hệ các luật bảo toàn cho mật độ, động lượng và năng lượng. Ở đó cũng có sóng xung kích và quạt, nhưng không có phép so sánh nghiệm, và lý thuyết khác hẳn. Đó là chủ đề của N22.

::: check chk:pcs-godunov
1. Tính một bước của lược đồ Godunov cho phương trình Burgers với $\frac\tau h = \frac12$ và các giá trị $\dots, 1, 1, 0, 0, \dots$
2. Với $f(u) = \frac12 u^2$, $F(-1, 1)$ bằng bao nhiêu? Còn $F(1, -1)$?
3. Phần nào của @prop:pcs-godunov loại trừ các dao động mà @fig:pfo-upwind cho thấy ở lược đồ trung tâm?
:::
