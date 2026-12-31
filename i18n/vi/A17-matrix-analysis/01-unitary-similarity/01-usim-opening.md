---
title: Cùng trị riêng, khác ma trận
source: content/A17-matrix-analysis/01-unitary-similarity/01-usim-opening.md
source_hash: "33041417"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại hai ma trận của @fig:usim-opening:
$$ D = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}, \qquad A = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix} . $$
Cả hai đều có các trị riêng 1 và 2. Với $S = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ ta có $SD = \begin{pmatrix} 1 & 2 \\ 0 & 2 \end{pmatrix}$, và $SDS^{-1} = A$. Vậy $A$ và $D$ đồng dạng: chúng là các ma trận của cùng một toán tử trong hai cơ sở. Các cột của $S$ là các vectơ riêng $(1, 0)$ và $(1, 1)$ của $A$. Chúng gặp nhau dưới góc 45 độ, và đây là nguyên nhân của mọi khác biệt dưới đây.

## Tính đồng dạng unita

Trên một không gian có độ dài và góc, các cơ sở tự nhiên là các cơ sở trực chuẩn. Một phép đổi từ một cơ sở trực chuẩn sang một cơ sở trực chuẩn khác là một ma trận unita (@def:cip-unitary).

::: definition def:usim-unitary-similarity (Tính đồng dạng unita) {lean="none: Mathlib không đặt tên cho tính đồng dạng unita"}
Hai ma trận $A$ và $B$ trong $M_n$ là **đồng dạng unita** khi $B = U^*AU$ với một ma trận unita $U$ nào đó. Quan hệ này là **tính đồng dạng unita**.
:::

Quan hệ này là một quan hệ tương đương, vì $U^{-1} = U^*$ và tích của các ma trận unita là unita. Các ma trận đồng dạng unita thì đồng dạng, nên chúng có cùng các trị riêng với cùng các bội. Chúng còn có chung mỗi số mà chuyển vị liên hợp nhìn thấy được. Nếu $B = U^*AU$ thì $B^* = U^*A^*U$, nên
$$ \operatorname{tr} B^*B = \operatorname{tr} U^*A^*AU = \operatorname{tr} A^*A . $$ {#eq:usim-frobenius-invariant}
Vế trái là $\lVert B \rVert_F^2$, tổng các bình phương môđun của các phần tử. Vậy chuẩn Frobenius không đổi qua tính đồng dạng unita. Với cặp ma trận của ta, $\lVert D \rVert_F^2 = 1 + 4 = 5$ và $\lVert A \rVert_F^2 = 1 + 1 + 4 = 6$. Hai số này khác nhau, nên $A$ và $D$ không đồng dạng unita.

@fig:usim-opening cho thấy cùng sự kiện đó. Các trị riêng của $A^*A$ là $\sigma_1^2$ và $\sigma_2^2$ (@cor:spec-svd), nên $\lVert A \rVert_F^2 = \operatorname{tr} A^*A = \sigma_1^2 + \sigma_2^2$. Các giá trị kỳ dị là các bán trục của ảnh của đường tròn đơn vị. Với $D$ chúng là 2 và 1. Với $A$, ma trận $A^*A = \begin{pmatrix} 1 & 1 \\ 1 & 5 \end{pmatrix}$ có các trị riêng $3 \pm \sqrt 5$. Vậy các bán trục là $\sqrt{3 + \sqrt 5} \approx 2.29$ và $\sqrt{3 - \sqrt 5} \approx 0.87$. Một phép đổi cơ sở unita dịch chuyển hình elip bằng một phép quay hoặc một phép phản xạ, và nó không thể thay đổi các trục của hình elip.

## Độ dài và góc thấy được gì

Cặp ma trận này đặt ra câu hỏi của chương, và của phần lớn cuốn sách. Những số nào của một ma trận chỉ thấy được qua các trị riêng của nó, và những số nào cần cả độ dài và góc? Các trị riêng là các bất biến của tính đồng dạng. Các giá trị kỳ dị, các chuẩn và các số $\langle x, Ax \rangle$ chỉ là các bất biến của tính đồng dạng unita.

Với các ma trận chuẩn tắc, hai khái niệm này gặp nhau. Theo định lý phổ phức (@thm:spec-complex), một ma trận chuẩn tắc đồng dạng unita với ma trận chéo của các trị riêng của nó. Vậy hai ma trận chuẩn tắc đồng dạng unita khi và chỉ khi chúng có cùng các trị riêng với cùng các bội. Ma trận $D$ chuẩn tắc, còn $A$ thì không. @sec:usim-schur-inequality biến hiệu số $6 - 5 = 1$ thành một số đo khoảng cách tới tính chuẩn tắc.

Với các ma trận khác, các trị riêng không đủ. @sec:usim-specht cho một danh sách đầy đủ các bất biến, và @sec:usim-numerical-range cho một hình ảnh của phần của $A$ mà các trị riêng bỏ sót. Với $D$, các số $\langle x, Dx \rangle = |x_1|^2 + 2|x_2|^2$ lấp đầy đoạn $[1, 2]$. Với $A$, chúng lấp đầy một hình elip đặc có các tiêu điểm 1 và 2 và có trục nhỏ dài $\sqrt{6 - 5} = 1$ (@prop:usim-ellipse).

::: check chk:usim-opening
1. Chỉ ra rằng $\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$ đồng dạng unita. Tìm một ma trận unita $U$.
2. $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ và $\begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$ có đồng dạng không? Chúng có đồng dạng unita không?
3. Cho $A$ đồng dạng unita với một ma trận Hermite. Chỉ ra rằng $A$ là ma trận Hermite.
:::
