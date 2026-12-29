---
title: "Nhóm có một tôpô"
source: content/F10-topos-theory/03-sheaves-sites/09-shfs-continuous-actions.md
source_hash: "dd41c2f2"
translator: agent
reviewed_by: ""
---

Một nhóm tôpô $G$ tác động liên tục lên một tập khi mỗi điểm được một nhóm con mở giữ cố định. Các tập này là các bó đối với tôpô nguyên tử trên một site nhỏ gồm các tập bắc cầu. Ví dụ về các hoán vị của các số nguyên dương sẽ trở lại trong Chương 10.

## Tác động liên tục

Cho $G$ là một nhóm tôpô (@def:spq-topological-group). Ta dùng các tác động trái (@def:act-action) và viết $G_x$ cho nhóm con ổn định của $x$ (@def:act-stabilizer).

::: definition def:shfs-continuous-g-set (G-tập liên tục) {lean="none: Mathlib có các tác động liên tục dưới tên ContinuousSMul, khái niệm này không cố định tôpô rời rạc trên tập, và chương này không có liên kết với Lean"}
Cho $G$ là một nhóm tôpô. Một **$G$-tập liên tục** là một tập $X$ với một tác động trái của $G$ sao cho mỗi nhóm con ổn định $G_x$ là một nhóm con mở. Các $G$-tập liên tục và các ánh xạ giao hoán với tác động tạo thành phạm trù $\mathsf{B} G$.
:::

Điều kiện này nói rằng tác động $G \times X \to X$ là liên tục đối với tôpô rời rạc trên $X$: tập các $a$ với $a \cdot x = y$ là rỗng hoặc là một lớp kề của $G_x$. Một nhóm con chứa một nhóm con mở $U$ là mở, vì nó là một hợp của các lớp kề của $U$. Vậy $X$ là liên tục nếu mỗi $x$ được một nhóm con mở nào đó giữ cố định.

Với một nhóm con mở $U$, tập $G/U$ các lớp kề $aU$, với $g \cdot aU = gaU$, là một $G$-tập liên tục, vì $aU$ có nhóm con ổn định mở $aUa^{-1}$. Với một $G$-tập liên tục bắc cầu $X$ và $x \in X$, ánh xạ $gG_x \mapsto g \cdot x$ là một song ánh $G/G_x \to X$ (@thm:act-orbit-stabilizer). Nó giao hoán với tác động, nên $X$ đẳng cấu với $G/G_x$.

Một ánh xạ $f \colon G/V \to G/U$ được xác định bởi $f(V) = gU$, vì $f(aV) = agU$. Ta nói rằng $f$ có phần tử $g$, và phần tử này là duy nhất sai khác một phép nhân bên phải với $U$. Vì $V$ giữ cố định $gU$, ta có $g^{-1} V g \subseteq U$. Ngược lại, mỗi $g$ như thế cho ánh xạ $aV \mapsto agU$. Với $V \subseteq U$, ánh xạ $i_{V, U} \colon aV \mapsto aU$ có $g = 1$. Với $a \in G$, ánh xạ
$$ c_a \colon G/aUa^{-1} \to G/U , \qquad b \, aUa^{-1} \mapsto b a U $$
có $g = a$. Mỗi ánh xạ có phần tử $g$ bằng $c_g \, i_{V, gUg^{-1}}$, và nếu $f$ có $g$ và $f'$ có $g'$, thì $f f'$ có $g' g$.

## Site các quỹ đạo

Cho $\mathcal{O}_G$ là phạm trù con đầy của $\mathsf{B} G$ trên các vật $G/U$, với $U$ là một nhóm con mở. Các vật của nó được đánh chỉ số bởi tập các nhóm con mở, nên $\mathcal{O}_G$ là nhỏ. Nó chứa mỗi $G$-tập liên tục bắc cầu, sai khác một đẳng cấu.

$\mathcal{O}_G$ thỏa mãn điều kiện hình vuông (@def:gtop-atomic). Cho $f \colon G/V \to G/U$ và $f' \colon G/V' \to G/U$. Vì $G/U$ là bắc cầu, $f$ là toàn ánh. Vậy có một $p \in G/V$ với $f(p) = f'(V')$. Nhóm con ổn định $W$ của cặp $(p, V')$ là giao của hai nhóm con mở, nên nó là mở. Đặt $h(bW) = b \cdot p$ và $k(bW) = bV'$. Khi đó $f h (bW) = b \cdot f(p) = b \cdot f'(V') = f' k (bW)$. Vậy $\mathcal{O}_G$ mang tôpô nguyên tử $J$, trong đó mỗi sàng khác rỗng đều phủ.

