---
title: "Định lý Post"
source: content/F5-computability/10-arithmetical-hierarchy/05-ahier-post.md
source_hash: "743e72c5"
translator: agent
reviewed_by: ""
---

Thêm một $\exists$ ở đầu tốn đúng một bước nhảy của lời sấm.

::: lemma lem:ahier-post-step (Một mức) {lean="none: chứng minh cần định lý bước nhảy, mà thư viện này chưa phát biểu"}
Cho $n \ge 0$ và $B \subseteq \mathbb{N}$. Các điều sau là tương đương:

1. $B$ là $\Sigma_{n + 1}$;
2. $B$ là c.e. trong một tập $\Pi_n$ nào đó;
3. $B$ là c.e. trong một tập $\Sigma_n$ nào đó.
:::

::: proof
($1 \Rightarrow 2$) Cho $x \in B \iff \exists y \, P(x, y)$ với $P$ thuộc $\Pi_n$. Tập $C = \{ \pi(x, y) : P(x, y) \}$ là $\Pi_n$ (quyết định được nếu $n = 0$) theo phần 1 của @thm:ahier-closure, áp dụng cho $z \mapsto (\pi_1(z), \pi_2(z))$. Một chương trình với lời sấm $C$ tìm kiếm $y$ với $\pi(x, y) \in C$, và dừng đúng trên $B$.

($2 \Leftrightarrow 3$) Một tập c.e. trong $C$ thì cũng c.e. trong $\overline{C}$ (@prop:ahier-preorder), và $\overline{C}$ là $\Sigma_n$ đúng khi $C$ là $\Pi_n$.

($2 \Rightarrow 1$) Cho $B = W^C_e$ với $C$ thuộc $\Pi_n$. Theo nguyên lý sử dụng (@prop:ahier-use),
$$ x \in B \iff \exists t \, \exists \sigma \, \big( D(x, t, \sigma) \wedge \forall i < |\sigma| \, ((\sigma(i) = 1 \wedge i \in C) \vee (\sigma(i) = 0 \wedge i \notin C)) \big), $$
trong đó $\sigma$ chạy trên các xâu hữu hạn và $D(x, t, \sigma)$ nói rằng lần chạy của $e$ trên $x$, được trả lời bởi $\sigma$, dừng trong vòng $t$ bước và chỉ hỏi về các số nhỏ hơn $|\sigma|$. Nó quyết định được theo @prop:ahier-use. Từ trái sang phải, lấy $t$ là độ dài của lần chạy và $\sigma$ như trong @prop:ahier-use. Từ phải sang trái, vế thứ hai của phép hội nói rằng $\sigma \subseteq C$, nên $D$ kiểm tra lần chạy với lời sấm $C$. Bây giờ $i \in C$ và $i \notin C$ là $\Sigma_{n + 1}$. Theo @thm:ahier-closure, $B$ cũng vậy.
:::

::: theorem thm:ahier-post (Định lý Post) {lean="none: chứng minh cần định lý bước nhảy, mà thư viện này chưa phát biểu"}
Với mọi $n \ge 0$:

1. $\emptyset^{(n + 1)}$ là $\Sigma_{n + 1}$-đầy đủ;
2. một tập $B$ là $\Sigma_{n + 1}$ khi và chỉ khi $B$ là c.e. trong $\emptyset^{(n)}$;
3. một tập $B$ là $\Delta_{n + 1}$ khi và chỉ khi $B \le_T \emptyset^{(n)}$.
:::

::: proof
Ta chứng minh các phần 1 và 2 cùng lúc bằng quy nạp theo $n$, cho mọi tập $B$ một lượt. Cố định $n$, và giả sử phần 1 đúng với $n - 1$ nếu $n \ge 1$. Khi đó $\emptyset^{(n)}$ là $\Sigma_n$, và mọi tập $\Sigma_n$ $C$ đều có $C \le_T \emptyset^{(n)}$. Với $n = 0$, cả hai sự kiện đều đúng khi đọc $\Sigma_0$ là quyết định được.

