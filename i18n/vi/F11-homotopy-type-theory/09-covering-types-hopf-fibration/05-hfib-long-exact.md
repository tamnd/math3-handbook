---
title: "Dãy khớp dài"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/05-hfib-long-exact.md
source_hash: "2dd4d759"
translator: agent
reviewed_by: ""
---

Dãy thớ của @fig:hfib-sequence là một dãy các kiểu. Áp dụng $\lVert \cdot \rVert_0$ cho mỗi kiểu và mỗi ánh xạ, ta được một dãy các tập hợp có điểm gốc và các nhóm. Mục này chỉ ra rằng dãy đó khớp: tại mỗi vị trí, các phần tử được đưa tới điểm gốc chính là các phần tử thuộc ảnh của ánh xạ đứng trước. Trước hết ta phát biểu điều này ở bậc $0$, rồi đưa nó lên các bậc cao hơn bằng các không gian vòng.

## Tập hợp có điểm gốc và tính khớp

Với một kiểu có điểm gốc $(X, x_0)$ và $k \ge 0$, đặt $\pi_k(X) := \lVert \Omega^k(X, x_0) \rVert_0$, với điểm gốc là lớp của điểm gốc của $\Omega^k(X, x_0)$. Với một ánh xạ bảo toàn điểm gốc $g$, đặt $\pi_k(g) := \lVert \Omega^k(g) \rVert_0$, và đường tại điểm gốc của nó là ảnh qua $\mathrm{ap}_{\lvert \cdot \rvert_0}$ của đường tại điểm gốc của $\Omega^k(g)$. Với $k \ge 1$, đây là các nhóm và các đồng cấu của @def:scir-homotopy-group và @prop:scir-groups, chỉ sai khác các đẳng cấu ở phần 2 của @prop:scir-groups. Với các ánh xạ, điều này cần một lý do, vì phần 5 ở đó dùng $\Omega(\Omega^{k-1}(g))$ chứ không dùng $\Omega^k(g)$. Các đường $\lambda_{k-1}$ của @lem:scir-loop-shift đưa $\Omega^k(g)$ tới $\Omega(\Omega^{k-1}(g))$, nhờ quy nạp theo $k$ cho mọi ánh xạ bảo toàn điểm gốc. Với $k = 1$, cả hai đều là $\Omega(g)$. Ở bước quy nạp, $\Omega^{k+1}(g) \equiv \Omega^k(\Omega(g))$ và $\lambda_k(X) \equiv \lambda_{k-1}(\Omega X)$, nên giả thiết quy nạp cho $\Omega(g)$ chính là khẳng định. Tập hợp $\pi_0(X) \equiv \lVert X \rVert_0$ không có phép nhân. Theo @lem:hfib-pointed-maps và @lem:trnc-functor, $\pi_k$ đưa hợp thành tới hợp thành, đưa hai ánh xạ có một đồng luân bảo toàn điểm gốc giữa chúng tới hai ánh xạ bằng nhau, và đưa một ánh xạ bảo toàn điểm gốc là một tương đương tới một song ánh.

Cho $g : X \to Y$ và $h : Y \to Z$ là các ánh xạ bảo toàn điểm gốc giữa các tập hợp có điểm gốc. Cặp này khớp tại $Y$ nếu, với mỗi $y : Y$, $h(y) = z_0$ khi và chỉ khi tồn tại thuần túy một $x : X$ với $y = g(x)$. Nói cách khác, hạt nhân của $h$, tức là tập hợp các phần tử nằm trên $z_0$, là ảnh của $g$. Với các ánh xạ tuyến tính, đây là dãy khớp của @def:quo-exact-sequence trong A2. Ở đây ta dùng cùng các từ đó cho các tập hợp có điểm gốc và cho các nhóm.

::: lemma lem:hfib-exact-zero (Tính khớp ở bậc không) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the set truncation of a higher type has no counterpart there"}
Cho $(g, g_0) : (X, x_0) \to (Y, y_0)$ là một ánh xạ bảo toàn điểm gốc, $G := \mathrm{fib}_g(y_0)$ và $j := \mathrm{pr}_1 : G \to X$. Khi đó $\pi_0(G) \to \pi_0(X) \to \pi_0(Y)$, với các ánh xạ $\pi_0(j)$ và $\pi_0(g)$, khớp tại $\pi_0(X)$. Chứng minh dùng các tiên đề đơn trị cho vũ trụ của $X$ và $Y$ và cho vũ trụ kế tiếp.
:::

