---
title: Định lý đảo của Horn
source: content/A17-matrix-analysis/04-schur-horn/03-shor-horn.md
source_hash: "5e4c0ea5"
translator: agent
reviewed_by: ""
---

Định lý Schur có một định lý đảo: mỗi danh sách $d \prec \lambda$ là đường chéo của một ma trận đối xứng thực có các trị riêng $\lambda$. Chứng minh bắt đầu với $\operatorname{diag}(\lambda)$ và đi theo các phép biến đổi T của @lem:majz-transfers. Một phép biến đổi T thay đổi hai phần tử của một danh sách, và một phép quay trong mặt phẳng của hai tọa độ thay đổi hai phần tử chéo của một ma trận. Ta thực hiện mỗi phép biến đổi T bằng một phép quay.

Với $j \ne k$ và một số thực $\theta$, cho $R = R_{jk}(\theta)$ là ma trận cỡ $n \times n$ trùng với $I$ trừ bốn phần tử
$$ r_{jj} = r_{kk} = \cos \theta , \qquad r_{jk} = -\sin \theta , \qquad r_{kj} = \sin \theta . $$
Nó là một phép quay trong mặt phẳng của $e_j$ và $e_k$, và nó là một ma trận trực giao thực.

::: lemma lem:shor-rotation (Một phép quay) {lean="none: Mathlib có các phép quay của mặt phẳng, nhưng không có phát biểu này về đường chéo"}
Cho $A$ là một ma trận đối xứng thực cỡ $n \times n$, cho $j \ne k$, và cho $t$ là một số nằm giữa $a_{jj}$ và $a_{kk}$. Khi đó với một $\theta \in [0, \pi/2]$ nào đó, ma trận $B = RAR^T$ với $R = R_{jk}(\theta)$ là đối xứng thực, có cùng các trị riêng với $A$, và có các phần tử chéo
$$ b_{jj} = t , \qquad b_{kk} = a_{jj} + a_{kk} - t , \qquad b_{ii} = a_{ii} \quad (i \ne j, k) . $$
:::

::: proof
Vì $R^T = R^{-1}$, ma trận $B$ đồng dạng với $A$, nên nó có cùng các trị riêng, và $B^T = RA^TR^T = B$. Với $i \ne j, k$, ta có $R^Te_i = e_i$, nên $b_{ii} = e_i^TRAR^Te_i = e_i^TAe_i = a_{ii}$. Hàng $j$ của $R$ là $\cos \theta \, e_j^T - \sin \theta \, e_k^T$, nên
$$ b_{jj} = g(\theta) = a_{jj} \cos^2 \theta - 2a_{jk} \sin \theta \cos \theta + a_{kk} \sin^2 \theta . $$
Hàm $g$ liên tục, với $g(0) = a_{jj}$ và $g(\pi/2) = a_{kk}$. Theo @thm:intermediate-value, có một $\theta \in [0, \pi/2]$ với $g(\theta) = t$. Vết của $A$ và của $B$ bằng nhau, và mọi phần tử chéo trừ các phần tử tại $j$ và $k$ cũng bằng nhau. Vậy $b_{kk} = a_{jj} + a_{kk} - t$.
:::

Ở đây phần tử $a_{jk}$ có thể là một số thực bất kỳ. Nếu $a_{jk} \ne 0$, hàm $g$ có thể ra khỏi khoảng giữa $a_{jj}$ và $a_{kk}$ với một số $\theta$, nhưng nó nhận mỗi giá trị trong khoảng này.

::: theorem thm:shor-horn (Horn) {lean="none: Mathlib không có tính trội"}
Cho $d, \lambda \in \mathbb{R}^n$ với $d \prec \lambda$. Khi đó có một ma trận đối xứng thực cỡ $n \times n$ có đường chéo $d$ và các trị riêng $\lambda_1, \dots, \lambda_n$. Có thể chọn nó có dạng $Q \operatorname{diag}(\lambda^\downarrow) Q^T$, trong đó $Q$ là một ma trận hoán vị nhân với một tích của nhiều nhất $n - 1$ phép quay $R_{jk}(\theta)$.
:::

