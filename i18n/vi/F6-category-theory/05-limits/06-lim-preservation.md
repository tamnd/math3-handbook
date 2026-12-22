---
title: Bảo toàn và tạo giới hạn
source: content/F6-category-theory/05-limits/06-lim-preservation.md
source_hash: "a845bace"
translator: agent
reviewed_by: ""
---

Một hàm tử biến một nón thành một nón. Đôi khi nó cũng biến một giới hạn thành một giới hạn, và đôi khi một giới hạn ở dưới đến từ đúng một giới hạn ở trên. Mục này đặt tên cho các tính chất đó, và tìm chúng cho các hàm tử Hom, các hàm tử quên và các phạm trù hàm tử.

## Ba tính chất

Cho $F \colon \mathcal{C} \to \mathcal{E}$ là một hàm tử, và cho $D \colon J \to \mathcal{C}$ là một biểu đồ. Một nón $(T, t)$ trên $D$ cho nón $(F(T), F t)$ trên $F \circ D$, với các cạnh $F(t_i)$, vì $F(D(u)) \circ F(t_i) = F(D(u) \circ t_i) = F(t_j)$.

::: definition def:lim-preserves (Bảo toàn, phản ánh và tạo giới hạn)
Cho $F \colon \mathcal{C} \to \mathcal{E}$ là một hàm tử, và cho $D \colon J \to \mathcal{C}$ là một biểu đồ với $J$ nhỏ.

1. $F$ bảo toàn giới hạn của $D$ khi, với mỗi giới hạn $(L, p)$ của $D$, nón $(F(L), F p)$ là một giới hạn của $F \circ D$. Ta nói $F$ **bảo toàn giới hạn** khi nó bảo toàn giới hạn của mọi biểu đồ như vậy.
2. $F$ phản ánh các giới hạn của $D$ khi một nón $(T, t)$ trên $D$ là một giới hạn mỗi khi $(F(T), F t)$ là một giới hạn của $F \circ D$.
3. $F$ tạo các giới hạn của $D$ khi nó phản ánh chúng, và với mỗi giới hạn $(M, q)$ của $F \circ D$, có một nón $(T, t)$ trên $D$ và một đẳng cấu nón từ $(F(T), F t)$ tới $(M, q)$. Ta nói $F$ **tạo giới hạn** khi nó tạo các giới hạn của mọi biểu đồ như vậy.

Bảo toàn, phản ánh và tạo đối giới hạn là các tính chất đối ngẫu.
:::

::: lean def:lim-preserves
:::

Hai sự kiện giúp các tính chất này dễ dùng. Thứ nhất, một nón $(T, t)$ đẳng cấu với một giới hạn $(L, p)$ qua một đẳng cấu nón $m \colon T \to L$ thì chính nó cũng là một giới hạn. Một nón $(S, s)$ phân tích qua $L$ bởi đúng một $h$, nên nó phân tích qua $T$ bởi $m^{-1} \circ h$ và không bởi cấu xạ nào khác. Thứ hai, theo @thm:lim-unique, một hàm tử bảo toàn giới hạn của $D$ ngay khi nó biến một giới hạn của $D$ thành một giới hạn.

Tạo giới hạn là tính chất mạnh nhất trong ba tính chất.

::: lemma lem:lim-creates-preserves (Tạo giới hạn cho ra giới hạn)
Cho $F$ tạo các giới hạn của $D$, và giả sử $F \circ D$ có một giới hạn. Khi đó $D$ có một giới hạn, và $F$ bảo toàn nó.
:::

::: proof
Cho $(M, q)$ là một giới hạn của $F \circ D$. Theo định nghĩa, có một nón $(T, t)$ trên $D$ với $(F(T), F t)$ đẳng cấu với $(M, q)$. Theo sự kiện thứ nhất ở trên, $(F(T), F t)$ là một giới hạn của $F \circ D$. Vì $F$ phản ánh các giới hạn của $D$, $(T, t)$ là một giới hạn của $D$. Vì $F$ biến giới hạn này thành một giới hạn, nó bảo toàn giới hạn của $D$.
:::

::: lean lem:lim-creates-preserves
:::

## Hàm tử Hom

Các hàm tử Hom bảo toàn mọi giới hạn. Đây chính là định nghĩa của giới hạn, đọc trong $\mathsf{Set}$.