::: proof
Cho $z : \pi_0(X)$. Cả hai vế của khẳng định đều là mệnh đề, nên nhờ quy nạp trên phép chặt cụt ta có thể lấy $z \equiv \lvert x \rvert_0$. Khi đó $\pi_0(g)(z) \equiv \lvert g(x) \rvert_0$, và @thm:trnc-paths với $n = -1$ cho $(\lvert g(x) \rvert_0 = \lvert y_0 \rvert_0) \simeq \lVert g(x) = y_0 \rVert_{-1}$. Nếu tồn tại thuần túy một $u : g(x) = y_0$ thì $\pi_0(j)$ đưa $\lvert (x, u) \rvert_0$ tới $z$. Ngược lại, cho $w : \pi_0(G)$ với $\pi_0(j)(w) = z$. Tồn tại thuần túy một cặp $(x', u')$ với $w = \lvert (x', u') \rvert_0$, và khi đó $\lvert x' \rvert_0 = \lvert x \rvert_0$, nên tồn tại thuần túy một đường $x' = x$. Vận chuyển $u' : g(x') = y_0$ dọc theo đường này, ta được theo nghĩa tồn tại thuần túy một đường $g(x) = y_0$.
:::

Bổ đề tiếp theo đưa thớ vào bên trong các không gian vòng. Viết $\mathrm{refl}^k$ cho điểm gốc của $\Omega^k(Y, y_0)$.

::: lemma lem:hfib-loops-fibre (Các vòng của một thớ) {lean="none: Lean's Eq is a Prop with proof irrelevance, so loop spaces and homotopy fibers have no content there"}
Cho $g$, $G$ và $j$ như trong @lem:hfib-exact-zero, và $k \ge 0$. Có một ánh xạ bảo toàn điểm gốc $\theta_k : \Omega^k(G) \to \mathrm{fib}_{\Omega^k(g)}(\mathrm{refl}^k)$ là một tương đương, và một đường $\mathrm{pr}_1 \circ \theta_k = \Omega^k(j)$ giữa các ánh xạ bảo toàn điểm gốc. Chứng minh dùng tính ngoại diên của hàm.
:::

::: proof
Đặt $\theta_0 := \mathrm{id}$. Ta dựng $\theta_1$, rồi đi lên nhờ quy nạp theo $k$.

Trường hợp $k = 1$. Đưa về $g_0 \equiv \mathrm{refl}$, và đặt $P(x) := (g(x) = g(x_0))$. Theo @thm:pths-sigma-paths, $\mathrm{split}$ đưa một vòng $w$ tại $(x_0, \mathrm{refl})$ trong $G$ tới một cặp gồm $r : x_0 = x_0$ và $s : \mathrm{transport}^P(r, \mathrm{refl}) = \mathrm{refl}$. Quy nạp đường có gốc cho $\kappa(r) : \mathrm{transport}^P(r, \mathrm{refl}) = \Omega(g)(r)^{-1}$ với mỗi đường $r$ xuất phát từ $x_0$, với $\kappa(\mathrm{refl}) \equiv \mathrm{refl}$. Phép nối với $\kappa(r)^{-1}$, rồi $\mathrm{ap}_{\mathrm{inv}}$ và đường $(t^{-1})^{-1} = t$, cho một tương đương $e_r$ từ kiểu của $s$ tới $\Omega(g)(r) = \mathrm{refl}$, theo @thm:eqvt-ap-equivalence. Đặt $\theta_1 := \mathrm{tot}(e) \circ \mathrm{split}$, một tương đương theo @thm:eqvt-total. Tại $w \equiv \mathrm{refl}$, mọi đường ở đây đều là $\mathrm{refl}$, và điểm gốc của $\mathrm{fib}_{\Omega(g)}(\mathrm{refl})$ là $(\mathrm{refl}, \mathrm{refl})$ khi $g_0 \equiv \mathrm{refl}$. Vậy $\theta_1$ bảo toàn điểm gốc nhờ $\mathrm{refl}$. Cuối cùng, $\mathrm{pr}_1(\theta_1(w)) \equiv \mathrm{pr}_1(\mathrm{split}(w))$, và đó là $\mathrm{ap}_j(w)$ nhờ quy nạp theo $w$, còn $\Omega(j)(w) \equiv \mathrm{refl} \bullet \mathrm{ap}_j(w)$. Đồng luân này là $\mathrm{refl}$ tại $\mathrm{refl}$, nên phần 1 của @lem:hfib-pointed-maps cho đường $\mathrm{pr}_1 \circ \theta_1 = \Omega(j)$.

