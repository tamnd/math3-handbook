---
title: "Lời giải"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/solutions.md
source_hash: "c273e1cb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eqvt-opening
1. Khi vẽ bằng các nét, chữ số 0 và dạng khép kín của số 4 mỗi hình có một lỗ, nên chúng thuộc nhóm một lỗ. Chữ số 8 có hai lỗ và đứng cùng nhóm với B.
2. Kiểu này là $\prod_{x : A} (\mathrm{id}_A(\mathrm{id}_A(x)) = x)$, và $\mathrm{id}_A(\mathrm{id}_A(x))$ được tính thành $x$. Vậy kiểu này là $\prod_{x : A} (x = x)$, và $\mathrm{refl}_x : x = x$ với mỗi $x$.
3. Cho $g \circ f = \mathrm{id}$ và $f \circ g' = \mathrm{id}$. Khi đó $g = g \circ (f \circ g') = (g \circ f) \circ g' = g'$. Đối với các ánh xạ giữa các tập hợp, hai ánh xạ bằng nhau khi chúng trùng nhau tại mỗi điểm.
:::

::: answer chk:eqvt-homotopies
1. Kiểu đó là $h(f(x)) = h(g(x))$, vì $H(x) : f(x) = g(x)$ và $\mathrm{ap}_h$ đưa một đường tới ảnh của nó qua $h$.
2. Đường $\varepsilon(y)$ nằm trong $B$, còn $g(y)$ và $h(y)$ nằm trong $A$. Ta áp dụng $g$ cho $\varepsilon(y)$ và được $\mathrm{ap}_g(\varepsilon(y)) : g(f(h(y))) = g(y)$. Khi đó $\eta(h(y)) : g(f(h(y))) = h(y)$ nối phần còn thiếu.
3. Ở đây $g \equiv h \equiv \mathrm{id}_A$, $\eta \equiv \ell$ và $\varepsilon \equiv \ell'$. Vậy $\gamma(y) \equiv \mathrm{ap}_{\mathrm{id}}(\ell'(y))^{-1} \bullet \ell(y)$, và luật 4 của @prop:pths-ap-laws cho một đường từ nó tới $\ell'(y)^{-1} \bullet \ell(y)$. Khi đó $\varepsilon'(y) \equiv \mathrm{ap}_{\mathrm{id}}(\gamma(y)) \bullet \ell'(y)$, và cũng theo luật ấy, nó bằng $(\ell'(y)^{-1} \bullet \ell(y)) \bullet \ell'(y)$.
:::

::: answer chk:eqvt-contractible
1. Tâm là $(\star, \star)$. Với $(u, v) : \mathbf{1} \times \mathbf{1}$, ta quy nạp theo cặp rồi theo $u$ và theo $v$. Trong trường hợp $(\star, \star)$, đường cần tìm là $\mathrm{refl}$.
2. Quy nạp đường có gốc áp dụng cho một họ trên tất cả các cặp $(x, p)$ với $p : a = x$. Khi $x$ được cố định là $a$, kiểu $a = a$ không có dạng này, và quy tắc không cho gì cả. Trong $\mathrm{singl}(a)$, điểm cuối di chuyển cùng với đường.
3. Lấy $s := h : B \to A$, $r := f : A \to B$ và $H := \varepsilon : f \circ h \sim \mathrm{id}_B$. Khi đó $B$ là một cái co rút của $A$, nên nó là co rút được, với tâm $f(c)$ và phép co rút $y \mapsto \mathrm{ap}_f(K(h(y))) \bullet \varepsilon(y)$.
:::

::: answer chk:eqvt-fibres
1. Thớ trên $0$ là $\{2\}$, và thớ trên $1$ là $\{0, 1\}$.
2. Một cặp $(x, p)$ với $x : \mathbf{1}$ và $p : f(x) = b$ trở thành $(\star, p)$ sau khi quy nạp theo $x$, với $p : b = b$. Các ánh xạ $(x, p) \mapsto p$ (sau khi quy nạp theo $x$) và $p \mapsto (\star, p)$ là nghịch đảo của nhau. Hợp thành trên $b = b$ là ánh xạ đồng nhất theo phán đoán, và đồng luân còn lại có được nhờ quy nạp theo $x$.
3. Điểm $x$ nằm trong một kiểu $A$ tùy ý, mà kiểu này không có quy tắc quy nạp. Đường $p : f(x) = b$ có một đầu mút tự do là $b$, nên ta áp dụng được quy nạp đường có gốc theo $p$. Phép quy nạp này đưa phần tử đang xét về $(f(x), (x, \mathrm{refl}))$, và ở đó $\beta(\alpha(-))$ tính được.
:::

