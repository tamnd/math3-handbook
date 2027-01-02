---
title: Hai ma trận bất kỳ
source: content/A17-matrix-analysis/06-spectral-perturbation/05-pert-elsner.md
source_hash: "a3bf799f"
translator: agent
reviewed_by: ""
---

Định lý của Bauer và Fike cần một ma trận $A$ chéo hóa được, và cận của nó tăng theo $\kappa(X)$. Với ma trận lũy linh $N$ của ví dụ mở đầu thì hoàn toàn không có $X$ nào. Một thay đổi cỡ $\varepsilon = 10^{-10}$ đã làm các trị riêng của nó dịch chuyển một khoảng $\varepsilon^{1/10} = 0.1$. Vậy nói chung với các ma trận cỡ $n \times n$, một cận với tốc độ $\lVert A - B \rVert$ không thể đúng, và điều tốt nhất ta có thể hy vọng là tốc độ $\lVert A - B \rVert^{1/n}$. Mục này chứng minh một cận với tốc độ này cho hai ma trận bất kỳ. Công cụ là một cận cho các định thức.

## Bất đẳng thức Hadamard

::: lemma lem:pert-hadamard (Bất đẳng thức Hadamard) {lean="none: Mathlib chỉ có bất đẳng thức Hadamard cho các ma trận nửa xác định dương, không có dạng này cho các cột"}
Cho $M \in M_n$ có các cột $m_1, \dots, m_n$. Khi đó
$$ |\det M| \le \lVert m_1 \rVert \, \lVert m_2 \rVert \cdots \lVert m_n \rVert . $$ {#eq:pert-hadamard}
:::

::: proof
Nếu các cột phụ thuộc tuyến tính, thì $\det M = 0$, và bất đẳng thức đúng. Nếu không, áp dụng quá trình Gram-Schmidt (@alg:cip-gram-schmidt) cho $m_1, \dots, m_n$. Nó cho $M = QR$, trong đó $Q$ có các cột trực chuẩn và $R$ là ma trận tam giác trên với các phần tử đường chéo $r_{jj} = \lVert w_j \rVert > 0$. Ma trận $Q$ là ma trận unita, nên $|\det Q|^2 = \det(Q^*Q) = 1$. Định thức của một ma trận tam giác là tích các phần tử đường chéo của nó. Vậy
$$ |\det M| = |\det Q| \, |\det R| = r_{11}r_{22} \cdots r_{nn} . $$
Ở bước 6 của thuật toán, $m_j = w_j + \sum_{k < j} r_{kj}q_k$, và $w_j$ trực giao với $q_1, \dots, q_{j-1}$. Theo định lý Pythagoras,
$$ \lVert m_j \rVert^2 = \lVert w_j \rVert^2 + \sum_{k < j} |r_{kj}|^2 \ge r_{jj}^2 . $$
Nhân các cận này với $j = 1, \dots, n$.
:::

Chứng minh cho thấy khi nào đẳng thức xảy ra. Nếu không có cột nào bằng $0$, thì đẳng thức xảy ra khi và chỉ khi mọi $r_{kj}$ với $k < j$ đều bằng $0$, tức là khi các cột trực giao. Chẳng hạn, $M = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ có $\det M = 1$, và tích các độ dài của các cột của nó là $\sqrt2$.

## Định lý của Elsner

Như trong phần còn lại của chương, $\lVert \cdot \rVert$ là chuẩn toán tử ứng với các độ dài Euclid.

::: theorem thm:pert-elsner (Cận Elsner) {lean="none: Mathlib không có cận nào dạng này cho các trị riêng của hai ma trận"}
Cho $A, B \in M_n$, và cho $\alpha_1, \dots, \alpha_n$ là các trị riêng của $A$. Khi đó mỗi trị riêng $\mu$ của $B$ thỏa mãn
$$ \min_{1 \le i \le n} |\alpha_i - \mu| \le \bigl(\lVert A \rVert + \lVert B \rVert\bigr)^{1 - 1/n} \, \lVert A - B \rVert^{1/n} . $$ {#eq:pert-elsner}
:::

::: proof
Cho $v$ là một vectơ đơn vị với $Bv = \mu v$. Khi đó $|\mu| = \lVert Bv \rVert \le \lVert B \rVert$. Bổ sung $v$ thành một cơ sở trực chuẩn $v = u_1, u_2, \dots, u_n$ của $\mathbb{C}^n$. Chẳng hạn, áp dụng quá trình Gram-Schmidt cho danh sách $v, e_1, \dots, e_n$ sau khi ta bỏ đi mỗi vectơ nằm trong bao tuyến tính của các vectơ đứng trước nó. Vectơ đầu tiên vẫn là $v$, vì $\lVert v \rVert = 1$. Gọi $U$ là ma trận unita có các cột $u_1, \dots, u_n$.

Đa thức đặc trưng của $A - \mu I$ là $\det(zI - A + \mu I)$, nên các nghiệm của nó là các số $\alpha_i - \mu$. Theo @thm:trace-det-eigenvalues và $|\det U| = 1$,
$$ \prod_{i=1}^n |\alpha_i - \mu| = |\det(A - \mu I)| = |\det\bigl((A - \mu I)U\bigr)| . $$
Cột đầu của $(A - \mu I)U$ là $(A - \mu I)v = Av - Bv = (A - B)v$, với độ dài nhiều nhất là $\lVert A - B \rVert$. Các cột khác là $(A - \mu I)u_j$, với độ dài nhiều nhất là $\lVert A - \mu I \rVert \le \lVert A \rVert + |\mu| \le \lVert A \rVert + \lVert B \rVert$. Theo @lem:pert-hadamard,
$$ \Bigl(\min_i |\alpha_i - \mu|\Bigr)^n \le \prod_{i=1}^n |\alpha_i - \mu| \le \lVert A - B \rVert \, \bigl(\lVert A \rVert + \lVert B \rVert\bigr)^{n-1} . $$
Lấy căn bậc $n$.
:::

Cận này đối xứng theo $A$ và $B$, nên mỗi trị riêng của $A$ cũng gần một trị riêng của $B$ chừng ấy. Với $n = 1$ nó nói rằng $|a - b| \le |a - b|$. Số mũ $1/n$ không thể làm lớn hơn: @exr:pert-exponent dùng ma trận $N + \varepsilon E$ của ví dụ mở đầu để chỉ ra điều này. Định lý không nói rằng các cặp trị riêng gần nhau tạo thành một cách ghép cặp. Hai trị riêng của $B$ có thể gần cùng một trị riêng của $A$, và một trị riêng thứ ba của $A$ có thể không có trị riêng nào của $B$ ở gần nó. Để có một cận cho khoảng cách ghép cặp, ta đi từ $A$ đến $B$ dọc theo một đoạn thẳng và dùng tính liên tục của Mục 6.2.

## Một cận cho khoảng cách ghép cặp

::: corollary cor:pert-matching (Một cận cho khoảng cách ghép cặp) {lean="none: Mathlib không có khoảng cách ghép cặp trên các trị riêng của một ma trận"}
Cho $A, B \in M_n$ và $M = \max(\lVert A \rVert, \lVert B \rVert)$. Khi đó
$$ d\bigl(\Lambda(A), \Lambda(B)\bigr) \le (2n - 1) \, (2M)^{1 - 1/n} \, \lVert A - B \rVert^{1/n} . $$ {#eq:pert-matching-bound}
:::

::: proof
Nếu $A = B$, cả hai vế bằng $0$. Cho $A \ne B$, nên $M > 0$. Đặt
$$ r = (2M)^{1 - 1/n} \, \lVert A - B \rVert^{1/n} > 0 , \qquad A(t) = (1 - t)A + tB \quad (0 \le t \le 1) . $$

*Bước 1: mọi trị riêng nằm trong các đĩa.* Với mỗi $t$ ta có $\lVert A(t) \rVert \le (1 - t)\lVert A \rVert + t\lVert B \rVert \le M$ và $\lVert A(t) - A \rVert = t\lVert A - B \rVert \le \lVert A - B \rVert$. Vậy @thm:pert-elsner, áp dụng cho $A$ và $A(t)$, đặt mỗi trị riêng của $A(t)$ vào một trong các đĩa đóng
$$ D_i = \{ z \in \mathbb{C} : |z - \alpha_i| \le r \} \qquad (i = 1, \dots, n) . $$

*Bước 2: các nhóm đĩa.* Gọi hai chỉ số $i$ và $j$ là kề nhau nếu các đĩa $D_i$ và $D_j$ gặp nhau, tức là nếu $|\alpha_i - \alpha_j| \le 2r$. Gọi $i$ và $j$ là liên thông nếu có một dãy $i = k_0, k_1, \dots, k_s = j$ trong đó mỗi chỉ số kề với chỉ số tiếp theo. Điều này chia $\{1, \dots, n\}$ thành các nhóm. Với một nhóm $G$, gọi $U_G$ là hợp của các đĩa $D_i$ với $i \in G$. Nếu $G$ và $H$ là hai nhóm khác nhau, $x \in D_i$ với $i \in G$ và $y \in D_j$ với $j \in H$, thì $i$ và $j$ không kề nhau, nên
$$ |x - y| \ge |\alpha_i - \alpha_j| - |x - \alpha_i| - |y - \alpha_j| \ge |\alpha_i - \alpha_j| - 2r > 0 . $$
Gọi $\eta > 0$ là số nhỏ nhất trong các số $|\alpha_i - \alpha_j| - 2r$ trên mọi cặp $i$, $j$ thuộc các nhóm khác nhau. Nếu chỉ có một nhóm, đặt $\eta = 1$. Khi đó hai điểm thuộc hai tập khác nhau $U_G$ và $U_H$ cách nhau ít nhất là $\eta$. Đặc biệt các tập $U_G$ không giao nhau.

*Bước 3: mỗi nhóm giữ nguyên số trị riêng của nó.* Với một nhóm $G$, gọi $N_G(t)$ là số phần tử của danh sách $\Lambda(A(t))$ nằm trong $U_G$. Cố định $t_0 \in [0, 1]$. Ánh xạ $t \mapsto A(t)$ là liên tục, nên phần 3 của @cor:pert-continuity cho một $\rho > 0$ với $d(\Lambda(A(t)), \Lambda(A(t_0))) < \eta$ khi $|t - t_0| < \rho$. Với những $t$ như vậy, chọn một cách ghép cặp có mọi cặp ngắn hơn $\eta$. Theo Bước 1, cả hai phần tử của mỗi cặp nằm trong các tập $U_H$, và chúng cách nhau ít hơn $\eta$, nên chúng nằm trong cùng một tập. Vậy cách ghép cặp này ghép các phần tử của $\Lambda(A(t))$ trong $U_G$ với các phần tử của $\Lambda(A(t_0))$ trong $U_G$, một đối một. Điều này cho $N_G(t) = N_G(t_0)$.

Vậy $N_G$ là hằng số ở gần mỗi điểm. Khi đó nó liên tục trên $[0, 1]$, và các giá trị của nó là các số nguyên. Giả sử $N_G(0) \ne N_G(1)$. Số $y = \min(N_G(0), N_G(1)) + \frac12$ nằm giữa chúng, và @thm:intermediate-value cho một $t$ với $N_G(t) = y$. Số này không phải là số nguyên, mâu thuẫn. Vậy $N_G(1) = N_G(0)$. Các trị riêng của $A(0) = A$ trong $U_G$ là các $\alpha_i$ với $i \in G$, vì mỗi $\alpha_j$ khác nằm trong một tập $U_H$ khác. Vậy $N_G(0)$ là số $m$ các chỉ số trong $G$, và $B$ có đúng $m$ trị riêng trong $U_G$, tính cả bội.

*Bước 4: cách ghép cặp.* Trong mỗi nhóm $G$, ghép $m$ số $\alpha_i$ với $i \in G$ với $m$ trị riêng của $B$ trong $U_G$, theo một thứ tự bất kỳ. Các tập $U_G$ rời nhau, và mỗi tập chứa số trị riêng của $B$ bằng số chỉ số của nhóm của nó. Vậy mỗi trị riêng của $B$ được dùng đúng một lần, và gộp lại các cách ghép cặp này ghép $\Lambda(A)$ với $\Lambda(B)$. Giả sử $\alpha_i$ được ghép với $\beta$, trong đó $i \in G$ và $\beta \in D_j$ với $j \in G$. Một dãy ngắn nhất từ $i$ đến $j$ dùng mỗi chỉ số nhiều nhất một lần, nên nó có nhiều nhất $m - 1$ cặp chỉ số kề nhau liên tiếp. Mỗi cặp như vậy làm tâm thay đổi nhiều nhất là $2r$. Vậy
$$ |\alpha_i - \beta| \le |\alpha_i - \alpha_j| + |\alpha_j - \beta| \le 2(m - 1)r + r = (2m - 1)r \le (2n - 1)r . $$
Vậy $d(\Lambda(A), \Lambda(B)) \le (2n - 1)r$.
:::

Chứng minh dùng tính liên tục của Mục 6.2 một cách cốt yếu. Nó theo dõi mỗi nhóm trị riêng dọc theo đoạn thẳng từ $A$ đến $B$, mặc dù không có trị riêng riêng lẻ nào nhất thiết là một hàm liên tục của $t$. @fig:pert-matching cho thấy các nhóm với một ma trận cỡ $5 \times 5$.

::: example ex:pert-matching-groups (Ba trị riêng bằng nhau và hai trị riêng khác)
Cho $A$ là ma trận chéo khối với các khối $J = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$ và $\operatorname{diag}(1.1, 1.1 + 0.6i)$. Các trị riêng của nó là $0, 0, 0, 1.1, 1.1 + 0.6i$, và $\lVert A \rVert = |1.1 + 0.6i| \approx 1.253$, vì $\lVert J \rVert = 1$. Cho $B = A + E$ với $\lVert E \rVert = 10^{-3}$, trong đó $E$ có phần tử $10^{-3}$ tại vị trí $(3, 1)$ và các số 0 ở mọi chỗ khác. Khối $J$ đổi thành một ma trận có đa thức đặc trưng $z^3 - 10^{-3}$, nên $B$ có các trị riêng $0.1$, $0.1\omega$ và $0.1\omega^2$ với $\omega = e^{2\pi i/3}$, cùng $1.1$ và $1.1 + 0.6i$. Chương trình của chúng tôi cho $\lVert B \rVert \approx 1.253$ và $r \approx 0.524$. Đĩa quanh $0$ không gặp đĩa quanh $1.1$ và cũng không gặp đĩa quanh $1.1 + 0.6i$, vì $1.1 > 2r$ và $|1.1 + 0.6i| \approx 1.253 > 2r$. Các đĩa quanh $1.1$ và $1.1 + 0.6i$ gặp nhau. Vậy có hai nhóm: ba tâm bằng nhau $0$, và hai tâm $1.1$ và $1.1 + 0.6i$. Cách ghép cặp tốt nhất ghép $0$ với ba số $0.1\omega^k$, nên $d(\Lambda(A), \Lambda(B)) = 0.1$. Hệ quả cho cận $9r \approx 4.7$.
:::

::: figure fig:pert-matching {fig=a17-pert-matching width=0.95}
Các ma trận của @ex:pert-matching-groups. Các chấm đen là các trị riêng của $A$, với $0$ ba lần, và các đĩa tô bóng có bán kính $r \approx 0.524$ của chứng minh. Các vòng xanh dương là các trị riêng của $B$, và các đoạn thẳng ngắn nối các cặp của cách ghép cặp tốt nhất. Các đĩa tạo thành hai nhóm, và mỗi nhóm chứa số trị riêng của $B$ bằng số trị riêng của $A$: ba trong nhóm của $0$, hai trong nhóm kia.
:::

Thừa số $2n - 1$ trong @eq:pert-matching-bound không phải là thừa số tốt nhất. Một lập luận tinh tế hơn dọc theo cùng đoạn thẳng cho
$$ d\bigl(\Lambda(A), \Lambda(B)\bigr) \le 2^{2 - 1/n} \bigl(\lVert A \rVert + \lVert B \rVert\bigr)^{1 - 1/n} \, \lVert A - B \rVert^{1/n} , $$
với một thừa số nhỏ hơn $4$ với mọi $n$ [@muellerhermesszehr2015, Section 2.1]. Vào năm 2015 chưa biết thừa số tốt nhất, và giá trị tốt nhất được biết khi đó là $16/(3\sqrt 3) \approx 3.08$, thuộc về Krause [@muellerhermesszehr2015, Section 1]. Ta không chứng minh cận tinh tế hơn này, và không chứng minh nào trong cuốn sách này dùng nó.

::: check chk:pert-elsner
1. Tìm định thức của $M = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ và cận của @lem:pert-hadamard cho nó.
2. Với $A = 0$ và $B$ bất kỳ, @thm:pert-elsner nói gì? Hãy so sánh nó với $|\mu| \le \lVert B \rVert$.
3. Trong chứng minh của @cor:pert-matching, vì sao hai nhóm khác nhau không thể có chung một trị riêng của $A(t)$?
:::
