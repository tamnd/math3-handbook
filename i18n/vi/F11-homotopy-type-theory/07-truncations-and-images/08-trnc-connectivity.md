---
title: "Tính liên thông của các phép nối và các mặt cầu"
source: content/F11-homotopy-type-theory/07-truncations-and-images/08-trnc-connectivity.md
source_hash: "c6a9beff"
translator: agent
reviewed_by: ""
---

Phép nối $A * B$ của Chương 6 dán mỗi điểm của $A$ với mỗi điểm của $B$. Nếu $A$ và $B$ không có thông tin nào tới những bậc nhất định, thì phép nối của chúng không có thông tin nào tới một bậc cao hơn. Mục này chứng minh cận đó và rút ra hệ quả cho các mặt cầu: $S^n$ là $(n-1)$-liên thông. Công cụ là một bổ đề về việc hợp thành với một ánh xạ áp dụng trước, mà Chương 10 dùng cho định lý Freudenthal.

## Hợp thành với một ánh xạ liên thông áp dụng trước

Phần 1 của @thm:trnc-connected-induction nói rằng hợp thành với một ánh xạ $n$-liên thông áp dụng trước là một tương đương trên các lát cắt của các $n$-kiểu. Với các họ $k$-kiểu có $k \ge n$, phép này không phải là một tương đương, nhưng các thớ của nó có bậc thấp hơn. Trong phát biểu dưới đây, $k - n - 2$ là bậc $\ell \ge -2$ với $k = \ell + n + 2$.

::: lemma lem:trnc-precompose (Hợp thành với một ánh xạ liên thông áp dụng trước) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so connectedness at levels above -1 has no counterpart there"}
Cho $A, B : \mathcal{U}_i$.

1. Cho $n \ge -2$ và $k \ge n$. Cho $f : A \to B$ là $n$-liên thông, và cho $P : B \to \mathcal{U}_j$ là một họ các $k$-kiểu. Khi đó ánh xạ $\mathrm{pre}_f : \prod_{b} P(b) \to \prod_{a} P(f(a))$, $s \mapsto s \circ f$, là $(k - n - 2)$-chặt cụt. Phần này dùng tính ngoại diên của hàm cho $\mathcal{U}_{\max(i, j)}$.
2. Cho $n \ge -1$ và $k \ge n - 1$. Cho $B$ là $n$-liên thông với $b_0 : B$, và cho $P : B \to \mathcal{U}_j$ là một họ các $k$-kiểu. Khi đó ánh xạ $\mathrm{ev}_{b_0} : \prod_{b} P(b) \to P(b_0)$, $s \mapsto s(b_0)$, là $(k - n - 1)$-chặt cụt. Phần này dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$, và tính ngoại diên của hàm cho $\mathcal{U}_{\max(i, j)}$.
:::

