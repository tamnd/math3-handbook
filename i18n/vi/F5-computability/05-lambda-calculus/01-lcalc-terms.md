---
title: "Hạng thức"
source: content/F5-computability/05-lambda-calculus/01-lcalc-terms.md
source_hash: "4dc0d91b"
translator: agent
reviewed_by: ""
---

Phép tính λ viết quy tắc $x \mapsto x^2 + 1$ thành $\lambda x.\, x^2 + 1$, và biến các quy tắc như vậy thành đối tượng của lý thuyết.

::: definition def:lcalc-term (λ-hạng thức)
Cố định một tập vô hạn các biến $x, y, z, x', \dots$. Các **λ-hạng thức** được cho bởi ba quy tắc:

1. mỗi biến $x$ là một λ-hạng thức;
2. nếu $M$ và $N$ là các λ-hạng thức thì phép áp dụng $(M N)$ là một λ-hạng thức;
3. nếu $x$ là một biến và $M$ là một λ-hạng thức thì phép trừu tượng hóa $(\lambda x.\, M)$ là một λ-hạng thức.

Không có λ-hạng thức nào khác. Trong chương này, “hạng thức” nghĩa là λ-hạng thức.
:::

::: lean def:lcalc-term
:::

Phép áp dụng $M N$ là $M$ áp dụng cho $N$, và $\lambda x.\, M$ là hàm gửi $x$ tới $M$. Phép áp dụng nhóm từ trái sang, nên $M N P$ là $((M N) P)$; thân của một $\lambda$ kéo dài sang phải xa nhất có thể; và $\lambda x y.\, M$ là $\lambda x.\, \lambda y.\, M$.

Một hạng thức là một cây, như @fig:lcalc-tree vẽ, và ta định nghĩa các hàm trên hạng thức bằng đệ quy trên cây này.

## Biến tự do và biến ràng buộc

