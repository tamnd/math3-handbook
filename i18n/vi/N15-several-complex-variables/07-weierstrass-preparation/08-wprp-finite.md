---
title: "Các mở rộng hữu hạn"
source: content/N15-several-complex-variables/07-weierstrass-preparation/08-wprp-finite.md
source_hash: "f8815041"
translator: agent
reviewed_by: ""
---

Phép chia cho một đa thức Weierstrass so sánh $\mathcal{O}_n$ với $\mathcal{O}_{n - 1}$. Trong mục này ta lặp lại phép chia đó. Với mỗi iđêan $I$, vành $\mathcal{O}_n/I$ trở thành một mở rộng hữu hạn của một vành $\mathcal{O}_d$ các mầm theo ít biến hơn. Chương 8 đọc điều này bằng hình học: các không điểm chung của $I$ nằm trên một đa đĩa trong $\mathbb{C}^d$ với hữu hạn điểm trên mỗi điểm.

::: proposition prop:wprp-free (Một phương trình) {lean="none: dựa trên thm:wprp-division"}
Cho $f \in \mathcal{O}_n$ chính quy cấp $k$ theo $z_n$, với đa thức Weierstrass $W$. Khi đó $\mathcal{O}_n/(f)$ là một môđun tự do trên $\mathcal{O}_{n - 1}$ với cơ sở $1, z_n, \dots, z_n^{k - 1}$. Phép bao hàm $\mathcal{O}_{n - 1}[z_n] \subseteq \mathcal{O}_n$ cho một đẳng cấu $\mathcal{O}_{n - 1}[z_n]/(W) \cong \mathcal{O}_n/(f)$.
:::

::: proof
Vì $f$ là một phần tử khả nghịch nhân với $W$, ta có $(f) = (W)$. Theo @thm:wprp-division, mỗi lớp có đúng một đại diện $\sum_{j < k} r_jz_n^j$. Đây là khẳng định thứ nhất. Theo @thm:pring-division, điều tương tự đúng với $\mathcal{O}_{n - 1}[z_n]/(W)$, với cùng các đại diện.
:::

Với $n = 1$ và $f = z^k$, mệnh đề nói rằng $\mathcal{O}_1/(z^k)$ có số chiều $k$ trên $\mathbb{C}$. Với $f = w^2 - z^3$, vành $\mathcal{O}_2/(f)$ gồm các phần tử $r_0(z) + r_1(z)w$ với $w^2 = z^3$.

## Bổ đề Hensel

Một đa thức trên $\mathcal{O}_{n - 1}$ monic nhưng không phải là đa thức Weierstrass có các không điểm tại nhiều điểm trên $z' = 0$. Mỗi điểm trong các điểm này cho một nhân tử.

::: lemma lem:wprp-hensel (Bổ đề Hensel cho mầm) {lean="none: dựa trên thm:wprp-preparation"}
Cho $F \in \mathcal{O}_{n - 1}[z_n]$ là monic, và cho $F(0, z_n) = \prod_{i = 1}^{s} (z_n - \lambda_i)^{k_i}$ với các số $\lambda_i$ khác nhau và $k_i \ge 1$. Khi đó có đúng một hệ các đa thức monic $F_1, \dots, F_s \in \mathcal{O}_{n - 1}[z_n]$ với $F = F_1 \cdots F_s$ và $F_i(0, z_n) = (z_n - \lambda_i)^{k_i}$. Mầm của $F$ tại $(0, \lambda_i)$ là mầm của $F_i$ nhân với một phần tử khả nghịch, và $F_i$ là đa thức Weierstrass của mầm này theo $z_n - \lambda_i$.
:::