Phần 2. Nếu $B$ là c.e. trong $\emptyset^{(n)}$, một tập $\Sigma_n$, thì $B$ là $\Sigma_{n + 1}$ theo @lem:ahier-post-step. Nếu $B$ là $\Sigma_{n + 1}$ thì $B$ là c.e. trong một tập $\Sigma_n$ nào đó $C \le_T \emptyset^{(n)}$, do đó là c.e. trong $\emptyset^{(n)}$ theo phần 3 của @prop:ahier-preorder.

Phần 1. $\emptyset^{(n + 1)}$ là c.e. trong $\emptyset^{(n)}$ theo phần 1 của @thm:ahier-jump, nên nó là $\Sigma_{n + 1}$ theo phần 2. Nếu $B$ là $\Sigma_{n + 1}$ thì $B$ là c.e. trong $\emptyset^{(n)}$ theo phần 2, và phần 3 của @thm:ahier-jump cho $B \le_1 \emptyset^{(n + 1)}$.

Phần 3. Theo phần 2, $B$ là $\Delta_{n + 1}$ đúng khi $B$ và $\overline{B}$ là c.e. trong $\emptyset^{(n)}$, tức là, theo định lý phần bù có lời sấm (@sec:ahier-oracles), đúng khi $B \le_T \emptyset^{(n)}$.
:::

@fig:ahier-post vẽ hai mũi tên ở mỗi mức.

::: figure fig:ahier-post {fig=f5-ahier-post width=1.0}
Định lý Post, từng mức một. Một $\exists$ đặt trước một quan hệ $\Pi_n$ cho một tập c.e. trong $\emptyset^{(n)}$, và nguyên lý sử dụng biến nó trở lại thành một quan hệ $\Sigma_{n + 1}$.
:::

::: theorem thm:ahier-proper (Phân cấp là thực sự) {lean="none: chứng minh cần định lý Post, mà thư viện này chưa phát biểu"}
Với mọi $n \ge 1$, tập $\emptyset^{(n)}$ là $\Sigma_n$ và không là $\Pi_n$. Vậy $\Delta_n \subsetneq \Sigma_n$, $\Sigma_n \neq \Pi_n$ và $\Sigma_n \subsetneq \Sigma_{n + 1}$.
:::

::: proof
$\emptyset^{(n)}$ là $\Sigma_n$ theo phần 1 của @thm:ahier-post. Nếu nó là $\Pi_n$ thì nó là $\Delta_n$, nên $\emptyset^{(n)} \le_T \emptyset^{(n - 1)}$ theo phần 3 của @thm:ahier-post. Điều này mâu thuẫn với phần 2 của @thm:ahier-jump cho $A = \emptyset^{(n - 1)}$. Với khẳng định cuối, $\overline{\emptyset^{(n)}}$ là $\Pi_n$, do đó là $\Sigma_{n + 1}$, và nó không là $\Sigma_n$.
:::

Bây giờ $\mathrm{Tot}$ không là $\Sigma_2$: nếu không thì $\overline{\emptyset''}$, một tập $\Pi_2$, sẽ là $\Sigma_2$ theo @thm:ahier-tot và phần 1 của @thm:ahier-closure. Theo cùng cách, $\mathrm{Fin}$ không là $\Pi_2$ và $\mathrm{Cof}$ không là $\Pi_3$, và $\overline{\mathrm{Tot}} \equiv_m \mathrm{Fin} \equiv_m \emptyset''$.

::: check chk:ahier-post
1. Theo định lý Post, có $\mathrm{Tot} \le_T \emptyset''$ không? Có $\mathrm{Tot} \le_T \emptyset'$ không?
2. Trong chứng minh của @lem:ahier-post-step, vì sao $\sigma$ phải ghi lại cả các câu trả lời “không” lẫn các câu trả lời “có”?
3. Với $n = 2$, @thm:ahier-post nói gì về các tập tính được trong $\emptyset''$?
:::