Bước từ $k$ tới $k + 1$. Gọi $\theta^\Omega_k$ là ánh xạ $\theta_k$ cho ánh xạ bảo toàn điểm gốc $\Omega(g)$, mà thớ trên $\mathrm{refl}$ là $\mathrm{fib}_{\Omega(g)}(\mathrm{refl})$. Đặt
$$ \theta_{k+1} := \theta^\Omega_k \circ \Omega^k(\theta_1) : \Omega^k(\Omega G) \to \mathrm{fib}_{\Omega^k(\Omega g)}(\mathrm{refl}^k) . $$
Kiểu nguồn là $\Omega^{k+1}(G)$ và kiểu đích là $\mathrm{fib}_{\Omega^{k+1}(g)}(\mathrm{refl}^{k+1})$, theo @def:pths-loops. Ánh xạ này là một tương đương theo phần 3 của @lem:hfib-pointed-maps. Theo giả thiết quy nạp và phần 2 của cùng bổ đề đó, $\mathrm{pr}_1 \circ \theta_{k+1} = \Omega^k(\mathrm{pr}_1) \circ \Omega^k(\theta_1) = \Omega^k(\mathrm{pr}_1 \circ \theta_1) = \Omega^{k+1}(j)$.
:::

## Định lý

Cố định $(f, f_0) : (E, e_0) \to (B, b_0)$ với $F$, $i$ và $\delta$ như trong @sec:hfib-fibres. Vì $\Omega^{k+1}(B) \equiv \Omega^k(\Omega B)$, ánh xạ $\pi_k(\delta)$ đi từ $\pi_{k+1}(B)$ tới $\pi_k(F)$. Ta gọi nó là ánh xạ nối $\partial_k := \pi_k(\delta)$. Nó đưa $\lvert q \rvert_0$ tới $\lvert \Omega^k(\delta)(q) \rvert_0$, và $\partial_0(\lvert q \rvert_0) = \lvert (e_0, f_0 \bullet q) \rvert_0$.

::: theorem thm:hfib-long-exact (Dãy khớp dài) {lean="none: Mathlib has exactness of maps as Function.Exact, but no homotopy groups of types; univalence is false in Lean"}
**Dãy khớp dài của một ánh xạ** $f$ là dãy
$$ \begin{aligned} \cdots & \to \pi_{k+1}(E) \to \pi_{k+1}(B) \to \pi_k(F) \to \pi_k(E) \to \pi_k(B) \to \cdots \\ \cdots & \to \pi_1(B) \to \pi_0(F) \to \pi_0(E) \to \pi_0(B) \end{aligned} $$
với các ánh xạ $\pi_k(f)$, $\partial_k$ và $\pi_k(i)$ (@fig:hfib-long-exact). Dãy này khớp tại mỗi vị trí, trừ $\pi_0(B)$. Với $k \ge 1$, các ánh xạ $\pi_k(f)$, $\pi_k(i)$ và $\partial_k$ là các đồng cấu nhóm. Chứng minh dùng các tiên đề đơn trị cho vũ trụ của $E$ và $B$ và cho vũ trụ kế tiếp, và tính ngoại diên của hàm.
:::

::: proof
Có ba loại vị trí. Ta chứng minh tính khớp tại $\pi_k(E)$ cho mỗi ánh xạ bảo toàn điểm gốc, rồi suy ra hai loại còn lại từ các dãy thớ của @prop:hfib-fibre-of-fibre.

