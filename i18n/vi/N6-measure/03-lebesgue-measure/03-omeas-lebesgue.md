---
title: Độ đo Lebesgue trên đường thẳng
source: content/N6-measure/03-lebesgue-measure/03-omeas-lebesgue.md
source_hash: "9507a668"
translator: agent
reviewed_by: ""
---

Ta áp dụng định lý Carathéodory cho độ đo ngoài của các khoảng và chứng minh rằng các tập đo được bao gồm các tập Borel của Chương 2.

::: definition def:omeas-lebesgue-measure (Độ đo Lebesgue)
Một tập $E \subseteq \mathbb{R}$ là **tập đo được Lebesgue** nếu nó là tập đo được Carathéodory đối với độ đo ngoài Lebesgue $m^*$. Ta viết $\mathcal{L}$ cho họ các tập đo được Lebesgue. Thu hẹp $m$ của $m^*$ lên $\mathcal{L}$ là **độ đo Lebesgue**.
:::

Theo @thm:omeas-caratheodory, $\mathcal{L}$ là một $\sigma$-đại số và $m$ là một độ đo đầy đủ trên nó. Theo @prop:omeas-null-measurable mọi tập có độ đo ngoài $0$ đều thuộc $\mathcal{L}$, nên theo @prop:omeas-countable-null mọi tập đếm được cũng vậy. Câu hỏi là các khoảng có thuộc $\mathcal{L}$ không.

## Các nửa đường thẳng qua phép thử

Chứng minh cắt mỗi khoảng của một phủ như trong hình bên phải của @fig:omeas-split.

::: lemma lem:omeas-half-line
Với mọi $a \in \mathbb{R}$, nửa đường thẳng $(a, \infty)$ đo được Lebesgue.
:::

::: proof
Đặt $A = (a, \infty)$ và cho $E$ là một tập thử với $m^*(E) < \infty$. Theo @eq:omeas-caratheodory-half ta phải chứng minh $m^*(E \cap A) + m^*(E \setminus A) \le m^*(E)$. Cố định $\varepsilon > 0$ và một phủ của $E$ bằng các khoảng mở $I_k$ với $\sum_k \ell(I_k) \le m^*(E) + \varepsilon$.

