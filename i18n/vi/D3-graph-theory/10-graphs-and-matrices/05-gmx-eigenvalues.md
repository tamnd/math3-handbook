---
title: Trị riêng lớn nhất và tính đan xen
source: content/D3-graph-theory/10-graphs-and-matrices/05-gmx-eigenvalues.md
source_hash: "fd5e8e53"
translator: agent
reviewed_by: ""
---

Trị riêng lớn nhất $\lambda_1$ đo độ dày đặc của một đồ thị. Mục này chặn $\lambda_1$, đọc tính hai phía và đường kính từ phổ, và so sánh phổ của một đồ thị với phổ của các đồ thị con cảm sinh của nó.

Trong suốt mục này, $\mathbf{q}_1, \dots, \mathbf{q}_n$ là một cơ sở trực chuẩn gồm các vectơ riêng của $A$, với $A\mathbf{q}_i = \lambda_i\mathbf{q}_i$, và $R(\mathbf{x}) = \mathbf{x}^{\mathsf T}A\mathbf{x}/\mathbf{x}^{\mathsf T}\mathbf{x}$ là thương Rayleigh (@def:rayleigh-quotient). Nếu $\mathbf{x} = \sum_i c_i\mathbf{q}_i$, thì
$$ R(\mathbf{x}) = \frac{\sum_i c_i^2\lambda_i}{\sum_i c_i^2} . $$ {#eq:gmx-rayleigh-sum}
Đây là cách chứng minh @thm:rayleigh. Nó cho thấy nhiều hơn: $R(\mathbf{x}) = \lambda_1$ chỉ khi $c_i = 0$ với mọi $\lambda_i < \lambda_1$, tức là chỉ khi $\mathbf{x}$ là một vectơ riêng ứng với $\lambda_1$. Trên không gian sinh bởi $\mathbf{q}_i, \dots, \mathbf{q}_n$ ta có $R \le \lambda_i$, và trên không gian sinh bởi $\mathbf{q}_1, \dots, \mathbf{q}_i$ ta có $R \ge \lambda_i$.

## Trị riêng lớn nhất

::: theorem thm:gmx-degree-bounds (Các cận theo bậc) {lean="none: Mathlib has the Rayleigh quotient, but not its link to the largest eigenvalue of the adjacency matrix"}
Cho $G$ có bậc trung bình $\bar d = 2m/n$ và bậc lớn nhất $\Delta$. Khi đó $\bar d \le \lambda_1 \le \Delta$. Hơn nữa $\lambda_1 = \bar d$ khi và chỉ khi $G$ chính quy.
:::

::: proof
$R(\mathbf{1}) = \mathbf{1}^{\mathsf T}A\mathbf{1}/n = 2m/n$, và $\lambda_1 \ge R(\mathbf{1})$ theo @thm:rayleigh. Với cận trên, cho $A\mathbf{x} = \lambda_1\mathbf{x}$ với $\mathbf{x} \ne \mathbf{0}$, và cho $|x_v|$ là số lớn nhất trong các $|x_u|$. Khi đó
$$ \lambda_1 |x_v| = \Big| \sum_{u \sim v} x_u \Big| \le \deg(v)\, |x_v| \le \Delta |x_v| . $$
Nếu $G$ là $k$-chính quy, thì $\bar d = \Delta = k$. Nếu $\lambda_1 = \bar d = R(\mathbf{1})$, thì $\mathbf{1}$ là một vectơ riêng ứng với $\lambda_1$, nên mọi bậc $(A\mathbf{1})_v$ đều bằng $\lambda_1$.
:::

Với hình sao $K_{1,n-1}$, $\bar d < 2$ và $\Delta = n - 1$, nhưng $\lambda_1 = \sqrt{n - 1}$. Kết quả tiếp theo là định lý Perron và Frobenius cho đồ thị; A2 chứng minh nó cho mọi ma trận có các phần tử không âm. Với đồ thị, chứng minh ngắn.

::: proposition prop:gmx-perron-graph (Định lý Perron cho đồ thị) {lean="none: A2 has the Perron-Frobenius theorem, but its link to the sorted eigenvalues of a graph is long"}
Cho $G$ là một đồ thị liên thông. Khi đó:

1. $\lambda_1$ có một vectơ riêng với mọi phần tử đều dương;
2. $\lambda_1$ là một trị riêng đơn;
3. $|\lambda_i| \le \lambda_1$ với mọi $i$.
:::

::: proof
Cho $A\mathbf{x} = \lambda\mathbf{x}$ với $\mathbf{x} \ne \mathbf{0}$, và cho $\mathbf{y}$ là vectơ gồm các số $|x_v|$. Khi đó
$$ |\lambda|\, \mathbf{y}^{\mathsf T}\mathbf{y} = |\mathbf{x}^{\mathsf T}A\mathbf{x}| = \Big| \sum_{u, v} a_{uv}x_ux_v \Big| \le \sum_{u, v} a_{uv}|x_u||x_v| = \mathbf{y}^{\mathsf T}A\mathbf{y} \le \lambda_1 \mathbf{y}^{\mathsf T}\mathbf{y} . $$ {#eq:gmx-perron-chain}
Điều này chứng minh 3. Với $\lambda = \lambda_1$ mọi bước đều là đẳng thức, nên $R(\mathbf{y}) = \lambda_1$, và $\mathbf{y}$ là một vectơ riêng ứng với $\lambda_1$. Nếu $y_v = 0$, thì $0 = \lambda_1 y_v = \sum_{u \sim v} y_u$, nên $y_u = 0$ với mọi đỉnh kề $u$. Vì $G$ liên thông, $\mathbf{y} = \mathbf{0}$, điều này sai. Vậy mọi vectơ riêng $\mathbf{x}$ ứng với $\lambda_1$ không có phần tử nào bằng không, và điều này chứng minh 1. Nếu không gian riêng của $\lambda_1$ có số chiều 2, nó sẽ chứa một vectơ $\mathbf{x} \ne \mathbf{0}$ với $x_1 = 0$, một tổ hợp của hai vectơ riêng độc lập. Điều này chứng minh 2.
:::

Vectơ riêng đơn vị dương ứng với $\lambda_1$ là [vectơ Perron]{.idx} của $G$. Nó quyết định khi nào cận trên của @thm:gmx-degree-bounds đạt được: một đồ thị liên thông có $\lambda_1 = \Delta$ khi và chỉ khi nó chính quy. Cho $\mathbf{x}$ là vectơ Perron và $x_v$ là phần tử lớn nhất của nó. Khi đó $\lambda_1 x_v = \sum_{u \sim v} x_u \le \deg(v)\, x_v \le \Delta x_v$. Nếu $\lambda_1 = \Delta$, thì $\deg(v) = \Delta$ và $x_u = x_v$ với mọi đỉnh kề $u$ của $v$. Mỗi đỉnh kề lại là một phần tử lớn nhất, nên do tính liên thông mọi phần tử bằng nhau và mọi bậc đều bằng $\Delta$.

## Đồ thị hai phía và đường kính

::: theorem thm:gmx-bipartite-symmetric (Đồ thị hai phía có phổ đối xứng) {lean="none: needs the multiplicities of eigenvalues and the traces of powers; the proof is long"}
Một đồ thị $G$ là hai phía khi và chỉ khi phổ của nó đối xứng qua 0: với mọi $\lambda$, bội của $\lambda$ và của $-\lambda$ bằng nhau. Một đồ thị liên thông $G$ là hai phía khi và chỉ khi $\lambda_n = -\lambda_1$.
:::

::: proof
Cho $G$ là hai phía với các phía $X$ và $Y$. Nếu $A\mathbf{x} = \lambda\mathbf{x}$, đổi dấu của $\mathbf{x}$ trên $Y$. Mỗi cạnh nối $X$ với $Y$, nên vectơ mới $\mathbf{x}'$ thỏa $A\mathbf{x}' = -\lambda\mathbf{x}'$. Ánh xạ $\mathbf{x} \mapsto \mathbf{x}'$ là tuyến tính và khả nghịch, nên các không gian riêng của $\lambda$ và $-\lambda$ có cùng số chiều.

Nếu phổ đối xứng, thì $\operatorname{tr} A^k = \sum_i \lambda_i^k = 0$ với mọi $k$ lẻ. Theo @thm:walks, $G$ không có hành trình đóng độ dài lẻ nào, nên không có chu trình lẻ, và nó là hai phía theo @thm:bipartite-odd-cycle.

Cho $G$ liên thông với $\lambda_n = -\lambda_1$, và cho $\mathbf{x}$ là một vectơ riêng ứng với $\lambda_n$. Với $\lambda = \lambda_n$, @eq:gmx-perron-chain là một dãy đẳng thức. Như trong chứng minh của @prop:gmx-perron-graph, không phần tử nào của $\mathbf{x}$ bằng không. Đẳng thức trong bất đẳng thức tam giác, với $\sum a_{uv}x_ux_v = \lambda_n\mathbf{x}^{\mathsf T}\mathbf{x} < 0$, nghĩa là $x_ux_v < 0$ với mọi cạnh $uv$. Vậy dấu của $\mathbf{x}$ chia $V$ thành hai phía, không có cạnh nào nằm trong một phía.
:::

::: theorem thm:gmx-diameter (Đường kính và số trị riêng phân biệt) {lean="none: needs the minimal polynomial of the adjacency matrix and counts of walks; the proof is long"}
Một đồ thị liên thông có đường kính $D$ có ít nhất $D + 1$ trị riêng phân biệt.
:::

::: proof
Cho $\theta_1, \dots, \theta_s$ là các trị riêng phân biệt. Ma trận $(A - \theta_1 I) \cdots (A - \theta_s I)$ biến mỗi $\mathbf{q}_i$ thành $\mathbf{0}$, nên nó bằng 0. Do đó $A^s$ là một tổ hợp của $I, A, \dots, A^{s-1}$. Nhân với $A$ và lặp lại: mọi lũy thừa $A^k$ đều là một tổ hợp của $I, A, \dots, A^{s-1}$. Cho $u$ và $v$ có khoảng cách $D$. Theo @thm:walks phần tử $(u, v)$ của $A^k$ bằng 0 với $k < D$ và dương với $k = D$. Nếu $s \le D$, thì $A^D$ là một tổ hợp của các lũy thừa có phần tử $(u, v)$ bằng 0, điều này sai. Vậy $s \ge D + 1$.
:::

Cận này là chặt với $K_n$, với đồ thị Petersen và với các khối lập phương $Q_d$.

## Tính đan xen

Xóa một đỉnh không thể dời các trị riêng đi xa. Các trị riêng của $G - v$ nằm trong các khoảng giữa các trị riêng của $G$. **Tính đan xen** này đúng với mọi đồ thị con cảm sinh, với một độ dời bằng số đỉnh bị xóa.

::: theorem thm:gmx-interlacing (Tính đan xen) {lean="none: Mathlib has no Courant-Fischer theorem and no interlacing of eigenvalues"}
Cho $H$ là một đồ thị con cảm sinh của $G$ có $n - k$ đỉnh, và cho $\theta_1 \ge \dots \ge \theta_{n-k}$ là các trị riêng của nó. Khi đó
$$ \lambda_i \ge \theta_i \ge \lambda_{i+k} \qquad (1 \le i \le n - k) . $$
Nói riêng, các trị riêng của $G - v$ đan xen với các trị riêng của $G$: $\lambda_1 \ge \theta_1 \ge \lambda_2 \ge \theta_2 \ge \dots \ge \theta_{n-1} \ge \lambda_n$.
:::

::: proof
Ma trận kề $B$ của $H$ là ma trận con chính của $A$ trên $V(H)$. Cho $\mathbf{y}_1, \dots, \mathbf{y}_{n-k}$ là một cơ sở trực chuẩn gồm các vectơ riêng của $B$, và cho $\mathbf{z}_j \in \mathbb{R}^n$ là $\mathbf{y}_j$ thêm các số 0 tại các đỉnh bị xóa. Khi đó $\mathbf{z}^{\mathsf T}A\mathbf{z} = \mathbf{y}^{\mathsf T}B\mathbf{y}$ với mỗi phép mở rộng như vậy, nên thương $R_A(\mathbf{z})$ bằng $R_B(\mathbf{y})$.

Không gian sinh bởi $\mathbf{z}_1, \dots, \mathbf{z}_i$ có số chiều $i$, và trên nó $R_A \ge \theta_i$. Không gian sinh bởi $\mathbf{q}_i, \dots, \mathbf{q}_n$ có số chiều $n - i + 1$, và trên nó $R_A \le \lambda_i$. Tổng các số chiều bằng $n + 1$, nên hai không gian có chung một vectơ $\mathbf{z} \ne \mathbf{0}$. Khi đó $\theta_i \le R_A(\mathbf{z}) \le \lambda_i$.

Tương tự, không gian sinh bởi $\mathbf{z}_i, \dots, \mathbf{z}_{n-k}$, nơi $R_A \le \theta_i$, và không gian sinh bởi $\mathbf{q}_1, \dots, \mathbf{q}_{i+k}$, nơi $R_A \ge \lambda_{i+k}$, có tổng số chiều bằng $n + 1$. Một vectơ chung cho $\lambda_{i+k} \le \theta_i$.
:::

@fig:gmx-interlacing cho thấy đường đi $P_5$ và đường đi $P_4$ còn lại khi xóa một đầu mút.

::: figure fig:gmx-interlacing {fig=d3-gmx-interlacing width=0.7}
Các trị riêng của $P_5$, trên đường thẳng phía trên, là $\pm\sqrt3$, $\pm 1$ và $0$. Các trị riêng của $P_4$, trên đường thẳng phía dưới, là $\pm 1.618$ và $\pm 0.618$. Mỗi trị riêng của $P_4$ nằm giữa hai trị riêng liền kề của $P_5$.
:::

Tính đan xen chặn số độc lập $\alpha(G)$. Một tập độc lập $S$ cỡ $\alpha$ cảm sinh một đồ thị con có $A = 0$, mà mọi trị riêng đều bằng 0. Với $k = n - \alpha$, @thm:gmx-interlacing cho $\lambda_\alpha \ge 0$ và $\lambda_{n - \alpha + 1} \le 0$. Vậy $\alpha(G)$ không vượt quá số trị riêng $\ge 0$, và không vượt quá số trị riêng $\le 0$. Với đồ thị Petersen các trị riêng $\le 0$ là bốn số $-2$, nên $\alpha \le 4$. Ta có thể chọn hai đỉnh ngoài và hai đỉnh trong sao cho bốn đỉnh này không có cạnh nào, nên $\alpha = 4$.

::: check chk:gmx-eigenvalues
1. Những đồ thị nào có $\lambda_1 = 0$?
2. Đường kính lớn nhất của một đồ thị liên thông có đúng ba trị riêng phân biệt là bao nhiêu? Nêu một đồ thị đạt được nó.
3. Phổ của $C_5$ là $2$, $0.618$ hai lần và $-1.618$ hai lần. Dùng nó để chứng tỏ $C_5$ không phải là hai phía.
:::
