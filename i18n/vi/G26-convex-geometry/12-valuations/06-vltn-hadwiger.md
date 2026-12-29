---
title: "Định lý Hadwiger"
source: content/G26-convex-geometry/12-valuations/06-vltn-hadwiger.md
source_hash: "516ae6a2"
translator: agent
reviewed_by: ""
---

Theo @prop:vltn-intrinsic, các thể tích nội tại $V_0, \dots, V_n$ là các hàm định giá liên tục, bất biến qua phép dời hình. **Định lý đặc trưng Hadwiger** nói rằng ngoài chúng ra không có hàm định giá nào khác như vậy: mỗi hàm định giá như vậy là một tổ hợp tuyến tính của chúng. Chứng minh thu hẹp hàm định giá lên một siêu phẳng, trừ đi tổ hợp tìm được ở đó bằng quy nạp, và áp dụng @thm:vltn-volume cho phần còn lại.

::: theorem thm:vltn-hadwiger (Định lý đặc trưng Hadwiger) {lean="none: Mathlib không có hàm định giá trên các vật thể lồi"}
Cho $\mu$ là một hàm định giá liên tục trên $\mathcal{K}^n$ bất biến qua các phép dời hình thuận. Khi đó có duy nhất các số thực $c_0, \dots, c_n$ sao cho
$$ \mu(K) = \sum_{j=0}^n c_j V_j(K) \quad \text{với mọi } K \in \mathcal{K}^n . $$ {#eq:vltn-hadwiger}
:::

::: proof
Ta quy nạp theo $n$. Với $n = 0$, chỉ có một vật thể, là một điểm, và $V_0 = 1$ trên điểm đó. Cho $n \ge 1$ và $H = \{x : x_n = 0\}$, mà ta đồng nhất với $\mathbb{R}^{n-1}$. Thu hẹp của $\mu$ lên các vật thể lồi nằm trong $H$ là một hàm định giá liên tục. Một phép dời hình thuận $x' \mapsto \rho' x' + t'$ của $H$ mở rộng thành phép dời hình thuận của $\mathbb{R}^n$ với ma trận $\rho' \oplus 1$ và phép tịnh tiến $(t', 0)$. Vì vậy thu hẹp này bất biến qua các phép dời hình thuận của $H$. Theo giả thiết quy nạp, có $c_0, \dots, c_{n-1}$ sao cho $\mu(K) = \sum_{j < n} c_j V_j(K)$ với $K \subseteq H$, trong đó các $V_j$ được lấy trong $H$. Theo @prop:mixv-intrinsic, chúng bằng các $V_j$ lấy trong $\mathbb{R}^n$.

Đặt $\psi = \mu - \sum_{j < n} c_j V_j$. Đây là một hàm định giá liên tục, bất biến qua các phép dời hình thuận, và $\psi(K) = 0$ với mỗi $K \subseteq H$. Một vật thể không có điểm trong nằm trong một siêu phẳng $\{x : \langle x, u \rangle = a\}$. Với $n = 1$, một phép tịnh tiến dời siêu phẳng này vào $H$. Với $n \ge 2$, bổ sung $u$ thành một cơ sở trực chuẩn $b_1, \dots, b_{n-1}, u$, và thay $b_1$ bởi $-b_1$ nếu cần. Phép quay biến cơ sở này thành $e_1, \dots, e_n$ có định thức $1$, và sau một phép tịnh tiến, nó dời siêu phẳng lên $H$. Vậy $\psi$ là hàm định giá đơn. Theo @thm:vltn-volume, $\psi = c_n V_n$, và @eq:vltn-hadwiger đúng.

Để chứng minh tính duy nhất, cho $\sum_j c_j V_j = 0$, và gọi $B$ là hình cầu đơn vị. Theo @thm:mixv-steiner, $V_j$ thuần nhất bậc $j$, nên $\sum_j c_j V_j(B) s^j = 0$ với mọi $s > 0$. Vì $V_j(B) > 0$ với mọi $j$, mọi $c_j$ đều bằng không.
:::

Định lý Hadwiger cho các thể tích nội tại một định nghĩa thứ hai, không dùng công thức Steiner. Sai khác một hằng số nhân, chỉ có $V_j$ là hàm định giá liên tục, bất biến qua phép dời hình và thuần nhất bậc $j$, nghĩa là $\mu(sK) = s^j \mu(K)$ với $s > 0$. Chẳng hạn, bề rộng trung bình là một bội của $V_1$, như @eq:mixv-first-intrinsic cho thấy.

::: corollary cor:vltn-homogeneous (Các hàm định giá thuần nhất) {lean="none: Mathlib không có hàm định giá trên các vật thể lồi"}
Cho $\mu$ là một hàm định giá liên tục trên $\mathcal{K}^n$, bất biến qua các phép dời hình thuận và thuần nhất bậc $j$. Khi đó $\mu = \mu(B^{(j)}) V_j / V_j(B^{(j)})$, trong đó $B^{(j)}$ là một hình cầu đơn vị $j$ chiều.
:::

::: proof
Theo @thm:vltn-hadwiger, $\mu(sK) = \sum_k c_k s^k V_k(K)$. So sánh với $s^j \mu(K)$ với mọi $s > 0$, ta được $c_k V_k(K) = 0$ với $k \ne j$ và mọi $K$, nên $c_k = 0$ với $k \ne j$. Đặt $K = B^{(j)}$ để tìm $c_j$.
:::

::: check chk:vltn-hadwiger

1. Hãy viết đặc trưng Euler của một vật thể lồi trong $\mathbb{R}^1$, tức là hằng số $1$, dưới dạng một tổ hợp của $V_0$ và $V_1$, và làm tương tự cho độ dài.
2. Tổ hợp nào của $V_0, V_1, V_2$ bằng $\operatorname{area}(K + B)$ với $K \subseteq \mathbb{R}^2$?
3. Hàm $\mu(K) = V_1(K)^2$ có phải là một hàm định giá không? Hãy dùng @thm:vltn-hadwiger và bậc thuần nhất.
:::
