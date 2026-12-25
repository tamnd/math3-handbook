---
title: "Các bài toán giải mẫu"
source: content/C4-optimization/03-optimality-kkt/07-kkt-worked.md
source_hash: "a109a6d6"
translator: agent
reviewed_by: ""
---

Mục này giải bốn bài toán bằng các điều kiện KKT. Mỗi lần, một phỏng đoán về tập tích cực biến các điều kiện thành các phương trình, và dấu của các nhân tử xác nhận hoặc bác bỏ phỏng đoán đó. Trong mỗi bài toán, $f$ lồi, nên theo @thm:kkt-sufficient một điểm KKT là một điểm cực tiểu toàn cục. Chứng minh của định lý đó chỉ dùng $f$ trên một tập mở lồi chứa tập chấp nhận được, nên $f$ có thể là một lôgarit chỉ xác định ở đó.

## Điểm gần nhất của một tập đa diện

Tìm điểm của tam giác $x \ge 0$, $y \ge 0$, $x + y \le 1$ gần $z = (3, -1)$ nhất. Cực tiểu hóa $f(x, y) = \frac12 (x - 3)^2 + \frac12 (y + 1)^2$ với ràng buộc $g_1 = -x \le 0$, $g_2 = -y \le 0$ và $g_3 = x + y - 1 \le 0$. Chính điểm $z$ vi phạm $g_2$ và $g_3$. Thử tập tích cực $\{2, 3\}$: khi đó $y = 0$ và $x = 1$, và điều kiện dừng thành
$$ (1 - 3, \ 0 + 1) + \lambda_2 (0, -1) + \lambda_3 (1, 1) = 0 , $$
nên $\lambda_3 = 2$ và $\lambda_2 = 3$. Cả hai đều dương, nên $(1, 0)$ là điểm gần nhất. Các phỏng đoán khác thất bại. Với $\{1, 2\}$, điểm $(0, 0)$ cần $\lambda_1 = -3$, và với phỏng đoán $\{3\}$, điểm $(2.5, -1.5)$ không chấp nhận được.

Với một hàm mục tiêu bậc hai lồi và các ràng buộc tuyến tính, mỗi phỏng đoán cho một hệ tuyến tính. Thuật toán sau lần lượt thử mọi phỏng đoán.

