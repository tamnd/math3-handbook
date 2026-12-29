---
title: "Hàm định giá"
source: content/G26-convex-geometry/12-valuations/02-vltn-valuations.md
source_hash: "1dffdcf3"
translator: agent
reviewed_by: ""
---

Thể tích có tính cộng: khi ta ghép hai tập, ta cộng các thể tích của chúng và trừ đi thể tích của phần chồng lên nhau. Mục này biến quy tắc đó thành một định nghĩa, chỉ ra rằng các thể tích nội tại tuân theo nó, và mở rộng mỗi hàm định giá liên tục từ các vật thể lồi lên các hợp hữu hạn của các vật thể lồi. Mở rộng của hằng số $1$ là đặc trưng Euler.

## Định nghĩa

Gọi $\mathcal{K}^n$ là tập các vật thể lồi trong $\mathbb{R}^n$, tức là các tập lồi compact khác rỗng, với khoảng cách Hausdorff $d_H$ của Chương 2.

::: definition def:vltn-valuation (Hàm định giá) {lean="none: Mathlib chỉ có các định giá trên vành, không có hàm định giá trên các vật thể lồi"}
Một hàm $\mu: \mathcal{K}^n \to \mathbb{R}$ là một **hàm định giá trên các vật thể lồi** nếu
$$ \mu(K \cup L) + \mu(K \cap L) = \mu(K) + \mu(L) $$ {#eq:vltn-valuation}
với mọi $K, L \in \mathcal{K}^n$ thỏa mãn $K \cup L \in \mathcal{K}^n$. Ta đặt $\mu(\emptyset) = 0$. Hàm định giá là liên tục nếu nó liên tục theo $d_H$, bất biến qua phép tịnh tiến nếu $\mu(K + t) = \mu(K)$ với mọi $t$, và bất biến qua phép dời hình nếu $\mu(gK) = \mu(K)$ với mọi phép dời hình thuận $g$. Nó là một **hàm định giá đơn** nếu $\mu(K) = 0$ với mỗi $K$ không có điểm trong.
:::

Nếu $K \cup L$ lồi, thì $K \cap L \ne \emptyset$, vì một tập lồi là liên thông, còn hợp của hai tập compact rời nhau thì không liên thông. Hàm $\mu \equiv 1$ là một hàm định giá, và thể tích cũng vậy.

::: proposition prop:vltn-intrinsic (Các thể tích nội tại là các hàm định giá) {lean="none: Mathlib không có thể tích nội tại"}
Mỗi thể tích nội tại $V_j$, $0 \le j \le n$, là một hàm định giá liên tục và bất biến qua phép dời hình trên $\mathcal{K}^n$. Thể tích $V_n$ là một hàm định giá đơn.
:::

::: proof
Cho $K \cup L$ lồi và $s \ge 0$. Khi đó $(K \cup L) + sB = (K + sB) \cup (L + sB)$. Ta chứng minh $(K \cap L) + sB = (K + sB) \cap (L + sB)$. Vế trái nằm trong vế phải. Lấy $x = k + sb = l + sb'$ với $k \in K$, $l \in L$ và $b, b' \in B$. Đoạn thẳng $[k, l]$ nằm trong $K \cup L$. Phần của đoạn thẳng nằm trong $K$ và phần nằm trong $L$ là các tập đóng khác rỗng phủ đoạn thẳng, nên chúng gặp nhau tại một điểm $z \in K \cap L$. Khoảng cách đến $x$ là một hàm lồi trên đoạn thẳng, nên $|x - z| \le \max(|x - k|, |x - l|) \le s$. Do đó $x \in (K \cap L) + sB$.

Thể tích tuân theo @eq:vltn-valuation với mọi tập compact. Vì vậy hai đa thức Steiner của @thm:mixv-steiner thỏa mãn quy tắc này với mỗi $s$, và các hệ số $\kappa_{n-j} V_j$ của chúng cũng vậy. Mỗi $V_j$ là một tổ hợp của các giá trị $\operatorname{vol}(K + s_i B)$ tại $n + 1$ điểm $s_i$, và theo @prop:cbod-operations và @prop:cbod-volume, các giá trị này liên tục theo $K$. Các phép dời hình giữ nguyên thể tích và biến $K + sB$ thành $gK + sB$. Một vật thể không có điểm trong nằm trong một siêu phẳng và có thể tích $0$.
:::

Đường kính không phải là một hàm định giá (@exr:vltn-diameter), còn số điểm nguyên trong $K$ là một hàm định giá không liên tục (@exr:vltn-lattice).

## Mở rộng Groemer

Gọi $\mathcal{U}^n$ là tập các hợp hữu hạn của các vật thể lồi, kể cả $\emptyset$. Với một tập hữu hạn $I$ các chỉ số, ta viết $K_I = \bigcap_{i \in I} K_i$. Ta dùng một tính chất của các dãy giảm.

::: lemma lem:vltn-decreasing (Các dãy giảm) {lean="none: Mathlib không có giới hạn Hausdorff của các vật thể lồi ở dạng này"}
Cho $C_1 \supseteq C_2 \supseteq \dots$ là các tập lồi compact và $C = \bigcap_k C_k$. Nếu $C \ne \emptyset$, thì $C_k \to C$ theo $d_H$. Nếu $C = \emptyset$, thì $C_k = \emptyset$ với mọi $k$ đủ lớn.
:::

::: proof
Nếu mọi $C_k$ khác rỗng, thì theo @thm:bolzano-weierstrass-rn, một dãy điểm $x_k \in C_k$ có một dãy con hội tụ. Giới hạn của dãy con này nằm trong mỗi tập đóng $C_j$, nên $C \ne \emptyset$. Bây giờ cho $C \ne \emptyset$. Vì $C \subseteq C_k$, ta cần chứng minh $\sup_{x \in C_k} d(x, C) \to 0$. Nếu điều này sai, thì có $\varepsilon > 0$ và các điểm $x_k \in C_k$, với vô hạn chỉ số $k$, sao cho $d(x_k, C) \ge \varepsilon$. Như ở trên, một điểm giới hạn $x$ của các điểm này nằm trong $C$, nhưng $d(x, C) \ge \varepsilon$, mâu thuẫn.
:::

Với một siêu phẳng $H$, gọi $H^+$ và $H^-$ là hai nửa không gian đóng của nó. Với mỗi vật thể lồi $K$, các tập $K \cap H^+$ và $K \cap H^-$ là lồi, có hợp là $K$ và giao là $K \cap H$. Vì vậy một hàm định giá thỏa mãn
$$ \mu(K) = \mu(K \cap H^+) + \mu(K \cap H^-) - \mu(K \cap H) . $$ {#eq:vltn-cut-rule}
Đẳng thức này cũng đúng khi $K$ không gặp $H$, vì khi đó một trong hai phần là $K$ và phần kia là tập rỗng.

::: lemma lem:vltn-indicator (Các hệ thức giữa các hàm chỉ thị) {lean="none: Mathlib không có hàm định giá trên các vật thể lồi"}
Cho $\mu$ là một hàm định giá liên tục trên $\mathcal{K}^n$. Nếu $K_1, \dots, K_m \in \mathcal{K}^n$ và các số thực $\alpha_i$ thỏa mãn $\sum_i \alpha_i \mathbf{1}_{K_i} = 0$, thì $\sum_i \alpha_i \mu(K_i) = 0$.
:::

::: proof
Ta quy nạp theo $n$. Với $n = 0$, mọi $K_i$ là điểm duy nhất của $\mathbb{R}^0$, nên $\sum \alpha_i = 0$. Cho $n \ge 1$. Một phép dời hình biến một siêu phẳng $H$ lên $\mathbb{R}^{n-1}$ và giữ nguyên $d_H$, nên bổ đề đúng cho các vật thể nằm trong $H$. Giả sử bổ đề sai trong $\mathbb{R}^n$, và lấy một họ phản ví dụ có $m$ nhỏ nhất. Nhân họ đó với một hằng số để $\sum_i \alpha_i \mu(K_i) = 1$. Một hệ thức $\sum \alpha_i \mathbf{1}_{K_i} = 0$ vẫn đúng khi ta nhân nó với hàm chỉ thị của một tập, và các tập rỗng không đóng góp gì vào cả hai vế.

Bước 1: gọi $G = H^-$ là một nửa không gian đóng chứa $K_1$ trong phần trong của nó. Ta chứng minh rằng họ $K_i \cap G$ có $m$ phần tử khác rỗng và $\sum_i \alpha_i \mu(K_i \cap G) = 1$. Theo @eq:vltn-cut-rule, số $1$ bằng tổng trên các tập $K_i \cap H^-$, cộng tổng trên các tập $K_i \cap H^+$, trừ tổng trên các tập $K_i \cap H$. Tổng cuối bằng $0$ theo trường hợp $n - 1$. Vì $K_1 \cap H^+ = \emptyset$, họ $K_i \cap H^+$ có nhiều nhất $m - 1$ phần tử khác rỗng, và theo cách chọn $m$, tổng của họ này bằng $0$. Vậy tổng trên các tập $K_i \cap G$ bằng $1$, và lại theo cách chọn $m$, không có tập nào trong $m$ tập này là rỗng. Họ mới là một phản ví dụ có $m$ phần tử, nên ta có thể lặp lại bước này.

Bước 2: lấy một dãy $w_1, w_2, \dots$ trù mật trong $S^{n-1}$, và gọi $Q_k$ là giao của các nửa không gian $\langle x, w_i \rangle \le h_{K_1}(w_i) + 1/k$ với $i \le k$. Dùng Bước 1 $k$ lần, ta được $\sum_i \alpha_i \mu(K_i \cap Q_k) = 1$ và mọi $K_i \cap Q_k$ khác rỗng. Các tập $Q_k$ giảm. Nếu $x \notin K_1$, thì $\langle x, u \rangle > h_{K_1}(u)$ với một vectơ đơn vị $u$ nào đó (@thm:cbod-support), và vì $h_{K_1}$ liên tục, bất đẳng thức này cũng đúng với một $w_i$ nào đó; vậy $\bigcap_k Q_k = K_1$. Theo @lem:vltn-decreasing, không có tập $K_i \cap K_1$ nào rỗng và $K_i \cap Q_k \to K_i \cap K_1$. Theo tính liên tục, $\sum_i \alpha_i \mu(K_i \cap K_1) = 1$.

Bước 3: họ $K_i \cap K_1$ lại là một phản ví dụ có $m$ phần tử khác rỗng. Áp dụng Bước 2 cho họ này với $K_2$ thay cho $K_1$, rồi với $K_3$, và cứ thế tiếp tục. Cuối cùng, $K = K_1 \cap \dots \cap K_m$ khác rỗng và $\big( \sum_i \alpha_i \big) \mu(K) = 1$. Nhưng tại một điểm $x \in K$, hệ thức cho $\sum_i \alpha_i \mathbf{1}_{K_i}(x) = \sum_i \alpha_i = 0$. Mâu thuẫn này chứng minh bổ đề.
:::

Bổ đề này cho ta **định lý mở rộng Groemer**.

::: theorem thm:vltn-groemer (Định lý mở rộng Groemer) {lean="none: Mathlib không có hàm định giá trên các vật thể lồi"}
Cho $\mu$ là một hàm định giá liên tục trên $\mathcal{K}^n$. Khi đó $\mu$ có đúng một mở rộng lên $\mathcal{U}^n$ thỏa mãn @eq:vltn-valuation với mọi $K, L \in \mathcal{U}^n$. Với $K_1, \dots, K_m \in \mathcal{K}^n$, mở rộng này được cho bởi công thức bao hàm và loại trừ
$$ \mu(K_1 \cup \dots \cup K_m) = \sum_{\emptyset \ne I \subseteq \{1, \dots, m\}} (-1)^{|I| - 1} \mu(K_I) . $$ {#eq:vltn-inclusion-exclusion}
:::

::: proof
Gọi $S$ là không gian vectơ các hàm sinh bởi các hàm chỉ thị $\mathbf{1}_K$, $K \in \mathcal{K}^n$. Theo @lem:vltn-indicator, ánh xạ $\varphi(\sum \alpha_i \mathbf{1}_{K_i}) = \sum \alpha_i \mu(K_i)$ được định nghĩa tốt và tuyến tính trên $S$. Khai triển $1 - \prod_i (1 - \mathbf{1}_{K_i})$, ta được
$$ \mathbf{1}_{K_1 \cup \dots \cup K_m} = \sum_{\emptyset \ne I} (-1)^{|I| - 1} \mathbf{1}_{K_I} , $$
trong đó các tập $K_I$ rỗng cho $0$. Vì vậy $\mathbf{1}_A \in S$ với $A \in \mathcal{U}^n$, và $\mu(A) = \varphi(\mathbf{1}_A)$ là công thức @eq:vltn-inclusion-exclusion. Vì $\mathbf{1}_{A \cup B} + \mathbf{1}_{A \cap B} = \mathbf{1}_A + \mathbf{1}_B$, mở rộng này là một hàm định giá trên $\mathcal{U}^n$.

Mỗi mở rộng thỏa mãn @eq:vltn-valuation đều thỏa mãn @eq:vltn-inclusion-exclusion, bằng quy nạp theo $m$: đặt $A = K_1 \cup \dots \cup K_{m-1}$, dùng $\mu(A \cup K_m) = \mu(A) + \mu(K_m) - \mu(A \cap K_m)$, và khai triển $A \cap K_m = \bigcup_{i < m} (K_i \cap K_m)$ theo trường hợp $m - 1$. Vậy mở rộng là duy nhất.
:::

Chứng minh chỉ dùng tính liên tục của $\mu$ dọc theo các dãy giảm. Groemer chứng minh rằng một hàm liên tục trên $\mathcal{K}^n$ với $\mu(\emptyset) = 0$ có một mở rộng cộng tính lên $\mathcal{U}^n$ khi và chỉ khi nó thỏa mãn @eq:vltn-cut-rule [@groemer1978, Theorem 3]. Ông cũng ghi chú rằng định lý không còn đúng nếu bỏ giả thiết liên tục.

::: proposition prop:vltn-simple-additive (Các hàm định giá đơn cộng lại trên các cách cắt) {lean="none: Mathlib không có hàm định giá trên các vật thể lồi"}
Cho $\mu$ là một hàm định giá đơn liên tục trên $\mathcal{K}^n$, và cho $K = K_1 \cup \dots \cup K_m$ là các vật thể lồi sao cho không có hai tập $K_i$ nào có chung một điểm trong. Khi đó $\mu(K) = \mu(K_1) + \dots + \mu(K_m)$.
:::

::: proof
Trong @eq:vltn-inclusion-exclusion, mỗi tập $K_I$ với $|I| \ge 2$ là tập rỗng hoặc là một vật thể lồi không có điểm trong, nên $\mu(K_I) = 0$.
:::

::: lemma lem:vltn-triangulation (Có thể cắt các đa diện lồi thành các đơn hình) {lean="none: Mathlib không có phép tam giác phân của đa diện lồi"}
Mỗi đa diện lồi $P$ trong $\mathbb{R}^n$ có điểm trong có một cách cắt thành các đơn hình, tức là các bao lồi của $n + 1$ điểm độc lập afin.
:::

::: proof
Ta quy nạp theo $n$; với $n = 1$, $P$ là một đoạn thẳng. Cho $n \ge 2$ và $z \in \operatorname{int} P$. Theo giả thiết quy nạp, mỗi mặt tối đa $F$ có một cách cắt thành các đơn hình $n - 1$ chiều trong bao afin của nó. Với một đơn hình $S \subseteq F$ như vậy, tập $\operatorname{conv}(\{z\} \cup S)$ là một đơn hình, vì $z$ không nằm trong siêu phẳng của $F$. Các đơn hình này phủ $P$: với $x \in P$, $x \ne z$, tia từ $z$ qua $x$ rời $P$ tại một điểm $y \in \partial P$, và theo @thm:pltp-facets, $y$ nằm trên một mặt tối đa, nên nằm trong một $S$ nào đó, và $x \in [z, y]$. Một điểm trong của $\operatorname{conv}(\{z\} \cup S)$ có dạng $z + \lambda (s - z)$ với $0 < \lambda < 1$ và $s$ thuộc phần trong tương đối của $S$, mà phần này nằm trong phần trong tương đối của $F$. Mọi điểm của tia nằm trước $y$ là điểm trong của $P$, nên $s = y$ là điểm biên duy nhất của $P$ trên tia. Nếu điểm đó cũng nằm bên trong nón trên $S' \subseteq F'$, thì $s$ thuộc phần trong tương đối của $S'$. Với $F' = F$, điều này mâu thuẫn với cách cắt của $F$. Với $F' \ne F$, theo @prop:pltp-faces, mặt $F \cap F'$ của $F$ không gặp phần trong tương đối của $F$, mâu thuẫn.
:::

## Đặc trưng Euler

::: corollary cor:vltn-euler (Đặc trưng Euler) {lean="none: Mathlib không có đặc trưng Euler của các hợp của tập lồi"}
Có đúng một hàm định giá $\chi$ trên $\mathcal{U}^n$ thỏa mãn $\chi(K) = 1$ với mỗi vật thể lồi $K$ và $\chi(\emptyset) = 0$. Với các vật thể lồi $K_1, \dots, K_m$,
$$ \chi(K_1 \cup \dots \cup K_m) = \sum_{\emptyset \ne I, \ K_I \ne \emptyset} (-1)^{|I| - 1} . $$ {#eq:vltn-nerve}
:::

::: proof
Áp dụng @thm:vltn-groemer cho hàm định giá hằng $1$.
:::

Số $\chi(A)$ là đặc trưng Euler của $A$. Theo @eq:vltn-nerve, số này không phụ thuộc vào không gian bao quanh $A$: một hợp các vật thể lồi nằm trong một siêu phẳng có cùng $\chi$ trong siêu phẳng đó và trong $\mathbb{R}^n$. Ba hình tròn gặp nhau từng đôi một nhưng không có điểm chung cho cả ba thì bao quanh một lỗ, và $\chi = 3 - 3 + 0 = 0$, như trong @fig:vltn-euler.

::: figure fig:vltn-euler {fig=g26-vltn-euler width=0.85}
(a) Ba hình tròn $D_1, D_2, D_3$ gặp nhau từng đôi một, và không có điểm nào nằm trong cả ba: $\chi = 3 - 3 = 0$. (b) Phép quét của @prop:vltn-sweep cho hợp của $K_1$ và $K_2$. Hình cho thấy số mảnh của thiết diện bởi đường thẳng $x_2 = t$, và các bước nhảy của số này khi đi từ $t$ đến các giá trị lớn hơn $t$ một chút.
:::

::: proposition prop:vltn-sweep (Công thức quét) {lean="none: Mathlib không có đặc trưng Euler của các hợp của tập lồi"}
Cho $A \in \mathcal{U}^n$, $n \ge 1$, đặt $E_t = \{x : x_n = t\}$ và $f(t) = \chi(A \cap E_t)$. Khi đó $f(t+) = \lim_{s \downarrow t} f(s)$ tồn tại, nó khác $f(t)$ chỉ với hữu hạn giá trị $t$, và
$$ \chi(A) = \sum_{t \in \mathbb{R}} \big( f(t) - f(t+) \big) . $$ {#eq:vltn-sweep}
:::

::: proof
Viết $A = K_1 \cup \dots \cup K_m$. Các thiết diện $K_i \cap E_t$ là các vật thể lồi hoặc tập rỗng, và hợp của chúng là $A \cap E_t$. Theo @eq:vltn-nerve, $f(t) = \sum_I (-1)^{|I| - 1} g_I(t)$, trong đó $g_I(t) = 1$ nếu $K_I \cap E_t \ne \emptyset$ và $g_I(t) = 0$ trong trường hợp còn lại. Với một tập $K_I$ khác rỗng, các giá trị của $x_n$ trên $K_I$ lập thành một đoạn $[a, b]$, và $g_I$ là hàm chỉ thị của đoạn này. Khi đó $g_I(t) - g_I(t+)$ bằng $1$ với $t = b$ và bằng $0$ với mọi $t$ khác. Vậy $f$ là một tổng hữu hạn của các hàm chỉ thị như vậy, và lấy tổng theo $I$ ta được @eq:vltn-sweep.
:::

Với một đa diện lồi $P$ có số chiều $n \ge 1$, biên $\partial P$ là hợp của các mặt tối đa, nên $\partial P \in \mathcal{U}^n$, và $\chi(\partial P) = 1 - (-1)^n$. Với $n = 1$, $\partial P$ gồm hai điểm. Với $n \ge 2$, chọn hệ tọa độ sao cho $x_n$ nhận các giá trị $[a, b]$ trên $P$. Với $a < t < b$, siêu phẳng $E_t$ gặp phần trong của $P$, nên $\partial P \cap E_t$ là biên của $P \cap E_t$ trong $E_t$, và theo giả thiết quy nạp, $f(t) = 1 - (-1)^{n-1}$. Tại $t = a$ và $t = b$, thiết diện là một mặt, với $f = 1$. Vậy @eq:vltn-sweep cho $\chi(\partial P) = (1 - (1 - (-1)^{n-1})) + 1 = 1 - (-1)^n$.

::: check chk:vltn-valuations

1. Dùng @eq:vltn-nerve để tìm $\chi$ của hợp của bốn cạnh của một hình vuông.
2. Đặt $\mu(K) = \operatorname{vol}(K)^2$. Hàm $\mu$ có phải là một hàm định giá không? Hãy thử với hai hình vuông đơn vị có chung một cạnh.
3. Trong chứng minh của @lem:vltn-indicator, vì sao không có tập $K_i \cap Q_k$ nào có thể trở thành rỗng?
:::
