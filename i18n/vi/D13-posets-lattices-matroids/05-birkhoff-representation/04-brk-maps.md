---
title: "Ánh xạ giữa các tập sắp thứ tự và đồng cấu giữa các dàn"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/04-brk-maps.md
source_hash: "606c75e1"
translator: agent
reviewed_by: ""
---

Định lý Birkhoff ghép các tập sắp thứ tự với các dàn phân phối. Mục này ghép các ánh xạ giữa chúng. Một ánh xạ $f : P \to Q$ giữa hai tập sắp thứ tự là *bảo toàn thứ tự* khi từ $x \le y$ suy ra $f(x) \le f(y)$. Nó là một *phép nhúng thứ tự* nếu $x \le y$ tương đương với $f(x) \le f(y)$, như ở Chương 3. Một phép nhúng thứ tự là đơn ánh, vì từ $f(x) = f(y)$ ta được $x \le y$ và $y \le x$. Một đồng cấu dàn $h : L \to M$ là *bảo toàn cận* khi nó còn bảo toàn phần tử nhỏ nhất và phần tử lớn nhất: $h(\hat{0}) = \hat{0}$ và $h(\hat{1}) = \hat{1}$.

Với một ánh xạ bảo toàn thứ tự $f : P \to Q$ và một tập dưới $D$ của $Q$, đặt
$$ f^*(D) = f^{-1}(D) = \{ p \in P : f(p) \in D \} . $$
Theo Phần 1 của định lý tiếp theo, $f^*(D)$ là một tập dưới của $P$. Vậy $f^*$ đi từ $J(Q)$ tới $J(P)$, theo chiều ngược lại. @fig:brk-maps cho một ví dụ.

::: figure fig:brk-maps {fig=d13-brk-maps width=0.95}
Bên trái: một ánh xạ bảo toàn thứ tự $f$ từ phản xích $\{1, 2, 3, 4\}$ lên tập sắp thứ tự $2 + 1$, với $a < b$ và $c$ đứng riêng. Bên phải: dàn $J(2 + 1)$ có cùng hình dạng như ở @fig:brk-down-sets. Mỗi tập dưới $D$ mang tập $f^*(D)$ gồm các phần tử mà $f$ gửi vào $D$.
:::

