---
title: "Phép dựng cộng"
source: content/F10-topos-theory/03-sheaves-sites/02-shfs-plus.md
source_hash: "405e23ea"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa $P^+$ cho một tiền bó $P$ trên một site $(\mathcal{C}, J)$. Các phần tử của nó là các họ tương thích trên các sàng phủ, sai khác sự trùng nhau trên một sàng phủ nhỏ hơn. Ta chứng minh rằng $P^+$ là tách, và rằng nó là một bó nếu $P$ là tách.

## Các họ trên các sàng phủ

Cho $P$ là một tiền bó và $S$ là một sàng trên $c$. Ta viết $\operatorname{Match}(S, P)$ cho tập các họ tương thích cho $P$ trên $S$ (@def:gtop-matching). Hai phép toán tác động lên các họ này.

1. *Các sàng nhỏ hơn.* Nếu $R \subseteq S$ là một sàng, thì một họ $(x_f)_{f \in S}$ cho họ $(x_f)_{f \in R}$ trên $R$.
2. *Phép hạn chế.* Với $g \colon d \to c$ và $x \in \operatorname{Match}(S, P)$, cho $(x \cdot g)_h = x_{gh}$ với $h \in g^* S$. Đây là một họ tương thích trên $g^* S$, vì $(x \cdot g)_h \cdot k = x_{gh} \cdot k = x_{ghk} = (x \cdot g)_{hk}$.

Với $x \in P(c)$, họ $(x \cdot f)_f$ trên sàng cực đại $\top_c$ là tương thích.