::: theorem thm:lim-hom-preserves (Hàm tử Hom bảo toàn giới hạn)
Cho $\mathcal{C}$ nhỏ địa phương, và cho $X$ là một vật của $\mathcal{C}$. Hàm tử Hom $\operatorname{Hom}(X, -) \colon \mathcal{C} \to \mathsf{Set}$ bảo toàn giới hạn. Nói riêng,
$$ \operatorname{Hom}(X, \lim D) \cong \lim_i \operatorname{Hom}(X, D(i)) $$
với mỗi biểu đồ $D$ có giới hạn, qua ánh xạ $h \mapsto (p_i \circ h)_i$.
:::

::: proof
Cho $(L, p)$ là một giới hạn của $D \colon J \to \mathcal{C}$. Theo @prop:lim-set, một giới hạn của biểu đồ $i \mapsto \operatorname{Hom}(X, D(i))$ là tập $K$ các họ tương thích: các họ $(h_i)$ với $h_i \colon X \to D(i)$ và $D(u) \circ h_i = h_j$ với mỗi $u \colon i \to j$. Một họ như vậy là một nón trên $D$ với đỉnh $X$. Theo @def:lim-limit, nó là $(p_i \circ h)_i$ với đúng một $h \colon X \to L$. Vậy ánh xạ $h \mapsto (p_i \circ h)_i$ là một song ánh từ $\operatorname{Hom}(X, L)$ lên $K$.

Song ánh này là một đẳng cấu nón: ảnh của nón $\operatorname{Hom}(X, p)$ có các cạnh $h \mapsto p_i \circ h$, và đây là các phép chiếu của $K$ sau song ánh. Vậy $\operatorname{Hom}(X, L)$ với các cạnh này là một giới hạn, theo sự kiện thứ nhất của mục này.
:::

::: lean thm:lim-hom-preserves
:::

Định lý nói rằng một cấu xạ vào một giới hạn là một họ tương thích các cấu xạ vào các mảnh. Có ba trường hợp quen thuộc.

1. Một ánh xạ vào một tích là một cặp ánh xạ: $\operatorname{Hom}(X, Y \times Z) \cong \operatorname{Hom}(X, Y) \times \operatorname{Hom}(X, Z)$.
2. Hàm tử quên $U \colon \mathsf{Grp} \to \mathsf{Set}$ đẳng cấu với $\operatorname{Hom}(\mathbb{Z}, -)$, vì một đồng cấu $\mathbb{Z} \to G$ được xác định bởi ảnh của $1$, và mọi ảnh đều có thể xảy ra. Vậy $U$ bảo toàn giới hạn, và các hàm tử quên từ $\mathsf{Ring}$, đẳng cấu với $\operatorname{Hom}(\mathbb{Z}[x], -)$, và từ $\mathsf{Top}$, đẳng cấu với $\operatorname{Hom}(\{\ast\}, -)$, cũng vậy. Một hàm tử đẳng cấu với một hàm tử bảo toàn giới hạn thì cũng bảo toàn giới hạn, vì đẳng cấu tự nhiên cho một đẳng cấu nón.
3. Trong $\mathsf{Mod}_R$, một đồng cấu đi từ $R$ chính là ảnh của $1$. Vậy các phần tử của một hạt nhân, một tích hay một tích thớ của các môđun là các phần tử của cùng cách dựng đó trong $\mathsf{Set}$.

Hàm tử Hom phản biến biến đối giới hạn thành giới hạn: $\operatorname{Hom}(\operatorname{colim} D, X) \cong \lim_i \operatorname{Hom}(D(i), X)$ (@exr:lim-hom-colimits). Một ánh xạ đi ra từ một đối tích $Y \sqcup Z$ là một cặp ánh xạ đi ra từ $Y$ và $Z$, và một ánh xạ đi ra từ một bộ đối cân bằng là một ánh xạ có cùng giá trị trên hai ảnh.

## Hàm tử quên

Hàm tử quên của nhóm làm được nhiều hơn là bảo toàn giới hạn. Trên một giới hạn của các tập có một cấu trúc nhóm, và cấu trúc đó là duy nhất khi ta đòi hỏi các cạnh là đồng cấu.

::: proposition prop:lim-grp-creates (Hàm tử quên của nhóm tạo giới hạn)
Hàm tử quên $U \colon \mathsf{Grp} \to \mathsf{Set}$ tạo giới hạn.
:::

