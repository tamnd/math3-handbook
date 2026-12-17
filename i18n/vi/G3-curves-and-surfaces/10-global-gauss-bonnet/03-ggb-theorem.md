---
title: Định lý Gauss-Bonnet toàn cục
source: content/G3-curves-and-surfaces/10-global-gauss-bonnet/03-ggb-theorem.md
source_hash: "67732a93"
translator: agent
reviewed_by: ""
---

Cắt mặt cầu đơn vị thành bốn tam giác của tứ diện. Mỗi tam giác $T$ có các cạnh trắc địa, và theo @thm:lgb-gauss-bonnet ba góc ngoài $\theta_1, \theta_2, \theta_3$ của nó thỏa mãn $\iint_T K\,dA + \theta_1 + \theta_2 + \theta_3 = 2\pi$. Tại mỗi đỉnh có ba tam giác gặp nhau, và mỗi tam giác có góc trong $\frac{2\pi}{3}$ tại đó, nên mỗi góc ngoài là $\frac{\pi}{3}$. Vậy mỗi tam giác có $\iint_T K\,dA = 2\pi - \pi = \pi$, và bốn tam giác cộng lại có $4\pi$, diện tích của mặt cầu. Các góc tại các đỉnh làm toàn bộ công việc: quanh mỗi đỉnh chúng cộng lại bằng $2\pi$. Chứng minh của định lý toàn cục chính là phép đếm này, làm cho một phép tam giác phân bất kỳ. @fig:ggb-proof cho thấy hai sự kiện làm nó hoạt động.

::: figure fig:ggb-proof {fig=g3-ggb-proof width=1.0}
Năm tam giác của một phép tam giác phân quanh một đỉnh trong $\mathbf{v}$, vẽ phẳng. Các tam giác $T_1$ và $T_2$ có cạnh chung từ $\mathbf{v}$ tới $\mathbf{p}_1$. Mỗi tam giác mang biên định hướng dương của nó, với tam giác nằm bên trái. Dọc theo cạnh chung hai mũi tên chỉ theo hai hướng ngược nhau, nên các tích phân của $\kappa_g$ dọc theo nó triệt tiêu nhau. Các cung tại $\mathbf{v}$ đánh dấu các góc trong của năm tam giác, chúng lấp đầy một vòng trọn $2\pi$.
:::

## Định lý cho một miền

Cho $R$ là một miền chính quy của mặt định hướng $S$, với các đường cong biên định hướng dương $C_1, \dots, C_n$. Ta viết $\int_{C_i} \kappa_g\,ds$ cho tổng các tích phân của độ cong trắc địa trên các cạnh của $C_i$, và $\theta_1, \dots, \theta_m$ cho các góc ngoài tại mọi đỉnh của mọi đường cong $C_i$.

