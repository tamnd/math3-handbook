---
title: Các toán tử giao hoán
source: content/A2-advanced-linear-algebra/04-invariant-subspaces/06-inv-commuting.md
source_hash: "132f8158"
translator: agent
reviewed_by: ""
---

Hai toán tử $S$ và $T$ trên $V$ giao hoán khi $ST = TS$. Các đa thức của cùng một toán tử giao hoán với nhau, và trong cơ học lượng tử hai đại lượng có thể được đo cùng lúc đúng khi các toán tử của chúng giao hoán. Mục này chỉ ra rằng các toán tử giao hoán có chung các không gian con bất biến, rồi có chung vectơ riêng và chung cơ sở tam giác.

::: proposition prop:inv-commuting-eigenspaces (Các toán tử giao hoán giữ không gian con của nhau)
Cho $ST = TS$. Khi đó $\ker S$, $\operatorname{im} S$ và mỗi không gian riêng của $S$ đều bất biến dưới $T$.
:::

::: proof
Nếu $Su = 0$ thì $S(Tu) = T(Su) = T0 = 0$, nên $Tu$ thuộc $\ker S$. Nếu $v = Sx$ thì $Tv = TSx = S(Tx)$ thuộc $\operatorname{im} S$. Không gian riêng của $S$ ứng với $\lambda$ là $\ker(S - \lambda I)$, và $S - \lambda I$ giao hoán với $T$. Vậy phần đầu áp dụng được cho nó.
:::

::: lean prop:inv-commuting-eigenspaces
:::

@fig:inv-commuting-eigenspaces cho thấy một ví dụ: một không gian riêng của $A$ là một mặt phẳng, được một ma trận $B$ với $AB = BA$ đưa vào chính nó.

::: figure fig:inv-commuting-eigenspaces {fig=a2-inv-commuting-eigenspaces width=0.6}
$A = \operatorname{diag}(1, 1, 2)$ có không gian riêng $E$, là mặt phẳng $z = 0$, ứng với trị riêng $1$. Một ma trận $B$ giao hoán với $A$ biến mỗi vectơ $u$ của $E$ thành một vectơ $Bu$ của $E$. Ở đây $B$ quay mặt phẳng một góc $60^\circ$ và kéo giãn trục $z$ theo hệ số $\tfrac{3}{2}$.
:::

::: proposition prop:inv-common-eigenvector (Một vectơ riêng chung) {lean="none: Mathlib có các không gian riêng suy rộng chung của các toán tử giao hoán, nhưng không có một vectơ riêng chung của hai toán tử giao hoán có đa thức đặc trưng tách"}
Cho $V \neq \{0\}$ hữu hạn chiều trên $F$, và cho $S$ và $T$ là các toán tử giao hoán trên $V$ có đa thức đặc trưng tách thành các nhân tử bậc nhất trên $F$. Khi đó $S$ và $T$ có một vectơ riêng chung. Trên $\mathbb{C}$ điều này đúng với mọi cặp toán tử giao hoán.
:::

::: proof
Đa thức đặc trưng của $S$ có một nghiệm $\lambda$ thuộc $F$, nên không gian riêng $E$ của $S$ ứng với $\lambda$ khác $\{0\}$. Theo @prop:inv-commuting-eigenspaces nó bất biến dưới $T$. Theo @cor:inv-charpoly-factors đa thức đặc trưng của $T|_E$ chia hết đa thức đặc trưng của $T$, nên nó tách thành các nhân tử bậc nhất, và $T|_E$ có một vectơ riêng $v$ trong $E$. Khi đó $Tv = \mu v$, và $Sv = \lambda v$ vì $v$ thuộc $E$.
:::

::: proposition prop:inv-simultaneous-triangular (Tam giác hóa đồng thời) {lean="none: phát biểu dùng toán tử tam giác hóa được, mà Mathlib không có"}
Cho $S$ và $T$ là các toán tử giao hoán trên một không gian $V$ với $1 \leq \dim V < \infty$, và cho đa thức đặc trưng của chúng tách thành các nhân tử bậc nhất trên $F$. Khi đó có một cơ sở của $V$ cho cả $S$ và $T$ các ma trận tam giác trên.
:::

::: proof
Làm theo chứng minh của @thm:inv-triangularization, với một vectơ riêng chung $v_1$ từ @prop:inv-common-eigenvector. Đường thẳng $U = \operatorname{span}(v_1)$ bất biến dưới cả hai. Các toán tử thương giao hoán, vì $(S/U)(T/U)(v + U) = STv + U = TSv + U = (T/U)(S/U)(v + U)$. Đa thức đặc trưng của chúng tách thành các nhân tử bậc nhất, theo @cor:inv-charpoly-factors. Vậy theo quy nạp có một cơ sở $c_2, \dots, c_n$ của $V/U$ làm cho cả hai đều tam giác. Nâng nó lên thành $v_2, \dots, v_n$ như trong chứng minh đó.
:::