::: proof
Cho $D \colon J \to \mathsf{Grp}$ là một biểu đồ với $J$ nhỏ, và cho $(M, q)$ là một giới hạn của $U \circ D$. Cho $K$ là tập các họ tương thích của @prop:lim-set. Nó là một nhóm con của tích trực tiếp $\prod_i D(i)$: nếu $(x_i)$ và $(y_i)$ tương thích, thì $D(u)(x_i y_i) = D(u)(x_i) D(u)(y_i) = x_j y_j$, và điều tương tự đúng cho phần tử đơn vị và các phần tử nghịch đảo. Theo @thm:lim-unique, có một đẳng cấu nón $m \colon M \to K$ trong $\mathsf{Set}$. Trang bị cho $M$ luật nhóm $x \cdot y = m^{-1}(m(x) m(y))$. Khi đó $m$ là một đẳng cấu nhóm, và mỗi $q_i$ là phép chiếu $K \to D(i)$ sau $m$, nên nó là một đồng cấu. Ta được một nón trong $\mathsf{Grp}$ có ảnh qua $U$ chính là $(M, q)$.

Về tính phản ánh, cho $(T, t)$ là một nón trong $\mathsf{Grp}$ có ảnh là một giới hạn trong $\mathsf{Set}$. Hai phần tử $a, b \in T$ với $t_i(a) = t_i(b)$ với mọi $i$ thì bằng nhau. Thật vậy, các ánh xạ từ một tập một điểm tới $a$ và tới $b$ cùng phân tích một nón trên $U \circ D$, và một nón chỉ phân tích qua một giới hạn theo một cách duy nhất. Cho $(S, s)$ là một nón các nhóm. Có đúng một ánh xạ $h \colon S \to T$ với $t_i \circ h = s_i$. Với $x, y \in S$,
$$ t_i(h(xy)) = s_i(xy) = s_i(x) s_i(y) = t_i(h(x)) \, t_i(h(y)) = t_i(h(x) h(y)) $$
với mọi $i$, nên $h(xy) = h(x) h(y)$. Vậy $h$ là một đồng cấu, và nó là đồng cấu duy nhất phân tích nón đó, vì nó là ánh xạ tập hợp duy nhất làm được điều này.
:::

::: lean prop:lim-grp-creates
:::

Cùng chứng minh đó cho thấy các hàm tử quên từ $\mathsf{Ab}$, $\mathsf{Ring}$, $\mathsf{CRing}$ và $\mathsf{Mod}_R$ vào $\mathsf{Set}$ tạo giới hạn. Các phạm trù này có mọi giới hạn vì $\mathsf{Set}$ có chúng, theo @lem:lim-creates-preserves. Các hàm tử quên không bảo toàn đối giới hạn.

1. Vật đầu của $\mathsf{Grp}$ là nhóm tầm thường. Tập nền của nó có một phần tử, còn vật đầu của $\mathsf{Set}$ là tập rỗng.
2. Đối tích $\mathbb{Z}/2 \ast \mathbb{Z}/2$ là vô hạn, theo @sec:lim-products. Hợp rời của hai tập có $2$ phần tử thì có $4$ phần tử. Vậy $U$ không bảo toàn đối tích của hai vật.
3. Phép bao hàm $\mathsf{Ab} \to \mathsf{Grp}$ bảo toàn giới hạn, vì một tích hay một bộ cân bằng của các nhóm abel là abel. Nó không bảo toàn đối tích: $\mathbb{Z} \oplus \mathbb{Z}$ là abel, còn $\mathbb{Z} \ast \mathbb{Z}$ thì không.

Chương 6 giải thích hiện tượng này. Một hàm tử có liên hợp trái thì bảo toàn giới hạn, và các hàm tử quên có các hàm tử tự do làm liên hợp trái. Vậy một hàm tử quên không bảo toàn đối giới hạn thì không có liên hợp phải.

Hàm tử quên $U \colon \mathsf{Top} \to \mathsf{Set}$ hành xử theo một cách mới. Theo @thm:lim-top, giới hạn và đối giới hạn của một biểu đồ các không gian có tập nền là giới hạn và đối giới hạn của các tập nền. Vậy $U$ bảo toàn giới hạn và đối giới hạn. Nhưng $U$ không phản ánh chúng.

