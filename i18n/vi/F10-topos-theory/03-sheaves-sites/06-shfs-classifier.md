---
title: "Sàng đóng"
source: content/F10-topos-theory/03-sheaves-sites/06-shfs-classifier.md
source_hash: "7000490b"
translator: agent
reviewed_by: ""
---

Tiền bó $\Omega$ gồm mọi sàng phân loại các tiền bó con (@thm:pshf-classifier), nhưng nói chung nó không là một bó. Các sàng đóng của nó tạo thành một bó $\Omega_J$, và bó này phân loại các bó con.

## Bao đóng của một sàng

::: definition def:shfs-closed-sieve (Sàng đóng) {lean="none: Mathlib có bao đóng dưới tên CategoryTheory.GrothendieckTopology.close và các sàng đóng dưới tên CategoryTheory.GrothendieckTopology.IsClosed, và chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site và $S$ là một sàng trên $c$. *Bao đóng* của $S$ là tập
$$ \overline{S} = \{ f \colon d \to c \ : \ f^* S \in J(d) \} . $$
Sàng $S$ là một **sàng đóng** nếu $\overline{S} = S$. Ta viết $\Omega_J(c)$ cho tập các sàng đóng trên $c$.
:::

Vậy $f$ nằm trong $\overline{S}$ nếu $S$ phủ nguồn của $f$ một cách địa phương. Với các tập mở của một không gian, một tập mở $V \subseteq U$ nằm trong $\overline{S}$ nếu các tập của $S$ nằm trong $V$ phủ $V$.

::: lemma lem:shfs-closure (Các quy tắc cho bao đóng) {lean="none: Mathlib có các sự kiện này dưới tên le_close, close_isClosed, pullback_close và close_eq_top_iff_mem, và chương này không có liên kết với Lean"}
Cho $S$ là một sàng trên $c$.

1. $\overline{S}$ là một sàng đóng chứa $S$, và nó là sàng đóng nhỏ nhất chứa $S$.
2. Với $g \colon d \to c$, $g^* \overline{S} = \overline{g^* S}$. Vậy một kéo lùi của một sàng đóng là đóng.
3. $S$ phủ $c$ khi và chỉ khi $\overline{S} = \top_c$. Đặc biệt, $\top_c$ là đóng.
4. Một giao của các sàng đóng trên $c$ là đóng.
:::

::: proof
1. Nếu $f \in \overline{S}$, thì $(fh)^* S = h^* f^* S$ phủ theo tính ổn định, nên $\overline{S}$ là một sàng. Nó chứa $S$, vì $f^* S$ là cực đại với $f \in S$. Cho $f \colon d \to c$ với $f^* \overline{S} \in J(d)$. Với mỗi $h \in f^* \overline{S}$ ta có $fh \in \overline{S}$, nên $h^* (f^* S) = (fh)^* S$ phủ. Theo tính bắc cầu, $f^* S$ phủ $d$, nên $f \in \overline{S}$. Do đó $\overline{S}$ là đóng. Nếu $S \subseteq T$ với $T$ đóng, thì $f \in \overline{S}$ cho thấy $f^* T \supseteq f^* S$ phủ, nên $f \in T$.
2. Với $h \colon e \to d$: $h \in g^* \overline{S}$ khi và chỉ khi $(gh)^* S = h^* (g^* S)$ phủ, tức là khi và chỉ khi $h \in \overline{g^* S}$.
3. $S$ phủ khi và chỉ khi $1_c \in \overline{S}$, và một sàng chứa $1_c$ là cực đại.
4. Cho các $S_i$ là đóng, và cho $f^* \bigcap_i S_i$ phủ. Khi đó mỗi sàng lớn hơn $f^* S_i$ phủ, nên $f \in S_i$ với mỗi $i$.
:::

Gói chương trình có bao đóng dưới dạng hàm `Closure`. Hàm này giữ lại các mũi tên mà kéo lùi theo mũi tên đó là một sàng phủ.

## Các tiền bó con đóng

Nhắc lại rằng $\chi_A(x) = \{ f \colon x \cdot f \in A \}$ với một tiền bó con $A \subseteq P$ và $x \in P(c)$, và rằng $f^* \chi_A(x) = \chi_A(x \cdot f)$ (@thm:pshf-classifier).

::: lemma lem:shfs-closed-sub (Bó con là tiền bó con đóng) {lean="none: Mathlib có một dạng của điều này dưới tên GrothendieckTopology.isClosed_χ_app_apply_of_isSheaf_of_isSeparated, và chương này không có liên kết với Lean"}
Cho $F$ là một bó và $A \subseteq F$ là một tiền bó con. Các điều sau là tương đương.

1. $A$ là một bó.
2. $A$ là *đóng* trong $F$: nếu $x \in F(c)$ và $\chi_A(x)$ phủ $c$, thì $x \in A(c)$.
3. $\chi_A(x)$ là một sàng đóng với mỗi $c$ và mỗi $x \in F(c)$.
:::

::: proof
$1 \Rightarrow 2$. Cho $S = \chi_A(x)$ phủ $c$. Họ tương thích $(x \cdot f)_{f \in S}$ cho $A$ có một phần tử dán $a \in A(c)$. Trong $F$, cả $a$ lẫn $x$ đều là phần tử dán của họ này, nên $x = a \in A(c)$.

$2 \Rightarrow 3$. Cho $f^* \chi_A(x) = \chi_A(x \cdot f)$ phủ. Theo 2, $x \cdot f \in A$, nên $f \in \chi_A(x)$.

$3 \Rightarrow 1$. Cho $S$ phủ $c$, và cho $(a_f)_{f \in S}$ là một họ tương thích cho $A$. Trong $F$ họ này có một phần tử dán $x$, và $x \cdot f = a_f \in A$ với $f \in S$. Vậy $S \subseteq \chi_A(x)$, và $\chi_A(x)$ phủ. Sàng này là đóng, nên nó bằng $\top_c$ theo @lem:shfs-closure, và $x \in A(c)$. Phần tử dán này là duy nhất, vì $F$ là tách.
:::

## Bộ phân loại

::: theorem thm:shfs-classifier (Bó các sàng đóng) {lean="none: Mathlib có điều này dưới tên CategoryTheory.Sheaf.classifier với bó CategoryTheory.Sheaf.Ω, và chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site.

1. $\Omega_J$ là một tiền bó con của $\Omega$, và nó là một bó.
2. Cho $\top \colon 1 \to \Omega_J$ chọn các sàng cực đại. Với mỗi bó $F$ và mỗi bó con $A \subseteq F$, ánh xạ $\chi_A$ nhận giá trị trong $\Omega_J$, và nó là ánh xạ duy nhất $\chi \colon F \to \Omega_J$ với $\chi^{-1}(\top) = A$. Vậy $\top$ là một bộ phân loại vật con của $\mathsf{Sh}(\mathcal{C}, J)$.
:::

::: proof
1. Theo phần 2 của @lem:shfs-closure, $\Omega_J$ đóng với phép kéo lùi, nên nó là một tiền bó con của $\Omega$.

*Tách.* Cho $S$ và $S'$ là các sàng đóng trên $c$, và cho $R$ phủ $c$ với $f^* S = f^* S'$ với mỗi $f \in R$. Cho $h \colon e \to c$ nằm trong $S$. Với $g \in h^* R$ ta có $hg \in R$, nên $(hg)^* S' = (hg)^* S = g^* h^* S = \top$, và $hg \in S'$. Vậy $h^* S' \supseteq h^* R$ phủ $e$, và $h \in S'$ vì $S'$ là đóng. Do đó $S \subseteq S'$, và theo tính đối xứng $S = S'$.

*Dán.* Cho $R$ phủ $c$, và cho $(S_f)_{f \in R}$ là một họ tương thích cho $\Omega_J$, tức là $S_f$ là một sàng đóng trên nguồn của $f$ và $g^* S_f = S_{fg}$. Kế hoạch là gộp các sàng $S_f$ thành một sàng trên $c$ rồi lấy bao đóng của nó. Đặt
$$ T = \{ fg : f \in R, \ g \in S_f \} , \qquad S = \overline{T} . $$
$T$ là một sàng, vì $gk \in S_f$ với $g \in S_f$. Ta chỉ ra rằng $f^* S = S_f$ với $f \in R$. Theo @lem:shfs-closure, $f^* S = \overline{f^* T}$. Nếu $g \in S_f$, thì $fg \in T$, nên $S_f \subseteq f^* T$ và $S_f = \overline{S_f} \subseteq \overline{f^* T}$. Ngược lại, cho $h \in f^* T$, tức là $fh = f' g'$ với $f' \in R$ và $g' \in S_{f'}$. Theo điều kiện tương thích,
$$ h^* S_f = S_{fh} = S_{f' g'} = g'^* S_{f'} = \top , $$
vì $g' \in S_{f'}$. Vậy $h \in S_f$. Do đó $f^* T \subseteq S_f$, và $\overline{f^* T} \subseteq S_f$ vì $S_f$ là đóng. Vậy $S$ là một phần tử dán.

2. Theo @lem:shfs-closed-sub, mỗi $\chi_A(x)$ là đóng, nên $\chi_A$ là một ánh xạ $F \to \Omega_J$, và $\chi_A^{-1}(\top) = A$. Cho $\chi \colon F \to \Omega_J$ là một ánh xạ với $\chi^{-1}(\top) = A$. Xem như một ánh xạ vào $\Omega$, nó bằng $\chi_A$ theo @thm:pshf-classifier. Các tích thớ của các bó được tạo tại mỗi giai đoạn (@prop:shfs-limits-colimits), nên kéo lùi của $\top$ theo $\chi$ là bó con $\chi^{-1}(\top)$. Theo @thm:shfs-epi, mỗi đơn cấu vào $F$ đẳng cấu với phép bao hàm của một bó con. Vậy $\top$ là một bộ phân loại vật con.
:::

## Ba ví dụ

::: example ex:shfs-closed-spaces (Các sàng đóng của một không gian)
Cho $X$ là một không gian với tôpô phủ mở, và cho $U$ là tập mở. Với một tập mở $W \subseteq U$, cho $S_W$ là sàng các tập mở $V \subseteq W$. Các sàng đóng trên $U$ chính là các $S_W$. Vậy $\Omega_J(U)$ là tập các tập con mở của $U$, với phép hạn chế $W \mapsto W \cap V$.

Cho $S$ là đóng, và cho $W$ là hợp của các tập của nó. Nếu $V \subseteq W$, thì các tập $V \cap V'$ với $V' \in S$ nằm trong $S$ và phủ $V$, nên $V \in S$. Do đó $S = S_W$. Ngược lại, nếu các tập của $S_W$ nằm trong $V$ phủ $V$, thì $V \subseteq W$, nên $S_W$ là đóng. Với mỗi sàng $S$, $\overline{S} = S_W$ với $W$ là hợp của các tập của $S$. @fig:shfs-closed-sieve chỉ ra một sàng và bao đóng của nó trên một khoảng.
:::

::: figure fig:shfs-closed-sieve {fig=f10-shfs-closed-sieve width=0.95}
Một sàng trên $U = (0, 3)$ và bao đóng của nó. Sàng $S$ gồm các tập mở nằm trong $(0, 1.5)$ hoặc nằm trong $(1, 2.5)$. Bao đóng của nó gồm mọi tập mở nằm trong hợp $W = (0, 2.5)$. Khoảng $(0.5, 2)$ không nằm trong tập sinh nào, nhưng các phần của nó nằm trong các tập sinh phủ nó, nên nó nằm trong bao đóng và không nằm trong $S$. Chương trình kiểm tra hợp và hai phép bao hàm.
:::

::: example ex:shfs-closed-atomic (Hai sàng đóng)
Cho $J$ là tôpô nguyên tử trên một phạm trù có điều kiện hình vuông (@def:gtop-atomic), tức là các sàng phủ là các sàng khác rỗng. Sàng rỗng là đóng, vì $f^* \varnothing = \varnothing$ không phủ. Một sàng khác rỗng thì phủ, nên bao đóng của nó là $\top$. Do đó $\Omega_J(c) = \{ \varnothing, \top_c \}$, và $\Omega_J \cong 1 \sqcup 1$ là tiền bó hằng có hai phần tử. Vậy các bó con của một bó $F$ là các tiền bó con $A \subseteq F$ sao cho $x \cdot f \in A$ kéo theo $x \in A$.
:::

::: example ex:shfs-closed-chain (Các phủ hữu hạn trên một xích)
Trên tập $[0, 1)$, lấy các tập mở $U_t = [0, t)$ với $0 \le t \le 1$. Chúng tạo thành một xích, và $U_s \subseteq U_t$ khi và chỉ khi $s \le t$. Một sàng trên $U_t$ là một tập dưới của $[0, t]$, nên nó là $\varnothing$, một tập $\{ s < r \}$ với $0 < r \le t$, hoặc một tập $\{ s \le r \}$ với $0 \le r \le t$.

Với tôpô phủ mở, $\{ s < r \}$ phủ $U_r$, vì hợp của các $U_s$ với $s < r$ là $U_r$. Vậy các sàng đóng trên $U_t$ là các tập $\{ s \le r \}$, mỗi tập ứng với một tập mở $U_r \subseteq U_t$, như trong @ex:shfs-closed-spaces.

Bây giờ cho một sàng là phủ nếu có hữu hạn tập của nó phủ. Một hợp hữu hạn các phần tử của một xích là phần tử lớn nhất trong chúng. Vậy trên $U_t$ với $t > 0$ chỉ sàng cực đại phủ, còn trên $U_0 = \varnothing$ mọi sàng đều phủ. Tính bắc cầu đúng, vì một sàng phủ trên $U_t$ với $t > 0$ là cực đại, nên đây là một tôpô. Một sàng $S$ trên $U_t$ là đóng khi và chỉ khi nó chứa mỗi $s$ mà với nó $s^* S$ phủ. Với $s > 0$ điều này nói rằng $s \in S$, và với $s = 0$ nó nói rằng $0 \in S$. Vậy các sàng đóng là các sàng khác rỗng: mọi tập $\{ s < r \}$ và $\{ s \le r \}$.
:::

::: check chk:shfs-classifier
1. Giả sử chỉ các sàng cực đại phủ. Những sàng nào là đóng, và $\Omega_J$ là gì?
2. Trên không gian rời rạc $\{p, q\}$, hãy liệt kê các sàng đóng trên $X$ và trên $\varnothing$.
3. Trong @ex:shfs-closed-atomic, $\chi_A$ là gì với bó con $A = \varnothing$ của $1$?
:::
