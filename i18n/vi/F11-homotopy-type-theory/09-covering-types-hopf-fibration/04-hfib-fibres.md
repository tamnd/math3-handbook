---
title: "Thớ của thớ"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/04-hfib-fibres.md
source_hash: "f74492fa"
translator: agent
reviewed_by: ""
---

Lấy ánh xạ $\mathbf{1} \to S^1$ có giá trị $\mathrm{base}$. Thớ của nó trên $\mathrm{base}$ là $\sum_{t : \mathbf{1}} (\mathrm{base} = \mathrm{base})$, tức là không gian vòng $\Omega S^1$. Vậy thớ của một ánh xạ có thể là không gian vòng của kiểu đích. Mục này chỉ ra rằng điều đó xảy ra với mỗi ánh xạ bảo toàn điểm gốc, sau khi lùi sang trái một bước: thớ của phép bao hàm của một thớ là một không gian vòng. Kết quả này cho một dãy ánh xạ, trong đó mỗi ánh xạ là phép bao hàm của thớ của ánh xạ kế tiếp.

## Các ánh xạ bảo toàn điểm gốc

Cho $(g, g_0)$ và $(g', g'_0)$ là các ánh xạ bảo toàn điểm gốc $(X, x_0) \to (Y, y_0)$ như trong @def:pths-pointed. Một đồng luân bảo toàn điểm gốc giữa chúng là một đồng luân $H : g \sim g'$ kèm một đường $H(x_0) \bullet g'_0 = g_0$. Ta hợp thành các ánh xạ bảo toàn điểm gốc như trong phần 4 của @prop:scir-groups, và ta xem $\mathrm{inv} : \Omega(Y, y_0) \to \Omega(Y, y_0)$, $q \mapsto q^{-1}$, là một ánh xạ bảo toàn điểm gốc nhờ $\mathrm{refl}^{-1} \equiv \mathrm{refl}$.

Nhiều sự kiện dưới đây nói về một ánh xạ bảo toàn điểm gốc $(g, g_0)$ với $g$ cố định và $y_0$ tự do. Với một sự kiện như thế, quy nạp đường có gốc theo $g_0$ đưa nó về trường hợp $y_0 \equiv g(x_0)$ và $g_0 \equiv \mathrm{refl}$. Ta nói rằng ta đưa về $g_0 \equiv \mathrm{refl}$.

::: lemma lem:hfib-pointed-maps (Đồng luân bảo toàn điểm gốc và các ánh xạ trên vòng) {lean="none: Lean's Eq is a Prop with proof irrelevance, so loop spaces and pointed homotopies have no content there"}
Cho $(g, g_0) : (X, x_0) \to (Y, y_0)$ và $(h, h_0) : (Y, y_0) \to (Z, z_0)$ là các ánh xạ bảo toàn điểm gốc.

1. Một đồng luân bảo toàn điểm gốc giữa $(g, g_0)$ và $(g', g'_0)$ cho một đường $(g, g_0) = (g', g'_0)$ trong kiểu $\sum_{k : X \to Y} (k(x_0) = y_0)$.
2. Có một đường $\Omega(h \circ g) = \Omega(h) \circ \Omega(g)$ giữa các ánh xạ bảo toàn điểm gốc.
3. Nếu $g$ là một tương đương thì $\Omega(g)$ là một tương đương.

Các phần 1 và 2 dùng tính ngoại diên của hàm.
:::

::: proof
Phần 1. Cho $H$ là đồng luân đó. Theo @thm:pths-sigma-paths, một đường là một cặp gồm một đường $\varphi : g = g'$ và một đường từ $\mathrm{transport}(\varphi, g_0)$ tới $g'_0$. Lấy $\varphi := \mathrm{funext}(H)$. Theo phần 1 của @thm:pths-transport-paths với phép lấy giá trị tại $x_0$ và một ánh xạ hằng, $\mathrm{transport}(\varphi, g_0) = H(x_0)^{-1} \bullet g_0$. Theo điều kiện trên $H$, đó là $g'_0$.

Phần 2. Đưa về $g_0 \equiv \mathrm{refl}$ và $h_0 \equiv \mathrm{refl}$. Khi đó $\Omega(h \circ g)(r) \equiv \mathrm{refl} \bullet \mathrm{ap}_{h \circ g}(r)$ và $\Omega(h)(\Omega(g)(r)) \equiv \mathrm{refl} \bullet \mathrm{ap}_h(\mathrm{refl} \bullet \mathrm{ap}_g(r))$. Phần 3 của @prop:pths-ap-laws và luật đơn vị cho một đồng luân giữa chúng. Tại $r \equiv \mathrm{refl}$, mỗi đường trong đồng luân đó là $\mathrm{refl}$, và đường tại điểm gốc của cả hai ánh xạ đều là $\mathrm{refl}$. Vậy đồng luân này bảo toàn điểm gốc, và ta áp dụng được phần 1.

