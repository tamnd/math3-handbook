---
title: "Hai bài toán giải qua bài toán đối ngẫu"
source: content/C4-optimization/04-lagrange-duality/07-ldual-applications.md
source_hash: "cf9faffd"
translator: agent
reviewed_by: ""
---

Trong mục này, bài toán đối ngẫu dễ giải hơn bài toán gốc, và nó cho biết nhiều hơn về lời giải. Bài toán thứ nhất là máy vectơ hỗ trợ của C. Cortes và V. Vapnik [@cortes1995], một phương pháp xếp các điểm vào hai lớp. Bài toán thứ hai là phân phối có entropy cực đại của E. T. Jaynes [@jaynes1957].

## Máy vectơ hỗ trợ

Các điểm $a_1, \dots, a_N \in \mathbb{R}^n$ có các nhãn $y_k \in \{ -1, +1 \}$. Ta tìm một siêu phẳng $\langle w, a \rangle + \beta = 0$ sao cho các điểm nhãn $+1$ ở một phía và các điểm nhãn $-1$ ở phía kia. Khi có một siêu phẳng như vậy thì có nhiều siêu phẳng như vậy. Siêu phẳng tốt nhất giữ khoảng cách lớn nhất tới các điểm. Co giãn $(w, \beta)$ sao cho $y_k (\langle w, a_k \rangle + \beta) \ge 1$ với mọi $k$. Khi đó hai siêu phẳng $\langle w, a \rangle + \beta = \pm 1$ giới hạn một dải không chứa điểm nào bên trong, có độ rộng $2 / \lVert w \rVert$.