::: theorem thm:ggb-gauss-bonnet-region (Định lý Gauss-Bonnet cho một miền)
Cho $R$ là một miền chính quy của một mặt định hướng $S$, với các đường cong biên định hướng dương $C_1, \dots, C_n$ và các góc ngoài $\theta_1, \dots, \theta_m$ tại các đỉnh của chúng. Cho $\mathcal{T}$ là một phép tam giác phân của $R$. Khi đó
$$ \sum_{i=1}^{n} \int_{C_i} \kappa_g\,ds + \iint_R K\,dA + \sum_{l=1}^{m} \theta_l = 2\pi\chi(\mathcal{T}) . $$ {#eq:ggb-gauss-bonnet-region}
:::

::: proof
Cho $T_1, \dots, T_F$ là các tam giác. Mỗi $T_j$ là một miền đơn, với ba góc ngoài $\theta_{j1}, \theta_{j2}, \theta_{j3}$. Theo @thm:lgb-gauss-bonnet,
$$ \int_{\partial T_j} \kappa_g\,ds + \iint_{T_j} K\,dA + \sum_{k=1}^{3} \theta_{jk} = 2\pi , $$
trong đó $\partial T_j$ là biên định hướng dương của $T_j$. Ta cộng $F$ phương trình này và xem xét lần lượt từng tổng trong ba tổng ở vế trái.

Các tích phân của $K$. Hai tam giác gặp nhau nhiều nhất tại một cạnh, và một cạnh có diện tích $0$. Vậy $\sum_j \iint_{T_j} K\,dA = \iint_R K\,dA$.

Các tích phân của $\kappa_g$. Cho $e$ là một cạnh không nằm trên biên của $R$. Theo điều kiện 3 của @def:ggb-triangulation, nó là cạnh của đúng hai tam giác, và chúng chạy qua nó theo hai hướng ngược nhau (@sec:ggb-triangulations). Nếu $\boldsymbol{\alpha}(s)$ chạy qua $e$ với độ dài cung $s \in [0, \ell]$, thì $\tilde{\boldsymbol{\alpha}}(s) = \boldsymbol{\alpha}(\ell - s)$ chạy ngược lại, với $\tilde{\boldsymbol{\alpha}}' = -\boldsymbol{\alpha}'$ và $\tilde{\boldsymbol{\alpha}}'' = \boldsymbol{\alpha}''$. Theo @eq:lgb-algebraic, độ cong trắc địa $\boldsymbol{\alpha}'' \cdot (\mathbf{N} \times \boldsymbol{\alpha}')$ đổi dấu. Vậy hai tích phân dọc theo $e$ triệt tiêu nhau. Một cạnh trên biên của $R$ là cạnh của đúng một tam giác. Tam giác này nằm trong $R$ và ở bên trái biên của nó, nên nó chạy qua cạnh theo hướng của biên định hướng dương của $R$. Các cạnh này tạo nên các đường cong $C_i$, nên tổng của mọi tích phân của $\kappa_g$ là $\sum_i \int_{C_i} \kappa_g\,ds$.

Các góc. Cho $\iota_{jk} = \pi - \theta_{jk}$ là các góc trong của các tam giác, và xếp chúng theo các đỉnh. Gọi một đỉnh nằm bên trong $R$ là một đỉnh trong, và một đỉnh nằm trên một đường cong $C_i$ là một đỉnh biên. Cho $V_i$ và $V_b$ là số lượng của chúng. Tại một đỉnh trong $\mathbf{p}$, các tam giác có đỉnh $\mathbf{p}$ phủ một lân cận của $\mathbf{p}$, và các cạnh của chúng rời $\mathbf{p}$ theo các hướng khác nhau của $T_{\mathbf{p}}S$, nên các góc trong của chúng tại $\mathbf{p}$ cộng lại bằng $2\pi$. Tại một đỉnh biên, các tam giác lấp đầy góc giữa hai cạnh biên ở phía của $R$. Góc này là $\pi - \theta$, trong đó $\theta$ là góc ngoài của đường cong biên tại đó, và $\theta = 0$ nếu điểm đó không là một đỉnh của đường cong biên. Một đỉnh của một đường cong $C_i$ luôn là một đỉnh của $\mathcal{T}$, vì một cạnh của một tam giác thuộc lớp $C^2$ và không thể đi qua một góc nhọn. Vậy
$$ \sum_{j, k} \iota_{jk} = 2\pi V_i + \pi V_b - \sum_{l=1}^{m} \theta_l , \qquad \sum_{j, k} \theta_{jk} = 3\pi F - 2\pi V_i - \pi V_b + \sum_{l=1}^{m} \theta_l . $$
Bây giờ đếm các cặp gồm một tam giác và một cạnh của nó. Có $3F$ cặp như vậy, và theo điều kiện 3 cũng có $2E_i + E_b$ cặp, trong đó $E_i$ và $E_b$ là số cạnh trong và số cạnh biên. Trên mỗi đường cong đóng $C_i$, các đỉnh và các cạnh xen kẽ nhau, nên $E_b = V_b$. Do đó
$$ 3\pi F = 2\pi E_i + \pi E_b = 2\pi E - \pi E_b = 2\pi E - \pi V_b , $$
và
$$ \sum_{j, k} \theta_{jk} = 2\pi E - 2\pi V_b - 2\pi V_i + \sum_{l=1}^{m} \theta_l = 2\pi E - 2\pi V + \sum_{l=1}^{m} \theta_l . $$

Vậy tổng của $F$ phương trình là
$$ \sum_{i=1}^{n} \int_{C_i} \kappa_g\,ds + \iint_R K\,dA + 2\pi E - 2\pi V + \sum_{l=1}^{m} \theta_l = 2\pi F , $$
chính là @eq:ggb-gauss-bonnet-region.
:::

Vế trái của @eq:ggb-gauss-bonnet-region không nhắc tới $\mathcal{T}$. @sec:ggb-consequences dùng nhận xét này nhiều lần. Nếu $R$ là một miền đơn, vế trái bằng $2\pi$ theo định lý địa phương, nên mọi phép tam giác phân của một miền đơn có $\chi = 1$.

## Định lý cho một mặt compact

Một mặt compact $S$ là một miền chính quy của chính nó không có đường cong biên nào. Khi đó tổng đầu tiên và tổng cuối cùng trong @eq:ggb-gauss-bonnet-region là rỗng.

::: theorem thm:ggb-gauss-bonnet (Định lý Gauss-Bonnet toàn cục)
Cho $S$ là một mặt định hướng compact, và cho $\mathcal{T}$ là một phép tam giác phân của $S$. Khi đó
$$ \iint_S K\,dA = 2\pi\chi(\mathcal{T}) . $$ {#eq:ggb-gauss-bonnet}
:::

::: proof
Đây là @thm:ggb-gauss-bonnet-region cho $R = S$, có $n = 0$ đường cong biên và $m = 0$ đỉnh trên chúng.
:::

Khẳng định @eq:ggb-gauss-bonnet là **định lý Gauss-Bonnet toàn cục**. Vế trái của nó là độ cong toàn phần của @def:gcv-total-curvature, một số tính từ hình dạng của $S$. Vế phải của nó là $2\pi$ nhân một số nguyên mà ta tìm được bằng cách đếm. Nếu ta uốn cong $S$, độ cong dịch chuyển từ chỗ này sang chỗ khác, nhưng tổng của nó vẫn giữ nguyên.

::: example ex:ggb-ellipsoid (Ellipsoid)
Cho $S$ là ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$. Phép chiếu xuyên tâm $\mathbf{p} \mapsto \mathbf{p}/\lVert \mathbf{p} \rVert$ ánh xạ $S$ lên mặt cầu đơn vị, và ánh xạ ngược của nó biến bốn tam giác của tứ diện trên $S^2$ thành bốn tam giác trên $S$ tạo thành một phép tam giác phân với $\chi = 2$. Vậy $\iint_S K\,dA = 4\pi$ với mọi $a, b, c > 0$. Một ellipsoid dài và mảnh có $K$ lớn gần hai đầu và $K$ nhỏ dọc phần giữa, và hai phần luôn cộng lại bằng $4\pi$.
:::

::: example ex:ggb-torus-check (Mặt xuyến)
Với mặt xuyến tròn xoay, lưới của @sec:ggb-triangulations có $\chi = 0$, nên $\iint K\,dA = 0$. Đây là @prop:gcv-torus-total, mà Chương 6 tìm được từ tích phân $\int_0^{2\pi} \cos v\,dv = 0$. Nửa ngoài của mặt xuyến, với $K > 0$, và nửa trong, với $K < 0$, có độ cong toàn phần $4\pi$ và $-4\pi$.
:::

::: example ex:ggb-region-worked (Một ví dụ cụ thể: một dải và một chỏm)
Cho $S^2$ là mặt cầu đơn vị với pháp tuyến hướng ra ngoài, và theo vĩ độ $v$ cho $R$ là dải $v_1 \le v \le v_2$, với $-\frac{\pi}{2} < v_1 < v_2 < \frac{\pi}{2}$. Các đường cong biên của nó không có đỉnh. Dải nằm ở phía bắc của vĩ tuyến dưới, nên vĩ tuyến dưới chạy về phía đông (@sec:ggb-triangulations), và theo @ex:lgb-latitude nó có $\kappa_g = \tan v_1$ và độ dài $2\pi\cos v_1$. Vĩ tuyến trên chạy về phía tây, điều này đổi dấu: $\kappa_g = -\tan v_2$, với độ dài $2\pi\cos v_2$. Diện tích của dải là $2\pi(\sin v_2 - \sin v_1)$. Vế trái của @eq:ggb-gauss-bonnet-region là
$$ 2\pi\sin v_1 - 2\pi\sin v_2 + 2\pi(\sin v_2 - \sin v_1) = 0 , $$
nên mỗi phép tam giác phân của dải có $\chi = 0$, như trong mục 4 của @ex:ggb-chi-values. Chỏm $v \ge v_1$ là một miền đơn, và vế trái của nó là $2\pi\sin v_1 + 2\pi(1 - \sin v_1) = 2\pi$, nên $\chi = 1$. Mặt cầu là hợp của chỏm $v \ge v_1$ và chỏm $v \le v_1$, và hai biên của chúng là cùng một vĩ tuyến, chạy theo hai hướng ngược nhau. Các số hạng chứa $\kappa_g$ triệt tiêu nhau, và $1 + 1 = 2$.
:::

::: pitfall pit:ggb-orientation-boundary
Dấu của mỗi tích phân của $\kappa_g$ phụ thuộc vào hướng mà đường cong biên chạy, và một miền có hai đường cong biên chạy chúng theo hai chiều ngược nhau, nhìn từ bên ngoài. Nếu ta cho cả hai vĩ tuyến của dải chạy về phía đông, vế trái trở thành $4\pi\sin v_2$, với hầu hết $v_2$ không phải là bội của $2\pi$. Quy tắc là quy tắc của @def:ggb-regular-region: miền nằm bên trái mỗi đường cong biên của nó.
:::

::: check chk:ggb-theorem
1. Nửa trên của mặt cầu đơn vị được cắt thành bốn tam giác bởi đường xích đạo, chia tại bốn điểm, và bởi bốn phần tư kinh tuyến từ cực bắc. Tìm $V$, $E$ và $F$, và kiểm tra @eq:ggb-gauss-bonnet-region.
2. Một mặt compact $S$ có một phép tam giác phân với $V = 10$, $E = 30$ và $F = 20$. $\iint_S K\,dA$ bằng bao nhiêu?
3. Một miền chính quy $R$ trên một mặt với $K = 0$ có các đường cong biên trắc địa không có đỉnh. $\chi(\mathcal{T})$ có thể bằng bao nhiêu?
:::