::: theorem thm:brk-maps (Ánh xạ và đồng cấu) {lean="none: planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cho $P$ và $Q$ là các tập sắp thứ tự hữu hạn.

1. Với mỗi ánh xạ bảo toàn thứ tự $f : P \to Q$, ánh xạ $f^*$ là một đồng cấu bảo toàn cận từ $J(Q)$ tới $J(P)$. Mỗi đồng cấu bảo toàn cận từ $J(Q)$ tới $J(P)$ là $f^*$ với đúng một ánh xạ bảo toàn thứ tự $f : P \to Q$.
2. Nếu $f : P \to Q$ và $g : Q \to R$ bảo toàn thứ tự, thì $(g \circ f)^* = f^* \circ g^*$. Ánh xạ đồng nhất của $P$ cho ánh xạ đồng nhất của $J(P)$.
3. Ánh xạ $f$ là toàn ánh khi và chỉ khi $f^*$ là đơn ánh.
4. Ánh xạ $f$ là một phép nhúng thứ tự khi và chỉ khi $f^*$ là toàn ánh.
:::

::: proof
Phần 1, khẳng định thứ nhất. Cho $D \in J(Q)$, cho $p' \le p$ và cho $p \in f^{-1}(D)$. Khi đó $f(p') \le f(p) \in D$, nên $f(p') \in D$, và $p' \in f^{-1}(D)$. Vậy $f^*(D)$ là một tập dưới. Nghịch ảnh bảo toàn hợp và giao, $f^{-1}(\varnothing) = \varnothing$ và $f^{-1}(Q) = P$. Vậy $f^*$ là một đồng cấu bảo toàn cận.

Phần 1, tính duy nhất. Cho $f$ và $g$ bảo toàn thứ tự với $f^* = g^*$, và cho $p \in P$. Tập dưới $\mathord{\downarrow} f(p)$ chứa $f(p)$, nên $p \in f^*(\mathord{\downarrow} f(p)) = g^*(\mathord{\downarrow} f(p))$, và $g(p) \le f(p)$. Tương tự, $f(p) \le g(p)$. Vậy $f = g$.

Phần 1, sự tồn tại. Cho $h : J(Q) \to J(P)$ là một đồng cấu bảo toàn cận, và cố định $p \in P$. Gọi $S_p$ là tập các tập dưới $D$ của $Q$ sao cho $p \in h(D)$. Nó chứa $Q$, vì $h(Q) = P$. Gọi $D_p$ là giao của mọi tập trong $S_p$. Một đồng cấu bảo toàn giao của hữu hạn phần tử, nên $h(D_p)$ là giao của các tập $h(D)$ với $D \in S_p$, và nó chứa $p$. Vậy $D_p \in S_p$, và $D_p$ là tập nhỏ nhất trong $S_p$.

Bây giờ $D_p$ bất khả quy đối với hội trong $J(Q)$. Nó không phải là $\varnothing$, vì $h(\varnothing) = \varnothing$ không chứa $p$. Giả sử $D_p = D \cup E$ với các tập dưới $D$ và $E$. Khi đó $p \in h(D_p) = h(D) \cup h(E)$, chẳng hạn $p \in h(D)$. Vậy $D \in S_p$, và $D_p \subseteq D \subseteq D_p$. Theo @prop:brk-principal, $D_p = \mathord{\downarrow} q$ với đúng một $q \in Q$. Đặt $f(p) = q$.

Với mỗi tập dưới $D$ của $Q$, ta được
$$ p \in h(D) \iff D_p \subseteq D \iff \mathord{\downarrow} f(p) \subseteq D \iff f(p) \in D . $$
Trong phép tương đương thứ nhất, từ $p \in h(D)$ ta được $D \in S_p$, và do đó $D_p \subseteq D$. Ngược lại, $h$ bảo toàn thứ tự (@sec:dml-operations), nên từ $D_p \subseteq D$ ta được $p \in h(D_p) \subseteq h(D)$. Vậy $h(D) = f^{-1}(D)$. Ánh xạ $f$ bảo toàn thứ tự. Thật vậy, cho $p' \le p$. Tập $h(\mathord{\downarrow} f(p))$ là một tập dưới của $P$ chứa $p$, nên nó chứa $p'$. Do đó $f(p') \in \mathord{\downarrow} f(p)$. Vậy $h = f^*$.

Phần 2. Một điểm $p$ thuộc $(g \circ f)^{-1}(D)$ khi và chỉ khi $g(f(p)) \in D$, tức là khi và chỉ khi $p \in f^{-1}(g^{-1}(D))$. Nghịch ảnh qua ánh xạ đồng nhất là chính tập đó.

Phần 3. Cho $f$ là toàn ánh, và cho $f^{-1}(D) = f^{-1}(E)$. Vì $f$ là toàn ánh, nên $f(f^{-1}(D)) = D$. Vậy $D = f(f^{-1}(D)) = f(f^{-1}(E)) = E$. Ngược lại, cho $q \in Q$ là một điểm không thuộc ảnh của $f$. Các tập $\mathord{\downarrow} q$ và $\mathord{\downarrow} q \setminus \{q\}$ là hai tập dưới khác nhau của $Q$. Chúng chỉ khác nhau ở $q$, và không có điểm nào của $P$ đi tới $q$, nên chúng có cùng nghịch ảnh. Vậy $f^*$ không phải là đơn ánh.

Phần 4. Cho $f$ là một phép nhúng thứ tự, và cho $A$ là một tập dưới của $P$. Gọi $D$ là tập các $q \in Q$ sao cho $q \le f(a)$ với một $a \in A$ nào đó. Nó là một tập dưới, và $A \subseteq f^{-1}(D)$. Cho $f(p) \in D$, tức là $f(p) \le f(a)$ với một $a \in A$ nào đó. Khi đó $p \le a$, vì $f$ là một phép nhúng thứ tự, và $p \in A$. Vậy $f^*(D) = A$. Ngược lại, cho $f^*$ là toàn ánh, và cho $f(x) \le f(y)$. Tập dưới $\mathord{\downarrow} y$ là $f^{-1}(D)$ với một tập dưới $D$ nào đó của $Q$. Từ $y \in \mathord{\downarrow} y$ ta được $f(y) \in D$, nên $f(x) \in D$. Do đó $x \in \mathord{\downarrow} y$, tức là $x \le y$. Vậy $f$ là một phép nhúng thứ tự.
:::

Định lý bao gồm cả các tập sắp thứ tự rỗng. Nếu $P = \varnothing$, thì có đúng một ánh xạ $P \to Q$, là ánh xạ rỗng. Dàn $J(\varnothing) = \{\varnothing\}$ có một phần tử, và có đúng một đồng cấu vào nó. Đồng cấu đó bảo toàn cận, vì $\hat{0} = \hat{1}$ trong $\{\varnothing\}$. Nếu $Q = \varnothing$ và $P \ne \varnothing$, thì không có ánh xạ nào $P \to Q$. Cũng không có đồng cấu bảo toàn cận nào $h : \{\varnothing\} \to J(P)$, vì khi đó $h(\varnothing)$ phải vừa là $\varnothing$ vừa là $P$.

Chứng minh của Phần 1 dùng cả hai điều kiện trong từ “bảo toàn cận”. Cho $P$ khác rỗng. Ánh xạ hằng $h(D) = \varnothing$ bảo toàn hợp và giao, nhưng không bảo toàn $\hat{1}$, và mọi tập $S_p$ đều rỗng. Ánh xạ hằng $h(D) = P$ bảo toàn hợp và giao, nhưng không bảo toàn $\hat{0}$, và mọi $D_p$ đều là $\varnothing$. Không ánh xạ nào trong hai ánh xạ đó là $f^*$ với một ánh xạ $f$.

::: pitfall pit:brk-injective (Đơn ánh không có nghĩa là phép nhúng)
Một ánh xạ bảo toàn thứ tự là đơn ánh không nhất thiết là một phép nhúng thứ tự. Cho $P$ là phản xích trên $x$ và $y$, và cho $Q$ là xích $x < y$. Ánh xạ đồng nhất $f : P \to Q$ là một song ánh, và nó bảo toàn thứ tự, vì $P$ không có quan hệ nào cần bảo toàn. Nó không phải là một phép nhúng thứ tự, vì $f(x) \le f(y)$ nhưng $x \not\le y$. Theo định lý, $f^*$ là đơn ánh và không phải là toàn ánh. Thật vậy, $f^*$ gửi ba tập dưới $\varnothing$, $\{x\}$, $\{x, y\}$ của $Q$ tới chính chúng, và tập dưới $\{y\}$ của $P$ bị bỏ sót.
:::

## Các dàn con đến từ các toàn ánh

Ảnh của một đồng cấu là một dàn con (@sec:dml-operations). Vậy mỗi ánh xạ bảo toàn thứ tự $f$ từ $P$ lên một tập sắp thứ tự $Q$ cho một dàn con $f^*(J(Q))$ của $J(P)$. Dàn con này chứa $\varnothing$ và $P$, và theo Phần 3, nó là một bản sao của $J(Q)$. Mỗi dàn con như vậy đều xuất hiện theo cách này. Cho $K$ là một dàn con của $J(P)$ chứa $\varnothing$ và $P$. Nó là dàn phân phối, vì $J(P)$ là dàn phân phối (@exr:dml-sublattice). Theo @thm:brk-birkhoff, có một tập sắp thứ tự hữu hạn $Q$ và một phép đẳng cấu $\psi : J(Q) \to K$. Khi đó $\psi$, tiếp theo là ánh xạ bao hàm từ $K$ vào $J(P)$, là một đồng cấu bảo toàn cận và đơn ánh từ $J(Q)$ tới $J(P)$. Theo Phần 1, nó là $f^*$ với một ánh xạ bảo toàn thứ tự $f : P \to Q$ nào đó, và theo Phần 3, ánh xạ $f$ là toàn ánh.

Vậy các dàn con của $J(P)$ chứa $\varnothing$ và $P$ chính là các ảnh $f^*(J(Q))$, với $f$ chạy qua các ánh xạ bảo toàn thứ tự từ $P$ lên các tập sắp thứ tự hữu hạn $Q$. Với một phản xích $P$ có $n$ phần tử, $J(P) = B_n$, và mọi ánh xạ từ $P$ đều bảo toàn thứ tự.

::: example ex:brk-sublattice (Một dàn con của $B_4$ từ một toàn ánh)
Lấy ánh xạ $f$ ở @fig:brk-maps: $f(1) = a$, $f(2) = b$ và $f(3) = f(4) = c$. Sáu tập dưới của $2 + 1$ cho sáu tập
$$ \varnothing, \ \{1\}, \ \{3, 4\}, \ \{1, 2\}, \ \{1, 3, 4\}, \ \{1, 2, 3, 4\} . $$
Chúng lập thành một dàn con của $B_4$: chẳng hạn, $\{1, 2\} \cap \{3, 4\} = \varnothing$ và $\{1, 2\} \cup \{1, 3, 4\} = \{1, 2, 3, 4\}$. Ánh xạ $f$ là toàn ánh, nên $f^*$ là đơn ánh, và dàn con là một bản sao của $J(2 + 1)$. Ánh xạ $f$ không phải là một phép nhúng thứ tự, vì $f(1) < f(2)$, nhưng $1$ và $2$ không so sánh được. Vậy $f^*$ không phải là toàn ánh lên $B_4$, và chẳng hạn tập $\{2\}$ bị bỏ sót. Dàn con cho thấy $f$ làm gì: $2$ không bao giờ xuất hiện mà không có $1$, và $3$ và $4$ luôn đi cùng nhau. Các phép thử của `examples/D13/downsets` tính sáu tập này.
:::

Các phép thử cũng kiểm tra @thm:brk-maps cho mọi cặp tập sắp thứ tự có nhiều nhất $3$ phần tử. Với mỗi cặp, chúng so sánh số ánh xạ bảo toàn thứ tự $P \to Q$ với số đồng cấu bảo toàn cận $J(Q) \to J(P)$, và kiểm tra Phần 3 và Phần 4 cho mỗi ánh xạ.

::: check chk:brk-maps

1. Cho $P$ là một tập sắp thứ tự có một phần tử. Mô tả các đồng cấu bảo toàn cận từ $J(Q)$ tới $J(P)$, và cho chúng tương ứng với các điểm của $Q$.
2. Cho $f$ là ánh xạ từ xích $1 < 2 < 3$ lên xích $1 < 2$ với $f(1) = f(2) = 1$ và $f(3) = 2$. Tính $f^*$ trên ba tập dưới của xích $1 < 2$.
3. Trong @ex:brk-sublattice, ánh xạ $f$ nào cho dàn con $\{\varnothing, \{1, 2\}, \{1, 2, 3, 4\}\}$ của $B_4$?
:::
