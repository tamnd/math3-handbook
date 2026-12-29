---
title: "Bước ngắn"
source: content/C17-convex-analysis/12-path-following/03-pfol-short-step.md
source_hash: "cee66f32"
translator: agent
reviewed_by: ""
---

Một [[path-following-method|phương pháp bám đường]] với bước ngắn giữ cho độ giảm Newton nhỏ ở mọi bước. Cố định $\beta = 1/9$ và $\gamma = 5/36$. Một bước tăng $t$ theo một hệ số cố định, rồi thực hiện một bước Newton đầy đủ cho hàm mới $f_t$. Định lý nói rằng sau bước đó độ giảm Newton lại không lớn hơn $\beta$. Vậy phương pháp có thể chạy mãi, và @prop:pfol-gap chặn khe ở mỗi bước.

::: theorem thm:pfol-short-step (Bước ngắn) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $x \in \operatorname{int} Q$ và $t > 0$ với $\lambda_t(x) \le \beta = 1/9$. Đặt $\gamma = 5/36$ và
$$ t^+ = \Big( 1 + \frac{\gamma}{\beta + \sqrt{\nu}} \Big) t , \qquad x^+ = x - \varphi''(x)^{-1} \big( t^+ c + \varphi'(x) \big) . $$ {#eq:pfol-short-step}
Khi đó $x^+ \in \operatorname{int} Q$ và $\lambda_{t^+}(x^+) \le \beta$. Vậy từ một cặp $(x_0, t_0)$ với $\lambda_{t_0}(x_0) \le \beta$, các bước cho các cặp $(x_k, t_k)$ với $t_k = (1 + \gamma/(\beta + \sqrt{\nu}))^k t_0$ và
$$ \langle c, x_k \rangle - c^* \le \frac{41 \nu}{36 \, t_k} . $$
Khe không lớn hơn $\varepsilon$ với mọi $k \ge 9 \sqrt{\nu} \log \big( 41 \nu / (36 t_0 \varepsilon) \big)$.
:::

::: proof
Đặt $u = \gamma / (\beta + \sqrt{\nu})$. Theo bất đẳng thức tam giác cho chuẩn đối ngẫu tại $x$,
$$ \lambda_{t^+}(x) = \lVert t c + \varphi'(x) + u t c \rVert_x^* \le \lambda_t(x) + u \lVert t c \rVert_x^* . $$
Trong chứng minh của @prop:pfol-gap ta đã thấy $\lVert t c \rVert_x^* \le \beta + \sqrt{\nu}$. Vậy $\lambda_{t^+}(x) \le \beta + \gamma = 1/4$. Điểm $x^+$ là bước Newton đầy đủ cho $f_{t^+}$ từ $x$. Theo @thm:scbr-newton, nó nằm trong $\operatorname{int} Q$, và độ giảm Newton tại đó không lớn hơn $\big( \tfrac{1/4}{1 - 1/4} \big)^2 = 1/9$. Điều này chứng minh khẳng định thứ nhất, và phép quy nạp cho các cặp $(x_k, t_k)$. Cận của khe là @prop:pfol-gap với $\beta = 1/9$.

Để đếm số bước, ta có $\log(1 + u) \ge u/(1 + u)$, và
$$ \frac{u}{1 + u} = \frac{5}{9 + 36 \sqrt{\nu}} \ge \frac{1}{9 \sqrt{\nu}} , $$
vì $9 + 36 \sqrt{\nu} \le 45 \sqrt{\nu}$ với $\nu \ge 1$. Vậy $\log(t_k / t_0) \ge k / (9 \sqrt{\nu})$. Nếu $k \ge 9 \sqrt{\nu} \log(41 \nu / (36 t_0 \varepsilon))$ thì $t_k \ge 41 \nu / (36 \varepsilon)$, và khe không lớn hơn $\varepsilon$.
:::

Các hằng số này không phải là bắt buộc. Mọi $\beta$ và $\gamma$ với $\big( (\beta + \gamma)/(1 - \beta - \gamma) \big)^2 \le \beta$ đều dùng được, và hệ số $9$ trong số bước thay đổi theo chúng. Điều quan trọng là dạng của số bước: $O(\sqrt{\nu} \log(\nu / (t_0 \varepsilon)))$ bước Newton. Thừa số $\sqrt{\nu}$ đến từ ước lượng $\lVert t c \rVert_x^* \le \beta + \sqrt{\nu}$: gần đường, chuẩn đối ngẫu địa phương của vectơ chi phí $c$ không quá $(\beta + \sqrt{\nu})/t$. @exr:pfol-length biến điều này thành một phát biểu về độ dài của đường.

Chương trình của chương này thực hiện các bước trong vài dòng. Hàm `Newton` trả về bước Newton cho $f_t$ và độ giảm Newton.

```go file=examples/C17/pathfollowing/pathfollowing.go region=short-step
growth := 1 + Gamma/(Beta+math.Sqrt(phi.Nu()))
for range k {
    t *= growth                            // the new target on the path
    d, before, err := Newton(phi, c, t, x) // before <= 1/4 by the theorem
    if err != nil {
        return nil, err
    }
    x = Axpy(x, 1, d) // one full Newton step
    _, after, err := Newton(phi, c, t, x)
    if err != nil {
        return nil, err
    }
    steps = append(steps, Step{T: t, Before: before, After: after, X: x})
}
```

::: example ex:pfol-three-steps (Ba bước ngắn)
Lấy bài toán quy hoạch của cuốn sách với $\nu = 5$, và bắt đầu tại $x_0 = x(1) = (2.3598, 0.7567)$, nơi $\lambda_1(x_0) = 0$. Hệ số là $1 + (5/36)/(1/9 + \sqrt5) = 1.0592$. Chương trình cho các độ giảm Newton sau đây của $f_{t_k}$, trước và sau bước Newton:

| $k$ | $t_k$ | độ giảm trước bước | độ giảm sau bước |
|---|---|---|---|
| $1$ | $1.0592$ | $0.0843$ | $0.00429$ |
| $2$ | $1.1218$ | $0.0806$ | $0.00394$ |
| $3$ | $1.1882$ | $0.0816$ | $0.00407$ |

: Ba bước ngắn trên bài toán quy hoạch của cuốn sách. Định lý cho phép $1/4$ trước bước và $1/9$ sau bước. {#tbl:pfol-three-steps}

Độ giảm Newton trước bước bằng một phần ba mức định lý cho phép, và sau bước nó nhỏ hơn $1/9$ khoảng $25$ lần. Phương pháp bỏ phí phần lớn dư địa của nó. @fig:pfol-tube vẽ $20$ bước như vậy từ $t = 1$ đến $t = 3.16$.
:::

::: figure fig:pfol-tube {fig=c17-pfol-tube width=0.85}
Các bước ngắn trên bài toán quy hoạch của cuốn sách, gần đỉnh $(3, 1)$. Các vùng tô bóng gồm các điểm có $\lambda_t \le 1/9$ ứng với bốn trong các giá trị $t_k$. Các chấm là $21$ điểm $x_0, \dots, x_{20}$. Mỗi tập chứa vài điểm liên tiếp.
:::

## Bước dự báo và bước hiệu chỉnh

Các phương pháp thực tế tận dụng dư địa tốt hơn. Một bước dự báo đi theo tiếp tuyến của đường, hướng $x'(t) = - \varphi''(x)^{-1} c$ của @sec:pfol-path. Nó tăng $t$ nhiều nhất có thể trong khi độ giảm Newton ứng với $t$ mới vẫn dưới một cận lớn hơn, chẳng hạn $1/2$. Sau đó các bước hiệu chỉnh, là các bước Newton cho $f_t$ mới với $t$ cố định, đưa độ giảm Newton về lại dưới $1/9$. Trên bài toán quy hoạch của cuốn sách, mỗi bước dự báo nhân $t$ với khoảng $1.6$, và hai bước hiệu chỉnh theo sau mỗi bước dự báo (@fig:pfol-predictor). Khi đó ba hệ Newton của một vòng làm được việc của khoảng tám bước ngắn. Việc tìm $t$ mới tốn thêm việc giải một hệ cho mỗi giá trị được thử.

::: figure fig:pfol-predictor {fig=c17-pfol-predictor width=0.85}
Ba vòng gồm bước dự báo và bước hiệu chỉnh từ $x(1)$ trên bài toán quy hoạch của cuốn sách. Các mũi tên dài đi theo tiếp tuyến của đường cho đến khi độ giảm Newton ứng với $t$ mới đạt $1/2$. Các mũi tên ngắn là hai bước Newton theo sau mỗi mũi tên dài.
:::

Phân tích các phương pháp như vậy dài hơn, và ta bỏ qua nó. Các phương pháp với bước dài, trong đó $t$ tăng theo một hệ số lớn và vài bước Newton tắt dần theo sau, thường còn nhanh hơn nữa. Phương pháp của Mehrotra là một phương pháp dự báo-hiệu chỉnh cho bài toán gốc và bài toán đối ngẫu cùng một lúc [@mehrotra1992], và nhiều bộ giải cho quy hoạch tuyến tính được xây dựng trên nó. @sec:pfol-primal-dual mô tả bối cảnh đó.

::: check chk:pfol-short-step
(a) Với $\nu = 100$, hãy tính hệ số $1 + \gamma/(\beta + \sqrt{\nu})$. (b) Kiểm tra rằng $\beta = 1/9$ và $\gamma = 5/36$ thỏa mãn $((\beta + \gamma)/(1 - \beta - \gamma))^2 \le \beta$ với dấu bằng. (c) Tại sao phương pháp không được lấy $\gamma$ lớn đến mức $\beta + \gamma \ge 1$?
:::
