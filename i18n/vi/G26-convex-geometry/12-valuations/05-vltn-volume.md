---
title: "Định lý thể tích"
source: content/G26-convex-geometry/12-valuations/05-vltn-volume.md
source_hash: "6c37e027"
translator: agent
reviewed_by: ""
---

Thể tích là một hàm định giá đơn liên tục và không đổi dưới các phép dời hình. Mục này chứng minh **định lý thể tích Klain**: mỗi hàm định giá như vậy là một bội của thể tích. Từ @thm:vltn-klain, ta biết rằng hàm định giá bằng không trên các vật thể đối xứng tâm miễn là nó bằng không trên hình lập phương đơn vị. Một đơn hình không đối xứng, nhưng nó ghép với ảnh đối xứng của nó và một phần giữa đối xứng thành một hình hộp, và một cách cắt cho thấy ảnh đối xứng có cùng giá trị.

## Cách cắt đối xứng

Cho $\Delta$ là một đơn hình trong $\mathbb{R}^n$, $n \ge 2$, với các mặt tối đa $F_0, \dots, F_n$, các pháp tuyến đơn vị ngoài $u_0, \dots, u_n$ và các đỉnh đối diện $x_0, \dots, x_n$. Đặt $a_i = \operatorname{vol}_{n-1}(F_i)$ và gọi $h_i$ là khoảng cách từ $x_i$ đến siêu phẳng của $F_i$, để $\operatorname{vol}(\Delta) = a_i h_i / n$. Một điểm $x = \sum_i \lambda_i x_i$ của $\Delta$ với $\sum_i \lambda_i = 1$ có khoảng cách $\lambda_i h_i$ đến siêu phẳng của $F_i$. Vì vậy điểm
$$ z = \sum_i \frac{a_i}{a_0 + \dots + a_n} \, x_i $$
có cùng khoảng cách $\rho = n \operatorname{vol}(\Delta)/(a_0 + \dots + a_n)$ đến mọi mặt tối đa. Điểm này là tâm của hình cầu nội tiếp. Đặt $p_i = z + \rho u_i$, là chân đường vuông góc hạ từ $z$ xuống siêu phẳng của $F_i$. Với $j \ne i$, ta được $\langle p_i - z, u_j \rangle = \rho \langle u_i, u_j \rangle < \rho$, nên $p_i$ nằm trong phần trong tương đối của $F_i$.

Với $i \ne j$, đặt $G_{ij} = F_i \cap F_j$, là một mặt có số chiều $n - 2$, và đặt
$$ P_{ij} = \operatorname{conv}\big( \{z, p_i\} \cup G_{ij} \big) . $$
Gọi $\sigma_{ij}$ là phép đối xứng qua siêu phẳng $\{x : \langle x - z, u_i - u_j \rangle = 0\}$. Phép đối xứng này giữ cố định $z$. Mỗi $x \in G_{ij}$ thỏa mãn $\langle x - z, u_i \rangle = \langle x - z, u_j \rangle = \rho$, nên $\sigma_{ij}$ giữ cố định $G_{ij}$. Vì $|u_i - u_j|^2 = 2 - 2\langle u_i, u_j \rangle$, phép đối xứng biến $u_i$ thành $u_j$ và biến $p_i$ thành $p_j$. Do đó $\sigma_{ij} P_{ij} = P_{ji}$, như trong @fig:vltn-mirror.

::: figure fig:vltn-mirror {fig=g26-vltn-mirror width=0.85}
Cách cắt đối xứng của một tam giác. Tâm $z$ của đường tròn nội tiếp, các chân đường vuông góc $p_0, p_1, p_2$ trên các cạnh, và sáu mảnh $P_{ij}$. Phép đối xứng $\sigma_{12}$ qua đường thẳng đi qua $z$ và đỉnh $G_{12}$ biến $P_{12}$ thành $P_{21}$.
:::

::: lemma lem:vltn-mirror-cut (Một đơn hình và ảnh đối xứng của nó) {lean="none: Mathlib không có đồng dư cắt ghép"}
Các tập $P_{ij}$, $i \ne j$, là một cách cắt của $\Delta$. Với mỗi phép đối xứng $r$ qua một siêu phẳng, các đơn hình $\Delta$ và $r\Delta$ đồng dư cắt ghép, với các mảnh $rP_{ij} = (r \sigma_{ij}) P_{ji}$.
:::

::: proof
Các mặt tối đa của đơn hình $F_i$ là các tập $G_{ij}$, $j \ne i$. Như trong chứng minh của @lem:vltn-triangulation, các nón với đỉnh $p_i$ trên các $G_{ij}$ là một cách cắt của $F_i$, và các nón với đỉnh $z$ trên các mảnh này là một cách cắt của $\Delta$. Các nón này là các $P_{ij}$. Các tập $r P_{ij}$ là một cách cắt của $r\Delta$. Mỗi $r\sigma_{ij}$ là tích của hai phép đối xứng, nên nó là một phép dời hình thuận, và $(r\sigma_{ij}) P_{ji} = r P_{ij}$.
:::

