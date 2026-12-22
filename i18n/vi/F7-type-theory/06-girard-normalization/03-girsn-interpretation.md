---
title: "Diễn giải các kiểu"
source: content/F7-type-theory/06-girard-normalization/03-girsn-interpretation.md
source_hash: "9f051cf9"
translator: agent
reviewed_by: ""
---

Một kiểu có các biến kiểu tự do được đọc như một ứng viên khi mỗi biến tự do được gán một ứng viên. Mũi tên trở thành mũi tên của các ứng viên, và $\forall X$ trở thành giao trên mọi ứng viên.

::: definition def:girsn-interpretation (Diễn giải các kiểu)
Một phép gán $\rho$ gán một ứng viên $\rho X$ cho mỗi biến kiểu $X$, và $\rho[X \mapsto R]$ là $\rho$ với $X$ được gửi tới $R$. Diễn giải $[\![A]\!]\rho$ của một kiểu $A$ được định nghĩa bằng đệ quy theo $A$:
$$ [\![X]\!]\rho = \rho X, \qquad [\![A \to B]\!]\rho = [\![A]\!]\rho \to [\![B]\!]\rho, \qquad [\![\forall X.A]\!]\rho = \bigcap_{R \in \mathcal{C}} [\![A]\!]\rho[X \mapsto R]. $$
:::

::: lean def:girsn-interpretation
:::

Mệnh đề cho $\forall X.A$ chỉ dùng $A$, với các phép gán khác, nên định nghĩa là một phép đệ quy theo kiểu. @fig:girsn-interpretation áp dụng các mệnh đề này cho kiểu $\mathrm{Nat}$. Diễn giải của các kiểu nằm trong số các ứng viên $R$ của mệnh đề thứ ba, như @thm:girsn-candidates chỉ ra, nhưng định nghĩa không cần điều này. Ví dụ đầu tiên, $[\![\forall X.X]\!]\rho$ là giao của mọi ứng viên, tức là $\mathrm{N}_0$ theo @prop:girsn-forall. Hạng thức $\lambda x.x$ thuộc $[\![\forall X.X \to X]\!]\rho$: với mỗi ứng viên $R$ và mỗi $N \in R$, hạng thức $(\lambda x.x) N$ là trung tính. Các kết quả rút gọn một bước của nó là $N$ và các hạng thức $(\lambda x.x) N'$ với $N \to_\beta N'$, nên nó thuộc $R$ theo CR3 và một phép quy nạp theo $\nu(N)$. Hạng thức $\lambda x.\lambda y.y$ không thuộc tập đó, vì với $R = \mathrm{N}_0$ và $N = x$, hạng thức $(\lambda x.\lambda y.y)\,x$ rút gọn về phép trừu tượng hóa $\lambda y.y$.

::: figure fig:girsn-interpretation {fig=f7-girsn-interpretation width=1.0}
Kiểu $\mathrm{Nat} = \forall X.(X \to X) \to X \to X$ dưới dạng một cây, với tập mà @def:girsn-interpretation gán cho mỗi nút dưới $\rho[X \mapsto R]$. Mỗi lá $X$ cho $R$, mỗi mũi tên cho mũi tên của các ứng viên của hai nút con của nó, và gốc lấy giao trên mọi ứng viên $R$.
:::

::: theorem thm:girsn-candidates (Các kiểu là ứng viên)
Với mọi kiểu $A$ và mọi phép gán $\rho$, tập $[\![A]\!]\rho$ là một ứng viên.
:::

::: proof
Quy nạp theo $A$. Với một biến, $\rho X$ là một ứng viên. Với $A \to B$, các tập $[\![A]\!]\rho$ và $[\![B]\!]\rho$ là ứng viên theo giả thiết quy nạp, và mũi tên của chúng cũng vậy theo @prop:girsn-arrow. Với $\forall X.A$, mỗi $[\![A]\!]\rho[X \mapsto R]$ là một ứng viên theo giả thiết quy nạp cho $A$, với phép gán $\rho[X \mapsto R]$. Họ này có ít nhất một phần tử, vì SN là một ứng viên (@prop:girsn-sn-candidate), nên giao của nó là một ứng viên theo @prop:girsn-forall.
:::

