---
title: Tập không đâu trù mật và tập gầy
source: content/N3-real-analysis/09-baire/01-baire-meagre.md
source_hash: "843fa296"
translator: agent
reviewed_by: ""
---

Có nhiều cách để nói rằng một tập số thực là nhỏ. Một tập hữu hạn là nhỏ, và một tập đếm được là nhỏ theo nghĩa của N1, vì tập số thực không đếm được (@thm:reals-uncountable). Chương này dùng một nghĩa thứ ba, chỉ phụ thuộc vào các tập mở. Một tập là nhỏ theo nghĩa này khi nó mỏng gần mỗi điểm: mỗi hình cầu chứa một hình cầu nhỏ hơn không giao với tập. Một hợp đếm được của những tập mỏng như vậy vẫn là nhỏ, và định lý Baire ở mục sau nói rằng nó không thể lấp đầy một không gian đầy đủ.

## Tập không đâu trù mật

Ta dùng phần trong và bao đóng của Chương 2 (@def:mtop-interior, @def:mtop-closure). Một tập trù mật có bao đóng là toàn bộ không gian (@def:mtop-dense). Thái cực ngược lại là một tập có bao đóng không chứa hình cầu nào.

::: definition def:baire-nowhere-dense (Tập không đâu trù mật)
Cho $X$ là một không gian mêtric. Một tập $A \subseteq X$ là một **tập không đâu trù mật** của $X$, hay **không đâu trù mật** trong $X$, khi bao đóng của nó có phần trong rỗng: $\operatorname{int} \overline{A} = \varnothing$.
:::

::: lean def:baire-nowhere-dense
:::

Cái tên nói rằng $A$ không trù mật trong hình cầu nào. Nếu $A$ trù mật trong một hình cầu $B(x, r)$, mỗi điểm của hình cầu sẽ nằm trong $\overline{A}$, và hình cầu sẽ nằm trong phần trong của $\overline{A}$. Kết quả tiếp theo cho dạng của định nghĩa mà các chứng minh trong chương này dùng.

::: proposition prop:baire-nowhere-dense-balls (Tập không đâu trù mật qua các hình cầu)
Cho $A$ và $A'$ là các tập con của một không gian mêtric $X$.

1. Tập $A$ không đâu trù mật khi và chỉ khi mỗi tập mở khác rỗng $U$ của $X$ chứa một tập mở khác rỗng $V$ với $V \cap A = \varnothing$.
2. Tập $A$ không đâu trù mật khi và chỉ khi tập mở $X \setminus \overline{A}$ trù mật trong $X$.
3. Nếu $A$ và $A'$ không đâu trù mật thì $A \cup A'$ và mỗi tập con của $A$ đều không đâu trù mật.
:::

::: proof
1. Giả sử $\operatorname{int} \overline{A} = \varnothing$, và cho $U$ là tập mở khác rỗng. Khi đó $U \not\subseteq \overline{A}$, vì nếu không thì $U \subseteq \operatorname{int} \overline{A}$. Vậy $V = U \setminus \overline{A}$ khác rỗng. Nó là tập mở, vì là giao của $U$ với tập mở $X \setminus \overline{A}$, và nó không giao với $A$. Ngược lại, giả sử $U = \operatorname{int} \overline{A}$ khác rỗng, và cho $V \subseteq U$ là tập mở khác rỗng. Một điểm $x \in V$ nằm trong $\overline{A}$, và tập mở $V$ chứa một hình cầu tâm $x$, nên $V$ giao với $A$. Vậy không có $V$ nào như thế tránh được $A$.
2. Một tập $D$ trù mật khi và chỉ khi mỗi tập mở khác rỗng đều giao với nó. Tập $X \setminus \overline{A}$ giao với mỗi tập mở khác rỗng $U$ khi và chỉ khi không có $U$ nào như thế nằm trong $\overline{A}$, nghĩa là khi $\operatorname{int} \overline{A} = \varnothing$.
3. Cho $U$ là tập mở khác rỗng. Theo phần 1, có một tập mở khác rỗng $V \subseteq U$ không giao với $A$, rồi một tập mở khác rỗng $V' \subseteq V$ không giao với $A'$. Vậy $V'$ không giao với $A \cup A'$. Mỗi tập không giao với $A$ thì cũng không giao với một tập con của $A$.
:::

::: lean prop:baire-nowhere-dense-balls
:::

Bằng quy nạp, một hợp hữu hạn của các tập không đâu trù mật là không đâu trù mật. Một hợp đếm được thì không nhất thiết, như tập số hữu tỉ cho thấy dưới đây.

