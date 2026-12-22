---
title: Định lý Schur
source: content/A2-advanced-linear-algebra/09-spectral/01-spec-schur.md
source_hash: "62b7ed23"
translator: agent
reviewed_by: ""
---

Chương 4 đã đưa mọi toán tử phức về dạng tam giác trên (@thm:inv-triangularization), nhưng cơ sở mà nó cho có thể còn rất xa mới trực chuẩn. Trên một không gian tích trong ta muốn có dạng tam giác trong một cơ sở trực chuẩn. Khi đó phép đổi cơ sở là một ma trận unita, giữ nguyên độ dài và góc. Năm 1909 Issai Schur chỉ ra rằng ta luôn có được cả hai điều đó [@schur1909].

## Định lý

::: definition def:spec-schur-form (Dạng Schur)
Cho $A$ là một ma trận phức cỡ $n \times n$. Một **dạng Schur** của $A$ là một ma trận tam giác trên $T$ với $A = QTQ^*$ cho một ma trận unita $Q$ nào đó. Phân tích $A = QTQ^*$ là một [phân tích Schur]{.idx} của $A$.
:::

::: lean def:spec-schur-form
:::

Đường chéo của một dạng Schur chứa các trị riêng của $A$, mỗi trị riêng xuất hiện số lần bằng bội đại số của nó, vì $T$ đồng dạng với $A$.

::: theorem thm:spec-schur (Định lý Schur)
Cho $T$ là một toán tử trên một không gian tích trong phức hữu hạn chiều $V$. Khi đó $V$ có một cơ sở trực chuẩn trong đó ma trận của $T$ là tam giác trên. Mọi ma trận phức vuông đều có một dạng Schur.
:::

::: proof
Theo @thm:inv-triangularization, $V$ có một cơ sở $v_1, \dots, v_n$ trong đó ma trận của $T$ là tam giác trên. Điều này có nghĩa là mỗi không gian con $V_j = \operatorname{span}(v_1, \dots, v_j)$ bất biến dưới $T$. Áp dụng quá trình Gram-Schmidt (@alg:cip-gram-schmidt) cho $v_1, \dots, v_n$. Nó cho một cơ sở trực chuẩn $e_1, \dots, e_n$ với $\operatorname{span}(e_1, \dots, e_j) = V_j$ với mỗi $j$. Khi đó $Te_j$ nằm trong $TV_j \subseteq V_j$, nên $Te_j$ là một tổ hợp của $e_1, \dots, e_j$. Do đó ma trận của $T$ trong cơ sở $e$ là tam giác trên. Với một ma trận $A$, lấy $T$ là ánh xạ $x \mapsto Ax$ của $\mathbb{C}^n$, và cho $Q$ có các cột $e_1, \dots, e_n$. Khi đó $Q$ là unita và $Q^*AQ$ là tam giác trên.
:::

::: lean thm:spec-schur
:::

Chứng minh chỉ dùng cờ $V_1 \subset \dots \subset V_n$ của @def:inv-flag. Quá trình Gram-Schmidt giữ nguyên mỗi không gian con của cờ, và một cờ bất biến cho một ma trận tam giác trong mọi cơ sở khớp với nó.

::: example ex:spec-schur-2 (Một dạng Schur cấp 2)
Cho $A = \begin{pmatrix} 1 & 1 \\ -1 & 3 \end{pmatrix}$. Đa thức đặc trưng của nó là $\lambda^2 - 4\lambda + 4 = (\lambda - 2)^2$, và $A - 2I = \begin{pmatrix} -1 & 1 \\ -1 & 1 \end{pmatrix}$ có vectơ riêng $(1, 1)$. Đặt $q_1 = (1, 1)/\sqrt2$ và bổ sung nó bằng $q_2 = (-1, 1)/\sqrt2$. Khi đó $Aq_1 = 2q_1$, $Aq_2 = (0, 4)/\sqrt2$, và
$$ Q^*AQ = \begin{pmatrix} \langle q_1, Aq_1 \rangle & \langle q_1, Aq_2 \rangle \\ \langle q_2, Aq_1 \rangle & \langle q_2, Aq_2 \rangle \end{pmatrix} = \begin{pmatrix} 2 & 2 \\ 0 & 2 \end{pmatrix} . $$
Ma trận $A$ không chéo hóa được, nhưng nó vẫn có một dạng Schur.
:::

Với một ma trận cấp 2 đây là toàn bộ phương pháp: lấy một vectơ riêng đơn vị và bổ sung nó thành một cơ sở trực chuẩn. Với các ma trận lớn hơn, chứng minh lặp lại bước này. Lấy một vectơ riêng đơn vị $q_1$, bổ sung nó thành một ma trận unita $Q_1$, và được $Q_1^*AQ_1 = \begin{pmatrix} \lambda_1 & * \\ 0 & A_1 \end{pmatrix}$. Sau đó tiếp tục với khối $A_1$ cấp $n - 1$.

## Dạng Schur giữ lại những gì

Một phép đổi cơ sở unita giữ nguyên chuẩn Frobenius. Vì $\lVert A \rVert_F^2 = \operatorname{tr}(A^*A)$ và $(QTQ^*)^*(QTQ^*) = QT^*TQ^*$, các ma trận $A$ và $T$ có cùng vết của $A^*A$. Vậy
$$ \lVert A \rVert_F^2 = \sum_{j} |\lambda_j|^2 + \sum_{j < k} |t_{jk}|^2 . $$ {#eq:spec-schur-norm}
Đường chéo chứa các trị riêng, còn phần phía trên đường chéo đo xem $A$ cách một ma trận chéo bao xa trong một cơ sở trực chuẩn. @fig:spec-schur cho thấy một ma trận ngẫu nhiên và dạng Schur của nó.

::: figure fig:spec-schur {fig=a2-spec-schur width=0.9}
Một ma trận phức ngẫu nhiên $A$ cấp 6 và dạng Schur $T$ của nó. Độ đậm của một ô cho biết môđun của phần tử, trên cùng một thang cho cả hai. Các ô dưới đường chéo của $T$ bằng không, và đường chéo (viền đậm) chứa các trị riêng, từ môđun lớn nhất đến nhỏ nhất. Tổng các bình phương môđun như nhau trong cả hai lưới.
:::

Thuật toán QR của đại số tuyến tính số tính các dạng Schur, và các chương trình tìm trị riêng dùng nó. C1 nghiên cứu thuật toán này. Một ma trận thực có các trị riêng thực có một dạng Schur thực với $Q$ trực giao, theo cùng chứng minh trên $\mathbb{R}$. Một ma trận thực có trị riêng nằm ngoài trục thực thì hoàn toàn không có dạng tam giác thực. @sec:spec-real-normal xét trường hợp này cho các ma trận chuẩn tắc.

::: check chk:spec-schur
Tìm một dạng Schur của $A = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$.
:::
