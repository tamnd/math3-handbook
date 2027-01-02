---
title: Bất đẳng thức Schur
source: content/A17-matrix-analysis/01-unitary-similarity/02-usim-schur-inequality.md
source_hash: "d08a4768"
translator: agent
reviewed_by: ""
---

Theo định lý Schur (@thm:spec-schur), mọi $A \in M_n$ đồng dạng unita với một ma trận tam giác trên $T = U^*AU$, một dạng Schur của $A$. Các phần tử trên đường chéo của $T$ là các trị riêng $\lambda_1, \dots, \lambda_n$ của $A$, mỗi trị riêng lặp lại theo bội của nó. Các phần tử phía trên đường chéo không được xác định bởi $A$, nhưng một số tạo từ chúng thì được xác định.

## Bất đẳng thức

::: theorem thm:usim-schur-inequality (Bất đẳng thức Schur) {lean="none: Mathlib không có dạng Schur"}
Cho $A \in M_n$ có các trị riêng $\lambda_1, \dots, \lambda_n$, mỗi trị riêng lặp lại theo bội của nó. Khi đó
$$ \sum_{i=1}^n |\lambda_i|^2 \le \lVert A \rVert_F^2 = \operatorname{tr} A^*A , $$ {#eq:usim-schur-inequality}
và dấu bằng xảy ra khi và chỉ khi $A$ chuẩn tắc.
:::

::: proof
Cho $T = U^*AU$ là một dạng Schur. Theo @eq:usim-frobenius-invariant, $\lVert A \rVert_F = \lVert T \rVert_F$. Tách tổng các bình phương môđun của các phần tử của $T$ thành phần trên đường chéo và phần phía trên đường chéo:
$$ \lVert A \rVert_F^2 = \lVert T \rVert_F^2 = \sum_{i=1}^n |\lambda_i|^2 + \sum_{i < j} |t_{ij}|^2 . $$ {#eq:usim-departure}
Điều này cho bất đẳng thức. Dấu bằng xảy ra khi và chỉ khi $t_{ij} = 0$ với mọi $i < j$, tức là khi $T$ là ma trận chéo. Nếu $T$ là ma trận chéo thì $A = UTU^*$ chuẩn tắc theo @thm:spec-complex. Ngược lại, nếu $A$ chuẩn tắc thì $T = U^*AU$ chuẩn tắc, vì $T^*T = U^*A^*AU = U^*AA^*U = TT^*$. Một ma trận tam giác trên chuẩn tắc là ma trận chéo (@lem:spec-triangular-normal).
:::

Chứng minh cho nhiều hơn bất đẳng thức. Số
$$ \operatorname{dep}(A) = \Bigl( \lVert A \rVert_F^2 - \sum_{i=1}^n |\lambda_i|^2 \Bigr)^{1/2} $$
là chuẩn Frobenius của phần tam giác trên ngặt của $T$, và theo @eq:usim-departure nó như nhau với mọi dạng Schur của $A$. Đó là độ lệch khỏi tính chuẩn tắc của $A$, và nó không đổi qua tính đồng dạng unita. C3 dùng những số đo như vậy cho giả phổ và cho sự tăng tạm thời của $\lVert A^k \rVert$.

::: example ex:usim-schur-numbers (Hai ma trận có cùng các trị riêng)
Với cặp ma trận của @sec:usim-opening, $|\lambda_1|^2 + |\lambda_2|^2 = 1 + 4 = 5$. Ma trận chuẩn tắc $D$ có $\lVert D \rVert_F^2 = 5$, đúng bằng tổng ấy. Ma trận $A$ có $\lVert A \rVert_F^2 = 6$, nên $\operatorname{dep}(A) = 1$. Ở đây $A$ đã ở dạng Schur, và $1$ là môđun của phần tử phía trên đường chéo của nó.

Với $N = \begin{pmatrix} 0 & c \\ 0 & 0 \end{pmatrix}$, cả hai trị riêng đều bằng $0$, và $\operatorname{dep}(N) = |c|$. Vậy các trị riêng không nói gì về độ lớn của một ma trận lũy linh, còn $\operatorname{dep}$ nói tất cả.
:::

Bất đẳng thức còn cho một phép kiểm tra tính đồng dạng unita mà không cần dạng Schur. Nếu $A$ và $B$ có cùng các trị riêng nhưng $\operatorname{tr} A^*A \ne \operatorname{tr} B^*B$ thì chúng không đồng dạng unita. @sec:usim-specht bổ sung thêm những số như vậy.

## Các ma trận giao hoán

A2 đã đưa hai ma trận giao hoán về dạng tam giác bằng cùng một cơ sở (@prop:inv-simultaneous-triangular). Với tích trong, ta có thể đòi hỏi một cơ sở trực chuẩn.

::: proposition prop:usim-commuting (Một dạng Schur chung) {lean="none: Mathlib không có dạng Schur"}
Cho $A, B \in M_n$ với $AB = BA$. Khi đó có một ma trận unita $U$ sao cho $U^*AU$ và $U^*BU$ đều là tam giác trên.
:::

::: proof
Ta quy nạp theo $n$; với $n = 1$ lấy $U = (1)$. Cho $n \ge 2$. Theo @prop:inv-common-eigenvector, $A$ và $B$ có một vectơ riêng đơn vị chung $u_1$. Bổ sung nó thành một cơ sở trực chuẩn của $\mathbb{C}^n$ (@alg:cip-gram-schmidt), các cột của một ma trận unita $U_1$. Các cột đầu tiên của $U_1^*AU_1$ và $U_1^*BU_1$ là bội của $e_1$. Vậy hai ma trận này là tam giác trên theo khối, với các khối dưới bên phải $A', B' \in M_{n-1}$. Khối dưới bên phải của tích hai ma trận như vậy là tích của hai khối, nên $A'B' = B'A'$. Theo giả thiết quy nạp, có một ma trận unita $V' \in M_{n-1}$ làm cho $V'^*A'V'$ và $V'^*B'V'$ là tam giác trên. Khi đó $U = U_1 \operatorname{diag}(1, V')$ thỏa mãn.
:::

Cùng phép quy nạp với $B = I$ cho nhiều tự do hơn: ở mỗi bước ta có thể lấy một vectơ riêng ứng với bất kỳ trị riêng nào còn lại. Vậy các trị riêng của $A$ có thể đứng trên đường chéo của một dạng Schur theo thứ tự bất kỳ. @sec:usim-specht dùng điều này cho các ma trận $2 \times 2$.

Nếu $A$ và $B$ chuẩn tắc thì $U^*AU$ và $U^*BU$ chuẩn tắc và tam giác, nên chúng là ma trận chéo theo @lem:spec-triangular-normal. Điều này cho lại cơ sở trực chuẩn chung gồm các vectơ riêng của @thm:spec-commuting. Không có $AB = BA$ thì mệnh đề sai: $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ và $\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$ không có vectơ riêng chung.

::: check chk:usim-schur-inequality
1. Tìm $\operatorname{dep}(A)$ với $A = \begin{pmatrix} 2 & 3 \\ 0 & 2 \end{pmatrix}$ và với $A = \begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}$.
2. Một ma trận $A \in M_3$ có các trị riêng $1$, $1$, $i$ và $\lVert A \rVert_F^2 = 3$. Bạn có thể nói gì về $A$?
3. Vì sao @thm:usim-schur-inequality không cho thông tin gì với một ma trận Hermite?
:::