Với các toán tử chéo hóa được, ta có thể nói nhiều hơn. Trước hết, phép thu hẹp giữ tính chéo hóa được.

::: lemma lem:inv-restriction-diagonalizable (Thu hẹp của toán tử chéo hóa được) {lean="none: Mathlib có thu hẹp của một toán tử nửa đơn, nhưng không có toán tử chéo hóa được theo nghĩa có một cơ sở gồm các vectơ riêng"}
Cho $T$ chéo hóa được trên một $V$ hữu hạn chiều, và cho $U$ bất biến dưới $T$. Khi đó $T|_U$ chéo hóa được.
:::

::: proof
Gọi $\mu_1, \dots, \mu_r$ là các trị riêng phân biệt của $T$, với các không gian riêng $E_1, \dots, E_r$, nên $V = E_1 \oplus \dots \oplus E_r$ theo @ex:inv-eigenspace-sum. Lấy $u$ thuộc $U$ và viết $u = x_1 + \dots + x_r$ với $x_l$ thuộc $E_l$. Cố định $i$, và áp dụng tích của các toán tử $T - \mu_l I$ với mọi $l \neq i$. Tích này biến $x_l$ thành $0$ với $l \neq i$, và biến $x_i$ thành $c_i x_i$, trong đó $c_i$ là tích của các số $\mu_i - \mu_l$ với $l \neq i$. Vậy ảnh của $u$ là $c_i x_i$. Không gian con $U$ bất biến dưới mỗi $T - \mu_l I$ theo @prop:inv-sum-intersection, nên cũng bất biến dưới tích của chúng, và $c_i x_i$ thuộc $U$. Vì $c_i \neq 0$ nên $x_i$ thuộc $U$. Do đó $U = (U \cap E_1) + \dots + (U \cap E_r)$, và tổng này là trực tiếp theo phép thử 2 của @thm:inv-direct-sum-many. Một cơ sở của mỗi $U \cap E_l$ gồm các vectơ riêng, và ghép các cơ sở này lại ta được một cơ sở của $U$ gồm các vectơ riêng của $T|_U$.
:::

::: theorem thm:inv-simultaneous-diagonal (Chéo hóa đồng thời) {lean="none: Mathlib không có toán tử chéo hóa được theo nghĩa có một cơ sở gồm các vectơ riêng, nên không có cơ sở vectơ riêng chung của hai toán tử như vậy"}
Cho $S$ và $T$ là các toán tử chéo hóa được trên một không gian hữu hạn chiều $V$. Có một cơ sở của $V$ gồm các vectơ riêng của cả $S$ và $T$ đúng khi $ST = TS$.
:::

::: proof
Nếu một cơ sở cho cả hai các ma trận chéo, thì các ma trận này giao hoán, nên $ST = TS$. Bây giờ cho $ST = TS$, và cho $V = E_1 \oplus \dots \oplus E_r$ là phép tách thành các không gian riêng của $S$. Mỗi $E_l$ bất biến dưới $T$ theo @prop:inv-commuting-eigenspaces. Theo @lem:inv-restriction-diagonalizable, $E_l$ có một cơ sở gồm các vectơ riêng của $T$. Mỗi vectơ đó cũng là một vectơ riêng của $S$, vì nó nằm trong $E_l$. Theo phép thử 5 của @thm:inv-direct-sum-many, ghép các cơ sở này lại ta được một cơ sở của $V$.
:::

::: example ex:inv-commuting-pair (Hai ma trận giao hoán)
Cho $S = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ và $T = \begin{bmatrix} a & b \\ b & a \end{bmatrix}$. Cả hai tích $ST$ và $TS$ đều bằng $\begin{bmatrix} b & a \\ a & b \end{bmatrix}$. Các vectơ riêng $(1, 1)$ và $(1, -1)$ của $S$, với trị riêng $1$ và $-1$, cũng là vectơ riêng của $T$, với trị riêng $a + b$ và $a - b$.
:::

::: pitfall pit:inv-not-every-eigenvector (Một vectơ riêng chung, không phải mọi vectơ riêng)
Nếu $ST = TS$, một vectơ riêng của $S$ không nhất thiết là vectơ riêng của $T$. Ma trận đơn vị $I$ giao hoán với mọi $T$, và mọi vectơ khác không đều là vectơ riêng của $I$. Các mệnh đề cho một vectơ riêng chung, hay một cơ sở chung, chứ không hơn. Chứng minh của @thm:inv-simultaneous-diagonal phải chọn cơ sở bên trong mỗi không gian riêng của $S$ một cách cẩn thận.
:::

Các kết quả mở rộng cho mọi họ toán tử giao hoán từng đôi một (@exr:inv-common-eigenvector-family). Chương 9 thêm một tích trong và làm cho cơ sở chung trở thành trực chuẩn.

::: check chk:inv-commuting
Những ma trận $T$ cỡ $2 \times 2$ nào giao hoán với $S = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$? Dùng @prop:inv-commuting-eigenspaces.
:::
