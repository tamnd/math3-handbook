---
title: Phủ cạnh và các đẳng thức Gallai
source: content/D3-graph-theory/02-general-matchings/07-gmat-gallai-identities.md
source_hash: "3ac9d80b"
translator: agent
reviewed_by: ""
---

Một cặp ghép đòi nhiều cạnh không có đầu mút chung. Câu hỏi đối ngẫu đòi ít cạnh chạm tới mọi đỉnh. Năm 1959 Gallai chỉ ra rằng một cặp ghép cực đại trả lời cả hai câu hỏi [@gallai1959].

::: definition def:gmat-edge-cover (Phủ cạnh)
Cho $G$ là một đồ thị không có đỉnh cô lập. Một **phủ cạnh** của $G$ là một tập cạnh $L$ sao cho mọi đỉnh của $G$ là đầu mút của một cạnh của $L$. Số phủ cạnh $\beta'(G)$ là cỡ nhỏ nhất của một phủ cạnh.
:::

::: lean def:gmat-edge-cover
:::

Một đồ thị có đỉnh cô lập thì không có phủ cạnh, nên định nghĩa loại trừ nó. Một cạnh phủ hai đỉnh, nên $\beta'(G) \ge n/2$, với dấu bằng đúng khi $G$ có cặp ghép hoàn hảo. Bốn số $\alpha$, $\beta$, $\nu$ và $\beta'$ đi thành hai cặp, một cặp cho đỉnh và một cặp cho cạnh.

::: theorem thm:gmat-gallai-identities (Các đẳng thức Gallai) {lean="none: Mathlib has the first identity as `isIndepSet_compl_iff_isVertexCover`, but has no matching number or edge cover number for the second"}
Với mọi đồ thị $G$ có $n$ đỉnh,
$$ \alpha(G) + \beta(G) = n . $$
Nếu $G$ không có đỉnh cô lập thì ta còn có
$$ \nu(G) + \beta'(G) = n . $$
:::

::: proof
Một tập đỉnh $S$ là độc lập đúng khi phần bù của nó là một phủ đỉnh: một cạnh không có đầu mút nào trong phần bù thì có cả hai đầu mút trong $S$. Vậy tập độc lập lớn nhất và phủ đỉnh nhỏ nhất có cỡ cộng lại bằng $n$.

Với đẳng thức thứ hai, cho $M$ là một cặp ghép cực đại. Mỗi đỉnh trong $n - 2\nu$ đỉnh mà $M$ bỏ sót có một cạnh, vì nó không cô lập. Thêm một cạnh như vậy cho mỗi đỉnh đó. Kết quả phủ mọi đỉnh và có $\nu + (n - 2\nu) = n - \nu$ cạnh, nên $\beta' \le n - \nu$.

Ngược lại, cho $L$ là một phủ cạnh nhỏ nhất. Nếu một cạnh của $L$ có cả hai đầu mút được các cạnh khác của $L$ phủ thì ta có thể bỏ nó đi. Vậy không có đường đi ba cạnh nào nằm trong $L$, và cũng không có tam giác nào. Mỗi thành phần liên thông của đồ thị con $(V, L)$ là một hình sao. Một rừng các hình sao trên $n$ đỉnh có $\beta'$ cạnh thì có $n - \beta'$ thành phần liên thông. Lấy một cạnh từ mỗi thành phần cho một cặp ghép có $n - \beta'$ cạnh. Vậy $\nu \ge n - \beta'$.
:::

Chứng minh là một thuật toán. Một cặp ghép cực đại từ @alg:gmat-blossom cho một phủ cạnh nhỏ nhất với thời gian thêm tỉ lệ với $n + m$. @fig:gmat-edge-cover minh họa bước này.

::: figure fig:gmat-edge-cover {fig=d3-gmat-edge-cover width=0.45}
Một cặp ghép cực đại $\{05, 26, 34\}$ chỉ bỏ sót đỉnh 1. Cạnh thêm vào $12$ cho một phủ cạnh có $4 = 7 - 3$ cạnh, và không có 3 cạnh nào phủ được 7 đỉnh.
:::

Trong một đồ thị hai phía, định lý Kőnig nối hai cặp lại với nhau.

::: proposition prop:gmat-konig-edge-cover (Định lý Kőnig cho phủ cạnh) {lean="none: rests on the Gallai identities and Kőnig's theorem for matchings"}
Nếu $G$ là đồ thị hai phía và không có đỉnh cô lập thì $\alpha(G) = \beta'(G)$.
:::

::: proof
Theo @thm:konig, $\nu(G) = \beta(G)$. Theo @thm:gmat-gallai-identities, $\alpha = n - \beta = n - \nu = \beta'$.
:::

Nói bằng lời: trong một đồ thị hai phía không có đỉnh cô lập, tập lớn nhất các đỉnh đôi một không kề nhau có cỡ bằng tập nhỏ nhất các cạnh chạm tới mọi đỉnh. Với chu trình lẻ $C_5$, hai số này khác nhau: $\alpha(C_5) = 2$ và $\beta'(C_5) = 3$. Trong trường hợp tổng quát, độ thiếu hụt đo khoảng chênh: $\beta'(G) = (n + \operatorname{def}(G))/2$ theo @thm:gmat-tutte-berge.

::: check chk:gmat-gallai-identities
1. Tìm $\alpha$, $\beta$, $\nu$ và $\beta'$ cho đường đi $P_5$ có 5 đỉnh.
2. Vì sao một phủ cạnh nhỏ nhất không thể chứa một tam giác?
3. Tìm $\beta'(K_{1,k})$ và đối chiếu với @thm:gmat-gallai-identities.
:::