## Định lý

::: theorem thm:vltn-volume (Định lý thể tích) {lean="none: Mathlib không có hàm định giá trên các vật thể lồi"}
Cho $\mu$ là một hàm định giá đơn liên tục trên $\mathcal{K}^n$ bất biến qua các phép dời hình thuận. Khi đó $\mu(K) = c \operatorname{vol}(K)$ với mọi $K$, trong đó $c = \mu([0, 1]^n)$.
:::

::: proof
Đặt $\nu = \mu - c \operatorname{vol}$. Đây là một hàm định giá đơn liên tục, bất biến qua các phép dời hình thuận, và $\nu([0, 1]^n) = 0$. Theo @thm:vltn-klain, $\nu(K) = 0$ với mỗi vật thể đối xứng tâm $K$. Với $n = 1$, mỗi vật thể là một đoạn thẳng hoặc một điểm, và ta đã chứng minh xong. Cho $n \ge 2$.

Bước 1: $\nu(-\Delta) = \nu(\Delta)$ với mỗi đơn hình $\Delta$. Với một phép đối xứng $r$, @lem:vltn-mirror-cut và @prop:vltn-simple-additive cho
$$ \nu(r\Delta) = \sum_{i \ne j} \nu(r P_{ij}) = \sum_{i \ne j} \nu\big( (r\sigma_{ij}) P_{ji} \big) = \sum_{i \ne j} \nu(P_{ji}) = \nu(\Delta) . $$
Ánh xạ $x \mapsto -x$ là tích của $n$ phép đối xứng qua các siêu phẳng tọa độ. Mỗi phép đối xứng biến một đơn hình thành một đơn hình, nên $n$ bước như vậy cho khẳng định.

Bước 2: $\nu(\Delta) = 0$ với mỗi đơn hình. Vì $\nu$ bất biến qua phép tịnh tiến, ta có thể lấy $\Delta = \operatorname{conv}\{0, v_1, \dots, v_n\}$; đặt $\Pi = [0, v_1] + \dots + [0, v_n]$. Viết các điểm của $\Pi$ dưới dạng $\sum_i \lambda_i v_i$ với $\lambda \in [0, 1]^n$. Khi đó $\Delta$ là phần có $\sum_i \lambda_i \le 1$, và phần $\Delta'$ có $\sum_i \lambda_i \ge n - 1$ là $\Delta' = v - \Delta$ với $v = v_1 + \dots + v_n$. Với $n \ge 3$, phần $M$ có $1 \le \sum_i \lambda_i \le n - 1$ là một vật thể lồi, đối xứng qua $v/2$. Ba phần này không có điểm trong chung, nên theo @prop:vltn-simple-additive và Bước 1,
$$ 0 = \nu(\Pi) = \nu(\Delta) + \nu(M) + \nu(v - \Delta) = \nu(\Delta) + 0 + \nu(-\Delta) = 2\nu(\Delta) . $$
Với $n = 2$, phần giữa là một đoạn thẳng và $\Pi = \Delta \cup (v - \Delta)$. Ở đây $x \mapsto v - x$ là một phép quay một góc $\pi$, nên $0 = \nu(\Pi) = 2\nu(\Delta)$ mà không cần Bước 1.

Bước 3: theo @lem:vltn-triangulation và @prop:vltn-simple-additive, $\nu(P) = 0$ với mỗi đa diện lồi $P$ có điểm trong, và $\nu(P) = 0$ với các đa diện lồi còn lại vì $\nu$ là hàm định giá đơn. Theo @thm:cbod-polytopes, mỗi vật thể lồi là giới hạn của các đa diện lồi, và $\nu$ liên tục, nên $\nu = 0$.
:::

Chứng minh chỉ dùng các phép quay ở Bước 1 và trong trường hợp $n = 2$. Riêng tính bất biến qua phép tịnh tiến thì không đủ: @sec:vltn-klain đưa ra một hàm định giá liên tục, đơn và bất biến qua phép tịnh tiến trên $\mathcal{K}^3$ bằng không trên hình lập phương nhưng khác không trên một lăng trụ.

::: check chk:vltn-volume

1. Với tam giác có các đỉnh $(0, 0)$, $(4, 0)$ và $(0, 3)$, hãy tìm tâm $z$ của đường tròn nội tiếp và các chân đường vuông góc $p_i$.
2. Trong Bước 2 với $n = 3$, hãy mô tả phần giữa $M$ của hình lập phương đơn vị bị cắt bởi các mặt phẳng $\lambda_1 + \lambda_2 + \lambda_3 = 1$ và $\lambda_1 + \lambda_2 + \lambda_3 = 2$.
3. Vì sao Bước 1 cần một cách cắt, trong khi với $n = 2$ thì phép quay một góc $\pi$ là đủ?
:::