::: proof
Kế hoạch: bắt đầu với $\operatorname{diag}(\lambda^\downarrow)$ và đi theo các phép biến đổi T của phần 1 của @lem:majz-transfers, mỗi phép bằng một phép quay. Cuối cùng, xếp đường chéo theo thứ tự của $d$.

Đặt $x = d^\downarrow$ và $y = \lambda^\downarrow$. Tính trội chỉ phụ thuộc vào các thứ tự giảm dần, nên $x \prec y$, và cả hai danh sách đều giảm. Nếu $x = y$, và trường hợp này bao gồm $n = 1$, thì đặt $A_0 = \operatorname{diag}(y)$ và chuyển tới đoạn cuối với $r = 0$. Nếu không, phần 1 của @lem:majz-transfers cho các phép biến đổi T $T_1, \dots, T_r$ với $r \le n - 1$ và các danh sách $y^{(m)} = T_m \cdots T_1 y$, với $y^{(0)} = y$ và $y^{(r)} = x$.

Ta dựng các ma trận đối xứng thực $A_0, \dots, A_r$ có các trị riêng $y_1, \dots, y_n$ sao cho $A_m$ có đường chéo $y^{(m)}$. Đặt $A_0 = \operatorname{diag}(y)$. Cho $1 \le m \le r$, và cho $T_m = sI + (1 - s)P_{jk}$ với $0 \le s \le 1$. Viết $p = y^{(m - 1)}_j$ và $q = y^{(m - 1)}_k$. Khi đó $y^{(m)}$ trùng với $y^{(m - 1)}$ ở ngoài $j$ và $k$, và
$$ y^{(m)}_j = sp + (1 - s)q , \qquad y^{(m)}_k = (1 - s)p + sq = p + q - y^{(m)}_j . $$
Số $y^{(m)}_j$ nằm giữa $p$ và $q$, là các phần tử chéo của $A_{m - 1}$ tại $j$ và $k$. Vậy @lem:shor-rotation với $t = y^{(m)}_j$ cho một phép quay $R_m$ sao cho $A_m = R_mA_{m - 1}R_m^T$ có đường chéo $y^{(m)}$ và có cùng các trị riêng với $A_{m - 1}$.

Ma trận $A_r = (R_r \cdots R_1) \operatorname{diag}(y) (R_r \cdots R_1)^T$ có đường chéo $x$. Danh sách $d$ là một cách sắp lại của $x$, nên $d = Px$ với một ma trận hoán vị $P$, trong đó $d_i = x_{\pi(i)}$ với một hoán vị $\pi$. Ma trận $PA_rP^T$ có các phần tử $(A_r)_{\pi(i)\pi(l)}$, nên đường chéo của nó là $d$. Nó là đối xứng thực với cùng các trị riêng, và $Q = PR_r \cdots R_1$ có dạng đã phát biểu.
:::

Với các bước của @lem:majz-transfers, thật ra phần tử $a_{jk}$ trong bổ đề luôn bằng $0$. Vậy $g(\theta) = p \cos^2 \theta + q \sin^2 \theta$, và phép quay tác động lên đường chéo đúng như $T_m$, với $s = \cos^2 \theta$. Gọi hai vị trí là được nối khi một chuỗi các phép quay trước đó liên kết chúng. Một phần tử $a_{jk} \ne 0$ đòi hỏi $j$ và $k$ được nối. Mỗi phép quay nối hai nhóm vị trí và làm cho một trong hai vị trí của nó trùng với $x$ mãi mãi. Vậy mỗi nhóm có nhiều nhất một vị trí khác $x$. Hai vị trí $j$ và $k$ của một bước đều khác $x$, nên chúng không được nối. Chứng minh ở trên không cần nhận xét này.

Hàm `Horn` của `examples/A17/schurhorn` thực hiện phương pháp này. Các phép thử của nó kiểm tra hai ví dụ dưới đây và nhiều danh sách ngẫu nhiên $d \prec \lambda$.

## Hai ví dụ

Lấy $\lambda = (3, 1, 0)$ và $d = (2, 1, 1)$. Phần 1 của @lem:majz-transfers thực hiện một bước, với $j = 1$, $k = 3$ và $\delta = \min(3 - 2, 1 - 0) = 1$. Phép quay $R_{13}(\theta)$ với $\cos^2 \theta = 2/3$ cho
$$ A = \begin{pmatrix} 2 & 0 & \sqrt 2 \\ 0 & 1 & 0 \\ \sqrt 2 & 0 & 1 \end{pmatrix} . $$
Khối của các vị trí $1$ và $3$ có vết $3$ và định thức $0$, nên các trị riêng của nó là $3$ và $0$.