::: example ex:baire-nowhere-dense (Các tập không đâu trù mật)
1. Trong $\mathbb{R}$, tập $\mathbb{Z}$ là tập đóng và không chứa khoảng nào. Vậy nó không đâu trù mật. Điều này cũng đúng cho mỗi tập hữu hạn.
2. Một đường thẳng trong $\mathbb{R}^2$ là tập đóng và không chứa hình tròn nào, nên nó không đâu trù mật trong $\mathbb{R}^2$. Trong chính $\mathbb{R}$, cả đường thẳng thì không phải là không đâu trù mật, nên khái niệm này phụ thuộc vào không gian.
3. Tập $A = \{ 1/n : n \ge 1 \}$ không đóng trong $\mathbb{R}$, và $\overline{A} = A \cup \{0\}$. Bao đóng này không chứa khoảng nào, nên $A$ không đâu trù mật.
4. Tập Cantor $C$ không đâu trù mật trong $\mathbb{R}$. Nó là tập đóng, và nó nằm trong tập $C_n$ của @def:cpt-cantor-set, một hợp của $2^n$ khoảng có độ dài $3^{-n}$. Vậy $C$ không chứa khoảng nào có độ dài lớn hơn $3^{-n}$, với mọi $n$, nghĩa là không chứa khoảng nào cả.
5. Tập $\mathbb{Q}$ có phần trong rỗng trong $\mathbb{R}$, nhưng nó không phải là không đâu trù mật, vì $\overline{\mathbb{Q}} = \mathbb{R}$. Phần trong rỗng là chưa đủ: bao đóng phải có phần trong rỗng.
6. Một điểm đơn $\{x\}$ của một không gian mêtric là tập đóng, và phần trong của nó là $\{x\}$ hoặc $\varnothing$. Vậy $\{x\}$ không đâu trù mật khi và chỉ khi $x$ không phải là một điểm cô lập của không gian (@def:mtop-isolated-point).
:::

Trong @fig:baire-cantor-nowhere-dense, hình cầu $B(\tfrac14, 0.06)$ quanh điểm $\tfrac14 = 0.0202\ldots_3$ của tập Cantor chứa khe $(\tfrac{7}{27}, \tfrac{8}{27})$, một khoảng mở không giao với $C$. Đây chính là phần 1 của @prop:baire-nowhere-dense-balls đang hoạt động. Mỗi hình cầu quanh mỗi điểm của $C$ đều chứa một khe như vậy.

::: figure fig:baire-cantor-nowhere-dense {fig=n3-baire-cantor-nowhere-dense width=0.8}
Trên: bước thứ năm của tập Cantor trên $[0, 1]$, và hình cầu $B(\tfrac14, 0.06)$ quanh điểm $\tfrac14$ của tập (màu nhạt). Dưới: cửa sổ $[0.17, 0.33]$, phóng to. Khe $(\tfrac{7}{27}, \tfrac{8}{27})$ của bước thứ ba (màu đậm) nằm trong hình cầu và không giao với tập Cantor.
:::

## Tập gầy và tập phần dư

Tập số hữu tỉ là một hợp đếm được của các điểm, và mỗi điểm không đâu trù mật trong $\mathbb{R}$. Baire gọi một hợp đếm được của các tập không đâu trù mật là một tập thuộc phạm trù thứ nhất. Tên hiện đại thì ngắn hơn.

::: definition def:baire-meagre (Tập gầy)
Cho $X$ là một không gian mêtric. Một tập $M \subseteq X$ là một **tập gầy** của $X$, hay **gầy** trong $X$, khi nó là một hợp đếm được $M = \bigcup_{n \ge 1} A_n$ của các tập không đâu trù mật $A_n$ của $X$.
:::

::: lean def:baire-meagre
:::

Một tập con của một tập gầy là tập gầy, theo phần 3 của @prop:baire-nowhere-dense-balls. Một hợp đếm được của các tập gầy là tập gầy, vì một hợp đếm được của các họ đếm được là một họ đếm được.

::: example ex:baire-meagre (Các tập gầy)
1. Mỗi tập con đếm được của $\mathbb{R}$ là tập gầy trong $\mathbb{R}$, vì mỗi điểm không đâu trù mật. Đặc biệt, $\mathbb{Q}$ gầy trong $\mathbb{R}$, và tập các số đại số cũng vậy.
2. Tập Cantor gầy trong $\mathbb{R}$, vì là một tập không đâu trù mật, dù nó không đếm được (@thm:cpt-cantor-set). Vậy một tập gầy không nhất thiết đếm được.
3. Tập $\mathbb{Q}$ gầy trong chính nó. Mỗi điểm $q$ không đâu trù mật trong $\mathbb{Q}$, vì mỗi hình cầu của $\mathbb{Q}$ quanh $q$ chứa các số hữu tỉ khác.
4. Tập $\mathbb{Z}$ không gầy trong chính nó. Mỗi điểm của $\mathbb{Z}$ là điểm cô lập, nên mỗi tập con khác rỗng $A$ của $\mathbb{Z}$ chứa một tập mở $\{n\}$, và $A$ không phải là không đâu trù mật. Tập con không đâu trù mật duy nhất của $\mathbb{Z}$ là $\varnothing$.
:::

Phần bù của một tập nhỏ là một tập lớn.

::: definition def:baire-residual (Tập phần dư)
Cho $X$ là một không gian mêtric. Một tập $R \subseteq X$ là một **tập phần dư** của $X$, hay là phần dư trong $X$, khi phần bù $X \setminus R$ của nó gầy trong $X$.
:::

