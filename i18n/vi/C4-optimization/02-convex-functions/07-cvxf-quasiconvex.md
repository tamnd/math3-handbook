---
title: "Hàm tựa lồi và hàm lõm loga"
source: content/C4-optimization/02-convex-functions/07-cvxf-quasiconvex.md
source_hash: "8727e9de"
translator: agent
reviewed_by: ""
---

Một số bài toán không lồi nhưng giữ một trong các tính chất làm cho bài toán lồi trở nên dễ: các tập mức dưới của chúng là lồi. Mục này đặt tên cho hai lớp hàm như vậy.

## Hàm tựa lồi

::: definition def:cvxf-quasiconvex (Hàm tựa lồi)
Một hàm $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ là **tựa lồi** khi mọi tập mức dưới $\{ x : f(x) \le \alpha \}$ của nó là lồi.
:::

::: lean def:cvxf-quasiconvex
:::

Mọi hàm lồi là tựa lồi, theo nhận xét sau @def:cvxf-sublevel-set. Chiều ngược lại sai. Trên $\mathbb{R}$, một hàm liên tục là tựa lồi khi và chỉ khi nó giảm cho đến một điểm nào đó và tăng sau điểm đó, hoặc nó đơn điệu (@exr:cvxf-quasiconvex-line). Vậy $\sqrt{\lvert x \rvert}$, $\log x$ trên $x > 0$ và hàm bậc thang $\lceil x \rceil$ là tựa lồi, và không hàm nào trong số đó lồi. @fig:cvxf-quasiconvex vẽ hàm thứ nhất với một khoảng là tập mức dưới của nó.

::: figure fig:cvxf-quasiconvex {fig=c4-cvxf-quasiconvex width=0.95}
(a) Hàm $\sqrt{\lvert x \rvert}$ là tựa lồi: tập mức dưới của nó tại mức $1$ là khoảng $[-1, 1]$. Nó không lồi, vì dây cung từ $(0, 0)$ đến $(1, 1)$ nằm dưới đồ thị. (b) Các đường mức của $f(x, y) = (x + 1) / (y + 1)$ trên miền $y > -1$ là các đường thẳng qua điểm $(-1, -1)$, và mỗi tập mức dưới là phần của miền nằm về một phía của một trong các đường thẳng này. Tập mức dưới $f \le 1$ được tô màu.
:::

::: proposition prop:cvxf-quasiconvex-max (Một phép thử tính tựa lồi)
Một hàm $f$ là tựa lồi khi và chỉ khi với mọi $x, y$ và $0 \le t \le 1$
$$ f((1 - t) x + t y) \le \max \big( f(x), f(y) \big) . $$ {#eq:cvxf-quasiconvex}
:::

::: proof
Cho các tập mức dưới là lồi, và đặt $\alpha = \max(f(x), f(y))$. Cả $x$ và $y$ đều nằm trong tập mức dưới tại $\alpha$, nên điểm $(1 - t) x + t y$ nằm trong tập đó. Ngược lại, nếu @eq:cvxf-quasiconvex đúng và $f(x), f(y) \le \alpha$ thì $f((1 - t) x + t y) \le \alpha$.
:::

::: lean prop:cvxf-quasiconvex-max
:::

Một hàm tựa lồi có thể có các điểm cực tiểu địa phương không phải là toàn cục, như trên một phần nằm ngang của $\lceil x \rceil$, và các điểm với $\nabla f(x) = 0$ không phải là điểm cực tiểu, như $x^3$ tại $0$. Vậy lý thuyết cấp một của @sec:cvxf-first-order không còn áp dụng được. Với mỗi $\alpha$, câu hỏi "có $x$ nào với $f(x) \le \alpha$ không?" là một bài toán khả thi lồi. Khi đó phương pháp chia đôi theo $\alpha$ tìm được $\min f$: nếu tập tại mức $\alpha$ rỗng thì cực tiểu lớn hơn $\alpha$, và nếu không thì nó không vượt quá $\alpha$.

Hàm phân tuyến tính $f(x) = (a^{\mathsf T} x + b) / (c^{\mathsf T} x + d)$ trên nửa không gian $c^{\mathsf T} x + d > 0$ là ví dụ chính. Tập mức dưới của nó tại $\alpha$ là
$$ \{ x : a^{\mathsf T} x + b \le \alpha (c^{\mathsf T} x + d) , \ c^{\mathsf T} x + d > 0 \} , $$
giao của hai nửa không gian, nên nó lồi. Điều tương tự đúng cho các tập mức trên, nên cả $f$ và $-f$ đều tựa lồi. Bài toán cực tiểu hóa nó trên một tập đa diện trở thành một bài toán quy hoạch tuyến tính sau một phép đổi biến (@exr:cvxf-linear-fractional).

## Hàm lõm loga

::: definition def:cvxf-log-concave (Hàm lõm loga)
Một hàm $f \colon \mathbb{R}^n \to [0, \infty)$ là **lõm loga** khi $\log f$ lõm, với $\log 0 = -\infty$. Một cách tương đương, với mọi $x, y$ và $0 \le t \le 1$,
$$ f((1 - t) x + t y) \ge f(x)^{1 - t} f(y)^t . $$ {#eq:cvxf-log-concave}
:::

::: lean def:cvxf-log-concave
:::

Vậy $f$ lõm loga khi $-\log f$ lồi. Khi đó $-\log f$ tựa lồi, và các tập mức trên $\{ x : f(x) \ge \alpha \}$ của $f$ là lồi. Các ví dụ:

1. Mật độ $e^{-\lVert x \rVert^2 / 2} / (2\pi)^{n/2}$ của phân phối chuẩn tắc là lõm loga, vì $-\log$ của nó là $\frac12 \lVert x \rVert^2$ cộng một hằng số. Tổng quát hơn, $e^{-g}$ lõm loga với mọi $g$ lồi.
2. Hàm chỉ $\mathbf{1}_C$ của một tập lồi, bằng $1$ trên $C$ và $0$ ngoài $C$, là lõm loga: $-\log \mathbf{1}_C = \iota_C$.
3. Hàm logistic $\sigma(u) = 1 / (1 + e^{-u})$ là lõm loga, vì $-\log \sigma(u) = \log(1 + e^{-u})$ lồi.
4. Tích của các hàm lõm loga là lõm loga, vì các lôgarit cộng lại.

Tổng của các hàm lõm loga không nhất thiết lõm loga: tổng của hai mật độ chuẩn có tâm cách xa nhau có hai đỉnh, và các tập mức trên của nó không lồi. Một kết quả sâu hơn là định lý Prékopa: nếu $f(x, y)$ lõm loga trên $\mathbb{R}^n \times \mathbb{R}^m$ thì $\int f(x, y) \, dy$ lõm loga theo $x$ [@boyd2004, Section 3.5].

::: check chk:cvxf-quasiconvex
Hàm $f(x) = x_1 x_2$ có tựa lồi trên $\mathbb{R}^2$ không? Nó có tựa lồi trên góc phần tư $x_1, x_2 > 0$ không? Nó có lõm loga ở đó không?
:::
