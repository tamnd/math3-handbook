---
title: Ánh xạ mũ
source: content/G4-manifolds/12-lie-groups/04-lgp-exponential.md
source_hash: "2a0072e8"
translator: agent
reviewed_by: ""
---

Trên $\mathrm{GL}_n(\mathbb{R})$, trường bất biến trái của $A$ là $A^L(g) = gA$. Đường cong tích phân của nó qua $I$ giải $\gamma' = \gamma A$ với $\gamma(0) = I$, và [[matrix-exponential|hàm mũ ma trận]] của @def:matrix-exponential cho nghiệm $\gamma(t) = e^{tA}$, xác định với mọi $t$. Nghiệm này thỏa mãn $e^{(s + t)A} = e^{sA} e^{tA}$, nên nó là một đồng cấu từ $(\mathbb{R}, +)$ vào nhóm. Trên nhóm afin, đường cong tích phân của $E_1 + E_2$ qua $(1, 0)$ là $(e^t, e^t - 1)$ (@fig:lgp-left-invariant), và @eq:lgp-affine cho $(e^s, e^s - 1)(e^t, e^t - 1) = (e^{s + t}, e^{s + t} - 1)$. Mục này chỉ ra rằng mọi trường bất biến trái đều hành xử như vậy.

::: definition def:lgp-one-parameter-subgroup (Nhóm con một tham số)
Một **nhóm con một tham số** của một nhóm Lie $G$ là một ánh xạ trơn $\gamma \colon \mathbb{R} \to G$ là một đồng cấu, $\gamma(s + t) = \gamma(s) \gamma(t)$.
:::

::: lean def:lgp-one-parameter-subgroup
:::

Tên gọi này có từ truyền thống: nhóm con là ánh xạ, không phải ảnh của nó. Trên $S^1$ các ánh xạ $t \mapsto e^{ict}$ là các nhóm con một tham số, và trên $T^2$ là các ánh xạ $t \mapsto (e^{iat}, e^{ibt})$. Với $b/a$ vô tỉ, ảnh của ánh xạ thứ hai trù mật trong $T^2$ (@prop:sie-dense-line).

::: theorem thm:lgp-exponential (Các nhóm con một tham số) {lean="none: phát biểu dùng đường cong tích phân cực đại, mà thư viện này chưa định nghĩa"}
Cho $G$ là một nhóm Lie, cho $v \in \mathfrak{g}$, và cho $\gamma_v$ là đường cong tích phân cực đại của $v^L$ với $\gamma_v(0) = e$.

1. Trường $v^L$ là đầy đủ, và dòng của nó là $\theta_t(g) = g \gamma_v(t)$, phép tịnh tiến phải bởi $\gamma_v(t)$.
2. Đường cong $\gamma_v$ là một nhóm con một tham số với $\gamma_v'(0) = v$. Mỗi nhóm con một tham số $\gamma$ bằng $\gamma_v$ với $v = \gamma'(0)$.
:::

