---
title: "Ngưỡng hóa các giá trị kỳ dị"
source: content/C5-data-analysis/12-matrix-completion/03-mcp-svt.md
source_hash: "7eeda694"
translator: agent
reviewed_by: ""
---

Ngưỡng mềm $S_\lambda$ của @def:prox-soft-thresholding là toán tử gần kề của $\lambda$ nhân chuẩn 1. Chuẩn hạt nhân là chuẩn 1 của các giá trị kỳ dị, và toán tử gần kề của nó ngưỡng hóa mềm các giá trị này. Ta đồng nhất $\mathbb{R}^{m \times n}$ với $\mathbb{R}^{mn}$, để chuẩn Frobenius là chuẩn Euclid và toán tử gần kề của @def:prox-operator áp dụng được cho ma trận.

## Toán tử

::: definition def:mcp-svt (Ngưỡng hóa giá trị kỳ dị)
Cho $A = U \operatorname{diag}(\sigma_1, \dots, \sigma_\nu) V^{\mathsf T}$ là một SVD và $\lambda \ge 0$. **Ngưỡng hóa giá trị kỳ dị** của $A$ tại $\lambda$, hay **SVT**, là
$$ \mathcal{D}_\lambda(A) = U \operatorname{diag}\big( S_\lambda(\sigma_1), \dots, S_\lambda(\sigma_\nu) \big) V^{\mathsf T} , \qquad S_\lambda(\sigma) = \max(\sigma - \lambda, 0) . $$
:::

::: lean def:mcp-svt
:::

Nếu $\sigma_i = \sigma_{i+1}$ thì SVD không duy nhất, nhưng cả hai giá trị dịch đi cùng một lượng, nên $\mathcal{D}_\lambda(A)$ không phụ thuộc vào cách chọn. Hạng của nó là số các $\sigma_i$ lớn hơn $\lambda$, và $\mathcal{D}_\lambda(A) = 0$ khi $\lambda \ge \lVert A \rVert_2$.

