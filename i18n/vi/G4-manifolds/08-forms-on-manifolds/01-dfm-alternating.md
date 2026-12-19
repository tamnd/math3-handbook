---
title: Tensor thay phiên
source: content/G4-manifolds/08-forms-on-manifolds/01-dfm-alternating.md
source_hash: "589619ae"
translator: agent
reviewed_by: ""
---

Một dạng vi phân nhận các vectơ tiếp xúc và trả về một số, như một trường đối vectơ. Một $2$-dạng nhận hai vectơ, và nó đổi dấu khi hai vectơ đổi chỗ cho nhau. Hình ảnh đầu tiên là mặt phẳng. Với hai vectơ $u = (u^1, u^2)$ và $v = (v^1, v^2)$, đặt
$$ (dx \wedge dy)(u, v) = u^1 v^2 - u^2 v^1 = \det \begin{pmatrix} u^1 & v^1 \\ u^2 & v^2 \end{pmatrix} . $$
Đây là diện tích của hình bình hành dựng trên $u$ và $v$, mang dấu $+$ khi phép quay từ $u$ đến $v$ ngược chiều kim đồng hồ. Với $u = (2, 0.5)$ và $v = (0.5, 1.5)$, giá trị là $2 \cdot 1.5 - 0.5 \cdot 0.5 = 2.75$, và với cặp đã đổi chỗ, giá trị là $-2.75$, như @fig:dfm-wedge cho thấy. Mục này nghiên cứu các hàm như vậy trên một không gian vectơ. Mục tiếp theo đặt một hàm như vậy tại mỗi điểm của một đa tạp.

::: figure fig:dfm-wedge {fig=g4-dfm-wedge width=1.0}
$2$-dạng $dx \wedge dy$ như một diện tích có dấu. (a) Các vectơ $u = (2, 0.5)$ và $v = (0.5, 1.5)$ của mặt phẳng và hình bình hành của chúng. Giá trị $(dx \wedge dy)(u, v) = 2.75$ là diện tích của nó, mang dấu $+$ vì phép quay từ $u$ đến $v$ ngược chiều kim đồng hồ. (b) Các vectơ $u = (1.6, 0.3, 0.8)$ và $v = (0.4, 1.2, 1.0)$ của $\mathbb{R}^3$, hình bình hành của chúng, và bóng của nó trên mặt phẳng $(x, y)$. Giá trị $(dx \wedge dy)(u, v) = 1.8$ là diện tích có dấu của bóng, không phải diện tích $\lvert u \times v \rvert \approx 2.305$ của hình bình hành.
:::

## Tensor thay phiên trên một không gian vectơ

Cho $V$ là một không gian vectơ thực có số chiều $n$. Chương 7 đã viết $T^k(V^*)$ cho không gian các $k$-tensor hiệp biến trên $V$, tức là các ánh xạ $k$-tuyến tính $V^k \to \mathbb{R}$ (@def:tlie-tensor-field). Diện tích của một hình bình hành là một tensor như vậy, với một tính chất bổ sung.

::: definition def:dfm-alternating-tensor (Tensor thay phiên)
Một $k$-tensor hiệp biến $\alpha$ trên $V$ là một **tensor thay phiên** khi nó đổi dấu mỗi lần hai đối số của nó đổi chỗ cho nhau:
$$ \alpha(v_1, \dots, v_i, \dots, v_j, \dots, v_k) = -\alpha(v_1, \dots, v_j, \dots, v_i, \dots, v_k) . $$
Các $k$-tensor thay phiên tạo thành một không gian con $\Lambda^k(V^*)$ của $T^k(V^*)$. Ta đặt $\Lambda^0(V^*) = \mathbb{R}$, và $\Lambda^1(V^*) = V^*$, vì điều kiện là rỗng khi $k = 1$.
:::