Phần 3. $\Omega(g)$ là $\mathrm{ap}_g$, tiếp theo là phép nối với $g_0^{-1}$ ở bên trái và với $g_0$ ở bên phải. Ánh xạ thứ nhất là một tương đương theo @thm:eqvt-ap-equivalence. Mỗi phép nối là một tương đương, và nghịch đảo của nó là phép nối với đường nghịch đảo.
:::

Nhờ quy nạp theo $k$, với $\Omega^{k+1}(g) \equiv \Omega^k(\Omega(g))$, các phần 2 và 3 đúng cho $\Omega^k$ thay cho $\Omega$. Theo phần 1, nếu giữa hai ánh xạ có một đồng luân bảo toàn điểm gốc thì $\Omega^k$ đưa chúng tới hai ánh xạ bằng nhau.

## Thớ của phép bao hàm của thớ

Cố định một ánh xạ bảo toàn điểm gốc $(f, f_0) : (E, e_0) \to (B, b_0)$. Đặt $F := \mathrm{fib}_f(b_0)$, với điểm gốc $(e_0, f_0)$, và đặt $i := \mathrm{pr}_1 : F \to E$, bảo toàn điểm gốc nhờ $\mathrm{refl}_{e_0}$.

::: definition def:hfib-fibre-sequence (Dãy thớ) {lean="none: Lean's Eq is a Prop with proof irrelevance, so homotopy fibers and pointed equivalences have no content there"}
Một **dãy thớ** (fibre sequence) $F' \to E \to B$ là một ánh xạ bảo toàn điểm gốc $f : E \to B$ cùng với một kiểu có điểm gốc $F'$ và một ánh xạ bảo toàn điểm gốc $e : F' \to \mathrm{fib}_f(b_0)$ là một tương đương. Ánh xạ thứ nhất của nó là $\mathrm{pr}_1 \circ e : F' \to E$.
:::

Vậy $F \to E \to B$ là một dãy thớ với $e$ là ánh xạ đồng nhất và với ánh xạ thứ nhất là $i$. Kết quả tiếp theo cho biết thớ của $i$, rồi thớ của ánh xạ kế tiếp. Đặt $\delta : \Omega(B, b_0) \to F$, $\delta(q) := (e_0, f_0 \bullet q)$, bảo toàn điểm gốc nhờ $\mathrm{refl}$, vì $f_0 \bullet \mathrm{refl} \equiv f_0$.

::: proposition prop:hfib-fibre-of-fibre (Thớ của phép bao hàm của một thớ) {lean="none: Lean's Eq is a Prop with proof irrelevance, so homotopy fibers and loop spaces have no content there"}
Với $f$, $F$, $i$ và $\delta$ như trên:

1. Ánh xạ $\alpha : \Omega(B, b_0) \to \mathrm{fib}_i(e_0)$, $\alpha(q) := ((e_0, f_0 \bullet q), \mathrm{refl}_{e_0})$, là một tương đương, bảo toàn điểm gốc nhờ $\mathrm{refl}$. Với phép chiếu thứ nhất $j : \mathrm{fib}_i(e_0) \to F$, ta có $j \circ \alpha \equiv \delta$. Vậy $\Omega B \to F \to E$ là một dãy thớ với ánh xạ thứ nhất là $\delta$.
2. Gọi $\alpha' : \Omega(E, e_0) \to \mathrm{fib}_j((e_0, f_0))$ là ánh xạ của phần 1 cho $(i, \mathrm{refl})$ thay cho $(f, f_0)$, và gọi $j'$ là phép chiếu thứ nhất của $\mathrm{fib}_j((e_0, f_0))$. Có một đồng luân bảo toàn điểm gốc
$$ j' \circ \alpha' \ \sim \ \alpha \circ \mathrm{inv} \circ \Omega(f) . $$
Vậy $\Omega E \to \Omega B \to F$ là một dãy thớ với ánh xạ thứ nhất là $\mathrm{inv} \circ \Omega(f)$.
:::

::: proof
Phần 1. Viết $P(x) := (f(x) = b_0)$, nên $F \equiv \sum_x P(x)$ và $i$ là phép chiếu thứ nhất. Theo @prop:eqvt-fibre-projection, ánh xạ $\psi(u) := ((e_0, u), \mathrm{refl})$ là một tương đương $P(e_0) \to \mathrm{fib}_i(e_0)$, với nghịch đảo $\varphi(((x, u), p)) := \mathrm{transport}^P(p, u)$. Ánh xạ $c(q) := f_0 \bullet q$ là một tương đương $\Omega(B, b_0) \to P(e_0)$, với nghịch đảo $u \mapsto f_0^{-1} \bullet u$. Bây giờ $\alpha \equiv \psi \circ c$, nên $\alpha$ là một tương đương. Ngoài ra $\alpha(\mathrm{refl}) \equiv ((e_0, f_0), \mathrm{refl})$, chính là điểm gốc, và $j(\alpha(q)) \equiv (e_0, f_0 \bullet q) \equiv \delta(q)$.

