---
title: "Đường trung tâm"
source: content/C17-convex-analysis/12-path-following/02-pfol-path.md
source_hash: "237438ed"
translator: agent
reviewed_by: ""
---

Trong mục này và hai mục sau, $Q$ là một tập lồi đóng bị chặn trong $\mathbb{R}^n$ có phần trong khác rỗng. Cho $\varphi$ là một hàm chắn tự tương hợp với tham số $\nu$ trên $\operatorname{int} Q$, tập mở mà @def:scbr-barrier gọi là $Q$. Vậy $\varphi$ là một [[self-concordant-function|hàm tự tương hợp]] trên $\operatorname{int} Q$, và $\varphi(x_k) \to +\infty$ với mọi dãy trong $\operatorname{int} Q$ hội tụ đến một điểm của biên. Ta muốn cực tiểu hóa $\langle c, x \rangle$ trên $Q$ với một vectơ $c \ne 0$, và ta viết $c^*$ cho giá trị nhỏ nhất. Bài toán của @sec:pfol-opening là trường hợp $c = (-3, -2)$, với hàm chắn lôgarit của năm hàng và $\nu = 5$.

## Chuẩn địa phương và độ giảm Newton

Chuẩn địa phương của $h$ tại $x \in \operatorname{int} Q$ là $\lVert h \rVert_x = \langle \varphi''(x) h, h \rangle^{1/2}$ (@def:scbr-local-norm), và chuẩn đối ngẫu của một vectơ $s$ là $\lVert s \rVert_x^* = \langle s, \varphi''(x)^{-1} s \rangle^{1/2}$. Bất đẳng thức Cauchy-Schwarz cho tích vô hướng của $\varphi''(x)$ cho $\lvert \langle s, h \rangle \rvert \le \lVert s \rVert_x^* \lVert h \rVert_x$. Trong ngôn ngữ này, bất đẳng thức của hàm chắn ở @def:scbr-barrier nói rằng $\lVert \varphi'(x) \rVert_x^* \le \sqrt{\nu}$. Với $t \ge 0$ đặt
$$ f_t(x) = t \langle c, x \rangle + \varphi(x) , \qquad \lambda_t(x) = \lVert t c + \varphi'(x) \rVert_x^* . $$ {#eq:pfol-ft}
Số $\lambda_t(x)$ là [[newton-decrement|độ giảm Newton]] của $f_t$ tại $x$ (@def:qnwt-decrement). Một số hạng tuyến tính không làm thay đổi đạo hàm cấp hai và đạo hàm cấp ba, nên $f_t$ tự tương hợp với cùng các chuẩn địa phương như $\varphi$. Nó cũng đóng: nó tiến tới $+\infty$ tại biên, vì $t \langle c, x \rangle$ bị chặn trên $Q$.

Các công thức này cần $\varphi''(x)$ khả nghịch. Với $Q$ bị chặn thì điều này luôn đúng.

::: lemma lem:pfol-distance (Ma trận Hesse xác định dương, và khoảng cách đến một điểm cực tiểu) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $Q$ và $\varphi$ như trên. (a) $\varphi''(x)$ xác định dương với mọi $x \in \operatorname{int} Q$. (b) Giả sử $g(x) = \langle d, x \rangle + \varphi(x)$ có một điểm cực tiểu $x^*$ trong $\operatorname{int} Q$. Nếu $\lambda = \lVert d + \varphi'(x) \rVert_x^* < 1$ thì $\lVert x - x^* \rVert_x \le \lambda / (1 - \lambda)$.
:::

::: proof
(a) Đây là một phần của @thm:scbr-centre.

(b) Đặt $r = \lVert x^* - x \rVert_x$. Vì $\varphi'(x^*) = -d$, phần 3 của @thm:scbr-dikin cho
$$ - \langle d + \varphi'(x), x^* - x \rangle = \langle \varphi'(x^*) - \varphi'(x), x^* - x \rangle \ge \frac{r^2}{1 + r} . $$
Vế trái không lớn hơn $\lVert d + \varphi'(x) \rVert_x^* \lVert x^* - x \rVert_x = \lambda r$. Vậy $r \le \lambda (1 + r)$, và từ đó $r \le \lambda / (1 - \lambda)$.
:::

Theo (a), $f_t$ không suy biến, nên @thm:scbr-newton áp dụng được cho các bước Newton của nó.

## Đường đi

::: definition def:pfol-central-path (Đường trung tâm) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Với $t > 0$, điểm $x(t)$ là điểm cực tiểu của $f_t$ trên $\operatorname{int} Q$. Đường cong $t \mapsto x(t)$ là [[central-path|đường trung tâm]] của bài toán $\min \{ \langle c, x \rangle : x \in Q \}$ ứng với hàm chắn $\varphi$. Điểm cực tiểu $x_F$ của $\varphi$, tâm giải tích của $Q$, là điểm của đường ứng với $t = 0$.
:::

Điểm cực tiểu tồn tại và duy nhất. Hàm $f_t$ liên tục trên $\operatorname{int} Q$ và tiến tới $+\infty$ tại biên, còn $t \langle c, x \rangle$ vẫn bị chặn trên tập bị chặn $Q$. Vậy một tập mức dưới $\{ f_t \le f_t(x_0) \}$ là đóng và bị chặn, và $f_t$ đạt giá trị nhỏ nhất trên đó. Theo @lem:pfol-distance (a), hàm $f_t$ lồi ngặt, nên điểm cực tiểu là duy nhất. Nó là nghiệm của
$$ t c + \varphi'(x(t)) = 0 . $$ {#eq:pfol-centrality}
Vì $\varphi''(x(t))$ khả nghịch, định lý hàm ẩn cho thấy $t \mapsto x(t)$ trơn, với $x'(t) = - \varphi''(x(t))^{-1} c$.

