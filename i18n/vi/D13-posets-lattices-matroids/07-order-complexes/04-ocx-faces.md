---
title: "Từ các phức trở lại các tập sắp thứ tự"
source: content/D13-posets-lattices-matroids/07-order-complexes/04-ocx-faces.md
source_hash: "b34e57c5"
translator: agent
reviewed_by: ""
---

@sec:ocx-hall đã dựng một phức từ một tập sắp thứ tự. Mục này đi theo chiều ngược lại: mỗi phức cho một tập sắp thứ tự, là tập sắp thứ tự các mặt của nó. Hai bước gộp lại chia phức thành các đơn hình nhỏ hơn, và chúng giữ nguyên $\tilde{\chi}$.

::: definition def:ocx-face-poset (Tập sắp thứ tự các mặt) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $\Delta$ là một phức. **Tập sắp thứ tự các mặt** $\mathcal{F}(\Delta)$ của nó là tập các mặt khác rỗng của $\Delta$, sắp thứ tự theo quan hệ bao hàm.
:::

Mặt rỗng được bỏ ra một cách có chủ ý. Nếu giữ nó lại, mỗi tập sắp thứ tự các mặt sẽ có một phần tử nhỏ nhất, và phức thứ tự của nó sẽ là một nón với $\tilde{\chi} = 0$. Với $\Delta = \{\varnothing\}$, tập sắp thứ tự các mặt là rỗng, và phức thứ tự của nó lại là $\{\varnothing\}$. Với đơn hình $2^{[n]}$, trong đó $n \ge 1$, tập sắp thứ tự các mặt là $B_n \setminus \{\varnothing\}$, và tập này có phần tử lớn nhất $[n]$.

Một xích $F_0 \subset F_1 \subset \dots \subset F_k$ gồm các mặt khác rỗng là một mặt của $\Delta(\mathcal{F}(\Delta))$. Trong một hình vẽ của $\Delta$, đặt một điểm tại tâm của mỗi mặt. Khi đó xích là một đơn hình nhỏ có các đỉnh tại tâm của $F_0, \dots, F_k$, và nó nằm bên trong $F_k$. Các đơn hình nhỏ này cắt mỗi mặt của $\Delta$ thành nhiều mảnh. Phức $\Delta(\mathcal{F}(\Delta))$ là *phép chia trọng tâm* của $\Delta$, và hình vẽ của nó đồng phôi với hình vẽ của $\Delta$ [@wachs2007, Section 1.1]. Ta chỉ cần phép đếm.

::: proposition prop:ocx-subdivision (Phép chia giữ nguyên số đếm) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Với mỗi phức $\Delta$,
$$ \tilde{\chi}\bigl( \Delta(\mathcal{F}(\Delta)) \bigr) = \tilde{\chi}(\Delta) . $$
:::

::: proof
Gọi $\hat{P}$ là tập sắp thứ tự $\mathcal{F}(\Delta)$ cùng với hai phần tử mới: mặt rỗng $\varnothing$ nằm dưới mọi mặt, và một phần tử mới $\hat{1}$ nằm trên mọi mặt. Khi đó $(\varnothing, \hat{1})$ là $\mathcal{F}(\Delta)$, nên @thm:ocx-hall cho
$$ \tilde{\chi}\bigl( \Delta(\mathcal{F}(\Delta)) \bigr) = \mu_{\hat{P}}(\varnothing, \hat{1}) . $$
Với một mặt $G$, đoạn $[\varnothing, G]$ của $\hat{P}$ là dàn Boole gồm các tập con của $G$, vì mọi tập con của $G$ đều là một mặt. Vậy $\mu_{\hat{P}}(\varnothing, G) = (-1)^{\lvert G \rvert}$ theo @thm:mob-boolean. Theo @prop:mob-recursion,
$$ \mu_{\hat{P}}(\varnothing, \hat{1}) = -\sum_{G \in \Delta} \mu_{\hat{P}}(\varnothing, G) = \sum_{G \in \Delta} (-1)^{\lvert G \rvert - 1} = \tilde{\chi}(\Delta) . $$
Tổng chạy trên mọi mặt của $\Delta$, kể cả mặt rỗng.
:::