Bây giờ lấy danh sách đều $d = (4/3, 4/3, 4/3)$. Ở đây một phép quay là không đủ, vì một phép quay của $\operatorname{diag}(3, 1, 0)$ giữ một phần tử chéo trong $\{3, 1, 0\}$. Phương pháp thực hiện hai bước, như trong @fig:shor-rotation. Bước thứ nhất có $j = 1$, $k = 2$ và $\delta = \min(3 - 4/3, 4/3 - 1) = 1/3$, nên nó cho danh sách $(8/3, 4/3, 0)$. Phép quay $R_{12}(\theta)$ với $3\cos^2 \theta + \sin^2 \theta = 8/3$, tức là $\cos^2 \theta = 5/6$, cho
$$ A_1 = \begin{pmatrix} 8/3 & \sqrt 5/3 & 0 \\ \sqrt 5/3 & 4/3 & 0 \\ 0 & 0 & 0 \end{pmatrix} . $$
Bước thứ hai có $j = 1$, $k = 3$ và $\delta = \min(8/3 - 4/3, 4/3 - 0) = 4/3$. Ở đây $a_{13} = 0$, và $R_{13}(\pi/4)$ cho
$$ A_2 = \begin{pmatrix} 4/3 & \sqrt{10}/6 & 4/3 \\ \sqrt{10}/6 & 4/3 & \sqrt{10}/6 \\ 4/3 & \sqrt{10}/6 & 4/3 \end{pmatrix} . $$
Ta có thể kiểm tra kết quả trực tiếp. Hàng $1$ và hàng $3$ bằng nhau, nên $0$ là một trị riêng. Vết là $4$, và $\operatorname{tr}(A_2^2)$, tổng bình phương của mọi phần tử, là $5 \cdot \tfrac{16}{9} + 4 \cdot \tfrac{10}{36} = 10$. Vậy hai trị riêng còn lại $\mu, \nu$ có $\mu + \nu = 4$ và $\mu^2 + \nu^2 = 10$, và chúng là $3$ và $1$.

::: figure fig:shor-rotation {fig=a17-shor-rotation width=0.95}
Hai bước của phương pháp với các trị riêng $3, 1, 0$ và đường chéo $(4/3, 4/3, 4/3)$. Bên trái: dưới $R_{12}(\theta)$, các phần tử $(1, 1)$ và $(2, 2)$ đi từ $3$ và $1$ về phía $1$ và $3$, và phần tử $(1, 1)$ đạt $8/3$ tại chỗ $\cos^2 \theta = 5/6$. Bên phải: dưới $R_{13}(\theta)$, các phần tử $(1, 1)$ và $(3, 3)$ đi từ $8/3$ và $0$, và chúng gặp nhau tại $4/3$ tại chỗ $\theta = \pi/4$. Các phần tử mà phép quay không chạm tới thì không đổi.
:::

## Mọi đường chéo

Định lý Schur và định lý Horn cùng nhau mô tả mọi đường chéo cùng một lúc.

::: corollary cor:shor-image (Tập mọi đường chéo) {lean="none: Mathlib không có tính trội"}
Cho $\lambda \in \mathbb{R}^n$. Các đường chéo của các ma trận Hermite có các trị riêng $\lambda_1, \dots, \lambda_n$ chính là các danh sách $d \prec \lambda$. Đó là các điểm của bao lồi của các hoán vị của $\lambda$, tức là các trung bình của các hoán vị này với các trọng số $\ge 0$ có tổng $1$. Các ma trận đối xứng thực có các trị riêng này cho cùng một tập các đường chéo.
:::

::: proof
Cho $D_{\mathbb{C}}$ và $D_{\mathbb{R}}$ là tập các đường chéo của các ma trận Hermite và của các ma trận đối xứng thực có các trị riêng này. Cho $M$ là tập các danh sách $d \prec \lambda$. Mỗi ma trận đối xứng thực là ma trận Hermite, nên $D_{\mathbb{R}} \subseteq D_{\mathbb{C}}$. @thm:shor-schur cho $D_{\mathbb{C}} \subseteq M$, và @thm:shor-horn cho $M \subseteq D_{\mathbb{R}}$. Vậy ba tập này bằng nhau. Theo phần 4 của @thm:majz-hlp, $M$ là bao lồi của các danh sách $P\lambda$ với $P$ là ma trận hoán vị.
:::

