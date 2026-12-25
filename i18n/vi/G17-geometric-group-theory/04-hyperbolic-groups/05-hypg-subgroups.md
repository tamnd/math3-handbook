---
title: "Các nhóm con của một nhóm hyperbolic"
source: content/G17-geometric-group-theory/04-hyperbolic-groups/05-hypg-subgroups.md
source_hash: "6345868d"
translator: agent
reviewed_by: ""
---

Trong mục này, $G$ là một nhóm $\delta$-hyperbolic đối với một tập phần tử sinh hữu hạn $S$, với mêtric từ $d(g, h) = |g^{-1}h|$.

## Các nhóm con hữu hạn

Một nhóm hữu hạn các phép dời hình của mặt phẳng cố định tâm của đĩa nhỏ nhất chứa một quỹ đạo. Trong một không gian hyperbolic có thể có nhiều tâm như vậy, nhưng chúng ở gần nhau.

::: lemma lem:hypg-quasi-centre (Tựa tâm)
Cho $X$ là $\delta$-hyperbolic, và cho $Y \subseteq X$ bị chặn và khác rỗng. Cho $r_Y$ là cận dưới đúng của mọi $r$ sao cho $Y \subseteq B(x, r)$ với một $x \in X$ nào đó. Với $\epsilon > 0$, tập $C_\epsilon(Y) = \{ x \in X : Y \subseteq B(x, r_Y + \epsilon) \}$ khác rỗng, và hai điểm bất kỳ của nó cách nhau không quá $4\delta + 2\epsilon$.
:::

