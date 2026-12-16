---
title: Hệ tuyến tính tồn tại với mọi thời gian
source: content/N4-ordinary-differential-equations/05-variable-coefficients/01-lvar-global.md
source_hash: "16059ab0"
translator: agent
reviewed_by: ""
---

Chương 2 đã giải $\mathbf{x}' = A\mathbf{x}$ với một ma trận hằng $A$ bằng hàm mũ ma trận. Từ đây trở đi, ma trận có thể phụ thuộc vào thời gian. Nói chung không có công thức cho các nghiệm, nhưng cấu trúc của tập nghiệm vẫn giữ nguyên, và cấu trúc này là chủ đề của chương. Sự kiện đầu tiên là một hệ tuyến tính không có hiện tượng bùng nổ: các nghiệm của nó sống lâu như các hệ số của nó.

## Định lý

Cho $J$ là một khoảng mở, và cho $A \colon J \to \mathbb{R}^{n \times n}$ và $\mathbf{b} \colon J \to \mathbb{R}^n$ liên tục. Ta nghiên cứu hệ
$$ \mathbf{x}' = A(t) \mathbf{x} + \mathbf{b}(t) , \qquad t \in J , $$ {#eq:lvar-system}
và hệ thuần nhất
$$ \mathbf{x}' = A(t) \mathbf{x} . $$ {#eq:lvar-homogeneous}
Một nghiệm là một hàm khả vi trên một khoảng con của $J$ thỏa mãn phương trình ở đó. Ta dùng chuẩn toán tử $\lVert A(t) \rVert$ ứng với một chuẩn trên $\mathbb{R}^n$.