1. Cho $\mathbb{R}_d$ là tập $\mathbb{R}$ với tôpô rời rạc. Ánh xạ đồng nhất $\mathbb{R}_d \to \mathbb{R}$ là một nón trên biểu đồ có một vật $\mathbb{R}$ và cấu xạ đồng nhất của nó. Ảnh của nó trong $\mathsf{Set}$ là một song ánh, nên nó là một giới hạn ở đó. Nó không phải là một giới hạn trong $\mathsf{Top}$, vì nón $1_{\mathbb{R}}$ không phân tích qua nó bởi một ánh xạ liên tục nào.
2. Tập $\mathbb{R}^2$ với tôpô rời rạc và hai phép chiếu là một nón trên cặp $\mathbb{R}, \mathbb{R}$. Ảnh của nó là một tích trong $\mathsf{Set}$. Nó không phải là một tích trong $\mathsf{Top}$, vì tôpô tích không rời rạc.
3. Một cách đối ngẫu, ánh xạ đồng nhất $\mathbb{R} \to \mathbb{R}_i$ vào tôpô thô là một đối nón trên biểu đồ có một vật $\mathbb{R}$. Nó là một đối giới hạn trong $\mathsf{Set}$, nhưng không phải trong $\mathsf{Top}$.

Vậy $U$ không tạo giới hạn và cũng không tạo đối giới hạn. Một nón các không gian là một giới hạn chỉ khi đỉnh của nó có đúng tôpô cần có, và các tập hợp không nhìn thấy tôpô.

## Giới hạn trong phạm trù hàm tử

Một biểu đồ trong một phạm trù hàm tử $[\mathcal{C}, \mathcal{E}]$ cho một biểu đồ trong $\mathcal{E}$ tại mỗi vật của $\mathcal{C}$. Giới hạn được tính ở đó, từng vật một.

::: theorem thm:lim-pointwise (Giới hạn trong một phạm trù hàm tử)
Cho $\mathcal{C}$ và $J$ nhỏ, và cho $D \colon J \to [\mathcal{C}, \mathcal{E}]$ là một biểu đồ. Với mỗi vật $X$ của $\mathcal{C}$, cho $D_X \colon J \to \mathcal{E}$ là biểu đồ $i \mapsto D(i)(X)$, và cho $(L(X), p_X)$ là một giới hạn của $D_X$. Khi đó có đúng một cách biến $L$ thành một hàm tử $\mathcal{C} \to \mathcal{E}$ sao cho mỗi họ $p_i = (p_{i, X})_X$ là một phép biến đổi tự nhiên $L \Rightarrow D(i)$. Với hàm tử này, $(L, p)$ là một giới hạn của $D$. Nói riêng, $[\mathcal{C}, \mathcal{E}]$ đầy đủ khi $\mathcal{E}$ đầy đủ.
:::

::: proof
Cho $f \colon X \to Y$ là một cấu xạ của $\mathcal{C}$. Với $u \colon i \to j$ trong $J$, tính tự nhiên của $D(u)$ cho $D(u)_Y \circ D(i)(f) = D(j)(f) \circ D(u)_X$. Vậy
$$ D(u)_Y \circ D(i)(f) \circ p_{i, X} = D(j)(f) \circ D(u)_X \circ p_{i, X} = D(j)(f) \circ p_{j, X} , $$
và các cấu xạ $D(i)(f) \circ p_{i, X}$ tạo thành một nón trên $D_Y$ với đỉnh $L(X)$. Vậy có đúng một $L(f) \colon L(X) \to L(Y)$ với
$$ p_{i, Y} \circ L(f) = D(i)(f) \circ p_{i, X} \quad \text{với mọi } i . $$
Phương trình này là hình vuông tự nhiên của $p_i$ tại $f$, nên $L(f)$ không có lựa chọn nào khác. Với $g \colon Y \to Z$, cả $L(g) \circ L(f)$ và $L(g \circ f)$ đều thỏa phương trình của $g \circ f$, bằng cách dùng phương trình hai lần. Chúng phân tích cùng một nón trên $D_Z$, nên chúng bằng nhau. Tương tự, $L(1_X) = 1_{L(X)}$. Vậy $L$ là một hàm tử, mỗi $p_i$ là tự nhiên, và $(L, p)$ là một nón trên $D$, vì $D(u) \circ p_i = p_j$ đúng tại mỗi $X$.

Cho $(T, t)$ là một nón trên $D$, với $t_i \colon T \Rightarrow D(i)$. Tại mỗi $X$, các cấu xạ $t_{i, X}$ tạo thành một nón trên $D_X$, nên có đúng một $m_X \colon T(X) \to L(X)$ với $p_{i, X} \circ m_X = t_{i, X}$. Với $f \colon X \to Y$, cả hai cấu xạ $L(f) \circ m_X$ và $m_Y \circ T(f)$ đều cho
$$ p_{i, Y} \circ L(f) \circ m_X = D(i)(f) \circ t_{i, X} = t_{i, Y} \circ T(f) = p_{i, Y} \circ m_Y \circ T(f) . $$
Chúng phân tích cùng một nón trên $D_Y$, nên chúng bằng nhau, và $m$ là tự nhiên. Nó là cấu xạ nón duy nhất, vì mỗi thành phần là duy nhất.
:::