Phương trình @eq:pfol-centrality và tính nửa bị chặn của $\varphi$ cho ngay một cận cho khe. Lấy $y \in \operatorname{int} Q$. Theo @prop:scbr-semiboundedness, $\langle \varphi'(x(t)), y - x(t) \rangle \le \nu$, tức là $- t \langle c, y - x(t) \rangle \le \nu$. Vậy $\langle c, x(t) \rangle \le \langle c, y \rangle + \nu/t$. Phần trong của $Q$ trù mật trong $Q$, nên cận dưới đúng theo $y$ là $c^*$:
$$ \langle c, x(t) \rangle - c^* \le \frac{\nu}{t} . $$ {#eq:pfol-path-gap}
Với bài toán quy hoạch của cuốn sách, đây là cận $5/t$ của @tbl:pfol-volume.

Một phương pháp không bao giờ nằm đúng trên đường. Nó chỉ biết rằng độ giảm Newton nhỏ. Kết quả tiếp theo cho thấy điều này gần tốt bằng việc nằm đúng trên đường.

::: proposition prop:pfol-gap (Khe gần đường) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $t > 0$ và $x \in \operatorname{int} Q$ với $\lambda_t(x) \le \beta < 1$. Khi đó
$$ \langle c, x \rangle - c^* \le \frac{1}{t} \Big( \nu + \frac{(\beta + \sqrt{\nu}) \beta}{1 - \beta} \Big) . $$
Với $\beta = 1/9$, biểu thức trong ngoặc là $\nu + (1 + 9 \sqrt{\nu})/72$, và nó không lớn hơn $\frac{41}{36} \nu$.
:::

::: proof
Viết $\langle c, x \rangle - c^* = \langle c, x - x(t) \rangle + (\langle c, x(t) \rangle - c^*)$. Số hạng thứ hai không lớn hơn $\nu/t$ theo @eq:pfol-path-gap. Với số hạng thứ nhất, $t c = (t c + \varphi'(x)) - \varphi'(x)$, nên $\lVert t c \rVert_x^* \le \lambda_t(x) + \sqrt{\nu} \le \beta + \sqrt{\nu}$ theo bất đẳng thức của hàm chắn. Áp dụng @lem:pfol-distance (b) cho $g = f_t$, $d = t c$ và $x^* = x(t)$: ta được $\lVert x - x(t) \rVert_x \le \beta/(1 - \beta)$. Do đó
$$ t \langle c, x - x(t) \rangle \le \lVert t c \rVert_x^* \, \lVert x - x(t) \rVert_x \le \frac{(\beta + \sqrt{\nu}) \beta}{1 - \beta} . $$
Với $\beta = 1/9$, số hạng cuối là $(1/9 + \sqrt{\nu})/8 = (1 + 9\sqrt{\nu})/72$. Vì $\nu \ge 1$ với mọi hàm chắn (@prop:scbr-lower-bound), ta có $1 + 9 \sqrt{\nu} \le 10 \nu$, và $10/72 \le 5/36$.
:::

::: example ex:pfol-disk (Đường đi trong một hình tròn)
Cực tiểu hóa $x_1 + x_2$ trên hình tròn đơn vị, với $\varphi(x) = - \log(1 - \lvert x \rvert^2)$. Hàm này tự tương hợp, vì nó là hàm chắn của nón Lorentz (@prop:scbr-standard-cones) trên mặt phẳng afin gồm các điểm $(x, 1)$, và một phép thế afin giữ tính tự tương hợp (@prop:ipm-self-concordant-calculus). Tham số của nó là $1$. Đặt $q = 1 - \lvert x \rvert^2$. Khi đó $\langle \varphi'(x), h \rangle = 2 \langle x, h \rangle / q$ và $\langle \varphi''(x) h, h \rangle = 2 \lvert h \rvert^2 / q + 4 \langle x, h \rangle^2 / q^2 \ge \langle \varphi'(x), h \rangle^2$.

Do tính đối xứng, $x(t) = -a (1, 1)$ với $a > 0$, và @eq:pfol-centrality nói rằng $t = 2a / (1 - 2 a^2)$. Vậy
$$ x(t) = - \frac{\sqrt{1 + 2 t^2} - 1}{2 t} (1, 1) , \qquad \langle c, x(t) \rangle - c^* = \sqrt{2} - \frac{\sqrt{1 + 2 t^2} - 1}{t} . $$
Vì $\sqrt{1 + 2 t^2} \ge \sqrt2 \, t$, khe không lớn hơn $1/t = \nu/t$, và với $t$ lớn nó bằng $1/t - 1/(2\sqrt2 \, t^2) + O(t^{-3})$. Vậy ở đây cận @eq:pfol-path-gap là chặt, sai khác một số hạng cấp $t^{-2}$. Tại $t = 100$ khe bằng $0.009965$.
:::

::: check chk:pfol-path
(a) Với $Q = [0, 1]$, $\varphi(x) = - \log x - \log(1 - x)$ và $c = 1$, hãy tìm $x(t)$ và kiểm tra rằng $x(t) \le 2/t$. (b) Trong @prop:pfol-gap lấy $\nu = 100$ và $\beta = 1/9$. Cận lớn hơn $\nu/t$ theo hệ số nào? (c) Trên nửa mặt phẳng $x_1 \ge 0$ của $\mathbb{R}^2$, hàm $- \log x_1$ là một hàm chắn với $\nu = 1$, nhưng ma trận Hesse của nó suy biến. Giả thiết nào của @lem:pfol-distance (a) không thỏa mãn, và $\varphi$ có dáng điệu thế nào trên một đường thẳng trong nửa mặt phẳng?
:::
