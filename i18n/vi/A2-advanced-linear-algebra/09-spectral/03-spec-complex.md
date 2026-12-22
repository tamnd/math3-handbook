---
title: Định lý phổ phức
source: content/A2-advanced-linear-algebra/09-spectral/03-spec-complex.md
source_hash: "7db0b48e"
translator: agent
reviewed_by: ""
---

Bây giờ ta chỉ ra rằng điều kiện $T^*T = TT^*$ của @sec:spec-normal cũng là điều kiện đủ. Chứng minh ghép định lý Schur với một sự kiện về ma trận tam giác.

## Tam giác và chuẩn tắc

::: lemma lem:spec-triangular-normal (Ma trận tam giác chuẩn tắc)
Một ma trận tam giác trên chuẩn tắc là ma trận chéo.
:::

::: proof
Cho $T = (t_{jk})$ là tam giác trên và chuẩn tắc, cấp $n$, và cho $e_1, \dots, e_n$ là cơ sở chuẩn tắc. Cột 1 của $T$ là $t_{11}e_1$, và cột 1 của $T^*$ chứa các liên hợp của hàng 1 của $T$. Theo phép kiểm tra bằng chuẩn (@prop:spec-normal-norm),
$$ |t_{11}|^2 = \lVert Te_1 \rVert^2 = \lVert T^*e_1 \rVert^2 = |t_{11}|^2 + |t_{12}|^2 + \dots + |t_{1n}|^2 . $$
Vậy $t_{12} = \dots = t_{1n} = 0$. Bây giờ cột 2 của $T$ là $t_{22}e_2$, và cùng phép so sánh cho $e_2$ cho $t_{23} = \dots = t_{2n} = 0$. Tiếp tục từng hàng một.
:::

::: lean lem:spec-triangular-normal
:::

## Định lý

::: theorem thm:spec-complex (Định lý phổ phức)
Cho $T$ là một toán tử trên một không gian tích trong phức hữu hạn chiều $V$. Các điều sau tương đương:

1. $T$ chuẩn tắc;
2. $V$ có một cơ sở trực chuẩn gồm các vectơ riêng của $T$;
3. ma trận của $T$ trong một cơ sở trực chuẩn nào đó là ma trận chéo.

Với ma trận: $A$ chuẩn tắc khi và chỉ khi $A = UDU^*$ với $U$ unita và $D$ chéo.
:::

::: proof
Các mệnh đề 2 và 3 nói cùng một điều. Mệnh đề 3 cho mệnh đề 1, như ở đầu @sec:spec-normal: trong một cơ sở trực chuẩn ma trận của $T^*$ là chuyển vị liên hợp $\overline{D}$, và $\overline{D}D = D\overline{D}$. Bây giờ cho $T$ chuẩn tắc. Theo định lý Schur (@thm:spec-schur), ma trận $A$ của $T$ trong một cơ sở trực chuẩn nào đó là tam giác trên. Trong một cơ sở trực chuẩn ma trận của $T^*$ là $A^*$, nên $A^*A = AA^*$. Theo @lem:spec-triangular-normal, $A$ là ma trận chéo.
:::

::: lean thm:spec-complex
:::

A1 đã chứng minh dạng thực của định lý này (@thm:spectral-real): một ma trận thực có một cơ sở trực chuẩn thực gồm các vectơ riêng khi và chỉ khi nó đối xứng. Một ma trận đối xứng thực là tự liên hợp, nên các trị riêng của nó là số thực. Khi đó các không gian riêng thực có số chiều đầy đủ, và định lý phức cho định lý thực.

::: example ex:spec-complex-2 (Một ma trận chuẩn tắc không Hermite cũng không unita)
Cho $T = \begin{pmatrix} 2 & i \\ i & 2 \end{pmatrix}$. Khi đó $T^* = \begin{pmatrix} 2 & -i \\ -i & 2 \end{pmatrix}$, và $T^*T = TT^* = 5I$. Vậy $T$ chuẩn tắc. Vì $T(1, 1) = (2 + i)(1, 1)$ và $T(1, -1) = (2 - i)(1, -1)$,
$$ T = UDU^*, \qquad U = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}, \qquad D = \begin{pmatrix} 2 + i & 0 \\ 0 & 2 - i \end{pmatrix} . $$
Hai trị riêng không phải số thực, nên $T$ không tự liên hợp. Chúng không có môđun 1, nên $T$ không unita.
:::