::: lean def:baire-residual
:::

Một số sách gọi tập phần dư là tập đối gầy. Tập số vô tỉ là một tập phần dư của $\mathbb{R}$, vì phần bù $\mathbb{Q}$ của nó là tập gầy. Một giao đếm được của các tập phần dư là tập phần dư, và một tập chứa một tập phần dư là tập phần dư. Các tập phần dư có một mô tả qua các tập mở trù mật.

::: proposition prop:baire-residual-dense-open (Tập phần dư qua các tập mở trù mật)
Một tập $R$ của một không gian mêtric $X$ là tập phần dư khi và chỉ khi nó chứa giao $\bigcap_{n} U_n$ của đếm được các tập mở trù mật $U_n$ của $X$.
:::

::: proof
Giả sử $X \setminus R = \bigcup_n A_n$ với mỗi $A_n$ không đâu trù mật. Các tập $U_n = X \setminus \overline{A_n}$ là mở và trù mật theo phần 2 của @prop:baire-nowhere-dense-balls, và
$$ \bigcap_n U_n = X \setminus \bigcup_n \overline{A_n} \subseteq X \setminus \bigcup_n A_n = R . $$
Ngược lại, giả sử $\bigcap_n U_n \subseteq R$ với mỗi $U_n$ mở và trù mật. Tập $F_n = X \setminus U_n$ là tập đóng. Một tập mở khác rỗng nằm trong $F_n$ sẽ không giao với tập trù mật $U_n$, nên $F_n$ có phần trong rỗng, và nó không đâu trù mật, vì nó là bao đóng của chính nó. Khi đó $X \setminus R \subseteq \bigcup_n F_n$, một tập gầy, nên $X \setminus R$ là tập gầy.
:::

::: lean prop:baire-residual-dense-open
:::

## Tập G-delta và tập F-sigma

Các giao trong @prop:baire-residual-dense-open có một cái tên. Một hợp của các tập mở là tập mở, và một giao hữu hạn của các tập mở là tập mở, nhưng một giao đếm được thì không nhất thiết: các khoảng $(-\tfrac1n, \tfrac1n)$ có giao là $\{0\}$.

::: definition def:baire-g-delta (Tập G-delta)
Một tập của một không gian mêtric $X$ là một **tập G-delta**, viết là $G_\delta$, khi nó là giao của đếm được các tập mở của $X$.
:::

::: lean def:baire-g-delta
:::

::: definition def:baire-f-sigma (Tập F-sigma)
Một tập của một không gian mêtric $X$ là một **tập F-sigma**, viết là $F_\sigma$, khi nó là hợp của đếm được các tập đóng của $X$.
:::

::: lean def:baire-f-sigma
:::

Các chữ cái này đến từ Hausdorff. Chữ $G$ là từ tiếng Đức Gebiet, một miền mở, và $\delta$ là từ Durchschnitt, một phép giao. Chữ $F$ là từ tiếng Pháp fermé, đóng, và $\sigma$ là từ Summe, một phép hợp. Theo các quy tắc de Morgan, một tập là $G_\delta$ khi và chỉ khi phần bù của nó là $F_\sigma$.

::: example ex:baire-g-delta (Các tập G-delta và F-sigma)
1. Mỗi tập mở là $G_\delta$, và mỗi tập đóng là $F_\sigma$.
2. Mỗi tập đóng $A$ của một không gian mêtric là $G_\delta$, vì $A = \bigcap_n \{ x : d(x, A) < 1/n \}$ theo phần 2 của @cor:mcont-closed-sets. Vậy mỗi tập mở là $F_\sigma$.
3. Khoảng $[0, 1)$ là cả hai: $[0, 1) = \bigcap_n (-\tfrac1n, 1) = \bigcup_n [0, 1 - \tfrac1n]$.
4. Tập $\mathbb{Q}$ là $F_\sigma$ trong $\mathbb{R}$, vì là hợp của các tập đóng $\{q\}$. Vậy tập số vô tỉ là một tập $G_\delta$, giao của các tập mở $\mathbb{R} \setminus \{q\}$ với $q \in \mathbb{Q}$.
:::

Một tập $G_\delta$ trù mật $G = \bigcap_n U_n$ là tập phần dư trong mỗi không gian mêtric. Mỗi $U_n$ chứa $G$, nên nó trù mật, và @prop:baire-residual-dense-open áp dụng được. Chứng minh trong @sec:baire-first-uses rằng $\mathbb{Q}$ không phải là một tập $G_\delta$ của $\mathbb{R}$ cần định lý của mục tiếp theo.

::: check chk:baire-meagre
1. Tập $\{ m + 1/n : m \in \mathbb{Z}, \ n \ge 1 \}$ có không đâu trù mật trong $\mathbb{R}$ không?
2. Trục $x$ có không đâu trù mật trong $\mathbb{R}^2$ không? Nó có gầy trong $\mathbb{R}^2$ không?
3. Viết khoảng mở $(0, 1)$ dưới dạng một tập $F_\sigma$, và khoảng đóng $[0, 1]$ dưới dạng một tập $G_\delta$.
:::