::: proof
1. Theo @thm:vff-integral-curves, $\gamma_v$ xác định trên một khoảng $(-\varepsilon, \varepsilon)$. Với $g \in G$, đường cong $t \mapsto g \gamma_v(t) = L_g(\gamma_v(t))$ có vận tốc $d(L_g) \, v^L(\gamma_v(t)) = v^L(g \gamma_v(t))$, vì $v^L$ bất biến trái. Vậy nó là một đường cong tích phân của $v^L$ qua $g$, xác định trên cùng khoảng đó với mọi $g$. Giả sử đường cong tích phân cực đại $c$ qua một $g$ nào đó chỉ xác định đến thời điểm $b < \infty$. Lấy $t_0 \in (b - \varepsilon, b)$. Khi đó $t \mapsto c(t_0) \gamma_v(t - t_0)$ là một đường cong tích phân qua $c(t_0)$ tại thời điểm $t_0$ và tồn tại đến $t_0 + \varepsilon > b$, mâu thuẫn với tính cực đại. Lập luận tương tự đúng cho thời gian âm. Vậy $v^L$ là đầy đủ, và đường cong tích phân của nó qua $g$ là $g \gamma_v(t)$.
2. Cố định $s$. Các đường cong $t \mapsto \gamma_v(s + t)$ và $t \mapsto \gamma_v(s) \gamma_v(t)$ đều là đường cong tích phân của $v^L$ qua $\gamma_v(s)$, đường thứ nhất do một phép dịch thời gian và đường thứ hai do phần 1. Theo tính duy nhất, $\gamma_v(s + t) = \gamma_v(s) \gamma_v(t)$. Ngược lại, cho $\gamma$ là một nhóm con một tham số với $\gamma'(0) = v$. Lấy đạo hàm $\gamma(t + s) = L_{\gamma(t)} \gamma(s)$ theo $s$ tại $s = 0$: $\gamma'(t) = d(L_{\gamma(t)})_e \, v = v^L(\gamma(t))$. Vậy $\gamma$ là một đường cong tích phân của $v^L$ qua $e$, và $\gamma = \gamma_v$.
:::

Dòng của một trường bất biến trái là một phép tịnh tiến phải. Đây không phải là tình cờ: các phép tịnh tiến phải giao hoán với các phép tịnh tiến trái, và các phép tịnh tiến trái là những ánh xạ mà trường không nhận ra.

::: definition def:lgp-exponential (Ánh xạ mũ) {lean="none: Mathlib không có ánh xạ mũ của một nhóm Lie"}
**Ánh xạ mũ của một nhóm Lie** $G$ là ánh xạ $\exp \colon \mathfrak{g} \to G$, $\exp(v) = \gamma_v(1)$.
:::

Với $s \in \mathbb{R}$, đường cong $t \mapsto \gamma_v(st)$ là một nhóm con một tham số với vận tốc $sv$ tại $0$. Vậy theo định lý, $\gamma_{sv}(t) = \gamma_v(st)$, và $\exp(tv) = \gamma_v(t)$: các nhóm con một tham số là các đường cong $t \mapsto \exp(tv)$.

::: proposition prop:lgp-exp-local (Các tính chất của ánh xạ mũ) {lean="none: phát biểu dùng ánh xạ mũ của một nhóm Lie, mà thư viện này chưa định nghĩa"}
1. Ánh xạ $\exp$ trơn, và $d\exp_0 \colon \mathfrak{g} \to T_eG$ là ánh xạ đồng nhất. Vậy $\exp$ biến một lân cận của $0$ trong $\mathfrak{g}$ một cách vi phôi lên một lân cận của $e$.
2. Nếu $H$ là một nhóm Lie ma trận và $A \in \mathfrak{h}$, thì $\exp(A) = e^A$. Nói riêng, $e^{tA} \in H$ với mọi $t$.
:::

::: proof
1. Trên $G \times \mathfrak{g}$, đặt $\Xi(g, v) = \big( v^L(g), 0 \big)$. Trường này trơn, vì $v^L(g) = dm\big( (g, 0), (e, v) \big)$ phụ thuộc trơn vào $(g, v)$. Theo @thm:lgp-exponential, các đường cong tích phân của nó là $t \mapsto (g \gamma_v(t), v)$, xác định với mọi $t$. Theo @thm:vff-fundamental-flows, dòng $\Theta$ của nó trơn, nên $\exp(v) = \mathrm{pr}_1 \Theta_1(e, v)$ trơn. Tiếp theo, $d\exp_0(v) = \frac{d}{dt}\big|_{t = 0} \exp(tv) = \gamma_v'(0) = v$. Định lý hàm ngược (@thm:tgt-inverse-function) cho phần còn lại.
2. Trường bất biến trái của $A$ trên $H$ liên hệ $\iota$ với $A^L$ trên $\mathrm{GL}_n(\mathbb{R})$ (chứng minh của @prop:lgp-commutator). Vậy đường cong tích phân của nó qua $I$ là một đường cong tích phân của $A^L$ trong $\mathrm{GL}_n(\mathbb{R})$ qua $I$, tức là $e^{tA}$.
:::

