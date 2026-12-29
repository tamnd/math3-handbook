---
title: "Định lý minimax Sion"
source: content/C17-convex-analysis/04-fenchel-rockafellar/06-frdl-minimax.md
source_hash: "11f4984a"
translator: agent
reviewed_by: ""
---

Bạn chọn $x \in [0, 1]$, một đối thủ chọn $y \in [0, 1]$, và bạn trả $(x - y)^2$. Nếu bạn đi trước, đối thủ chọn đầu mút xa hơn, và lựa chọn tốt nhất của bạn $x = \frac12$ tốn $\frac14$. Nếu đối thủ đi trước, bạn chép lại $y$ và trả $0$. Vậy $\min_x \max_y > \max_y \min_x$. Bây giờ cho đối thủ trộn các lựa chọn: $y = 1$ với xác suất $s$ và $y = 0$ trong trường hợp khác. Khoản trả kỳ vọng $(1 - s) x^2 + s (1 - x)^2$ lồi theo $x$ và tuyến tính theo $s$. Giá trị nhỏ nhất của nó theo $x$ là $s (1 - s)$, tại $x = s$, và số lớn nhất trong các giá trị này là $\frac14$, tại $s = \frac12$. Khi đối thủ trộn như vậy, mỗi $x$ đều phải trả ít nhất $\frac14$, và $x = \frac12$ trả $\frac14$ với mọi $s$. Vậy trong trò chơi hỗn hợp, cả hai thứ tự đều cho $\frac14$.

Trò chơi thuần túy không có đẳng thức vì $(x - y)^2$ không lõm theo $y$. Định lý minimax của C4 (@thm:ldual-von-neumann) áp dụng cho các khoản trả song tuyến tính trên các đơn hình. Mục này chứng minh một định lý tổng quát hơn nhiều, bằng tính compact và tính liên thông.

## Hàm tựa lồi và định lý

Một hàm $h$ trên một tập lồi là [[quasiconvex-function|tựa lồi]] nếu mỗi tập mức dưới $\{ h \le \beta \}$ lồi, và là tựa lõm nếu $-h$ tựa lồi. Các hàm lồi và các hàm đơn điệu trên một khoảng đều tựa lồi. Trong mục này $X$ và $Y$ là các tập con lồi khác rỗng của các không gian vectơ tôpô thực, và $f \colon X \times Y \to \mathbb{R}$. Với $y \in Y$ và $\beta \in \mathbb{R}$, viết $L_\beta(y) = \{ x \in X : f(x, y) \le \beta \}$. Ta dùng hai sự kiện: một hàm nửa liên tục dưới trên một không gian compact đạt giá trị nhỏ nhất, và một tập lồi liên thông, vì các đoạn thẳng là các đường liên tục.

Chứng minh theo Komiya [@komiya1988]. @lem:frdl-sion-two xét hai điểm của $Y$: nếu các tập mức dưới của $f(\cdot, z)$ dọc theo một đoạn thẳng không bao giờ rỗng, chúng sẽ nhảy giữa hai tập đóng rời nhau, và tính liên thông cấm điều đó. Phép quy nạp cho hữu hạn điểm, và tính compact đưa định lý về trường hợp hữu hạn điểm.

Trong hai bổ đề, $f$ và $X$ thỏa mãn các giả thiết của @thm:frdl-sion dưới đây.

::: lemma lem:frdl-sion-two (Hai điểm) {lean="none: một bước của chứng minh, mà Mathlib không phát biểu dưới dạng này"}
Cho $y_1, y_2 \in Y$ và $\alpha < \min_x \max \big( f(x, y_1), f(x, y_2) \big)$. Khi đó $\alpha < \min_x f(x, y_0)$ với một $y_0 \in Y$ nào đó.
:::

::: proof
Giả sử ngược lại: $\min_x f(x, z) \le \alpha$ với mọi $z \in Y$, nên $L_\alpha(z) \ne \emptyset$. Chọn $\beta$ với $\alpha < \beta < \min_x \max \big( f(x, y_1), f(x, y_2) \big)$. Cho $A = L_\beta(y_1)$ và $B = L_\beta(y_2)$. Chúng đóng, vì $f(\cdot, y_i)$ nửa liên tục dưới. Chúng rời nhau, vì một điểm chung $x$ sẽ có $\max_i f(x, y_i) \le \beta$.

