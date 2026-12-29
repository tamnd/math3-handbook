---
title: "Họ ánh xạ và không gian toàn phần"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/07-eqvt-families.md
source_hash: "69271372"
translator: agent
reviewed_by: ""
---

Một họ ánh xạ giữa hai họ kiểu cho một ánh xạ giữa các không gian toàn phần của chúng. Mục này chỉ ra rằng họ gồm các tương đương khi và chỉ khi ánh xạ toàn phần là một tương đương. Sau đó mục này áp dụng điều ấy cho các đường xuất phát từ một điểm và thu được định lý cơ bản về kiểu đồng nhất, công cụ để tìm một kiểu đường.

## Ánh xạ toàn phần

Cho $P, Q : A \to \mathcal{U}$ và cho $g : \prod_{x : A} (P(x) \to Q(x))$. Ta viết $g_x$ cho $g(x)$. *Ánh xạ toàn phần* của $g$ là
$$\mathrm{tot}(g) : \sum_{x : A} P(x) \to \sum_{x : A} Q(x), \qquad \mathrm{tot}(g)((x, u)) := (x, g_x(u)).$$
Nó giữ điểm $x$ của đáy và áp dụng $g_x$ trong cột phía trên điểm đó, như @fig:eqvt-total cho thấy. Họ $g$ là một **tương đương theo từng thớ** (fiberwise equivalence) nếu mỗi $g_x$ là một tương đương.

::: figure fig:eqvt-total {fig=f11-eqvt-total width=0.85}
Một họ ánh xạ trên một đáy có ba điểm. Phía trên mỗi điểm $x$ của đáy là cột $P(x)$ ở bên trái và cột $Q(x)$ ở bên phải. Các mũi tên giữa chúng vẽ ánh xạ $g_x$, và gộp lại chúng tạo thành ánh xạ $\mathrm{tot}(g)$ giữa các không gian toàn phần. Thớ của $\mathrm{tot}(g)$ trên điểm $(1, 0)$, điểm thấp nhất của cột $Q(1)$, được đánh dấu. Nó có hai điểm, giống như thớ của $g_1$ trên $0$.
:::

Với các tập hữu hạn, hình vẽ nói rằng $\mathrm{tot}(g)$ là một song ánh khi và chỉ khi mỗi $g_x$ là một song ánh. Lấy $A := \mathbf{2}$, $P(0_{\mathbf{2}}) := Q(0_{\mathbf{2}}) := \mathrm{Fin}(2)$, $P(1_{\mathbf{2}}) := Q(1_{\mathbf{2}}) := \mathrm{Fin}(1)$, với $g_{0_{\mathbf{2}}}$ là phép đổi chỗ và $g_{1_{\mathbf{2}}}$ là ánh xạ đồng nhất. Khi đó $\mathrm{tot}(g)$ đổi chỗ $(0_{\mathbf{2}}, 0)$ và $(0_{\mathbf{2}}, 1)$, và giữ nguyên $(1_{\mathbf{2}}, 0)$. Thớ của $\mathrm{tot}(g)$ trên một điểm $(x, v)$ gồm các cặp có thành phần thứ nhất là $x$, nên nó là một bản sao của thớ của $g_x$ trên $v$. Bổ đề tiếp theo chứng minh điều này trong lý thuyết kiểu.

::: lemma lem:eqvt-fibres-agree (Các thớ của một ánh xạ toàn phần) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $g : \prod_{x : A} (P(x) \to Q(x))$, $x : A$ và $v : Q(x)$. Khi đó $\mathrm{fib}_{\mathrm{tot}(g)}((x, v)) \simeq \mathrm{fib}_{g_x}(v)$, qua các ánh xạ $\psi$ và $\varphi$ đưa $((x, u), \mathrm{refl})$ và $(u, \mathrm{refl})$ tới nhau.
:::

::: proof
Ta định nghĩa $\varphi$ và $\psi$ trên mọi $w : \sum_{x : A} Q(x)$, để các đầu mút của các đường được tự do.

Ánh xạ $\varphi_w : \mathrm{fib}_{g_{\mathrm{pr}_1 w}}(\mathrm{pr}_2 w) \to \mathrm{fib}_{\mathrm{tot}(g)}(w)$ được định nghĩa nhờ hàm khử của Σ, với $w \equiv (x, v)$:
$$\varphi_{(x, v)}((u, p)) := \bigl((x, u), \mathrm{ap}_{\iota_x}(p)\bigr), \qquad \iota_x(q) := (x, q).$$
Nó có kiểu đúng, vì $p : g_x(u) = v$ cho $\mathrm{ap}_{\iota_x}(p) : (x, g_x(u)) = (x, v)$, và $(x, g_x(u)) \equiv \mathrm{tot}(g)((x, u))$.