::: example ex:ocx-tetrahedron (Biên của một tứ diện)
Cho $\Delta$ là biên của một tứ diện: mọi tập con của $[4]$ trừ chính $[4]$. Phức này có $4$ đỉnh, $6$ đoạn thẳng và $4$ tam giác, nên
$$ \tilde{\chi}(\Delta) = -1 + 4 - 6 + 4 = 1 . $$
Tập sắp thứ tự các mặt của nó là phần thực sự $\overline{B_4}$ của dàn Boole. Vậy phép chia $\Delta(\mathcal{F}(\Delta))$ là phức của @sec:ocx-opening, với $14$ đỉnh, $36$ đoạn thẳng và $24$ tam giác, và phức đó cũng có $\tilde{\chi} = 1$. @fig:ocx-sphere vẽ phẳng phức này. Mỗi tam giác của biên được cắt thành $6$ tam giác nhỏ, ứng với các xích của nó. Theo @thm:ocx-hall, $\mu_{B_4}(\varnothing, [4]) = 1$. Tương tự, $\Delta(\overline{B_n})$ là phép chia của biên của một đơn hình có $n$ đỉnh, với mỗi $n \ge 2$.
:::

::: figure fig:ocx-sphere {fig=d13-ocx-sphere width=0.75}
Phức thứ tự của $\overline{B_4}$, vẽ phẳng. Tam giác lớn có các đỉnh $1$, $2$, $3$, và điểm $4$ nằm ở tâm của nó. Mỗi mặt $124$, $134$, $234$ của tứ diện được cắt thành sáu tam giác nhỏ, mỗi tam giác ứng với một xích $i \subset ij \subset ijk$. Các điểm $ij$ là trung điểm của các đoạn thẳng, và các điểm $ijk$ là tâm của các mặt. Mặt thứ tư $123$ là miền bên ngoài tam giác lớn. Sáu tam giác nhỏ của mặt đó không được vẽ; đỉnh chung $123$ của chúng là một điểm ở vô cực.
:::

## Tích

Định lý tích của Chương 9 của D2 (@thm:mob-product) cũng có một cách đọc trên các phức. Cho $P$ và $Q$ là các tập sắp thứ tự bị chặn, mỗi tập có $\hat{0} < \hat{1}$. Theo @thm:mob-product, tích $P \times Q$ có $\mu_{P \times Q}(\hat{0}, \hat{1}) = \mu_P(\hat{0}, \hat{1}) \, \mu_Q(\hat{0}, \hat{1})$. Theo @thm:ocx-hall,
$$ \tilde{\chi}\bigl( \Delta(\overline{P \times Q}) \bigr) = \tilde{\chi}\bigl( \Delta(\overline{P}) \bigr) \, \tilde{\chi}\bigl( \Delta(\overline{Q}) \bigr) . $$ {#eq:ocx-product}
Hai vế thuộc về các phức khác nhau. Walker đã chứng minh rằng hình vẽ của $\Delta(\overline{P \times Q})$ đồng phôi với phép nối của $\Delta(\overline{P})$, $\Delta(\overline{Q})$ và hai điểm [@wachs2007, Section 5.1]. Áp dụng @prop:ocx-join hai lần, ta thấy phép nối đó có số đếm $-\bigl( -\tilde{\chi}(\Delta(\overline{P})) \, \tilde{\chi}(\Delta(\overline{Q})) \bigr) \cdot 1$, và đây là vế phải của @eq:ocx-product. Vậy các dấu khớp nhau.

Trường hợp nhỏ nhất là tích của hai xích có hai phần tử. Phần thực sự của $\{0 < 1\} \times \{0 < 1\}$ gồm hai điểm $(0, 1)$ và $(1, 0)$, với $\tilde{\chi} = 1 = (-1) \cdot (-1)$. @exr:ocx-chains yêu cầu xét mọi tích của hai xích.

::: check chk:ocx-faces

1. Tìm tập sắp thứ tự các mặt của lục giác. Nó có bao nhiêu phần tử và bao nhiêu quan hệ phủ?
2. Cho $\Delta$ gồm hai điểm. $\mathcal{F}(\Delta)$ và phức thứ tự của nó là gì?
3. Vẽ $\Delta(\overline{P \times Q})$ cho các xích $P = \{0 < 1 < 2\}$ và $Q = \{0 < 1\}$, và kiểm tra @eq:ocx-product.
:::
