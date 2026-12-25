---
title: "Định lý Minkowski thứ hai"
source: content/T8-diophantine-approximation/01-dirichlet/05-dgeo-second.md
source_hash: "26f3500b"
translator: agent
reviewed_by: ""
---

Định lý Minkowski thứ nhất chặn $\lambda_1^n$. Định lý thứ hai chặn tích $\lambda_1 \cdots \lambda_n$ từ cả hai phía. Vậy nếu vectơ thứ nhất ngắn hơn nhiều so với mức bắt buộc, thì có một vectơ khác dài.

::: theorem thm:dgeo-second-theorem (Định lý Minkowski thứ hai) {lean="none: Mathlib has Minkowski's first theorem but no successive minima"}
Cho $K$ là một vật lồi và $\Lambda$ là một dàn trong $\mathbb{R}^n$, với các cực tiểu $\lambda_1, \dots, \lambda_n$.

1. Ta có $\displaystyle \frac{2^n}{n!}\operatorname{covol}(\Lambda) \leq \lambda_1 \cdots \lambda_n\operatorname{vol} K$.
2. Nếu $K$ là một ellipsoid, thì $\lambda_1 \cdots \lambda_n\operatorname{vol} K \leq 2^n\operatorname{covol}(\Lambda)$.
:::

Đây là **định lý Minkowski thứ hai**. Một ellipsoid là ảnh của hình cầu đơn vị qua một ánh xạ tuyến tính khả nghịch. Ý tưởng của phần 2 như sau. Các vectơ đạt các cực tiểu cho một dãy không gian con lồng nhau. Ta kéo giãn hình cầu $\lambda_i$ lần theo hướng thứ $i$ của dãy này, như @fig:dgeo-flag cho thấy. Ellipsoid mới vẫn không có điểm dàn nào trong phần trong của nó ngoài $0$, nên định lý thứ nhất áp dụng được.

::: proof
Cho $v_1, \dots, v_n$ là các vectơ của @prop:dgeo-minima-attained.

*Phần 1.* Vật $K$ chứa các điểm $\pm v_i/\lambda_i$, nên nó chứa mọi $\sum_i t_iv_i/\lambda_i$ với $\sum|t_i| \leq 1$. Tập $\sum|t_i| \leq 1$ có thể tích $\frac{2^n}{n!}$ (T2, @lem:geon-volume với $r_2 = 0$ và $t = 1$). Vậy $\operatorname{vol} K \geq \frac{2^n}{n!} \cdot \frac{D}{\lambda_1 \cdots \lambda_n}$ với $D = |\det(v_1, \dots, v_n)|$. Số $D$ là đối thể tích của một dàn con của $\Lambda$, nên $D \geq \operatorname{covol}(\Lambda)$ (T2, @prop:geon-index).

*Phần 2.* Một ánh xạ tuyến tính khả nghịch nhân $\operatorname{vol} K$ và $\operatorname{covol}(\Lambda)$ với cùng một thừa số (N2, @thm:linear-change-volume), và nó không làm thay đổi các cực tiểu (@prop:dgeo-minima-rules). Vậy ta có thể giả sử $K$ là hình cầu đơn vị. Cho $U_i$ là không gian sinh bởi $v_1, \dots, v_i$, và cho $u_1, \dots, u_n$ là cơ sở trực chuẩn mà quá trình Gram-Schmidt tạo ra từ $v_1, \dots, v_n$ (A1, @thm:gram-schmidt). Khi đó $u_1, \dots, u_i$ là một cơ sở của $U_i$. Cho $S$ là ánh xạ tuyến tính sao cho $Su_i = u_i/\lambda_i$ với mọi $i$, nên $\det S = (\lambda_1 \cdots \lambda_n)^{-1}$.

Ta khẳng định rằng $|Sx|_2 \geq 1$ với mọi $x \in \Lambda$ có $x \neq 0$. Cho $i$ là chỉ số nhỏ nhất với $x \in U_i$, và viết $x = t_1u_1 + \dots + t_iu_i$. Vì $x \notin U_{i-1}$, ta có $|x|_2 \geq \lambda_i$ theo @prop:dgeo-minima-attained. Vì $\lambda_j \leq \lambda_i$ với $j \leq i$, ta có
$$ |Sx|_2^2 = \sum_{j=1}^{i} \frac{t_j^2}{\lambda_j^2} \geq \frac{1}{\lambda_i^2}\sum_{j=1}^{i} t_j^2 = \frac{|x|_2^2}{\lambda_i^2} \geq 1 . $$
Vậy hình cầu đơn vị mở không chứa điểm nào của $S\Lambda$ ngoài $0$. Theo [[minkowski-convex-body-theorem]] (T2, @thm:geon-minkowski), thể tích $V_n$ của nó không quá $2^n\operatorname{covol}(S\Lambda) = 2^n\operatorname{covol}(\Lambda)/(\lambda_1 \cdots \lambda_n)$. Đây là phần 2.
:::

::: figure fig:dgeo-flag {fig=t8-dgeo-flag width=0.85}
Một dàn phẳng với $\lambda_1 = 1$ và $\lambda_2 = 2.02\ldots$ đối với đĩa đơn vị. Hình elip có bán trục $\lambda_1$ dọc theo $v_1$ và bán trục $\lambda_2$ vuông góc với nó. Không có điểm dàn nào ngoài $0$ nằm trong phần trong của hình elip.
:::

Với hình elip của @ex:dgeo-minima-plane, ta có $\lambda_1\lambda_2\operatorname{vol} K = 16.0\ldots$, và hai cận là $10$ và $20$.

