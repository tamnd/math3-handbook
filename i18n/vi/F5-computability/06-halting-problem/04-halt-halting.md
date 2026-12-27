---
title: Bài toán dừng
source: content/F5-computability/06-halting-problem/04-halt-halting.md
source_hash: "26a1155d"
translator: agent
reviewed_by: ""
---

Chương trình phổ dụng chạy $P_e$ trên $x$ và chờ. Nếu lần chạy dừng, nó biết điều đó sau hữu hạn bước. Nếu lần chạy kéo dài mãi mãi, việc chờ không bao giờ cho biết gì. **Bài toán dừng** đòi hỏi nhiều hơn: một thuật toán mà, khi được cho $e$ và $x$, luôn trả lời, “có” nếu $P_e$ dừng trên $x$ và “không” nếu ngược lại. Mục này chứng minh rằng không có thuật toán như vậy.

::: definition def:halt-halting-set (Tập dừng)
**Tập dừng** là $K = \{ e \in \mathbb{N} : \varphi_e(e) \downarrow \}$, tập các chương trình dừng trên chính số của chúng. Tập dừng cho các cặp là
$$ K_0 = \{ \pi(e, x) : \varphi_e(x) \downarrow \}. $$
:::

::: lean def:halt-halting-set
:::

$K_0$ là bài toán dừng như đã phát biểu ở trên, được mã hóa thành một tập số. $K$ là đường chéo của nó, nơi đầu vào là số của chính chương trình. Từ các ví dụ của @sec:halt-indices, $2 \in K$ và $56 \in K$, còn $22 \notin K$ và $3566 \notin K$.

::: theorem thm:halt-halting (Tính không giải được của bài toán dừng)
$K$ không quyết định được.
:::

::: proof
Giả sử $K$ quyết định được, tức là hàm đặc trưng $\chi_K$ của nó tính được (@def:rgm-decidable). Gọi $D$ là chương trình mà trên đầu vào $e$ tính $\chi_K(e)$ rồi

- nếu $\chi_K(e) = 1$ thì chạy Loop, chương trình không bao giờ dừng;
- nếu $\chi_K(e) = 0$ thì dừng với đầu ra $0$.

$D$ là một chương trình, nên $D = P_d$ với một $d$ nào đó, và $P_d$ dừng trên $e$ đúng khi $e \notin K$. Lấy $e = d$: $P_d$ dừng trên $d$ đúng khi $d \notin K$, tức là khi $P_d$ không dừng trên $d$. Đây là một mâu thuẫn, nên $K$ không quyết định được.
:::

::: lean thm:halt-halting
:::

@fig:halt-diagonal vẽ $D$ và lần chạy của nó trên chính số của nó. Chứng minh này là lập luận đường chéo của @thm:rgm-uncomputable-exists, chạy trên bảng của @fig:halt-opening. $D$ biến đường chéo của bảng thành hàng của riêng nó, với mọi ô bị đổi, nên hàng của nó không có trong bảng. Điều mới là $D$ sẽ là một chương trình, nếu $K$ quyết định được. Vậy mâu thuẫn rơi vào bộ quyết định chứ không rơi vào $D$.

::: figure fig:halt-diagonal {fig=f5-halt-diagonal width=1.0}
Chương trình $D$ của chứng minh. Nó hỏi bộ quyết định giả định xem $P_e$ có dừng trên $e$ hay không, và làm điều ngược lại: nó lặp mãi khi nhận “có” và dừng khi nhận “không”. Khi được cho chính số $d$ của nó, cả hai câu trả lời của bộ quyết định đều sai.
:::

::: proposition prop:halt-pairs (Bài toán dừng cho các cặp)
$K_0$ không quyết định được. Vậy không có chương trình nào quyết định được, với mọi $e$ và $x$, $P_e$ có dừng trên $x$ hay không.
:::

::: proof
$e \in K$ đúng khi $\pi(e, e) \in K_0$. Nếu $\chi_{K_0}$ tính được thì $\chi_K(e) = \chi_{K_0}(\pi(e, e))$ cũng tính được, theo @thm:rgm-pairing-computable và phép hợp. Điều này mâu thuẫn với @thm:halt-halting.
:::

::: lean prop:halt-pairs
:::

Đây là phép quy dẫn đầu tiên của tập sách: một ánh xạ tính được biến một câu hỏi về $K$ thành một câu hỏi về $K_0$. Chương 7 biến điều này thành lý thuyết về các phép quy dẫn.

Theo @thm:turm-equivalence và luận đề Church-Turing, không có thuật toán nào quyết định được một máy Turing có dừng trên một băng cho trước hay không. Với một $e$ cố định, tập $W_e$ hoàn toàn có thể quyết định được, chẳng hạn khi $P_e$ không có bước nhảy lùi nào. Định lý loại trừ một phương pháp chung cho mọi $e$, mặc dù mỗi lần chạy riêng lẻ hoặc dừng hoặc không.

Mathlib chứng minh dạng cho các mã và đầu vào cố định $n$: `ComputablePred.halting_problem n` phát biểu rằng vị từ “mã $c$ dừng trên $n$” không tính được.

::: check chk:halt-halting
1. $0 \in K$ không? $22 \in K$ không? $\pi(56, 0) \in K_0$ không?
2. Trong chứng minh của @thm:halt-halting, điều gì hỏng nếu $D$ dừng trong cả hai trường hợp, với đầu ra $1 - \chi_K(e)$?
3. Chứng minh rằng $\{ e : P_e \text{ halts on } 0 \}$ quyết định được nếu $K_0$ quyết định được.
:::
