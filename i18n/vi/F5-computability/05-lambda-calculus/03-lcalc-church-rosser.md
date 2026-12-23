---
title: "Định lý Church-Rosser"
source: content/F5-computability/05-lambda-calculus/03-lcalc-church-rosser.md
source_hash: "586b8af7"
translator: agent
reviewed_by: ""
---

Một hạng thức có hai redex có thể được rút gọn theo hai cách. Nếu hai cách đó có thể kết thúc ở hai dạng chuẩn khác nhau thì một hạng thức sẽ không có một giá trị duy nhất. Mục này chứng minh rằng điều đó không thể xảy ra.

::: theorem thm:lcalc-church-rosser (Định lý Church-Rosser) {lean="none: chứng minh cần phép rút gọn song song, và chứng minh này dài"}
Nếu $M \twoheadrightarrow_\beta N_1$ và $M \twoheadrightarrow_\beta N_2$ thì có một hạng thức $P$ với $N_1 \twoheadrightarrow_\beta P$ và $N_2 \twoheadrightarrow_\beta P$.
:::

**Định lý Church-Rosser** còn được gọi là tính hợp lưu của phép β-rút gọn. Nếu một bước khép kín được một hình thoi, $N_1 \to_\beta P$ và $N_2 \to_\beta P$, thì các hình thoi sẽ lát kín mọi cặp hai phép rút gọn. Nhưng một bước có thể sao chép một redex, và khi đó cần hai bước để gặp cạnh bên kia (@fig:lcalc-diamond, bên trái). Cách chữa, do Tait và Martin-Löf, là co các bản sao cùng lúc.

*Phép rút gọn song song* $M \Rightarrow N$ được định nghĩa bởi bốn quy tắc:

1. $x \Rightarrow x$;
2. nếu $M \Rightarrow M'$ thì $\lambda x.\, M \Rightarrow \lambda x.\, M'$;
3. nếu $M \Rightarrow M'$ và $N \Rightarrow N'$ thì $M N \Rightarrow M' N'$;
4. nếu $M \Rightarrow M'$ và $N \Rightarrow N'$ thì $(\lambda x.\, M) N \Rightarrow M'[N'/x]$.

Vậy $M \Rightarrow N$ co một tập bất kỳ các redex của $M$ cùng một lúc, và $M \Rightarrow M$. *Phát triển đầy đủ* $M^*$ co tất cả các redex đó:
$$ x^* = x, \quad (\lambda x.\, M)^* = \lambda x.\, M^*, \quad ((\lambda x.\, M) N)^* = M^*[N^*/x], \quad (M N)^* = M^* N^* \text{ otherwise}. $$ {#eq:lcalc-development}

::: figure fig:lcalc-diamond {fig=f5-lcalc-diamond width=1.0}
Bên trái: một β-bước ở mỗi bên không khép kín hình thoi, vì bước ngoài sao chép redex trong. Ở giữa: tam giác, $M \Rightarrow N$ kéo theo $N \Rightarrow M^*$. Bên phải: các hình thoi của $\Rightarrow$ lát kín hình chữ nhật căng bởi hai phép rút gọn.
:::

::: proof
1. *$\to_\beta \subseteq\, \Rightarrow\, \subseteq \twoheadrightarrow_\beta$.* Một bước song song co các redex của nó lần lượt, redex trong cùng trước. Vậy $\twoheadrightarrow_\beta$ là bao đóng phản xạ và bắc cầu của $\Rightarrow$.
2. *Nếu $M \Rightarrow M'$ và $N \Rightarrow N'$ thì $M[N/x] \Rightarrow M'[N'/x]$.* Quy nạp theo phép suy dẫn của $M \Rightarrow M'$. Trường hợp duy nhất cần làm là quy tắc 4, $M = (\lambda y.\, P) Q$ và $M' = P'[Q'/y]$. Theo giả thiết quy nạp, $P[N/x] \Rightarrow P'[N'/x]$ và $Q[N/x] \Rightarrow Q'[N'/x]$, nên quy tắc 4 cho $M[N/x] \Rightarrow P'[N'/x]\, [\, Q'[N'/x]/y \,]$. Theo @prop:lcalc-substitution, hạng thức này là $M'[N'/x]$.
3. *Tam giác: nếu $M \Rightarrow N$ thì $N \Rightarrow M^*$.* Quy nạp theo $M$. Với một redex $M = (\lambda x.\, P) Q$, hoặc $N = (\lambda x.\, P') Q'$ hoặc $N = P'[Q'/x]$, với $P \Rightarrow P'$ và $Q \Rightarrow Q'$. Theo giả thiết quy nạp, $P' \Rightarrow P^*$ và $Q' \Rightarrow Q^*$. Trong trường hợp thứ nhất, quy tắc 4 cho $N \Rightarrow P^*[Q^*/x] = M^*$, và trong trường hợp thứ hai bước 2 cho điều đó. Các trường hợp khác là trực tiếp.
4. *Lát kín.* Theo bước 3, hai bước song song từ $M$ gặp nhau tại $M^*$. Cho $M = A_0 \Rightarrow A_1 \Rightarrow \dots \Rightarrow A_m = N_1$ và $M = B_0 \Rightarrow \dots \Rightarrow B_n = N_2$, ta lấp đầy hình chữ nhật của @fig:lcalc-diamond bằng $m n$ hình thoi. Góc xa của nó, $P$, đi tới được từ $N_1$ và từ $N_2$, và bước 1 cho định lý.
:::