::: theorem thm:shfs-continuous-g-sets (G-tập liên tục là bó) {lean="none: Mathlib không có site các quỹ đạo của một nhóm tôpô, và chương này không có liên kết với Lean"}
Cho $G$ là một nhóm tôpô. Với một $G$-tập liên tục $X$, đặt $\Phi(X)(G/U) = \operatorname{Hom}_G(G/U, X)$, với phép hạn chế là phép hợp thành. Khi đó $\Phi(X)$ là một bó trên $(\mathcal{O}_G, J)$, và
$$ \Phi \colon \mathsf{B} G \to \mathsf{Sh}(\mathcal{O}_G, J) $$
là một tương đương phạm trù.
:::

::: proof
Kế hoạch: mô tả $\Phi(X)$ bằng các điểm bất động, kiểm tra điều kiện bó trên các mũi tên đơn lẻ, chứng minh rằng $\Phi$ là đầy đủ và trung thành, và dựng lại $X$ từ một bó dưới dạng một đối giới hạn.

*Điểm bất động.* Đặt $X^U = \{ x \in X : U \subseteq G_x \}$. Một ánh xạ $\alpha \colon G/U \to X$ được xác định bởi $\alpha(U) \in X^U$, và mỗi $x \in X^U$ cho ánh xạ $aU \mapsto a \cdot x$. Vậy $\Phi(X)(G/U) \cong X^U$. Nếu $f \colon G/V \to G/U$ có phần tử $g$, thì phép hạn chế theo $f$ là $x \mapsto g \cdot x$, vì $(\alpha f)(V) = \alpha(gU) = g \cdot \alpha(U)$.

*Bó.* Các mũi tên đơn lẻ tạo thành một cơ sở của $J$ (@def:gtop-pretopology): tiên đề 2 là điều kiện hình vuông, và sàng sinh bởi $f$ là khác rỗng. Theo @prop:gtop-basis và @prop:gtop-sheaf-basis, chỉ cần kiểm tra các họ $(f)$ có một phần tử. Cho $f \colon G/V \to G/U$ có phần tử $g$. Một họ tương thích trên $(f)$ là một $z \in X^V$ với $z \cdot h = z \cdot k$ mỗi khi $f h = f k$. Một phần tử dán là một $x \in X^U$ với $g \cdot x = z$, nên nó chỉ có thể là $g^{-1} \cdot z$, và ta chỉ ra rằng phần tử này nằm trong $X^U$. Cho $u \in U$ và $t = g u g^{-1}$. Đặt $W = V \cap t V t^{-1}$, đặt $h = i_{W, V}$, và cho $k \colon G/W \to G/V$ có phần tử $t$. Khi đó $f h$ và $f k$ đưa $W$ tới $gU$ và tới $t g U = g u U = gU$, nên $f h = f k$. Điều kiện tương thích cho $z = t \cdot z$. Vậy $g U g^{-1}$ giữ cố định $z$, và $U$ giữ cố định $g^{-1} \cdot z$.

*Đầy đủ và trung thành.* Một ánh xạ $\theta \colon X \to Y$ cho $\Phi(\theta)$, và ánh xạ này là $x \mapsto \theta(x)$ trên $X^U$. Mỗi $x$ nằm trong $X^{G_x}$, nên $X$ là hợp của các $X^U$, và $\Phi$ là trung thành. Cho $\tau \colon \Phi(X) \to \Phi(Y)$ là một ánh xạ bó, với các thành phần $\tau_U \colon X^U \to Y^U$. Với $x \in X^U$, đặt $\theta(x) = \tau_U(x)$. Nếu cũng có $x \in X^{U'}$, thì tính tự nhiên của $\tau$ đối với $i_{W, U}$ và $i_{W, U'}$ với $W = U \cap U'$ cho $\tau_U(x) = \tau_W(x) = \tau_{U'}(x)$. Với $a \in G$ và $x \in X^U$, tính tự nhiên đối với $c_a$ cho $\tau(a \cdot x) = a \cdot \tau(x)$. Vậy $\theta$ là một ánh xạ $G$-tập, và $\Phi(\theta) = \tau$.

