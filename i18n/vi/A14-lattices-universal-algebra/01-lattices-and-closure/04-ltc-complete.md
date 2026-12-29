---
title: "Dàn đầy đủ"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/04-ltc-complete.md
source_hash: "03b7dced"
translator: agent
reviewed_by: ""
---

Trong một dàn, mỗi tập con hữu hạn khác rỗng có một hội: $a_1 \vee a_2 \vee \dots \vee a_n$, theo luật kết hợp. Một tập con vô hạn không nhất thiết có hội. Bản thân $\mathbb{Z}$ không có cận trên nhỏ nhất, và các số hữu tỉ trong $[0, 1]$ không có cận trên nhỏ nhất của các số hữu tỉ nhỏ hơn $1/\sqrt{2}$. Các họ ở @sec:ltc-opening có nhiều hơn thế: mỗi tập thành viên có một thành viên nhỏ nhất ở trên tất cả các thành viên đó. Mục này đặt tên cho tính chất này.

## Hội và giao của mọi tập con

Với một tập con $S$ của một tập sắp thứ tự bộ phận, ta viết $\bigvee S$ cho cận trên nhỏ nhất của nó và $\bigwedge S$ cho cận dưới lớn nhất của nó, khi chúng tồn tại. F1 và N1 viết $\sup S$ và $\inf S$. Trong một dàn, $\bigvee \{a, b\} = a \vee b$.