::: theorem thm:mcp-svt (Toán tử gần kề của chuẩn hạt nhân) {lean="none: Mathlib không có phân tích giá trị kỳ dị của ma trận chữ nhật, nên không có phép lấy ngưỡng giá trị kỳ dị và chuẩn hạt nhân"}
Cho $A \in \mathbb{R}^{m \times n}$ và $\lambda > 0$. Khi đó $\mathcal{D}_\lambda(A)$ là điểm cực tiểu duy nhất của
$$ \tfrac12 \lVert A - Z \rVert_F^2 + \lambda \lVert Z \rVert_* $$ {#eq:mcp-prox}
theo $Z \in \mathbb{R}^{m \times n}$. Vậy $\mathcal{D}_\lambda = \operatorname{prox}_{\lambda \lVert \cdot \rVert_*}$.
:::

::: proof
Chuẩn hạt nhân là một chuẩn, nên nó lồi và liên tục, và @prop:prox-well-defined cho đúng một điểm cực tiểu. Theo @prop:prox-characterization, $Z$ là điểm cực tiểu khi và chỉ khi $(A - Z) / \lambda \in \partial \lVert Z \rVert_*$. Tách SVD của $A$ thành các số hạng có $\sigma_i > \lambda$, gom lại trong $U_0 \Sigma_0 V_0^{\mathsf T}$, và các số hạng còn lại $U_1 \Sigma_1 V_1^{\mathsf T}$. Khi đó $Z = \mathcal{D}_\lambda(A) = U_0 (\Sigma_0 - \lambda I) V_0^{\mathsf T}$ là một SVD rút gọn của $Z$, và
$$ A - Z = \lambda U_0 V_0^{\mathsf T} + U_1 \Sigma_1 V_1^{\mathsf T} = \lambda \big( U_0 V_0^{\mathsf T} + W \big) , \qquad W = \lambda^{-1} U_1 \Sigma_1 V_1^{\mathsf T} . $$
Các cột của $U_0$ trực giao với các cột của $U_1$, và các cột của $V_0$ trực giao với các cột của $V_1$, nên $U_0^{\mathsf T} W = 0$ và $W V_0 = 0$. Các giá trị kỳ dị của $W$ là các $\sigma_i / \lambda \le 1$ của nhóm thứ hai, nên $\lVert W \rVert_2 \le 1$. Theo @thm:mcp-subdifferential, $(A - Z) / \lambda \in \partial \lVert Z \rVert_*$.
:::

::: algorithm alg:mcp-svt (Ngưỡng hóa giá trị kỳ dị)
Đầu vào: một ma trận $A \in \mathbb{R}^{m \times n}$ với $n \le m$, và $\lambda \ge 0$.
1. tính các trị riêng $\sigma_i^2$ và các vectơ riêng trực chuẩn $v_i$ của $A^{\mathsf T} A$
2. $w_i \leftarrow \max(\sigma_i - \lambda, 0) / \sigma_i$, và $w_i \leftarrow 0$ khi $\sigma_i = 0$
3. trả về $Z = A \big( \sum_i w_i v_i v_i^{\mathsf T} \big)$, hạng của nó $\#\{ i : \sigma_i > \lambda \}$ và $\lVert Z \rVert_* = \sum_i \max(\sigma_i - \lambda, 0)$
:::

Vì $A v_i = \sigma_i u_i$, bước 3 cho $\sum_i (\sigma_i - \lambda)_+ u_i v_i^{\mathsf T}$. Hàm `SVT` của gói `complete` làm theo thuật toán này, với bộ giải trị riêng đối xứng của Chương 10. Với các chữ số $n = 64$, nên bài toán trị riêng nhỏ ngay cả khi $m = 1797$. Khi bình phương các giá trị kỳ dị, các $\sigma_i$ nhỏ bị mất do làm tròn, nhưng dù sao chúng cũng bị đặt bằng không.

## Ngưỡng cứng

Ngưỡng cứng $H_\tau(A)$ giữ các số hạng của SVD có $\sigma_i > \tau$ và bỏ các số hạng còn lại. Nó giải một bài toán có hạng thay cho chuẩn hạt nhân:
$$ H_\tau(A) \in \operatorname*{arg\,min}_Z \ \tfrac12 \lVert A - Z \rVert_F^2 + \tfrac{\tau^2}{2} \operatorname{rank} Z . $$
Trong các $Z$ có hạng $k$, tốt nhất là $A_k$, với giá trị $\frac12 \sum_{j > k} \sigma_j^2 + \frac12 \tau^2 k$, theo @thm:eym-mirsky-approximation. Đi từ $k$ lên $k + 1$ làm giá trị thay đổi một lượng $\frac12 (\tau^2 - \sigma_{k+1}^2)$, lượng này âm đúng khi $\sigma_{k+1} > \tau$. Vậy $k$ tốt nhất là số các $\sigma_i$ lớn hơn $\tau$. Ngưỡng cứng giữ nguyên các giá trị kỳ dị lớn nhưng nhảy khi một $\sigma_i$ vượt qua $\tau$. Ngưỡng mềm thay đổi liên tục theo $A$, và co mỗi giá trị được giữ lại một lượng $\lambda$.

@fig:mcp-svt cho thấy cả hai trên các chữ số của @sec:mcp-opening tại $f = \frac12$. Ma trận là các chữ số đã quy tâm với số không ở các phần tử bị ẩn, và $\lambda = 105.90$, tham số phạt thứ ba của đường đi theo tham số phạt trong @sec:mcp-soft-impute. Trong 64 giá trị kỳ dị, từ $\sigma_1 = 308.75$ trở xuống, có 33 giá trị vượt quá $\lambda$.

::: figure fig:mcp-svt {fig=c5-mcp-svt width=0.9}
Các giá trị kỳ dị của các chữ số đã quy tâm với các phần tử bị ẩn đặt bằng không tại $f = \frac12$ (chấm rỗng), kết quả ngưỡng cứng và kết quả ngưỡng mềm của chúng tại $\lambda = 105.90$ (nét đứt).
:::

::: check chk:mcp-svt
1. Hãy tìm $\mathcal{D}_1(A)$ và $H_1(A)$ với $A = \operatorname{diag}(3, \frac12)$.
2. Với những $\lambda$ nào thì $\mathcal{D}_\lambda(A) = 0$?
3. Vì sao @thm:mcp-svt cần tập thứ hai của @thm:mcp-subdifferential chứ không chỉ tập thứ nhất?
:::
