---
title: Số học và thứ tự trên omega
source: content/F3-set-theory/02-relations-naturals/06-zrel-arithmetic.md
source_hash: "a04bd95b"
translator: agent
reviewed_by: ""
---

Với định lý đệ quy, ta định nghĩa phép cộng và phép nhân trên $\omega$ như F1, Chương 11, đã làm trên một hệ Peano. Khi đó các quy tắc số học mà F1 chứng minh từ các tiên đề Peano đúng trong $\omega$ với cùng các chứng minh. Sự kiện mới của mục này là về thứ tự: với các số tự nhiên von Neumann, $m < n$ nghĩa là $m \in n$.

## Phép cộng và phép nhân

Cố định $m \in \omega$. Định lý đệ quy, với $X = \omega$, $a = m$ và $g = s$, cho một hàm $n \mapsto m + n$ với
$$ m + 0 = m, \qquad m + S(n) = S(m + n) . $$
Lần dùng thứ hai, với $a = 0$ và $g(x) = x + m$, cho $n \mapsto m \cdot n$ với
$$ m \cdot 0 = 0, \qquad m \cdot S(n) = m \cdot n + m . $$
Mỗi lần dùng định lý cho một $m$ cho ta một hàm ứng với $m$ đó. Để có phép cộng như một hàm duy nhất $\omega \times \omega \to \omega$, ta gom các hàm này lại. Tập $\{((m, n), m + n) : m, n \in \omega\}$ được tiên đề tách cắt ra từ $(\omega \times \omega) \times \omega$, với công thức “có một xấp xỉ cho $m$ mà giá trị của nó tại $n$ là $k$”.

::: example ex:zrel-two-plus-two (2 + 2 = 4 như những tập hợp)
Vì $1 = S(0)$ và $2 = S(1)$:
$$ 2 + 2 = 2 + S(1) = S(2 + 1) = S(2 + S(0)) = S(S(2 + 0)) = S(S(2)) = S(3) = 4 . $$
Mỗi bước là một trong hai quy tắc của phép cộng. Như những tập hợp, $S(S(2)) = \{0, 1, 2, 3\}$, chính là tập của @fig:zrel-opening.
:::

F1 đã chứng minh từ các tiên đề Peano rằng phép cộng và phép nhân có tính kết hợp và giao hoán, phép nhân phân phối đối với phép cộng, và luật giản ước đúng (@prop:nat-add-comm, @prop:nq-add-cancel, @prop:nq-mul-rules). Các chứng minh này chỉ dùng các tiên đề Peano và hai phép đệ quy, nên theo @thm:zrel-omega-peano chúng là các chứng minh về $\omega$. Ta không lặp lại chúng.

## Thứ tự là quan hệ thuộc

F1 định nghĩa $m \le n$ nghĩa là $n = m + k$ với một $k$ nào đó, và $m < n$ nghĩa là $m \le n$ và $m \ne n$ (@def:nq-nat-order). Với các số tự nhiên von Neumann có một mô tả ngắn hơn.

::: proposition prop:zrel-order-membership (Thứ tự và quan hệ thuộc)
Với mọi $m, n \in \omega$:

1. $m < n$ khi và chỉ khi $m \in n$;
2. nếu $m \in n$ thì $m \subsetneq n$.

Vậy mỗi số tự nhiên là tập các số tự nhiên nhỏ hơn nó: $n = \{m \in \omega : m < n\}$.
:::

::: proof
Trước hết ta chỉ ra rằng $m < S(n)$ khi và chỉ khi $m < n$ hoặc $m = n$. Nếu $m < S(n)$ thì $S(n) = m + k$ với $k \ne 0$. Theo @ex:zrel-zero-or-successor, $k = S(j)$ với một $j$ nào đó, nên $S(n) = m + S(j) = S(m + j)$ và $n = m + j$, vì $s$ là đơn ánh. Vậy $m \le n$. Ngược lại, nếu $m \le n$ thì $n = m + j$ và $S(n) = m + S(j)$, nên $m \le S(n)$. Hơn nữa $m \ne S(n)$, vì $m = m + S(j)$ sẽ cho $S(j) = 0$ theo luật giản ước.

