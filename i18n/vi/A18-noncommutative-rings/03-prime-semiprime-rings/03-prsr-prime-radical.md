---
title: "Căn nguyên tố"
source: content/A18-noncommutative-rings/03-prime-semiprime-rings/03-prsr-prime-radical.md
source_hash: "93da82e7"
translator: agent
reviewed_by: ""
---

Căn nguyên tố là giao của mọi iđêan nguyên tố. Các tập gọi là m-hệ mô tả các phần tử của nó, và nó là iđêan nhỏ nhất có vành thương nửa nguyên tố.

::: definition def:prsr-semiprime (Iđêan nửa nguyên tố, vành nửa nguyên tố) {lean="none: Mathlib has no semiprime two-sided ideals of noncommutative rings"}
Cho $R$ là một vành. Một iđêan $I$ của $R$ là nửa nguyên tố khi với mọi $a \in R$
$$ aRa \subseteq I \implies a \in I . $$
Vành $R$ là một **vành nửa nguyên tố** khi $0$ là một iđêan nửa nguyên tố, tức là khi $aRa = 0$ buộc $a = 0$.
:::

Lấy $b = a$ trong @prop:prsr-elements: mọi iđêan nguyên tố đều nửa nguyên tố. Khác với một iđêan nguyên tố, một iđêan nửa nguyên tố có thể là chính $R$, và vành $0$ là nửa nguyên tố nhưng không nguyên tố. Giao của các iđêan nửa nguyên tố là nửa nguyên tố: nếu $aRa$ nằm trong mỗi iđêan đó, thì $a$ nằm trong mỗi iđêan đó. Như trong @prop:prsr-elements, $I$ là nửa nguyên tố khi và chỉ khi vành $R/I$ là nửa nguyên tố.

## Các tập tránh một iđêan nguyên tố

Nếu $P$ là một iđêan nguyên tố, thì $S = R \setminus P$ có một tính chất thay cho tính đóng với phép nhân.

::: definition def:prsr-m-system (m-hệ) {lean="none: Mathlib has no m-systems"}
Cho $R$ là một vành. Một tập con $S \subseteq R$ là một **m-hệ** (m-system) nếu với mọi $a, b \in S$, có một $r \in R$ sao cho $arb \in S$.
:::

Định nghĩa cho phép $0 \in S$: các tập $\{0\}$ và $R$ là các m-hệ. Tập rỗng cũng là một m-hệ, vì nó không có cặp $a, b$ nào để kiểm tra. Các kết quả dưới đây dùng các m-hệ không chứa $0$.

::: example ex:prsr-m-systems (Ba m-hệ)
1. Cho $P \neq R$ là một iđêan. Theo @prop:prsr-elements, $R \setminus P$ là một m-hệ khi và chỉ khi $P$ là nguyên tố. Tập này khác rỗng, vì $1 \notin P$.
2. Với $a \in R$, các lũy thừa $S = \{a, a^2, a^3, \dots\}$ tạo thành một m-hệ với $r = 1$, vì $a^i \cdot 1 \cdot a^j = a^{i+j}$. Tập này chứa $0$ khi và chỉ khi $a$ lũy linh.
3. Trong $M_2(k)$ trên một trường $k$, cho $S = \{E_{11}, E_{12}, E_{21}, E_{22}\}$. Theo @eq:prsr-matrix-units, $E_{ij} E_{jk} E_{kl} = E_{il} \in S$, nên $S$ là một m-hệ. Tập này không đóng với phép nhân: $E_{11} E_{22} = 0 \notin S$.
:::

Mọi tập đóng với phép nhân đều là một m-hệ, với $r = 1$. Phần 3 cho thấy điều ngược lại sai, và chương trình của chúng ta kiểm tra điều đó trong $M_2(\mathbb{Z}/2)$. Ở đó $15$ ma trận khác không cũng tạo thành một m-hệ, vì $M_2(\mathbb{Z}/2)$ là vành nguyên tố.

::: lemma lem:prsr-avoid (Các iđêan tránh một m-hệ) {lean="none: Mathlib has no m-systems"}
Cho $R$ là một vành, cho $S$ là một m-hệ khác rỗng, và cho $I$ là một iđêan với $I \cap S = \emptyset$. Khi đó có một iđêan $P \supseteq I$ tối đại trong số các iđêan chứa $I$ và không giao $S$. Mỗi $P$ như vậy đều là nguyên tố.
:::