::: definition def:shfs-plus (Phép dựng cộng) {lean="none: Mathlib có phép dựng này dưới tên CategoryTheory.GrothendieckTopology.plusObj, và chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site và $P$ là một tiền bó trên $\mathcal{C}$. Với một vật $c$, xét các cặp $(S, x)$ với $S \in J(c)$ và $x \in \operatorname{Match}(S, P)$. Đặt $(S, x) \sim (R, y)$ nếu có một $T \in J(c)$ với $T \subseteq S \cap R$ và $x_f = y_f$ với mỗi $f \in T$. Cho $P^+(c)$ là tập các lớp $[S, x]$. Với $g \colon d \to c$, đặt
$$ [S, x] \cdot g = [g^* S, x \cdot g] , \qquad \eta_c(x) = [\top_c, (x \cdot f)_f] \quad \text{với } x \in P(c) . $$
Tiền bó $P^+$ là **phép dựng cộng** của $P$, và $\eta = \eta_P \colon P \to P^+$ là đơn vị của nó.
:::

@fig:shfs-plus chỉ ra quan hệ $\sim$ cho các hàm trên một khoảng.

::: figure fig:shfs-plus {fig=f10-shfs-plus width=0.95}
Hai phủ của $U = (0, 4)$ và một phủ chung mịn hơn cả hai. Hàng S có một họ trên hai khoảng, và hàng R có một họ trên ba khoảng. Hàng T có bốn khoảng, mỗi khoảng nằm trong một tập của mỗi phủ, và chúng phủ $U$. Hai họ trùng nhau trên mỗi khoảng của T, nên chúng cho cùng một phần tử của $P^+(U)$. Chương trình kiểm tra các phép bao hàm, hợp và sự trùng nhau.
:::

::: lemma lem:shfs-plus-presheaf (Phép dựng cộng là một hàm tử) {lean="none: Mathlib có hàm tử này dưới tên CategoryTheory.GrothendieckTopology.plusFunctor, và chương này không có liên kết với Lean"}
Cho $P$ là một tiền bó trên một site $(\mathcal{C}, J)$.

1. Quan hệ $\sim$ là một quan hệ tương đương, và phép hạn chế của $P^+$ được định nghĩa tốt. Với phép hạn chế này, $P^+$ là một tiền bó, và $\eta \colon P \to P^+$ là một ánh xạ tiền bó.
2. $(S, x) \sim (R, y)$ khi và chỉ khi tập $E = \{ f \in S \cap R : x_f = y_f \}$ là một sàng phủ.
3. Nếu $z = [S, x]$ và $f \in S$, thì $z \cdot f = \eta(x_f)$.
4. Một ánh xạ $\varphi \colon P \to Q$ cho một ánh xạ $\varphi^+ \colon P^+ \to Q^+$ bởi $\varphi^+ [S, x] = [S, (\varphi(x_f))_f]$. Điều này làm cho $P \mapsto P^+$ là một hàm tử, và $\varphi^+ \eta_P = \eta_Q \varphi$.
:::

::: proof
1. Quan hệ này có tính phản xạ và tính đối xứng. Giả sử $T$ cho $(S, x) \sim (R, y)$ và $T'$ cho $(R, y) \sim (R', y')$. Khi đó $T \cap T'$ phủ theo @prop:gtop-saturation, và nó cho $(S, x) \sim (R', y')$. Nếu $T$ cho $(S, x) \sim (R, y)$ và $g \colon d \to c$, thì $g^* T$ phủ $d$ theo tính ổn định, nó nằm trong $g^* S \cap g^* R$, và $(x \cdot g)_h = x_{gh} = y_{gh} = (y \cdot g)_h$ với $h \in g^* T$. Vậy phép hạn chế không phụ thuộc vào cặp. Ta có $(gh)^* S = h^* g^* S$ và $((x \cdot g) \cdot h)_k = x_{ghk} = (x \cdot gh)_k$, nên $P^+$ là một tiền bó. Cuối cùng $g^* \top_c = \top_d$ và $((x \cdot f)_f \cdot g)_h = x \cdot gh$, nên $\eta(x) \cdot g = \eta(x \cdot g)$.
2. Tập $E$ là một sàng: $f \in E$ cho $x_{fk} = x_f \cdot k = y_f \cdot k = y_{fk}$. Nếu $T$ cho $(S, x) \sim (R, y)$, thì $T \subseteq E$, và $E$ phủ theo @prop:gtop-saturation. Ngược lại, $T = E$ là đủ.
3. Vì $f \in S$, ta có $f^* S = \top_d$ và $(x \cdot f)_h = x_{fh} = x_f \cdot h$. Đây là họ của $\eta(x_f)$.
4. Họ $(\varphi(x_f))_f$ là tương thích, vì $\varphi(x_f) \cdot k = \varphi(x_f \cdot k) = \varphi(x_{fk})$. Một sàng cho $(S, x) \sim (R, y)$ cũng cho quan hệ này đối với các ảnh. Các công thức $\varphi^+([S, x] \cdot g) = \varphi^+[S, x] \cdot g$, $(\psi \varphi)^+ = \psi^+ \varphi^+$ và $\varphi^+ \eta_P(x) = [\top_c, (\varphi(x) \cdot f)_f] = \eta_Q \varphi(x)$ suy ra từ tính tự nhiên của $\varphi$.
:::

## Một đối giới hạn lọc, và vì sao site là nhỏ

Với $R \subseteq S$ trong $J(c)$, phép toán thứ nhất là một ánh xạ $\operatorname{Match}(S, P) \to \operatorname{Match}(R, P)$. Sắp thứ tự $J(c)$ theo quan hệ bao hàm ngược. Tập sắp thứ tự bộ phận này là lọc (@def:lim-filtered): nó chứa $\top_c$, sàng $S \cap R$ phủ và nằm trên cả $S$ lẫn $R$, và các mũi tên song song thì bằng nhau. Theo @prop:lim-filtered-set, đối giới hạn của $S \mapsto \operatorname{Match}(S, P)$ là tập các cặp $(S, x)$, trong đó hai cặp bằng nhau nếu chúng có cùng ảnh trong một $\operatorname{Match}(T, P)$ nào đó. Đó chính là quan hệ $\sim$, nên
$$ P^+(c) = \operatorname*{colim}_{S \in J(c)} \operatorname{Match}(S, P) . $$

@prop:lim-filtered-set đòi hỏi một phạm trù chỉ số nhỏ. Ở đây $J(c)$ là một tập các tập con của tập các mũi tên đi vào $c$, nên nó nhỏ vì site là nhỏ. Với một phạm trù có một lớp thực sự các vật, các sàng trên một vật có thể tạo thành một lớp thực sự, và đối giới hạn không nhất thiết là một tập hợp. Vì thế các site của chương này là nhỏ, như trong @def:gtop-topology. Mục 12.3 chỉ ra điều gì có thể thất bại nếu thiếu điều kiện này.

Trên một site hữu hạn, mỗi $J(c)$ là hữu hạn và đóng với phép giao, nên nó có một phần tử nhỏ nhất $M_c$. Theo @prop:gtop-saturation, mỗi cặp $(S, x)$ bằng cặp gồm hạn chế của nó lên $M_c$. Hai họ trên $M_c$ bằng nhau trong $P^+(c)$ khi và chỉ khi sàng mà trên đó chúng trùng nhau là một sàng phủ, tức là khi và chỉ khi sàng ấy là $M_c$. Do đó
$$ P^+(c) \cong \operatorname{Match}(M_c, P) \quad \text{khi } \mathcal{C} \text{ là hữu hạn} . $$

::: example ex:shfs-two-points (Hai bước trên một không gian có hai điểm)
Cho $X = \{p, q\}$ là rời rạc, với các tập mở $\varnothing$, $\{p\}$, $\{q\}$ và $X$. Cho $P(U) = \{0, 1\}$ với mỗi tập mở ấy, với các ánh xạ đồng nhất làm phép hạn chế. Sàng rỗng phủ $\varnothing$. Trên $\{p\}$ và trên $\{q\}$ chỉ sàng cực đại phủ. Sàng phủ nhỏ nhất của $X$ là $M_X = \{ \varnothing, \{p\}, \{q\} \}$.

Tại $\varnothing$, họ rỗng là họ duy nhất trên $M_\varnothing = \varnothing$, nên $P^+(\varnothing)$ có một phần tử. Tại $\{p\}$ và $\{q\}$, $P^+ = P$. Tại $X$, một họ trên $M_X$ có $x_{\{p\}} = x_\varnothing = x_{\{q\}}$, vì các phép hạn chế là các ánh xạ đồng nhất. Vậy $P^+(X)$ có hai phần tử.

Bây giờ $P^+(\varnothing)$ có một phần tử. Một họ cho $P^+$ trên $M_X$ là một cặp giá trị tùy ý tại $\{p\}$ và $\{q\}$, nên có bốn họ như thế, và $P^{++}(X)$ có bốn phần tử. Các kích thước tại $(\varnothing, \{p\}, \{q\}, X)$ là
$$ P \colon (2, 2, 2, 2) , \qquad P^+ \colon (1, 2, 2, 2) , \qquad P^{++} \colon (1, 2, 2, 4) . $$
Vậy $P^+$ không là một bó: họ có giá trị $0$ trên $\{p\}$ và $1$ trên $\{q\}$ không có phần tử dán. $P$ thừa một lát cắt tại $\varnothing$, và lỗi này che đi lát cắt còn thiếu tại $X$. Bước thứ nhất bỏ lát cắt thừa, và bước thứ hai thêm lát cắt còn thiếu. $P^{++}(U)$ là tập mọi ánh xạ $U \to \{0, 1\}$, tức là các hàm hằng địa phương.
:::

Gói `examples/F10/sheafify` tính $P^+$ theo @def:shfs-plus. Đoạn mã dưới đây gộp hai cặp tại một giai đoạn khi sàng mà trên đó chúng trùng nhau là một sàng phủ, như trong phần 2 của @lem:shfs-plus-presheaf. Các phép thử kiểm tra công thức với $M_c$ và in ra các kích thước ở trên.

```go file=examples/F10/sheafify/plus.go region=plus
r := A.reps[c]
up := make([]int, len(r))
for i := range up {
    up[i] = i
}
for i := range r {
    for j := i + 1; j < len(r); j++ {
        var E Sieve
        for _, f := range (r[i].S & r[j].S).Members() {
            if r[i].x[f] == r[j].x[f] {
                E |= 1 << uint(f)
            }
        }
        if J[c][E] {
            up[find(up, i)] = find(up, j)
        }
    }
}
```

## Hai tính chất

::: theorem thm:shfs-plus (Phép dựng cộng làm tách và dán) {lean="none: Mathlib có các sự kiện này cho plusObj trong tệp Sites/Plus, và chương này không có liên kết với Lean"}
Cho $P$ là một tiền bó trên một site $(\mathcal{C}, J)$.

1. $P^+$ là tách.
2. Nếu $P$ là tách, thì $\eta \colon P \to P^+$ là đơn ánh tại mỗi giai đoạn, và $P^+$ là một bó.
3. Nếu $P$ là một bó, thì $\eta$ là một đẳng cấu.
:::

::: proof
1. Cho $z = [S, x]$ và $z' = [S', x']$ trong $P^+(c)$, và cho $R \in J(c)$ với $z \cdot f = z' \cdot f$ với mỗi $f \in R$. Với $f \colon d \to c$ trong $R$, đẳng thức $[f^* S, x \cdot f] = [f^* S', x' \cdot f]$ cho một $T_f \in J(d)$ với $T_f \subseteq f^* S \cap f^* S'$ và $x_{fg} = x'_{fg}$ với $g \in T_f$. Sàng $T = \{ fg : f \in R, \ g \in T_f \}$ phủ $c$ theo phần 3 của @prop:gtop-saturation. Nó nằm trong $S \cap S'$, và $x$ và $x'$ trùng nhau trên nó. Vậy $z = z'$.

2. Cho $P$ là tách. Nếu $\eta(x) = \eta(x')$, thì $x \cdot f = x' \cdot f$ với mỗi $f$ trong một sàng phủ nào đó, nên $x = x'$. Để dán, cho $(z_f)_{f \in R}$ là một họ tương thích cho $P^+$ trên $R \in J(c)$. Kế hoạch là chọn một cặp cho mỗi $z_f$ và gộp các cặp này thành một cặp trên một sàng phủ của $c$. Viết $z_f = [S_f, x^f]$ với $S_f$ là một sàng phủ của nguồn của $f$. Cho $T = \{ fg : f \in R, \ g \in S_f \}$, sàng này phủ $c$ theo @prop:gtop-saturation. Với $fg \in T$, đặt $y_{fg} = x^f_g$.

Ta chỉ ra rằng $y$ được định nghĩa tốt. Cho $fg = f'g'$ với $g \in S_f$ và $g' \in S_{f'}$. Theo phần 3 của @lem:shfs-plus-presheaf và điều kiện tương thích,
$$ \eta(x^f_g) = z_f \cdot g = z_{fg} = z_{f'g'} = z_{f'} \cdot g' = \eta(x^{f'}_{g'}) . $$
Vì $\eta$ là đơn ánh, $x^f_g = x^{f'}_{g'}$. Họ $y$ là tương thích, vì $y_{fg} \cdot k = x^f_g \cdot k = x^f_{gk} = y_{fgk}$. Vậy $w = [T, y]$ nằm trong $P^+(c)$. Với $f \in R$, sàng $S_f$ nằm trong $f^* T$, và $(y \cdot f)_g = y_{fg} = x^f_g$ với $g \in S_f$. Vậy $w \cdot f$ và $z_f$ trùng nhau trên $S_f$, và $w \cdot f = z_f$. Phần tử dán $w$ là duy nhất theo phần 1.

3. Một bó là tách, nên $\eta$ là đơn ánh theo phần 2. Cho $[S, x] \in P^+(c)$, và cho $u \in P(c)$ là phần tử dán của $x$. Khi đó $\eta(u) = [\top_c, (u \cdot f)_f]$ trùng với $(S, x)$ trên $S$, nên $\eta(u) = [S, x]$.
:::

Phần 2 cần tính đơn ánh của $\eta$: nếu thiếu nó, hai cách chọn cặp có thể cho các giá trị $y_{fg}$ khác nhau. Đây là lý do một bước không dán được trong @ex:shfs-two-points. Hai bước thì dán được, vì $P^+$ luôn là tách.

::: check chk:shfs-plus
1. Giả sử mọi sàng đều phủ. $P^+(c)$ là gì với mỗi tiền bó $P$?
2. Với tôpô tầm thường, chỉ ra rằng $\eta \colon P \to P^+$ là một đẳng cấu với mỗi $P$.
3. Trong @ex:shfs-two-points, hãy viết hai phần tử của $P^+(X)$ dưới dạng các lớp $[M_X, x]$. $\eta$ tại $X$ là gì?
4. Vì sao $T$ trong chứng minh của phần 2 là một sàng?
:::