Vậy tập mọi đường chéo là đa diện hoán vị của $\lambda$, như trong @sec:majz-equivalences, và @fig:shor-hexagon cho thấy nó với $\lambda = (3, 1, 0)$. Các đỉnh của nó là các đường chéo của các ma trận chéo $P \operatorname{diag}(\lambda) P^T$.

Các phép chiếu là một trường hợp đặc biệt. Một ma trận Hermite $P$ là phép chiếu trực giao lên một không gian con nào đó có số chiều $k$ khi và chỉ khi các trị riêng của nó là $1$, $k$ lần, và $0$, $n - k$ lần. Thật vậy, với phép chiếu lên một không gian con $W$, một cơ sở trực chuẩn của $W$, nối tiếp bởi một cơ sở trực chuẩn của $W^\perp$, là một cơ sở riêng với các trị riêng này. Ngược lại, nếu $P = \sum_{i \le k} u_iu_i^*$ với một cơ sở riêng trực chuẩn $u_1, \dots, u_n$, thì $P$ là phép chiếu lên bao tuyến tính của $u_1, \dots, u_k$ theo @prop:orth-projection-formula.

::: corollary cor:shor-projection (Đường chéo của một phép chiếu) {lean="none: Mathlib có các phép chiếu trực giao, nhưng không có tính trội"}
Cho $0 \le k \le n$ và $d \in \mathbb{R}^n$. Có một phép chiếu trực giao hạng $k$ trên $\mathbb{C}^n$ có đường chéo $d$ khi và chỉ khi $0 \le d_i \le 1$ với mỗi $i$ và $d_1 + \dots + d_n = k$. Điều tương tự đúng trên $\mathbb{R}^n$.
:::

::: proof
Cho $e \in \mathbb{R}^n$ có $k$ phần tử $1$ và $n - k$ phần tử $0$. Theo nhận xét ở trên và @cor:shor-image, ta phải chỉ ra rằng $d \prec e$ khi và chỉ khi hai điều kiện đúng. Nếu $d \prec e$, thì các tổng toàn bộ bằng nhau, và phần 3 của @prop:majz-order đặt mỗi $d_i$ giữa $0$ và $1$. Ngược lại, cho $0 \le d_i \le 1$ và $\sum_i d_i = k$. Với $1 \le m \le n$, ta có $S_m(d) \le m$, vì mỗi phần tử nhiều nhất bằng $1$, và $S_m(d) \le S_n(d) = k$, vì các phần tử đều $\ge 0$. Vậy $S_m(d) \le \min(m, k) = S_m(e)$, và $d \prec e$.
:::

Với $k = 0$, các điều kiện buộc $d = 0$, và phép chiếu là $0$. Với $k = n$, chúng buộc $d = (1, \dots, 1)$, và phép chiếu là $I$. Với $n = 3$ và $k = 2$, danh sách đều $(2/3, 2/3, 2/3)$ được phép. Phép chiếu lên mặt phẳng $x_1 + x_2 + x_3 = 0$ là $P = I - \tfrac13 \mathbf{1}\mathbf{1}^T$, và đường chéo của nó là $(2/3, 2/3, 2/3)$.

::: check chk:shor-horn
1. Chạy phương pháp với $\lambda = (4, 2, 0)$ và $d = (3, 2, 1)$. Nó cần bao nhiêu phép quay?
2. Chỉ ra rằng $\operatorname{diag}(\lambda)$ sau khi liên hợp bởi $R_{jk}(\theta)$ có phần tử $(\lambda_j - \lambda_k) \sin \theta \cos \theta$ tại vị trí $(j, k)$.
3. Có một phép chiếu hạng $2$ trên $\mathbb{C}^4$ có đường chéo $(1, 1/2, 1/2, 0)$ không? Có phép chiếu nào như vậy có đường chéo $(1, 1, 1/2, -1/2)$ không?
:::