::: proof
Ta dùng quy nạp theo $s$. Với $s = 1$, đa thức $F$ là một đa thức Weierstrass theo $z_n - \lambda_1$, và $F_1 = F$. Cho $s > 1$. Tại điểm $(0, \lambda_1)$, mầm của $F$ chính quy cấp $k_1$ theo $z_n$. Theo @thm:wprp-preparation, mầm này là một phần tử khả nghịch nhân với một đa thức Weierstrass $F_1$ theo $z_n - \lambda_1$ có bậc $k_1$. Theo @cor:wprp-polynomial-quotient, áp dụng tại điểm này, $F = F_1G$ với $G \in \mathcal{O}_{n - 1}[z_n]$. Khi đó $G$ là monic, và $G(0, z_n) = \prod_{i > 1} (z_n - \lambda_i)^{k_i}$. Vậy $G$ có các nhân tử $F_2, \dots, F_s$. Với khẳng định cuối cùng và tính duy nhất, cho $F = F_1 \cdots F_s$ là một tích bất kỳ như vậy. Với $j \ne i$, ta có $F_j(0, \lambda_i) \ne 0$. Vậy tại $(0, \lambda_i)$, mầm của $F$ là $F_i$ nhân với một phần tử khả nghịch, và tính duy nhất trong @thm:wprp-preparation xác định $F_i$.
:::

Với $F = w^2 - 1 - z$, các số này là $\lambda = \pm 1$, và bổ đề cho hai căn bậc hai $\pm\sqrt{1 + z}$ trong @ex:wprp-split.

## Định lý chuẩn hóa

::: theorem thm:wprp-noether (Chuẩn hóa Noether cho mầm) {lean="none: dựa trên thm:wprp-division"}
Cho $I \ne \mathcal{O}_n$ là một iđêan, và đặt $d = \dim \mathcal{O}_n/I$. Sau một phép đổi tọa độ tuyến tính, các điều sau đúng.

1. Đồng cấu vành $\mathcal{O}_d \to \mathcal{O}_n/I$ biến một mầm theo $z_1, \dots, z_d$ thành lớp của nó là đơn ánh, và $\mathcal{O}_n/I$ là một môđun hữu hạn sinh trên $\mathcal{O}_d$.
2. Với mỗi $j$ thỏa mãn $d < j \le n$, iđêan $I$ chứa một đa thức Weierstrass $W_j \in \mathcal{O}_d[z_j]$ theo $z_j$, với các hệ số chỉ phụ thuộc vào $z_1, \dots, z_d$.

Với hữu hạn iđêan $I_1, \dots, I_m$, mỗi iđêan có số $d$ riêng của nó, một phép đổi tọa độ tuyến tính dùng được cho tất cả, và phép đổi này có thể gần phép đồng nhất tùy ý. Nếu đồng cấu $\mathcal{O}_e \to \mathcal{O}_n/I$ là đơn ánh và hữu hạn với một $e$ nào đó, thì $e = d$.
:::

Sau một phép đổi $L$, iđêan trở thành $\{f \circ L : f \in I\}$, và chiều $d$ vẫn như cũ. Với $I = 0$, ta có $d = n$, và không cần làm gì. Trong trường hợp $d = 0$, vành $\mathcal{O}_0$ là $\mathbb{C}$. Khi đó $\mathcal{O}_n/I$ là một không gian vectơ có số chiều hữu hạn, và $I$ chứa một lũy thừa của mỗi tọa độ, vì một đa thức Weierstrass theo $z_j$ với các hệ số hằng là $z_j^k$.

::: proof
*Số $e$.* Cho $\mathcal{O}_e \to \mathcal{O}_n/I$ là đơn ánh và hữu hạn. Theo @thm:intx-integral-criteria, đây là một mở rộng nguyên. Vậy $\dim \mathcal{O}_n/I = \dim \mathcal{O}_e = e$ theo @cor:intx-dimension và @cor:wprp-dimension.

