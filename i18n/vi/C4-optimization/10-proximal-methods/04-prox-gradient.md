---
title: "Phương pháp gradient gần kề"
source: content/C4-optimization/10-proximal-methods/04-prox-gradient.md
source_hash: "4a90af28"
translator: agent
reviewed_by: ""
---

Nhiều bài toán là tổng của một hàm trơn và một hàm có góc mà toán tử gần kề của nó dễ tính. Cho
$$ F(x) = f(x) + g(x) , $$ {#eq:prox-composite}
trong đó $f \colon \mathbb{R}^n \to \mathbb{R}$ lồi và L-trơn (@def:cvxf-l-smooth), còn $g$ chính thường, lồi và đóng. Ta giả sử $F$ có một điểm cực tiểu $x^*$, và ta viết $F^* = F(x^*)$.

## Phương pháp

Tại một điểm $y$, thay $f$ bằng mô hình của nó trong @thm:cvxf-descent-lemma và giữ nguyên $g$:
$$ f(y) + \langle \nabla f(y), x - y \rangle + \frac{L}{2} \lVert x - y \rVert^2 + g(x) . $$
Hàm này nằm trên $F$, và nó bằng $F$ tại $x = y$. Biến đổi về bình phương đủ cho thấy điểm cực tiểu của nó là $\operatorname{prox}_{g/L} \big( y - \nabla f(y)/L \big)$.

::: definition def:prox-gradient-method (Phương pháp gradient gần kề)
**Phương pháp gradient gần kề** cho @eq:prox-composite bắt đầu tại $x_0$ và đặt
$$ x_{k+1} = \operatorname{prox}_{g/L} \Big( x_k - \frac{1}{L} \nabla f(x_k) \Big) , \qquad k = 0, 1, 2, \dots $$ {#eq:prox-gradient}
:::

::: lean def:prox-gradient-method
:::

Mỗi bước là một bước gradient trên $f$, gọi là bước tiến, rồi một bước gần kề trên $g$, gọi là bước lùi. Phương pháp này cũng được gọi là tách tiến-lùi [@lions1979]. Có ba trường hợp quen thuộc. Nếu $g = 0$, nó là phương pháp hạ gradient với bước $1/L$. Nếu $g = \iota_C$, @prop:prox-indicator-projection biến nó thành phương pháp gradient chiếu của Chương 6 (@def:gdes-projected-gradient). Nếu $f = 0$, nó là phương pháp điểm gần kề.

Vectơ $G_{1/L}(x) = L \big( x - \operatorname{prox}_{g/L}(x - \nabla f(x)/L) \big)$ là ánh xạ gradient của @def:gdes-gradient-mapping với $g$ thay cho $\iota_C$. Nó triệt tiêu đúng tại các điểm cực tiểu của $F$, như ta chứng minh dưới đây, và $\lVert G_{1/L}(x) \rVert$ là một phép thử dừng tự nhiên.

## Tốc độ

Phân tích dựa trên một bất đẳng thức, bản tương tự của @eq:nest-basic cho một bước gần kề.

Cho $y \in \mathbb{R}^n$, $y^+ = \operatorname{prox}_{g/L}(y - \nabla f(y)/L)$ và $d = y^+ - y$. Bổ đề giảm @eq:cvxf-descent và tính lồi của $f$ tại $y$ (@eq:cvxf-first-order) cho $f(y^+) \le f(x) + \langle \nabla f(y), y^+ - x \rangle + \frac{L}{2} \lVert d \rVert^2$ với mỗi $x$. Theo @prop:prox-characterization, $-\nabla f(y) - L d \in \partial g(y^+)$, nên $g(y^+) \le g(x) + \langle \nabla f(y) + L d, x - y^+ \rangle$. Cộng hai cận này. Các số hạng chứa $\nabla f(y)$ triệt tiêu nhau, và $\langle d, x - y^+ \rangle = \langle d, x - y \rangle - \lVert d \rVert^2$. Vậy với mọi $x$
$$ F(x) - F(y^+) \ge \frac{L}{2} \lVert y^+ - y \rVert^2 + L \langle y^+ - y, y - x \rangle . $$ {#eq:prox-basic}
Các điểm bất động của @eq:prox-gradient là các điểm cực tiểu của $F$. Nếu $y^+ = y$, thì @eq:prox-basic nói rằng $F(x) \ge F(y)$ với mọi $x$. Nếu $y$ cực tiểu hóa $F$, thì @eq:prox-basic với $x = y$ cho $0 \ge F(y) - F(y^+) \ge \frac{L}{2} \lVert y^+ - y \rVert^2$, nên $y^+ = y$.

Nếu $f$ còn lồi mạnh với hằng số $\mu$ (@def:cvxf-strongly-convex), cận lồi có thêm số hạng $\frac{\mu}{2} \lVert x - y \rVert^2$, và vế phải của @eq:prox-basic cũng vậy.

::: theorem thm:prox-gradient-rate (Tốc độ của phương pháp gradient gần kề) {lean="none: Mathlib không có tốc độ hội tụ cho phương pháp gradient gần kề"}
Cho $f$ lồi và L-trơn, cho $g$ chính thường, lồi và đóng, và cho $x^*$ cực tiểu hóa $F = f + g$. Chạy @eq:prox-gradient từ $x_0 \in \operatorname{dom} g$.

1. Các giá trị $F(x_k)$ không tăng, và với $k \ge 1$
$$ F(x_k) - F^* \le \frac{L \lVert x_0 - x^* \rVert^2}{2k} . $$ {#eq:prox-gradient-rate}
2. Nếu $f$ còn lồi mạnh với hằng số $\mu$, thì $\lVert x_k - x^* \rVert^2 \le (1 - \mu/L)^k \lVert x_0 - x^* \rVert^2$.
:::

Kế hoạch chứng minh đi theo @thm:gdes-projected-rate với toán tử gần kề thay cho phép chiếu, và @exr:prox-gradient-rate-proof yêu cầu các chi tiết.

1. Áp dụng @eq:prox-basic với $y = x_j$, để $y^+ = x_{j+1}$. Với $x = x_j$ nó cho $F(x_j) - F(x_{j+1}) \ge \frac{L}{2} \lVert x_{j+1} - x_j \rVert^2$, nên các giá trị không tăng.
2. Với $x = x^*$, biến đổi về bình phương đủ: $\frac{L}{2} \lVert d \rVert^2 + L \langle d, x_j - x^* \rangle = \frac{L}{2} \big( \lVert x_{j+1} - x^* \rVert^2 - \lVert x_j - x^* \rVert^2 \big)$. Lấy tổng theo $j < k$. Các khoảng cách triệt tiêu trong tổng, và các giá trị đơn điệu cho $k (F(x_k) - F^*) \le \sum_{j=1}^k (F(x_j) - F^*)$.
3. Dưới giả thiết lồi mạnh, cùng bước đó với số hạng thêm $\frac{\mu}{2} \lVert x_j - x^* \rVert^2$ và $F^* \le F(x_{j+1})$ cho $\lVert x_{j+1} - x^* \rVert^2 \le (1 - \mu/L) \lVert x_j - x^* \rVert^2$.

Các tốc độ này là tốc độ của phương pháp hạ gradient trên một hàm trơn (@thm:gdes-convex-rate, @thm:gdes-strong-rate). Các góc của $g$ không tốn gì, vì phương pháp không bao giờ lấy gradient của $g$.

## Lasso

Ví dụ mở đầu ở dạng phạt là bài toán đã làm cho các phương pháp gần kề trở nên phổ biến.

::: definition def:prox-lasso (Lasso)
Cho $A$ là một ma trận cỡ $m \times n$, $b \in \mathbb{R}^m$ và $\lambda > 0$. **Lasso** là bài toán
$$ \text{minimize} \quad F(x) = \frac12 \lVert Ax - b \rVert^2 + \lambda \lVert x \rVert_1 . $$ {#eq:prox-lasso}
:::

::: lean def:prox-lasso
:::

R. Tibshirani đề xuất nó năm 1996 [@tibshirani1996]. Chương 4 viết trọng số của nó là $\tau$ và suy ra bài toán đối ngẫu của nó @eq:ldual-lasso-dual. Ở đây $f(x) = \frac12 \lVert Ax - b \rVert^2$ có gradient $A^{\mathsf T}(Ax - b)$ và hằng số $L = \lVert A \rVert^2$, trị riêng lớn nhất của $A^{\mathsf T} A$. Theo @prop:prox-soft-thresholding, bước @eq:prox-gradient là
$$ x_{k+1} = S_{\lambda/L} \Big( x_k - \frac{1}{L} A^{\mathsf T} (A x_k - b) \Big) . $$ {#eq:prox-ista}
Đây là ISTA, thuật toán co rút và lấy ngưỡng lặp (iterative shrinkage-thresholding algorithm). I. Daubechies và các đồng tác giả đã chứng minh sự hội tụ của nó năm 2004 [@daubechies2004]. Một bước tốn một tích với $A$ và một tích với $A^{\mathsf T}$, khoảng $4mn$ phép toán.

Với $A = I$ ta có $L = 1$, và một bước từ bất kỳ $x_0$ nào cho $x_1 = S_\lambda(x_0 - (x_0 - b)) = S_\lambda(b)$, nghiệm chính xác. Chẳng hạn, $\frac12 (x - 3)^2 + \lvert x \rvert$ có điểm cực tiểu $S_1(3) = 2$.

::: proposition prop:prox-lasso-zero (Khi nào lasso trả về không)
Điểm $x = 0$ giải @eq:prox-lasso khi và chỉ khi $\lambda \ge \lambda_{\max} = \lVert A^{\mathsf T} b \rVert_\infty$.
:::

::: proof
Các điểm cực tiểu của $F$ là các điểm bất động của @eq:prox-gradient, như ta đã chứng minh sau @eq:prox-basic. Vậy $0$ là một nghiệm đúng khi bước @eq:prox-ista đưa $0$ về $0$, tức là $S_{\lambda/L}(A^{\mathsf T} b / L) = 0$. Theo @eq:prox-soft điều này nói rằng $\lvert (A^{\mathsf T} b)_i \rvert / L \le \lambda / L$ với mỗi $i$.
:::

::: lean prop:prox-lasso-zero
:::

Chương 4 đã tìm ra cùng con số này từ bài toán đối ngẫu. Việc tìm $\lambda$ bắt đầu từ đó.

## Tìm kiếm quay lui

Hằng số $L$ có thể chưa biết, hoặc lớn hơn độ cong gần nghiệm. Tìm kiếm quay lui tìm một bước dùng được, bằng phép thử của @alg:gdes-backtracking áp dụng cho mô hình.

::: algorithm alg:prox-ista (Phương pháp gradient gần kề với tìm kiếm quay lui) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và gradient của nó, toán tử $\operatorname{prox}_{\lambda g}$, một điểm xuất phát $x_0$, một giá trị đoán đầu $L_0 > 0$, một hệ số $\eta > 1$ và một số bước $n$.
1. đặt $x = x_0$ và $L = L_0$
2. với $k = 0, 1, \dots, n - 1$:
3. | đặt $z = \operatorname{prox}_{g/L}(x - \nabla f(x)/L)$
4. | trong khi $f(z) > f(x) + \langle \nabla f(x), z - x \rangle + \frac{L}{2} \lVert z - x \rVert^2$:
5. | | đặt $L = \eta L$ và $z = \operatorname{prox}_{g/L}(x - \nabla f(x)/L)$
6. | đặt $x = z$
7. trả về $x$
:::

Phép thử ở dòng 4 là bổ đề giảm tại điểm mới, sự kiện duy nhất về $L$ mà chứng minh của @eq:prox-basic dùng đến. Vậy @thm:prox-gradient-rate đúng với $\max(L_0, \eta L)$ thay cho $L$. Phép thử được thỏa ngay khi $L$ đạt tới hằng số thật, nên $L$ tăng nhiều nhất $\lceil \log_\eta (L / L_0) \rceil$ lần. Với lasso, phép thử là $\lVert A d \rVert^2 \le L \lVert d \rVert^2$ với $d = z - x$, và hàm `ISTABacktrack` tính nó mà không phải trừ hai giá trị gần nhau của $f$:

```go file=examples/C4/proximal/proximal.go region=backtrack
z := p.proxStep(x, L)
d := make([]float64, len(x))
for i := range d {
    d[i] = z[i] - x[i]
}
tr.Evals++
// f(z) ≤ f(x) + ⟨∇f(x), d⟩ + (L/2)‖d‖² is ‖Ad‖² ≤ L‖d‖² for f = ½‖Ax − b‖², with no cancellation
if Ad := MulVec(p.A, d); Dot(Ad, Ad) <= L*Dot(d, d) {
    x = z
    break
}
L *= eta
```

Trên lasso của @sec:prox-fista, với $L = \lVert A \rVert^2 = 2.84047$, ISTA với bước cố định $1/L$ cần $602$ bước để đưa $F(x_k) - F^*$ xuống dưới $10^{-6}$. Tìm kiếm quay lui từ $L_0 = 1$ với $\eta = 2$ dừng ở $L = 2$ và cần $423$ bước (`TestLassoCounts`). Bước $1/2$, dài hơn, vẫn vượt qua phép thử vì độ cong của $f$ dọc theo các bước $d$ nhỏ hơn $\lVert A \rVert^2$.

## Đường đi lasso

Trong thực hành ta giải lasso với nhiều giá trị của $\lambda$ và chọn một giá trị theo độ khớp của nó với dữ liệu mới (@sec:prox-link-p2). Mỗi lần giải bắt đầu từ nghiệm trước đó, gọi là khởi động ấm.

::: algorithm alg:prox-lasso-path (Đường đi lasso) {lean="none: thủ tục làm việc với các số dấu phẩy động và một dung sai, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $A$, $b$, một số lượng trọng số $N$, một tỉ số $\theta \in (0, 1)$, một dung sai $\varepsilon$.
1. đặt $\lambda_{\max} = \lVert A^{\mathsf T} b \rVert_\infty$, $L = \lVert A \rVert^2$ và $x = 0$
2. với $j = 0, 1, \dots, N$:
3. | đặt $\lambda = \lambda_{\max} \theta^j$
4. | từ $x$, chạy FISTA với khởi động lại (@alg:prox-fista) trên @eq:prox-lasso với giá trị $\lambda$ này cho đến khi $x$ thay đổi ít hơn $\varepsilon$
5. | ghi lại $x_j = x$
6. trả về $x_0, x_1, \dots, x_N$
:::

Hàm `LassoPath` chạy bộ giải theo từng khối $50$ bước:

```go file=examples/C4/proximal/proximal.go region=path
tr := FISTA(p, x, L, 50, true) // 50 steps from the warm start
done := Dist(tr.X, x) <= tol
x = tr.X
```

@fig:prox-lasso-path theo dõi đường đi của một bài toán với $30$ phương trình và $8$ biến, $b = A x^\circ + 0.01 e$, trong đó $x^\circ = (1, 0, -1, 0, 1, 0, -1, 0)$. Ở đây $\lambda_{\max} = 0.3463747$, đạt tại phần tử $6$ của $A^{\mathsf T} b$ (ta đếm từ $0$). Vậy $x_6$ là phần tử đầu tiên rời khỏi $0$, như @prop:prox-lasso-zero dự đoán.

::: figure fig:prox-lasso-path {fig=c4-prox-lasso-path width=0.8}
Đường đi lasso của một bài toán với $30$ phương trình và $8$ biến: các phần tử của nghiệm theo $\lambda$ từ $\lambda_{\max}$ xuống $\lambda_{\max}/100$, trên thang lôgarit. Với $\lambda = \lambda_{\max} 10^{-j/40}$, phần tử $x_6$ rời khỏi $0$ tại $j = 1$, rồi $x_0$ và $x_2$ tại $j = 2$ và $x_4$ tại $j = 9$. Hai phần tử $x_1$ và $x_5$ bằng $0$ trong $x^\circ$ chỉ đi vào tại $j = 58$ và $j = 65$ (màu nhạt). Các phần tử $x_3$ và $x_7$ vẫn bằng $0$. Tại $\lambda_{\max}/100$ nghiệm cách $x^\circ$ một khoảng $0.0533$.
:::

Bốn phần tử khác không trong $x^\circ$ đi vào trước, sớm hơn hẳn các phần tử khác. Lasso đã tìm ra giá của $x^\circ$ từ $30$ phương trình có nhiễu.

Bài toán đối ngẫu của Chương 4 cho một phép thử dừng. Với mọi $x$, điểm $y = r \min(1, \lambda / \lVert A^{\mathsf T} r \rVert_\infty)$ với $r = b - Ax$ là chấp nhận được cho @eq:ldual-lasso-dual với $\tau = \lambda$. Theo @thm:ldual-fenchel khe $F(x) - \langle b, y \rangle + \frac12 \lVert y \rVert^2$ là cận trên của $F(x) - F^*$ và tiến tới $0$.

::: check chk:prox-gradient
Cho $A$ là ma trận đường chéo cỡ $2 \times 2$ với các phần tử $1$ và $2$, $b = (3, 2)$ và $\lambda = 1$. Tìm $L$ và $\lambda_{\max}$. Chạy hai bước của @eq:prox-ista từ $x_0 = 0$. Chứng tỏ rằng phần tử thứ hai đúng chính xác sau một bước, và sai số của phần tử thứ nhất giảm theo hệ số $\frac34$ ở mỗi bước.
:::