::: definition def:ldual-svm (Máy vectơ hỗ trợ)
**Máy vectơ hỗ trợ** (SVM) với lề cứng cho các điểm có nhãn $(a_k, y_k)$ là bài toán
$$ \text{cực tiểu hóa } \tfrac12 \lVert w \rVert^2 \quad \text{với ràng buộc} \quad y_k (\langle w, a_k \rangle + \beta) \ge 1 , \quad k = 1, \dots, N , $$ {#eq:ldual-svm}
với các biến $w \in \mathbb{R}^n$ và $\beta \in \mathbb{R}$. Một điểm mới $a$ nhận nhãn $\operatorname{sign}(\langle w, a \rangle + \beta)$.
:::

::: lean def:ldual-svm
:::

Bài toán là một quy hoạch toàn phương lồi với $n + 1$ biến và $N$ ràng buộc. Số điểm $N$ thường lớn hơn $n$ nhiều, và các điểm đi vào bài toán đối ngẫu chỉ qua các tích trong của chúng.

::: proposition prop:ldual-svm-dual (Bài toán đối ngẫu của SVM) {lean="none: phép tính bài toán đối ngẫu và sự tồn tại của điểm tối ưu cần đối ngẫu mạnh, mà Mathlib không có"}
Bài toán đối ngẫu của @eq:ldual-svm là
$$ \text{cực đại hóa } \sum_k \lambda_k - \frac12 \Big\lVert \sum_k \lambda_k y_k a_k \Big\rVert^2 \quad \text{với ràng buộc} \quad \lambda \ge 0 , \quad \sum_k \lambda_k y_k = 0 . $$ {#eq:ldual-svm-dual}
Nếu cả hai lớp khác rỗng và có một siêu phẳng tách ngặt chúng, thì cả hai bài toán có điểm tối ưu, các giá trị bằng nhau, và $w^* = \sum_k \lambda^*_k y_k a_k$.
:::

::: proof
Hàm Lagrange là
$$ \tfrac12 \lVert w \rVert^2 + \sum_k \lambda_k \big( 1 - y_k (\langle w, a_k \rangle + \beta) \big) = \tfrac12 \lVert w \rVert^2 - \Big\langle w, \sum_k \lambda_k y_k a_k \Big\rangle - \beta \sum_k \lambda_k y_k + \sum_k \lambda_k . $$
Số hạng chứa $\beta$ chỉ bị chặn dưới khi $\sum_k \lambda_k y_k = 0$. Phần chứa $w$ đạt cực tiểu tại $w = \sum_k \lambda_k y_k a_k$, và ở đó nó bằng $-\frac12 \lVert w \rVert^2$. Điều này cho @eq:ldual-svm-dual. Một siêu phẳng tách ngặt, sau khi co giãn, thỏa mãn các ràng buộc với một $(w, \beta)$ nào đó, và khi đó $(2w, 2\beta)$ thỏa mãn chúng một cách ngặt, tức là một điểm Slater. Hàm mục tiêu bị chặn dưới bởi $0$, nên @thm:ldual-strong-duality cho các giá trị bằng nhau và một $\lambda^*$ tối ưu đối ngẫu. Bài toán gốc có một điểm cực tiểu. Một điểm nhãn $+1$ chặn dưới $\beta$ bởi $1 - \langle w, a_k \rangle$, và một điểm nhãn $-1$ chặn trên nó bởi $-1 - \langle w, a_k \rangle$. Vậy các điểm chấp nhận được có $\lVert w \rVert \le \lVert w_0 \rVert$, với một $(w_0, \beta_0)$ chấp nhận được, tạo thành một tập compact, và hàm mục tiêu đạt cực tiểu trên đó. Theo @prop:ldual-kkt-gap, gradient theo $w$ của hàm Lagrange bằng không tại $(w^*, \lambda^*)$, và đó là công thức cho $w^*$.
:::

::: proposition prop:ldual-support-vectors (Các vectơ hỗ trợ) {lean="none: chứng minh cần đối ngẫu mạnh cho bài toán này, mà Mathlib không có"}
Cho $(w^*, \beta^*)$ là nghiệm của @eq:ldual-svm và $\lambda^*$ là nghiệm của @eq:ldual-svm-dual. Nếu $\lambda^*_k > 0$, thì $y_k (\langle w^*, a_k \rangle + \beta^*) = 1$, nên $a_k$ nằm trên mép của dải, và $\beta^* = y_k - \langle w^*, a_k \rangle$.
:::

::: proof
Các điều kiện KKT đúng theo @prop:ldual-kkt-gap, và điều kiện bù cho phương trình. Nhân nó với $y_k$ và dùng $y_k^2 = 1$.
:::

Các điểm $a_k$ có $\lambda^*_k > 0$ là các **vectơ hỗ trợ**. Chúng nằm trên mép của dải, và lời giải chỉ phụ thuộc vào chúng. Các điểm khác có thể dịch chuyển, miễn là chúng vẫn ở ngoài dải, và $(w^*, \beta^*)$ không đổi. @fig:ldual-svm vẽ một tập $18$ điểm với ba vectơ hỗ trợ.

::: figure fig:ldual-svm {fig=c4-ldual-svm width=0.75}
Chín điểm nhãn $-1$ (rỗng) và chín điểm nhãn $+1$ (tô đặc). Đường liền là siêu phẳng của SVM, $120 a_1 + 50 a_2 = 449$, và các đường nét đứt giới hạn dải có độ rộng $1.4$. Ba điểm được khoanh tròn $(1.9, 2.6)$, $(3.0, 3.6)$ và $(4.0, 1.2)$ là các vectơ hỗ trợ, với $\lambda^* \approx 1.020$, $0.824$ và $0.196$.
:::

Bài toán đối ngẫu @eq:ldual-svm-dual chỉ dùng các điểm qua các số $\langle a_k, a_l \rangle$. Một ánh xạ $\psi$ vào một không gian có số chiều cao hơn có thể thay $a_k$ bằng $\psi(a_k)$, và thay các tích trong bằng một *hạt nhân* $K(a_k, a_l) = \langle \psi(a_k), \psi(a_l) \rangle$. Hạt nhân thường tính rẻ ngay cả khi $\psi$ dài: $(1 + \langle a, b \rangle)^2$ là tích trong của các vectơ gồm mọi đơn thức bậc không quá $2$, với các trọng số thích hợp. Khi đó các lớp chỉ cần tách được sau ánh xạ, và nhãn của một điểm mới là dấu của $\sum_k \lambda^*_k y_k K(a_k, a) + \beta^*$. @exr:ldual-cortes-vapnik tách bốn điểm của mẫu XOR theo cách này.

## Lề mềm

Khi không có siêu phẳng nào tách các lớp, @eq:ldual-svm không có điểm chấp nhận được nào. Lề mềm cho phép một điểm vi phạm ràng buộc của nó với chi phí $C \xi_k$:
$$ \text{cực tiểu hóa } \tfrac12 \lVert w \rVert^2 + C \sum_k \xi_k \quad \text{với ràng buộc} \quad y_k (\langle w, a_k \rangle + \beta) \ge 1 - \xi_k , \quad \xi \ge 0 . $$ {#eq:ldual-soft-margin}
Các biến mới chỉ thay đổi bài toán đối ngẫu ở một chỗ. Infimum theo $\xi_k$ của $(C - \lambda_k - \eta_k) \xi_k$, trong đó $\eta_k \ge 0$ là nhân tử của $\xi_k \ge 0$, chỉ hữu hạn khi $\lambda_k + \eta_k = C$. Vậy bài toán đối ngẫu là @eq:ldual-svm-dual với hộp $0 \le \lambda_k \le C$ thay cho $\lambda \ge 0$. Một điểm nằm trong dải hoặc ở sai phía có $\xi^*_k > 0$, nên $\eta^*_k = 0$ và $\lambda^*_k = C$ theo điều kiện bù. Một $C$ nhỏ cho một dải rộng với nhiều vectơ hỗ trợ, và một $C$ lớn cho một dải hẹp, như trong @fig:ldual-soft-margin.

::: figure fig:ldual-soft-margin {fig=c4-ldual-soft-margin width=0.95}
Các điểm của @fig:ldual-svm cùng với hai điểm nữa trong mỗi lớp, ở sai phía. Mỗi khung vẽ lề mềm với một giá trị của $C$. (a) $C = 0.05$: dải có độ rộng $3.70$, với $18$ vectơ hỗ trợ. (b) $C = 0.2$: độ rộng $2.62$, với $12$ vectơ hỗ trợ. (c) $C = 10$: độ rộng $2.15$, với $10$ vectơ hỗ trợ. Các vectơ hỗ trợ được khoanh tròn. Trong mỗi khung, bốn điểm thêm vào nằm ở sai phía.
:::

Bài toán đối ngẫu có một phương trình và một hộp, và điều này gợi ý thay đổi hai nhân tử mỗi lần. Dịch $\lambda_i$ một lượng $y_i t$ và $\lambda_j$ một lượng $-y_j t$. Việc này giữ $\sum_k \lambda_k y_k$ cố định, và $w$ dịch một lượng $t (a_i - a_j)$. Dọc theo đường thẳng này, hàm mục tiêu đối ngẫu là một hàm bậc hai lõm của $t$ với đạo hàm cấp hai $-\lVert a_i - a_j \rVert^2$, nên $t$ tốt nhất cho bởi một công thức, rồi cắt vào hộp. Đây là phương pháp của J. Platt, gọi là *sequential minimal optimization* (tối ưu hóa nhỏ nhất tuần tự), ở đây với mọi cặp được lấy lần lượt [@platt1998].

::: algorithm alg:ldual-svm-coordinate (Leo dốc theo tọa độ từng cặp cho bài toán đối ngẫu của SVM) {lean="none: thủ tục là một phương pháp lặp trên các số dấu phẩy động với một dung sai, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: các điểm $a_k$, các nhãn $y_k$, cận $C$ (hoặc $+\infty$), một dung sai.
1. $\lambda \leftarrow 0$, $w \leftarrow 0$
2. với mỗi cặp $i \ne j$ có $a_i \ne a_j$:
3.     $G_k \leftarrow 1 - y_k \langle w, a_k \rangle$ với $k = i, j$
4.     $t \leftarrow (y_i G_i - y_j G_j) / \lVert a_i - a_j \rVert^2$, cắt sao cho $\lambda_i + y_i t$ và $\lambda_j - y_j t$ ở trong $[0, C]$
5.     $\lambda_i \leftarrow \lambda_i + y_i t$, $\lambda_j \leftarrow \lambda_j - y_j t$, $w \leftarrow w + t (a_i - a_j)$
6. lặp lại bước 2 cho tới khi không có $\lvert t \rvert$ nào vượt quá dung sai
7. $\beta \leftarrow$ trung bình của $y_k - \langle w, a_k \rangle$ trên các $k$ có $0 < \lambda_k < C$
:::

Số $G_k$ là đạo hàm riêng của hàm mục tiêu đối ngẫu theo $\lambda_k$, nên bước 4 là bước Newton trên đường thẳng, bước này chính xác với một hàm bậc hai. Bước 7 dùng @prop:ldual-support-vectors. Nếu mọi $\lambda_k$ bằng $0$ hoặc $C$, bước 7 không có số hạng nào. Khi đó các điều kiện KKT chỉ cho các cận của $\beta$: lề ít nhất bằng $1$ ở những chỗ $\lambda_k = 0$ và nhiều nhất bằng $1$ ở những chỗ $\lambda_k = C$. Mọi $\beta$ nằm giữa các cận đều dùng được, và chương trình lấy trung điểm. Mỗi bước tốn $O(n)$ phép toán, và chương trình trong `examples/C4/dual/` đạt lời giải của @fig:ldual-svm với sai số $10^{-9}$.

```go file=examples/C4/dual/dual.go region=svm-pair
for k := range d {
    d[k] = a[i][k] - a[j][k]
}
eta := dot(d, d) // the curvature of the dual along the pair
if eta == 0 {
    continue
}
gi, gj := 1-y[i]*dot(w, a[i]), 1-y[j]*dot(w, a[j]) // partial derivatives of the dual
t := (y[i]*gi - y[j]*gj) / eta
lo1, hi1 := box(lam[i], y[i], C)  // keep λ_i + y_i t in [0, C]
lo2, hi2 := box(lam[j], -y[j], C) // keep λ_j − y_j t in [0, C]
t = math.Min(math.Max(t, math.Max(lo1, lo2)), math.Min(hi1, hi2))
lam[i] += y[i] * t
lam[j] -= y[j] * t
addScaled(w, t, d) // w = Σ λ_k y_k a_k moves by t (a_i − a_j)
```

## Entropy cực đại

Một con xúc xắc có các mặt $1, \dots, 6$, và điều duy nhất ta biết là trung bình của nhiều lần gieo bằng $4.5$. Ta nên giả định phân phối $p$ nào trên các mặt? Jaynes đề xuất phân phối có *entropy* $H(p) = -\sum_k p_k \log p_k$ lớn nhất, với $0 \log 0 = 0$. Entropy đạt lớn nhất, bằng $\log 6$, tại phân phối đều, và bằng $0$ với một con xúc xắc luôn ra cùng một mặt. Vậy lựa chọn này thêm vào ít thông tin nhất mà dữ liệu cho phép.

Tổng quát, có $N$ kết cục, mỗi kết cục $k$ có một vectơ đặc trưng $f_k \in \mathbb{R}^d$, và các trung bình $m = \sum_k p_k f_k$ đã cho. Bài toán là
$$ \text{cực đại hóa } H(p) \quad \text{với ràng buộc} \quad p \in \Delta_N , \quad \sum_k p_k f_k = m . $$ {#eq:ldual-max-entropy}
Hàm $-H$ lồi, vì nó là tổng của các hàm lồi $p_k \log p_k$. Đặt
$$ Z(\theta) = \sum_k e^{\langle \theta, f_k \rangle} , \qquad p_\theta(k) = \frac{e^{\langle \theta, f_k \rangle}}{Z(\theta)} , \qquad \theta \in \mathbb{R}^d . $$

::: proposition prop:ldual-max-entropy (Entropy cực đại qua bài toán đối ngẫu) {lean="none: Mathlib không có kết quả entropy cực đại cho họ mũ, và chứng minh cần các phép tính gradient dài"}
Với mọi phân phối $p$ có các trung bình $m$ và mọi $\theta$,
$$ H(p) \le \log Z(\theta) - \langle \theta, m \rangle . $$ {#eq:ldual-entropy-bound}
Nếu $\theta^*$ cực tiểu hóa hàm lồi $\phi(\theta) = \log Z(\theta) - \langle \theta, m \rangle$, thì $p_{\theta^*}$ có các trung bình $m$, và nó là nghiệm duy nhất của @eq:ldual-max-entropy.
:::

::: proof
Dùng $\log t \le t - 1$, với dấu bằng chỉ tại $t = 1$. Lấy tổng trên các $k$ có $p_k > 0$,
$$ \sum_k p_k \log \frac{p_\theta(k)}{p_k} \le \sum_k p_k \Big( \frac{p_\theta(k)}{p_k} - 1 \Big) \le 1 - 1 = 0 . $$
Vậy $H(p) \le -\sum_k p_k \log p_\theta(k) = \sum_k p_k \big( \log Z(\theta) - \langle \theta, f_k \rangle \big) = \log Z(\theta) - \langle \theta, m \rangle$. Dấu bằng buộc $p_\theta(k) = p_k$ ở những chỗ $p_k > 0$, và $\sum_{p_k > 0} p_\theta(k) = 1$. Vì mọi $p_\theta(k)$ đều dương, điều này nghĩa là $p = p_\theta$.

Hàm $\log Z$ là một log-sum-exp của các hàm tuyến tính của $\theta$, nên $\phi$ lồi theo @prop:cvxf-log-sum-exp. Gradient của nó là $\nabla \phi(\theta) = \sum_k p_\theta(k) f_k - m$. Tại một điểm cực tiểu, gradient bằng không, nên $p_{\theta^*}$ có các trung bình $m$. Với nó, cận đạt dấu bằng, nên $p_{\theta^*}$ có entropy lớn nhất trong các phân phối có các trung bình $m$, và nó là phân phối duy nhất như vậy.
:::

Cận @eq:ldual-entropy-bound là đối ngẫu yếu, và $\phi$ là số đối của hàm đối ngẫu. Lấy nhân tử $-\theta$ cho các trung bình và nhân tử tốt nhất cho $\sum_k p_k = 1$. Khi đó infimum của hàm Lagrange là $\langle \theta, m \rangle - \log Z(\theta)$ (@exr:ldual-die). Bài toán gốc có $N$ ẩn, còn bài toán đối ngẫu chỉ có $d$. Lời giải có dạng một phân phối Gibbs, hàm mũ của một hàm tuyến tính của các đặc trưng, mà @exr:kkt-entropy đã tìm ra từ các điều kiện KKT. Bài toán đối ngẫu trơn và lồi, và ma trận Hesse của nó là ma trận hiệp phương sai của các đặc trưng dưới $p_\theta$, nên phương pháp Newton thích hợp với nó.

::: algorithm alg:ldual-max-entropy (Entropy cực đại bằng phương pháp Newton trên bài toán đối ngẫu) {lean="none: thủ tục là một phương pháp Newton lặp trên các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: các đặc trưng $f_1, \dots, f_N \in \mathbb{R}^d$, các trung bình $m$, một dung sai.
1. $\theta \leftarrow 0$
2. tính $p_\theta$, gradient $g = \sum_k p_\theta(k) f_k - m$ và hiệp phương sai $H = \sum_k p_\theta(k) (f_k - \bar f)(f_k - \bar f)^{\mathsf T}$, trong đó $\bar f = g + m$
3. dừng nếu $\lVert g \rVert$ nhỏ hơn dung sai
4. giải $H s = g$
5. chia đôi $t$, bắt đầu từ $t = 1$, cho tới khi $\phi(\theta - ts) \le \phi(\theta) - \frac14 t \langle g, s \rangle$
6. $\theta \leftarrow \theta - ts$ và quay lại bước 2
:::

```go file=examples/C4/dual/dual.go region=max-entropy
phi, g, H := entropyDual(f, m, theta) // φ(θ), its gradient E_θ f − m and its Hessian Cov_θ f
if math.Sqrt(dot(g, g)) <= tol {
    break
}
lu, err := linsys.Factor(H, true)
if err != nil {
    return nil, nil, steps, err
}
dir := lu.Solve(g) // the Newton step is −H⁻¹g
t := 1.0
for {
    next := append([]float64(nil), theta...)
    addScaled(next, -t, dir)
    if v, _, _ := entropyDual(f, m, next); v <= phi-0.25*t*dot(g, dir) || t < 1e-12 {
        theta = next
        break
    }
    t /= 2
}
```

Với con xúc xắc, $f_k = k$ và $d = 1$. Lời giải là $p_k = r^k / \sum_l r^l$ với $r = e^{\theta^*}$, một phân phối hình học bị cắt cụt trên sáu mặt. Phương trình $\sum_k (k - 4.5) r^k = 0$ có nghiệm $r \approx 1.4493$, đạt được sau bốn bước Newton từ $\theta = 0$ với dung sai $10^{-12}$ trên $\lvert g \rvert$. Entropy bằng $1.6136$, nhỏ hơn $\log 6 \approx 1.7918$, và nó bằng $\phi(\theta^*)$ với sai số $10^{-12}$. @fig:ldual-max-entropy vẽ phân phối này. Một điểm cực tiểu đối ngẫu tồn tại với mỗi trung bình nằm ngặt giữa $1$ và $6$, vì trung bình của $p_\theta$ dần tới $6$ khi $\theta \to \infty$ và dần tới $1$ khi $\theta \to -\infty$.

::: figure fig:ldual-max-entropy {fig=c4-ldual-max-entropy width=0.7}
Phân phối có entropy lớn nhất trên các mặt của một con xúc xắc với trung bình $4.5$. Các xác suất xấp xỉ $0.054$, $0.079$, $0.114$, $0.165$, $0.240$ và $0.347$. Mỗi xác suất bằng $1.449$ lần xác suất trước nó. Đường nét đứt là phân phối đều $\frac16$, lời giải cho trung bình $3.5$.
:::

Vận tải tối ưu, bài toán chuyển một phân phối thành một phân phối khác với chi phí nhỏ nhất, là bài toán thứ ba có một bài toán đối ngẫu hữu ích. Bài toán đối ngẫu của nó có một giá cho mỗi địa điểm, và nó là một quy hoạch tuyến tính của Chương 5.

::: check chk:ldual-applications
Hai điểm $a_1 = 0$ và $a_2 = 2$ trên đường thẳng thực có các nhãn $-1$ và $+1$. Giải bài toán đối ngẫu @eq:ldual-svm-dual, và tìm $w^*$, $\beta^*$ và độ rộng của dải.
:::
