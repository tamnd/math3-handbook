---
title: Các tiên đề đếm được
source: content/G1-topology/06-countability-separation/01-sax-countability.md
source_hash: "95feb8e9"
translator: agent
reviewed_by: ""
---

Trong một không gian mêtric, các hình cầu $B(x, 1/n)$ quanh một điểm $x$ tạo thành một họ đếm được các lân cận, và mỗi lân cận của $x$ chứa một hình cầu trong số đó. Nhiều chứng minh về không gian mêtric dùng họ này, như N3 đã làm với dãy và tính liên tục. Một không gian tôpô có thể không có một họ như vậy, và Chương 2 đã cho thấy khi đó các dãy không còn kiểm tra được tính liên tục (@ex:tmap-cocountable).

::: definition def:sax-first-countable (Không gian thỏa tiên đề đếm được thứ nhất)
Một họ $\mathcal{B}_x$ các lân cận của một điểm $x$ là một cơ sở lân cận tại $x$ khi mỗi lân cận của $x$ chứa một tập của $\mathcal{B}_x$. Một không gian $X$ là một **không gian thỏa tiên đề đếm được thứ nhất** khi mỗi điểm của $X$ có một cơ sở lân cận đếm được.
:::

::: lean def:sax-first-countable
:::

::: definition def:sax-second-countable (Không gian thỏa tiên đề đếm được thứ hai)
Một không gian là một **không gian thỏa tiên đề đếm được thứ hai** khi tôpô của nó có một cơ sở đếm được (@def:tsp-basis).
:::

::: lean def:sax-second-countable
:::

Một không gian mêtric thỏa tiên đề đếm được thứ nhất, với các hình cầu $B(x, 1/n)$. Không gian $\mathbb{R}^n$ thỏa tiên đề đếm được thứ hai: các hình cầu có tâm hữu tỉ và bán kính hữu tỉ tạo thành một cơ sở đếm được. Một không gian con của một không gian thỏa tiên đề đếm được thứ hai cũng thỏa tiên đề đếm được thứ hai, vì các vết $B \cap A$ của một cơ sở đếm được tạo thành một cơ sở của không gian con $A$ (@def:spq-subspace).

N3 gọi một không gian mêtric là khả li khi nó có một tập con đếm được trù mật (@def:mtop-separable). Cùng những chữ đó có nghĩa trong mọi không gian tôpô: một tập $D \subseteq X$ là trù mật khi $\overline{D} = X$, và $X$ là một [[separable-space]] khi nó có một tập con đếm được trù mật. Tính chất đếm được cuối cùng làm yếu tính compact.

::: definition def:sax-lindelof (Không gian Lindelöf)
Một không gian $X$ là một **không gian Lindelöf** khi mỗi phủ mở của $X$ có một phủ con đếm được.
:::

::: lean def:sax-lindelof
:::

Một không gian compact là một không gian Lindelöf, và một không gian đếm được cũng vậy. Một tập không đếm được với tôpô rời rạc thì không: phủ bởi các tập $\{ x \}$ không có phủ con đếm được nào.

Tiên đề thứ nhất trả lại cho ta việc dùng các dãy. Ta viết $\overline{A}$ cho bao đóng của $A$ (@def:tsp-closure).

::: theorem thm:sax-sequence-lemma (Dãy trong không gian thỏa tiên đề đếm được thứ nhất)
Cho $X$ là một không gian thỏa tiên đề đếm được thứ nhất.

1. Cho $A \subseteq X$. Một điểm $x$ nằm trong $\overline{A}$ đúng khi có một dãy các điểm của $A$ hội tụ tới $x$.
2. Một ánh xạ $f \colon X \to Y$ liên tục đúng khi $x_n \to x$ kéo theo $f(x_n) \to f(x)$ với mỗi dãy hội tụ của $X$.
:::

::: proof
1. Nếu $a_n \to x$ với $a_n \in A$ thì mỗi lân cận của $x$ chứa một $a_n$ nào đó, nên $x \in \overline{A}$. Nửa này đúng trong mọi không gian. Ngược lại, cho $x \in \overline{A}$, và cho $B_1, B_2, \dots$ là một cơ sở lân cận tại $x$. Đặt $V_n = B_1 \cap \dots \cap B_n$. Các tập $V_n$ là lân cận của $x$, chúng nhỏ dần khi $n$ tăng, và mỗi lân cận của $x$ chứa một $V_N$ nào đó. Mỗi $V_n$ giao với $A$, nên ta có thể chọn $a_n \in V_n \cap A$. Một lân cận của $x$ chứa một $V_N$ nào đó, nên nó chứa $a_n$ với mọi $n \ge N$. Vậy $a_n \to x$.
2. Một ánh xạ liên tục giữ nguyên giới hạn theo @prop:tmap-sequential. Ngược lại, giả sử $f$ giữ nguyên giới hạn, và cho $F \subseteq Y$ là đóng. Cho $x \in \overline{f^{-1}(F)}$. Theo phần 1, có các $x_n \in f^{-1}(F)$ với $x_n \to x$. Khi đó $f(x_n) \to f(x)$, và $f(x) \in \overline{F} = F$ theo nửa đầu của phần 1. Vậy $x \in f^{-1}(F)$, và $f^{-1}(F)$ đóng. Theo @thm:tmap-equivalent-forms, $f$ liên tục.
:::

