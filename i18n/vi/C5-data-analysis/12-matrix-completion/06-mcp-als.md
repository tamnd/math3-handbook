---
title: "Bình phương tối thiểu luân phiên"
source: content/C5-data-analysis/12-matrix-completion/06-mcp-als.md
source_hash: "3b8b23ec"
translator: agent
reviewed_by: ""
---

Soft-impute cần một SVD ở mỗi bước, và nó lưu toàn bộ ma trận $Z$. Một dịch vụ phim có hàng triệu người dùng, và như vậy là quá nhiều. Một ma trận hạng $k$ có dạng $U V^{\mathsf T}$, và các nhân tử chỉ chứa $(m + n) k$ số. Dạng biến phân @eq:mcp-variational cho ta biết nên đặt số hạng phạt nào lên chúng.

## Hàm mục tiêu

::: definition def:mcp-als (Bình phương tối thiểu luân phiên)
Cho $Y$, $\Omega$ và $\lambda > 0$ như trong @eq:mcp-objective, và $k \ge 1$. Với $U \in \mathbb{R}^{m \times k}$ và $V \in \mathbb{R}^{n \times k}$, đặt
$$ F(U, V) = \tfrac12 \lVert P_\Omega(Y - U V^{\mathsf T}) \rVert_F^2 + \tfrac{\lambda}{2} \big( \lVert U \rVert_F^2 + \lVert V \rVert_F^2 \big) . $$ {#eq:mcp-als}
**Bình phương tối thiểu luân phiên**, hay **ALS**, bắt đầu từ $V_0$ và lặp lại: $U_{t+1}$ cực tiểu hóa $F(\cdot, V_t)$, rồi $V_{t+1}$ cực tiểu hóa $F(U_{t+1}, \cdot)$.
:::

::: lean def:mcp-als
:::

Với $V$ cố định, hàm $F(U, V)$ là một tổng theo các hàng của $U$. Đặt $\Omega_i = \{ j : (i, j) \in \Omega \}$, cho $V_i$ chứa các hàng $j \in \Omega_i$ của $V$, và cho $y_i$ chứa các phần tử $Y_{ij}$, $j \in \Omega_i$.

::: proposition prop:mcp-als-ridge (Mỗi hàng là một hồi quy ridge)
Với $V$ cố định, điểm cực tiểu của $F(\cdot, V)$ là duy nhất, và hàng $i$ của nó là
$$ u_i = (V_i^{\mathsf T} V_i + \lambda I)^{-1} V_i^{\mathsf T} y_i , $$
tức hồi quy ridge của $y_i$ theo các hàng của $V_i$ với tham số phạt $\lambda$. Điều tương tự đúng cho $V$ khi $U$ cố định, với các cột của $Y$ thay cho các hàng.
:::

::: lean prop:mcp-als-ridge
:::

Chứng minh là @exr:mcp-als-ridge. Hồi quy ridge là @prop:ols-ridge-svd của P2, và Chương 4 của tập này nghiên cứu nó. Một hàng không có mẫu nào nhận $u_i = 0$.

::: algorithm alg:mcp-als (Bình phương tối thiểu luân phiên)
Đầu vào: $Y$ và mặt nạ của $\Omega$, $k$, $\lambda > 0$, một điểm xuất phát $V_0 \in \mathbb{R}^{n \times k}$ và số bước $T$.
1. lặp lại $T$ lần:
2. với mỗi hàng $i$: giải $(V_i^{\mathsf T} V_i + \lambda I) u_i = V_i^{\mathsf T} y_i$ bằng phân tích Cholesky
3. với mỗi cột $j$: giải $(U_j^{\mathsf T} U_j + \lambda I) v_j = U_j^{\mathsf T} y^j$, với $U_j$ là các hàng $i$ của $U$ có $(i, j) \in \Omega$ và $y^j$ là các phần tử quan sát được của cột $j$
4. trả về $U$ và $V$, cùng dự đoán $U V^{\mathsf T}$
:::

Một bước tốn khoảng $|\Omega| k^2 + (m + n) k^3$ phép toán. Các hàng độc lập với nhau, nên công việc có thể chia cho nhiều máy. Hàm `ALS` của gói `complete` làm theo thuật toán này, và `RidgeRows` thực hiện bước 2.

## Liên hệ với chuẩn hạt nhân

::: theorem thm:mcp-als-descent (ALS làm giảm hàm mục tiêu)
Cho $f$ là @eq:mcp-objective với cùng $\lambda$. Khi đó:

1. $F(U_{t+1}, V_{t+1}) \le F(U_{t+1}, V_t) \le F(U_t, V_t)$ với mỗi $t \ge 1$, trong đó $U_t$ và $V_t$ là các nhân tử sau vòng $t$ từ điểm xuất phát $V_0$, nên $F(U_t, V_t)$ hội tụ;
2. $F(U, V) \ge f(U V^{\mathsf T}) \ge f^*$ với mọi $U$ và $V$;
3. nếu một điểm cực tiểu $\hat Z$ của $f$ có $\operatorname{rank} \hat Z \le k$, thì giá trị nhỏ nhất của $F$ là $f^*$, và các nhân tử của $\hat Z$ trong @thm:mcp-variational đạt giá trị đó.
:::

::: proof
Phần 1: mỗi nửa bước cực tiểu hóa $F$ theo một nhân tử khi nhân tử kia cố định, nên nó không làm tăng $F$, và $F \ge 0$. Phần 2: chứng minh của @thm:mcp-variational cho thấy $\lVert U V^{\mathsf T} \rVert_* \le \frac12 (\lVert U \rVert_F^2 + \lVert V \rVert_F^2)$ với mọi $U$ và $V$, nên $F(U, V) \ge f(U V^{\mathsf T})$. Phần 3: với $U = [U_z \Sigma^{1/2}, 0]$ và $V = [V_z \Sigma^{1/2}, 0]$ lấy từ SVD của $\hat Z$, đẳng thức xảy ra trong @eq:mcp-variational, nên $F(U, V) = f(\hat Z) = f^*$.
:::

::: lean thm:mcp-als-descent
:::

Vậy khi $k$ ít nhất bằng hạng của nghiệm, bài toán theo các nhân tử có cùng giá trị nhỏ nhất với bài toán lồi. Nhưng $F$ không lồi, và ALS có thể dừng tại một điểm không phải điểm cực tiểu. Ge, Lee và Ma nghiên cứu một ma trận đối xứng $d \times d$ là $M = Z Z^{\mathsf T}$ có hạng $r$ và số điều kiện $\kappa$, với tính phi kết hợp $\mu$. Họ khớp $U U^{\mathsf T}$ với các mẫu, với $U$ có $r$ cột và một số hạng phạt trên các hàng của $U$ có chuẩn lớn. Mỗi phần tử được quan sát độc lập với một xác suất $p$ cỡ một đa thức theo $\mu$, $r$ và $\kappa$ nhân với $\log^2 d / d$. Họ chứng minh rằng khi đó, với xác suất cao, mọi cực tiểu địa phương đều là cực tiểu toàn cục [@ge2016]. Vậy các phương pháp địa phương không bị mắc kẹt ở đó, dù không có gì trong chương này chứng minh điều đó cho $F$.

@fig:mcp-als chạy ALS trên các chữ số đã quy tâm tại $f = \frac12$ và $\lambda_3 = 105.90$, nơi soft-impute cho một nghiệm hạng 16 và $f^* = 406745.80$. 20 điểm xuất phát $V_0$ chứa các số theo phân phối chuẩn tắc của các hạt giống 1 đến 20. Với $k = 12$ mọi lần chạy đều dừng tại khoảng cách $F - f^*$ gần 362.7: các nhân tử có quá ít cột cho nghiệm hạng 16. Với $k = 16$ khoảng cách sau 100 bước nằm giữa khoảng $10^{-7}$ và $2.9$, vì một số lần chạy ở lâu hơn trên một vùng phẳng. Với $k = 20$ nó nằm giữa $3.6 \times 10^{-3}$ và $8.7 \times 10^{-3}$.

::: figure fig:mcp-als {fig=c5-mcp-als width=0.85}
Khoảng cách $F(U_t, V_t) - f^*$ của bình phương tối thiểu luân phiên trên các chữ số đã quy tâm tại $f = \frac12$ và $\lambda = 105.90$, với $k = 12$, 16 và 20 cột, mỗi trường hợp từ 20 điểm xuất phát ngẫu nhiên, trên thang lôgarit.
:::

::: check chk:mcp-als
1. Với $V$ cố định, $u_i$ bằng bao nhiêu khi hàng $i$ không có mẫu nào?
2. Hãy chứng minh từ @eq:mcp-variational rằng $F(U, V) \ge f(U V^{\mathsf T})$.
3. Các nhân tử của các chữ số chứa bao nhiêu số khi $k = 16$, so với 115008 phần tử?
:::
