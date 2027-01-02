---
title: Nhiều gương mặt của tính chuẩn tắc
source: content/A17-matrix-analysis/01-unitary-similarity/03-usim-normal.md
source_hash: "d79f65ab"
translator: agent
reviewed_by: ""
---

Một ma trận là chuẩn tắc khi nó giao hoán với chuyển vị liên hợp của nó (@def:spec-normal). Điều kiện này ẩn sau nhiều điều kiện khác, và định lý dưới đây tập hợp tám điều kiện như vậy. Phần lớn các phép kéo theo đều ngắn khi đã có định lý phổ: một ma trận chuẩn tắc có dạng $A = VDV^*$ với $V$ unita và $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ (@thm:spec-complex).

## Tám điều kiện tương đương

::: theorem thm:usim-normal-list (Các phép kiểm tra tính chuẩn tắc) {lean="none: Mathlib không có danh sách này"}
Cho $A \in M_n$ có các trị riêng $\lambda_1, \dots, \lambda_n$, mỗi trị riêng lặp lại theo bội của nó. Các điều kiện sau là tương đương:

1. $AA^* = A^*A$;
2. $\lVert Ax \rVert = \lVert A^*x \rVert$ với mọi $x \in \mathbb{C}^n$;
3. $A^* = p(A)$ với một đa thức $p$ nào đó có hệ số phức;
4. $A^* = UA$ với một ma trận unita $U$ nào đó;
5. các ma trận $A + A^*$ và $A - A^*$ giao hoán;
6. các giá trị kỳ dị của $A$ là các số $|\lambda_1|, \dots, |\lambda_n|$ theo một thứ tự nào đó, với cùng các bội;
7. mỗi không gian con của $\mathbb{C}^n$ bất biến dưới $A$ đều bất biến dưới $A^*$;
8. $|\lambda_1|^2 + \dots + |\lambda_n|^2 = \lVert A \rVert_F^2$.
:::

::: proof
Ta chứng minh rằng mỗi điều kiện tương đương với điều kiện 1. Điều kiện 2 là phép kiểm tra bằng chuẩn của A2 (@prop:spec-normal-norm), và điều kiện 8 là trường hợp dấu bằng trong @thm:usim-schur-inequality.

Điều kiện 5. Nhân ra: $(A + A^*)(A - A^*) - (A - A^*)(A + A^*) = 2(A^*A - AA^*)$. Vậy hai ma trận giao hoán khi và chỉ khi $A^*A = AA^*$.

Điều kiện 3. Nếu $A^* = p(A)$ thì $A^*$ giao hoán với $A$, vì mỗi lũy thừa của $A$ giao hoán với $A$. Ngược lại, cho $A = VDV^*$ chuẩn tắc. Cho $\mu_1, \dots, \mu_m$ là các trị riêng phân biệt. Phép nội suy Lagrange cho một đa thức $p$ bậc nhỏ hơn $m$ với $p(\mu_k) = \overline{\mu_k}$ với mỗi $k$. Khi đó $p(D) = \overline{D}$, và $p(A) = V p(D) V^* = V \overline{D} V^* = (VDV^*)^* = A^*$.

Điều kiện 4. Nếu $A^* = UA$ thì $A = A^*U^*$, và $AA^* = (A^*U^*)(UA) = A^*A$. Ngược lại, cho $A = VDV^*$. Đặt $u_i = \overline{\lambda_i}/\lambda_i$ nếu $\lambda_i \ne 0$ và $u_i = 1$ nếu $\lambda_i = 0$. Mỗi $|u_i| = 1$ và $u_i\lambda_i = \overline{\lambda_i}$. Vậy $U = V \operatorname{diag}(u_1, \dots, u_n) V^*$ là unita, và $UA = V \overline{D} V^* = A^*$.

Điều kiện 6. Nếu $A = VDV^*$ thì $A^*A = V \overline{D}DV^*$ có các trị riêng $|\lambda_i|^2$. Các giá trị kỳ dị là căn bậc hai của chúng (@cor:spec-svd), nên chúng là các $|\lambda_i|$. Nói riêng, $\lVert A \rVert = \sigma_1 = \rho(A)$ (@prop:man-norm-formulas). Ngược lại, các trị riêng của $A^*A$ là các $\sigma_i^2$, nên $\lVert A \rVert_F^2 = \operatorname{tr} A^*A = \sum_i \sigma_i^2$. Nếu điều kiện 6 đúng thì vế phải là $\sum_i |\lambda_i|^2$. Đây là điều kiện 8.

Điều kiện 7. Nếu $A$ chuẩn tắc thì $A^* = p(A)$ theo điều kiện 3. Một không gian con bất biến dưới $A$ thì bất biến dưới mỗi lũy thừa của $A$, nên nó bất biến dưới $p(A) = A^*$. Ngược lại, giả sử điều kiện 7 đúng. Lấy một dạng Schur $U^*AU = T$, và cho $u_1, \dots, u_n$ là các cột của $U$. Vì $T$ là tam giác trên, mỗi $S_k = \operatorname{span}(u_1, \dots, u_k)$ bất biến dưới $A$. Theo điều kiện 7, nó bất biến dưới $A^*$. Vậy ma trận $U^*A^*U = T^*$ cũng là tam giác trên. Nhưng $T^*$ là tam giác dưới, nên $T^*$ và $T$ là ma trận chéo, và $A = UTU^*$ chuẩn tắc.
:::

Chứng minh của điều kiện 3 cho bậc của $p$: bậc ấy nhỏ hơn số các trị riêng phân biệt. Chẳng hạn, ma trận chuẩn tắc $A = \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$ có các trị riêng $1 \pm i$. Đa thức bậc nhất $p(z) = 2 - z$ biến $1 + i$ thành $1 - i$ và $1 - i$ thành $1 + i$. Và quả thật $2I - A = \begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix} = A^*$.

::: pitfall pit:usim-one-singular-value (Một giá trị kỳ dị là không đủ)
Điều kiện 6 cần mọi giá trị kỳ dị; một giá trị kỳ dị không quyết định được tính chuẩn tắc. Cho $A = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$. Khi đó $\lVert A \rVert = \sigma_1 = 2$, và bán kính phổ cũng là $\rho(A) = 2$. Nhưng các giá trị kỳ dị là $2, 1, 0$, còn các $|\lambda_i|$ là $2, 0, 0$. Vậy $A$ không chuẩn tắc. Các tích thì luôn bằng nhau, vì cả hai đều bằng $|\det A|$.
:::

::: check chk:usim-normal
1. Tìm một đa thức $p$ với $p(A) = A^*$ cho $A = \operatorname{diag}(1, i, -1)$.
2. Dùng điều kiện 5 để kiểm tra $A = \begin{pmatrix} 1 & 2 \\ -2 & 1 \end{pmatrix}$ có chuẩn tắc hay không.
3. Cho $A$ chuẩn tắc và khả nghịch. Chỉ ra rằng $A^{-1}A^*$ là unita.
:::
