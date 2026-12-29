---
title: "Định lý John"
source: content/G26-convex-geometry/09-john-ellipsoid/03-jhne-john.md
source_hash: "dbacba38"
translator: agent
reviewed_by: ""
---

## Điểm tiếp xúc

Theo @eq:jhne-affine, ta có thể dời một vật thể lồi $K$ có điểm trong sao cho $\mathcal{E}_K = B$. Khi đó $B \subseteq K$, và các điểm mà mặt cầu gặp biên của $K$ quyết định $B$ có phải là ellipsoid lớn nhất hay không. Một *điểm tiếp xúc* của $K$ là một điểm $u$ với $|u| = 1$ nằm trên biên của $K$.

::: lemma lem:jhne-contact (Điểm tiếp xúc) {lean="none: Mathlib không có điểm tiếp xúc của một vật thể lồi"}
Cho $K$ là một vật thể lồi với $B \subseteq K$, và cho $|u| = 1$. Khi đó $u$ là một điểm tiếp xúc của $K$ khi và chỉ khi $h_K(u) = 1$. Trong trường hợp này $K$ nằm trong nửa không gian $\langle x, u \rangle \le 1$.
:::

::: proof
Cho $h_K(u) = 1$. Khi đó $u \in B \subseteq K$, và $\langle (1 + t)u, u \rangle = 1 + t > h_K(u)$ với $t > 0$, nên $(1 + t)u \notin K$. Do đó $u$ nằm trên biên của $K$.

Ngược lại, cho $u$ nằm trên biên của $K$. Theo @thm:cvxh-support, có một vectơ $v \ne 0$ với $\langle x, v \rangle \le \langle u, v \rangle$ với mọi $x \in K$. Vì $B \subseteq K$, điều này cho $|v| = h_B(v) \le \langle u, v \rangle \le |u| |v| = |v|$. Vậy dấu bằng xảy ra trong bất đẳng thức Cauchy-Schwarz, và $v = |v| u$. Khi đó $h_K(u) = h_K(v)/|v| \le \langle u, v \rangle / |v| = 1$, và $h_K(u) \ge \langle u, u \rangle = 1$. Khẳng định cuối cùng là điều kiện $h_K(u) = 1$.
:::