*Toàn ánh cốt yếu.* Cho $P$ là một bó trên $(\mathcal{O}_G, J)$. Với $V \subseteq U$, phép hạn chế theo $i_{V, U}$ là đơn ánh, vì $P$ là tách đối với sàng khác rỗng sinh bởi $i_{V, U}$. Các nhóm con mở, sắp thứ tự theo quan hệ bao hàm ngược, tạo thành một tập sắp thứ tự bộ phận lọc. Đặt $X = \operatorname{colim}_U P(G/U)$, với các phần tử $[U, x]$. Theo @prop:lim-filtered-set và tính đơn ánh, $[U, x] = [U', x']$ khi và chỉ khi $x$ và $x'$ có cùng hạn chế lên $G/(U \cap U')$, và mỗi ánh xạ $P(G/U) \to X$ là đơn ánh. Với $a \in G$, đặt
$$ a \cdot [U, x] = [a U a^{-1}, x \cdot c_a] . $$
Điều này được định nghĩa tốt, vì $i_{V, U} \, c_a = c_a \, i_{aVa^{-1}, aUa^{-1}}$ với $V \subseteq U$, do cả hai đều đưa $aVa^{-1}$ tới $aU$. Đây là một tác động, vì $c_1$ là ánh xạ đồng nhất và $c_a c_{a'} = c_{a'a}$, nên $a' \cdot (a \cdot [U, x]) = [a'aU(a'a)^{-1}, x \cdot c_a c_{a'}] = (a' a) \cdot [U, x]$. Với $u \in U$, ánh xạ $c_u \colon G/U \to G/U$ là ánh xạ đồng nhất, nên $U$ giữ cố định $[U, x]$, và $X$ là một $G$-tập liên tục.

Ánh xạ đơn ánh $\varepsilon_U \colon P(G/U) \to X^U$, $x \mapsto [U, x]$, là tự nhiên: một ánh xạ $f$ có phần tử $g$ bằng $c_g \, i_{V, gUg^{-1}}$, nên $\varepsilon(x \cdot f) = [V, x \cdot c_g \, i] = [gUg^{-1}, x \cdot c_g] = g \cdot [U, x]$, và đây là phép hạn chế trong $\Phi(X)$. Về tính toàn ánh, cho $\xi = [V, z]$ nằm trong $X^U$, trong đó ta có thể lấy $V \subseteq U$. Cho $h, k \colon G/W \to G/V$ với $i_{V, U} h = i_{V, U} k$. Nếu $h$ và $k$ có các phần tử $s$ và $t$, thì $sU = tU$, nên $t = su$ với $u \in U$. Theo tính tự nhiên, $\varepsilon(z \cdot h) = s \cdot \xi$ và $\varepsilon(z \cdot k) = s u \cdot \xi = s \cdot \xi$. Vì $\varepsilon$ là đơn ánh, $z \cdot h = z \cdot k$. Vậy $z$ là một họ tương thích trên $(i_{V, U})$, và phần tử dán $x \in P(G/U)$ của nó có $\varepsilon(x) = [V, z] = \xi$. Vậy $\varepsilon \colon P \cong \Phi(X)$, và @thm:eqv-criterion kết thúc chứng minh.
:::

Với một nhóm $G$ rời rạc, mỗi nhóm con là mở, và định lý mô tả mọi $G$-tập dưới dạng các bó trên các $G$-tập bắc cầu.

## Các hoán vị của các số nguyên dương

Cho $G = \operatorname{Sym}(\mathbb{N}_{>0})$ là nhóm mọi hoán vị của các số nguyên dương. Với một tập hữu hạn $A$, cho $G_A$ là nhóm con các hoán vị giữ cố định mỗi phần tử của $A$. Cho $G$ tôpô trong đó các lớp kề $a G_A$ tạo thành một cơ sở. Đây là một nhóm tôpô. Vì $b^{-1} G_{b(A)} b = G_A$, ta có $a G_{b(A)} \cdot b G_A = ab G_A$, nên phép nhân là liên tục, và $(a G_A)^{-1} = a^{-1} G_{a(A)}$, nên phép lấy nghịch đảo là liên tục. Một nhóm con là mở khi và chỉ khi nó chứa một $G_A$ nào đó.

Vậy một $G$-tập là liên tục nếu với mỗi điểm có một tập hữu hạn $A$ sao cho mọi phần tử của $G_A$ đều giữ cố định điểm ấy, như với $\mathbb{N}_{>0}$, các tập con hữu hạn của nó và các cặp số nguyên khác nhau. Các cặp $X = \{ (a, b) : a \neq b \}$ tạo thành một quỹ đạo, và $X \cong G / G_{\{1, 2\}}$.

::: example ex:shfs-pair-orbits (Các quỹ đạo trên các cặp của các cặp)
Tích $X \times X$ không bắc cầu. Hai phần tử $((a, b), (c, d))$ và $((a', b'), (c', d'))$ nằm trong cùng một quỹ đạo khi và chỉ khi chúng có cùng một mẫu đẳng thức giữa $\{a, b\}$ và $\{c, d\}$. Các mẫu là: không có đẳng thức nào, một trong bốn đẳng thức $a = c$, $a = d$, $b = c$, $b = d$, hoặc một trong hai cặp $a = c, b = d$ và $a = d, b = c$. Vậy $X \times X$ có $1 + 4 + 2 = 7$ quỹ đạo, được chỉ ra trong @fig:shfs-orbits. Nhóm con ổn định của một phần tử là $G_A$ với $A = \{a, b, c, d\}$, và tập này có 4, 3 hoặc 2 phần tử. Vậy trong $\mathsf{Sh}(\mathcal{O}_G, J)$, bình phương của bó của $G/G_{\{1, 2\}}$ là một đối tích của bảy bó quỹ đạo. Gói chương trình đếm các quỹ đạo của các nhóm đối xứng hữu hạn trên các cặp của các cặp. Nó tìm được 7 quỹ đạo với 4, 5 và 6 điểm, và 6 quỹ đạo với 3 điểm. Với 3 điểm, mẫu không có đẳng thức nào không thể xảy ra.
:::

::: figure fig:shfs-orbits {fig=f10-shfs-orbits width=0.95}
Bảy quỹ đạo của các hoán vị của các số nguyên dương trên các cặp của các cặp số nguyên khác nhau. Mỗi ô cho thấy một đại diện $((a, b), (c, d))$ dưới dạng hai mũi tên $a \to b$ và $c \to d$ trên các điểm của nó, cùng với kích thước của tập bị giữ cố định $A = \{a, b, c, d\}$. Chương trình dựng bảy mẫu và kiểm tra, bằng nhóm đối xứng hữu hạn trên 5 điểm, rằng chúng là các quỹ đạo.
:::

Chương 10 chứng minh rằng $\mathsf{B} G$ với nhóm này cũng là phạm trù các bó đối với tôpô nguyên tử trên $\mathsf{FinInj}^{\mathrm{op}}$ (@ex:gtop-fininj), tức là topos Schanuel. Cầu nối là quỹ đạo của một đơn ánh $\{1, \ldots, n\} \to \mathbb{N}_{>0}$.

Một nguồn ví dụ thứ hai là nhóm Galois $\operatorname{Gal}(k^{s}/k)$ của một bao đóng tách được của một trường $k$, với tôpô Krull. Các nhóm con mở của nó tương ứng với các mở rộng hữu hạn của $k$ nằm trong $k^{s}$, và các tập với một tác động liên tục của nhóm này tương ứng với các bó trên site étale của $k$. Tập G19 phát triển điều này.

::: check chk:shfs-continuous-actions
1. Cho $G$ có tôpô thô, trong đó chỉ $\varnothing$ và $G$ là mở. Các $G$-tập liên tục là gì, và $\mathsf{Sh}(\mathcal{O}_G, J)$ là gì?
2. Tập mọi tập con của $\mathbb{N}_{>0}$ có là một $G$-tập liên tục với $G = \operatorname{Sym}(\mathbb{N}_{>0})$ không? Những phần tử nào của nó có nhóm con ổn định mở?
3. Vì sao chứng minh rằng $\Phi(X)$ là một bó cần nhóm con $W = V \cap t V t^{-1}$ mà không chỉ cần $V$?
:::