::: answer chk:eqvt-adjoint
1. Cả hai vế có kiểu $f(g(f(x))) = f(x)$. Vế trái là $\mathrm{ap}_f(\eta(x))$ với $\eta(x) : g(f(x)) = x$, và vế phải là $\varepsilon(f(x))$.
2. Chỉ $\varepsilon$ thay đổi. Ánh xạ $g$ và đồng luân $\eta$ được giữ nguyên.
3. Lấy dữ liệu $(s, \eta, \varepsilon', \tau)$ của @ex:eqvt-swap, với $\varepsilon'(0_{\mathbf{2}}) \equiv \mathrm{refl}$ và $\varepsilon'(1_{\mathbf{2}}) \equiv \mathrm{refl}$. Tâm của thớ trên $0_{\mathbf{2}}$ là $(s(0_{\mathbf{2}}), \varepsilon'(0_{\mathbf{2}})) \equiv (1_{\mathbf{2}}, \mathrm{refl}_{0_{\mathbf{2}}})$, và tâm của thớ trên $1_{\mathbf{2}}$ là $(0_{\mathbf{2}}, \mathrm{refl}_{1_{\mathbf{2}}})$.
4. Ánh xạ $g$ và đồng luân $\varepsilon$ chỉ lấy từ các tâm. Với $\eta(x)$, ta cần một đường từ $g(f(x))$ tới $x$. Tâm của thớ trên $f(x)$ có thành phần thứ nhất là $g(f(x))$, và điểm $(x, \mathrm{refl}_{f(x)})$ có thành phần thứ nhất là $x$. Một giá trị của phép co rút nối chúng với nhau, và $\mathrm{ap}_{\mathrm{pr}_1}$ cho đường cần tìm.
:::