Ta viết $\log$ cho nghịch đảo của $\exp$ gần $e$, xác định trên một lân cận của $e$. Theo phần 1, nó trơn với $d\log_e$ là ánh xạ đồng nhất, nên trong một nhóm ma trận, $\log(g) = (g - I) + O(\lVert g - I \rVert^2)$.

## Các phép quay

Trong $SO(3)$, ánh xạ mũ có một công thức tường minh.

::: proposition prop:lgp-rodrigues (Công thức Rodrigues) {lean="none: thư viện này chưa phát biểu kết quả này"}
Với một vectơ đơn vị $\mathbf{n}$ và $t \in \mathbb{R}$, với $K = \hat{\mathbf{n}}$,
$$ \exp(tK) = e^{tK} = I + \sin t \, K + (1 - \cos t) \, K^2 = R(\mathbf{n}, t) . $$ {#eq:lgp-rodrigues}
Vậy $\exp \colon \mathfrak{so}(3) \to SO(3)$ là toàn ánh, và các nhóm con một tham số của $SO(3)$ là các phép quay $t \mapsto R(\mathbf{n}, ct)$ quanh một trục cố định với tốc độ không đổi $c$.
:::

::: proof
Với $\mathbf{x} \in \mathbb{R}^3$, $K^2 \mathbf{x} = \mathbf{n} \times (\mathbf{n} \times \mathbf{x}) = (\mathbf{n} \cdot \mathbf{x}) \mathbf{n} - \mathbf{x}$. Vậy $K^2 = \mathbf{n}\mathbf{n}^{\mathsf{T}} - I$, và $K^3 = K\mathbf{n}\mathbf{n}^{\mathsf{T}} - K = -K$, vì $K\mathbf{n} = \mathbf{0}$. Khi đó $K^{2m+1} = (-1)^m K$ và $K^{2m+2} = (-1)^m K^2$, và chuỗi của @def:matrix-exponential tách thành:
$$ e^{tK} = I + \Big( t - \frac{t^3}{3!} + \frac{t^5}{5!} - \cdots \Big) K + \Big( \frac{t^2}{2!} - \frac{t^4}{4!} + \cdots \Big) K^2 = I + \sin t \, K + (1 - \cos t) \, K^2 . $$
Đây là $R(\mathbf{n}, t)$ của @eq:smf-rodrigues, phép quay một góc $t$ quanh $\mathbf{n}$. Mỗi phép quay là một $R(\mathbf{n}, \theta)$ nào đó theo @lem:smf-axis, nên $\exp$ là toàn ánh. Mỗi phần tử của $\mathfrak{so}(3)$ là $cK$ với một $\mathbf{n}$ đơn vị, và $\exp(t cK) = R(\mathbf{n}, ct)$.
:::

Chương 1 đã gặp công thức này dưới dạng @eq:smf-rodrigues, một phép quay với trục và góc cho trước. Giờ đây nó là hàm mũ của ma trận phản đối xứng $\theta \hat{\mathbf{n}}$, nên mỗi phép quay nằm trên một nhóm con một tham số. Công thức này là **công thức Rodrigues** [@rodrigues1840]. Trong quả cầu của @prop:smf-so3-ball, điểm $\mathbf{v}$ đại diện cho $R(\mathbf{v}/\lVert \mathbf{v} \rVert, \lVert \mathbf{v} \rVert) = \exp(\hat{\mathbf{v}})$, nên quả cầu là ảnh của $\exp$ trên các vectơ có độ dài không quá $\pi$. Một nhóm con một tham số chạy dọc một đường kính, rời quả cầu tại một điểm biên và quay lại tại điểm đối diện, điểm này đại diện cho cùng một phép quay (@fig:lgp-exponential).

::: figure fig:lgp-exponential {fig=g4-lgp-exponential width=1.0}
Các nhóm con một tham số của $SO(3)$ trong quả cầu bán kính $\pi$ của @prop:smf-so3-ball. (a) Ba nhóm con $t \mapsto \exp(t\hat{\mathbf{n}})$, mỗi nhóm là một đường kính qua tâm $I$, chạy từ $t = -\pi$ đến $t = \pi$. (b) Nhóm con $R(\mathbf{n}, t)$ với $t \in [0, 2\pi]$, chạm biên tại $t = \pi$, nhảy sang điểm đối diện, cùng một phép quay, rồi trở về tâm.
:::

Ánh xạ mũ là toàn ánh với mọi nhóm Lie compact liên thông, một định lý cần một mêtric Riemann trên nhóm và nằm ngoài phạm vi chương này [@hall2015]. Với xuyến $T^n$, nó là ánh xạ $(t_1, \dots, t_n) \mapsto (e^{it_1}, \dots, e^{it_n})$, là toàn ánh, và là một đồng cấu vì $T^n$ là nhóm abel.

## Một nhóm mà exp không là toàn ánh

Với các nhóm không compact, $\exp$ có thể bỏ sót các phần tử, ngay cả trong một nhóm liên thông.

::: proposition prop:lgp-sl2-not-onto (Ánh xạ mũ của SL(2, R) không là toàn ánh) {lean="none: thư viện này chưa phát biểu kết quả này"}
Với mỗi $X \in \mathfrak{sl}(2, \mathbb{R})$, $\operatorname{tr} e^X \ge -2$, và dấu bằng chỉ xảy ra khi $e^X = -I$. Vậy ma trận
$$ g = \begin{pmatrix} -2 & 0 \\ 0 & -1/2 \end{pmatrix} \in SL(2, \mathbb{R}) $$
không là $\exp(X)$ với bất kỳ $X \in \mathfrak{sl}(2, \mathbb{R})$ nào.
:::

::: proof
Một ma trận $2 \times 2$ có vết $0$ thỏa mãn $X^2 = -\det(X) I$ theo định lý Cayley-Hamilton. Đặt $\delta = -\det X$, nên $X^2 = \delta I$, và tính tổng chuỗi trong ba trường hợp. Nếu $\delta = \mu^2 > 0$, các lũy thừa chẵn và lẻ cho $e^X = \cosh\mu \, I + \frac{\sinh\mu}{\mu} X$, có vết $2\cosh\mu \ge 2$. Nếu $\delta = 0$, thì $e^X = I + X$, có vết $2$. Nếu $\delta = -\omega^2 < 0$, thì $e^X = \cos\omega \, I + \frac{\sin\omega}{\omega} X$, có vết $2\cos\omega \ge -2$. Dấu bằng cần $\cos\omega = -1$, nên $\sin\omega = 0$ và $e^X = -I$. Ma trận $g$ có vết $-5/2 < -2$.
:::

Nhóm $SL(2, \mathbb{R})$ liên thông, nên theo @lem:lgp-generated, ảnh của $\exp$ vẫn sinh ra nó. Ở đây $g = (-I) \operatorname{diag}(2, 1/2) = \exp(\pi F') \exp\big( (\ln 2) H \big)$ với $F' = E - F$ và $H$ của @eq:lgp-sl2-brackets, một tích của hai giá trị của hàm mũ. @fig:lgp-sl2 cho thấy khoảng trống.

::: figure fig:lgp-sl2 {fig=g4-lgp-sl2 width=1.0}
Ảnh của $\exp$ trong $SL(2, \mathbb{R})$. (a) Vết của $e^X$ theo $\delta = -\det X$ với $X \in \mathfrak{sl}(2, \mathbb{R})$: $2\cos\sqrt{-\delta}$ với $\delta < 0$ và $2\cosh\sqrt{\delta}$ với $\delta > 0$. Đường cong không bao giờ xuống dưới $-2$, và dải các vết dưới $-2$ bị bỏ sót. (b) Các ma trận đường chéo $\operatorname{diag}(x, 1/x)$ của $SL(2, \mathbb{R})$, một hyperbol trong mặt phẳng của $(x, 1/x)$. Nhánh $x > 0$ là $\exp$ của các ma trận đường chéo có vết $0$. Trên nhánh $x < 0$ chỉ có điểm $-I$ là một giá trị của hàm mũ, và $g$ được đánh dấu.
:::

## Tính hàm mũ

A1 đã tính $e^A$ bằng phương pháp co giãn và bình phương (@alg:expm). Gói `examples/G4/liegroup` dùng cùng phương pháp đó để kiểm tra các công thức của mục này bằng số dấu phẩy động.

::: algorithm alg:lgp-exp (Hàm mũ của một ma trận trong một đại số Lie)
Đầu vào: một ma trận vuông $A$, chẳng hạn trong $\mathfrak{so}(3)$ hoặc $\mathfrak{sl}(2, \mathbb{R})$.

1. Chọn $s \ge 0$ nhỏ nhất sao cho $B = A/2^s$ có chuẩn tổng hàng không quá $\frac{1}{2}$.
2. Tính tổng chuỗi Taylor của $e^B$ đến số hạng $B^{18}/18!$.
3. Bình phương kết quả $s$ lần.

Đầu ra: $e^A$, với sai số tương đối gần với sai số làm tròn của các phép bình phương.
:::

```go file=examples/G4/liegroup/liegroup.go region=exp
// Exp returns e^A by scaling and squaring: it halves A until its norm is at most 1/2, sums the Taylor series
// of the small matrix to 18 terms, and squares the result as many times as it halved.
func Exp(a Mat) Mat {
    n := len(a)
    s := 0
    for nm := Norm(a); nm > 0.5; nm /= 2 {
        s++
    }
    b := Comb(math.Ldexp(1, -s), a, 0, a)
    sum, term := Identity(n), Identity(n)
    for k := 1; k <= 18; k++ {
        term = Comb(1/float64(k), Mul(term, b), 0, b)
        sum = Comb(1, sum, 1, term)
    }
    for i := 0; i < s; i++ {
        sum = Mul(sum, sum)
    }
    return sum
}
```

Các phép thử so sánh `Exp` của $\hat{\mathbf{w}}$ với @eq:lgp-rodrigues cho $200$ vectơ ngẫu nhiên $\mathbf{w}$ có các thành phần trong $[-6, 6]$, và thấy khớp đến $10^{-11}$. Chúng kiểm tra rằng các kết quả là trực giao với định thức $1$, nên $\exp$ biến $\mathfrak{so}(3)$ vào $SO(3)$. Với $500$ ma trận ngẫu nhiên $X \in \mathfrak{sl}(2, \mathbb{R})$, chúng xác nhận rằng không có $e^X$ nào có vết nhỏ hơn hoặc bằng $-2$ trừ khi nó bằng $-I$, như @prop:lgp-sl2-not-onto khẳng định. Chúng cũng kiểm tra $e^{A + B} = e^A e^B$ với hai ma trận giao hoán, và sự thất bại của đẳng thức này với $E$ và $F$, hai ma trận không giao hoán.

::: check chk:lgp-exponential
1. Hãy tính $\exp$ của $\begin{pmatrix} t & 0 \\ 0 & -t \end{pmatrix}$ và của $\begin{pmatrix} 0 & t \\ 0 & 0 \end{pmatrix}$ trong $SL(2, \mathbb{R})$.
2. Hãy tìm nhóm con một tham số của nhóm afin với vận tốc $v_2 = \partial/\partial b$ tại $(1, 0)$.
3. Ma trận $\begin{pmatrix} -1 & 1 \\ 0 & -1 \end{pmatrix} \in SL(2, \mathbb{R})$ có là một giá trị của hàm mũ không? Hãy dùng chứng minh của @prop:lgp-sl2-not-onto.
:::