::: definition def:ltc-complete (Dàn đầy đủ) {lean="none: Mathlib has the class CompleteLattice at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Một **dàn đầy đủ** là một tập sắp thứ tự bộ phận $L$ trong đó mỗi tập con $S \subseteq L$ có một cận trên nhỏ nhất $\bigvee S$ và một cận dưới lớn nhất $\bigwedge S$.
:::

Tập rỗng cũng là một tập con. Mỗi phần tử của $L$ là một cận trên của $\varnothing$, nên $\bigvee \varnothing$ là phần tử nhỏ nhất $0$ của $L$. Tương tự, $\bigwedge \varnothing$ là phần tử lớn nhất $1$. Vậy một dàn đầy đủ khác rỗng, và nó có một $0$ và một $1$. Nó là một dàn, vì các cặp là các tập con.

Một nửa điều kiện là đủ. Mệnh đề tiếp theo là Định lý I.4.2 của Burris và Sankappanavar [@burrissankappanavar1981, Theorem I.4.2].

::: proposition prop:ltc-all-joins (Mọi hội cho mọi giao) {lean="none: Mathlib has completeLatticeOfSup at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Cho $P$ là một tập sắp thứ tự bộ phận trong đó mỗi tập con có một cận trên nhỏ nhất. Khi đó $P$ là một dàn đầy đủ. Với mỗi $S \subseteq P$, cận dưới lớn nhất của $S$ là cận trên nhỏ nhất của tập các cận dưới của $S$.
:::

::: proof
Cho $S \subseteq P$, cho $T$ là tập các cận dưới của $S$, và đặt $t = \bigvee T$. Mỗi $s \in S$ là một cận trên của $T$, vì mỗi phần tử của $T$ nằm dưới $s$. Vậy $t \le s$, vì $t$ là cận trên nhỏ nhất của $T$. Vậy $t$ là một cận dưới của $S$. Mỗi cận dưới $\ell$ của $S$ thuộc $T$, nên $\ell \le t$. Vậy $t$ là cận dưới lớn nhất của $S$.
:::

Theo tính đối ngẫu, một tập sắp thứ tự bộ phận trong đó mỗi tập con có một cận dưới lớn nhất cũng là một dàn đầy đủ. Khi đó cận trên nhỏ nhất của $S$ là cận dưới lớn nhất của tập các cận trên của $S$. Ta thường dùng dạng này: để chứng minh rằng một họ tập hợp là một dàn đầy đủ theo quan hệ bao hàm, chỉ cần chứng minh rằng họ đó đóng đối với mọi phép giao.

## Ví dụ

::: example ex:ltc-complete-examples (Các dàn đầy đủ)
1. Tập lũy thừa $\mathcal{P}(X)$ của một tập $X$, sắp thứ tự theo quan hệ bao hàm, là một dàn đầy đủ. Với một họ $\mathcal{S}$ các tập con, $\bigvee \mathcal{S} = \bigcup \mathcal{S}$ và $\bigwedge \mathcal{S} = \bigcap \mathcal{S}$, trong đó giao của họ rỗng là $X$.
2. Các nhóm con của một nhóm $G$ lập thành một dàn đầy đủ. Một giao của các nhóm con là một nhóm con, và giao của họ rỗng là $G$. Vậy mỗi tập nhóm con có một cận dưới lớn nhất, là giao của chúng. Theo dạng đối ngẫu của @prop:ltc-all-joins, mỗi tập $\mathcal{S}$ các nhóm con cũng có một cận trên nhỏ nhất. Đó là giao của mọi nhóm con chứa mỗi thành viên của $\mathcal{S}$, tức là nhóm con $\langle \bigcup \mathcal{S} \rangle$ sinh bởi hợp.
3. Các tập đóng của một không gian tôpô $X$ lập thành một dàn đầy đủ (@def:tsp-closed). Một giao của các tập đóng là tập đóng. Hội của một họ tập đóng là tập đóng nhỏ nhất chứa hợp, tức là bao đóng của hợp (@def:tsp-closure).
4. Đoạn $[0, 1]$ của các số thực, với thứ tự thông thường, là một dàn đầy đủ. Một tập con khác rỗng có một cận trên nhỏ nhất trong $\mathbb{R}$ theo tính đầy đủ của tập số thực (@def:reals-complete-field), và cận đó nằm trong $[0, 1]$. Tập rỗng có cận trên nhỏ nhất là $0$.
5. Đường thẳng thực mở rộng $\overline{\mathbb{R}} = \mathbb{R} \cup \{-\infty, +\infty\}$, trong đó $-\infty < x < +\infty$ với mỗi số thực $x$, là một dàn đầy đủ. Một tập chứa một số thực và có một cận trên thực thì có cận trên nhỏ nhất trong $\mathbb{R}$. Một tập không có cận trên thực có cận trên nhỏ nhất là $+\infty$. Tập rỗng và tập $\{-\infty\}$ có cận trên nhỏ nhất là $-\infty$.
:::

Một dàn hữu hạn là đầy đủ (@exr:ltc-finite-complete). Đây là hai dàn không đầy đủ. Xích $\mathbb{Z}$ không có cận trên nhỏ nhất của chính $\mathbb{Z}$. Xích $\mathbb{Q} \cap [0, 1]$ có một $0$ và một $1$, nhưng nó không đầy đủ. Cho
$$ S = \{q \in \mathbb{Q} \cap [0, 1] : q^2 < 1/2\} . $$ {#eq:ltc-rational-cut}
Giả sử $u \in \mathbb{Q} \cap [0, 1]$ là một cận trên của $S$. Số thực $r = 1/\sqrt{2}$ là cận trên nhỏ nhất của $S$ trong $\mathbb{R}$, theo tính trù mật của tập số hữu tỉ (@thm:reals-rationals-dense). Vậy $u \ge r$, và $u \ne r$, vì $r$ không phải là số hữu tỉ. Theo tính trù mật, có một số hữu tỉ $u'$ với $r < u' < u$, và $u'$ là một cận trên nhỏ hơn của $S$. Vậy $S$ không có cận trên nhỏ nhất trong $\mathbb{Q} \cap [0, 1]$. @sec:ltc-polarities lấp các khoảng trống như vậy và cho lại đường thẳng thực mở rộng.

## Đầy đủ, nhưng không phải là dàn con đầy đủ

Một dàn đầy đủ có thể nằm trong một dàn đầy đủ khác và có các hội khác. Các nhóm con của một nhóm $G$ là các tập con của $G$, nên $\operatorname{Sub}(G)$, dàn các nhóm con, nằm trong $\mathcal{P}(G)$. Các giao của nó là các giao của $\mathcal{P}(G)$, tức là các giao tập hợp. Các hội của nó không phải là các hợp. Trong $S_3$, hội của hai nhóm con cấp $2$ là $S_3$, còn hợp của chúng có ba phần tử. Vậy $\operatorname{Sub}(S_3)$ là một dàn đầy đủ trong thứ tự bao hàm, nhưng nó không phải là một dàn con của $\mathcal{P}(S_3)$.

Điều tương tự xảy ra với mỗi họ đóng đối với mọi phép giao. @sec:ltc-closure-operators chỉ ra rằng các họ này chính là các họ tập đóng của các toán tử bao đóng.

::: check chk:ltc-complete

1. Chứng minh rằng xích $\mathbb{N} \cup \{\infty\}$, trong đó $n < \infty$ với mỗi $n \in \mathbb{N}$, là một dàn đầy đủ. $\bigvee S$ bằng gì với một tập vô hạn $S \subseteq \mathbb{N}$?
2. Trong dàn các nhóm con của $\mathbb{Z}$, tìm hội và giao của họ $\{4\mathbb{Z}, 6\mathbb{Z}, 10\mathbb{Z}\}$.
3. Tìm hội của các tập đóng $\{1/n\}$ của $\mathbb{R}$, với $n \ge 1$, trong dàn các tập đóng của $\mathbb{R}$.
:::