*Phần 1.* Ta dùng quy nạp theo $n$, cho hữu hạn iđêan cùng một lúc. Với $n = 0$, mỗi $I_i$ bằng $0$. Cho $n \ge 1$. Theo @lem:wprp-regular, có một phép đổi tuyến tính gần phép đồng nhất sao cho sau phép đổi này, mỗi iđêan $I_i \ne 0$ chứa một mầm chính quy theo $z_n$, và do đó chứa một đa thức Weierstrass $W^{(i)}$ theo $z_n$. Nếu $I_i = 0$, thì mọi hệ tọa độ đều dùng được. Với các iđêan còn lại, đặt $J_i = I_i \cap \mathcal{O}_{n - 1}$. Đây là một iđêan của $\mathcal{O}_{n - 1}$ và không phải là toàn bộ vành. Ánh xạ $\mathcal{O}_{n - 1}/J_i \to \mathcal{O}_n/I_i$ là đơn ánh. Nhờ phép chia cho $W^{(i)}$, các lũy thừa $1, z_n, \dots, z_n^{k - 1}$ sinh ra $\mathcal{O}_n/I_i$ trên $\mathcal{O}_{n - 1}$. Vậy ánh xạ này hữu hạn. Theo giả thiết quy nạp, có một phép đổi tuyến tính của $z'$, gần phép đồng nhất, sao cho với mỗi $i$, một ánh xạ $\mathcal{O}_{e_i} \to \mathcal{O}_{n - 1}/J_i$ là đơn ánh và hữu hạn. Phép đổi này không động đến $z_n$, nên $W^{(i)}$ vẫn là một đa thức Weierstrass theo $z_n$. Ánh xạ hợp $\mathcal{O}_{e_i} \to \mathcal{O}_n/I_i$ là đơn ánh và hữu hạn, và $e_i$ là chiều theo bước thứ nhất.

*Phần 2.* Cho $j > d$. Theo phần 1, lớp của $z_j$ trong $\mathcal{O}_n/I$ là nguyên trên $\mathcal{O}_d$. Vậy $I$ chứa một đa thức monic $F \in \mathcal{O}_d[z_j]$. Ta có $F(0) = 0$, vì $I$ không chứa phần tử khả nghịch nào. Vậy $0$ là một trong các số $\lambda_i$ trong @lem:wprp-hensel đối với $F$ theo các biến $z_1, \dots, z_d, z_j$. Theo bổ đề, $F$ là một phần tử khả nghịch của $\mathcal{O}_n$ nhân với một đa thức Weierstrass $W_j$ theo $z_j$, và $W_j \in I$.
:::

::: example ex:wprp-noether (Hai iđêan)
Cho $I = (zw)$. Trong các tọa độ đã cho, $\mathcal{O}_1 = \mathbb{C}\{z\} \to \mathcal{O}_2/I$ là đơn ánh, nhưng môđun không hữu hạn: không có đa thức monic nào theo $w$ thuộc $I$. Sau khi đặt $z = z^* + w$, iđêan chứa $w^2 + z^*w$, và $\mathcal{O}_2/I$ là tự do trên $\mathbb{C}\{z^*\}$ với cơ sở $1, w$.

Cho $I = (w^2, zw)$. Khi đó $w^2 \in I$, và $\mathcal{O}_2/I$ sinh bởi $1$ và $w$ trên $\mathbb{C}\{z\}$. Ánh xạ $\mathbb{C}\{z\} \to \mathcal{O}_2/I$ là đơn ánh, nên $d = 1$. Nhưng môđun này không tự do, vì trong đó $z \cdot w = 0$ và $w \ne 0$. Định lý nói hữu hạn, chứ không nói tự do.
:::

::: check chk:wprp-finite
1. Chiều của vành $\mathcal{O}_2/(w^3 - z^2w + z^5)$ bằng bao nhiêu? Vành này có cơ sở nào trên $\mathbb{C}\{z\}$?
2. Vì sao $d = 0$ đối với iđêan $(w^2 - z, zw)$ trong @ex:wprp-ideal? Iđêan này chứa những lũy thừa nào của $z$ và của $w$?
:::