Ánh xạ $\psi_w$ đi theo chiều ngược lại. Một phần tử của $\mathrm{fib}_{\mathrm{tot}(g)}(w)$ là một cặp gồm $(x', u)$ và một đường $e : (x', g_{x'}(u)) = w$. Ta cố định $(x', u)$ và dùng quy nạp đường có gốc theo $e$, với $w$ tự do, và động cơ $C(w, e) := \mathrm{fib}_{g_{\mathrm{pr}_1 w}}(\mathrm{pr}_2 w)$. Trong trường hợp $e \equiv \mathrm{refl}$, ta đặt $\psi(((x', u), \mathrm{refl})) := (u, \mathrm{refl}_{g_{x'}(u)})$.

Đồng luân thứ nhất: $\psi(\varphi((u, p))) = (u, p)$ với $p : g_x(u) = v$. Theo quy nạp đường có gốc theo $p$, với $v$ tự do, ta lấy $p \equiv \mathrm{refl}$. Khi đó $\varphi((u, \mathrm{refl})) \equiv ((x, u), \mathrm{refl})$, vì $\mathrm{ap}$ của $\mathrm{refl}$ là $\mathrm{refl}$, và $\psi$ của phần tử này là $(u, \mathrm{refl})$ theo quy tắc tính. Vậy $\mathrm{refl}$ chứng minh mục tiêu.

Đồng luân thứ hai: $\varphi(\psi(t)) = t$ với $t \equiv ((x', u), e)$. Theo quy nạp đường có gốc theo $e$, với $w$ tự do, ta lấy $e \equiv \mathrm{refl}$. Cả hai vế được tính thành $((x', u), \mathrm{refl})$, và $\mathrm{refl}$ chứng minh mục tiêu. Vậy $\varphi_w$ là một nghịch đảo kèm hai đồng luân của $\psi_w$, và @lem:eqvt-biinv-inverse cho tương đương cần tìm.
:::

::: theorem thm:eqvt-total (Tương đương theo từng thớ và trên không gian toàn phần) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $g : \prod_{x : A} (P(x) \to Q(x))$.

1. Nếu mỗi $g_x$ là một tương đương, thì $\mathrm{tot}(g)$ là một tương đương.
2. Nếu $\mathrm{tot}(g)$ là một tương đương, thì mỗi $g_x$ là một tương đương.
:::

::: proof
Cả hai phần đều đi qua các thớ co rút được, nhờ chu trình của @sec:eqvt-adjoint.

Phần 1. Mỗi $g_x$ là một ánh xạ có thớ co rút được. Cho $w : \sum_{x : A} Q(x)$, và nhờ hàm khử của Σ, lấy $w \equiv (x, v)$. Thớ $\mathrm{fib}_{g_x}(v)$ là co rút được. Theo @lem:eqvt-fibres-agree, thớ $\mathrm{fib}_{\mathrm{tot}(g)}((x, v))$ là một cái co rút của nó, với $s := \psi$, $r := \varphi$ và đồng luân thứ hai của bổ đề. Vậy thớ này là co rút được theo @prop:eqvt-retract-contractible. Do đó $\mathrm{tot}(g)$ là một ánh xạ có thớ co rút được, và phần 2 của @thm:eqvt-contractible-fibres cho thấy nó khả nghịch hai phía.

Phần 2. Bây giờ $\mathrm{tot}(g)$ là một ánh xạ có thớ co rút được. Cho $x : A$ và $v : Q(x)$. Thớ $\mathrm{fib}_{g_x}(v)$ là một cái co rút của kiểu co rút được $\mathrm{fib}_{\mathrm{tot}(g)}((x, v))$, với $s := \varphi$, $r := \psi$ và đồng luân thứ nhất của bổ đề. Vậy nó là co rút được. Do đó $g_x$ là một ánh xạ có thớ co rút được, và vì thế nó khả nghịch hai phía.
:::

Định lý cần một họ ánh xạ trên ánh xạ đồng nhất của $A$. Hai họ có thể có các không gian toàn phần tương đương với nhau mà giữa chúng không có một họ ánh xạ nào cả. @exr:eqvt-total-counterexample cho một cặp họ như thế trên $\mathbf{2}$.

## Định lý cơ bản về kiểu đồng nhất

Cố định $a : A$, một họ $B : A \to \mathcal{U}$ và một phần tử $b : B(a)$. Phép vận chuyển của $b$ cho một họ ánh xạ chính tắc
$$\kappa : \prod_{x : A} \bigl((a = x) \to B(x)\bigr), \qquad \kappa_x(p) := \mathrm{transport}^B(p, b).$$
Nó đưa $\mathrm{refl}_a$ tới $b$ theo phán đoán. Một *họ ánh xạ đưa $\mathrm{refl}$ tới $b$* là một cặp gồm một họ $h : \prod_{x : A} ((a = x) \to B(x))$ và một đường $h_a(\mathrm{refl}_a) = b$. Mỗi cặp như thế trùng với $\kappa$ sai khác một đồng luân. Với $p : a = x$, ta được $h_x(p) = \kappa_x(p)$ nhờ quy nạp đường có gốc theo $p$. Trong trường hợp $p \equiv \mathrm{refl}_a$, đường đã cho $h_a(\mathrm{refl}_a) = b \equiv \kappa_a(\mathrm{refl}_a)$ chứng minh mục tiêu.

::: theorem thm:eqvt-fundamental-identity (Định lý cơ bản về kiểu đồng nhất) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $a : A$, $B : A \to \mathcal{U}$ và $b : B(a)$. Từ mỗi phát biểu trong ba phát biểu sau, ta suy ra được hai phát biểu kia.

1. Với mỗi họ ánh xạ $h$ đưa $\mathrm{refl}$ tới $b$, mỗi $h_x : (a = x) \to B(x)$ là một tương đương.
2. Kiểu $\sum_{x : A} B(x)$ là co rút được.
3. Với mỗi $C : \prod_{x : A} (B(x) \to \mathcal{U})$ và mỗi $c : C(a, b)$, có $s : \prod_{x : A} \prod_{u : B(x)} C(x, u)$ cùng với một đường $s(a, b) = c$.
:::

Phát biểu 3 là quy tắc quy nạp đường có gốc với $B$ thay cho các đường xuất phát từ $a$, và với một thay đổi. Quy tắc tính $s(a, b) = c$ của nó chỉ đúng nhờ một đường, còn quy tắc của @thm:mltt-based-induction là một phán đoán. Định lý này là **định lý cơ bản về kiểu đồng nhất** (fundamental theorem of identity types). Để chứng minh $(a = x) \simeq B(x)$ với mọi $x$, chỉ cần chỉ ra rằng kiểu $\sum_{x : A} B(x)$ co rút được.

::: proof
Ta chứng minh các phát biểu theo thứ tự 1 ⇒ 2 ⇒ 3 ⇒ 2 ⇒ 1 và đưa ra dữ liệu của mỗi bước.

1 ⇒ 2. Áp dụng phát biểu 1 cho $\kappa$ với đường $\mathrm{refl}_b$. Mỗi $\kappa_x$ có một nghịch đảo $\lambda_x$ với các đồng luân $\eta_x$ và $\varepsilon_x$, theo phần 1 của @lem:eqvt-biinv-inverse. Khi đó $\sum_{x : A} B(x)$ là một cái co rút của $\mathrm{singl}(a)$, với $s((x, u)) := (x, \lambda_x(u))$, $r := \mathrm{tot}(\kappa)$ và đồng luân $(x, u) \mapsto \mathrm{ap}_{\iota_x}(\varepsilon_x(u))$, trong đó $\iota_x(u) := (x, u)$ như trước. Theo @prop:eqvt-singleton và @prop:eqvt-retract-contractible, nó là co rút được, với tâm $r((a, \mathrm{refl}_a)) \equiv (a, b)$.

2 ⇒ 3. Cho $K$ là một phép co rút của $\sum_{x : A} B(x)$, và đặt $K'(w) := K((a, b))^{-1} \bullet K(w)$. Khi đó $K'(w) : (a, b) = w$, và luật nghịch đảo cho một đường $\ell : K'((a, b)) = \mathrm{refl}$. Đặt $\hat C((x, u)) := C(x, u)$ và
$$s(x, u) := \mathrm{transport}^{\hat C}\bigl(K'((x, u)), c\bigr).$$
Khi đó $\mathrm{ap}$ của $q \mapsto \mathrm{transport}^{\hat C}(q, c)$ trên $\ell$ là một đường $s(a, b) = \mathrm{transport}^{\hat C}(\mathrm{refl}, c) \equiv c$.

3 ⇒ 2. Lấy $C(x, u) := ((a, b) = (x, u))$ và $c := \mathrm{refl}_{(a, b)}$. Phát biểu 3 cho $s(x, u) : (a, b) = (x, u)$ với mọi $x$ và $u$, và nhờ hàm khử của Σ, đây là một phép co rút với tâm $(a, b)$.

2 ⇒ 1. Ánh xạ $\mathrm{tot}(\kappa) : \mathrm{singl}(a) \to \sum_{x : A} B(x)$ đi giữa hai kiểu co rút được. Mỗi ánh xạ $f : X \to Y$ như thế là một tương đương. Cho $(c_X, K_X)$ và $(c_Y, K_Y)$ là các tâm và các phép co rút, và cho $g$ là ánh xạ hằng có giá trị $c_X$. Khi đó $K_X(x) : g(f(x)) = x$, và $K_Y(f(c_X))^{-1} \bullet K_Y(y) : f(g(y)) = y$. Vậy $\mathrm{tot}(\kappa)$ là một tương đương, và theo phần 2 của @thm:eqvt-total, mỗi $\kappa_x$ là một tương đương. Cho $h$ là một họ ánh xạ đưa $\mathrm{refl}$ tới $b$. Theo đoạn văn trước định lý, nó trùng với $\kappa$ sai khác một đồng luân, nên mỗi $h_x$ là một tương đương theo @lem:eqvt-homotopic-equivalence.
:::

::: example ex:eqvt-nat-codes (Trở lại các mã của các số tự nhiên)
Chương 2 đã chứng minh $(m = n) \simeq \mathrm{code}(m, n)$ bằng phương pháp mã hóa và giải mã của @lem:pths-encode-decode (@prop:pths-nat-codes). Chứng minh đó định nghĩa $\mathrm{decode}$ và chứng minh (E1) và (E2). Ở đây ta cố định $m$ và dùng phát biểu 2 với $B := \mathrm{code}(m, -)$ và $b := r(m)$. Khi đó $\kappa_n(p) \equiv \mathrm{encode}_m(n, p)$, và theo định lý, mỗi $\mathrm{encode}_m(n, -)$ là một tương đương. Ta chỉ cần một phép co rút của $\sum_{n : \mathbb{N}} \mathrm{code}(m, n)$ với tâm $(m, r(m))$, dựng bằng quy nạp theo $m$.

Với $m \equiv 0$, tâm là $(0, \star)$. Với $(n, c)$, ta quy nạp theo $n$. Nếu $n \equiv 0$ thì $c : \mathbf{1}$, và quy nạp theo $c$ cho phép ta lấy $c \equiv \star$ và dùng $\mathrm{refl}$. Nếu $n \equiv \mathrm{succ}(n')$ thì $c : \mathbf{0}$, và hàm khử của $\mathbf{0}$ cho đường cần tìm.

Với $m \equiv \mathrm{succ}(m')$, kiểu $\sum_{n} \mathrm{code}(\mathrm{succ}(m'), n)$ là một cái co rút của $\sum_{n} \mathrm{code}(m', n)$. Đặt $\rho((n, c)) := (\mathrm{succ}(n), c)$, có kiểu đúng vì $\mathrm{code}(\mathrm{succ}(m'), \mathrm{succ}(n)) \equiv \mathrm{code}(m', n)$. Định nghĩa $\sigma$ theo các trường hợp của thành phần thứ nhất: $\sigma((0, c))$ lấy từ hàm khử của $\mathbf{0}$, và $\sigma((\mathrm{succ}(n), c)) := (n, c)$. Khi đó $\rho(\sigma((\mathrm{succ}(n), c))) \equiv (\mathrm{succ}(n), c)$, và trường hợp $0$ là rỗng. Theo giả thiết quy nạp và @prop:eqvt-retract-contractible, kiểu này là co rút được, với tâm $(\mathrm{succ}(m'), r(m'))$.

Hai chứng minh dùng cùng một họ và cùng một tâm. Chứng minh này không cần $\mathrm{decode}$, vì định lý tạo ra nghịch đảo từ phép co rút.
:::

::: check chk:eqvt-families

1. Cho $g_x := \mathrm{id}_{P(x)}$ với mỗi $x$. $\mathrm{tot}(g)$ là gì?
2. Trong phát biểu 3 của @thm:eqvt-fundamental-identity, lấy $B(x) := (a = x)$ và $b := \mathrm{refl}_a$. Bạn được quy tắc nào của Chương 1, và điều gì thay đổi?
3. Hãy dùng định lý để chứng minh rằng $\kappa_x$ là một tương đương với $B(x) := (a = x)$ và $b := \mathrm{refl}_a$. Ở đây $\kappa_x(p)$ là gì?
:::