::: theorem thm:lcalc-unique-normal-form (Hệ quả của tính hợp lưu) {lean="none: chứng minh cần định lý Church-Rosser, mà thư viện này chưa phát biểu"}
1. Nếu $M =_\beta N$ thì $M$ và $N$ có một kết quả rút gọn chung: $M \twoheadrightarrow_\beta P$ và $N \twoheadrightarrow_\beta P$ với một $P$ nào đó.
2. Một hạng thức có nhiều nhất một dạng chuẩn β, sai khác tương đương α.
3. Nếu $M =_\beta N$ và $N$ ở dạng chuẩn β thì $M \twoheadrightarrow_\beta N$.
4. Hai dạng chuẩn β khác nhau thì không chuyển đổi β được cho nhau.
:::

::: proof
1. $M =_\beta N$ là một chuỗi $M = M_0, \dots, M_k = N$ các bước đơn theo chiều này hoặc chiều kia. Quy nạp theo $k$: giả sử $M$ và $M_{k - 1}$ có một kết quả rút gọn chung $P$. Nếu $M_{k - 1} \to_\beta M_k$ thì @thm:lcalc-church-rosser nối $P$ với $M_k$; trường hợp kia là trực tiếp.
2. Hai dạng chuẩn của $M$ có một kết quả rút gọn chung, và một dạng chuẩn chỉ rút gọn về chính nó.
3. Theo phần 1, $M$ và $N$ có một kết quả rút gọn chung $P$, và $P = N$ vì $N$ ở dạng chuẩn.
4. Như phần 2, theo phần 1.
:::

Phần 4 làm cho phép tính phi mâu thuẫn: $\lambda x y.\, x \ne_\beta \lambda x y.\, y$. Phần 3 nói rằng một hạng thức bằng β với một số Church thì rút gọn về số Church đó.

## Chuẩn hóa

Tính hợp lưu không nói rằng mọi phép rút gọn đều tìm ra dạng chuẩn: trên $(\lambda x.\, y)\, \Omega$, thứ tự áp dụng không bao giờ tìm ra. Có một chiến lược luôn tìm ra.

::: theorem thm:lcalc-standardization (Chuẩn hóa) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Nếu $M$ có một dạng chuẩn β $N$ thì thứ tự chuẩn đi từ $M$ tới $N$ trong hữu hạn bước.
:::

::: proof
Phác thảo. Một phép rút gọn là *chuẩn tắc* khi không bước nào co một phần dư của một redex nằm bên trái một redex đã được co trước đó. Theo định lý chuẩn hóa của Curry và Feys, nếu $M \twoheadrightarrow_\beta N$ thì có một phép rút gọn chuẩn tắc dẫn từ $M$ tới $N$ [@curry1958]. Cho $N$ ở dạng chuẩn, và gọi $R$ là redex trái nhất ngoài nhất của $M$. Nếu bước đầu tiên co một redex khác thì không bước nào sau đó có thể co phần dư của $R$, phần dư này vẫn còn đó, nhưng $N$ không có redex nào. Điều tương tự đúng cho mỗi bước sau, nên phép rút gọn chuẩn tắc chính là phép rút gọn theo thứ tự chuẩn.
:::

Vậy thứ tự chuẩn dừng khi và chỉ khi hạng thức có dạng chuẩn. Đây là phép tìm kiếm mà @sec:lcalc-equivalence mã hóa bằng các số. Cái giá là tốc độ, vì thứ tự chuẩn sao chép các đối số chưa được rút gọn.

::: check chk:lcalc-church-rosser
1. Hãy cho phát triển đầy đủ của $(\lambda x.\, x x)((\lambda y.\, y) z)$, và kiểm tra rằng mỗi hạng thức của @fig:lcalc-reduction-graph tới được nó trong một bước song song.
2. Vì sao phần 2 của @thm:lcalc-unique-normal-form sai khi không có tính hợp lưu? Hãy cho một ví dụ trừu tượng nhỏ với bốn đối tượng.
:::