## Phân tích phổ

Cho $\lambda_1, \dots, \lambda_m$ là các trị riêng phân biệt của một toán tử chuẩn tắc $T$, với các không gian riêng $E_1, \dots, E_m$. Theo @prop:spec-normal-eigen các không gian riêng này trực giao, và theo @thm:spec-complex tổng của chúng là $V$. Cho $P_k$ là phép chiếu trực giao lên $E_k$. Khi đó
$$ T = \lambda_1P_1 + \dots + \lambda_mP_m, \qquad P_1 + \dots + P_m = I, \qquad P_jP_k = 0 \text{ với } j \neq k . $$ {#eq:spec-decomposition}
Đây là [[spectral-decomposition|phân tích phổ]] của $T$. Nó tác động lên một vectơ theo ba bước: tách $v$ thành các phần $P_kv$ trong các không gian riêng, nhân mỗi phần với trị riêng của nó, rồi cộng lại. @fig:spec-projections cho thấy ba bước này.

::: figure fig:spec-projections {fig=a2-spec-projections width=0.7}
Phân tích phổ $T = 3P_1 + P_2$ của $T = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Vectơ $v = (1.6, 0.4)$ tách thành $P_1v = (1, 1)$ trên đường thẳng riêng ứng với 3 và $P_2v = (0.6, -0.6)$ trên đường thẳng riêng ứng với 1. Vectơ tô màu $Tv = 3P_1v + P_2v = (3.6, 2.4)$ cộng các phần đã được kéo giãn.
:::

Các tích $P_jP_k = 0$ làm cho lũy thừa trở nên dễ: $T^2 = \sum \lambda_k^2P_k$, và $p(T) = \sum p(\lambda_k)P_k$ với mỗi đa thức $p$. Với một hàm $f$ bất kỳ trên các trị riêng ta có thể định nghĩa $f(T) = \sum f(\lambda_k)P_k$. @sec:spec-positive dùng $f(x) = \sqrt x$.

Giờ đây các trị riêng cho biết loại của một toán tử chuẩn tắc. Theo @eq:spec-decomposition, $T^* = \sum \overline{\lambda_k}P_k$ và $T^*T = \sum |\lambda_k|^2P_k$. Vậy một toán tử chuẩn tắc là tự liên hợp khi và chỉ khi các trị riêng của nó là số thực, phản liên hợp khi và chỉ khi chúng là số thuần ảo, và unita khi và chỉ khi chúng nằm trên đường tròn đơn vị.

## Miền giá trị số của một toán tử chuẩn tắc

Cho $T$ chuẩn tắc với một cơ sở trực chuẩn $e_1, \dots, e_n$ gồm các vectơ riêng, $Te_k = \lambda_ke_k$. Với một vectơ đơn vị $v = \sum c_ke_k$,
$$ \langle v, Tv \rangle = \sum_k |c_k|^2\lambda_k, \qquad \sum_k |c_k|^2 = 1 . $$
Đây là một trung bình của các trị riêng với các trọng số $|c_k|^2$. Vậy miền giá trị số $W(T)$ của @sec:cip-self-adjoint là đa giác lồi có các đỉnh là các trị riêng. Với một toán tử không chuẩn tắc nó lớn hơn, như @fig:spec-numerical-range cho thấy.

::: figure fig:spec-numerical-range {fig=a2-spec-numerical-range width=0.95}
Hai ma trận cấp 4 có cùng bốn trị riêng (các chấm). Bên trái: $T_1$ chuẩn tắc, và miền giá trị số của nó là đa giác có các đỉnh là các trị riêng. Bên phải: $T_2$ là tam giác trên với phần tử 0.8 phía trên đường chéo, và miền giá trị số của nó là một miền lồi lớn hơn bao quanh cùng đa giác đó (nét đứt).
:::

::: check chk:spec-complex
Ma trận $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ là chuẩn tắc. Tìm một ma trận unita $U$ và một ma trận chéo $D$ với $A = UDU^*$.
:::
