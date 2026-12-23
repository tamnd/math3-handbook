---
title: Các câu hỏi về chương trình
source: content/F5-computability/07-reductions/02-rice-programs.md
source_hash: "39bef584"
translator: agent
reviewed_by: ""
---

Một trình biên dịch sẽ được lợi từ một phép kiểm tra xem một chương trình có dừng trên mọi đầu vào hay không, hoặc hai chương trình có tính cùng một hàm hay không. Mục này chỉ ra rằng không phép kiểm tra nào như vậy tồn tại. Cả hai chứng minh dùng một họ chương trình.

Cho $P_c$ là chương trình hai đầu vào mà, trên $(e, y)$, chạy $\Phi(e, e)$ rồi xuất ra $0$. Đặt $g(e) = s^1_1(c, e)$. Khi đó $P_{g(e)}$ trên $y$ chạy $P_e$ trên $e$, bỏ qua giá trị nó trả về, và xuất ra $0$. Vậy
$$ \varphi_{g(e)}(y) \simeq \begin{cases} 0 & \text{if } e \in K, \\ \text{undefined} & \text{if } e \notin K, \end{cases} $$ {#eq:rice-g}
với mọi $y$. Hàm $g$ đệ quy nguyên thủy và là đơn ánh (@thm:halt-smn, @exr:halt-smn-length). Nó biến câu hỏi $P_e$ có dừng trên một đầu vào hay không thành câu hỏi $P_{g(e)}$ có dừng trên mọi đầu vào hay không, hoặc trên một đầu vào nào đó hay không.

::: proposition prop:rice-totality (Tính toàn phần không quyết định được)
Tập $\mathrm{Tot} = \{ e : \varphi_e \text{ is total} \}$ thỏa mãn $K \le_1 \mathrm{Tot}$. Vậy $\mathrm{Tot}$ không quyết định được.
:::

::: proof
Theo @eq:rice-g, $\varphi_{g(e)}$ toàn phần nếu $e \in K$ và không xác định ở đâu cả nếu $e \notin K$. Vậy $e \in K \iff g(e) \in \mathrm{Tot}$, và $g$ là một phép quy dẫn một-một. @prop:rice-down và @thm:halt-halting hoàn tất chứng minh.
:::

::: lean prop:rice-totality
:::

Điều này trả lời @exr:halt-total-set. Chương 8 chỉ ra rằng $\mathrm{Tot}$ khó hơn $K$: không có phép quy dẫn nào đi từ $\mathrm{Tot}$ đến $K$.

::: proposition prop:rice-equivalence (Tính tương đương không quyết định được)
Tập $\mathrm{Eq} = \{ \pi(a, b) : \varphi_a = \varphi_b \}$ gồm các cặp chương trình tính cùng một hàm một đối số thỏa mãn $K \le_1 \mathrm{Eq}$. Vậy $\mathrm{Eq}$ không quyết định được.
:::

::: proof
Chương trình rỗng $P_0$ dừng ngay với $R_0 = 0$, nên $\varphi_0$ là hằng $0$. Theo @eq:rice-g, $\varphi_{g(e)} = \varphi_0$ đúng khi $e \in K$. Vậy $e \mapsto \pi(g(e), 0)$ quy dẫn $K$ về $\mathrm{Eq}$, và nó là đơn ánh vì $g$ và $\pi$ là đơn ánh.
:::

::: lean prop:rice-equivalence
:::

Chương trình $P_0$ trong chứng minh này tầm thường, nên ngay cả phép kiểm tra “chương trình này có tính hằng $0$ không?” cũng không thể tồn tại. Một phép kiểm tra tính tương đương sẽ trả lời câu hỏi đó khi cố định một đối số là $0$.

Cùng hàm $g$ đó giải quyết thêm nhiều câu hỏi. Theo @eq:rice-g, $e \in K$ đúng khi $P_{g(e)}$ dừng trên $0$, đúng khi $W_{g(e)}$ khác rỗng, và đúng khi $\varphi_{g(e)}$ là hằng $0$. Vậy $g$ là một phép quy dẫn một-một từ $K$ về mỗi tập
$$ \{ e : \varphi_e(0) \downarrow \}, \qquad \{ e : W_e \neq \emptyset \}, \qquad \{ e : \varphi_e = \varphi_0 \} $$
và không tập nào trong số đó quyết định được. Tập thứ nhất là @exr:halt-zero-input. Với tập $E = \{ e : W_e = \emptyset \}$ gồm các chương trình không dừng trên đầu vào nào, $g$ cho $e \in K \iff g(e) \notin E$, nên $K \le_1 \mathbb{N} \setminus E$ và $E$ cũng không quyết định được.

Mỗi chứng minh đều có cùng một dạng: một chương trình chờ $P_e$ trên $e$, rồi hành xử theo một trong hai cách khác nhau ở chính tính chất được hỏi. Mục sau biến khuôn mẫu này thành một định lý duy nhất.

::: check chk:rice-programs
1. Dùng $g$, viết một phép quy dẫn một-một từ $K$ về $\{ e : \varphi_e(7) = 0 \}$.
2. Tập $\{ e : P_e \text{ has at most } 10 \text{ instructions} \}$ có quyết định được không?
3. Chứng minh của @prop:rice-equivalence có cũng chỉ ra rằng $\{ \pi(a, b) : W_a = W_b \}$ không quyết định được không?
:::