Cho $z_t = (1 - t) y_1 + t y_2$ với $t \in [0, 1]$. Tính tựa lõm cho $f(x, z_t) \ge \min \big( f(x, y_1), f(x, y_2) \big)$, nên $L_\beta(z_t) \subseteq A \cup B$. Tập $L_\beta(z_t)$ lồi, do đó liên thông, và nó không rỗng, vì nó chứa $L_\alpha(z_t)$. Vậy nó nằm trong $A$ hoặc trong $B$, và không nằm trong cả hai. Cho $I = \{ t : L_\beta(z_t) \subseteq A \}$ và $J = \{ t : L_\beta(z_t) \subseteq B \}$. Khi đó $I$ và $J$ rời nhau, $I \cup J = [0, 1]$, $0 \in I$ và $1 \in J$.

$I$ đóng. Cho $t_n \in I$ với $t_n \to t$, và lấy $x \in L_\alpha(z_t)$. Ánh xạ $t \mapsto z_t$ liên tục và $f(x, \cdot)$ nửa liên tục trên, nên $\limsup_n f(x, z_{t_n}) \le f(x, z_t) \le \alpha < \beta$. Vậy $x \in L_\beta(z_{t_n}) \subseteq A$ với $n$ đủ lớn. Khi đó $L_\beta(z_t)$ gặp $A$, nên $t \in I$. Tương tự, $J$ đóng. Điều này trái với tính liên thông của $[0, 1]$.
:::

::: lemma lem:frdl-sion-finite (Hữu hạn điểm) {lean="none: một bước của chứng minh, mà Mathlib không phát biểu dưới dạng này"}
Cho $y_1, \dots, y_n \in Y$ và $\alpha < \min_x \max_i f(x, y_i)$. Khi đó $\alpha < \min_x f(x, y_0)$ với một $y_0 \in Y$ nào đó.
:::

::: proof
Quy nạp theo $n$, cho mọi $X$ lồi compact cùng một lúc. Với $n = 1$, lấy $y_0 = y_1$. Cho $n \ge 2$, và cho $X' = L_\alpha(y_n)$. Nếu $X' = \emptyset$, thì $y_0 = y_n$ thỏa mãn, vì giá trị nhỏ nhất của $f(\cdot, y_n)$ đạt được. Nếu không, $X'$ compact, lồi và khác rỗng, và hạn chế của $f$ trên $X' \times Y$ thỏa mãn các giả thiết. Trên $X'$ ta có $f(x, y_n) \le \alpha < \max_i f(x, y_i)$, nên $\max_{i < n} f(x, y_i) > \alpha$ tại mọi $x \in X'$, và giá trị nhỏ nhất trên $X'$ đạt được. Giả thiết quy nạp cho $y' \in Y$ với $f(x, y') > \alpha$ với mọi $x \in X'$. Bên ngoài $X'$ ta có $f(x, y_n) > \alpha$. Vậy $\max \big( f(x, y'), f(x, y_n) \big) > \alpha$ trên $X$, và giá trị nhỏ nhất của nó đạt được, nên giá trị đó $> \alpha$. @lem:frdl-sion-two cho $y_0$.
:::