Chứng minh dùng một sự kiện về các hình vuông gồm các ánh xạ. Cho $u : X \to Y$ và $v : X' \to Y'$, cho $\alpha : X \to X'$ và $\beta : Y \to Y'$ là các tương đương, và cho $H : \prod_{x} \beta(u(x)) = v(\alpha(x))$. Khi đó với mỗi $y : Y$,
$$ \mathrm{fib}_u(y) \simeq \sum_{x : X} \beta(u(x)) = \beta(y) \simeq \sum_{x : X} v(\alpha(x)) = \beta(y) \simeq \mathrm{fib}_v(\beta(y)). $$
Bước thứ nhất là @thm:eqvt-ap-equivalence cùng với phần 1 của @thm:eqvt-total. Bước thứ hai là phép nối với $H(x)^{-1}$, một tương đương có nghịch đảo là phép nối với $H(x)$, và lại dùng @thm:eqvt-total. Bước thứ ba là phần 1 của @prop:eqvt-type-formers, với dữ liệu nửa liên hợp cho $\alpha$ từ @thm:eqvt-adjointify. Mỗi $y' : Y'$ có một đường $\beta(\beta^{-1}(y')) = y'$, và phép vận chuyển dọc theo đường này là một tương đương giữa các thớ. Vậy mỗi thớ của $v$ tương đương với một thớ của $u$, và $u$ và $v$ chặt cụt ở cùng các bậc, theo phần 2 của @thm:ntyp-closure.

::: proof
Phần 1. Cố định $n$ và $f$. Ta chứng minh khẳng định cho mọi họ các $k$-kiểu trên $B$ trong $\mathcal{U}_j$, bằng quy nạp theo $\ell \ge -2$, trong đó $k = \ell + n + 2$.

Cho $\ell = -2$, nên $k = n$. Khi đó $\mathrm{pre}_f$ là một tương đương theo phần 1 của @thm:trnc-connected-induction. Các thớ của nó co rút được theo phần 1 của @thm:eqvt-contractible-fibres cùng với @thm:eqvt-adjointify, nên nó là $(-2)$-chặt cụt.

Giả sử khẳng định đúng với $\ell$, và cho $P$ là một họ các $(k+1)$-kiểu. Theo @prop:ntyp-truncated-maps ở bậc $\ell + 1 \ge -1$, chỉ cần chỉ ra rằng mỗi ánh xạ
$$ \mathrm{ap}_{\mathrm{pre}_f} : (s = t) \to (s \circ f = t \circ f) $$
là $\ell$-chặt cụt. Cố định $s$ và $t$, và đặt $Q(b) := (s(b) = t(b))$. Mỗi $Q(b)$ là một kiểu đường của $(k+1)$-kiểu $P(b)$, nên là một $k$-kiểu theo @def:ntyp-n-type. Theo giả thiết quy nạp, ánh xạ $\mathrm{pre}'_f : \prod_{b} Q(b) \to \prod_{a} Q(f(a))$ là $\ell$-chặt cụt.

Áp dụng sự kiện về các hình vuông với $u := \mathrm{ap}_{\mathrm{pre}_f}$, $v := \mathrm{pre}'_f$, và với $\alpha$ và $\beta$ là các ánh xạ $\mathrm{happly}$ cho $s, t$ và cho $s \circ f, t \circ f$. Chúng là các tương đương theo @thm:uafe-funext. Với $H$, ta cần $\mathrm{happly}(\mathrm{ap}_{\mathrm{pre}_f}(r)) = \mathrm{happly}(r) \circ f$ với mỗi $r : s = t$. Quy nạp đường có gốc theo $r$, với $t$ tự do, đưa điều này về $r \equiv \mathrm{refl}_s$, nơi cả hai vế đều là $\lambda a.\, \mathrm{refl}_{s(f(a))}$ theo phán đoán. Vậy $\mathrm{ap}_{\mathrm{pre}_f}$ là $\ell$-chặt cụt, giống như $\mathrm{pre}'_f$.

Phần 2. Cho $\hat b_0 : \mathbf{1} \to B$ có giá trị $b_0$. Nó là $(n-1)$-liên thông theo @prop:trnc-point-connected. Phần 1 với $\hat b_0$ ở bậc $n - 1$ chỉ ra rằng $\mathrm{pre}_{\hat b_0} : \prod_b P(b) \to \prod_{t : \mathbf{1}} P(b_0)$ là $(k - n - 1)$-chặt cụt. Ánh xạ $\varphi(g) := g(\star)$ là một tương đương theo phần 2 của @cor:uafe-universal-dependent, và $\varphi \circ \mathrm{pre}_{\hat b_0} \equiv \mathrm{ev}_{b_0}$. Sự kiện về các hình vuông, với $\alpha := \mathrm{id}$, $\beta := \varphi$ và $H := \lambda s.\, \mathrm{refl}$, kết thúc chứng minh.
:::

Ở Chương 10, phần 2 được dùng với hai kiểu có điểm gốc $A$ và $B$ lần lượt là $n$-liên thông và $m$-liên thông, với $n, m \ge 0$. Với một họ $P$ các $(n + m)$-kiểu trên $A \times B$, ánh xạ $\mathrm{ev}_{b_0}$ trên $\prod_b P(a, b)$ là $(n - 1)$-chặt cụt với mỗi $a : A$. Các thớ của nó tạo thành một họ các $(n-1)$-kiểu trên $A$, và phần 1 của @thm:trnc-connected-induction áp dụng cho họ này dọc theo ánh xạ $(n-1)$-liên thông $\hat a_0 : \mathbf{1} \to A$.

## Phép nối

::: theorem thm:trnc-join-connectivity (Tính liên thông của một phép nối) {lean="none: Lean has no higher inductive types, and its types are sets up to the proof irrelevant equality of Prop, so the join and its connectivity have no counterpart there"}
Cho $n, m \ge -2$, và cho $A, B : \mathcal{U}_i$ với $A$ là $n$-liên thông và $B$ là $m$-liên thông. Khi đó $A * B$ là $(n + m + 2)$-liên thông. Chứng minh dùng tính ngoại diên của hàm cho $\mathcal{U}_i$.
:::

Ta dùng chiều ngược lại của @cor:trnc-connected-constant. Vậy ta chỉ ra rằng $\mathrm{const} : Y \to (A * B \to Y)$ là một tương đương với mỗi $(n+m+2)$-kiểu $Y : \mathcal{U}_i$. Một ánh xạ đi ra từ $A * B$ là một cặp ánh xạ $h$ và $k$ kèm các đường $h(a) = k(b)$. Trước hết ta cố định $k$. Với mỗi $a$, dữ liệu còn lại tạo thành một thớ của $Y \to (B \to Y)$, là một $n$-kiểu theo @lem:trnc-precompose, và khi đó tính liên thông của $A$ loại bỏ sự phụ thuộc vào $a$.

::: proof
Đặt $K := n + m + 2$, cố định một $K$-kiểu $Y : \mathcal{U}_i$, và cho $c_B : Y \to (B \to Y)$, $c_B(y) := \lambda b.\, y$.

Bước 1: các thớ của $c_B$ là các $n$-kiểu. Ánh xạ $B \to \mathbf{1}$ là $m$-liên thông, vì $B$ là $m$-liên thông. Áp dụng phần 1 của @lem:trnc-precompose cho nó và cho họ hằng $Y$ trên $\mathbf{1}$, một họ các $K$-kiểu với $K \ge m$. Vậy $\mathrm{pre} : (\mathbf{1} \to Y) \to (B \to Y)$ là $(K - m - 2)$-chặt cụt, tức là $n$-chặt cụt. Cho $\psi(y) := \lambda t.\, y$, một tương đương $Y \simeq (\mathbf{1} \to Y)$ theo phần 2 của @cor:uafe-universal-dependent. Khi đó $\mathrm{pre} \circ \psi \equiv c_B$. Sự kiện về các hình vuông trước chứng minh của @lem:trnc-precompose, với $\alpha := \psi$ và $\beta := \mathrm{id}$, chỉ ra rằng $c_B$ là $n$-chặt cụt. Viết $F(k) := \mathrm{fib}_{c_B}(k)$.

Bước 2: một dãy các tương đương. Ta có
$$ \begin{aligned} (A * B \to Y) &\simeq \textstyle\sum_{k : B \to Y} \sum_{h : A \to Y} \prod_{a, b} \bigl(h(a) = k(b)\bigr) \\ &\simeq \textstyle\sum_{k} \prod_{a} \sum_{y : Y} \prod_{b} \bigl(y = k(b)\bigr) \simeq \textstyle\sum_{k} \bigl(A \to F(k)\bigr) \\ &\simeq \textstyle\sum_{k} F(k) \simeq Y. \end{aligned} $$
Bước thứ nhất là phần 1 của @prop:hits-joins-maps, với thứ tự của $h$ và $k$ được đổi cho nhau. Bước thứ hai là @prop:uafe-choice trong mỗi thớ, cùng với @thm:eqvt-total. Bước thứ ba dùng $\mathrm{happly} : (c_B(y) = k) \simeq \prod_b (y = k(b))$ của @thm:uafe-funext, cùng với @thm:eqvt-total và @cor:uafe-pi-fibrewise. Bước thứ tư là nghịch đảo của $\mathrm{const} : F(k) \simeq (A \to F(k))$, có được từ @cor:trnc-connected-constant, vì $A$ là $n$-liên thông và $F(k)$ là một $n$-kiểu. Bước cuối là @prop:eqvt-total-fibres.

Bước 3: dãy này là $\mathrm{const}$. Cho $e : Y \to (A * B \to Y)$ là nghịch đảo của dãy, một tương đương. Theo dõi $y$ từ bên phải. Nó đi tới $(c_B(y), (y, \mathrm{refl}))$, rồi tới $(c_B(y), \lambda a.\, (y, \mathrm{refl}))$ và $(c_B(y), \lambda a.\, (y, \lambda b.\, \mathrm{refl}))$, và rồi tới bộ ba $(\lambda a.\, y, \lambda b.\, y, \lambda a.\, \lambda b.\, \mathrm{refl})$ gồm các ánh xạ và các đường. Ánh xạ của @prop:hits-joins-maps đưa $\mathrm{const}(y)$ tới bộ ba với các đường $\mathrm{ap}_{\mathrm{const}(y)}(\mathrm{glue}(a, b))$. Mỗi đường đó bằng $\mathrm{refl}_y$, nhờ quy nạp đường: $\mathrm{ap}$ của một ánh xạ hằng đưa mỗi đường tới $\mathrm{refl}$. Tính ngoại diên của hàm làm cho hai bộ ba bằng nhau. Vậy $e(y) = \mathrm{const}(y)$, và $\mathrm{const}$ là một tương đương theo @lem:eqvt-homotopic-equivalence. @cor:trnc-connected-constant kết thúc chứng minh.
:::

Chứng minh bắt đầu từ $n = m = -2$, và các trường hợp thấp khớp với những ví dụ mà ta kiểm tra được.

1. Cho $n = m = -2$. Khẳng định là $A * B$ là $(-2)$-liên thông, và điều này đúng với mọi kiểu.
2. Cho $A$ là $n$-liên thông và $B := \mathbf{0}$, một kiểu $(-2)$-liên thông nhưng không phải là $(-1)$-liên thông. Khẳng định là $A * \mathbf{0}$ là $n$-liên thông, và cận này chính xác, vì $A * \mathbf{0} \simeq A$. Thật vậy, phép quy nạp của @def:hits-pushout vào họ hằng $A$, với $\mathrm{id}_A$ và ánh xạ rỗng trên $\mathbf{0}$, cho $g : A * \mathbf{0} \to A$ với $g(\mathrm{inl}(a)) \equiv a$. Quy nạp cho $\mathrm{inl}(g(z)) = z$: lấy $\mathrm{refl}$ tại $\mathrm{inl}(a)$, còn các trường hợp $\mathrm{inr}(b)$ và $\mathrm{glue}(a, b)$ thì có $b : \mathbf{0}$.
3. Cho $A := B := \mathbf{0}$. Cận là $-2$, và nó chính xác. Cũng phép quy nạp đó, vào họ hằng $\mathbf{0}$ với ánh xạ rỗng ở cả hai phía, cho một ánh xạ $A * B \to \mathbf{0}$, nên $A * B$ không phải là $(-1)$-liên thông.
4. Cho $A$ và $B$ có phần tử theo nghĩa tồn tại thuần túy, nên $n = m = -1$. Khi đó $A * B$ là $0$-liên thông. Với $A := B := \mathbf{2}$, phép nối là $\Sigma \mathbf{2}$ theo @prop:hits-join-two, tức là đường tròn (@thm:hits-circle-suspension). Nó là $0$-liên thông và không phải là $1$-liên thông, theo @ex:trnc-circle-truncations.

## Mặt cầu

::: corollary cor:trnc-spheres (Các phép treo và các mặt cầu) {lean="none: Lean has no higher inductive types, and its types are sets up to the proof irrelevant equality of Prop, so the spheres and their connectivity have no counterpart there"}

1. Cho $n \ge -2$ và cho $A : \mathcal{U}_i$ là $n$-liên thông. Khi đó $\Sigma A$ là $(n+1)$-liên thông.
2. Với mỗi $n \ge 0$, mặt cầu $S^n$ là $(n-1)$-liên thông.

Chứng minh dùng tính ngoại diên của hàm cho $\mathcal{U}_i$, và cho $\mathcal{U}_0$ trong phần 2.
:::

::: proof
Phần 1. Kiểu $\mathbf{2}$ là $(-1)$-liên thông, vì $\lvert 0_{\mathbf{2}} \rvert$ là một phần tử của $\lVert \mathbf{2} \rVert$. Theo @thm:trnc-join-connectivity, $\mathbf{2} * A$ là $(-1 + n + 2)$-liên thông, tức là $(n+1)$-liên thông. Theo @prop:hits-join-two, $\Sigma A \simeq \mathbf{2} * A$. Phần 3 của @lem:trnc-functor cho $\lVert \Sigma A \rVert_{n+1} \simeq \lVert \mathbf{2} * A \rVert_{n+1}$, và phần 2 của @thm:ntyp-closure làm cho vế trái co rút được.

Phần 2, bằng quy nạp theo $n$. Với $n = 0$, $S^0 \equiv \mathbf{2}$ là $(-1)$-liên thông. Với $n = 1$, phần 1 chỉ ra rằng $\Sigma \mathbf{2}$ là $0$-liên thông. Đường tròn không được định nghĩa là $\Sigma \mathbf{2}$, nên ta dùng tương đương $S^1 \simeq \Sigma \mathbf{2}$ của @thm:hits-circle-suspension và @lem:trnc-functor như trong phần 1. Với $n \ge 1$, $S^{n+1} \equiv \Sigma S^n$ theo @def:hits-spheres. Mặt cầu $S^n$ là $(n-1)$-liên thông theo giả thiết quy nạp, nên theo phần 1, $S^{n+1}$ là $n$-liên thông.
:::

Trường hợp $n = 1$ lặp lại nửa đầu của @ex:trnc-circle-truncations bằng một con đường khác. Cận này chính xác với $n = 0$ và $n = 1$: $\lVert \mathbf{2} \rVert_0 \simeq \mathbf{2}$ theo @cor:trnc-of-ntype, và $S^1$ không phải là $1$-liên thông. Với $n \ge 2$, khẳng định rằng $S^n$ không phải là $n$-liên thông cần một nhóm đồng luân, và Chương 10 chứng minh nó.

::: example ex:trnc-join-table (Phép nối của các mặt cầu tới chiều 3)
Cho $0 \le m, n \le 3$. Mặt cầu $S^m$ là $(m-1)$-liên thông và $S^n$ là $(n-1)$-liên thông, theo @cor:trnc-spheres. Mọi mặt cầu đều nằm trong $\mathcal{U}_0$, nên @thm:trnc-join-connectivity áp dụng được, và $S^m * S^n$ là $(m + n)$-liên thông. @fig:trnc-join cho mười sáu giá trị. Theo @cor:hits-join-of-spheres, $S^m * S^n \simeq S^{m+n+1}$, và @cor:trnc-spheres nói rằng $S^{m+n+1}$ là $(m+n)$-liên thông. Vậy hai cách cho cùng một giá trị. Với $m = n = 1$, cả hai đều nói rằng $S^1 * S^1 \simeq S^3$ là $2$-liên thông.

Hàm Go `JoinTable` trong `examples/F11/truncation` tính bảng này và so sánh mỗi giá trị với độ liên thông $m + n$ của $S^{m+n+1}$. Phép tính hữu hạn này kiểm tra số học của hai cách. Nó không nói gì về bản thân các kiểu, và nó không chỉ ra rằng cận là chính xác.

Hàm `FirstHomology` tính với một không gian chứ không chỉ với cận. Nó nhận một phức hữu hạn và trả về bậc đầu tiên mà ở đó đồng điều rút gọn modulo 2 của phức khác không. Phép nối của các biên của hai đơn hình là một mô hình hữu hạn của $S^m * S^n$. Với mô hình này, bậc đó là $m + n + 1$ trong cả mười sáu trường hợp, lớn hơn một đơn vị so với độ liên thông trong bảng. Chỉ riêng đồng điều không cho tính liên thông: trong tôpô cổ điển, ta còn cần một nhóm cơ bản tầm thường. Một mô hình hữu hạn là một ví dụ, và nó không chứng minh định lý nào của lý thuyết kiểu.
:::

::: figure fig:trnc-join {fig=f11-trnc-join width=0.7}
Độ liên thông của $S^m * S^n$ với $0 \le m, n \le 3$, theo @thm:trnc-join-connectivity. Giá trị ở hàng $m$ và cột $n$ là $m + n$, và các ô đậm hơn có giá trị cao hơn. Đó cũng là độ liên thông của $S^{m+n+1}$.
:::

```go file=examples/F11/truncation/truncation.go region=join
// SphereConnectivity returns n-1, the connectivity of the sphere S^n by
// cor:trnc-spheres.
func SphereConnectivity(n int) int { return n - 1 }

// JoinBound returns n+m+2, the connectivity of a join of an n-connected
// and an m-connected type by thm:trnc-join-connectivity.
func JoinBound(n, m int) int { return n + m + 2 }

// JoinTable returns the connectivity of S^m * S^n from the join theorem,
// for 0 <= m, n < size. It also reports whether each entry equals the
// connectivity of S^(m+n+1).
func JoinTable(size int) ([][]int, bool) {
    t := make([][]int, size)
    agree := true
    for m := range size {
        t[m] = make([]int, size)
        for n := range size {
            t[m][n] = JoinBound(SphereConnectivity(m), SphereConnectivity(n))
            if t[m][n] != SphereConnectivity(m+n+1) {
                agree = false
            }
        }
    }
    return t, agree
}
```

::: check chk:trnc-connectivity

1. Kiểu $\mathbf{1}$ là $n$-liên thông với mọi $n$. @thm:trnc-join-connectivity nói gì về $\mathbf{1} * B$?
2. Trong phần 1 của @lem:trnc-precompose với $k = n$, $\mathrm{pre}_f$ chặt cụt ở bậc nào?
3. Vì sao chứng minh của @cor:trnc-spheres cần @thm:hits-circle-suspension với $n = 1$?
:::