::: answer chk:eqvt-calculus
1. Dùng phần 1 với $f := \mathrm{pred}$, $f' := \mathrm{succ}$, $g := \mathrm{succ}$ và $g' := \mathrm{pred}$, với $\eta$ và $\varepsilon$ của @ex:eqvt-successor. Nghịch đảo là $f' \circ g' = \mathrm{succ} \circ \mathrm{pred}$. Ở đây $\eta_f = \varepsilon$, $\eta_g = \eta$, $\varepsilon_f = \eta$ và $\varepsilon_g = \varepsilon$. Cả hai đồng luân là $x \mapsto \mathrm{ap}_{\mathrm{succ}}(\eta(\mathrm{pred}(x))) \bullet \varepsilon(x)$, có kiểu $\mathrm{succ}(\mathrm{pred}(\mathrm{succ}(\mathrm{pred}(x)))) = x$.
2. Một đồng luân $\Psi \circ \Phi \sim \mathrm{id}$ cần một đường $\Psi(\Phi(s)) = s$ trong kiểu $\prod_{y : A'} B(y)$. Các đường tại từng điểm chỉ cho một phần tử của $\Psi(\Phi(s)) \sim s$. Để biến nó thành một đường, ta cần tính ngoại diên của hàm.
3. Theo @thm:eqvt-ap-equivalence, $\mathrm{ap}_e$ có một nghịch đảo $\psi$, và $\psi$ đưa đường đã cho tới một đường $x = y$. Với một nghịch đảo $(g, \eta, \varepsilon)$ của $e$, đường đó là $\eta(x)^{-1} \bullet \mathrm{ap}_g(q) \bullet \eta(y)$ với $q : e(x) = e(y)$.
:::

::: answer chk:eqvt-families
1. Nó đưa $(x, u)$ tới $(x, u)$. Tại một biến $w$ nó không tính được, vì nó được định nghĩa trên các cặp. Quy nạp theo cặp cho một đồng luân $\mathrm{tot}(g) \sim \mathrm{id}$, với $\mathrm{refl}$ tại mỗi cặp.
2. Ta được quy nạp đường có gốc, @thm:mltt-based-induction. Quy tắc tính $s(a, \mathrm{refl}_a) \equiv c$ của Chương 1 trở thành một đường $s(a, \mathrm{refl}_a) = c$.
3. Kiểu $\sum_{x : A} (a = x)$ là $\mathrm{singl}(a)$, và kiểu này co rút được theo @prop:eqvt-singleton. Vậy ta có phát biểu 2, và phát biểu 1 cho biết mỗi $\kappa_x$ là một tương đương. Ở đây $\kappa_x(p) \equiv \mathrm{transport}^{z \mapsto a = z}(p, \mathrm{refl}_a) \equiv \mathrm{refl}_a \bullet p$ theo phần 2 của @thm:pths-transport-paths. Luật đơn vị bên trái cho một đường từ nó tới $p$, nên $\kappa_x$ đồng luân với ánh xạ đồng nhất.
:::

::: answer chk:eqvt-pullbacks
1. Các thớ của $f = (0, 0, 1)$ là $\{0, 1\}$ và $\{2\}$, còn các thớ của $g = (0, 1, 1)$ là $\{0\}$ và $\{1, 2\}$. Vậy có $2 \cdot 1 + 1 \cdot 2 = 4$ cặp: $(0, 0)$, $(1, 0)$, $(2, 1)$ và $(2, 2)$.
2. $\pi_1 : A \times_C B \to A$, $\pi_2 : A \times_C B \to B$ và $\pi : f \circ \pi_1 \sim g \circ \pi_2$, nghĩa là $\pi((a, b, \alpha)) : f(a) = g(b)$.
3. Cả hai thành phần thứ nhất là $v(u(x))$ theo phán đoán. Ánh xạ $\varphi^R_{i(a)}$ áp dụng $v$ cho thành phần thứ nhất $u(x)$ của $\varphi^L_a((x, \alpha))$, và $\varphi^O_a$ áp dụng $v \circ u$ cho $x$.
:::

## Bài tập

::: solution exr:eqvt-inverse-composite
Theo phần 2 của @thm:eqvt-contractible-fibres, $f$ và $g$ có các nghịch đảo kèm hai đồng luân $(f', \eta_f, \varepsilon_f)$ và $(g', \eta_g, \varepsilon_g)$. Đây là bước đi từ các ánh xạ có thớ co rút được tới các nghịch đảo.

Với hợp thành, phần 1 của @prop:eqvt-two-of-three cho biết $f' \circ g'$ là một nghịch đảo của $g \circ f$, kèm hai đồng luân. @thm:eqvt-adjointify đổi đồng luân thứ hai và cho một tương đương nửa liên hợp. Khi đó, theo phần 1 của @thm:eqvt-contractible-fibres, $g \circ f$ là một ánh xạ có thớ co rút được.

Với nghịch đảo, $(f, \varepsilon_f, \eta_f)$ là một nghịch đảo kèm hai đồng luân của $f'$: ở đây $\varepsilon_f : f \circ f' \sim \mathrm{id}_B$ là đồng luân thứ nhất và $\eta_f : f' \circ f \sim \mathrm{id}_A$ là đồng luân thứ hai. Lại theo @thm:eqvt-adjointify và phần 1 của @thm:eqvt-contractible-fibres, $f'$ là một ánh xạ có thớ co rút được.
:::

::: solution exr:eqvt-contractible-unit
Cho $(c, K)$ là một tâm và một phép co rút của $A$. Đặt $g(u) := c$ với $u : \mathbf{1}$. Khi đó $g(!_A(x)) \equiv c$, nên $\eta := K$ là một đồng luân $g \circ {!_A} \sim \mathrm{id}_A$. Định nghĩa $\varepsilon(u) : {!_A}(g(u)) = u$ nhờ quy nạp theo $u : \mathbf{1}$, với $\varepsilon(\star) := \mathrm{refl}_\star$, vì ${!_A}(c) \equiv \star$. Phần 2 của @lem:eqvt-biinv-inverse biến $(g, \eta, \varepsilon)$ thành một phần tử của $\mathrm{biinv}(!_A)$.

Ngược lại, cho $((g, \eta), (h, \varepsilon)) : \mathrm{biinv}(!_A)$. Đặt $c := g(\star)$. Với $x : A$ ta có $g(!_A(x)) \equiv g(\star)$, nên $\eta(x) : c = x$. Vậy $(c, \eta)$ là một tâm và một phép co rút. Ở đây ta chỉ dùng nghịch đảo trái.
:::

::: solution exr:eqvt-unit-laws
Với $\mathrm{pr}_1 : A \times \mathbf{1} \to A$, đặt $g(a) := (a, \star)$. Khi đó $\mathrm{pr}_1(g(a)) \equiv a$, nên $\varepsilon(a) := \mathrm{refl}_a$. Với $\eta(w) : g(\mathrm{pr}_1(w)) = w$, ta quy nạp theo cặp $w \equiv (a, u)$ rồi theo $u$. Trong trường hợp $(a, \star)$, cả hai vế là $(a, \star)$, và $\eta := \mathrm{refl}$.

Cho $m : \mathbf{0} + A \to A$ được định nghĩa bởi $m(\mathrm{inl}(z)) :=$ giá trị của hàm khử của $\mathbf{0}$ tại $z$, và $m(\mathrm{inr}(a)) := a$. Nghịch đảo là $\mathrm{inr}$. Khi đó $m(\mathrm{inr}(a)) \equiv a$, và $\varepsilon(a) := \mathrm{refl}_a$. Với $\eta(w) : \mathrm{inr}(m(w)) = w$, ta xét các trường hợp của $w$. Trường hợp $\mathrm{inl}(z)$ lấy từ hàm khử của $\mathbf{0}$ tại $z$, và trong trường hợp $\mathrm{inr}(a)$ ta lấy $\mathrm{refl}$.
:::

::: solution exr:eqvt-two-times
Định nghĩa $\varphi : \mathbf{2} \times A \to A + A$ nhờ quy nạp theo cặp rồi theo $\mathbf{2}$, với $\varphi((0_{\mathbf{2}}, a)) := \mathrm{inl}(a)$ và $\varphi((1_{\mathbf{2}}, a)) := \mathrm{inr}(a)$. Định nghĩa $\psi : A + A \to \mathbf{2} \times A$ bởi $\psi(\mathrm{inl}(a)) := (0_{\mathbf{2}}, a)$ và $\psi(\mathrm{inr}(a)) := (1_{\mathbf{2}}, a)$.

Với $\psi \circ \varphi \sim \mathrm{id}$, ta quy nạp theo cặp và theo thành phần thứ nhất của nó. Trong cả hai trường hợp $\psi(\varphi((x, a))) \equiv (x, a)$, nên đường cần tìm là $\mathrm{refl}$. Với $\varphi \circ \psi \sim \mathrm{id}$, ta xét các trường hợp $\mathrm{inl}$ và $\mathrm{inr}$, và lần này cả hai trường hợp cũng được tính thành $\mathrm{refl}$. Phần 2 của @lem:eqvt-biinv-inverse cho $\mathbf{2} \times A \simeq A + A$.
:::

::: solution exr:eqvt-fin-five
Thớ trên $0$ là $\{1, 4\}$, thớ trên $1$ là $\{3\}$ và thớ trên $2$ là $\{0, 2\}$. Số phần tử của chúng là $2$, $1$ và $2$, và tổng là $5$.

Thớ $\mathrm{fib}_f(0)$ có các phần tử $(1, \mathrm{refl}_0)$ và $(4, \mathrm{refl}_0)$. Từ một đường giữa chúng, nhờ $\mathrm{ap}_{\mathrm{pr}_1}$, ta được một đường $1 = 4$ trong $\mathrm{Fin}(5)$. Như trong @ex:eqvt-fin-fibres, theo @thm:pths-coproduct, kiểu đường này tương đương với $\mathbf{0}$, vì $1$ và $4$ có tên khác nhau. Một phép co rút $(c, K)$ của $\mathrm{fib}_f(0)$ sẽ cho đường $K((1, \mathrm{refl}))^{-1} \bullet K((4, \mathrm{refl}))$, nên ta có một ánh xạ $\mathrm{isContr}(\mathrm{fib}_f(0)) \to \mathbf{0}$.

Chương trình tìm các thớ bằng một lượt đi qua các điểm.

```go file=examples/F11/equivalences/equivalences.go region=fibers
// Fibers returns the fibers of f : {0, ..., n-1} -> {0, ..., m-1}. The entry b lists, in increasing order,
// the points x with f[x] = b. The entry is empty when b has no preimage.
func Fibers(f []int, m int) [][]int {
    out := make([][]int, m)
    for b := range out {
        out[b] = []int{}
    }
    for x, b := range f {
        out[b] = append(out[b], x)
    }
    return out
}

// ContractibleFibers reports whether every fiber of f has exactly one point. This is the finite form of
// a contractible map.
func ContractibleFibers(f []int, m int) bool {
    for _, fib := range Fibers(f, m) {
        if len(fib) != 1 {
            return false
        }
    }
    return true
}
```

Phép kiểm thử của nó kiểm tra danh sách `[[1 4] [3] [0 2]]`, và kiểm tra rằng $f$ có một nghịch đảo phải và không có nghịch đảo trái.
:::

::: solution exr:eqvt-retract-prop
Cho $c(b, b') : b = b'$ với mọi $b, b' : B$. Với $x, y : A$, đặt
$$H(x)^{-1} \bullet \mathrm{ap}_r\bigl(c(s(x), s(y))\bigr) \bullet H(y) : x = y.$$
Ba phần của nó có các kiểu $x = r(s(x))$, $r(s(x)) = r(s(y))$ và $r(s(y)) = y$.
:::

::: solution exr:eqvt-swap-not-id
Theo @ex:eqvt-swap, có dữ liệu $(s, \eta, \varepsilon', \tau) : \mathrm{isHAE}(s)$ với $\varepsilon'(0_{\mathbf{2}}) \equiv \mathrm{refl}$ và $\varepsilon'(1_{\mathbf{2}}) \equiv \mathrm{refl}$. Theo phần 1 của @thm:eqvt-contractible-fibres, $s$ là một ánh xạ có thớ co rút được. Tâm của thớ trên $0_{\mathbf{2}}$ là $(1_{\mathbf{2}}, \mathrm{refl}_{0_{\mathbf{2}}})$, và tâm của thớ trên $1_{\mathbf{2}}$ là $(0_{\mathbf{2}}, \mathrm{refl}_{1_{\mathbf{2}}})$.

Cho $H : s \sim \mathrm{id}_{\mathbf{2}}$. Khi đó $H(0_{\mathbf{2}}) : s(0_{\mathbf{2}}) = 0_{\mathbf{2}}$, và $s(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$. Vậy $H(0_{\mathbf{2}})^{-1} : 0_{\mathbf{2}} = 1_{\mathbf{2}}$, và @prop:mltt-true-false biến nó thành một phần tử của $\mathbf{0}$. Ánh xạ $H \mapsto$ (phần tử này) có kiểu $(s \sim \mathrm{id}_{\mathbf{2}}) \to \mathbf{0}$.
:::

::: solution exr:eqvt-two-of-six
Phần 1 của @lem:eqvt-biinv-inverse cho các nghịch đảo kèm hai đồng luân: $(k, \eta, \varepsilon)$ của $g \circ f$ và $(k', \eta', \varepsilon')$ của $h \circ g$.

Ánh xạ $k' \circ h$ là một nghịch đảo trái của $g$: ta có $(k' \circ h) \circ g \equiv k' \circ (h \circ g)$, và $\eta' : k' \circ (h \circ g) \sim \mathrm{id}_B$. Ánh xạ $f \circ k$ là một nghịch đảo phải của $g$: ta có $g \circ (f \circ k) \equiv (g \circ f) \circ k$, và $\varepsilon : (g \circ f) \circ k \sim \mathrm{id}_C$. Vậy $((k' \circ h, \eta'), (f \circ k, \varepsilon)) : \mathrm{biinv}(g)$.

Bây giờ $g$ và $g \circ f$ là các tương đương, nên theo phần 2 của @prop:eqvt-two-of-three, $f$ là một tương đương. Ngoài ra $g$ và $h \circ g$ là các tương đương, nên theo phần 3 của @prop:eqvt-two-of-three, áp dụng cho $g$ và $h$, $h$ là một tương đương. Mỗi bước dùng các nghịch đảo kèm hai đồng luân, lấy từ phần 1 của @lem:eqvt-biinv-inverse.
:::

::: solution exr:eqvt-coproduct-paths
Hãy dùng @thm:eqvt-fundamental-identity với đáy $A + B$, điểm $\mathrm{inl}(a_0)$, họ $\mathrm{code}$ và $b := \mathrm{refl}_{a_0} : \mathrm{code}(\mathrm{inl}(a_0))$. Ta chứng minh phát biểu 2: kiểu $\sum_{z : A + B} \mathrm{code}(z)$ là co rút được.

Tâm là $(\mathrm{inl}(a_0), \mathrm{refl}_{a_0})$. Với $(z, c)$, ta quy nạp theo cặp và xét các trường hợp của $z$. Nếu $z \equiv \mathrm{inr}(b')$ thì $c : \mathbf{0}$, và hàm khử của $\mathbf{0}$ cho đường cần tìm. Nếu $z \equiv \mathrm{inl}(a)$ thì $c : a_0 = a$, với đầu mút $a$ tự do. Quy nạp đường có gốc theo $c$ đưa về trường hợp $(\mathrm{inl}(a_0), \mathrm{refl}_{a_0})$, và đường cần tìm là $\mathrm{refl}$.

Phát biểu 1, áp dụng cho $\kappa$ với $\mathrm{refl}$, cho biết mỗi $\kappa_z : (\mathrm{inl}(a_0) = z) \to \mathrm{code}(z)$ là một tương đương.

Chứng minh của @thm:pths-coproduct định nghĩa các ánh xạ mã hóa và giải mã và dựng hai họ đường, (E1) và (E2). Ở đây ta dựng một phép co rút, nhờ một lần xét các trường hợp và một lần quy nạp đường có gốc. Định lý dựng nghịch đảo cho ta.
:::

::: solution exr:eqvt-composite-fibre
Vế trái là $\sum_{a : A} (g(f(a)) = c)$. Vế phải có các phần tử $((b, \beta), (a, \alpha))$ với $\beta : g(b) = c$ và $\alpha : f(a) = b$. Định nghĩa
$$\Phi((a, \gamma)) := \bigl((f(a), \gamma), (a, \mathrm{refl}_{f(a)})\bigr), \qquad \Psi\bigl(((b, \beta), (a, \alpha))\bigr) := \bigl(a, \mathrm{ap}_g(\alpha) \bullet \beta\bigr).$$
Thứ nhất, $\Psi(\Phi((a, \gamma))) \equiv (a, \mathrm{refl} \bullet \gamma)$, vì $\mathrm{ap}_g(\mathrm{refl}) \equiv \mathrm{refl}$. Đường đơn vị bên trái $\mathrm{lu}_\gamma : \mathrm{refl} \bullet \gamma = \gamma$ của @exr:pths-left-unit, sau khi chuyển qua $\mathrm{ap}$ của $t \mapsto (a, t)$, cho $\Psi \circ \Phi \sim \mathrm{id}$.

Thứ hai,
$$\Phi(\Psi(((b, \beta), (a, \alpha)))) \equiv \bigl((f(a), \mathrm{ap}_g(\alpha) \bullet \beta), (a, \mathrm{refl})\bigr).$$
Ta cần một đường tới $((b, \beta), (a, \alpha))$. Đầu mút $b$ của $\alpha$ là tự do, và $\beta$ phụ thuộc vào $b$, nên ta dùng quy nạp đường có gốc theo $\alpha$ cho mọi $\beta$ cùng một lúc. Với $\alpha \equiv \mathrm{refl}_{f(a)}$ và $b \equiv f(a)$, hai vế là $((f(a), \mathrm{refl} \bullet \beta), (a, \mathrm{refl}))$ và $((f(a), \beta), (a, \mathrm{refl}))$. Đường cần tìm là $\mathrm{ap}$ của $t \mapsto ((f(a), t), (a, \mathrm{refl}))$ trên $\mathrm{lu}_\beta$. Vậy $\Phi \circ \Psi \sim \mathrm{id}$, và phần 2 của @lem:eqvt-biinv-inverse cho tương đương cần chứng minh.
:::

::: solution exr:eqvt-total-counterexample
Định nghĩa $\varphi : \sum_{x : \mathbf{2}} P(x) \to \sum_{x : \mathbf{2}} Q(x)$ nhờ quy nạp theo cặp và xét các trường hợp của $x$. Đặt $\varphi((0_{\mathbf{2}}, u)) := (1_{\mathbf{2}}, \star)$, và trong trường hợp $(1_{\mathbf{2}}, u)$ ta áp dụng hàm khử của $\mathbf{0}$ cho $u$. Định nghĩa $\psi$ theo cùng cách đó, với $\psi((1_{\mathbf{2}}, v)) := (0_{\mathbf{2}}, \star)$ và hàm khử của $\mathbf{0}$ trong trường hợp $(0_{\mathbf{2}}, v)$.

Khi đó $\psi(\varphi((0_{\mathbf{2}}, u))) \equiv (0_{\mathbf{2}}, \star)$, và quy nạp theo $u : \mathbf{1}$ cho một đường từ đó tới $(0_{\mathbf{2}}, u)$. Trường hợp $(1_{\mathbf{2}}, u)$ là rỗng. Cũng như vậy, $\varphi(\psi((1_{\mathbf{2}}, v))) = (1_{\mathbf{2}}, v)$ nhờ quy nạp theo $v$. Phần 2 của @lem:eqvt-biinv-inverse cho tương đương cần chứng minh.

Với $k : \prod_{x : \mathbf{2}} (P(x) \to Q(x))$ ta có $k(0_{\mathbf{2}}, \star) : Q(0_{\mathbf{2}}) \equiv \mathbf{0}$. Vậy $k \mapsto k(0_{\mathbf{2}}, \star)$ là một ánh xạ tới $\mathbf{0}$.

@thm:eqvt-total xuất phát từ một họ ánh xạ $g$ và nói về ánh xạ $\mathrm{tot}(g)$, là ánh xạ giữ nguyên thành phần thứ nhất. Tương đương $\varphi$ đưa $0_{\mathbf{2}}$ tới $1_{\mathbf{2}}$, nên nó không phải là $\mathrm{tot}(g)$ với bất kỳ $g$ nào. Ở đây hoàn toàn không có họ ánh xạ nào, nên giả thiết của phần 2 không thể được thỏa mãn.
:::

::: solution exr:eqvt-qinv-id
Viết $\mathrm{happly}_g := \mathrm{happly}_{g, \mathrm{id}_A}$. Khi đó $\mathrm{happly}_{\mathrm{id}_A}(\mathrm{refl}) \equiv \lambda x.\, \mathrm{refl}_x$. Chứng minh có ba bước, và chỉ Bước 2 dùng giả thiết.

Bước 1: đặt lại các dấu ngoặc. Đặt $T := \sum_{g : A \to A} (g \sim \mathrm{id}_A)$ và $F((g, H)) := (g \sim \mathrm{id}_A)$. Các ánh xạ $(g, (H, H')) \mapsto ((g, H), H')$ và $((g, H), H') \mapsto (g, (H, H'))$ là nghịch đảo của nhau. Cả hai đồng luân là $\mathrm{refl}$ sau khi quy nạp theo các cặp. Vậy kiểu trong bài tập tương đương với $\sum_{t : T} F(t)$.

Bước 2: $T$ là co rút được. Giả thiết cho một nghịch đảo kèm hai đồng luân của mỗi $\mathrm{happly}_g$, và phần 2 của @lem:eqvt-biinv-inverse biến nó thành một phần tử của $\mathrm{biinv}(\mathrm{happly}_g)$. Theo phần 1 của @thm:eqvt-total, $\mathrm{tot}(\mathrm{happly})$ là một tương đương từ $\sum_{g} (g = \mathrm{id}_A)$ tới $T$. Thành phần thứ hai của dữ liệu này là một nghịch đảo phải $(h, \varepsilon)$. Kiểu $\sum_{g} (g = \mathrm{id}_A)$ gồm các đường kết thúc tại $\mathrm{id}_A$, nên nó co rút được theo @sec:eqvt-contractible, với tâm $(\mathrm{id}_A, \mathrm{refl})$. Với $s := h$ và $r := \mathrm{tot}(\mathrm{happly})$, @prop:eqvt-retract-contractible cho biết $T$ là co rút được. Tâm của nó là $r((\mathrm{id}_A, \mathrm{refl})) \equiv (\mathrm{id}_A, \lambda x.\, \mathrm{refl}_x)$, mà ta gọi là $t_0$. Cho $K$ là một phép co rút.

Bước 3: một tổng trên một đáy co rút được. Đặt $K'(t) := K(t_0)^{-1} \bullet K(t)$, khi đó $K'(t) : t_0 = t$, và luật nghịch đảo cho một đường $\omega : K'(t_0) = \mathrm{refl}$. Định nghĩa
$$\Theta((t, u)) := \mathrm{transport}^F(K'(t)^{-1}, u), \qquad \Lambda(u) := (t_0, u),$$
giữa $\sum_{t : T} F(t)$ và $F(t_0)$. Với $u : F(t_0)$, đường $\omega$, sau khi chuyển qua $\mathrm{ap}$ của $q \mapsto \mathrm{transport}^F(q^{-1}, u)$, cho $\Theta(\Lambda(u)) = \mathrm{transport}^F(\mathrm{refl}, u) \equiv u$. Với $(t, u)$, ta cần $(t_0, \Theta((t, u))) = (t, u)$. Theo @thm:pths-sigma-paths, chỉ cần cho $K'(t) : t_0 = t$ và một đường $\mathrm{transport}^F(K'(t), \mathrm{transport}^F(K'(t)^{-1}, u)) = u$. Luật 2 của @prop:pths-transport-laws cho đường thứ hai.

Vậy kiểu này tương đương với $F(t_0) \equiv (\mathrm{id}_A \sim \mathrm{id}_A) \equiv \prod_{x : A} (x = x)$. Hợp thành của các tương đương trong các Bước 1 và 3 là một tương đương theo @prop:eqvt-two-of-three.
:::

::: solution exr:eqvt-transfer
Phần 1 của @lem:eqvt-biinv-inverse cho một nghịch đảo $(g, \eta, \varepsilon)$ của $e$.

Các kiểu co rút được. Nếu $B$ là co rút được, thì $A$ là một cái co rút của $B$ qua $(e, g, \eta)$, và theo @prop:eqvt-retract-contractible, $A$ là co rút được. Nếu $A$ là co rút được, thì $B$ là một cái co rút của $A$ qua $(g, e, \varepsilon)$, với $\varepsilon : e \circ g \sim \mathrm{id}_B$, và ta áp dụng cùng mệnh đề đó.

Các đường giữa các phần tử. Cho $c(x, x') : x = x'$ với mọi $x, x' : A$. Với $y, y' : B$, đường $\varepsilon(y)^{-1} \bullet \mathrm{ap}_e(c(g(y), g(y'))) \bullet \varepsilon(y')$ đi từ $y$ tới $y'$. Đây là @exr:eqvt-retract-prop cho cái co rút qua $(g, e, \varepsilon)$. Ngược lại, cho $d(y, y') : y = y'$ với mọi $y, y' : B$. Với $x, x' : A$, @thm:eqvt-ap-equivalence cho một nghịch đảo $\psi$ của $\mathrm{ap}_e : (x = x') \to (e(x) = e(x'))$. Khi đó $\psi(d(e(x), e(x'))) : x = x'$.
:::

::: solution exr:eqvt-count
Tính bằng tay. Một cặp với $r \circ s = \mathrm{id}$ cần $s$ là một đơn ánh, vì $s(0) = s(1)$ sẽ cho $0 = r(s(0)) = r(s(1)) = 1$. Có $3 \cdot 2 = 6$ đơn ánh $s$. Ánh xạ $r$ đã được xác định trên hai điểm $s(0)$ và $s(1)$, còn điểm thứ ba của $\mathrm{Fin}(3)$ có thể đi tới $0$ hoặc tới $1$. Vậy có $6 \cdot 2 = 12$ cặp.

Một ánh xạ $\mathrm{Fin}(4) \to \mathrm{Fin}(4)$ có đúng một điểm trong mỗi thớ là một song ánh. Một song ánh đưa $0, 1, 2, 3$ tới các giá trị đôi một khác nhau, với $4 \cdot 3 \cdot 2 \cdot 1 = 24$ cách chọn.

Chương trình đếm cả hai số bằng cách duyệt qua tất cả các ánh xạ.

```go file=examples/F11/equivalences/equivalences.go region=count
// RetractPairs counts the pairs (s, r) with s : {0, ..., a-1} -> {0, ..., b-1},
// r : {0, ..., b-1} -> {0, ..., a-1} and r[s[x]] = x for every x.
func RetractPairs(a, b int) int {
    count := 0
    for _, s := range AllMaps(a, b) {
        for _, r := range AllMaps(b, a) {
            if IsIdentity(Compose(s, r)) {
                count++
            }
        }
    }
    return count
}

// CountEquivalences counts the maps {0, ..., n-1} -> {0, ..., n-1} with exactly one point in each fiber.
func CountEquivalences(n int) int {
    count := 0
    for _, f := range AllMaps(n, n) {
        if ContractibleFibers(f, n) {
            count++
        }
    }
    return count
}
```

Phép kiểm thử tìm thấy $12$ và $24$. Nó cũng chạy ba phép thử của @sec:eqvt-adjoint, ở dạng hữu hạn, trên tất cả các ánh xạ giữa các tập có nhiều nhất ba điểm. Các phép thử này lần lượt đòi hỏi đúng một điểm trong mỗi thớ, một nghịch đảo trái và một nghịch đảo phải, và một nghịch đảo hai phía. Trên mỗi ánh xạ, ba câu trả lời trùng nhau.
:::

::: solution exr:eqvt-identity-system
Cố định $a : A$, và áp dụng @thm:eqvt-fundamental-identity với $B := R(a, -)$ và $b := \rho(a)$. Phát biểu 3 chính là giả thiết, với $C := D$ và $c := d$. Vậy ta có phát biểu 1: mỗi họ $h_a$ có kèm một đường $h_a(a, \mathrm{refl}_a) = \rho(a)$ đều gồm các tương đương $h_a(y, -) : (a = y) \to R(a, y)$.

Về tính duy nhất, cho $\omega : h_a(a, \mathrm{refl}_a) = \rho(a)$ và $\omega' : h'_a(a, \mathrm{refl}_a) = \rho(a)$. Ta chứng minh $h_a(y, p) = h'_a(y, p)$ với mọi $y$ và $p : a = y$ nhờ quy nạp đường có gốc theo $p$. Trong trường hợp $p \equiv \mathrm{refl}_a$, đường cần tìm là $\omega \bullet \omega'^{-1}$. Phần này không dùng giả thiết nào về $R$.
:::

::: solution exr:eqvt-pullback-composite
Viết $P := B \times_C D$, với các phần tử $(b, d, \gamma)$ trong đó $\gamma : g(b) = k(d)$, và viết $Q := A \times_B P$, với các phần tử $(a, w, \alpha)$ trong đó $\alpha : f(a) = \pi_1(w)$. Cho $\varpi_1, \varpi_2, \varpi$ là các phép chiếu và đồng luân của $Q$.

Ta dùng tình huống của @prop:eqvt-pullback-paste với $X := Q$, $Y := P$, $Z := D$, $i := f$, $j := g$, $p := \varpi_1$, $q := \pi_1$, $r := k$, $u := \varpi_2$ và $v := \pi_2$. Hình vuông bên trái là $(Q, \varpi_1, \varpi_2, \varpi)$ trên $f$ và $\pi_1$, với $K := \varpi : f \circ \varpi_1 \sim \pi_1 \circ \varpi_2$. Hình vuông bên phải là $(P, \pi_1, \pi_2, \pi)$ trên $g$ và $k$, với $L := \pi : g \circ \pi_1 \sim k \circ \pi_2$. Cả hai là các hình vuông chuẩn của các tích thớ, nên các ánh xạ so sánh của chúng là ánh xạ đồng nhất trên các bộ ba, và cả hai là các hình vuông tích thớ.

Theo @prop:eqvt-pullback-paste, hình vuông ngoài là một hình vuông tích thớ. Đó là $(Q, \varpi_1, \pi_2 \circ \varpi_2, M)$ trên $g \circ f$ và $k$, với
$$M(x) := \mathrm{ap}_g(\varpi(x)) \bullet \pi(\varpi_2(x)) : g(f(\varpi_1(x))) = k(\pi_2(\varpi_2(x))).$$
Vậy ánh xạ so sánh của nó là một tương đương $Q \to A \times_C D$. Trên các phần tử, nó được tính thành
$$\mathrm{gap}_M\bigl((a, (b, d, \gamma), \alpha)\bigr) \equiv \bigl(a, d, \mathrm{ap}_g(\alpha) \bullet \gamma\bigr).$$

Một nghịch đảo tường minh là $(a, d, \delta) \mapsto (a, (f(a), d, \delta), \mathrm{refl}_{f(a)})$. Một hợp thành cho $(a, d, \mathrm{refl} \bullet \delta)$, và $\mathrm{lu}_\delta$ cho đường tới $(a, d, \delta)$. Hợp thành còn lại cho $(a, (f(a), d, \mathrm{ap}_g(\alpha) \bullet \gamma), \mathrm{refl})$. Quy nạp đường có gốc theo $\alpha$, cho mọi $\gamma$ cùng một lúc, đưa về trường hợp $\alpha \equiv \mathrm{refl}$ và $b \equiv f(a)$, và khi đó $\mathrm{lu}_\gamma$ cho đường cần tìm. Mỗi hợp thành trong lời giải này được đọc từ phải sang trái: $g \circ f$ áp dụng $f$ trước.
:::

::: solution exr:eqvt-lean-bijective
Giả thiết `h` là vế phải của `Function.bijective_iff_existsUnique`, nên `.mpr h` là một chứng minh rằng `f` là song ánh. `Equiv.ofBijective` biến nó thành một `Equiv`.

```lean
import Mathlib.Logic.Equiv.Defs
import Mathlib.Logic.Function.Basic

noncomputable example {α β : Type} (f : α → β) (h : ∀ b : β, ∃! a : α, f a = b) :
    α ≃ β := by
  exact Equiv.ofBijective f ((Function.bijective_iff_existsUnique f).mpr h)
```

Lời giải này đã được kiểm tra bằng Lean 4.36.0 và Mathlib trên máy kiểm thử của chúng tôi.

Trong Lean, `∃! a, f a = b` là một mệnh đề, nên nó không cho nghịch ảnh như một dữ liệu. `Equiv.ofBijective` chọn nghịch ảnh bằng tiên đề chọn, và vì thế kết quả là `noncomputable`. Đẳng thức của Lean là một mệnh đề có tính không phân biệt chứng minh, nên một phép co rút của thớ không mang thông tin nào. Trong @thm:eqvt-contractible-fibres, tâm là dữ liệu: ánh xạ $g$ được đọc ra từ tâm. Phép co rút cũng là dữ liệu, vì hai đường trong một kiểu không nhất thiết bằng nhau, và chứng minh của $\eta$ dùng nó.
:::