::: theorem thm:lvar-global (Hệ tuyến tính tồn tại trên toàn bộ khoảng)
Với mỗi $t_0 \in J$ và mỗi $\boldsymbol{\xi} \in \mathbb{R}^n$, có đúng một nghiệm của @eq:lvar-system trên toàn bộ $J$ với $\mathbf{x}(t_0) = \boldsymbol{\xi}$. Với $t \in J$, nghiệm đó thỏa
$$ \lVert \mathbf{x}(t) \rVert \le \Big( \lVert \boldsymbol{\xi} \rVert + \Big| \int_{t_0}^t \lVert \mathbf{b}(s) \rVert \, ds \Big| \Big) \exp \Big| \int_{t_0}^t \lVert A(s) \rVert \, ds \Big| . $$ {#eq:lvar-bound}
:::

::: proof
Trường $\mathbf{f}(t, \mathbf{x}) = A(t)\mathbf{x} + \mathbf{b}(t)$ liên tục trên $U = J \times \mathbb{R}^n$. Trên một khoảng compact $K \subset J$, số $L = \max_K \lVert A \rVert$ hữu hạn, và
$$ \lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert = \lVert A(t)(\mathbf{x} - \mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert \qquad (t \in K) . $$
Vậy $\mathbf{f}$ Lipschitz địa phương theo $\mathbf{x}$, và theo @thm:exu-maximal có đúng một nghiệm cực đại với $\mathbf{x}(t_0) = \boldsymbol{\xi}$. Mỗi nghiệm là một thu hẹp của nó. Vì $\lVert \mathbf{f}(t, \mathbf{x}) \rVert \le \lVert \mathbf{b}(t) \rVert + \lVert A(t) \rVert \, \lVert \mathbf{x} \rVert$, trường có tăng trưởng tuyến tính, và @prop:exu-linear-growth nói rằng nghiệm cực đại tồn tại trên toàn bộ $J$.

Với chặn, cho $t \ge t_0$. Dạng tích phân của phương trình cho
$$ \lVert \mathbf{x}(t) \rVert \le \lVert \boldsymbol{\xi} \rVert + \int_{t_0}^t \lVert \mathbf{b}(s) \rVert \, ds + \int_{t_0}^t \lVert A(s) \rVert \, \lVert \mathbf{x}(s) \rVert \, ds . $$
Hai số hạng đầu tạo thành một hàm tăng theo $t$, nên phần cuối của @thm:dep-gronwall cho @eq:lvar-bound. Với $t < t_0$, áp dụng cùng lập luận cho $\mathbf{y}(s) = \mathbf{x}(t_0 - s)$, là nghiệm của hệ với $-A(t_0 - s)$ và $-\mathbf{b}(t_0 - s)$.
:::

Định lý không đúng cho các phương trình phi tuyến với hệ số trơn. Nghiệm của $x' = x^2$ với $x(0) = 1$ là $1/(1 - t)$, nghiệm này rời khỏi mọi tập bị chặn trước $t = 1$, dù trường là một đa thức. Một hệ tuyến tính không thể như vậy. Các nghiệm của nó chỉ có thể trở nên lớn tại một đầu mút của $J$, nơi $A$ hoặc $\mathbf{b}$ có thể trở nên lớn.

Một hệ quả thứ hai là tập mọi nghiệm trên $J$ có cùng một mô tả với mọi thời điểm ban đầu. Mỗi nghiệm trên $J$ được xác định bởi giá trị của nó tại một điểm bất kỳ của $J$, và mỗi giá trị tại một điểm bất kỳ đều được một nghiệm trên $J$ nhận. Ở mục sau, điều này trở thành một khẳng định về một không gian vectơ.

## Phương trình cấp n

Một phương trình tuyến tính cấp $n$ với các hệ số liên tục $p_0, \dots, p_{n-1}$ và $g$ trên $J$ là
$$ y^{(n)} + p_{n-1}(t) y^{(n-1)} + \dots + p_1(t) y' + p_0(t) y = g(t) . $$ {#eq:lvar-order-n}
Với $\mathbf{x} = (y, y', \dots, y^{(n-1)})$, nó trở thành một hệ @eq:lvar-system. Ma trận $A(t)$ là ma trận đồng hành @eq:lsys-companion với $p_k(t)$ thay cho $a_k$, và $\mathbf{b}(t) = (0, \dots, 0, g(t))$. Một hàm $y$ là nghiệm của @eq:lvar-order-n đúng khi $\mathbf{x}$ là nghiệm của hệ, nên @thm:lvar-global cho đúng một nghiệm trên $J$ với các giá trị cho trước $y(t_0), y'(t_0), \dots, y^{(n-1)}(t_0)$.

Hệ số cao nhất của @eq:lvar-order-n là $1$. Một phương trình $a(t) y'' + b(t) y' + c(t) y = 0$ chỉ có dạng này sau khi chia cho $a(t)$, và do đó chỉ trên một khoảng mà $a$ không có không điểm. Các không điểm của $a$ chia đường thẳng thành các khoảng, và định lý đúng trên mỗi khoảng đó. Tại một không điểm của $a$, các nghiệm có thể trở nên vô hạn. Chương 6 nghiên cứu các điểm kỳ dị này.

::: example ex:lvar-legendre (Phương trình Legendre bậc một)
Phương trình $(1 - t^2) y'' - 2t y' + 2y = 0$ có hệ số cao nhất $1 - t^2$, với các không điểm tại $\pm 1$. Trên $J = (-1, 1)$, nó là
$$ y'' - \frac{2t}{1 - t^2} y' + \frac{2}{1 - t^2} y = 0 , $$
với các hệ số liên tục, và mọi nghiệm tồn tại trên toàn bộ $(-1, 1)$. Một nghiệm là $y = t$, mở rộng được ra $\mathbb{R}$. Một nghiệm khác là
$$ Q_1(t) = \frac{t}{2} \ln \frac{1 + t}{1 - t} - 1 , $$
mà ta sẽ suy ra trong @sec:lvar-second-order. Với $L(t) = \frac12 \ln \frac{1 + t}{1 - t}$, ta có $L' = 1/(1 - t^2)$, và một phép tính trực tiếp cho
$$ (1 - t^2) Q_1'' - 2t Q_1' + 2 Q_1 = 1 + \frac{1 + t^2}{1 - t^2} - \frac{2t^2}{1 - t^2} - 2 = 0 . $$
Khi $t \to 1$, $Q_1(t) \to \infty$. Vậy nghiệm tồn tại trên toàn bộ khoảng $(-1, 1)$, như định lý khẳng định, và nó không mở rộng được qua đầu mút.
:::

::: example ex:lvar-airy (Phương trình Airy)
Phương trình $y'' = t y$ của @ex:foe-airy có các hệ số $p_1 = 0$ và $p_0 = -t$, liên tục trên $\mathbb{R}$. Vậy mỗi nghiệm tồn tại với mọi $t \in \mathbb{R}$. Chặn @eq:lvar-bound với chuẩn $\lVert (y, y') \rVert = \max(|y|, |y'|)$ và $\lVert A(t) \rVert = \max(1, |t|)$ cho $|y(t)| \le C e^{t^2/2}$ với $|t| \ge 1$. Tăng trưởng thực sự của các hàm Airy giống như $e^{\frac23 t^{3/2}}$, nhỏ hơn nhiều. Chặn của bất đẳng thức Grönwall thường cách xa sự thật, nhưng nó đủ để loại trừ sự bùng nổ.
:::

::: check chk:lvar-global
1. @thm:lvar-global áp dụng cho $t y'' + y' + t y = 0$ trên những khoảng nào?
2. Tại sao chứng minh của @thm:lvar-global không dùng được cho $x' = x^2$?
3. Dùng @eq:lvar-bound để chặn nghiệm của $x' = (\sin t) x$ với $x(0) = 1$, và so sánh với nghiệm chính xác.
:::
