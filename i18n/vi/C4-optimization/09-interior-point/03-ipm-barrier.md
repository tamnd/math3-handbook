---
title: "Hàm chắn và đường trung tâm"
source: content/C4-optimization/09-interior-point/03-ipm-barrier.md
source_hash: "a6d67711"
translator: agent
reviewed_by: ""
---

Một hàm phạt để các điểm lặp rời khỏi tập chấp nhận được rồi kéo chúng trở lại. Một hàm chắn giữ chúng ở bên trong: nó thêm một số hạng hữu hạn bên trong tập và tăng không bị chặn tại biên của tập. Xét bài toán @eq:kkt-problem chỉ với các ràng buộc bất đẳng thức,
$$ \text{minimize } f(x) \quad \text{subject to} \quad g_i(x) \le 0 \ (i = 1, \dots, m) , $$ {#eq:ipm-problem}
với $f$ và $g_i$ lồi và khả vi hai lần. Giả sử điều kiện Slater (@def:kkt-slater) đúng: tập $D^\circ = \{ x : g_i(x) < 0 \text{ for all } i \}$ khác rỗng. Có thể thêm các ràng buộc đẳng thức $Ax = b$, và chúng vẫn là ràng buộc của mỗi bài toán con.

::: definition def:ipm-log-barrier (Hàm chắn lôgarit)
**Hàm chắn lôgarit** của các ràng buộc của @eq:ipm-problem là
$$ \varphi(x) = - \sum_{i=1}^m \log \big( -g_i(x) \big) \quad \text{for } x \in D^\circ , $$
và $\varphi(x) = +\infty$ với các $x$ khác. Với một đa diện $Ax \le b$, trong đó $a_i^{\mathsf T}$ là các hàng của $A$, nó là $\varphi(x) = -\sum_i \log (b_i - a_i^{\mathsf T} x)$.
:::

::: lean def:ipm-log-barrier
:::

Số $s_i = b_i - a_i^{\mathsf T} x$ là biến bù của ràng buộc $i$. Khi $x$ dịch chuyển tới một điểm của biên, một biến bù nào đó tiến tới $0$, và $\varphi(x) \to +\infty$.

::: proposition prop:ipm-barrier-convex (Hàm chắn là hàm lồi) {lean="none: các công thức ma trận Hesse và phép thử tính lồi chặt cần đạo hàm cấp hai nhiều biến, mà Mathlib không cho ở dạng ma trận"}
1. Nếu mỗi $g_i$ lồi thì $\varphi$ lồi trên $D^\circ$, với
$$ \nabla \varphi = \sum_{i=1}^m \frac{\nabla g_i}{-g_i} , \qquad \nabla^2 \varphi = \sum_{i=1}^m \frac{\nabla g_i \nabla g_i^{\mathsf T}}{g_i^2} + \sum_{i=1}^m \frac{\nabla^2 g_i}{-g_i} . $$
2. Với một đa diện, $\nabla^2 \varphi(x) = A^{\mathsf T} S^{-2} A$ với $S = \operatorname{diag}(s_1, \dots, s_m)$, và $\varphi$ lồi ngặt khi và chỉ khi $A$ có hạng $n$.
:::

::: proof
1. Hàm $u \mapsto -\log(-u)$ lồi và tăng trên $(-\infty, 0)$, nên mỗi số hạng lồi theo các quy tắc hợp thành (@prop:cvxf-composition). Các công thức suy ra từ quy tắc dây chuyền. 2. Ở đây $\nabla g_i = a_i$ và $\nabla^2 g_i = 0$, nên $v^{\mathsf T} \nabla^2 \varphi(x) v = \sum_i (a_i^{\mathsf T} v)^2 / s_i^2$. Đại lượng này bằng không khi và chỉ khi $Av = 0$.
:::

Với khoảng $[0, 1]$, viết dưới dạng $-x \le 0$ và $x - 1 \le 0$, hàm chắn là $\varphi(x) = -\log x - \log(1 - x)$. Điểm cực tiểu $\frac12$ của nó là điểm xa cả hai đầu mút nhất theo nghĩa của lôgarit.

## Đường trung tâm

Phương pháp hàm chắn thay @eq:ipm-problem bằng bài toán cực tiểu hóa $t f + \varphi$, với một tham số $t > 0$. Một $t$ nhỏ nhấn mạnh hàm chắn, còn một $t$ lớn nhấn mạnh hàm mục tiêu.

::: definition def:ipm-central-path (Đường trung tâm)
Với $t > 0$, cho $x^*(t)$ là điểm cực tiểu của $t f + \varphi$, khi nó tồn tại và duy nhất. Đường cong $t \mapsto x^*(t)$ là **đường trung tâm** của @eq:ipm-problem. Điểm cực tiểu của $\varphi$, khi nó tồn tại, là tâm giải tích của $D^\circ$.
:::

::: lean def:ipm-central-path
:::

Với bài toán "cực tiểu hóa $x$ trên $[0, 1]$", điều kiện $t - 1/x + 1/(1 - x) = 0$ là phương trình $t x^2 - (t + 2) x + 1 = 0$, có nghiệm trong $(0, 1)$ là
$$ x^*(t) = \frac{t + 2 - \sqrt{t^2 + 4}}{2t} . $$
Vậy $x^*(1) = (3 - \sqrt5)/2 \approx 0.382$, $x^*(4) \approx 0.191$ và $x^*(16) \approx 0.0586$, và $x^*(t) \approx 1/t$ với $t$ lớn (`TestBarrierInterval`). @fig:ipm-barrier cho thấy các hàm $t x + \varphi(x)$.

::: figure fig:ipm-barrier {fig=c4-ipm-barrier width=0.8}
Hàm chắn $\varphi(x) = -\log x - \log(1 - x)$ của $[0, 1]$, màu xám, và các hàm $t x + \varphi(x)$ với $t = 1$, $4$ và $16$. Các điểm đánh dấu các điểm cực tiểu $x^*(t) \approx 0.382$, $0.191$ và $0.0586$ của chúng, các điểm này dịch chuyển về nghiệm $0$ khi $t$ tăng.
:::

::: proposition prop:ipm-central-path-exists (Đường trung tâm của một đa diện bị chặn) {lean="none: sự tồn tại của điểm cực tiểu cần một lập luận dài về sự tăng của hàm chắn gần biên"}
Cho $P = \{ x : Ax \le b \}$ bị chặn, với một điểm tại đó $Ax < b$. Khi đó với mọi $c \in \mathbb{R}^n$ và $t > 0$, hàm $t \langle c, x \rangle + \varphi(x)$ có đúng một điểm cực tiểu. Vậy đường trung tâm của bài toán "cực tiểu hóa $\langle c, x \rangle$ trên $P$" tồn tại, và tâm giải tích cũng vậy.
:::

::: proof
Nếu $Ad = 0$ với $d \ne 0$ thì $P$ chứa đường thẳng đi qua một điểm của $P$ theo hướng $d$, và $P$ không bị chặn. Vậy $A$ có hạng $n$, và $F = t \langle c, \cdot \rangle + \varphi$ lồi ngặt theo @prop:ipm-barrier-convex. Nó có nhiều nhất một điểm cực tiểu. Cho $x_0$ là một điểm với $Ax_0 < b$. Số hạng tuyến tính bị chặn trên tập compact $P$, và $\varphi \to +\infty$ tại biên của $P$. Vậy tập $\{ x : F(x) \le F(x_0) \}$ nằm cách xa biên, nó đóng và bị chặn, và $F$ đạt giá trị nhỏ nhất trên tập đó.
:::

Cùng chứng minh này đúng với $f$ và $g_i$ lồi khi tập chấp nhận được bị chặn và $t f + \varphi$ lồi ngặt. @fig:ipm-central-path cho thấy đường trung tâm của một quy hoạch tuyến tính trong mặt phẳng.

::: figure fig:ipm-central-path {fig=c4-ipm-central-path width=1}
Đường trung tâm của bài toán "cực tiểu hóa $-(x + y)$ với ràng buộc $x, y \ge 0$, $x + 2y \le 4$ và $3x + y \le 6$". Nó bắt đầu tại tâm giải tích gần $(0.683, 0.724)$ và kết thúc tại nghiệm $(\frac85, \frac65)$. Các đường cong kín là các đường mức $t f + \varphi = \min (t f + \varphi) + d$ với $d = 0.5$, $2$ và $5$, quanh điểm $x^*(t)$, với $t = 1$, $4$ và $16$.
:::

## Khe đối ngẫu trên đường trung tâm

Mỗi điểm của đường trung tâm đi kèm một điểm của bài toán đối ngẫu của Chương 4, và do đó đi kèm một cận cho sai số của chính nó.

::: theorem thm:ipm-central-path-gap (Khe đối ngẫu trên đường trung tâm)
Cho $f$ và $g_i$ lồi và khả vi, và cho $x^*(t)$ cực tiểu hóa $t f + \varphi$. Đặt $\lambda_i^*(t) = -1/\big(t \, g_i(x^*(t))\big)$. Khi đó $\lambda^*(t) > 0$, giá trị của hàm đối ngẫu @eq:ldual-dual-function tại điểm đó là
$$ q(\lambda^*(t)) = f(x^*(t)) - \frac{m}{t} , $$
và $f(x^*(t)) - p^* \le m/t$.
:::

::: lean thm:ipm-central-path-gap
:::

Kế hoạch chứng minh có ba bước, và @exr:ipm-central-path-gap-proof yêu cầu các chi tiết, với các ràng buộc đẳng thức được thêm vào.

1. Gradient của $t f + \varphi$ bằng $0$ tại $x^*(t)$. Chia nó cho $t$: tại điểm đó $\nabla f + \sum_i \lambda_i^*(t) \nabla g_i = 0$.
2. Hàm Lagrange $f + \sum_i \lambda_i^*(t) g_i$ lồi với gradient bằng không tại $x^*(t)$, nên $x^*(t)$ cực tiểu hóa nó, và $q(\lambda^*(t)) = f(x^*(t)) + \sum_i \lambda_i^*(t) g_i(x^*(t)) = f(x^*(t)) - m/t$.
3. Đối ngẫu yếu (@thm:ldual-weak) cho $q(\lambda^*(t)) \le p^*$.

Cặp $(x^*(t), \lambda^*(t))$ thỏa mãn các điều kiện KKT @eq:kkt-conditions, chỉ trừ điều kiện bù $\lambda_i g_i = 0$ được nới thành $\lambda_i g_i = -1/t$. Khi $t \to \infty$, các điều kiện đã nới tiến tới các điều kiện thật. Với bài toán "cực tiểu hóa $x$ trên $[0, 1]$" cận là $2/t$. Với quy hoạch của @fig:ipm-central-path cận là $4/t$, và chương trình vẽ hình kiểm tra rằng khe của cặp $(x^*(t), \lambda^*(t))$ bằng $4/t$.

## Phương pháp hàm chắn

Cận $m/t$ gợi ý phương pháp: định tâm với một $t$ nào đó, tăng $t$ theo một hệ số, và định tâm lại từ điểm cuối cùng.

::: algorithm alg:ipm-barrier (Phương pháp hàm chắn) {lean="none: thủ tục làm việc với các số dấu phẩy động và một dung sai, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: một $x$ chấp nhận được ngặt, một tham số đầu tiên $t_0 > 0$, một hệ số $\kappa > 1$ và một dung sai $\varepsilon > 0$.
1. đặt $t = t_0$
2. lặp lại:
3. | định tâm: cực tiểu hóa $t f + \varphi$ bằng Newton tắt dần từ $x$, và đặt $x$ bằng điểm cực tiểu
4. | nếu $m/t < \varepsilon$: trả về $x$
5. | đặt $t = \kappa t$
:::

Hàm `Barrier` trong `examples/C4/interior/` có thân vòng lặp

```go file=examples/C4/interior/barrier.go region=barrier
tr := newton.Damped(Centering(f, g, t), x, 0.01, 0.5, 1e-5, 500) // centering step
x = tr.X
out = append(out, Center{t, x, m / t, len(tr.Steps)})
if m/t < eps { // the duality gap is at most m/t
    return out
}
t *= kappa
```

Phép định tâm dừng khi $\frac12 \lambda(x)^2 \le 10^{-5}$, với độ giảm Newton của @def:qnwt-decrement. Phương pháp Newton tắt dần không bao giờ rời khỏi $D^\circ$, vì $\varphi = +\infty$ ở bên ngoài và phép tìm kiếm quay lui rút ngắn mọi bước sẽ rời khỏi tập đó.

::: corollary cor:ipm-barrier-count (Số bước định tâm) {lean="none: khẳng định nói về các lần chạy của phương pháp hàm chắn, phương pháp chưa có phiên bản Lean trong Mathlib"}
Giả sử mỗi lần định tâm của @alg:ipm-barrier là chính xác, và $m / (t_0 \varepsilon) \ge 1$. Khi đó phương pháp dừng sau $k + 1$ bước định tâm, trong đó $k$ là số nguyên nhỏ nhất với $m/(t_0 \kappa^k) < \varepsilon$, tức là $k = \lfloor \log(m/(t_0 \varepsilon)) / \log \kappa \rfloor + 1$. Điểm mà nó trả về có $f(x) - p^* < \varepsilon$.
:::

::: proof
Sau lần định tâm thứ $j + 1$ tham số là $t_0 \kappa^j$, và phép thử ở bước 4 so sánh $m/(t_0 \kappa^j)$ với $\varepsilon$. Cận cho $f(x) - p^*$ là @thm:ipm-central-path-gap.
:::

Với bài toán "cực tiểu hóa $x$ trên $[0, 1]$" từ $t_0 = 1$, với $\kappa = 2$ và $\varepsilon = 10^{-3}$, hệ quả cho $k = \lfloor \log_2 2000 \rfloor + 1 = 11$, và phương pháp cần $12$ bước định tâm (`TestBarrierInterval`). Số bước định tâm giảm khi $\kappa$ tăng, nhưng mỗi lần định tâm bắt đầu xa đích hơn và cần nhiều bước Newton hơn. @sec:ipm-self-concordance chặn số bước Newton của một lần định tâm, và @exr:ipm-barrier-counts-compute đo sự đánh đổi này.

Phương pháp cần một điểm xuất phát chấp nhận được ngặt. Khi chưa biết điểm nào như vậy, một pha đầu giải bài toán "cực tiểu hóa $s$ với ràng buộc $g_i(x) \le s$" từ một $x$ bất kỳ và một $s$ lớn, và dừng ngay khi $s < 0$ [@boyd2004, Section 11.4].

::: check chk:ipm-barrier
Với bài toán "cực tiểu hóa $x + y$ với ràng buộc $\lvert x \rvert \le 1$ và $\lvert y \rvert \le 1$", viết với $m = 4$ bất đẳng thức, tìm đường trung tâm $x^*(t)$. Kiểm tra cận $f(x^*(t)) - p^* \le 4/t$ tại $t = 1$, và chứng tỏ rằng $x^*(t) + (1, 1)$ xấp xỉ $(1/t, 1/t)$ với $t$ lớn.
:::