::: lean thm:girsn-candidates
:::

Giả thiết quy nạp được dùng cho mọi phép gán cùng một lúc. Với một kiểu cố định $A$, tập $[\![A]\!]\rho$ được định nghĩa bằng một công thức của số học bậc hai, với các hạng thức được mã hóa bằng số và một lượng từ trên các tập hạng thức cho mỗi $\forall$ của $A$. Số lượng từ này tăng theo $A$, nên các công thức này không cho một công thức duy nhất cho mọi kiểu $A$, và phép quy nạp theo $A$ không là một phép quy nạp của số học bậc hai. @sec:girsn-consistency chỉ ra rằng điều này không tránh được: theo @thm:girsn-unprovable, không công thức nào khác làm được công việc của tất cả chúng.

## Phép thế

Quy tắc ${\forall}\mathrm{E}$ thay $\forall X.A$ bằng một thể hiện $A[X := B]$. Trường hợp của nó trong chứng minh của mục sau cần diễn giải của thể hiện, và mệnh đề sau cho diễn giải đó.

::: proposition prop:girsn-substitution (Phép thế trong các kiểu)
1. Nếu $\rho X = \sigma X$ với mỗi $X \in \operatorname{FTV}(A)$, thì $[\![A]\!]\rho = [\![A]\!]\sigma$.
2. Với mọi kiểu $A$ và $B$, $[\![A[X := B]]\!]\rho = [\![A]\!]\rho[X \mapsto [\![B]\!]\rho]$.
:::

::: proof
Cả hai phần đều chứng minh bằng quy nạp theo $A$, cho mọi phép gán cùng một lúc.

1. Trường hợp một biến đúng theo giả thiết, và trường hợp $\to$ suy ra từ giả thiết quy nạp. Với $\forall Y.D$, các phép gán $\rho[Y \mapsto R]$ và $\sigma[Y \mapsto R]$ trùng nhau trên $\operatorname{FTV}(D) \subseteq \operatorname{FTV}(\forall Y.D) \cup \{Y\}$, nên giả thiết quy nạp cho cùng một tập với mỗi $R$, và các giao bằng nhau.
2. Cho $\rho' = \rho[X \mapsto [\![B]\!]\rho]$. Với $A = X$, cả hai vế là $[\![B]\!]\rho$, và với một biến $Y \ne X$, cả hai vế là $\rho Y$. Trường hợp $\to$ suy ra từ giả thiết quy nạp. Với $A = \forall Y.D$, đổi tên $Y$ sao cho $Y \ne X$ và $Y \notin \operatorname{FTV}(B)$. Khi đó $A[X := B] = \forall Y.D[X := B]$, và với mỗi ứng viên $R$, giả thiết quy nạp cho
$$ [\![D[X := B]]\!]\rho[Y \mapsto R] = [\![D]\!]\rho[Y \mapsto R][X \mapsto [\![B]\!]\rho[Y \mapsto R]]. $$
Theo phần 1, $[\![B]\!]\rho[Y \mapsto R] = [\![B]\!]\rho$, vì $Y$ không tự do trong $B$. Các phép cập nhật tại $X$ và tại $Y$ giao hoán, vì $X \ne Y$, nên vế phải là $[\![D]\!]\rho'[Y \mapsto R]$. Lấy giao trên $R$ ta được $[\![A[X := B]]\!]\rho = [\![\forall Y.D]\!]\rho'$.
:::

::: lean prop:girsn-substitution
:::

Mệnh đề này có dạng của @lem:sysf-relation, phần 3, cho diễn giải bằng quan hệ của Chương 5. Ở đó một kiểu được đọc như một quan hệ, còn ở đây như một tập hạng thức, và trong cả hai cách đọc, $\forall$ chạy trên mọi đối tượng của cách đọc.

::: check chk:girsn-interpretation
1. Cho $\rho X = \mathrm{SN}$. Hạng thức $\lambda x.x\,x$ có thuộc $[\![X \to X]\!]\rho$ không?
2. Chứng tỏ rằng $[\![\forall X.\forall Y.X]\!]\rho = \mathrm{N}_0$.
3. Vì sao $[\![A]\!]\rho$ không phụ thuộc vào $\rho$ khi $A$ đóng?
:::