Bây giờ ta chứng minh phần 1 bằng quy nạp theo $n$. Gọi $A$ là tập các $n \in \omega$ sao cho với mọi $m \in \omega$, $m < n$ đúng khi và chỉ khi $m \in n$. Khi đó $0 \in A$: không $m$ nào có $m < 0$, và không $m$ nào nằm trong $0 = \emptyset$. Cho $n \in A$ và $m \in \omega$. Khi đó
$$ m < S(n) \iff m < n \text{ hoặc } m = n \iff m \in n \text{ hoặc } m = n \iff m \in S(n) . $$
Vậy $S(n) \in A$, và $A = \omega$ theo @thm:zrel-omega-induction.

Với phần 2, cho $m \in n$. Vì $n$ bắc cầu nên $m \subseteq n$. Và $m \ne n$, vì $m \in m$ là sai (@thm:zfc-no-self-member). Vậy $m \subsetneq n$.
:::

::: lean prop:zrel-order-membership
:::

Chiều ngược lại của phần 2 cũng đúng: với các số tự nhiên, $m \subsetneq n$ kéo theo $m \in n$. Chứng minh của nó cần cẩn thận hơn, và @exr:zrel-subset-member yêu cầu chứng minh đó. Với nó, ba quan hệ $m < n$, $m \in n$ và $m \subsetneq n$ trùng nhau trên $\omega$. Vậy ta đọc được thứ tự ngay từ các tập: $1 \in 3$ vì $3 = \{0, 1, 2\}$, và $\{0\} \subsetneq \{0, 1, 2\}$.

## omega được sắp thứ tự tốt

F1 đã chứng minh rằng mỗi tập khác rỗng các số tự nhiên có một phần tử nhỏ nhất (@thm:well-ordering). Với $\omega$, tiên đề chính quy cho một chứng minh ngắn.

::: proposition prop:zrel-omega-well-ordered (omega được sắp thứ tự tốt bởi quan hệ thuộc)
Mỗi tập con khác rỗng $X$ của $\omega$ có một phần tử nhỏ nhất: một $m \in X$ với $m \le k$ cho mỗi $k \in X$.
:::

::: proof
Theo tiên đề chính quy (@def:zfc-foundation), $X$ có một phần tử $m$ với $m \cap X = \emptyset$. Cho $k \in X$. Nếu $k < m$ thì $k \in m$ theo @prop:zrel-order-membership, nên $k \in m \cap X$, mà tập này rỗng. Vậy $k < m$ là sai, và $m \le k$, vì thứ tự của $\omega$ là toàn phần (F1, @prop:nq-nat-order).
:::

::: lean prop:zrel-omega-well-ordered
:::

Vậy $\omega$ với $\in$ là một tập được sắp thứ tự tốt: một thứ tự toàn phần trong đó mỗi tập con khác rỗng có một phần tử nhỏ nhất. Chương 3 gọi một tập bắc cầu được sắp thứ tự tốt bởi $\in$ là một số thứ tự, và khi đó mỗi số tự nhiên và chính $\omega$ đều là số thứ tự. Chúng là các số thứ tự đầu tiên, và $\omega$ là số thứ tự nhỏ nhất không phải là số tự nhiên.

::: check chk:zrel-arithmetic
1. Hãy tính $2 \cdot 2$ bằng hai quy tắc của phép nhân, từng bước một.
2. Dùng @prop:zrel-order-membership để quyết định xem $2 \in 4$ hay không và $4 \in 2$ hay không.
3. Trong chứng minh của @prop:zrel-omega-well-ordered, tiên đề chính quy cho phần tử nào của $X = \{2, 3, 5\}$?
:::