::: definition def:jhne-decomposition (Phân tích John của ánh xạ đồng nhất) {lean="none: Mathlib có Matrix.vecMulVec cho các ma trận u u^T, và không có các phân tích như vậy"}
Cho $u_1, \dots, u_m$ là các vectơ đơn vị trong $\mathbb{R}^n$ và cho $c_1, \dots, c_m > 0$. Chúng lập thành một **phân tích John của ánh xạ đồng nhất** nếu
$$ \sum_{i=1}^m c_i u_i = 0 \qquad \text{và} \qquad \sum_{i=1}^m c_i u_i u_i^T = I . $$ {#eq:jhne-decomposition}
:::

Áp dụng đẳng thức thứ hai vào $x$ rồi lấy tích vô hướng với $x$, ta được $|x|^2 = \sum_i c_i \langle x, u_i \rangle^2$. Vết của $u_i u_i^T$ là $|u_i|^2 = 1$, nên lấy vết hai vế của đẳng thức thứ hai, ta được $\sum_i c_i = n$. Với $x = u_j$, ta được $1 = \sum_i c_i \langle u_j, u_i \rangle^2 \ge c_j$, nên mỗi $c_j \le 1$.

## Định lý

::: theorem thm:jhne-john (Định lý John) {lean="none: Mathlib không có ellipsoid John"}
Cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi với $B \subseteq K$. Khi đó $\mathcal{E}_K = B$ khi và chỉ khi có các điểm tiếp xúc $u_1, \dots, u_m$ của $K$ và các trọng số $c_1, \dots, c_m > 0$ lập thành một phân tích John của ánh xạ đồng nhất. Trong trường hợp này, $m \le n(n + 3)/2$ điểm là đủ. Nếu $K = -K$, có thể chọn các điểm theo từng cặp $\pm u_j$, với không quá $n(n + 1)/2$ cặp.
:::

Kế hoạch của chứng minh:

1. Một phân tích cho $\operatorname{tr} A \le n$ với mỗi ellipsoid $AB + b$ trong $K$, nên $\det A \le 1$.
2. Nếu không có phân tích nào, sự tách trong không gian các cặp $(G, w)$ cho một ma trận $H$ với $\operatorname{tr} H = 0$ và một vectơ $v$ với $\langle Hu, u \rangle + \langle v, u \rangle < 0$ tại mọi điểm tiếp xúc.
3. Khi đó các ellipsoid $(I + tH)B + tv$, phóng to theo hệ số $1 + O(t)$, nằm trong $K$ và có thể tích lớn hơn $B$ với $t > 0$ nhỏ.
4. Định lý Carathéodory chặn số điểm.

::: proof
*Bước 1.* Cho $u_i$ và $c_i$ lập thành một phân tích với các điểm tiếp xúc, và cho $AB + b \subseteq K$ với $A$ xác định dương. Theo @eq:jhne-support và @lem:jhne-contact, $|Au_i| + \langle b, u_i \rangle \le h_K(u_i) = 1$, và $\langle Au_i, u_i \rangle \le |Au_i|$. Nhân với $c_i$ rồi cộng lại:
$$ \operatorname{tr} A = \operatorname{tr}\Big( A \sum_i c_i u_i u_i^T \Big) = \sum_i c_i \langle Au_i, u_i \rangle \le \sum_i c_i - \Big\langle b, \sum_i c_i u_i \Big\rangle = n . $$
Bất đẳng thức giữa trung bình cộng và trung bình nhân cho các trị riêng của $A$ cho $\det A \le (\operatorname{tr} A / n)^n \le 1$. Vậy không có ellipsoid nào trong $K$ có thể tích lớn hơn $B$, và $\mathcal{E}_K = B$.

*Bước 2.* Cho $\mathcal{E}_K = B$, và gọi $C$ là tập các điểm tiếp xúc. Nếu $K \subseteq RB$, thì $\langle x, u \rangle \le \langle x, v \rangle + R|u - v|$ với $x \in K$, nên $h_K$ liên tục. Theo @lem:jhne-contact, $C = \{ u \in S^{n-1} : h_K(u) = 1 \}$, một tập compact. Nếu $C$ rỗng, thì $h_K > 1$ trên mặt cầu compact, nên $h_K \ge 1 + \delta$ trên đó với một $\delta > 0$ nào đó, và $(1 + \delta)B \subseteq K$, điều này không thể xảy ra. Gọi $W$ là không gian các cặp $(G, w)$ gồm một ma trận đối xứng $n \times n$ và một vectơ, với tích vô hướng $\operatorname{tr}(GG') + \langle w, w' \rangle$. Số chiều của nó là $n(n + 1)/2 + n = n(n + 3)/2$. Với một cơ sở trực chuẩn, $W$ là $\mathbb{R}^{n(n+3)/2}$, nên các kết quả của Chương 1 áp dụng được trong $W$. Đặt $\varphi(u) = (u u^T, u)$. Tập $\varphi(C)$ compact, nên bao lồi $\Gamma$ của nó compact (@cor:cvxh-hull-compact). Nếu $(I/n, 0) = \sum_i \lambda_i \varphi(u_i)$ với $\lambda_i > 0$, $\sum_i \lambda_i = 1$ và $u_i \in C$, thì các $u_i$ cùng các trọng số $c_i = n\lambda_i$ lập thành một phân tích. Vậy giả sử $(I/n, 0) \notin \Gamma$. Theo @thm:cvxh-separation, có $(H, v) \in W$ với
$$ \frac{\operatorname{tr} H}{n} > \max_{u \in C} \big( \operatorname{tr}(H u u^T) + \langle v, u \rangle \big) = \max_{u \in C} \big( \langle Hu, u \rangle + \langle v, u \rangle \big) . $$
Với một vectơ đơn vị $u$, ta có $\langle (H - \tau I) u, u \rangle = \langle Hu, u \rangle - \tau$. Vậy với $\tau = \operatorname{tr} H/n$, ta có thể thay $H$ bằng $H - \tau I$ và được $\operatorname{tr} H = 0$ cùng $g(u) = \langle Hu, u \rangle + \langle v, u \rangle \le -2\eta$ trên $C$ với một $\eta > 0$ nào đó.

*Bước 3.* Tập $U = \{ u \in S^{n-1} : g(u) < -\eta \}$ mở trong mặt cầu và chứa $C$. Trên tập compact $S^{n-1} \setminus U$ ta có $h_K > 1$, nên $h_K \ge 1 + \delta$ trên đó với một $\delta > 0$ nào đó. Đặt $\|H\| = \max_{|u| = 1} |Hu|$ và lấy $0 < t \le 1/(2\|H\| + 1)$. Khi đó $I + tH$ xác định dương. Đặt $\mathcal{E}_t = (I + tH)B + tv$. Với một vectơ đơn vị $u$, đẳng thức $|(I + tH)u|^2 = 1 + 2t \langle Hu, u \rangle + t^2 |Hu|^2$ và bất đẳng thức $\sqrt{1 + y} \le 1 + y/2$ cho
$$ h_{\mathcal{E}_t}(u) = |(I + tH)u| + t \langle v, u \rangle \le 1 + t g(u) + \tfrac{1}{2} t^2 \|H\|^2 . $$ {#eq:jhne-perturb}
Đặt $\lambda = (1 - t\eta/2)^{-1}$. Với $u \in U$ và $t \le \eta/\|H\|^2$ (nếu $H = 0$ thì không cần điều kiện này), @eq:jhne-perturb cho $h_{\mathcal{E}_t}(u) \le 1 - t\eta/2$, nên $\lambda h_{\mathcal{E}_t}(u) \le 1 \le h_K(u)$. Với $u \notin U$, ta có $\lambda h_{\mathcal{E}_t}(u) \le \lambda (1 + t(\|H\| + |v| + \|H\|^2))$, và số này không quá $1 + \delta \le h_K(u)$ khi $t$ nhỏ. Vậy $\lambda \mathcal{E}_t \subseteq K$ với $t > 0$ nhỏ. Thể tích của nó là $\kappa_n \lambda^n \det(I + tH)$. Gọi $\mu_1, \dots, \mu_n$ là các trị riêng của $H$; ta có $\sum_j \mu_j = 0$ và $|t\mu_j| \le 1/2$. Với $|x| \le 1/2$ ta có $\log(1 + x) \ge x - x^2$: hiệu $g_0(x) = \log(1 + x) - x + x^2$ thỏa $g_0(0) = 0$ và $g_0'(x) = x(1 + 2x)/(1 + x)$, và đạo hàm này cùng dấu với $x$. Do đó
$$ \log\big(\lambda^n \det(I + tH)\big) = -n \log\Big(1 - \frac{t\eta}{2}\Big) + \sum_j \log(1 + t\mu_j) \ge \frac{nt\eta}{2} - t^2 \sum_j \mu_j^2 , $$
và vế phải dương khi $t > 0$ nhỏ. Khi đó $\lambda \mathcal{E}_t$ là một ellipsoid trong $K$ có thể tích lớn hơn $B$. Điều này không thể xảy ra, nên $(I/n, 0) \in \Gamma$.

*Bước 4.* Các điểm $\varphi(u)$ nằm trong siêu phẳng afin $\operatorname{tr} G = 1$ của $W$, có số chiều $n(n + 3)/2 - 1$. Theo @thm:cvxh-caratheodory, $(I/n, 0)$ là một tổ hợp lồi của không quá $n(n + 3)/2$ điểm của $\varphi(C)$. Nếu $K = -K$, thì $C = -C$. Các ma trận $u u^T$ với $u \in C$ nằm trong siêu phẳng afin $\operatorname{tr} G = 1$ của không gian các ma trận đối xứng, có số chiều $n(n + 1)/2 - 1$, và $I/n$ nằm trong bao lồi của chúng. Vậy $I = \sum_j c_j u_j u_j^T$ với không quá $n(n + 1)/2$ điểm $u_j \in C$. Các điểm $\pm u_j$ với các trọng số $c_j/2$ thỏa cả hai đẳng thức của @eq:jhne-decomposition.
:::

Phép tính này cũng dùng được cho ellipsoid nhỏ nhất bao quanh một vật thể.

::: proposition prop:jhne-lowner-test (Một phép thử cho ellipsoid nhỏ nhất) {lean="none: Mathlib không có ellipsoid Löwner"}
Cho $K \subseteq B$ là một vật thể lồi, và cho $u_1, \dots, u_m \in K$ là các vectơ đơn vị với các trọng số $c_i > 0$ lập thành một phân tích John của ánh xạ đồng nhất. Khi đó mỗi ellipsoid chứa $K$ có thể tích ít nhất là $\kappa_n$. Vậy $B$ là ellipsoid Löwner của $K$.
:::

::: proof
Cho $\{ x : |Ax - b| \le 1 \}$ chứa $K$, với $A$ xác định dương. Khi đó $|Au_i - b| \le 1$, nên $\langle Au_i, u_i \rangle - \langle b, u_i \rangle \le 1$. Nhân với $c_i$ rồi cộng lại, ta được $\operatorname{tr} A \le n$. Vậy $\det A \le 1$, và thể tích $\kappa_n / \det A$ ít nhất là $\kappa_n$. Theo đẳng thức thứ hai, các $u_i$ sinh ra $\mathbb{R}^n$, và $0 = \sum_i (c_i/n) u_i$ nằm trong bao lồi của chúng, nên $K$ có điểm trong, và @cor:jhne-lowner áp dụng được.
:::

## Ví dụ

@fig:jhne-contact cho thấy một vật thể với $\mathcal{E}_K = B$: một tam giác đều bao quanh $B$, bị cắt đi một đỉnh bằng một đường thẳng không chạm $B$. Ba điểm tiếp xúc là trung điểm của ba cạnh của tam giác, và các trọng số $2/3$ của Mục 9.1 lập thành một phân tích.

::: figure fig:jhne-contact {fig=g26-jhne-contact width=0.7}
Một tam giác đều bao quanh đường tròn đơn vị, bị cắt đi một đỉnh. Đường tròn là hình elip lớn nhất của nó. Ba điểm tiếp xúc $u_1, u_2, u_3$ với các tiếp tuyến $\langle x, u_i \rangle = 1$ mang các trọng số $2/3$.
:::

*Hình lập phương.* Cho $K = [-1, 1]^n$. Khi đó $h_K(u) = \sum_i |u_i| \ge |u|$, và với một vectơ đơn vị, dấu bằng chỉ xảy ra tại $\pm e_i$. Với các trọng số $1/2$, $2n$ điểm tiếp xúc này cho $\sum_i \frac{1}{2}(e_i e_i^T + e_i e_i^T) = I$ và $\sum_i \frac{1}{2}(e_i - e_i) = 0$. Vậy $\mathcal{E}_K = B$.

*Đơn hình đều.* Cho $u_1, \dots, u_{n+1}$ là các vectơ đơn vị với $\langle u_i, u_j \rangle = -1/n$ khi $i \ne j$, ví dụ các đỉnh của một đơn hình đều có tâm $0$, co giãn về độ dài $1$. Khi đó $|\sum_i u_i|^2 = (n + 1) - (n + 1)n/n = 0$. Đặt $M = \sum_i u_i u_i^T$. Với mỗi $j$,
$$ M u_j = \sum_i \langle u_i, u_j \rangle u_i = u_j - \frac{1}{n} \sum_{i \ne j} u_i = \Big(1 + \frac{1}{n}\Big) u_j . $$
Các vectơ $u_1, \dots, u_n$ có ma trận Gram $\frac{n+1}{n} I - \frac{1}{n} J$, với $J$ là ma trận gồm toàn số $1$, và các trị riêng $1/n$ và $(n + 1)/n$ của nó dương. Vậy các $u_j$ sinh ra $\mathbb{R}^n$, và $M = \frac{n+1}{n} I$. Các trọng số $c_i = n/(n + 1)$ cho một phân tích. Tập $P = \{ x : \langle x, u_i \rangle \le 1 \text{ với mọi } i \}$ chứa $B$, và mỗi $u_i$ là một điểm tiếp xúc của $P$. Vậy $\mathcal{E}_P = B$. Thực ra $P$ là đơn hình đều có các đỉnh $-nu_j$. Các điểm này nằm trong $P$, vì $\langle -nu_j, u_i \rangle$ bằng $1$ khi $i \ne j$ và bằng $-n$ khi $i = j$. Ngược lại, với $x \in P$, đặt $t_j = (1 - \langle x, u_j \rangle)/(n + 1) \ge 0$. Khi đó $\sum_j t_j = 1$, và $\sum_j t_j (-nu_j) = \frac{n}{n+1} \sum_j \langle x, u_j \rangle u_j = \frac{n}{n+1} M x = x$.

*Đa diện chữ thập (cross-polytope).* Cho $P = \{ x : \sum_i |x_i| \le \sqrt{n} \}$. Khi đó $h_P(u) = \sqrt{n} \max_i |u_i|$, và với một vectơ đơn vị, giá trị này chỉ bằng $1$ khi mọi $|u_i| = 1/\sqrt{n}$. Vậy các điểm tiếp xúc là $2^n$ điểm $\varepsilon/\sqrt{n}$ với $\varepsilon \in \{-1, 1\}^n$. Với các trọng số $n/2^n$,
$$ \sum_\varepsilon \frac{n}{2^n} \frac{\varepsilon \varepsilon^T}{n} = \frac{1}{2^n} \sum_\varepsilon \varepsilon \varepsilon^T = I , $$
vì trung bình của $\varepsilon_j \varepsilon_k$ trên mọi bộ dấu bằng $1$ khi $j = k$ và bằng $0$ khi $j \ne k$. Tổng của các $\varepsilon$ bằng $0$. Vậy $\mathcal{E}_P = B$.

*Ngũ giác đều.* Cho $P$ là ngũ giác đều bao quanh $B$ với các điểm tiếp xúc $u_k = (\cos(2\pi k/5), \sin(2\pi k/5))$. Các tổng của $\cos(4\pi k/5)$ và của $\sin(4\pi k/5)$ trên $k = 0, \dots, 4$ bằng $0$, nên $\sum_k u_k u_k^T = \frac{5}{2} I$. Ngoài ra $\sum_k u_k = 0$, vì các tổng của $\cos(2\pi k/5)$ và của $\sin(2\pi k/5)$ bằng $0$. Vậy các trọng số $2/5$ cho một phân tích.

::: check chk:jhne-john

1. Những vectơ đơn vị nào là điểm tiếp xúc của hình vuông $[-1, 1]^2$?
2. Kiểm tra phân tích của đa diện chữ thập cho $n = 2$, với bốn điểm $(\pm 1, \pm 1)/\sqrt{2}$.
3. Cho $K = [-1, 1] \times [-2, 2]$. Có phải $\mathcal{E}_K = B$ không?
:::
