---
title: "Các góc của một phép quay"
source: content/G12-lie-groups/08-maximal-tori/01-mtor-opening.md
source_hash: "5cb93a24"
translator: agent
reviewed_by: ""
---

Cho $R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$. Với các góc $\theta_1, \dots, \theta_n$, cho $R(\theta_1, \dots, \theta_n)$ là ma trận với các khối $R(\theta_1), \dots, R(\theta_n)$ dọc theo đường chéo. Với cỡ lẻ, nó có thêm một khối, là số $1$, ở cuối. Vậy $R(\theta_1, \dots, \theta_n)$ nằm trong $SO(2n)$ hoặc trong $SO(2n + 1)$. Ngữ cảnh cho biết đó là nhóm nào.

::: proposition prop:mtor-angles (Các góc của một phép quay) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
1. Cho $m = 2n$ hoặc $m = 2n + 1$. Với mỗi $Q \in SO(m)$ có $P \in SO(m)$ và các góc với $P^{-1}QP = R(\theta_1, \dots, \theta_n)$.
2. Cho $m = 2n + 1$. Khi đó $R(\theta_1, \dots, \theta_n)$ và $R(\theta'_1, \dots, \theta'_n)$ liên hợp với nhau trong $SO(m)$ khi và chỉ khi các góc trùng nhau, sai khác thứ tự, dấu và các bội của $2\pi$.
:::

::: proof
*Phần 1.* Một ma trận trực giao là chuẩn tắc. Theo @cor:spec-real-normal-form, có một cơ sở trực chuẩn mà trong đó $Q$ có các khối cấp $1$ và $2$. Các khối cấp $1$ là $\pm 1$, còn các khối cấp $2$ trực giao và có hai trị riêng không thực, nên chúng có dạng $R(\theta)$. Vì $\det Q = 1$, số các phần tử $-1$ là chẵn. Hai phần tử trong số đó tạo thành một khối $R(\pi)$. Hai phần tử $1$ tạo thành một khối $R(0)$. Nếu $m$ lẻ, còn lại một phần tử $1$, và ta đặt nó ở cuối. Các vectơ cơ sở là các cột của một ma trận trực giao $P$. Nếu $\det P = -1$, đổi dấu cột thứ nhất. Điều này thay $\theta_1$ bằng $-\theta_1$. Với $m = 1$ không có gì phải chứng minh.

*Phần 2.* Các trị riêng của $R(\theta_1, \dots, \theta_n)$ là $1$ và các cặp $e^{\pm i\theta_1}, \dots, e^{\pm i\theta_n}$. Các ma trận liên hợp có cùng các trị riêng với cùng các bội. Nếu ta bỏ đi một trị riêng $1$, phần còn lại xác định các cặp, và các cặp xác định các góc, sai khác thứ tự và dấu. Đảo lại, ma trận đổi chỗ hai mặt phẳng tọa độ sẽ hoán vị bốn vectơ cơ sở bằng hai phép đổi chỗ, nên định thức của nó là $1$. Cho $D$ là ma trận đường chéo với một phần tử $-1$ ở vị trí thứ hai của một mặt phẳng, một $-1$ nữa ở vị trí cuối cùng, và $1$ ở các chỗ khác. Khi đó $\det D = 1$, và phép liên hợp bởi $D$ đổi dấu một góc.
:::

::: example ex:mtor-shift (Phép dịch vòng)
Cho $Q\mathbf{e}_j = \mathbf{e}_{j+1}$ với các chỉ số $0, \dots, 4$ modulo $5$. Vậy $(Qv)_j = v_{j-1}$. Với $k = 1, 2$, cho $c_k$ và $s_k$ là các vectơ với các tọa độ $\cos(2\pi jk/5)$ và $\sin(2\pi jk/5)$. Với $\varphi = 72^\circ \cdot k$, các công thức cộng cho
$$ Qc_k = \cos\varphi \; c_k + \sin\varphi \; s_k , \qquad Qs_k = -\sin\varphi \; c_k + \cos\varphi \; s_k . $$ {#eq:mtor-shift}
Các vectơ $c_1, s_1, c_2, s_2$ và $(1, 1, 1, 1, 1)$ trực giao với nhau. Vậy $Q$ liên hợp với $R(72^\circ, 144^\circ)$. Bình phương $Q^2$ có các góc $144^\circ$ và $288^\circ$, góc sau là $-72^\circ$ modulo $360^\circ$. Theo @prop:mtor-angles, $Q$ và $Q^2$ liên hợp với nhau. Thật vậy, hoán vị $j \mapsto 2j$ của các tọa độ đưa phép dịch này đến phép dịch kia.
:::

Với $\mathbb{R}^5$, các phép đổi của cặp $(\theta_1, \theta_2)$ tạo thành một nhóm: hai thứ tự và bốn cách chọn dấu, nên có tám phép đổi. Chúng là các phép đối xứng của hình vuông $|\theta_1| \le \pi$, $|\theta_2| \le \pi$. Đây là nhóm Weyl đầu tiên của chương. Một lớp liên hợp của $SO(5)$ là một điểm của tam giác $\pi \ge \theta_1 \ge \theta_2 \ge 0$.

::: pitfall pit:mtor-even (Số chiều chẵn)
Phần 2 sai với $m$ chẵn. Trong $\mathbb{R}^4$, cho $A = R(90^\circ, 90^\circ)$ và $B = R(90^\circ, -90^\circ)$. Với $D = \operatorname{diag}(1, 1, 1, -1)$ ta có $DAD^{-1} = B$. Giả sử cũng có $gAg^{-1} = B$ với $g \in SO(4)$. Khi đó $D^{-1}g$ giao hoán với $A$. Vì $A^2 = -I$, ánh xạ $D^{-1}g$ là tuyến tính phức với cấu trúc phức $A$ trên $\mathbb{R}^4$. Vậy định thức thực của nó là bình phương giá trị tuyệt đối của định thức phức, và nó dương. Nhưng $\det(D^{-1}g) = -1$. Khi số chiều chẵn, không có vectơ cuối cùng nào có thể nhận dấu thứ hai, nên các dấu đổi theo từng cặp.
:::

Phần trên dùng các trị riêng của ma trận. Phần còn lại của chương tìm các đối tượng tương tự trong mỗi nhóm compact liên thông $G$. Đó là một xuyến $T$ gặp mỗi lớp liên hợp, một nhóm hữu hạn $W$ tác động trên $T$, và tập $T/W$ các lớp.

::: check chk:mtor-opening
1. Một phép quay của $\mathbb{R}^3$ xoay một góc $\theta$ quanh trục $u$. Một phép quay khác xoay một góc $-\theta$ quanh cùng trục đó. Chúng có liên hợp với nhau trong $SO(3)$ không?
2. Ánh xạ $-I$ trên $\mathbb{R}^4$ có các góc nào?
3. Phép liên hợp trong $SO(4)$ cho phép các phép đổi nào của hai góc, và có bao nhiêu phép đổi như vậy?
:::