Phần 2. Theo phần 1 cho $(i, \mathrm{refl})$, $\alpha'(r) \equiv (((e_0, f_0), \mathrm{refl} \bullet r), \mathrm{refl})$, nên $j'(\alpha'(r)) \equiv ((e_0, f_0), \mathrm{refl} \bullet r)$. Nghịch đảo của $\alpha$ là $\alpha^{-1}(w) := f_0^{-1} \bullet \varphi(w)$. Phần 3 của @prop:pths-transport-laws và phần 3 của @thm:pths-transport-paths cho $\mathrm{transport}^P(s, u) = \mathrm{ap}_f(s)^{-1} \bullet u$ với $s : e_0 = e_0$. Vậy
$$ \alpha^{-1}\bigl(j'(\alpha'(r))\bigr) = f_0^{-1} \bullet \mathrm{ap}_f(\mathrm{refl} \bullet r)^{-1} \bullet f_0 = \bigl(f_0^{-1} \bullet \mathrm{ap}_f(r) \bullet f_0\bigr)^{-1} = \Omega(f)(r)^{-1} , $$
theo các luật grupoit và @def:pths-loops. Áp dụng $\alpha$ cho cả hai vế và dùng $\alpha \circ \alpha^{-1} \sim \mathrm{id}$. Ta được đồng luân cần tìm. Nó bảo toàn điểm gốc: đưa về $f_0 \equiv \mathrm{refl}$, và khi đó tại $r \equiv \mathrm{refl}$, mỗi đường trong dãy đẳng thức là $\mathrm{refl}$, và đường tại điểm gốc của cả hai hợp thành đều là $\mathrm{refl}$. Theo phần 1 của @lem:hfib-pointed-maps, hai ánh xạ bảo toàn điểm gốc này bằng nhau. Cuối cùng, vì $j \circ \alpha \equiv \delta$, phần 1 của @prop:eqvt-type-formers cho một tương đương $\mathrm{fib}_\delta(y) \simeq \mathrm{fib}_j(y)$, $(q, u) \mapsto (\alpha(q), u)$. Khi hợp thành với $\alpha'$, nó cho dãy thớ $\Omega E \to \Omega B \to F$, và ánh xạ thứ nhất của dãy này là $\alpha^{-1} \circ j' \circ \alpha' = \mathrm{inv} \circ \Omega(f)$.
:::

Kết quả này cho dãy của @fig:hfib-sequence. Mỗi ánh xạ trong dãy, chỉ sai khác các tương đương bảo toàn điểm gốc, là phép bao hàm của thớ của ánh xạ ở bên phải nó. Dấu ở đây không phải là một sự ngẫu nhiên của chứng minh: ánh xạ từ $\Omega E$ tới $\mathrm{fib}_i(e_0)$ mà ta thu được là $\alpha \circ \mathrm{inv} \circ \Omega(f)$, và nói chung nó không phải là $\alpha \circ \Omega(f)$. Với $f := \mathrm{id}_{S^1}$, hai ánh xạ này chỉ trùng nhau nếu $\mathrm{loop}^{-1} = \mathrm{loop}$, và điều đó sai theo @thm:scir-loops. Trong @sec:hfib-long-exact, dấu không gây hại gì, vì $\Omega(f)$ đưa nghịch đảo tới nghịch đảo, nên $\Omega(f)$ và $\mathrm{inv} \circ \Omega(f)$ có cùng ảnh.

::: figure fig:hfib-sequence {fig=f11-hfib-sequence width=0.95}
Dãy thớ của một ánh xạ bảo toàn điểm gốc $f : E \to B$, đọc từ phải sang trái. Mỗi dấu ngoặc nối ba kiểu liên tiếp $X \to Y \to Z$, trong đó $X$ là thớ của ánh xạ $Y \to Z$, chỉ sai khác một tương đương bảo toàn điểm gốc. Ánh xạ $\Omega E \to \Omega B$ là $\mathrm{inv} \circ \Omega(f)$, có mang dấu.
:::

::: check chk:hfib-fibres

1. Kết quả nào của Chương 3 cho tương đương $\psi$ trong chứng minh của phần 1?
2. Vì sao $\alpha(\mathrm{refl})$ là điểm gốc của $\mathrm{fib}_i(e_0)$ theo một phán đoán?
3. Ánh xạ nào trong dãy có mang dấu?
:::