::: theorem thm:frdl-sion (Định lý minimax Sion) {lean="none: Mathlib chứng minh đẳng thức này dưới tên Sion.minimax', với infimum và supremum trong một thứ tự toàn phần đầy đủ"}
Cho $X$ compact. Giả sử $f(\cdot, y)$ nửa liên tục dưới và tựa lồi trên $X$ với mỗi $y \in Y$, và $f(x, \cdot)$ nửa liên tục trên và tựa lõm trên $Y$ với mỗi $x \in X$. Khi đó
$$ \min_{x \in X} \sup_{y \in Y} f(x, y) = \sup_{y \in Y} \min_{x \in X} f(x, y) . $$ {#eq:frdl-sion}
:::

::: proof
Hàm $\sup_y f(\cdot, y)$ nửa liên tục dưới, vì là supremum của các hàm như vậy, nên nó đạt giá trị nhỏ nhất trên $X$, có thể là $+\infty$. Với mọi $x'$ và $y$, $\min_x f(x, y) \le f(x', y) \le \sup_{y} f(x', y)$. Vậy vế phải của @eq:frdl-sion không vượt quá vế trái.

Cho $\alpha < \min_x \sup_y f(x, y)$. Các tập $\{ x : f(x, y) > \alpha \}$ với $y \in Y$ là mở và phủ $X$. Theo tính compact, hữu hạn tập trong số đó phủ $X$, chẳng hạn ứng với $y_1, \dots, y_n$. Khi đó $\max_i f(x, y_i) > \alpha$ với mọi $x$, và giá trị nhỏ nhất trên $X$ đạt được, nên $\alpha < \min_x \max_i f(x, y_i)$. Theo @lem:frdl-sion-finite, $\alpha < \min_x f(x, y_0) \le \sup_y \min_x f(x, y)$. Vì $\alpha$ tùy ý, vế trái không vượt quá vế phải.
:::

Đẳng thức @eq:frdl-sion là **định lý minimax Sion** [@sion1958]. Chứng minh không dùng tính Hausdorff và không dùng tính lồi địa phương. Mathlib chứng minh nó theo cùng con đường này, dưới tên `Sion.minimax'`. Cho $Y$ cũng compact. Khi đó supremum theo $y$ ở vế phải đạt được tại một $\bar y$ nào đó, và giá trị nhỏ nhất theo $x$ ở vế trái đạt được tại một $\bar x$ nào đó. Cặp này là một điểm yên ngựa: $f(\bar x, y) \le f(\bar x, \bar y) \le f(x, \bar y)$ với mọi $x \in X$ và $y \in Y$. Mathlib có kết quả này dưới tên `Sion.exists_isSaddlePointOn`. Tính nửa liên tục theo $x$ làm cho $A$ và $B$ đóng, và tính nửa liên tục theo $y$ làm cho $I$ và $J$ đóng. Trong @fig:frdl-sion, các tập mức dưới không nhảy từ $A$ sang $B$: chúng trở thành rỗng ở giữa, nơi $\min_x f(x, z_t) > \beta$.

::: figure fig:frdl-sion {fig=c17-frdl-sion width=0.95}
Trò chơi $f(x, y) = (1 - y)(x - 0.2)^2 + y (x - 0.8)^2$ trên $[0, 1]^2$, với giá trị $0.09$. (a) Các hàm $f(\cdot, 0)$ và $f(\cdot, 1)$, và mức $\beta = 0.06$. Các tập $A$ và $B$ của @lem:frdl-sion-two là các phần nằm dưới $\beta$. (b) Các tập $L_\beta(z_t)$ với $t \in [0, 1]$. Mỗi tập nằm trong $A$ hoặc trong $B$, và chúng rỗng với $0.21 < t < 0.79$.
:::

Với trò chơi hỗn hợp ở đầu mục, lấy $X = Y = [0, 1]$, với $s \in Y$ là xác suất của $y = 1$. Khoản trả $(1 - s) x^2 + s (1 - x)^2$ liên tục, lồi theo $x$ và tuyến tính theo $s$, nên định lý áp dụng được.

## Khi không có tính compact

Cho $f(x, y) = y / (x + y)$ trên $X = Y = [1, \infty)$. Hàm này liên tục và đơn điệu theo mỗi biến, do đó tựa lồi và tựa lõm theo mỗi biến. Ở đây $\sup_y f(x, y) = 1$ và $\inf_x f(x, y) = 0$, nên $\inf_x \sup_y f = 1 > 0 = \sup_y \inf_x f$. Giả thiết duy nhất không được thỏa mãn là tính compact của $X$. @exr:frdl-sion-semicontinuity cho thấy cũng không thể bỏ tính nửa liên tục.

::: check chk:frdl-minimax
Cho $f(x, y) = \lvert x - y \rvert$ trên $[0, 1]^2$. (a) Tính $\min_x \max_y f$ và $\max_y \min_x f$. (b) Cho người chơi thứ hai chọn $y = 1$ với xác suất $s$ và $y = 0$ trong trường hợp khác. Tìm giá trị của trò chơi hỗn hợp và một điểm yên ngựa.
:::