Tại $\pi_k(E)$. Với $k = 0$, đây là @lem:hfib-exact-zero cho $f$. Với $k \ge 1$, áp dụng @lem:hfib-exact-zero cho $\Omega^k(f)$. Bổ đề nói rằng hạt nhân của $\pi_k(f) \equiv \pi_0(\Omega^k(f))$ là ảnh của $\pi_0(\mathrm{pr}_1)$, trong đó $\mathrm{pr}_1$ là phép chiếu thứ nhất của $\mathrm{fib}_{\Omega^k(f)}(\mathrm{refl}^k)$. Theo @lem:hfib-loops-fibre, $\pi_k(i) = \pi_0(\mathrm{pr}_1) \circ \pi_0(\theta_k)$, và $\pi_0(\theta_k)$ là một song ánh. Vậy hai ánh xạ này có cùng ảnh.

Tại $\pi_k(F)$. Áp dụng trường hợp thứ nhất cho ánh xạ bảo toàn điểm gốc $i$. Hạt nhân của $\pi_k(i)$ là ảnh của $\pi_k(j)$, với $j : \mathrm{fib}_i(e_0) \to F$. Theo phần 1 của @prop:hfib-fibre-of-fibre, $\pi_k(j) \circ \pi_k(\alpha) = \pi_k(\delta) = \partial_k$, và $\pi_k(\alpha)$ là một song ánh. Vậy ảnh của $\pi_k(j)$ là ảnh của $\partial_k$.

