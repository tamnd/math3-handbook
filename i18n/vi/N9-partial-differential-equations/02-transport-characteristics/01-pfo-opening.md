---
title: "Một đám mây trong gió"
source: content/N9-partial-differential-equations/02-transport-characteristics/01-pfo-opening.md
source_hash: "4dc60f68"
translator: agent
reviewed_by: ""
---

Phương trình vận chuyển đơn giản nhất có vận tốc hằng $b \in \mathbb{R}^n$:
$$ u_t + b \cdot \nabla u = 0 , \qquad x \in \mathbb{R}^n , \; t > 0 . $$ {#eq:pfo-constant}

::: definition def:pfo-transport (Phương trình vận chuyển)
Cho $b$ là một trường vectơ trên $\mathbb{R}^n$. Phương trình $u_t + b(x) \cdot \nabla u = 0$ cho một hàm $u(x, t)$ là **phương trình vận chuyển** với vận tốc $b$.
:::

::: lean def:pfo-transport
:::

@sec:pcl-models rút ra @eq:pfo-constant từ một định luật cân bằng. Đây là điều phương trình nói. Vế trái của @eq:pfo-constant là [[directional-derivative|đạo hàm theo hướng]] của $u$ theo hướng $(b, 1)$ của $\mathbb{R}^{n+1}$ (@prop:directional-from-gradient). Vậy phương trình nói rằng $u$ không thay đổi dọc theo các đường thẳng có hướng này. Một người quan sát xuất phát tại $\xi$ và đi với vận tốc $b$ sẽ ở tại $\xi + bt$ vào thời điểm $t$, và luôn đọc được giá trị $u(\xi, 0)$.

::: proposition prop:pfo-constant (Vận tốc hằng)
Cho $b \in \mathbb{R}^n$ và $g \in C^1(\mathbb{R}^n)$. Khi đó @eq:pfo-constant có đúng một nghiệm $u$ lớp $C^1$ trên $\mathbb{R}^n \times [0, \infty)$ với $u(x, 0) = g(x)$, cụ thể là
$$ u(x, t) = g(x - bt) . $$ {#eq:pfo-shift}
:::

::: proof
Cho $u$ là một nghiệm, và cố định $\xi \in \mathbb{R}^n$. Theo quy tắc dây chuyền
$$ \frac{d}{dt} u(\xi + bt, t) = b \cdot \nabla u(\xi + bt, t) + u_t(\xi + bt, t) = 0 . $$
Vậy $u(\xi + bt, t) = u(\xi, 0) = g(\xi)$ với mọi $t \ge 0$. Với $\xi = x - bt$, đây chính là @eq:pfo-shift. Ngược lại, cho $u(x, t) = g(x - bt)$. Khi đó $u$ thuộc lớp $C^1$, $u(x, 0) = g(x)$, $\nabla u = \nabla g(x - bt)$ và $u_t = -b \cdot \nabla g(x - bt)$, nên @eq:pfo-constant đúng.
:::

::: lean prop:pfo-constant
:::

Nghiệm của một phương trình vi phân thường cấp một có một hằng số tự do. Ở đây nghiệm có một hàm tự do $g$, tức là một hằng số cho mỗi đường thẳng.

## Tắt dần và nguồn

Khói còn lắng xuống mặt đất, và khói mới có thể được thêm vào dọc đường. Cho một phần $cu$ bị mất đi trong một đơn vị thời gian, và cho $f(x, t)$ là lượng cấp vào. Khi đó
$$ u_t + b \cdot \nabla u + cu = f(x, t) . $$ {#eq:pfo-source}
Dọc theo đường thẳng $x = \xi + bt$, hàm $z(t) = u(\xi + bt, t)$ thỏa mãn phương trình tuyến tính $z' = -cz + f(\xi + bt, t)$. Nghiệm của nó là
$$ z(t) = e^{-ct} g(\xi) + \int_0^t e^{-c(t - s)} f(\xi + bs, s) \, ds . $$

::: proposition prop:pfo-source (Nguồn và tắt dần) {lean="none: Mathlib has no uniqueness for the transport equation with a source along the lines x + bt, and no differentiation of the parameter integral with the moving argument"}
Cho $b \in \mathbb{R}^n$, $c \in \mathbb{R}$ và $g \in C^1(\mathbb{R}^n)$. Cho $f$ liên tục trên $\mathbb{R}^n \times [0, \infty)$, với các đạo hàm $\partial f/\partial x_i$ liên tục ở đó. Khi đó @eq:pfo-source có đúng một nghiệm lớp $C^1$ trên $\mathbb{R}^n \times [0, \infty)$ với $u(x, 0) = g(x)$:
$$ u(x, t) = e^{-ct} g(x - bt) + \int_0^t e^{-c(t - s)} f\big( x - b(t - s), s \big) \, ds . $$ {#eq:pfo-source-solution}
:::

::: proof
Phép tính ở trên cho thấy một nghiệm phải có dạng này: đặt $\xi = x - bt$. Vậy có nhiều nhất một nghiệm. Việc @eq:pfo-source-solution thuộc lớp $C^1$ và là nghiệm của phương trình là nội dung của @exr:pfo-source, ở đó ta lấy đạo hàm của tích phân.
:::

Hãy đọc tích phân như một tổng theo các thời điểm $s$ mà khói được thêm vào. Khói ở tại $x$ vào thời điểm $t$ thì đã ở tại $x - b(t - s)$ vào thời điểm $s$. Thừa số $e^{-c(t - s)}$ là phần khói chưa lắng xuống.

::: example ex:pfo-chimney (Một ống khói)
Cho $n = 1$, $b > 0$, $c > 0$ và $g = 0$, và cho $f(x, t) = q(x)$ là một nguồn cấp đều, với $q \ge 0$ thuộc lớp $C^1$ và bằng không ngoài $[-1, 0]$. Phép thế $y = x - b(t - s)$ trong @eq:pfo-source-solution cho
$$ u(x, t) = \frac{1}{b} \int_{x - bt}^{x} e^{-c(x - y)/b} q(y) \, dy . $$
Với $x \ge 0$, giá trị bằng $0$ chừng nào $x - bt \ge 0$, vì khói đầu tiên chưa tới. Khi $x - bt \le -1$, giá trị không còn phụ thuộc vào $t$, và nó bằng $u(x) = u(0) e^{-cx/b}$. Phía sau đầu sóng, nồng độ giảm theo thừa số $e^{-c/b}$ trên mỗi đơn vị độ dài. Gió mạnh mang khói đi xa hơn và làm nó loãng hơn, theo thừa số $\frac1b$.
:::

::: pitfall pit:pfo-sign (Dấu của phép dịch)
Đồ thị của $g(x - bt)$ là đồ thị của $g$ dịch đi $+bt$. Với $b > 0$, nghiệm của $u_t + bu_x = 0$ di chuyển sang phải. Hãy thử trên đỉnh: nếu $g$ đạt cực đại tại $0$ thì $g(x - bt)$ đạt cực đại tại $x = bt$.
:::

::: check chk:pfo-opening
1. Giải $u_t - 2u_x = 0$ với $u(x, 0) = \sin x$. Sóng di chuyển theo hướng nào?
2. Giải $u_t + 3u_x + u = 0$ với $u(x, 0) = x^2$, và thử lại đáp án của bạn trong phương trình.
3. Trong @ex:pfo-chimney, cho trạm đo đặt tại $x = 6$ và cho $b = 2$. Khi nào trạm đo được khói lần đầu, và từ thời điểm nào trở đi số đo của nó là hằng?
:::
