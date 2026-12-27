---
title: Ổn định thuận, ngược và hỗn hợp
source: content/C3-numerical-linear-algebra/02-backward-stability/04-bks-stability.md
source_hash: "cbc4763d"
translator: agent
reviewed_by: ""
---

Một thuật toán tính $\hat{y}$ thay cho $y = f(x)$. C1 đã đo kết quả theo hai cách (@def:flp-forward-backward). Sai số thuận so sánh $\hat{y}$ với $y$. Sai số ngược là thay đổi tương đối nhỏ nhất $\Delta x$ của dữ liệu với $f(x + \Delta x) = \hat{y}$. A2 gọi một thuật toán là ổn định ngược khi thay đổi này không quá $c u \lVert x \rVert$ với mọi $x$, với một hằng số $c$ phụ thuộc vào cỡ của bài toán nhưng không phụ thuộc vào $x$ (@def:nla-backward-stable). @fig:bks-backward-forward ở phần mở đầu của chương vẽ hai sai số này.

## Ba loại ổn định

Tính ổn định ngược là một đòi hỏi mạnh, và một số thuật toán tốt không đáp ứng được nó. Tích ma trận của @sec:bks-products là một trong số đó, như @prop:bks-outer-product cho thấy. Hai khái niệm yếu hơn bao gồm những thuật toán như vậy.

::: definition def:bks-mixed-stable (Ổn định thuận và ổn định hỗn hợp) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Cho một thuật toán tính $\hat{y}$ cho $y = f(x)$, và cho $\kappa_f(x)$ là số điều kiện tương đối của $f$ tại $x$ (@def:flp-condition-number).