::: proof
Cho $x, x' \in C_\epsilon(Y)$, và cho $m$ là trung điểm của $[x, x']$. Cho $y \in Y$. Khi đó $m$ cách một điểm $u$ của $[x, y]$ hoặc $[x', y]$ không quá $\delta$. Ta có thể giả sử điểm này nằm trên $[x, y]$. Vậy $d(x, u) \geq \frac12 d(x, x') - \delta$ và ta có
$$ d(m, y) \leq \delta + d(x, y) - d(x, u) \leq r_Y + \epsilon + 2\delta - \tfrac12 d(x, x') . $$
Điều này đúng với mọi $y$, và không có hình cầu nào bán kính nhỏ hơn $r_Y$ chứa $Y$. Vậy $\epsilon + 2\delta - \frac12 d(x, x') \geq 0$.
:::

::: theorem thm:hypg-finite-subgroups (Các nhóm con hữu hạn)
Mỗi nhóm con hữu hạn của $G$ liên hợp với một nhóm con nằm trong hình cầu $B(4\delta + 1)$. Vậy $G$ chỉ có hữu hạn lớp liên hợp các nhóm con hữu hạn.
:::

::: proof
Cho $H$ là một nhóm con hữu hạn, cho $\epsilon > 0$, và cho $x$ là một điểm của $C_\epsilon(H)$ trong đồ thị Cayley. Với $h \in H$ ta có $hH = H$, nên $hx \in C_\epsilon(H)$, và $d(x, hx) \leq 4\delta + 2\epsilon$. Cho $g$ là một đỉnh với $d(g, x) \leq \frac12$. Khi đó $|g^{-1}hg| = d(g, hg) \leq 4\delta + 2\epsilon + 1$. Các độ dài là số nguyên, nên với $\epsilon$ nhỏ, ta được $|g^{-1}hg| \leq 4\delta + 1$. Điều này đúng với mọi $h \in H$. Hình cầu là hữu hạn, nên nó chỉ chứa hữu hạn nhóm con.
:::

Với một nhóm tự do, $\delta = 0$, và $B(1)$ không chứa nhóm con hữu hạn nào ngoài $\{ 1 \}$. Vậy một nhóm tự do là không xoắn.

## Các phần tử cấp vô hạn

Một đường đi gồm các đoạn trắc địa dài và không bao giờ quay ngược lại quá nhiều thì tiến đều về phía trước.

::: lemma lem:hypg-broken (Đường trắc địa gấp khúc)
Cho $X$ là một không gian mêtric thỏa mãn @eq:hypg-four-points với $\eta$ tại mỗi điểm gốc. Cho $m \geq 0$ và cho $x_0, \dots, x_n \in X$ là các điểm với $n \geq 1$, với $d(x_{i-1}, x_i) > 2m + 2\eta$ khi $1 \leq i \leq n$ và với $(x_{i-1} \mid x_{i+1})_{x_i} \leq m$ khi $1 \leq i < n$. Khi đó ta có
$$ d(x_0, x_n) \geq \sum_{i=1}^n d(x_{i-1}, x_i) - 2(n - 1)(m + \eta) > 0 . $$
:::

::: proof
Ta chứng tỏ $(x_0 \mid x_{i+1})_{x_i} \leq m + \eta$ với $1 \leq i < n$ bằng quy nạp theo $i$. Với $i = 1$, điều này đã cho. Giả sử nó đúng với $i - 1$. Vì các tích tại hai đỉnh của một tam giác có tổng bằng cạnh giữa hai đỉnh đó, ta có
$$ (x_0 \mid x_{i-1})_{x_i} = d(x_{i-1}, x_i) - (x_0 \mid x_i)_{x_{i-1}} > m + \eta . $$
Theo @eq:hypg-four-points, $m \geq (x_{i-1} \mid x_{i+1})_{x_i} \geq \min\bigl( (x_{i-1} \mid x_0)_{x_i}, (x_0 \mid x_{i+1})_{x_i} \bigr) - \eta$. Số thứ nhất trong hai số lớn hơn $m + \eta$, nên số thứ hai không quá $m + \eta$. Đây là khẳng định cho $i$. Nó nói rằng $d(x_0, x_{i+1}) \geq d(x_0, x_i) + d(x_i, x_{i+1}) - 2(m + \eta)$. Lấy tổng theo $i$, ta được kết quả.
:::

Ta gọi $u \in G$ là phần tử thẳng nếu $|u| > 2(u \mid u^{-1})_1 + 6\delta$. Với các điểm $x_i = u^i$, ta có $(u^{i-1} \mid u^{i+1})_{u^i} = (u^{-1} \mid u)_1$. Theo @prop:hypg-four-points, ta có thể lấy $\eta = 3\delta$ trong bổ đề. Vậy một phần tử thẳng $u$ thỏa mãn
$$ |u^n| \geq n \bigl( |u| - 2(u \mid u^{-1})_1 - 6\delta \bigr) \qquad \text{với } n \geq 1 , $$ {#eq:hypg-straight}
và nó có cấp vô hạn.

::: proposition prop:hypg-infinite-order (Các phần tử cấp vô hạn)
Cho $G$ vô hạn và $\delta$-hyperbolic. Khi đó $G$ có một phần tử thẳng, nên có một phần tử cấp vô hạn.
:::

::: proof
Đặt $\eta = 3\delta$, và cho $n \geq 1$ là một số nguyên với $n > 5\eta$. Vì $G$ vô hạn và các hình cầu hữu hạn, có một phần tử có độ dài $2n$. Viết nó thành một từ trắc địa, và cho $g^{-1}$ là giá trị của nửa đầu và $h$ là giá trị của nửa sau. Khi đó $|g| = |h| = n$ và $|g^{-1}h| = 2n$, nên $(g \mid h)_1 = 0$. Mọi tích trong chứng minh này đều lấy tại $1$.

Giả sử $g$ và $h$ không phải là phần tử thẳng. Khi đó $(g \mid g^{-1}) \geq \frac n2 - \eta > \eta$, và điều tương tự đúng với $h$. Từ
$$ 0 = (g \mid h) \geq \min\bigl( (g \mid g^{-1}), (g^{-1} \mid h) \bigr) - \eta $$
ta được $(g^{-1} \mid h) \leq \eta$, và theo cách tương tự $(g \mid h^{-1}) \leq \eta$. Ta chứng tỏ $v = gh$ là phần tử thẳng. Trước hết, $|v| = d(g^{-1}, h) = 2n - 2(g^{-1} \mid h) \geq 2n - 2\eta$. Tiếp theo, ta có
$$ (v \mid g) = \tfrac12 \bigl( |v| + n - |h| \bigr) \geq n - \eta , \qquad (v^{-1} \mid h^{-1}) = \tfrac12 \bigl( |v| + n - |g| \bigr) \geq n - \eta . $$
Từ $\eta \geq (g \mid h^{-1}) \geq \min( (g \mid v), (v \mid h^{-1}) ) - \eta$ và $n - \eta > 2\eta$, ta được $(v \mid h^{-1}) \leq 2\eta$. Từ $2\eta \geq (v \mid h^{-1}) \geq \min( (v \mid v^{-1}), (v^{-1} \mid h^{-1}) ) - \eta$ và $n - \eta > 3\eta$, ta được $(v \mid v^{-1}) \leq 3\eta$. Vậy ta có
$$ |v| \geq 2n - 2\eta > 8\eta \geq 2(v \mid v^{-1}) + 2\eta . $$
:::

Chương 3 dựng một nhóm vô hạn với hữu hạn phần tử sinh trong đó mỗi phần tử có cấp hữu hạn. Theo mệnh đề này, một nhóm như vậy không bao giờ là nhóm hyperbolic.

## Tâm hóa tử

Với $g \in G$ có cấp vô hạn, đặt
$$ E(g) = \{ x \in G : xg^mx^{-1} = g^n \text{ với hai số nguyên nào đó } m, n \neq 0 \} . $$
Đây là một nhóm con: nếu $xg^mx^{-1} = g^n$ và $yg^py^{-1} = g^q$, thì $xyg^{mp}(xy)^{-1} = xg^{mq}x^{-1} = g^{nq}$. Nó chứa tâm hóa tử của $g$, gồm các phần tử $x$ với $xgx^{-1} = g$.

::: theorem thm:hypg-centralizer (Tâm hóa tử trong các nhóm hyperbolic)
Cho $G$ là một nhóm hyperbolic và $g \in G$ là một phần tử cấp vô hạn.

1. Ánh xạ $n \mapsto g^n$ là một phép nhúng tựa đẳng cự $\mathbb{Z} \to G$.
2. Nhóm $\langle g \rangle$ có chỉ số hữu hạn trong $E(g)$, nên cũng có chỉ số hữu hạn trong tâm hóa tử của $g$.
3. Nếu $xg^mx^{-1} = g^n$ với $x \in G$ và $m, n \neq 0$, thì $|m| = |n|$.
:::

::: proof
1. Ta có $|g^n| \leq |n||g|$. Nếu $u = g^p$ là phần tử thẳng với một $p \geq 1$ nào đó, thì @eq:hypg-straight cho một số $\epsilon_0 > 0$ với $|g^{pj}| \geq \epsilon_0 |j|$. Với $n = pj + i$ và $0 \leq i < p$, ta được $|g^n| \geq \epsilon_0|j| - p|g|$, đúng như ta cần.

Giả sử không có $g^p$ nào với $p \geq 1$ là phần tử thẳng. Cho $k$ là số phần tử của $B(8\delta)$, cho $K$ là số lớn nhất trong $|g^0|, |g^1|, \dots, |g^k|$, và cho $t$ là số nguyên với $K + 2\delta < t \leq K + 2\delta + 1$. Các lũy thừa của $g$ đôi một khác nhau, nên có một số $N \geq 1$ sao cho $\ell = |g^N|$ lớn hơn $4K + 14\delta + 2$. Cho $c \colon [0, \ell] \to \mathrm{Cay}(G, S)$ là một đường trắc địa từ $1$ đến $g^N$.

*Phần tử $g^N$ gấp đường trắc địa lại.* Đường đi $s \mapsto g^{-N}c(\ell - s)$ là một đường trắc địa từ $1$ đến $g^{-N}$. Vì $g^N$ không phải là phần tử thẳng, $(g^N \mid g^{-N})_1 \geq \frac{\ell}{2} - 3\delta$. Theo @lem:hypg-product, ta có
$$ d\bigl( g^Nc(s), c(\ell - s) \bigr) \leq 4\delta \qquad \text{với } 0 \leq s \leq \tfrac{\ell}{2} - 3\delta . $$

*Phần tử $g^j$ chỉ dịch nó đi một chút.* Cho $0 \leq j \leq k$. Đường trắc địa $g^jc$ đi từ $g^j$ đến $g^{N+j}$. Trong tứ giác $1, g^N, g^{N+j}, g^j$, điểm $c(t)$ cách một cạnh khác không quá $2\delta$. Đó không phải là một trong hai cạnh ngắn, vì các điểm của hai cạnh này cách $1$ hoặc $g^N$ không quá $|g^j| \leq K$, và $K + 2\delta < t < \ell - K - 2\delta$. Vậy $d(c(t), g^jc(t')) \leq 2\delta$ với một $t'$ nào đó, và $|t' - t| \leq K + 2\delta$. Do đó $0 \leq t' \leq 2K + 4\delta + 1 \leq \frac{\ell}{2} - 3\delta$. Bây giờ hãy áp dụng $g^N$, phần tử này giao hoán với $g^j$, và áp dụng bước thứ nhất cho $t$ và $t'$. Ta được
$$ d\bigl( c(\ell - t), g^jc(\ell - t') \bigr) \leq 4\delta + 2\delta + 4\delta = 10\delta . $$
Khoảng cách từ $c(t)$ đến $c(\ell - t)$ là $\ell - 2t$, và từ $g^jc(t')$ đến $g^jc(\ell - t')$ là $\ell - 2t'$. Hai số này khác nhau không quá $12\delta$, nên $|t - t'| \leq 6\delta$ và $d(c(t), g^jc(t)) \leq 8\delta$.

*Mâu thuẫn.* Vì $t$ là số nguyên, $c(t)$ là một phần tử $v \in G$. Có $k + 1$ phần tử khác nhau $v^{-1}g^jv$ với $0 \leq j \leq k$, và tất cả nằm trong $B(8\delta)$, trong khi hình cầu này chỉ có $k$ phần tử.

2. Theo phần 1, ánh xạ $s \mapsto g^{\lfloor s \rfloor}$ trên $\mathbb{R}$ là một đường tựa trắc địa. Cho $R$ là số trong @thm:hypg-morse ứng với nó. Cho $xg^mx^{-1} = g^n$ với $m, n \neq 0$. Với $j = mi + r$ và $0 \leq r < |m|$, ta có $xg^{mi} = g^{ni}x$. Vậy $xg^j$ cách $g^{ni}$ không quá $T = |x| + |m||g|$. Với $i \geq 1$, cho $\sigma$ là một đường trắc địa từ $xg^{-i}$ đến $xg^i$, và cho $g^a$ và $g^b$ là các lũy thừa của $g$ cách hai đầu của nó không quá $T$. Có một điểm $u \in \sigma$ cách $x$ không quá $R$, và $u$ cách một trong ba cạnh còn lại của tứ giác $xg^{-i}, xg^i, g^b, g^a$ không quá $2\delta$. Với $i$ lớn, các điểm $xg^{\pm i}$ ở xa $x$ đến mức cạnh này là $[g^a, g^b]$. Mỗi điểm của cạnh này cách một lũy thừa của $g$ không quá $R$. Vậy $d(x, \langle g \rangle) \leq 2R + 2\delta$. Do đó mỗi lớp kề $\langle g \rangle x$ trong $E(g)$ gặp hình cầu hữu hạn $B(2R + 2\delta)$, và chỉ có hữu hạn lớp kề.

3. Nhóm $E(g)$ tác động lên tập hữu hạn các lớp kề $y\langle g \rangle$ trong nó. Hạt nhân là một nhóm con chuẩn tắc có chỉ số hữu hạn nằm trong $\langle g \rangle$. Vậy nó là $\langle g^p \rangle$ với một $p \geq 1$ nào đó. Với $x \in E(g)$, phần tử $xg^px^{-1}$ cũng sinh ra nó, nên phần tử này là $g^p$ hoặc $g^{-p}$. Do đó $g^{np} = xg^{mp}x^{-1} = g^{\pm mp}$, và $n = \pm m$.
:::

::: corollary cor:hypg-no-plane (Không có mặt phẳng)
Một nhóm hyperbolic không có nhóm con nào đẳng cấu với $\mathbb{Z}^2$.
:::

::: proof
Giả sử $g \neq 1$ thuộc một nhóm con đẳng cấu với $\mathbb{Z}^2$. Nhóm con này nằm trong tâm hóa tử của $g$, và $\langle g \rangle$ có chỉ số vô hạn trong nó. Điều này mâu thuẫn với phần 2 của định lý.
:::

::: example ex:hypg-not-hyperbolic (Hai nhóm không hyperbolic)
1. Trong nhóm Heisenberg $H(\mathbb{Z})$, các phần tử $x$ và $z$ sinh ra một nhóm con đẳng cấu với $\mathbb{Z}^2$. Vậy $H(\mathbb{Z})$ không hyperbolic. Lý do thứ hai là phần 1 của định lý, vì $|z^k| \leq 4\sqrt{k} + 4$ (@prop:wmet-heisenberg-centre).
2. Trong $BS(1, 2)$ ta có $tat^{-1} = a^2$, và $a$ có cấp vô hạn (@prop:wmet-bs-normal). Theo phần 3 của định lý, $BS(1, 2)$ không phải là nhóm con của nhóm hyperbolic nào. Nhưng nó không có nhóm con nào đẳng cấu với $\mathbb{Z}^2$ (@chk:hypg-subgroups).
:::

::: check chk:hypg-subgroups
1. Chứng tỏ rằng mỗi phần tử $u \neq 1$ của một nhóm tự do là phần tử thẳng đối với một cơ sở và $\delta = 0$. Hãy viết từ rút gọn của nó dưới dạng $xvx^{-1}$ với $x$ dài nhất có thể.
2. Tìm $E(g)$ với $g = a^2$ trong $F(a, b)$.
3. Khi nào hai ánh xạ $u \mapsto 2^ku + d$ và $u \mapsto 2^lu + e$ giao hoán với nhau? Chứng tỏ rằng $BS(1, 2)$ không có nhóm con nào đẳng cấu với $\mathbb{Z}^2$.
:::
