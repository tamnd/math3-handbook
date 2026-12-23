---
title: Nửa đơn cộng lũy linh
source: content/A2-advanced-linear-algebra/05-polynomials-of-operators/07-minp-jordan-chevalley.md
source_hash: "b3b6b6e2"
translator: agent
reviewed_by: ""
---

Phép trượt $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ bằng $I + N$ với $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$: một phần chéo hóa được và một phần lũy linh giao hoán với nhau. Mục này chỉ ra rằng mọi toán tử phức đều tách được theo cách này, và chỉ theo một cách.

::: definition def:minp-semisimple (Toán tử nửa đơn)
Một toán tử $S$ trên một không gian hữu hạn chiều trên $F$ là một **toán tử nửa đơn** khi đa thức tối tiểu của nó là tích của các đa thức bất khả quy chuẩn hóa phân biệt trên $F$.
:::

::: lean def:minp-semisimple
:::

Trên $\mathbb{C}$ các đa thức bất khả quy có bậc $1$, nên theo @thm:minp-diagonalizable một toán tử trên một không gian phức là nửa đơn đúng khi nó chéo hóa được. Trên $\mathbb{R}$, phép quay một góc vuông là nửa đơn, với $m = x^2 + 1$, nhưng nó không chéo hóa được. Một ma trận thực là nửa đơn đúng khi nó chéo hóa được trên $\mathbb{C}$ (@exr:minp-semisimple-real). Tên gọi này đến từ lý thuyết môđun trong Chương 7: một toán tử là nửa đơn đúng khi mỗi không gian con bất biến có một phần bù bất biến.

::: theorem thm:minp-jordan-chevalley (Phân tích Jordan-Chevalley) {lean="none: Mathlib có phân tích Jordan-Chevalley với S nửa đơn trên một trường hoàn thiện, nhưng không có dạng với S chéo hóa được khi đa thức đặc trưng tách"}
Cho $T$ là một toán tử trên một không gian hữu hạn chiều $V$ trên $F$ có đa thức đặc trưng tách thành các nhân tử bậc nhất trên $F$. Có duy nhất các toán tử $S$ và $N$ với

1. $T = S + N$;
2. $S$ chéo hóa được và $N$ lũy linh;
3. $SN = NS$.

Cả $S$ và $N$ đều là đa thức của $T$.
:::

::: proof
Sự tồn tại. Cho $m_T = (x - \lambda_1)^{e_1} \cdots (x - \lambda_k)^{e_k}$ với các $\lambda_i$ phân biệt, và gọi $V_1, \dots, V_k$ và $E_1, \dots, E_k$ là các thành phần nguyên sơ và các phép chiếu của @thm:minp-primary-decomposition. Đặt
$$ S = \lambda_1 E_1 + \dots + \lambda_k E_k, \qquad N = T - S. $$
Cả hai đều là đa thức của $T$, vì các $E_i$ cũng vậy, nên chúng giao hoán. Trên $V_i$, $S$ tác động như $\lambda_i I$. Vậy một cơ sở ghép từ các cơ sở của các $V_i$ gồm các vectơ riêng của $S$, và $S$ chéo hóa được. Trên $V_i$, $N$ tác động như $T - \lambda_i I$, và $(T - \lambda_i I)^{e_i}$ bằng không trên $V_i$. Với $e = \max e_i$, $N^e$ bằng không trên mỗi $V_i$, nên $N^e = 0$.

Sự duy nhất. Cho $T = S' + N'$ là một cặp thứ hai như vậy. Khi đó $S'$ giao hoán với $T = S' + N'$, nên nó giao hoán với mọi đa thức của $T$, nói riêng với $S$ và $N$. Tương tự $N'$ giao hoán với $S$ và $N$. Bây giờ $S - S' = N' - N$. Vế trái chéo hóa được, vì $S$ và $S'$ chéo hóa được và giao hoán, nên chúng có một cơ sở chung gồm các vectơ riêng (Chương 4, @thm:inv-simultaneous-diagonal). Vế phải lũy linh: nếu $N^a = 0$ và $N'^b = 0$, công thức nhị thức cho $N'$ và $-N$ giao hoán chỉ ra rằng $(N' - N)^{a + b} = 0$. Một toán tử chéo hóa được có trị riêng duy nhất là $0$ thì bằng $0$. Vậy $S = S'$ và $N = N'$.
:::