::: algorithm alg:kkt-active-set-qp (Một phương pháp tập tích cực bằng liệt kê) {lean="none: thủ tục giải các hệ tuyến tính với số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
1. với mỗi tập con $W$ của các bất đẳng thức, theo thứ tự kích thước:
2. | giải $Qx + c + \sum_{i \in W} \lambda_i a_i + E^{\mathsf T} \nu = 0$, $a_i^{\mathsf T} x = b_i$ với $i \in W$, $Ex = d$
3. | nếu hệ suy biến: chuyển sang $W$ tiếp theo
4. | nếu $a_i^{\mathsf T} x \le b_i$ với mọi $i$ và $\lambda_i \ge 0$ với $i \in W$: trả về $x, \lambda, \nu$
5. trả về "không có điểm KKT"
:::

Ở đây bài toán là "cực tiểu hóa $\frac12 x^{\mathsf T} Q x + c^{\mathsf T} x$ với ràng buộc $a_i^{\mathsf T} x \le b_i$ và $Ex = d$", với $Q$ nửa xác định dương, và $\lambda_i = 0$ với $i \notin W$. Điểm được trả về thỏa mãn @eq:kkt-conditions, nên nó là một điểm cực tiểu. Hàm `ActiveSet` chạy vòng lặp, và `solveKKT` giải bước 2 bằng phép khử Gauss có chọn phần tử trụ. Với $m$ bất đẳng thức có $2^m$ tập con, nên phương pháp chỉ phù hợp với các bài toán nhỏ. Thay vào đó, phương pháp đơn hình của Chương 5 đi từ một tập tích cực sang một tập kề nó. Phép kiểm thử `TestActiveSetCorner` tìm ra $(1, 0)$ và các nhân tử $(0, 3, 2)$.

Bây giờ cho $Q$ xác định dương, cho các hàng của $E$ độc lập tuyến tính, và cho bài toán chấp nhận được. Với các ràng buộc tuyến tính, $\mathcal{F}(x) = T_S(x)$, vì $x + td \in S$ với $d \in \mathcal{F}(x)$ và $t \ge 0$ nhỏ. Vậy các bước 1 đến 3 của chứng minh @thm:kkt-licq cho các nhân tử tại điểm cực tiểu. Chiếu phương trình dừng lên phần bù trực giao của các hàng của $E$, và áp dụng @lem:cvxs-caratheodory-cone. Điều này cho các nhân tử có tập $W$ các $\lambda_i$ dương làm cho các hàng $a_i$, $i \in W$, và các hàng của $E$ độc lập. Với $W$ này, hệ của bước 2 không suy biến, nên phương pháp trả về một điểm. Với $Q$ suy biến, phương pháp có thể thất bại: với bài toán "cực tiểu hóa $x_1$ với ràng buộc $-x_1 \le 0$" trong $\mathbb{R}^2$, cả hai hệ đều suy biến.

```go file=examples/C4/kkt/kkt.go region=active-set
x, lam, nu, ok := solveKKT(p, W) // the linear system with the rows of W as equations
if !ok {
    return true // a singular system: try the next set
}
for i := range p.A {
    if dot(p.A[i], x) > p.B[i]+tol {
        return true // x breaks an inequality that W left out
    }
}
for _, v := range lam {
    if v < -tol {
        return true // a negative multiplier: x is not a minimizer
    }
}
found = &Solution{X: x, Lambda: lam, Nu: nu, Active: append([]int(nil), W...)}
return false
```

Một chương trình khẳng định có nghiệm cũng nên đưa ra một chứng chỉ. Bốn phần dư của @eq:kkt-conditions dễ tính tại mọi ứng viên.

::: algorithm alg:kkt-check (Các phần dư KKT) {lean="none: thủ tục so sánh các phần dư dấu phẩy động với một dung sai, và Mathlib không có đặc tả cho kết quả của nó"}
1. $r_{\mathrm{st}} \leftarrow \lVert \nabla f(x) + \sum_i \lambda_i \nabla g_i(x) + \sum_j \nu_j \nabla h_j(x) \rVert_\infty$
2. $r_{\mathrm{fe}} \leftarrow \max ( \max_i g_i(x), \ \max_j \lvert h_j(x) \rvert, \ 0 )$
3. $r_{\mathrm{si}} \leftarrow \max ( \max_i (-\lambda_i), 0 )$, $\ r_{\mathrm{sl}} \leftarrow \max_i \lvert \lambda_i g_i(x) \rvert$
4. chấp nhận $x$ nếu cả bốn phần dư đều không vượt quá một dung sai
:::

```go file=examples/C4/kkt/kkt.go region=kkt-check
grad := append([]float64(nil), p.GradF(x)...) // the gradient of the Lagrange function in x
for i, g := range p.G {
    gi := g(x)
    addScaled(grad, lambda[i], p.GradG[i](x))
    r.Feasibility = math.Max(r.Feasibility, gi)                 // g_i(x) ≤ 0
    r.Sign = math.Max(r.Sign, -lambda[i])                       // λ_i ≥ 0
    r.Slackness = math.Max(r.Slackness, math.Abs(lambda[i]*gi)) // λ_i g_i(x) = 0
}
for j, h := range p.H {
    addScaled(grad, nu[j], p.GradH[j](x))
    r.Feasibility = math.Max(r.Feasibility, math.Abs(h(x))) // h_j(x) = 0
}
for _, v := range grad {
    r.Stationarity = math.Max(r.Stationarity, math.Abs(v))
}
```

Phép kiểm thử `TestCheckDisc` cực tiểu hóa $x + y$ trên hình tròn đơn vị. Tại $-(1, 1)/\sqrt2$ với $\lambda = 1/\sqrt2$, mọi phần dư đều nhỏ hơn $10^{-15}$. Tại điểm cực đại $(1, 1)/\sqrt2$, điều kiện dừng cần $\lambda = -1/\sqrt2$, và phần dư về dấu $0.707$ bác bỏ điểm này.

## Danh mục đầu tư của Markowitz

Trở lại @eq:kkt-markowitz, trước hết không có các ràng buộc dấu $w \ge 0$. Cho $\Sigma$ xác định dương, cho $\mathbf 1 = (1, \dots, 1)$, và cho $\mu$ không là bội của $\mathbf 1$. Đặt
$$ A = \mathbf 1^{\mathsf T} \Sigma^{-1} \mathbf 1 , \quad B = \mathbf 1^{\mathsf T} \Sigma^{-1} \mu , \quad C = \mu^{\mathsf T} \Sigma^{-1} \mu , \quad D = AC - B^2 . $$

::: proposition prop:kkt-markowitz (Các danh mục có rủi ro nhỏ nhất) {lean="none: Mathlib không có kết quả về bài toán danh mục đầu tư này, và chứng minh cần đại số ma trận dài"}
Với mỗi $r$, bài toán "cực tiểu hóa $w^{\mathsf T} \Sigma w$ với ràng buộc $\mu^{\mathsf T} w = r$ và $\mathbf 1^{\mathsf T} w = 1$" có đúng một điểm cực tiểu
$$ w = \Sigma^{-1} (\alpha \mu + \beta \mathbf 1) , \qquad \alpha = \frac{Ar - B}{D} , \quad \beta = \frac{C - Br}{D} , $$
và phương sai của nó là $\sigma^2(r) = (A r^2 - 2Br + C)/D$. Phương sai nhỏ nhất trên mọi $r$ là $1/A$, tại $r = B/A$.
:::

::: proof
Bài toán là một quy hoạch lồi, nên theo @thm:kkt-sufficient một điểm KKT là một điểm cực tiểu. Điều kiện dừng là $2 \Sigma w + \nu_1 \mu + \nu_2 \mathbf 1 = 0$, nên $w = \Sigma^{-1}(\alpha \mu + \beta \mathbf 1)$ với $\alpha = -\nu_1/2$ và $\beta = -\nu_2/2$. Hai ràng buộc trở thành $C \alpha + B \beta = r$ và $B \alpha + A \beta = 1$. Theo bất đẳng thức Cauchy-Schwarz cho tích trong $u^{\mathsf T} \Sigma^{-1} v$, $B^2 < AC$, nên $D > 0$ và hệ có nghiệm ở trên. Hàm mục tiêu lồi ngặt, nên điểm KKT này là điểm cực tiểu duy nhất. Phương sai của nó là $w^{\mathsf T} \Sigma w = w^{\mathsf T}(\alpha \mu + \beta \mathbf 1) = \alpha r + \beta$, chính là công thức. Đạo hàm của nó theo $r$ bằng không tại $r = B/A$, ở đó giá trị là $(C - B^2/A)/D = 1/A$.
:::

Công thức có thể viết thành $\sigma^2 - \frac{A}{D} (r - \frac{B}{A})^2 = \frac1A$. Trong mặt phẳng của rủi ro $\sigma$ và lợi suất $r$, các danh mục có rủi ro nhỏ nhất nằm trên một hypebol. Chỉ nửa trên của nó đáng quan tâm, đó là *biên hiệu quả*: dưới $r = B/A$, một danh mục có cùng rủi ro có lợi suất lớn hơn.

Lấy ba tài sản với các lợi suất kỳ vọng $\mu = (0.06, 0.10, 0.14)$, các rủi ro $0.2$, $0.3$ và $0.4$, và ma trận hiệp phương sai với các hàng $(0.04, 0.006, 0)$, $(0.006, 0.09, 0.018)$ và $(0, 0.018, 0.16)$. Khi đó $A \approx 37.50$, $B \approx 3.012$, $C \approx 0.2775$ và $D \approx 1.332$. Danh mục có rủi ro nhỏ nhất có $r \approx 0.0803$, $\sigma \approx 0.163$ và $w \approx (0.633, 0.226, 0.141)$. Rủi ro của nó nhỏ hơn rủi ro của từng tài sản riêng lẻ, vì các tài sản bù trừ nhau một phần. Với $r = 0.10$, $w \approx (0.336, 0.328, 0.336)$ và $\sigma \approx 0.194$.

Các trọng số là afin theo $r$. Trọng số $w_3$ âm với $r < 0.0661$ và $w_1$ âm với $r > 0.1223$. Với các ràng buộc dấu $w \ge 0$, công thức vẫn cho điểm cực tiểu với $0.0661 \le r \le 0.1223$: đó là một điểm KKT với mọi $\lambda_i = 0$. Với $0.06 < r < 0.0661$ và với $0.1223 < r < 0.14$, một ràng buộc dấu là tích cực, và điểm cực tiểu chỉ dùng hai tài sản. Tại $r = 0.06$ và $r = 0.14$, nó chỉ giữ một tài sản. Các lợi suất $r < 0.06$ và $r > 0.14$ không chấp nhận được. Hàm `Portfolio` giải cả hai phiên bản bằng `ActiveSet`, và @fig:kkt-markowitz cho thấy hai biên.

::: figure fig:kkt-markowitz {fig=c4-kkt-markowitz width=0.8}
Các danh mục có rủi ro nhỏ nhất của ba tài sản, trong mặt phẳng của rủi ro $\sigma$ và lợi suất $r$. Đường mảnh là hypebol khi được phép bán khống. Đường đậm là biên với $w \ge 0$, từ tài sản 1 tại $(0.2, 0.06)$ đến tài sản 3 tại $(0.4, 0.14)$. Nó đi theo hypebol giữa hai đường nét đứt tại $r = 0.0661$ và $r = 0.1223$.
:::

## Rót nước

Một máy phát truyền qua $n$ kênh với các mức nhiễu $\alpha_i > 0$ và có tổng công suất $P > 0$. Công suất $p_i$ trong kênh $i$ cho tốc độ truyền $\log(1 + p_i/\alpha_i)$. Để tìm cách chia tốt nhất, cực tiểu hóa $-\sum_i \log(\alpha_i + p_i)$ với ràng buộc $p_i \ge 0$ và $\sum_i p_i = P$. Hàm này chỉ sai khác số đối của tổng tốc độ truyền một hằng số.

::: proposition prop:kkt-water-filling (Rót nước) {lean="none: Mathlib không có kết quả về bài toán phân bổ này, và chứng minh cần một lập luận dài với nhân tử"}
Có đúng một số $\nu$ với $\sum_i \max(\nu - \alpha_i, 0) = P$, và điểm cực tiểu duy nhất là
$$ p_i = \max(\nu - \alpha_i, 0) \qquad (i = 1, \dots, n) . $$ {#eq:kkt-water-filling}
:::

::: proof
Hàm $\varphi(\nu) = \sum_i \max(\nu - \alpha_i, 0)$ liên tục và không giảm, bằng $0$ với $\nu \le \min \alpha_i$, và tăng thực sự sau đó, với giới hạn $+\infty$. Vậy $\varphi(\nu) = P$ có một nghiệm. Viết nhân tử của đẳng thức là $\eta = 1/\nu$ và nhân tử của $-p_i \le 0$ là $\lambda_i$. Điều kiện dừng là $-1/(\alpha_i + p_i) - \lambda_i + \eta = 0$. Lấy $p$ từ @eq:kkt-water-filling. Nếu $p_i > 0$, đặt $\lambda_i = 0$, và điều kiện dừng đúng vì $\alpha_i + p_i = \nu$. Nếu $p_i = 0$, thì $\alpha_i \ge \nu$, và $\lambda_i = 1/\nu - 1/\alpha_i \ge 0$. Vậy $p$ là một điểm KKT, và là một điểm cực tiểu. Hàm mục tiêu lồi ngặt, nên đó là điểm cực tiểu duy nhất.
:::

Hình ảnh cho phương pháp tên gọi của nó, **rót nước**. Vẽ kênh $i$ như một bình có đáy ở độ cao $\alpha_i$ và rót lượng nước $P$ vào mọi bình cùng lúc. Nước dừng ở mức $\nu$, và độ sâu trên đáy $i$ là $p_i$, như trong @fig:kkt-water-filling. Những kênh nhiễu nhiều, có đáy cao hơn mức nước, không nhận được gì. Với các đáy $1, 2, 4$ và $P = 3$, mức nước là $\nu = 3$ và các công suất là $(2, 1, 0)$. Kênh thứ ba bị tắt, với $\lambda_3 = \frac13 - \frac14 = \frac1{12}$.

::: figure fig:kkt-water-filling {fig=c4-kkt-water-filling width=0.7}
Rót nước với các đáy $\alpha = (1, 2, 4)$ và tổng công suất $3$. Nước, được tô màu, dừng ở mức $\nu = 3$, với các độ sâu $2$ và $1$ trên hai đáy đầu. Đáy thứ ba nằm cao hơn mức nước và không nhận công suất nào.
:::

::: algorithm alg:kkt-water-filling (Rót nước bằng phương pháp chia đôi) {lean="none: thủ tục dùng phép chia đôi trên các số dấu phẩy động với một dung sai, và Mathlib không có đặc tả cho kết quả của nó"}
1. $\ell \leftarrow \min_i \alpha_i$, $u \leftarrow \max_i \alpha_i + P$
2. khi $u - \ell >$ dung sai:
3. | $m \leftarrow (\ell + u)/2$; nếu $\sum_i \max(m - \alpha_i, 0) < P$: $\ell \leftarrow m$, ngược lại $u \leftarrow m$
4. $\nu \leftarrow (\ell + u)/2$; trả về $\nu$ và $p_i = \max(\nu - \alpha_i, 0)$
:::

Tại $\ell$, lượng nước là $0 < P$, và tại $u$ nó ít nhất bằng $P$, nên mức nước luôn nằm trong $[\ell, u]$. Mỗi bước chia đôi khoảng, nên phương pháp chia đôi cần khoảng $\log_2((\max \alpha_i - \min \alpha_i + P)/\text{dung sai})$ bước. Phép kiểm thử `TestWaterFill` kiểm tra ví dụ ở trên đến $10^{-12}$. Như với @prop:cvxs-simplex-projection, việc sắp xếp các $\alpha_i$ cho mức nước chính xác trong $O(n \log n)$ phép toán.

```go file=examples/C4/kkt/kkt.go region=water-filling
filled := func(level float64) float64 { // the water above the floors at this level
    s := 0.0
    for _, a := range alpha {
        s += math.Max(level-a, 0)
    }
    return s
}
for hi-lo > tol {
    mid := (lo + hi) / 2
    if filled(mid) < total {
        lo = mid // too little water: raise the level
    } else {
        hi = mid
    }
}
nu = (lo + hi) / 2
```

## Hình hộp lớn nhất trong một ellipsoid

Tìm hình hộp lớn nhất có các cạnh song song với các trục nằm trong ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 \le 1$. Hình hộp với các đỉnh $(\pm x, \pm y, \pm z)$ có thể tích $8xyz$, và nó nằm bên trong khi đỉnh của nó nằm bên trong. Tích này không lõm, nhưng lôgarit của nó thì lõm. Vậy cực tiểu hóa $-\log x - \log y - \log z$ trên góc phần tám dương mở, với ràng buộc $g = x^2/a^2 + y^2/b^2 + z^2/c^2 - 1 \le 0$. Đây là một quy hoạch lồi.

Ràng buộc phải tích cực, vì một hình hộp có đỉnh chưa chạm biên có thể lớn thêm. Điều kiện dừng cho $-1/x + 2\lambda x/a^2 = 0$, nên $x^2/a^2 = 1/(2\lambda)$, và tương tự với $y$ và $z$. Ràng buộc cho $3/(2\lambda) = 1$, nên $\lambda = \frac32$ và
$$ x = \frac{a}{\sqrt3} , \quad y = \frac{b}{\sqrt3} , \quad z = \frac{c}{\sqrt3} , \qquad \text{thể tích } \frac{8abc}{3\sqrt3} . $$
Hình hộp chiếm $2/(\sqrt3 \pi) \approx 0.37$ thể tích của ellipsoid, thể tích này bằng $\frac43 \pi abc$. Tỉ số không phụ thuộc vào $a$, $b$ và $c$, vì một phép co giãn các trục đưa bài toán về trường hợp một quả cầu.

::: check chk:kkt-worked
Tìm điểm của tam giác $x \ge 0$, $y \ge 0$, $x + y \le 1$ gần $(-1, 3)$ nhất, cùng các nhân tử của nó. Sau đó tìm mức nước và các công suất với các đáy $1, 2, 4$ và tổng công suất $6$.
:::
