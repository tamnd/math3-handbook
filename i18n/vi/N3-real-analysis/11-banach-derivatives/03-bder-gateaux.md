---
title: Đạo hàm theo hướng và đạo hàm Gâteaux
source: content/N3-real-analysis/11-banach-derivatives/03-bder-gateaux.md
source_hash: "c99ca419"
translator: agent
reviewed_by: ""
---

Đạo hàm Fréchet đòi hỏi một cận cho phần dư theo mọi hướng cùng một lúc. Một khái niệm yếu hơn xét từng hướng một. Dọc theo đường thẳng $t \mapsto a + t v$, ánh xạ $f$ trở thành một đường cong trong $Y$, và đạo hàm của nó tại $t = 0$ là một vectơ của $Y$.

## Đạo hàm dọc theo đường thẳng

Cho $U \subseteq X$ mở, cho $f \colon U \to Y$, và cho $a \in U$ và $v \in X$. [Đạo hàm theo hướng]{.idx} của $f$ tại $a$ theo hướng $v$ là giới hạn
$$ \partial_v f(a) = \lim_{t \to 0} \frac{f(a + t v) - f(a)}{t} $$ {#eq:bder-directional}
trong $Y$, khi nó tồn tại. Ở đây $t$ thực và $t \ne 0$. Với $X = \mathbb{R}^n$ và $v = e_i$, đó là đạo hàm riêng.

::: definition def:bder-gateaux (Đạo hàm Gâteaux)
Ánh xạ $f$ khả vi Gâteaux tại $a$ khi $\partial_v f(a)$ tồn tại với mỗi $v \in X$, và ánh xạ $v \mapsto \partial_v f(a)$ tuyến tính và bị chặn. Ánh xạ tuyến tính bị chặn này là **đạo hàm Gâteaux** của $f$ tại $a$.
:::

::: lean def:bder-gateaux
:::

Một số sách không đòi hỏi tính tuyến tính, hoặc tính bị chặn. Ta đòi hỏi cả hai, để đạo hàm Gâteaux là một phần tử của $L(X, Y)$, như đạo hàm Fréchet.

::: proposition prop:bder-frechet-gateaux (Fréchet kéo theo Gâteaux)
Cho $f$ khả vi tại $a$. Khi đó $f$ khả vi Gâteaux tại $a$, và $\partial_v f(a) = Df(a) v$ với mỗi $v \in X$.
:::

::: proof
Với $v = 0$ cả hai vế đều bằng $0$. Với $v \ne 0$, đặt $h = t v$ trong @eq:bder-frechet. Khi đó
$$ \Big\lVert \frac{f(a + t v) - f(a)}{t} - Df(a) v \Big\rVert = \frac{\lVert r(t v) \rVert}{\lVert t v \rVert} \, \lVert v \rVert , $$
và vế phải tiến tới $0$ khi $t \to 0$.
:::

::: lean prop:bder-frechet-gateaux
:::

Vậy một đạo hàm Fréchet có thể được tính theo từng hướng một. Đây là phương pháp thực hành: tính $\partial_v f(a)$ như đạo hàm theo biến thực $t$, kiểm tra rằng kết quả tuyến tính và bị chặn theo $v$, rồi chặn phần dư. Các đạo hàm của @sec:bder-examples đều có được theo cách này. Với $F(f) = \int_0^1 f^2$,
$$ \frac{d}{dt} \Big|_{t = 0} \int_0^1 (f + t h)^2 \, dx = \frac{d}{dt} \Big|_{t = 0} \Big( \int_0^1 f^2 + 2 t \int_0^1 f h + t^2 \int_0^1 h^2 \Big) = 2 \int_0^1 f h . $$

## Một đạo hàm Gâteaux không là đạo hàm Fréchet

Chiều ngược lại của @prop:bder-frechet-gateaux không đúng, ngay cả trong mặt phẳng. Một ánh xạ có thể có đạo hàm Gâteaux tại một điểm mà không liên tục tại đó.

::: proposition prop:bder-gateaux-not-frechet (Gâteaux mà không Fréchet)
Đặt $f(x, y) = x^3 y / (x^6 + y^2)$ với $(x, y) \ne (0, 0)$, và $f(0, 0) = 0$. Khi đó $f$ có đạo hàm Gâteaux $0$ tại gốc tọa độ, nhưng $f$ không liên tục tại đó, nên nó không khả vi tại đó.
:::

::: proof
Cho $v = (u, w) \ne 0$. Với $t \ne 0$,
$$ \frac{f(t u, t w)}{t} = \frac{t u^3 w}{t^4 u^6 + w^2} . $$
Với $w = 0$ thương bằng $0$. Với $w \ne 0$ nó tiến tới $0 / w^2 = 0$ khi $t \to 0$. Vậy $\partial_v f(0) = 0$ với mỗi $v$, và ánh xạ không tuyến tính và bị chặn. Trên đường cong $y = s x^3$ với $x \ne 0$,
$$ f(x, s x^3) = \frac{s x^6}{x^6 + s^2 x^6} = \frac{s}{1 + s^2} . $$
Với $s = 1$ giá trị này là $\frac12$, tại những điểm gần gốc tọa độ tùy ý. Vậy $f$ không liên tục tại $0$, và theo @prop:bder-unique nó không khả vi tại đó.
:::

::: lean prop:bder-gateaux-not-frechet
:::

@fig:bder-gateaux-fail cho thấy các đường mức. Hàm $f$ là hằng trên mỗi đường bậc ba $y = s x^3$. Một điểm $(x, m x)$ của một đường thẳng có hệ số góc $m \ne 0$ nằm trên đường bậc ba với $s = m / x^2$, và $s / (1 + s^2) \to 0$ khi $x \to 0$. Vậy $f$ tiến tới $0$ dọc theo mỗi đường thẳng, nhưng các đường bậc ba đi vào gốc tọa độ tiếp xúc với trục $x$ và mang theo giá trị $\frac12$.

::: figure fig:bder-gateaux-fail {fig=n3-bder-gateaux-fail width=0.95}
Hàm $f(x, y) = x^3 y / (x^6 + y^2)$. (a) Các đường cong $y = s x^3$, trên đó $f = s/(1 + s^2)$; giá trị bằng $\frac12$ trên $y = x^3$ và $-\frac12$ trên $y = -x^3$. (b) Các giá trị dọc theo đường thẳng $y = x$, tiến tới $0$ tại $t = 0$, và giá trị hằng $\frac12$ dọc theo đường cong $y = x^3$.
:::

Các đạo hàm theo hướng cũng có thể tồn tại mà không tuyến tính. Với $f(x, y) = x^2 y / (x^4 + y^2)$ và $f(0, 0) = 0$, ta tìm được $\partial_v f(0) = u^2 / w$ với $v = (u, w)$ và $w \ne 0$ (@exr:bder-gateaux-examples). Hàm này có đạo hàm theo mọi hướng mà không có đạo hàm Gâteaux.

::: pitfall
Một đạo hàm Gâteaux không cho quy tắc dây chuyền. Ánh xạ $g(t) = (t, t^3)$ trơn, và $f$ của @prop:bder-gateaux-not-frechet có đạo hàm Gâteaux $0$ tại gốc tọa độ. Nhưng $f(g(t)) = \frac12$ với $t \ne 0$ và $f(g(0)) = 0$, nên $f \circ g$ thậm chí không liên tục tại $0$. Quy tắc dây chuyền của @sec:bder-rules cần đạo hàm Fréchet của ánh xạ ngoài.
:::

Đạo hàm Gâteaux vẫn hữu ích. Khi nó tồn tại gần $a$ và phụ thuộc liên tục vào điểm, nó là một đạo hàm Fréchet. Ta chứng minh điều này trong @sec:bder-c1, bằng bất đẳng thức giá trị trung bình.

::: check chk:bder-gateaux
1. Đặt $f(x, y) = x y^2 / (x^2 + y^2)$ với $(x, y) \ne 0$ và $f(0) = 0$. Tính $\partial_v f(0)$ với $v = (u, w)$. Nó có tuyến tính theo $v$ không?
2. Chứng minh rằng chuẩn $f(x) = \lVert x \rVert$ của một không gian định chuẩn $X \ne \{0\}$ không có đạo hàm Gâteaux tại $0$.
3. Đặt $\delta(f) = f(0)^2$ trên $C[0, 1]$. Tính $\partial_h \delta(f)$.
:::