::: lean thm:lim-pointwise
:::

Phát biểu đối ngẫu tính đối giới hạn tại từng vật, nên $[\mathcal{C}, \mathsf{Set}]$ là đầy đủ và đối đầy đủ. Sau đây là ba ví dụ.

1. *Tác động.* Các $G$-tập là các hàm tử $\mathsf{B}G \to \mathsf{Set}$. Tích của hai $G$-tập $X$ và $Y$ là $X \times Y$ với $g \cdot (x, y) = (g \cdot x, g \cdot y)$. Đối tích là hợp rời, với $G$ tác động trên từng phần.
2. *Mũi tên.* Các hàm tử $\mathsf{2} \to \mathsf{Set}$ là các ánh xạ $f \colon A \to B$. Tích của $f$ và $f' \colon A' \to B'$ là $f \times f' \colon A \times A' \to B \times B'$.
3. *Tiền bó.* Với một không gian $X$, các tiền bó trên tập sắp thứ tự bộ phận các tập mở của $X$ tạo thành một phạm trù hàm tử. Tích của các tiền bó $C(-, \mathbb{R})$ và $C(-, \mathbb{Z})$ gán $C(V, \mathbb{R}) \times C(V, \mathbb{Z})$ cho tập mở $V$.

Định lý cho một quy tắc để đổi chỗ hai giới hạn. Cho $I$ và $J$ nhỏ, và cho $D \colon I \times J \to \mathcal{E}$ là một hàm tử. Theo @thm:fnt-bifunctor, $D$ là một hàm tử $I \to [J, \mathcal{E}]$, và cũng là một hàm tử $J \to [I, \mathcal{E}]$.

::: corollary cor:lim-commute (Giới hạn giao hoán với giới hạn)
Cho $\mathcal{E}$ đầy đủ, và cho $D \colon I \times J \to \mathcal{E}$ là một hàm tử với $I$ và $J$ nhỏ. Khi đó
$$ \lim_{i} \lim_{j} D(i, j) \cong \lim_{(i, j)} D(i, j) \cong \lim_{j} \lim_{i} D(i, j) . $$
:::

::: proof
Một nón với đỉnh $T$ trên biểu đồ $i \mapsto \lim_j D(i, j)$ là một họ các cấu xạ $T \to \lim_j D(i, j)$ tương thích theo $i$. Theo @def:lim-limit, mỗi cấu xạ như vậy là một họ $T \to D(i, j)$ tương thích theo $j$. Vậy nón đó là một họ $t_{ij} \colon T \to D(i, j)$ tương thích với các cấu xạ của $I$ và của $J$. Các cấu xạ này sinh ra các cấu xạ của $I \times J$, nên đây là một nón trên $D$. Tương ứng này tự nhiên theo $T$, nên hai giới hạn biểu diễn cùng một tiền bó $\operatorname{Cone}(-, D)$, và chúng đẳng cấu theo @prop:lim-representation và @thm:yon-unique. Đẳng cấu thứ hai suy ra do tính đối xứng.
:::

::: lean cor:lim-commute
:::

Chẳng hạn, $(X \times Y) \times Z \cong X \times (Y \times Z)$, vì cả hai đều là giới hạn của biểu đồ rời rạc trên ba vật. Hạt nhân của $f \times f' \colon A \times A' \to B \times B'$ trong $\mathsf{Grp}$ là $\ker f \times \ker f'$, vì hạt nhân là một bộ cân bằng, và bộ cân bằng giao hoán với tích. Nói chung, giới hạn không giao hoán với đối giới hạn. @sec:lim-filtered tìm một trường hợp mà chúng giao hoán.

::: check chk:lim-preservation
1. Hàm tử quên $\mathsf{Ab} \to \mathsf{Set}$ có biến đối tích $\mathbb{Z} \oplus \mathbb{Z}$, cùng với hai phép nhúng của nó, thành một đối tích của các tập hợp không?
2. Chứng minh rằng hàm tử $\operatorname{Hom}(\{\ast\}, -) \colon \mathsf{Top} \to \mathsf{Set}$ đẳng cấu với hàm tử quên.
3. Cho $G = \mathbb{Z}/2$ tác động lên $X = G$ bằng phép cộng, và lên một tập một điểm $Y$. Tìm số phần tử và số quỹ đạo của tích và của đối tích của $X$ và $Y$ trong phạm trù các $G$-tập.
:::