Cặp $(S, N)$ là **phân tích Jordan-Chevalley** của $T$, và $S$ và $N$ là phần nửa đơn và phần lũy linh của nó. Trên mỗi thành phần nguyên sơ $V_i$, phần nửa đơn co giãn theo hệ số $\lambda_i$, còn phần lũy linh làm trượt (@fig:minp-stretch-shear).

::: figure fig:minp-stretch-shear {fig=a2-minp-stretch-shear width=0.95}
Ma trận $A = \begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$, với $m_A = (x - 2)^2$, bằng $S + N$ với $S = 2I$ và $N = A - 2I$, trong đó $N^2 = 0$. Một hình vuông đơn vị và các ảnh của nó: qua $S$ (một phép co giãn hệ số $2$), qua $N$ (một ánh xạ lên đường thẳng của $(1, -1)$, với $N^2 = 0$), và qua $A = S + N$.
:::

::: example ex:minp-jordan-chevalley (Một phân tích cỡ 3 nhân 3)
Cho $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$, với $m_A = (x - 2)^2 (x - 3)$. Đẳng thức Bézout cho $(x - 2)^2$ và $x - 3$ là $(x - 2)^2 - (x - 1)(x - 3) = 1$. Vậy $E_1 = -(A - I)(A - 3I) = \operatorname{diag}(1, 1, 0)$ và $E_2 = (A - 2I)^2 = \operatorname{diag}(0, 0, 1)$. Khi đó $S = 2E_1 + 3E_2 = \operatorname{diag}(2, 2, 3)$ và $N = A - S$, ma trận chỉ có một số $1$ ở hàng $1$ và cột $2$.
:::

::: pitfall pit:minp-diagonal-part (Đường chéo không phải là phần nửa đơn)
Với một ma trận tam giác, phần đường chéo và phần phía trên đường chéo không nhất thiết giao hoán. Với $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$, đường chéo $D = \operatorname{diag}(1, 2)$ và $A - D = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ không giao hoán. Ở đây $m_A = (x - 1)(x - 2)$, nên $A$ chéo hóa được: $S = A$ và $N = 0$. Trong @ex:minp-jordan-chevalley hai phần giao hoán vì số $1$ ngoài đường chéo nằm bên trong khối của trị riêng $2$.
:::

## Hàm mũ

A1 đã tính $e^{tA}$ cho $A$ chéo hóa được (A1, @thm:exp-diagonal). Phân tích này cho nó với mọi $A$ phức. Vì $S$ và $N$ giao hoán, $e^{t(S + N)} = e^{tS} e^{tN}$, theo cùng chứng minh như với các số. Và với $N^e = 0$, chuỗi của $e^{tN}$ dừng lại:
$$ e^{tA} = e^{tS} \left( I + tN + \frac{t^2}{2!} N^2 + \dots + \frac{t^{e-1}}{(e-1)!} N^{e-1} \right). $$
Với phép trượt, $S = I$ và $N^2 = 0$, nên $e^{tA} = e^t (I + tN) = \begin{bmatrix} e^t & t e^t \\ 0 & e^t \end{bmatrix}$. Thừa số $t e^t$ là mới: nó không thể đến từ một ma trận chéo hóa được. Chương 6 viết $N$ dưới dạng đơn giản nhất của nó, một tổng các phép dịch, và đọc ra từ đó mọi nghiệm của $x' = Ax$.

::: check chk:minp-jordan-chevalley
Tìm phân tích Jordan-Chevalley của $\begin{bmatrix} 5 & 4 \\ -1 & 1 \end{bmatrix}$. Đa thức đặc trưng của nó là $(x - 3)^2$.
:::