::: proof
Cho $\mathcal{F}$ là tập các iđêan $J \supseteq I$ với $J \cap S = \emptyset$, sắp thứ tự theo bao hàm. Tập này chứa $I$. Với một xích khác rỗng trong $\mathcal{F}$, hợp $U$ của nó là một iđêan, vì hai phần tử bất kỳ của $U$ cùng nằm trong một iđêan của xích. Ngoài ra $U \supseteq I$ và $U \cap S = \emptyset$. Vậy mọi xích đều có một cận trên trong $\mathcal{F}$, và [[zorns-lemma|bổ đề Zorn]] (A2, @thm:fld-zorn) cho một phần tử tối đại $P$.

Cho $P$ tối đại trong $\mathcal{F}$. Vì $S$ khác rỗng và $P \cap S = \emptyset$, ta có $P \neq R$. Cho $a, b \notin P$. Iđêan $P + RaR$ lớn hơn $P$, nên nó giao $S$, do tính tối đại: có $s \in S$ với $s = p + x$, $p \in P$, $x \in RaR$. Tương tự, có $t \in S$ với $t = q + y$, $q \in P$, $y \in RbR$. Vì $S$ là một m-hệ, $srt \in S$ với một $r \in R$ nào đó. Ta có
$$ srt = prt + xrq + xry , $$
và hai số hạng đầu thuộc $P$. Số hạng $xry$ là một tổng các tích $u a v r w b z$ với $u, v, w, z \in R$. Nếu $aRb \subseteq P$, thì mỗi $a (vrw) b$ thuộc $P$, nên $xry \in P$ và $srt \in P$. Điều này sai, vì $srt \in S$. Vậy $aRb \not\subseteq P$, và $P$ là nguyên tố theo @prop:prsr-elements.
:::

## Giao của các iđêan nguyên tố

::: definition def:prsr-prime-radical (Căn nguyên tố) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Cho $R$ là một vành. **Căn nguyên tố** $\operatorname{Nil}_*(R)$ là giao của mọi iđêan nguyên tố của $R$.
:::

Các sách cũng gọi nó là căn nil dưới hoặc căn Baer. Vành $0$ không có iđêan nguyên tố nào, và giao của họ rỗng là chính vành đó, nên $\operatorname{Nil}_*(0) = 0$.

::: theorem thm:prsr-prime-radical (Căn nguyên tố) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Cho $R$ là một vành và $N = \operatorname{Nil}_*(R)$.

1. Một phần tử $a \in R$ thuộc $N$ khi và chỉ khi mọi m-hệ chứa $a$ đều chứa $0$.
2. $N$ là một [[nil-ideal|iđêan nil]].
3. $N$ là một iđêan nửa nguyên tố, và $N \subseteq I$ với mọi iđêan nửa nguyên tố $I$ của $R$. Vậy $N$ là iđêan $I$ nhỏ nhất sao cho $R/I$ là một vành nửa nguyên tố.
:::

::: proof
1. Cho $a \notin N$. Khi đó $a \notin P$ với một iđêan nguyên tố $P$ nào đó. Tập $R \setminus P$ là một m-hệ theo @ex:prsr-m-systems. Nó chứa $a$ và không chứa $0$.

Ngược lại, cho $S$ là một m-hệ với $a \in S$ và $0 \notin S$. Iđêan $0$ không giao $S$, nên @lem:prsr-avoid cho một iđêan nguyên tố $P$ với $P \cap S = \emptyset$. Khi đó $a \notin P$, nên $a \notin N$.

2. Giao của các iđêan là một iđêan. Cho $a \in N$. Các lũy thừa của $a$ tạo thành một m-hệ chứa $a$ (@ex:prsr-m-systems), nên theo phần 1, m-hệ đó chứa $0$. Vậy $a^n = 0$ với một $n$ nào đó.

3. Mỗi iđêan nguyên tố đều nửa nguyên tố, và giao của các iđêan nửa nguyên tố là nửa nguyên tố. Vậy $N$ là nửa nguyên tố.