## Mọi vật lồi

Ta đặt một vật lồi tổng quát vào giữa hai ellipsoid, với một mất mát chỉ phụ thuộc vào $n$. Khối tám mặt có thể tích lớn nhất trong $K$ cho ta hai ellipsoid này (@fig:dgeo-octahedron).

::: lemma lem:dgeo-octahedron (Giữa hai ellipsoid) {lean="none: Mathlib has no such approximation of a convex body by ellipsoids"}
Với mỗi vật lồi $K$ trong $\mathbb{R}^n$, có một ellipsoid $E$ và một hình hộp $P$ với $E \subseteq K \subseteq P \subseteq nE$ và $\operatorname{vol} P = 2^nn^{n/2}\operatorname{vol} E/V_n$.
:::

::: proof
Hàm $|\det(x_1, \dots, x_n)|$ liên tục trên tập compact $K^n$, nên nó đạt giá trị lớn nhất tại một $(x_1, \dots, x_n)$ nào đó (N2, @thm:extreme-value-rn). Giá trị lớn nhất này dương, vì $K$ chứa một hình cầu quanh $0$. Vậy $x_1, \dots, x_n$ là một cơ sở của $\mathbb{R}^n$. Do tính lồi và tính đối xứng, $K$ chứa khối tám mặt $\{\sum t_ix_i : \sum|t_i| \leq 1\}$.

Cho $x = \sum t_ix_i$ là một điểm của $K$. Nếu ta thay $x_i$ bằng $x$, thì định thức được nhân với $t_i$. Vì định thức cũ là lớn nhất, ta có $|t_i| \leq 1$. Vậy $K$ nằm trong hình hộp $P = \{\sum t_ix_i : |t_i| \leq 1 \text{ với mọi } i\}$.

Đặt $E = \{\sum t_ix_i : \sum t_i^2 \leq \frac1n\}$. Với các điểm của nó, $\sum|t_i| \leq \sqrt n\,(\sum t_i^2)^{1/2} \leq 1$, nên $E$ nằm trong khối tám mặt. Nếu mọi $|t_i| \leq 1$, thì $\sum t_i^2 \leq n = \frac{n^2}n$, nên $P \subseteq nE$. Với $D = |\det(x_1, \dots, x_n)|$, ta có $\operatorname{vol} P = 2^nD$ và $\operatorname{vol} E = V_nn^{-n/2}D$.
:::

::: figure fig:dgeo-octahedron {fig=t8-dgeo-octahedron width=0.62}
Một vật lồi trong mặt phẳng. Khối tám mặt có diện tích lớn nhất của nó là hình bình hành với các đỉnh $\pm x_1$ và $\pm x_2$. Hình bình hành bên ngoài là $P$, và hình elip nét đứt là $E$.
:::

::: corollary cor:dgeo-second-general (Định lý thứ hai cho mọi vật lồi) {lean="none: Mathlib has no successive minima"}
Với mỗi vật lồi $K$ và mỗi dàn $\Lambda$ trong $\mathbb{R}^n$, ta có $\lambda_1 \cdots \lambda_n\operatorname{vol} K \leq C_n\operatorname{covol}(\Lambda)$ với $C_n = 4^nn^{n/2}/V_n$.
:::

::: proof
Lấy $E$ và $P$ từ @lem:dgeo-octahedron. Vì $E \subseteq K$, ta có $\lambda_i(K, \Lambda) \leq \lambda_i(E, \Lambda)$. Chặn tích của các $\lambda_i(E, \Lambda)$ bằng phần 2 của @thm:dgeo-second-theorem, và dùng $\operatorname{vol} K \leq \operatorname{vol} P$.
:::

Ta có $C_1 = 2$, $C_2 = 10.1\ldots$ và $C_3 = 79.3\ldots$. Các chương sau chỉ cần biết rằng $C_n$ phụ thuộc vào $n$ và không phụ thuộc vào gì khác. Minkowski đã chứng minh rằng $2^n$ đúng với mọi vật lồi [@minkowski1896]. Ta phát biểu điều này mà không chứng minh, và không chứng minh nào về sau dùng nó. Có một chứng minh trong [@cassels1997, Chapter VIII]. Hằng số $2^n$ là tốt nhất: hình lập phương $|x|_\infty \leq 1$ và $\mathbb{Z}^n$ có mọi $\lambda_i = 1$. Cận dưới cũng là tốt nhất (@exr:dgeo-equality).

::: pitfall pit:dgeo-product (Tích bị chặn, còn một cực tiểu thì không)
Các thể tích không cho cận trên nào của $\lambda_n$. Với dàn $\mathbb{Z}(s, 0) + \mathbb{Z}(0, \frac1s)$ có đối thể tích $1$ và đĩa đơn vị, $\lambda_2 = s$ lớn tùy ý. Muốn có một cận trên của $\lambda_n$, ta cần một cận dưới của $\lambda_1$.
:::

::: check chk:dgeo-second
1. Kiểm tra cả hai cận với đĩa đơn vị và dàn $\mathbb{Z}(s, 0) + \mathbb{Z}(0, \frac1s)$, trong đó $s \geq 1$.
2. Cho $\operatorname{covol}(\Lambda) = 1$, $\operatorname{vol} K = 2^n$ và $\lambda_1 \geq \delta$. Dùng $C_n$ để tìm một cận trên của $\lambda_n$.
3. Trong chứng minh của phần 2, vì sao ta lấy $i$ nhỏ nhất với $x \in U_i$, mà không lấy $i = n$ với mọi $x$?
:::
