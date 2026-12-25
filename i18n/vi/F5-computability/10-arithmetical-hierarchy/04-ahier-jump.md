---
title: "Bước nhảy"
source: content/F5-computability/10-arithmetical-hierarchy/04-ahier-jump.md
source_hash: "20fb3bf3"
translator: agent
reviewed_by: ""
---

Đường chéo của các tập c.e. trong $A$ cho một tập khó hơn $A$.

::: definition def:ahier-jump (Bước nhảy Turing)
**Bước nhảy Turing** của một tập $A$ là $A' = \{ e : \varphi^A_e(e) \downarrow \}$. Các lặp của nó là $A^{(0)} = A$ và $A^{(n + 1)} = (A^{(n)})'$. Đặc biệt $\emptyset^{(n)}$ là bước nhảy thứ $n$ của tập rỗng, và $\emptyset'' = \emptyset^{(2)}$.
:::

::: lean def:ahier-jump
:::

Với lời sấm $\emptyset$, mọi câu trả lời đều là không, nên một chương trình có lời sấm hoạt động như một chương trình thông thường.

::: proposition prop:ahier-empty-jump ($\emptyset'$ là $K$) {lean="none: chứng minh cần một máy có lời sấm phổ dụng, mà thư viện này chưa phát biểu"}
$\emptyset' \le_1 K$ và $K \le_1 \emptyset'$.
:::

::: proof
Cho một chương trình có lời sấm $e$, thay mỗi $\mathrm{ask}(r, k)$ bằng $\mathrm{dec}(z, k)$, với $z \ne 1$ là một thanh ghi mà chương trình không dùng. Khi đó $R_z$ luôn bằng $0$, nên lệnh mới nhảy tới $k$, đúng như $\mathrm{ask}(r, k)$ làm với lời sấm $\emptyset$. Chương trình mới $P_{e^*}$ chạy như chương trình $e$ với lời sấm $\emptyset$, và $e \mapsto e^*$ tính được. Vậy $e \in \emptyset' \iff \varphi_{e^*}(e) \downarrow$. Theo định lý s-m-n và phép độn (@prop:halt-padding), có một hàm tính được đơn ánh $h$ với $\varphi_{h(e)}(y) \simeq \varphi_{e^*}(e)$ với mọi $y$. Khi đó $e \in \emptyset' \iff h(e) \in K$. Ngược lại, cho $d^\circ$ là chương trình $d$ với cùng các lệnh, được đọc như một chương trình có lời sấm. Nó không bao giờ hỏi, và $d \mapsto d^\circ$ tính được. Vậy $d \in K \iff \varphi^\emptyset_{d^\circ}(d) \downarrow$, và định lý s-m-n cùng phép độn cho các chương trình có lời sấm cho ta $K \le_1 \emptyset'$ theo cùng cách.
:::

Hàm Go `Plain` thực hiện phép thay thế này. Trên các chương trình có lời sấm $0, \dots, 19999$ và các đầu vào $0$, $1$ và $2$, hai lần chạy trùng nhau trong $300$ bước.

::: theorem thm:ahier-jump (Định lý bước nhảy) {lean="none: chứng minh cần một máy có lời sấm phổ dụng, mà thư viện này chưa phát biểu"}
Với mọi tập $A$:

1. $A'$ là c.e. trong $A$;
2. $A'$ không tính được trong $A$, nên $A <_T A'$;
3. một tập $B$ là c.e. trong $A$ khi và chỉ khi $B \le_1 A'$.
:::

::: proof
1. Chương trình có lời sấm phổ dụng, chạy trên $(e, e)$ với lời sấm $A$, dừng đúng trên $A'$.
2. Nếu $\chi_{A'} = \varphi^A_d$, cho chương trình có lời sấm $p$ trên đầu vào $e$ tính $\varphi^A_d(e)$, chạy mãi nếu giá trị là $1$ và dừng nếu giá trị là $0$. Khi đó $p \in A' \iff \varphi^A_p(p) \downarrow \iff \varphi^A_d(p) = 0 \iff p \notin A'$, một mâu thuẫn, như trong @thm:halt-halting. Mặt khác $A \le_1 A'$: theo định lý s-m-n và phép độn, cho $g(x)$ là chương trình có lời sấm bỏ qua đầu vào, hỏi xem $x \in A$ không, dừng nếu có và chạy mãi nếu không, với $g$ đơn ánh. Khi đó $g(x) \in A' \iff x \in A$. Vậy $A <_T A'$.
3. Nếu $f$ quy dẫn $B$ về $A'$ thì $x \in B$ đúng khi chương trình của phần 1 dừng trên $f(x)$. Ngược lại, cho $B = W^A_c$. Theo định lý s-m-n và phép độn, có một hàm tính được đơn ánh $f$ sao cho $\varphi^A_{f(x)}(y) \simeq \varphi^A_c(x)$ với mọi $y$: chương trình $f(x)$ bỏ qua đầu vào của nó. Khi đó $f(x) \in A' \iff \varphi^A_{f(x)}(f(x)) \downarrow \iff x \in B$.
:::

Phần 3 với $A = \emptyset$ nói lại rằng $K$ là $\Sigma_1$-đầy đủ, thông qua @prop:ahier-empty-jump.

::: proposition prop:ahier-jump-monotone (Bước nhảy là đơn điệu) {lean="none: chứng minh cần một máy có lời sấm phổ dụng, mà thư viện này chưa phát biểu"}
Nếu $A \le_T B$ thì $A' \le_1 B'$. Vậy $A \equiv_T B$ kéo theo $A' \equiv_T B'$.
:::

::: proof
$A'$ là c.e. trong $A$ theo phần 1 của @thm:ahier-jump, nên nó là c.e. trong $B$ theo phần 3 của @prop:ahier-preorder. Phần 3 của @thm:ahier-jump cho $A' \le_1 B'$.
:::

Vậy $\emptyset <_T \emptyset' <_T \emptyset'' <_T \cdots$, và mục tiếp theo đặt các bước nhảy này vào phân cấp.

::: check chk:ahier-jump
1. $\emptyset'$ có là c.e. không? $\emptyset''$ có là c.e. không?
2. Nếu $A$ quyết định được thì $A'$ là gì, sai khác $\equiv_T$?
3. $A \le_m B$ có kéo theo $A' \le_m B'$ không?
:::