Một tensor thay phiên là một ánh xạ thay phiên theo nghĩa của A2 (@def:wedge-alternating): nó bằng $0$ khi hai đối số bằng nhau. Thật vậy, nếu $v_i = v_j$ thì phép đổi chỗ cho $\alpha = -\alpha$. Ngược lại, khai triển $\alpha(\dots, v + w, \dots, v + w, \dots) = 0$ để được quy tắc dấu. Với một hoán vị $\sigma$ của $\{1, \dots, k\}$, một tích các phép đổi chỗ cho
$$ \alpha(v_{\sigma(1)}, \dots, v_{\sigma(k)}) = \operatorname{sgn}(\sigma) \, \alpha(v_1, \dots, v_k) . $$ {#eq:dfm-alt-permutation}
Một tensor thay phiên triệt tiêu trên các vectơ phụ thuộc tuyến tính. Sau khi sắp xếp lại, $v_k = \sum_{i<k} c_i v_i$; khi đó tính tuyến tính theo vị trí cuối cho một tổng các số hạng có một đối số lặp lại. Vậy $\Lambda^k(V^*) = 0$ khi $k > n$.

Định thức là ví dụ đầu tiên. Trên $V = \mathbb{R}^n$, $\det(v_1, \dots, v_n)$ của ma trận có các cột $v_j$ là một $n$-tensor thay phiên. Tích vô hướng của $\mathbb{R}^n$ là một $2$-tensor không thay phiên, vì $u \cdot u > 0$ với $u \ne 0$.

## Tích ngoài của các đối vectơ

Các đối vectơ cho các tensor thay phiên thông qua định thức. Với các đối vectơ $\omega^1, \dots, \omega^k$ trong $V^*$, định nghĩa
$$ (\omega^1 \wedge \dots \wedge \omega^k)(v_1, \dots, v_k) = \det \big( \omega^i(v_j) \big)_{i, j = 1}^{k} . $$ {#eq:dfm-wedge-det}
Định thức tuyến tính theo từng cột và đổi dấu khi hai cột đổi chỗ, nên đây là một $k$-tensor thay phiên. Nó cũng tuyến tính theo từng $\omega^i$ và thay phiên theo các đối vectơ, vì chúng là các hàng. Với hai đối vectơ,
$$ (\omega \wedge \eta)(u, v) = \omega(u) \, \eta(v) - \omega(v) \, \eta(u) . $$
Với $\omega = dx$ và $\eta = dy$ trên $\mathbb{R}^2$, đây là diện tích có dấu ở đầu mục.

Tích ngoài mở rộng cho các tensor thay phiên có bậc bất kỳ. Với $\alpha \in \Lambda^k(V^*)$ và $\beta \in \Lambda^l(V^*)$, tensor $\alpha \wedge \beta$ là $(k + l)$-tensor
$$ (\alpha \wedge \beta)(v_1, \dots, v_{k+l}) = \frac{1}{k! \, l!} \sum_{\sigma} \operatorname{sgn}(\sigma) \, \alpha(v_{\sigma(1)}, \dots, v_{\sigma(k)}) \, \beta(v_{\sigma(k+1)}, \dots, v_{\sigma(k+l)}) , $$ {#eq:dfm-wedge}
trong đó $\sigma$ chạy qua các hoán vị của $\{1, \dots, k + l\}$. Một phép đổi chỗ hai đối số hoán vị các số hạng và đổi dấu từng số hạng, nên $\alpha \wedge \beta$ là thay phiên. Thừa số $1/(k! \, l!)$ loại bỏ các số hạng lặp: các hoán vị chỉ sắp xếp lại $k$ vị trí đầu hoặc $l$ vị trí cuối cho cùng một số hạng. Với $\alpha \in \Lambda^0(V^*) = \mathbb{R}$, tích ngoài là phép nhân với một số.

Tích ngoài @eq:dfm-wedge trùng với @eq:dfm-wedge-det. Với hai đối vectơ, tổng có hai số hạng, $\sigma = \mathrm{id}$ và phép đổi chỗ, với thừa số $1$. Với $k$ đối vectơ, quy nạp theo $k$ cùng với @eq:dfm-wedge cho thấy tích này là tổng của $\operatorname{sgn}(\sigma) \, \omega^1(v_{\sigma(1)}) \cdots \omega^k(v_{\sigma(k)})$ trên mọi $\sigma$. Tổng này là định thức. Tích ngoài tuân theo các quy tắc của N2 (@prop:df-wedge-rules) và của A2 (@prop:wedge-product-rules).

Với $\alpha \in \Lambda^k(V^*)$, $\beta \in \Lambda^l(V^*)$ và $\gamma \in \Lambda^m(V^*)$:

1. $\alpha \wedge \beta$ song tuyến tính theo $\alpha$ và $\beta$.
2. $(\alpha \wedge \beta) \wedge \gamma = \alpha \wedge (\beta \wedge \gamma)$.
3. $\beta \wedge \alpha = (-1)^{kl} \, \alpha \wedge \beta$. Nói riêng, $\omega \wedge \omega = 0$ với một đối vectơ $\omega$.

Quy tắc 1 rõ ràng từ @eq:dfm-wedge. Với quy tắc 2, cả hai vế đều bằng $1/(k! \, l! \, m!)$ nhân với tổng trên các hoán vị của $k + l + m$ vị trí, bằng cách nhóm lại các tổng. Với quy tắc 3, hoán vị chuyển $l$ vị trí cuối lên trước $k$ vị trí đầu là một tích của $kl$ phép đổi chỗ. Quy tắc $\omega \wedge \omega = 0$ đúng với mọi $\omega$ có bậc lẻ, nhưng có thể sai ở bậc chẵn. Trên $\mathbb{R}^4$,
$$ (dx^1 \wedge dx^2 + dx^3 \wedge dx^4) \wedge (dx^1 \wedge dx^2 + dx^3 \wedge dx^4) = 2 \, dx^1 \wedge dx^2 \wedge dx^3 \wedge dx^4 , $$ {#eq:dfm-square}
vì hai số hạng chéo bằng nhau theo quy tắc 3, và các bình phương $dx^1 \wedge dx^2 \wedge dx^1 \wedge dx^2$ có một thừa số lặp lại.

## Một cơ sở gồm các chỉ số tăng dần

Cho $e_1, \dots, e_n$ là một cơ sở của $V$, với cơ sở đối ngẫu $\varepsilon^1, \dots, \varepsilon^n$ của $V^*$. Với một tập chỉ số tăng dần $I = (i_1 < \dots < i_k)$, viết
$$ \varepsilon^I = \varepsilon^{i_1} \wedge \dots \wedge \varepsilon^{i_k} . $$
Theo @eq:dfm-wedge-det, $\varepsilon^I(e_{j_1}, \dots, e_{j_k})$ bằng $1$ khi $(j_1, \dots, j_k) = I$, và bằng $0$ với mọi bộ tăng dần $J$ khác, vì khi đó có một hàng của ma trận $\big( \varepsilon^{i_a}(e_{j_b}) \big)$ bằng $0$.

::: proposition prop:dfm-wedge-basis (Một cơ sở của các tensor thay phiên)
Các tensor $\varepsilon^I$, với $I$ chạy qua các bộ $k$ tăng dần của $\{1, \dots, n\}$, tạo thành một cơ sở của $\Lambda^k(V^*)$. Mỗi $\alpha \in \Lambda^k(V^*)$ có dạng
$$ \alpha = \sum_{I} \alpha(e_{i_1}, \dots, e_{i_k}) \, \varepsilon^I , $$ {#eq:dfm-basis-expansion}
nên $\dim \Lambda^k(V^*) = \binom{n}{k}$. Khi $k = n$, có một phần tử cơ sở, và $\varepsilon^1 \wedge \dots \wedge \varepsilon^n (v_1, \dots, v_n)$ là định thức của ma trận tọa độ của $v_1, \dots, v_n$.
:::

::: proof
Cho $\beta$ là vế phải của @eq:dfm-basis-expansion. Khi đó $\beta$ và $\alpha$ trùng nhau trên mỗi bộ tăng dần gồm các vectơ cơ sở, theo các giá trị của $\varepsilon^I$ ở trên. Theo @eq:dfm-alt-permutation, chúng trùng nhau trên mỗi bộ gồm các vectơ cơ sở phân biệt, và cả hai đều bằng $0$ trên các bộ có phần tử lặp. Hai ánh xạ $k$-tuyến tính trùng nhau trên mọi bộ gồm các vectơ cơ sở thì bằng nhau, nên $\alpha = \beta$, và các $\varepsilon^I$ sinh ra không gian. Nếu $\sum_I c_I \varepsilon^I = 0$, hãy tính giá trị trên $(e_{j_1}, \dots, e_{j_k})$ với một $J$ tăng dần. Điều này cho $c_J = 0$, nên các $\varepsilon^I$ độc lập tuyến tính. Khi $k = n$, @eq:dfm-wedge-det cho định thức của ma trận tọa độ $\big( \varepsilon^i(v_j) \big)$.
:::

Trong các tọa độ $x^1, \dots, x^n$ của $\mathbb{R}^n$, ta viết $dx^i$ cho cơ sở đối ngẫu, như trong Chương 7, và $dx^I$ cho $\varepsilon^I$. Khi đó $dx^I(v_1, \dots, v_k)$ là định thức con của ma trận $(v_1 \cdots v_k)$ trên các hàng $I$. Một tích ngoài các $dx^i$ theo thứ tự bất kỳ bằng $0$ hoặc $\pm dx^I$: sắp xếp các chỉ số và đếm số phép đổi chỗ. Chẳng hạn $dx^3 \wedge dx^1 \wedge dx^2 = dx^1 \wedge dx^2 \wedge dx^3$, một phép dịch vòng của ba thừa số.

::: example ex:dfm-oriented-plane (Một $2$-dạng trên $\mathbb{R}^3$ như một mặt phẳng định hướng)
Theo @prop:dfm-wedge-basis, một $2$-dạng trên $\mathbb{R}^3$ có dạng $\alpha = a \, dy \wedge dz + b \, dz \wedge dx + c \, dx \wedge dy$, với ba số. Giá trị của nó trên $u$ và $v$ là
$$ \alpha(u, v) = a (u^2 v^3 - u^3 v^2) + b (u^3 v^1 - u^1 v^3) + c (u^1 v^2 - u^2 v^1) = \mathbf{n} \cdot (u \times v) , \qquad \mathbf{n} = (a, b, c) . $$
Vậy $\alpha$ là thông lượng của vectơ $\mathbf{n}$ qua hình bình hành dựng trên $u$ và $v$. Khi $\mathbf{n} \ne 0$, nó là diện tích có dấu của bóng của hình bình hành trên mặt phẳng $\mathbf{n}^\perp$, nhân với $\lvert \mathbf{n} \rvert$. Ta có thể vẽ $\alpha$ như mặt phẳng $\mathbf{n}^\perp$ cùng một chiều quay, là chiều ngược chiều kim đồng hồ khi nhìn từ đầu mút của $\mathbf{n}$, và hệ số tỉ lệ $\lvert \mathbf{n} \rvert$. Với $\alpha = dx \wedge dy$, $\mathbf{n} = (0, 0, 1)$, và hình (b) của @fig:dfm-wedge cho thấy bóng trên mặt phẳng $(x, y)$. Với các vectơ ở đó, $u \times v = (-0.66, -1.28, 1.8)$. Vậy $(dy \wedge dz)(u, v) = -0.66$, $(dz \wedge dx)(u, v) = -1.28$ và $(dx \wedge dy)(u, v) = 1.8$. Diện tích của hình bình hành là $\sqrt{0.66^2 + 1.28^2 + 1.8^2} \approx 2.305$.
:::

Trong $\mathbb{R}^4$, hình ảnh này không còn đúng. Dạng @eq:dfm-square không phải là một tích ngoài $\omega \wedge \eta$ của hai đối vectơ, vì $(\omega \wedge \eta) \wedge (\omega \wedge \eta) = 0$ theo quy tắc 3, trong khi @eq:dfm-square khác $0$.

## Phép nhân trong

Một vectơ $v$ biến một $k$-tensor thành một $(k - 1)$-tensor: đặt $v$ vào vị trí đầu tiên.

::: definition def:dfm-interior-product (Phép nhân trong)
Với $v \in V$ và $\alpha \in \Lambda^k(V^*)$ với $k \ge 1$, **phép nhân trong** của $v$ và $\alpha$ là $(k - 1)$-tensor thay phiên
$$ (i_v \alpha)(v_1, \dots, v_{k-1}) = \alpha(v, v_1, \dots, v_{k-1}) . $$
Khi $k = 0$, ta đặt $i_v \alpha = 0$.
:::

Với các đối vectơ, khai triển định thức @eq:dfm-wedge-det theo cột đầu tiên:
$$ i_v (\omega^1 \wedge \dots \wedge \omega^k) = \sum_{r=1}^k (-1)^{r-1} \, \omega^r(v) \, \omega^1 \wedge \dots \wedge \widehat{\omega^r} \wedge \dots \wedge \omega^k , $$ {#eq:dfm-interior-covectors}
trong đó dấu mũ đánh dấu một thừa số bị bỏ đi. Trên $\mathbb{R}^3$ với $v = e_1$, điều này cho $i_{e_1}(dx \wedge dy \wedge dz) = dy \wedge dz$, và $i_{e_2}(dx \wedge dy \wedge dz) = -dx \wedge dz = dz \wedge dx$. Với một $v$ tổng quát, $i_v(dx \wedge dy \wedge dz) = v^1 \, dy \wedge dz + v^2 \, dz \wedge dx + v^3 \, dx \wedge dy$, là $2$-dạng có vectơ trong @ex:dfm-oriented-plane là $v$.

Phép nhân trong có hai quy tắc. Thứ nhất, $i_v i_v \alpha = 0$, vì $\alpha(v, v, \dots) = 0$. Thứ hai, $i_v$ là một phản đạo hàm: với $\alpha \in \Lambda^k(V^*)$ và $\beta \in \Lambda^l(V^*)$,
$$ i_v(\alpha \wedge \beta) = (i_v \alpha) \wedge \beta + (-1)^k \, \alpha \wedge (i_v \beta) . $$ {#eq:dfm-interior-antiderivation}
Cả hai vế đều song tuyến tính theo $\alpha$ và $\beta$, nên chỉ cần lấy $\alpha$ và $\beta$ là các tích ngoài của các đối vectơ, theo @prop:dfm-wedge-basis. Khi đó @eq:dfm-interior-covectors tách tổng của nó thành $k$ thừa số đầu và $l$ thừa số cuối. Các số hạng của $l$ thừa số cuối nhận thêm dấu $(-1)^k$, vì vị trí của chúng trong danh sách bị dịch đi $k$.

## Tensor thay phiên trên máy tính

Một dạng trên $\mathbb{R}^n$ có hệ số là đa thức có một biểu diễn chính xác trong một chương trình. Một tập chỉ số tăng dần $I \subseteq \{1, \dots, n\}$ là một mặt nạ bit, bit $i - 1$ cho $dx^i$. Một dạng là một ánh xạ từ các mặt nạ đến các đa thức. Chỉ có dấu của một tích ngoài $dx^I \wedge dx^J$ là cần tính toán.

::: algorithm alg:dfm-exterior-algebra (Đại số ngoài của các dạng đa thức)
Đầu vào: các dạng $\alpha = \sum_I a_I \, dx^I$ và $\beta = \sum_J b_J \, dx^J$ trên $\mathbb{R}^n$ với hệ số đa thức, lưu dưới dạng các ánh xạ từ mặt nạ bit đến đa thức; một ánh xạ đa thức $F \colon \mathbb{R}^m \to \mathbb{R}^n$; một điểm và các vectơ.

1. Với mỗi cặp $(I, J)$ có $I \cap J = \emptyset$, dấu của $dx^I \wedge dx^J = \pm dx^{I \cup J}$ là $(-1)^N$, trong đó $N$ đếm các cặp $i \in I$, $j \in J$ với $i > j$. Với mỗi $j \in J$, đếm các bit của $I$ nằm trên $j$.
2. Tích ngoài $\alpha \wedge \beta$ cộng $\pm a_I b_J$ vào hệ số của $I \cup J$, với mỗi cặp như vậy.
3. Kéo lùi $F^* \alpha$ thay mỗi số hạng $a_I \, dx^{i_1} \wedge \dots \wedge dx^{i_k}$ bằng $(a_I \circ F) \, dF^{i_1} \wedge \dots \wedge dF^{i_k}$, với $dF^i = \sum_j (\partial F^i / \partial y^j) \, dy^j$, theo bước 2.
4. Giá trị của $\alpha$ tại một điểm $x$ trên các vectơ $v_1, \dots, v_k$ là $\sum_I a_I(x) \det(v_j^{i})_{i \in I}$, một tổng các định thức con, mỗi định thức con tính bằng tổng trên các hoán vị cùng với dấu của chúng.

Đầu ra: $\alpha \wedge \beta$, $F^* \alpha$, và giá trị $\alpha_x(v_1, \dots, v_k)$.
:::

```go file=examples/G4/forms/forms.go region=algebra
// Form is a k-form on R^n with polynomial coefficients. The key of a term is the increasing index set I as a bit
// mask, bit i for dx_{i+1}, and its value is the coefficient of dx^I.
type Form struct {
    N, K int
    C    map[uint32]Poly
}

// NewForm returns the zero k-form on R^n.
func NewForm(n, k int) Form { return Form{N: n, K: k, C: map[uint32]Poly{}} }

// Fn returns the 0-form f.
func Fn(n int, f Poly) Form { return NewForm(n, 0).Plus(0, f) }

// Plus adds the term f dx^I, with I given as a bit mask, and returns the form.
func (w Form) Plus(I uint32, f Poly) Form {
    g := w.C[I].Add(f)
    if len(g) == 0 {
        delete(w.C, I)
    } else {
        w.C[I] = g
    }
    return w
}

// Sign returns the sign of the permutation p of 0, ..., len(p)-1: +1 for an even and -1 for an odd count of
// inversions.
func Sign(p []int) int {
    s := 1
    for i := range p {
        for j := i + 1; j < len(p); j++ {
            if p[i] > p[j] {
                s = -s
            }
        }
    }
    return s
}

// wedgeSign returns the sign of dx^I ∧ dx^J = sign dx^{I∪J}, which is 0 when I and J meet. It is the sign of the
// shuffle that sorts the indices of I followed by those of J, (-1) to the count of pairs i in I, j in J with i > j.
func wedgeSign(I, J uint32) int {
    if I&J != 0 {
        return 0
    }
    s := 1
    for j := J; j != 0; j &= j - 1 {
        low := uint32(1)<<bits.TrailingZeros32(j) - 1
        if bits.OnesCount32(I&^low&^(low+1))%2 == 1 {
            s = -s
        }
    }
    return s
}

// Add returns w + v, two forms of one degree.
func (w Form) Add(v Form) Form {
    out := NewForm(w.N, w.K)
    for I, f := range w.C {
        out.Plus(I, f)
    }
    for I, f := range v.C {
        out.Plus(I, f)
    }
    return out
}

// Wedge returns w ∧ v: the products of the coefficients times dx^I ∧ dx^J = ± dx^{I∪J}.
func (w Form) Wedge(v Form) Form {
    out := NewForm(w.N, w.K+v.K)
    for I, f := range w.C {
        for J, g := range v.C {
            if s := wedgeSign(I, J); s != 0 {
                out.Plus(I|J, f.Mul(g).Scale(int64(s)))
            }
        }
    }
    return out
}

// Pullback returns F^*w for the polynomial map F: R^m -> R^n with the components F[0], ..., F[n-1]: each term
// f dx^I becomes (f∘F) dF^{i_1} ∧ ... ∧ dF^{i_k}, with dF^i = sum_j (∂F^i/∂y^j) dy^j.
func (w Form) Pullback(F []Poly, m int) Form {
    out := NewForm(m, w.K)
    for I, f := range w.C {
        term := Fn(m, f.Compose(F))
        for i := 0; i < w.N; i++ {
            if I&(1<<i) != 0 {
                term = term.Wedge(Diff(m, F[i]))
            }
        }
        out = out.Add(term)
    }
    return out
}

// Value returns w_x(v_1, ..., v_k) = sum_I f_I(x) det(v_j^{i}) with i in I, the rows of I of the vectors v_j.
func (w Form) Value(x []float64, v [][]float64) float64 {
    s := 0.0
    for I, f := range w.C {
        var rows []int
        for i := 0; i < w.N; i++ {
            if I&(1<<i) != 0 {
                rows = append(rows, i)
            }
        }
        s += f.Eval(x) * minor(rows, v)
    }
    return s
}

// minor returns the determinant of the k x k matrix (v_j^{rows[a]}), by the sum over permutations.
func minor(rows []int, v [][]float64) float64 {
    k := len(rows)
    perm := make([]int, k)
    for i := range perm {
        perm[i] = i
    }
    s := 0.0
    var walk func(a int)
    walk = func(a int) {
        if a == k {
            t := float64(Sign(perm))
            for j := 0; j < k; j++ {
                t *= v[j][rows[perm[j]]]
            }
            s += t
            return
        }
        for b := a; b < k; b++ {
            perm[a], perm[b] = perm[b], perm[a]
            walk(a + 1)
            perm[a], perm[b] = perm[b], perm[a]
        }
    }
    walk(0)
    return s
}
```

Các phép thử của gói kiểm tra chính xác các quy tắc của mục này, trên các đa thức có hệ số nguyên. Giá trị của $dx \wedge dy$ trên các vectơ của @fig:dfm-wedge là $2.75$, và là $-2.75$ với cặp đã đổi chỗ. Trên $30$ bộ ba dạng ngẫu nhiên trên $\mathbb{R}^4$, tích ngoài có tính kết hợp và thỏa quy tắc 3. Bình phương @eq:dfm-square cho ra $2 \, dx^1 \wedge dx^2 \wedge dx^3 \wedge dx^4$, và trên $20$ cặp ngẫu nhiên, phép nhân trong thỏa @eq:dfm-interior-antiderivation và $i_v i_v = 0$.

## Lũy thừa ngoài của A2 {#sec:dfm-alternating-link-a2 link=A2}

A2 đã xây dựng [[exterior-power|lũy thừa ngoài]] $\Lambda^k V$ của một không gian vectơ bằng một tính chất phổ dụng (@def:wedge-exterior-power): mỗi [[alternating-map|ánh xạ thay phiên]] $f \colon V^k \to W$ phân tích qua một ánh xạ tuyến tính duy nhất $\Lambda^k V \to W$. Với $W = \mathbb{R}$, điều này nói rằng các $k$-tensor thay phiên trên $V$ là các dạng tuyến tính trên $\Lambda^k V$, nên $\Lambda^k(V^*) \cong (\Lambda^k V)^*$. A2 cũng đã chỉ ra rằng các phần tử $e_S$ tạo thành một cơ sở của $\Lambda^k V$ (@thm:wedge-basis). Cơ sở $\varepsilon^I$ của @prop:dfm-wedge-basis là cơ sở đối ngẫu của nó, vì $\varepsilon^I(e_{j_1}, \dots, e_{j_k})$ bằng $1$ khi $J = I$ và bằng $0$ trong các trường hợp khác.

Còn một cách nhìn thứ hai. Phép ghép cặp $\langle \omega^1 \wedge \dots \wedge \omega^k , v_1 \wedge \dots \wedge v_k \rangle = \det(\omega^i(v_j))$ đồng nhất $\Lambda^k(V^*)$ với $\Lambda^k$ của không gian $V^*$, và khi đó [[exterior-product|tích ngoài]] của A2 (@def:wedge-exterior-product) trên $\Lambda(V^*)$ chính là tích ngoài @eq:dfm-wedge-det. A2 đã tìm ra định thức như tác động của một toán tử lên lũy thừa cao nhất $\Lambda^n V$ (@thm:wedge-det-top). Ở phía đối ngẫu, một ánh xạ tuyến tính $T \colon V \to V$ tác động lên $\Lambda^n(V^*)$ bởi $\alpha \mapsto \alpha(T \cdot, \dots, T \cdot)$, và đây là phép nhân với $\det T$. @sec:dfm-pullback dùng quy tắc này cho các ánh xạ giữa các đa tạp.

::: check chk:dfm-alternating
1. Tính $(dx \wedge dy)(u, v)$ và $(dy \wedge dx)(u, v)$ với $u = (1, 2)$ và $v = (3, 1)$. Phép quay từ $u$ đến $v$ có ngược chiều kim đồng hồ không?
2. Viết $\alpha = dx \wedge dy + 2 \, dy \wedge dz$ trên $\mathbb{R}^3$ dưới dạng $\mathbf{n} \cdot (u \times v)$. Với những vectơ $u$ nào thì $i_u \alpha = 0$?
3. Số chiều của $\Lambda^2(V^*)$ là bao nhiêu khi $\dim V = 4$, và của $\Lambda^5(V^*)$ là bao nhiêu?
:::