Bây giờ cho $I$ là một iđêan nửa nguyên tố và $a \notin I$. Ta dựng một m-hệ chứa $a$ và không giao $I$. Đặt $a_0 = a$. Nếu $a_k \notin I$, thì $a_k R a_k \not\subseteq I$, vì $I$ là nửa nguyên tố. Vậy ta có thể chọn $r_k$ sao cho
$$ a_{k+1} = a_k r_k a_k \notin I . $$
Đặt $S = \{a_0, a_1, a_2, \dots\}$. Khi đó $0 \notin S$, vì $0 \in I$.

Ta chỉ ra rằng $S$ là một m-hệ. Mỗi $a_{k+1}$ thuộc $a_k R$ và thuộc $R a_k$. Bằng quy nạp, $a_j \in a_i R \cap R a_i$ với mọi $j \geq i$. Cho $i \leq j$, và viết $a_j = a_i y$ và $a_j = z a_i$ với $y, z \in R$. Khi đó
$$ a_{j+1} = a_j r_j a_j = a_i (y r_j) a_j \quad \text{và} \quad a_{j+1} = a_j (r_j z) a_i . $$
Vậy cả $a_i R a_j$ và $a_j R a_i$ đều giao $S$, và $S$ là một m-hệ. Theo phần 1, $a \notin N$. Do đó $N \subseteq I$.
:::

@fig:prsr-msystem vẽ dãy $a_0, a_1, a_2, \dots$ của chứng minh này.

::: figure fig:prsr-msystem {fig=a18-prsr-msystem width=0.9}
Đây là m-hệ trong chứng minh của @thm:prsr-prime-radical. Mỗi số hạng $a_{k+1} = a_k r_k a_k$ nằm ngoài iđêan nửa nguyên tố $I$, và nó thuộc $a_k R$ và $R a_k$. Vậy một số hạng sau là một bội trái và cũng là một bội phải của mỗi số hạng trước nó.
:::

::: proposition prop:prsr-semiprime (Vành nửa nguyên tố) {lean="none: Mathlib has no semiprime rings that do not commute"}
Với một vành $R$, các điều sau là tương đương.

1. $R$ là nửa nguyên tố.
2. $\operatorname{Nil}_*(R) = 0$.
3. $R$ không có [[nilpotent-ideal|iđêan lũy linh]] khác không nào.
4. $R$ không có iđêan trái lũy linh khác không nào.
5. $R$ không có iđêan phải lũy linh khác không nào.
:::

::: proof
1 và 2 tương đương theo @thm:prsr-prime-radical[3]: nếu $0$ là nửa nguyên tố, thì $\operatorname{Nil}_*(R) \subseteq 0$, và nếu $\operatorname{Nil}_*(R) = 0$, thì $R \cong R/\operatorname{Nil}_*(R)$ là nửa nguyên tố.

Từ 1 suy ra 4 và 5. Cho $L \neq 0$ là một iđêan trái với $L^n = 0$, và lấy $n$ nhỏ nhất. Khi đó $n \geq 2$, và $K = L^{n-1}$ là một iđêan trái khác không với $K^2 \subseteq L^{2n-2} \subseteq L^n = 0$. Chọn $a \neq 0$ trong $K$. Khi đó $Ra \subseteq K$, nên $aRa \subseteq K \cdot K = 0$. Điều này mâu thuẫn với 1. Với một iđêan phải, dùng $aR \subseteq K$.

Từ 4 suy ra 3, và từ 5 suy ra 3, vì một iđêan vừa là một iđêan trái vừa là một iđêan phải.

Từ 3 suy ra 1. Cho $aRa = 0$. Iđêan $I = RaR$ có $I^2 = R(aRa)R = 0$, theo phép tính trong chứng minh của @prop:prsr-elements. Theo 3, $I = 0$, nên $a = 0$.
:::

Nếu $I^n = 0$ và $P$ là nguyên tố, thì $I \subseteq P$, theo @def:prsr-prime và quy nạp theo $n$. Vậy mọi iđêan lũy linh đều nằm trong $\operatorname{Nil}_*(R)$.

## Ví dụ