Một lần xuất hiện của $x$ bị ràng buộc bởi $\lambda x$ gần nhất phía trên nó trong cây, và là tự do nếu không có nút nào như vậy. Đây là [[bound-variable|biến ràng buộc]] của F1, với $\lambda$ đóng vai trò lượng từ ràng buộc thay cho $\forall$. Một biến $x$ là một **biến tự do của λ-hạng thức** $M$ khi $x$ có một lần xuất hiện tự do trong $M$. Tập $\operatorname{FV}(M)$ các biến này thỏa mãn
$$ \operatorname{FV}(x) = \{ x \}, \qquad \operatorname{FV}(M N) = \operatorname{FV}(M) \cup \operatorname{FV}(N), \qquad \operatorname{FV}(\lambda x.\, M) = \operatorname{FV}(M) \setminus \{ x \}. $$ {#eq:lcalc-fv}
Một hạng thức không có biến tự do là hạng thức đóng. Trong $x (\lambda x.\, x y)$, $x$ thứ nhất là tự do và biến thứ hai bị ràng buộc.

Hai hạng thức chỉ khác nhau ở tên các biến ràng buộc được gọi là bằng nhau sai khác **tương đương α**, viết là $M =_\alpha N$. Chính xác hơn, $=_\alpha$ là quan hệ tương đương nhỏ nhất chứa $\lambda x.\, M =_\alpha \lambda y.\, M[y/x]$, với $y$ không có trong $M$, và được bảo toàn bởi các quy tắc dựng hạng thức. Từ đây trở đi, ta coi các hạng thức tương đương α là bằng nhau.

::: figure fig:lcalc-tree {fig=f5-lcalc-tree width=1.0}
Cây của $c_2 = \lambda f x.\, f (f x)$, bên trái, và của $(\lambda x.\, x x)(\lambda y.\, y)$, bên phải. Một nút $@$ là một phép áp dụng, với hàm ở bên trái và đối số ở bên phải. Một cung nét đứt nối mỗi lần xuất hiện ràng buộc với $\lambda$ của nó, và số dưới một lá là chỉ số de Bruijn của lá đó.
:::

Các số trong @fig:lcalc-tree bỏ hẳn tên biến. Thay mỗi lần xuất hiện ràng buộc bằng *chỉ số de Bruijn* của nó, tức số nút $\lambda$ đi qua trên đường đi lên tới chỗ ràng buộc nó. Khi đó $\lambda x y.\, x$ và $\lambda y z.\, y$ đều trở thành $\lambda\, \lambda\, 1$: hai hạng thức tương đương α khi và chỉ khi chúng có cùng cây chỉ số.

::: algorithm alg:lcalc-parse (Đọc một hạng thức)
Đầu vào: một xâu như `\x y. x (y z)`, với `\` thay cho $\lambda$, và một bảng các hạng thức có tên. Đầu ra: cây của hạng thức, với chỉ số de Bruijn cho các biến ràng buộc.

1. đọc một hạng thức như một danh sách các nguyên tử, áp dụng từ trái sang. Một nguyên tử là một tên, một hạng thức trong ngoặc, hoặc `\x1 ... xk.` theo sau là một hạng thức kéo dài tới ngoặc đóng bao quanh
2. giữ danh sách các tên bị ràng buộc quanh vị trí hiện tại, tên trong cùng đứng trước
3. thay một tên bằng vị trí của nó trong danh sách đó, nếu không thì bằng hạng thức trong bảng, nếu không nữa thì bằng một biến tự do
:::

`Parse` làm theo các bước này, và `String` in một cây trở lại với các tên.

## Phép thế

Áp dụng $\lambda x.\, M$ cho $N$ cho ra $M$ với $N$ thay cho $x$. Đây là [[term-substitution|phép thế]] của F2 (@def:fol-term-substitution), với cùng một mối nguy. Thế $y$ cho $x$ trong hàm hằng $\lambda y.\, x$: câu trả lời ngây thơ $\lambda y.\, y$ là hàm đồng nhất. Biến tự do $y$ đã bị bắt, như trong @fig:fol-capture của F2, và cách chữa là đổi tên biến ràng buộc trước.

Phép thế $M[N/x]$ của $N$ cho các lần xuất hiện tự do của $x$ trong $M$ được định nghĩa bằng đệ quy theo $M$:
$$ x[N/x] = N, \quad y[N/x] = y, \quad (P Q)[N/x] = P[N/x]\, Q[N/x], \quad (\lambda y.\, P)[N/x] = \lambda y.\, P[N/x], $$ {#eq:lcalc-subst}
trong đó $y \ne x$, và trong trường hợp cuối $y$ được chọn, bằng cách đổi tên, nằm ngoài $\operatorname{FV}(N) \cup \{ x \}$. Vậy $(\lambda y.\, x)[y/x] = \lambda y'.\, y$. Với chỉ số de Bruijn thì không cần đổi tên.

::: proposition prop:lcalc-substitution (Bổ đề thế) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $x \ne y$ và $x \notin \operatorname{FV}(P)$. Khi đó
$$ M[N/x][P/y] = M[P/y]\, [\, N[P/y]/x \,]. $$
:::

::: proof
Quy nạp theo $M$. Nếu $M = x$, cả hai vế đều là $N[P/y]$. Nếu $M = y$, cả hai vế đều là $P$, vì $x \notin \operatorname{FV}(P)$. Các biến khác giữ nguyên. Trường hợp phép áp dụng suy ra từ giả thiết quy nạp, và trường hợp $M = \lambda z.\, Q$ cũng vậy, sau khi đổi tên $z$ để tránh $x$, $y$, $N$ và $P$.
:::

::: check chk:lcalc-terms
1. Hãy đặt đầy đủ các dấu ngoặc trong $\lambda x.\, x y \lambda z.\, z x$, và cho biết các biến tự do của nó.
2. Những hạng thức nào trong $\lambda x y.\, x y$, $\lambda y x.\, y x$ và $\lambda x y.\, y x$ là tương đương α?
3. Hãy tính $(\lambda x.\, y x)[x z/y]$.
:::