1. Thuật toán là **ổn định thuận** nếu $\lVert \hat{y} - y \rVert \le c \, \kappa_f(x) \, u \lVert y \rVert$ với mọi $x$.
2. Thuật toán là **ổn định hỗn hợp thuận ngược** nếu với mọi $x$
$$ \hat{y} + \Delta y = f(x + \Delta x) , \qquad \lVert \Delta y \rVert \le c u \lVert y \rVert , \quad \lVert \Delta x \rVert \le c u \lVert x \rVert . $$ {#eq:bks-mixed}

Ở đây $c$ phụ thuộc vào cỡ của bài toán nhưng không phụ thuộc vào $x$.
:::

Vậy một thuật toán [[forward-stability|ổn định thuận]] có sai số thuận mà một thuật toán ổn định ngược sẽ có, nhưng không có sai số ngược. Một thuật toán [[mixed-stability|ổn định hỗn hợp thuận ngược]] cho câu trả lời gần đúng với dữ liệu gần đúng. Tính ổn định ngược là trường hợp $\Delta y = 0$ của tính ổn định hỗn hợp, và định lý tiếp theo cho thấy tính ổn định hỗn hợp kéo theo tính ổn định thuận khi $\kappa_f(x) \ge 1$. Hầu hết các thuật toán của tập sách này là ổn định ngược, và khi đó việc phân tích gồm hai bước: tìm sai số ngược, và nhân nó với số điều kiện.

## Từ sai số ngược tới sai số thuận

C1 đã chứng minh quy tắc “sai số thuận ≤ số điều kiện × sai số ngược” cho một hàm một biến (@thm:flp-forward-backward). Đây là dạng cho dữ liệu trong $\mathbb{R}^n$ và kết quả trong $\mathbb{R}^m$, với các chuẩn bất kỳ trên hai không gian.

::: theorem thm:bks-forward-from-backward (Sai số thuận từ sai số ngược) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Cho $f$ ánh xạ một lân cận của $x \ne 0$ trong $\mathbb{R}^n$ vào $\mathbb{R}^m$, với $f(x) \ne 0$ và có đạo hàm cấp hai liên tục. Cho $J$ là ma trận Jacobi của nó tại $x$ và
$$ \kappa = \frac{\lVert J \rVert \, \lVert x \rVert}{\lVert f(x) \rVert} , $$ {#eq:bks-kappa-jacobian}
với chuẩn toán tử của $J$. Nếu $\hat{y} + \Delta y = f(x + \Delta x)$ với $\lVert \Delta x \rVert \le \varepsilon \lVert x \rVert$ và $\lVert \Delta y \rVert \le \varepsilon' \lVert y \rVert$, thì có một hằng số $C$, phụ thuộc vào $f$ và $x$, sao cho với $\varepsilon$ đủ nhỏ
$$ \frac{\lVert \hat{y} - y \rVert}{\lVert y \rVert} \le \kappa \, \varepsilon + \varepsilon' + C \varepsilon^2 . $$ {#eq:bks-forward-from-backward}
:::

::: proof
Theo định lý Taylor với phần dư, có một hình cầu quanh $x$ và một hằng số $K$ sao cho $\lVert f(x + h) - f(x) - J h \rVert \le K \lVert h \rVert^2$ với $x + h$ trong hình cầu. Với $\varepsilon$ nhỏ, điểm $x + \Delta x$ nằm trong hình cầu. Khi đó
$$ \lVert \hat{y} - y \rVert \le \lVert f(x + \Delta x) - f(x) \rVert + \lVert \Delta y \rVert \le \lVert J \rVert \, \lVert \Delta x \rVert + K \lVert \Delta x \rVert^2 + \varepsilon' \lVert y \rVert . $$
Thay $\lVert \Delta x \rVert \le \varepsilon \lVert x \rVert$ vào và chia cho $\lVert y \rVert = \lVert f(x) \rVert$. Điều này cho @eq:bks-forward-from-backward với $C = K \lVert x \rVert^2 / \lVert f(x) \rVert$.
:::

Số $\kappa$ của @eq:bks-kappa-jacobian là số điều kiện tương đối của $f$ tại $x$ với các chuẩn đã chọn. Với $f(b) = A^{-1} b$, nó bằng $\lVert A^{-1} \rVert \, \lVert b \rVert / \lVert A^{-1} b \rVert$, số của @prop:cond-matvec. Với $\Delta y = 0$, định lý là quy tắc kinh nghiệm của A2 (@eq:nla-rule). Với $\Delta y \ne 0$, nó cho thấy một thuật toán ổn định hỗn hợp là ổn định thuận với một hằng số khoảng $2c$ tới bậc nhất theo $u$, miễn là $\kappa \ge 1$.

## Tích ngoài

Tích ngoài $A = x y^{\mathsf T}$ của hai vectơ cần một phép nhân cho mỗi phần tử, nên $\hat{a}_{ij} = x_i y_j (1 + \delta_{ij})$ với $\lvert \delta_{ij} \rvert \le u$. Đây là một sai số nhỏ ở mỗi phần tử. Thế nhưng thuật toán không ổn định ngược, vì một lý do về cấu trúc.

::: proposition prop:bks-outer-product (Tích ngoài không ổn định ngược) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Tích ngoài tính được thỏa $\lvert \hat{A} - x y^{\mathsf T} \rvert \le u \lvert x \rvert \, \lvert y \rvert^{\mathsf T}$, nên nó ổn định thuận và ổn định hỗn hợp. Nói chung $\hat{A}$ không có hạng một, và khi đó không có vectơ $\Delta x$ và $\Delta y$ nào với $\hat{A} = (x + \Delta x)(y + \Delta y)^{\mathsf T}$.
:::

::: proof
Khẳng định thứ nhất là $\lvert \hat{a}_{ij} - x_i y_j \rvert = \lvert \delta_{ij} \rvert \, \lvert x_i y_j \rvert$. Nó cho @eq:bks-mixed với $\Delta x = 0$, và với ma trận $E = x y^{\mathsf T} - \hat{A}$ trong vai trò của nhiễu đầu ra $\Delta y$. Với khẳng định thứ hai, lấy độ chính xác kép và $x = y = (1, a)$ với $a = 1 + 2^{-52}$. Khi đó $a^2 = 1 + 2^{-51} + 2^{-104}$, số này được làm tròn thành $1 + 2^{-51}$. Ba tích còn lại là chính xác, nên
$$ \hat{A} = \begin{bmatrix} 1 & a \\ a & 1 + 2^{-51} \end{bmatrix} , \qquad \det \hat{A} = 1 + 2^{-51} - a^2 = -2^{-104} \ne 0 . $$
Một ma trận $(x + \Delta x)(y + \Delta y)^{\mathsf T}$ có hạng nhiều nhất là một, và do đó có định thức 0 khi nó cỡ $2 \times 2$. Vậy $\hat{A}$ không có dạng này.
:::

Phép thử `TestOuterProduct` tính $\hat{A}$ này và định thức $-2^{-104}$ của nó trong số học chính xác. Cùng lập luận ấy áp dụng cho tích ma trận: $\hat{C}$ gần $AB$ theo từng phần tử, nhưng nói chung $\hat{C} \ne (A + \Delta A)(B + \Delta B)$ với $\Delta A$ và $\Delta B$ nhỏ khi $AB$ có hạng thấp. Vậy @thm:bks-matmul là một cận thuận, và nó tốt đúng như tính điều kiện của tích cho phép.

::: check chk:bks-stability
1. Với $f(x) = x_1 - x_2$ trên $\mathbb{R}^2$ với chuẩn $\infty$, hãy tính $\kappa$ của @eq:bks-kappa-jacobian tại $x = (1, 1 - 10^{-6})$.
2. Tổng tính được $\operatorname{fl}(x_1 + x_2) = (x_1 + x_2)(1 + \delta)$ là ổn định ngược. Hãy viết nó dưới dạng $f(x + \Delta x)$, và chặn sai số thuận của nó bằng @thm:bks-forward-from-backward.
3. Ma trận $\hat{A}$ tính được trong chứng minh của @prop:bks-outer-product có khả nghịch không? Điều đó nói gì về khoảng cách của nó tới các ma trận hạng một?
:::