::: example ex:prsr-nilpotent-elements (Các phần tử lũy linh không tạo thành một iđêan)
Trong $M_2(k)$ trên một trường $k$, các phần tử $E_{12}$ và $E_{21}$ lũy linh, nhưng $(E_{12} + E_{21})^2 = E_{11} + E_{22} = 1$. Vậy các phần tử lũy linh không tạo thành một iđêan. Vì $M_2(k)$ là vành nguyên tố, $\operatorname{Nil}_*(M_2(k)) = 0$, trong khi $M_2(k)$ có các phần tử lũy linh khác không. Trong $M_2(\mathbb{Z}/2)$, chương trình của chúng ta tìm được $4$ phần tử lũy linh: $0$, $E_{12}$, $E_{21}$ và $E_{11} + E_{12} + E_{21} + E_{22}$.
:::

Trong một vành giao hoán, bức tranh khác hẳn. Nếu $a^n = 0$ và $P$ là nguyên tố, thì $a \in P$ theo @def:rquo-prime-ideal và quy nạp. Cùng với @thm:prsr-prime-radical[2], điều này cho thấy $\operatorname{Nil}_*(R)$ chính là tập các phần tử lũy linh.

::: example ex:prsr-two-radicals (Hai căn có bình phương bằng không)
Cho $A = k[x, y]/(x^2)$ trên một trường $k$, và cho $T_k$ là vành các ma trận tam giác trên cỡ $2 \times 2$ trên $k$.

Trong $A$, phần tử $x$ lũy linh, nên $(x) \subseteq \operatorname{Nil}_*(A)$. Iđêan $(x)$ là nguyên tố, vì $A/(x) \cong k[y]$ là một miền. Vậy $\operatorname{Nil}_*(A) = (x)$, với $(x)^2 = 0$, và $A/(x)$ là một vành nguyên tố.

Trong $T_k$, iđêan $N = k E_{12}$ có $N^2 = 0$, nên $N \subseteq \operatorname{Nil}_*(T_k)$. Các iđêan nguyên tố của $T_k$ là hạt nhân của $(a, b, c) \mapsto a$ và hạt nhân của $(a, b, c) \mapsto c$ (@sec:prsr-prime-ideals), và giao của chúng là $N$. Vậy $\operatorname{Nil}_*(T_k) = N$, cũng với $N^2 = 0$. Nhưng lần này $T_k/N \cong k \times k$ là nửa nguyên tố và không nguyên tố: $(1, 0) \cdot (k \times k) \cdot (0, 1) = 0$. Chương trình của chúng ta xác nhận $\operatorname{Nil}_*(T_k) = N$ với $k = \mathbb{Z}/p$, $p = 2, 3, 5$.
:::

::: example ex:prsr-nil-not-nilpotent (Một iđêan nil không lũy linh)
Cho $k$ là một trường, và cho $R$ có cơ sở gồm các $x^q$ với các số hữu tỉ $0 \leq q < 1$. Tích là $x^q x^s = x^{q+s}$ khi $q + s < 1$, và bằng $0$ trong trường hợp còn lại. Đây là thương của đại số vị nhóm của các số hữu tỉ $q \geq 0$ theo không gian con sinh bởi các $x^q$ với $q \geq 1$, nên nó là một vành giao hoán với $1 = x^0$.

Cho $I$ là không gian con sinh bởi các $x^q$ với $0 < q < 1$. Một phần tử khác không $f \in I$ là một tổng các số hạng $c\, x^q$ với $q \geq q_0$, với một $q_0 > 0$ nào đó. Khi đó mọi số hạng của $f^n$ có số mũ ít nhất là $n q_0$, nên $f^n = 0$ ngay khi $n q_0 \geq 1$. Vậy $I$ là một iđêan nil. Nhưng $x^{1/2} = (x^{1/(2n)})^n \in I^n$ với mọi $n$, nên $I^n \neq 0$, và $I$ không lũy linh.

Vì $R/I \cong k$ là một miền, $I$ là nguyên tố. Cùng với đoạn văn trước @ex:prsr-two-radicals, ta được $\operatorname{Nil}_*(R) = I$. Vậy một căn nguyên tố không nhất thiết lũy linh. A6, @def:jrad-nil-ideal, đưa ra một iđêan nil khác cũng không lũy linh.
:::

::: check chk:prsr-prime-radical

1. $\{1, -1\}$ có là một m-hệ của $\mathbb{Z}$ không? Còn $\{2\}$ thì sao?
2. Nêu một m-hệ của $M_2(k)$ chứa $E_{12}$ và không chứa $0$.
3. Vì sao một iđêan lũy linh nằm trong mọi iđêan nguyên tố?
:::