::: lean thm:sax-sequence-lemma
:::

Đường thẳng đối đếm được của @ex:tmap-cocountable không thỏa tiên đề đếm được thứ nhất, vì phần 2 không đúng với nó. Phần 1 cũng không đúng: $0$ nằm trong bao đóng của $\mathbb{R} \setminus \{ 0 \}$, và theo @prop:tsp-cocountable-sequences, không dãy điểm khác không nào hội tụ tới $0$.

::: theorem thm:sax-second-countable (Không gian thỏa tiên đề đếm được thứ hai)
1. Một không gian thỏa tiên đề đếm được thứ hai thì thỏa tiên đề đếm được thứ nhất, khả li và Lindelöf.
2. Với một không gian mêtric $X$, ba tính chất sau tương đương: $X$ thỏa tiên đề đếm được thứ hai, $X$ khả li, $X$ là một không gian Lindelöf.
:::

::: proof
Phần 1 là @exr:sax-second-countable-proof. Với phần 2, một không gian mêtric khả li thỏa tiên đề đếm được thứ hai theo @exr:mtop-countable-base, và phần 1 cho các phép kéo theo còn lại. Còn phải chứng minh rằng một không gian mêtric Lindelöf là khả li. Với mỗi $n \ge 1$, các hình cầu $B(x, 1/n)$ với $x \in X$ phủ $X$, nên đếm được hình cầu trong số đó phủ $X$. Cho $D_n$ là tập các tâm của chúng, và cho $D$ là hợp của mọi tập $D_n$. Khi đó $D$ đếm được. Cho $y \in X$ và $\varepsilon > 0$, và lấy $n$ với $1/n < \varepsilon$. Có một hình cầu $B(c, 1/n)$ với $c \in D_n$ chứa $y$, nên $d(c, y) < \varepsilon$. Vậy $D$ trù mật.
:::

::: lean thm:sax-second-countable
:::

Đường thẳng Sorgenfrey $\mathbb{R}_{\ell}$ của @ex:tsp-sorgenfrey có các khoảng $[a, b)$ làm một cơ sở. Nó cho thấy phần 2 không đúng khi không có mêtric.

::: proposition prop:sax-sorgenfrey (Đường thẳng Sorgenfrey)
Đường thẳng Sorgenfrey thỏa tiên đề đếm được thứ nhất, khả li và Lindelöf. Nó không thỏa tiên đề đếm được thứ hai.
:::

::: proof
Các khoảng $[x, x + 1/n)$ tạo thành một cơ sở lân cận đếm được tại $x$. Mỗi khoảng $[a, b)$ với $a < b$ chứa một số hữu tỉ, nên $\mathbb{Q}$ trù mật.

Cho $\mathcal{B}$ là một cơ sở. Với mỗi $x$, tập $[x, x + 1)$ mở và chứa $x$, nên có một $B_x \in \mathcal{B}$ với $x \in B_x \subseteq [x, x + 1)$. Khi đó $x$ là phần tử nhỏ nhất của $B_x$, nên các điểm $x$ khác nhau cho các tập $B_x$ khác nhau. Vậy $\mathcal{B}$ không đếm được.

Cho $\mathcal{U}$ là một phủ mở. Với mỗi $x$, chọn $U_x \in \mathcal{U}$ và $b_x > x$ với $[x, b_x) \subseteq U_x$. Cho $W$ là hợp của các khoảng mở $(x, b_x)$. Nó là một không gian con của $\mathbb{R}$ với tôpô thông thường, nên nó thỏa tiên đề đếm được thứ hai, và theo phần 1 của @thm:sax-second-countable, đếm được khoảng $(x_k, b_{x_k})$ phủ $W$. Cho $C = \mathbb{R} \setminus W$. Với $x < x'$ trong $C$ ta có $b_x \le x'$, vì $x' \notin (x, b_x)$. Vậy các khoảng $(x, b_x)$ với $x \in C$ đôi một không giao nhau. Mỗi khoảng chứa một số hữu tỉ, nên $C$ đếm được. Các tập $U_{x_k}$ phủ $W$, và các tập $U_x$ với $x \in C$ phủ $C$. Gộp lại, chúng tạo thành một phủ con đếm được.
:::

Vậy đường thẳng Sorgenfrey không khả mêtric: theo phần 2 của @thm:sax-second-countable, một không gian mêtric khả li thì thỏa tiên đề đếm được thứ hai.

::: check chk:sax-countability
1. Chứng minh rằng một không gian con của một không gian thỏa tiên đề đếm được thứ nhất cũng thỏa tiên đề đếm được thứ nhất.
2. Những không gian nào sau đây là không gian Lindelöf: $\mathbb{R}$, đường thẳng Sorgenfrey, một tập không đếm được với tôpô rời rạc?
3. Trong đường thẳng Sorgenfrey, dãy $1/n$ có hội tụ tới $0$ không? Còn dãy $-1/n$ thì sao?
:::