Tại $\pi_{k+1}(B)$. Áp dụng trường hợp thứ nhất cho ánh xạ bảo toàn điểm gốc $j$: hạt nhân của $\pi_k(j)$ là ảnh của $\pi_k(j')$. Vì $\pi_k(\alpha)$ là một song ánh và $\partial_k = \pi_k(j) \circ \pi_k(\alpha)$, hạt nhân của $\partial_k$ là nghịch ảnh qua $\pi_k(\alpha)$ của ảnh của $\pi_k(j')$. Ảnh ấy là ảnh của $\pi_k(j' \circ \alpha')$, vì $\pi_k(\alpha')$ là một song ánh, và theo phần 2 của @prop:hfib-fibre-of-fibre, nó là ảnh của $\pi_k(\alpha) \circ \pi_k(\mathrm{inv} \circ \Omega(f))$. Vậy hạt nhân của $\partial_k$ là ảnh của $\pi_k(\mathrm{inv} \circ \Omega(f))$. Còn phải bỏ dấu đi. Ánh xạ $\mathrm{inv}_E$ trên $\Omega(E, e_0)$ là một tương đương, và $\mathrm{inv} \circ \Omega(f) \circ \mathrm{inv}_E = \Omega(f)$ dưới dạng các ánh xạ bảo toàn điểm gốc: $\Omega(f)(r^{-1}) = \Omega(f)(r)^{-1}$ theo các luật grupoit, và đồng luân này bảo toàn điểm gốc sau khi ta đưa về $f_0 \equiv \mathrm{refl}$. Vậy ảnh của $\pi_k(\mathrm{inv} \circ \Omega(f))$ là ảnh của $\pi_k(\Omega(f)) \equiv \pi_{k+1}(f)$.

Với $k \ge 1$, phần 5 của @prop:scir-groups cho biết $\pi_k(f)$, $\pi_k(i)$ và $\pi_k(\delta)$ là các đồng cấu. Nhóm $\pi_k(\Omega B)$ là nhóm $\pi_{k+1}(B)$, theo phần 2 của @prop:scir-groups và $\lambda_k(B) \equiv \lambda_{k-1}(\Omega B)$. Vậy $\partial_k$ là một đồng cấu.
:::

::: figure fig:hfib-long-exact {fig=f11-hfib-long-exact width=0.9}
Dãy khớp dài vẽ như một cầu thang. Mỗi hàng chứa $\pi_k(F)$, $\pi_k(E)$ và $\pi_k(B)$, và ánh xạ nối $\partial_k$ đi từ cuối hàng $k+1$ tới đầu hàng $k$. Các hàng với $k \ge 1$ gồm các nhóm. Hàng dưới cùng gồm các tập hợp có điểm gốc, và dãy dừng lại ở $\pi_0(B)$.
:::

::: pitfall pit:hfib-degree-zero (Hạt nhân ở bậc không)
Ở bậc $0$, hạt nhân của $\pi_0(f)$ là tập hợp các phần tử được đưa tới điểm gốc, không phải là một nhóm con, và $\partial_0$ không phải là một đồng cấu. Vậy tính khớp chỉ cho biết các hạt nhân, và một ánh xạ bảo toàn điểm gốc giữa các tập hợp có hạt nhân tầm thường thì không nhất thiết là đơn ánh. Chẳng hạn, ánh xạ bảo toàn điểm gốc $\mathrm{Fin}(3) \to \mathbf{2}$ đưa $0$ tới $0_{\mathbf{2}}$ và đưa cả $1$ và $2$ tới $1_{\mathbf{2}}$ có hạt nhân tầm thường, nhưng nó không là đơn ánh.

Với $\partial_0$, các đường của $F$ cho nhiều hơn tính khớp: $\partial_0(g) = \partial_0(h)$ khi và chỉ khi $h = c g$ với một $c$ nào đó thuộc ảnh của $\pi_1(f)$. Thật vậy, theo @thm:trnc-paths và @thm:pths-sigma-paths, $\partial_0(\lvert q \rvert_0) = \partial_0(\lvert q' \rvert_0)$ khi và chỉ khi tồn tại thuần túy một vòng $r$ tại $e_0$ với $q' = \Omega(f)(r)^{-1} \bullet q$. Vậy $\partial_0$ là đơn ánh nếu hạt nhân của nó tầm thường. Với $\pi_0(f)$ thì không có quy tắc nào như thế.
:::

::: example ex:hfib-les-circle (Dãy của phủ phổ dụng của đường tròn)
Đặt $R := \sum_{x : S^1} \mathrm{code}(x)$, với điểm gốc $(\mathrm{base}, \mathrm{zero})$, và xét $\mathrm{pr}_1 : R \to S^1$, bảo toàn điểm gốc nhờ $\mathrm{refl}$. Thớ của nó trên $\mathrm{base}$ tương đương với $\mathrm{code}(\mathrm{base}) \equiv \mathbb{Z}$ theo @prop:eqvt-fibre-projection, và $R$ co rút được theo @prop:scir-cover-contractible. Vậy $\pi_k(R)$ tầm thường với mỗi $k \ge 0$, và dãy trở thành
$$ \cdots \to \mathbf{1} \to \pi_{k+1}(S^1) \to \pi_k(\mathbb{Z}) \to \mathbf{1} \to \cdots \to \mathbf{1} \to \pi_1(S^1) \to \pi_0(\mathbb{Z}) \to \mathbf{1} . $$
Với $k \ge 1$, $\partial_k$ là một đồng cấu có hạt nhân tầm thường, nên nó là đơn ánh, và nó là toàn ánh theo tính khớp. Vậy $\pi_{k+1}(S^1) \cong \pi_k(\mathbb{Z})$, và nhóm này tầm thường vì $\mathbb{Z}$ là một tập hợp. Ở bậc $0$, tính khớp tại $\pi_0(\mathbb{Z})$ làm cho $\partial_0$ là toàn ánh, và tính khớp tại $\pi_1(S^1)$ cho hạt nhân tầm thường. Tính khớp không chỉ ra rằng $\partial_0$ là đơn ánh (@pit:hfib-degree-zero). Qua $\psi$ của @prop:eqvt-fibre-projection, $\partial_0(\lvert q \rvert_0)$ là $\mathrm{transport}^{\mathrm{code}}(q, \mathrm{zero}) = \mathrm{encode}(\mathrm{base}, q)$. Vậy tính đơn ánh có được từ @thm:scir-loops, hoặc từ quy tắc cho $\partial_0$ trong khung “Lỗi hay gặp” ở trên.
:::

::: example ex:hfib-transitive (Các không gian toàn phần liên thông)
Cho $A$ là một kiểu $0$-liên thông với điểm gốc $a_0$, cho $P$ là một phủ, và lấy $(a_0, x_0)$ làm điểm gốc của $\sum_a P(a)$. Khi đó $\sum_a P(a)$ là $0$-liên thông khi và chỉ khi tác động của @thm:hfib-coverings lên $P(a_0)$ là bắc cầu, theo nghĩa của @def:act-fixed-points với “tồn tại thuần túy một $g$”.

Thớ của $\mathrm{pr}_1$ trên $a_0$ là $P(a_0)$, và $\pi_0(P(a_0)) \simeq P(a_0)$, vì $P(a_0)$ là một tập hợp. Phần cuối của dãy là $\pi_1(A) \to P(a_0) \to \pi_0(\sum_a P(a)) \to \pi_0(A)$, và $\pi_0(A)$ co rút được. Tính khớp tại $\pi_0(\sum_a P(a))$ làm cho ánh xạ $x \mapsto \lvert (a_0, x) \rvert_0$ là toàn ánh. Tính khớp tại $P(a_0)$ nói rằng $\lvert (a_0, x) \rvert_0$ là điểm gốc khi và chỉ khi tồn tại thuần túy một $g$ với $x = \partial_0(g)$. Ở đây $\partial_0(\lvert q \rvert_0) = \mathrm{transport}^P(q, x_0) = \lvert q \rvert_0^{-1} \cdot x_0$. Vậy toàn bộ $\pi_0(\sum_a P(a))$ chỉ là điểm gốc khi và chỉ khi mỗi $x$ có dạng $g \cdot x_0$ theo nghĩa tồn tại thuần túy, tức là khi tác động là bắc cầu.
:::

## Các ánh xạ liên thông

::: proposition prop:hfib-connected-map (Ánh xạ liên thông trên các nhóm đồng luân) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so connected maps and homotopy groups of types have no counterpart there"}
Cho $n \ge -1$ và cho $f : E \to B$ là một ánh xạ bảo toàn điểm gốc và $n$-liên thông.

1. Với $0 \le k \le n$, ánh xạ $\pi_k(f)$ là một song ánh, và là một đẳng cấu nhóm khi $k \ge 1$.
2. Ánh xạ $\pi_{n+1}(f)$ là toàn ánh.

Chứng minh dùng các tiên đề đơn trị cho vũ trụ của $E$ và $B$ và cho vũ trụ kế tiếp, và tính ngoại diên của hàm.
:::

::: proof
Thớ $F$ là $n$-liên thông. Theo phần 2 của @prop:scir-vanishing, $\pi_k(F)$ tầm thường với $1 \le k \le n$. Với $n \ge 0$, $\pi_0(F) \equiv \lVert F \rVert_0$ cũng co rút được, theo @lem:trnc-connected-lower.

Phần 1 với $k = 0$. Ánh xạ $f$ là $0$-liên thông theo @lem:trnc-connected-lower, nên $\pi_0(f) \equiv \lVert f \rVert_0$ là một tương đương theo @cor:trnc-connected-truncation.

Phần 1 với $1 \le k \le n$. Hạt nhân của $\pi_k(f)$ là ảnh của $\pi_k(F)$, và ảnh này tầm thường. Một đồng cấu có hạt nhân tầm thường là đơn ánh. Ảnh của $\pi_k(f)$ là hạt nhân của $\partial_{k-1} : \pi_k(B) \to \pi_{k-1}(F)$. Đích của ánh xạ này tầm thường nếu $k \ge 2$ và co rút được nếu $k = 1$, nên hạt nhân đó là toàn bộ $\pi_k(B)$.

Phần 2. Nếu $n \ge 0$, ảnh của $\pi_{n+1}(f)$ là hạt nhân của $\partial_n$, mà đích $\pi_n(F)$ tầm thường hoặc co rút được, như trong phần 1. Nếu $n = -1$ thì $f$ là một toàn ánh. Với $z : \lVert B \rVert_0$, việc $z$ thuộc ảnh là một mệnh đề, nên ta có thể lấy $z \equiv \lvert b \rvert_0$. Tồn tại thuần túy một $(e, u) : \mathrm{fib}_f(b)$, và khi đó $\pi_0(f)(\lvert e \rvert_0) = \lvert b \rvert_0$.
:::

Trong tôpô, một ánh xạ thường được gọi là $n$-liên thông khi nó cho các đẳng cấu ở các bậc dưới $n$ và một toàn ánh ở bậc $n$. Trong cuốn sách này, chỉ số nói về các thớ, nên ở đây cùng ánh xạ đó là $(n-1)$-liên thông.

::: check chk:hfib-long-exact

1. Trong dãy của @ex:hfib-les-circle, hai sự kiện nào làm cho $\partial_1 : \pi_2(S^1) \to \pi_1(\mathbb{Z})$ là một đẳng cấu?
2. Vì sao tính khớp tại $\pi_1(S^1)$ không chỉ ra rằng $\partial_0$ là đơn ánh?
3. Một ánh xạ bảo toàn điểm gốc là $1$-liên thông. Mệnh đề cho một song ánh ở các bậc nào?
:::
