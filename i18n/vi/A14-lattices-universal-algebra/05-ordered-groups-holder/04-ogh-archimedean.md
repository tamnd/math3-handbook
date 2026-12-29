---
title: "Nhóm Archimedes"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/04-ogh-archimedean.md
source_hash: "be5ba133"
translator: agent
reviewed_by: ""
---

::: definition def:ogh-archimedean (Nhóm sắp thứ tự Archimedes) {lean="none: Mathlib has the classes Archimedean, for an AddCommMonoid, and MulArchimedean, which needs a CommMonoid, at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Một **nhóm sắp thứ tự Archimedes** là một nhóm sắp thứ tự $G$ sao cho với mọi $a, b \in G$ thỏa mãn $1 < a$, có một $n \ge 1$ thỏa mãn $b < a^n$. Khi đó ta cũng gọi $G$ là nhóm Archimedes.
:::

Trong một nhóm cộng, điều kiện này có dạng $b < na$. Mỗi nhóm con của $(\mathbb{R}, +)$ là nhóm Archimedes. Thật vậy, với $a > 0$, [[archimedean-property|tính chất Archimedes]] cho một $n$ thỏa mãn $n > b/a$, nên $na > b$ (@thm:reals-archimedean). Theo @sec:ogh-opening, $\mathbb{Z} \times \mathbb{Z}$ với thứ tự từ điển không phải là nhóm Archimedes, với $a = (0, 1)$ và $b = (1, 0)$.

Cho $1 < f$. Khi đó $f^k < f^{k+1}$ với mỗi số nguyên $k$, nên các lũy thừa của $f$ tăng dần. Trong một nhóm Archimedes, chúng cũng vượt qua mỗi phần tử. Với mỗi $g \in G$, chỉ có đúng một số nguyên $m$ thỏa mãn
$$ f^m \le g < f^{m+1} . $$ {#eq:ogh-floor}
Thật vậy, có một $n$ thỏa mãn $g < f^n$, và có một $n'$ thỏa mãn $g^{-1} < f^{n'}$. Bất đẳng thức thứ hai cho $1 < g f^{n'}$, nên $f^{-n'} < g$. Do đó tập các $k$ thỏa mãn $f^k \le g$ khác rỗng và bị chặn trên bởi $n$. Vì các lũy thừa tăng dần, phần tử lớn nhất $m$ của tập này thỏa mãn @eq:ogh-floor. Nếu $m < m'$ và cả hai đều thỏa mãn nó, thì $f^{m'} \le g < f^{m+1} \le f^{m'}$, điều này không thể xảy ra. Clay và Rolfsen nêu sự kiện này như một bài toán [@clayrolfsen2015, Problem 2.3, p. 17].

::: proposition prop:ogh-discrete (Một phần tử dương nhỏ nhất) {lean="none: for abelian groups Mathlib has LinearOrderedCommGroup.multiplicative_int_orderMonoidIso_of_isLeast_one_lt and LinearOrderedAddCommGroup.int_orderAddMonoidIso_of_isLeast_pos at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Cho $G$ là một nhóm sắp thứ tự Archimedes. Giả sử rằng có một phần tử nhỏ nhất $p$ trong các phần tử $g > 1$. Khi đó $n \mapsto p^n$ là một đẳng cấu nhóm sắp thứ tự từ $\mathbb{Z}$ lên $G$.
:::

::: proof
Ánh xạ này là một đồng cấu, và nó tăng ngặt vì $1 < p$. Vậy nó là đơn ánh, và $n \le n'$ khi và chỉ khi $p^n \le p^{n'}$. Cho $g \in G$. Theo @eq:ogh-floor có một $n$ thỏa mãn $p^n \le g < p^{n+1}$. Nhân ở bên trái với $p^{-n}$: $1 \le p^{-n} g < p$. Không có phần tử nào nằm thực sự giữa $1$ và $p$, nên $p^{-n} g = 1$ và $g = p^n$.
:::

::: lemma lem:ogh-halves (Các nửa) {lean="none: for Archimedean abelian groups Mathlib has the related LinearOrderedAddCommGroup.discrete_or_denselyOrdered at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Cho $G$ là một nhóm sắp thứ tự không có phần tử nhỏ nhất trong các phần tử $g > 1$. Khi đó với mỗi $g > 1$ có một $f > 1$ thỏa mãn $f^2 \le g$.
:::

::: proof
Vì $g$ không phải là phần tử nhỏ nhất lớn hơn $1$, có một $h$ thỏa mãn $1 < h < g$. Nhân $h < g$ ở bên trái với $h^{-1}$: $1 < h^{-1} g$. Cho $f = \min(h, h^{-1} g)$, như vậy $f > 1$. Nếu $f = h$, thì $h \le h^{-1} g$, và nhân với $h$ ở bên trái cho $f^2 = h h \le g$. Nếu $f = h^{-1} g$, thì $f \le h$, và nhân với $f$ ở bên phải cho $f^2 \le h f = g$. @fig:ogh-halves cho thấy cách chọn $f$ trong $(\mathbb{Q}, +)$.
:::

Ví dụ, cho $G = \mathbb{Z}[1/2]$, nhóm cộng các phân số $k/2^j$. Nhóm này không có phần tử dương nhỏ nhất, vì $0 < 2^{-j-1} < 2^{-j}$. Lấy $g = 1$ và $h = 3/4$. Khi đó $g - h = 1/4$, nên $f = 1/4$ và $2f = 1/2 \le g$.

::: figure fig:ogh-halves {fig=a14-ogh-halves width=0.8}
@lem:ogh-halves trong $(\mathbb{Q}, +)$ với $g = 1$. Với $h = 1/3$, hai phần là $h = 1/3$ và $g - h = 2/3$. Phần nhỏ hơn $f = 1/3$ thỏa mãn $2f \le g$.
:::

Bổ đề này không cần tính chất Archimedes. Trong $\mathbb{Z} \times \mathbb{Z}$ với thứ tự từ điển, phần tử $(0, 1)$ là phần tử nhỏ nhất lớn hơn $(0, 0)$, nên bổ đề không nói gì ở đó.

::: check chk:ogh-archimedean

1. Nhóm con $\mathbb{Z} + \mathbb{Z}\sqrt{2}$ của $\mathbb{R}$ có phải là nhóm Archimedes không? Nó có một phần tử dương nhỏ nhất không?
2. Trong $(\mathbb{Z}, +)$ với $f = 3$, hãy tìm số nguyên $m$ của @eq:ogh-floor với $g = -7$.
:::