Cắt mỗi $I_k$ tại $a$: $I_k' = I_k \cap (a, \infty)$ và $I_k'' = I_k \cap (-\infty, a]$. Cả hai đều là khoảng, có thể rỗng, và $\ell(I_k) = \ell(I_k') + \ell(I_k'')$. Các $I_k'$ phủ $E \cap A$ và các $I_k''$ phủ $E \setminus A$. Chúng không nhất thiết mở, nhưng theo @thm:omeas-interval $m^*(I) = \ell(I)$ với mọi khoảng, nên tính cộng tính dưới cho
$$ m^*(E \cap A) + m^*(E \setminus A) \le \sum_k \ell(I_k') + \sum_k \ell(I_k'') = \sum_k \ell(I_k) \le m^*(E) + \varepsilon. $$
Cho $\varepsilon \to 0$.
:::

::: proposition prop:omeas-borel-measurable
Mọi tập con Borel của $\mathbb{R}$ đều đo được Lebesgue, và $m(I) = \ell(I)$ với mọi khoảng $I$.
:::

::: proof
$\mathcal{L}$ là một $\sigma$-đại số chứa mọi nửa đường thẳng $(a, \infty)$ theo @lem:omeas-half-line. Vậy nó chứa các phần bù $(-\infty, a]$, các khoảng $(a, b] = (a, \infty) \cap (-\infty, b]$, và các khoảng mở $(a, b) = \bigcup_{n} (a, b - \frac1n]$. Mọi tập mở $U \subseteq \mathbb{R}$ là một hợp đếm được các khoảng mở: mỗi $x \in U$ nằm trong một khoảng có hai đầu hữu tỉ nằm trong $U$, và chỉ có đếm được các khoảng như vậy. Vậy $\mathcal{L}$ chứa mọi tập mở, và do đó chứa $\sigma$-đại số sinh bởi chúng, tức là $\sigma$-đại số Borel. Độ đo của một khoảng là $m(I) = m^*(I) = \ell(I)$ theo @thm:omeas-interval.
:::

Đây là một nửa câu trả lời cho bài toán của Chương 1: một độ dài trên nhiều tập, dù không phải trên mọi tập. Việc nó là độ đo duy nhất như vậy sẽ đến trong @sec:omeas-extension.

::: example ex:omeas-first-measures
1. $m(\mathbb{Q} \cap [0, 1]) = 0$, nên các số vô tỉ của $[0, 1]$ có độ đo $m([0, 1]) - 0 = 1$.
2. Một tập mở $U \subseteq \mathbb{R}$ là hợp các thành phần liên thông của nó, đó là các khoảng mở rời nhau, nhiều nhất đếm được. Vậy $m(U)$ là tổng độ dài của chúng. Chẳng hạn $m\big(\bigcup_{n \ge 1} (n, n + 2^{-n})\big) = \sum_n 2^{-n} = 1$.
3. Cho $r_1, r_2, \dots$ liệt kê các số hữu tỉ của $[0, 1]$ như trong @fig:omeas-rationals, và cho $U$ là hợp các khoảng mở dài $\varepsilon 2^{-n}$ quanh $r_n$. Khi đó $U$ mở và trù mật trong $[0, 1]$, nhưng $m(U) \le \varepsilon$. Phần bù $[0, 1] \setminus U$ của nó đóng, không chứa số hữu tỉ nào, nên không chứa khoảng nào, và có độ đo ít nhất $1 - \varepsilon$.
:::

Vậy một tập mở trù mật có thể nhỏ, và một tập không có điểm trong có thể lớn.

## Tịnh tiến và co giãn

Các đẳng thức @eq:omeas-translate cho độ đo ngoài chuyển sang các tập đo được.

::: proposition prop:omeas-translate-line
Nếu $E \in \mathcal{L}$, $x \in \mathbb{R}$ và $r \ne 0$ thì $E + x$ và $rE$ thuộc $\mathcal{L}$, với $m(E + x) = m(E)$ và $m(rE) = |r| \, m(E)$.
:::

::: proof
Đặt $\phi(y) = ry + x$. Đó là một song ánh của $\mathbb{R}$ với $m^*(\phi(S)) = |r| \, m^*(S)$ với mọi tập $S$, theo @eq:omeas-translate. Cho $F$ là một tập thử. Khi đó $F = \phi(S)$ với $S = \phi^{-1}(F)$, và $\phi$ ánh xạ $S \cap E$ lên $F \cap \phi(E)$ và $S \setminus E$ lên $F \setminus \phi(E)$. Vậy
$$ m^*(F \cap \phi(E)) + m^*(F \setminus \phi(E)) = |r| \big( m^*(S \cap E) + m^*(S \setminus E) \big) = |r| \, m^*(S) = m^*(F). $$
Vậy $\phi(E)$ qua phép thử.
:::

## Tập Cantor

Tập Cantor của N3 (@def:cpt-cantor-set) là giao của các tập $C_n$ trong @fig:omeas-cantor. Mỗi $C_n$ là hợp của $2^n$ khoảng đóng dài $3^{-n}$, và $C_{n+1}$ có được từ $C_n$ bằng cách bỏ đi một phần ba mở ở giữa của mỗi khoảng.

::: figure fig:omeas-cantor {fig=n6-omeas-cantor width=0.9}
Các bước $C_0, \dots, C_4$ của tập Cantor. Các mảnh nét đứt của hàng $n$ là $2^{n-1}$ phần ba mở ở giữa bị bỏ đi ở bước $n$, có tổng độ dài $2^{n-1}/3^n$. Bên phải, các độ dài này cộng lại bằng $1$.
:::

::: proposition prop:omeas-cantor
Tập Cantor $C$ là một tập compact có nhiều điểm như $\mathbb{R}$, và $m(C) = 0$. Mọi tập con của $C$ đều đo được Lebesgue và có độ đo $0$.
:::

::: proof
$C$ compact và có nhiều điểm như $\mathbb{R}$ theo @thm:cpt-cantor-set. Nó đóng, nên là tập Borel, nên đo được. Với mọi $n$, $C \subseteq C_n$ và $m(C_n) = 2^n 3^{-n} = (2/3)^n$, nên $m(C) \le (2/3)^n$ với mọi $n$ và $m(C) = 0$. Các tập con của $C$ có độ đo ngoài $0$, nên chúng đo được theo @prop:omeas-null-measurable.
:::

Vậy một tập có độ đo $0$ không nhất thiết đếm được. Mọi tập con của $C$ đều thuộc $\mathcal{L}$, nên $\mathcal{L}$ có nhiều phần tử như họ mọi tập con của $\mathbb{R}$, trong khi số tập Borel chỉ nhiều như số thực. Vậy phần lớn các tập con của $C$ không phải tập Borel; @exr:omeas-non-borel dựng một tập như vậy.

Tập Cantor béo $S$ của N3 (@prop:leb-fat-cantor) ở bước $k$ chỉ bỏ đi từ mỗi khoảng trong $2^{k-1}$ khoảng một khoảng ở giữa dài $4^{-k}$. Các độ dài bị bỏ cộng lại bằng $\sum_k 2^{k-1} 4^{-k} = \frac12$, nên $m(S) = \frac12$. Tập $S$ đóng và không chứa khoảng nào, nhưng có độ đo dương.

::: remark rem:omeas-l-not-all
Không phải mọi tập đều đo được Lebesgue: một tập Vitali thì không (@rem:omeas-vitali-fails). Vậy có các bao hàm ngặt
$$ \mathcal{B}(\mathbb{R}) \subsetneq \mathcal{L} \subsetneq \mathcal{P}(\mathbb{R}). $$
Thực ra mọi tập đo được Lebesgue sai khác một tập Borel bởi một tập con của một tập Borel có độ đo $0$, nên $\mathcal{L}$ là bổ sung của $\sigma$-đại số Borel theo $m$. Ta chứng minh điều này trong @sec:omeas-regularity.
:::

::: check chk:omeas-lebesgue
1. Tìm $m\big(\bigcup_{n \ge 1} [n, n + \frac{1}{n^2}]\big)$.
2. Tập các số trong $[0, 1]$ có một khai triển thập phân chỉ dùng các chữ số $0$ và $9$ có đếm được không? Độ đo của nó là bao nhiêu?
3. Trong chứng minh của @lem:omeas-half-line, vì sao ta cần @thm:omeas-interval cho các khoảng không mở?
:::
