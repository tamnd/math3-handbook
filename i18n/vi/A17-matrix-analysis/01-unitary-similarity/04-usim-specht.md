---
title: Một phép kiểm tra tính đồng dạng unita
source: content/A17-matrix-analysis/01-unitary-similarity/04-usim-specht.md
source_hash: "db969360"
translator: agent
reviewed_by: ""
---

Tính đồng dạng có một câu trả lời đầy đủ: hai ma trận đồng dạng khi và chỉ khi chúng có cùng dạng Jordan. Với tính đồng dạng unita, ta cần những số nhìn thấy cả chuyển vị liên hợp. Vết của $A^*A$ là một số như vậy (@eq:usim-frobenius-invariant). Mục này tìm tất cả các số ấy.

## Vết của các từ

Một từ là một tích hữu hạn của các chữ cái $s$ và $t$, chẳng hạn $s^2ts$. Ta viết $u(A, A^*)$ cho ma trận nhận được khi thay $s$ bởi $A$ và $t$ bởi $A^*$. Như vậy $s^2ts$ cho $A^2A^*A$. Độ dài của một từ là số chữ cái của nó.

Nếu $B = U^*AU$ với $U$ unita thì $B^* = U^*A^*U$, và các thừa số $UU^* = I$ triệt tiêu bên trong mỗi tích. Vậy $u(B, B^*) = U^*u(A, A^*)U$, và
$$ \operatorname{tr} u(B, B^*) = \operatorname{tr} u(A, A^*) \quad \text{với mọi từ } u . $$ {#eq:usim-word-traces}
Trường hợp $u = ts$ là @eq:usim-frobenius-invariant. Các từ chỉ gồm chữ $s$ cho vết của các lũy thừa của $A$, và các vết này quyết định các trị riêng. W. Specht đã chứng minh năm 1940 rằng vết của mọi từ quyết định tính đồng dạng unita.

::: theorem thm:usim-specht (Định lý Specht) {lean="none: chỉ phát biểu, không chứng minh"}
Hai ma trận $A, B \in M_n$ đồng dạng unita khi và chỉ khi $\operatorname{tr} u(A, A^*) = \operatorname{tr} u(B, B^*)$ với mọi từ $u$.
:::

Chúng tôi không chứng minh **định lý Specht**, và không chứng minh nào trong cuốn sách này dùng nó. Chứng minh của định lý dùng cấu trúc của đại số các đa thức theo $A$ và $A^*$ [@specht1940; @hornjohnson2013, Chapter 2]. C. Pearcy đã chỉ ra năm 1962 rằng các từ có độ dài nhiều nhất là $2n^2$ là đủ [@pearcy1962, Theorem 1]; chúng tôi cũng chỉ phát biểu điều này, không chứng minh.

## Các ma trận cấp hai

Với $n = 2$, ba vết là đủ, và chứng minh ngắn.

::: proposition prop:usim-two-by-two (Tính đồng dạng unita của các ma trận cỡ 2) {lean="none: Mathlib không có dạng Schur"}
Hai ma trận $A, B \in M_2$ đồng dạng unita khi và chỉ khi
$$ \operatorname{tr} A = \operatorname{tr} B, \qquad \operatorname{tr} A^2 = \operatorname{tr} B^2, \qquad \operatorname{tr} A^*A = \operatorname{tr} B^*B . $$
:::

::: proof
Ba vết này là vết của các từ, nên các ma trận đồng dạng unita có các vết ấy bằng nhau theo @eq:usim-word-traces. Ngược lại, giả sử ba vết bằng nhau. Các trị riêng $\lambda_1, \lambda_2$ của $A$ có tổng là $\operatorname{tr} A$ và có tích
$$ \lambda_1\lambda_2 = \tfrac{1}{2}\bigl( (\lambda_1 + \lambda_2)^2 - (\lambda_1^2 + \lambda_2^2) \bigr) = \tfrac{1}{2}\bigl( (\operatorname{tr} A)^2 - \operatorname{tr} A^2 \bigr) . $$
Vậy $A$ và $B$ có cùng đa thức đặc trưng và cùng các trị riêng. Theo nhận xét sau @prop:usim-commuting, cả hai đều có một dạng Schur với $\lambda_1$ đứng đầu:
$$ U^*AU = \begin{pmatrix} \lambda_1 & a \\ 0 & \lambda_2 \end{pmatrix}, \qquad V^*BV = \begin{pmatrix} \lambda_1 & b \\ 0 & \lambda_2 \end{pmatrix} . $$
Một ma trận unita chéo $\operatorname{diag}(1, e^{i\varphi})$ nhân phần tử ở góc với $e^{i\varphi}$, nên ta có thể lấy $a \ge 0$ và $b \ge 0$. Bây giờ @eq:usim-departure cho $a^2 = \operatorname{tr} A^*A - |\lambda_1|^2 - |\lambda_2|^2 = b^2$. Vậy $a = b$, và $A$ và $B$ đồng dạng unita với cùng một ma trận.
:::

::: corollary cor:usim-transpose (Một ma trận cỡ 2 và chuyển vị của nó) {lean="none: Mathlib không có dạng Schur"}
Mọi $A \in M_2$ đều đồng dạng unita với chuyển vị $A^{\mathsf T}$ của nó.
:::

::: proof
Vết không đổi qua phép chuyển vị, nên $\operatorname{tr} A^{\mathsf T} = \operatorname{tr} A$ và $\operatorname{tr} (A^{\mathsf T})^2 = \operatorname{tr} (A^2)^{\mathsf T} = \operatorname{tr} A^2$. Chuyển vị liên hợp của $A^{\mathsf T}$ là $\overline{A}$, và $\operatorname{tr} \overline{A}A^{\mathsf T} = \operatorname{tr} (\overline{A}A^{\mathsf T})^{\mathsf T} = \operatorname{tr} AA^* = \operatorname{tr} A^*A$. Bây giờ áp dụng @prop:usim-two-by-two.
:::

## Một ma trận cấp ba và chuyển vị của nó

Mọi ma trận vuông đều đồng dạng với chuyển vị của nó, vì cả hai có cùng dạng Jordan. Với tính đồng dạng unita, điều này đã sai với $n = 3$. Cho
$$ A = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{pmatrix} . $$
Phép hoán vị đảo ngược thứ tự các tọa độ biến $A^{\mathsf T}$ thành ma trận có các phần tử $2, 1$ phía trên đường chéo. Vậy câu hỏi là các trọng số $1, 2$ và $2, 1$ có cho các ma trận đồng dạng unita hay không.

::: example ex:usim-word-six (Một từ có độ dài 6)
Với $A$ ở trên, $A^*A = \operatorname{diag}(0, 1, 4)$ và $AA^* = \operatorname{diag}(1, 4, 0)$. Với $A^{\mathsf T}$, hai tích đổi chỗ cho nhau, vì $A$ là ma trận thực: $(A^{\mathsf T})^*A^{\mathsf T} = AA^{\mathsf T} = \operatorname{diag}(1, 4, 0)$ và $A^{\mathsf T}(A^{\mathsf T})^* = \operatorname{diag}(0, 1, 4)$. Lấy từ $u = tstsst$, sao cho $u(A, A^*) = (A^*A)^2 AA^*$. Khi đó
$$ \operatorname{tr} (A^*A)^2AA^* = 0 \cdot 1 + 1 \cdot 4 + 16 \cdot 0 = 4 , \qquad \operatorname{tr} u(A^{\mathsf T}, \overline{A}) = 1 \cdot 0 + 16 \cdot 1 + 0 \cdot 4 = 16 . $$
Hai vết khác nhau, nên $A$ và $A^{\mathsf T}$ không đồng dạng unita.
:::

Các từ ngắn hơn không phân biệt được hai ma trận này. Một chương trình nhỏ đã tính vết của tất cả 62 từ có độ dài từ 1 đến 5 cho cả hai ma trận, và các vết bằng nhau trong mọi trường hợp. Vậy với $n = 3$, các từ có độ dài nhiều nhất là 5 không đủ, trong khi với $n = 2$ các từ có độ dài nhiều nhất là 2 là đủ. Cận $2n^2$ của Pearcy bằng $18$ khi $n = 3$.

::: check chk:usim-specht
1. Chỉ ra rằng $\begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix}$ và $\begin{pmatrix} 1 & 0 \\ 0 & 3 \end{pmatrix}$ không đồng dạng unita.
2. Cho $A \in M_2$ lũy linh. Số duy nhất nào quyết định lớp của $A$ đối với tính đồng dạng unita?
3. Viết từ $u$ với $u(A, A^*) = A^*A^2A^*$, và tìm độ dài của nó.
:::
