---
title: "Các thành phần và tâm"
source: content/G12-lie-groups/01-lie-groups-and-algebras/03-gliea-components.md
source_hash: "bd4c7331"
translator: agent
reviewed_by: ""
---

Đại số Lie chỉ thấy những gì ở gần $e$. G4 đã nhận xét rằng $O(n)$ có hai phần và một nhóm liên thông được sinh bởi mỗi lân cận của $e$ (@lem:lgp-generated). Điều mới ở đây là thành phần của $e$ xem như một nhóm con chuẩn tắc, các thành phần của các nhóm cổ điển, và lý do vì sao các nhóm con chuẩn tắc nhỏ nằm trong tâm. G4 viết $G_e$ cho thành phần của $e$.

Đường tròn $U(1)$ là một đường cong. $O(2)$ là hai đường cong: các phép quay, và các phép phản xạ $\begin{pmatrix} \cos\varphi & \sin\varphi \\ \sin\varphi & -\cos\varphi \end{pmatrix}$. Đường cong thứ hai là đường cong thứ nhất nhân với một phép phản xạ cố định. @fig:gliea-components cho thấy nhóm này và $O(1, 1)$, nhóm có bốn phần.

::: figure fig:gliea-components {fig=g12-gliea-components width=1.0}
Cột thứ nhất $(a, c)$ của các ma trận của hai nhóm. (a) $O(2)$: hai đường tròn, được vẽ với bán kính khác nhau vì cả hai có các điểm của đường tròn đơn vị làm cột thứ nhất. (b) $O(1, 1)$: $a^2 - c^2 = 1$ có hai nhánh. Mỗi nhánh mang hai thành phần, một thành phần có $\det = 1$ (nét liền) và một thành phần có $\det = -1$ (nét đứt), được vẽ hơi tách nhau. Các điểm đánh dấu một phần tử trong mỗi thành phần.
:::

::: definition def:gliea-identity-component (Thành phần đơn vị)
**Thành phần đơn vị** $G_0$ của một nhóm Lie $G$ là thành phần liên thông của $G$ chứa $e$.
:::

::: lean def:gliea-identity-component
:::

::: proposition prop:gliea-components (Các thành phần và các nhóm con chuẩn tắc)
Cho $G$ là một nhóm Lie.

1. $G_0$ vừa mở vừa đóng trong $G$, và nó là một nhóm con chuẩn tắc. Các thành phần của $G$ là các lớp kề $gG_0$.
2. Mỗi nhóm con mở của $G$ đều đóng, và nó chứa $G_0$. Vậy một nhóm Lie liên thông không có nhóm con mở nào ngoài chính nó.
3. Cho $G$ liên thông và cho $N$ là một nhóm con chuẩn tắc rời rạc của $G$, nghĩa là mỗi điểm của $N$ có một lân cận không chứa điểm nào khác của $N$. Khi đó $N$ nằm trong [[center-of-group|tâm]] $Z(G)$.
:::

::: proof
1. Mỗi điểm của một đa tạp có một lân cận liên thông, nên mọi thành phần đều mở. $G_0$ đóng, vì phần bù của nó là một hợp của các thành phần. Ảnh của $G_0 \times G_0$ qua $(g, h) \mapsto gh^{-1}$ liên thông và chứa $e$, nên nó nằm trong $G_0$. Vậy $G_0$ là một nhóm con. Theo cùng cách, $gG_0g^{-1} \subseteq G_0$ với mỗi $g \in G$, nên nó chuẩn tắc. Ánh xạ $L_g$ là một phép đồng phôi của $G$. Vậy nó đưa thành phần của $e$ đến thành phần của $g$, tức là $gG_0$.
2. Cho $U$ là một nhóm con mở. Phần bù của $U$ là một hợp của các lớp kề $gU$, và chúng mở. Vậy $U$ đóng. Khi đó $U \cap G_0$ vừa mở vừa đóng trong không gian liên thông $G_0$, và nó chứa $e$. Vậy nó là toàn bộ $G_0$.
3. Cho $n \in N$. Ánh xạ $G \to N$, $g \mapsto gng^{-1}$, liên tục. Ảnh của nó liên thông, và trong một tập rời rạc, ảnh đó là một điểm. Với $g = e$, điểm này là $n$. Vậy $gng^{-1} = n$ với mọi $g \in G$.
:::

::: lean prop:gliea-components
:::

Phần 2 nói lại rằng một lân cận $U$ của $e$ sinh ra một nhóm liên thông: nhóm sinh bởi $U$ là mở. Trong @fig:gliea-coset bạn thấy điều này xảy ra trên đường tròn, và bạn thấy nó dừng lại thế nào ở một khoảng trống.

::: figure fig:gliea-coset {fig=g12-gliea-coset width=1.0}
Các tích của $k$ phần tử của một lân cận $U$ của $e$. (a) Trong nhóm đường tròn, $U$ là cung gồm các góc từ $-0.5$ đến $0.5$ radian, và $U^k$ là cung từ $-0.5k$ đến $0.5k$. Các cung ứng với $k = 1, \dots, 7$ được vẽ thành các vành từ trong ra ngoài. Cung thứ bảy phủ kín đường tròn, vì $3.5 > \pi$. (b) Trong $O(2)$, cũng các tích đó lấp đầy đường tròn các phép quay, và chúng không bao giờ đến được một phép phản xạ.
:::

## Những nhóm cổ điển nào liên thông

::: proposition prop:gliea-connected (Các nhóm cổ điển liên thông) {lean="none: chứng minh cần tính liên thông của các nhóm ma trận, mà Mathlib không có"}
Với $n \ge 1$, các nhóm $U(n)$, $SU(n)$, $SO(n)$, $Sp(n)$, $SL(n, \mathbb{R})$ và $SL(n, \mathbb{C})$ liên thông.
:::

::: proof
Ta nối mỗi phần tử với $I$ bằng một đường đi trong nhóm.

*$U(n)$ và $SU(n)$.* Theo @thm:spec-complex, $A = VDV^*$ với $V$ unita và $D$ đường chéo có các phần tử $e^{i\theta_1}, \dots, e^{i\theta_n}$. Đặt $s\theta_k$ vào chỗ của $\theta_k$ và cho $s$ đi từ $1$ đến $0$. Nếu $\det A = 1$ thì tổng các $\theta_k$ là một bội của $2\pi$. Ta thay đổi $\theta_1$ một lượng bằng bội này. Khi đó tổng bằng $0$, và toàn bộ đường đi có định thức $1$.

*$SO(n)$ và $Sp(n)$.* Ta dùng quy nạp theo $n$. $SO(1)$ là $\{1\}$, và $Sp(1)$ là mặt cầu $S^3$. Cho $n \ge 2$, và cho $u$ là cột thứ nhất của $A$, một vectơ đơn vị. Viết $u = e_1a + fb$ với một vectơ đơn vị $f$ trực giao với $e_1$ và một số thực $b \ge 0$. Với $Sp(n)$, trước hết ta nhân $A$ với ma trận đường chéo $(h, 1, \dots, 1)$, ở đó $h$ chạy trong $S^3$ từ $1$ đến một điểm có $ha = |a|$. Vậy ta có thể lấy $a$ thực, và $u = e_1\cos\varphi + f\sin\varphi$. Các phép quay với góc từ $0$ đến $-\varphi$ trong mặt phẳng của $e_1$ và $f$, giữ cố định các vectơ trực giao với mặt phẳng ấy, bây giờ đưa $u$ về $e_1$. Chúng nằm trong nhóm. Vậy có một đường đi dẫn từ $A$ đến một ma trận $A'$ có cột thứ nhất là $e_1$. $A'$ bảo toàn tập các vectơ trực giao với $e_1$, nên nó gồm phần tử $1$ và một khối trong $SO(n-1)$ hoặc $Sp(n-1)$.

*$SL(n)$.* Cho $E_{ij}$ có phần tử $1$ ở vị trí $(i, j)$ và $0$ ở các chỗ khác. Ta chứng minh rằng $A$ là một tích của các ma trận $I + tE_{ij}$ với $i \ne j$, khi $n \ge 2$. Khi đó đường đi cho mỗi $t$ tiến về $0$ nối $A$ với $I$. Phép nhân với $I + tE_{ij}$ cộng một bội của một hàng, hoặc của một cột, vào một hàng hoặc cột khác. Cột thứ nhất của $A$ khác $0$. Vậy một bước như vậy làm cho $a_{21} \ne 0$, nếu nó bằng $0$. Bước tiếp theo cộng một bội của hàng 2 vào hàng 1 và làm cho $a_{11} = 1$. Các bước sau đó khử phần còn lại của cột thứ nhất và của hàng thứ nhất. Còn lại một khối cỡ $n - 1$ có định thức $1$. Tiếp tục cho đến khi khối có cỡ 1.
:::

Các nhóm $SO(p, q)$ với $pq > 0$ không liên thông. Không phần tử nào của nhóm đưa một vectơ có $v^*I_{p,q}v > 0$ vào $\{0\} \times \mathbb{R}^q$, nên khối gồm $p$ hàng đầu và $p$ cột đầu có một định thức không bao giờ bằng $0$. Định thức này bằng $1$ tại $I$ và bằng $-1$ tại ma trận đường chéo có $-1$ ở vị trí đầu và vị trí cuối. Trong $SO(1, 1)$, khối là một phần tử $a$, và dấu của nó tách hai thành phần. $GL(n, \mathbb{R})$ có hai thành phần, và $GL(n, \mathbb{C})$ liên thông (@exr:gliea-gl-components).

::: example ex:gliea-center-sun (Tâm của $SU(n)$)
Cho $n \ge 2$ và cho $A$ nằm trong tâm của $SU(n)$. Có một ma trận đường chéo $D \in SU(n)$ với $n$ phần tử khác nhau. Từ $AD = DA$ suy ra $A$ là ma trận đường chéo. Với $j \ne k$, nhóm chứa ma trận $B$ có $Be_j = e_k$, $Be_k = -e_j$ và giữ cố định các vectơ cơ sở khác. Từ $AB = BA$ suy ra các phần tử thứ $j$ và thứ $k$ của $A$ bằng nhau. Vậy $A = zI$ với $z^n = \det A = 1$. Tâm là nhóm cyclic gồm $n$ ma trận $e^{2\pi i k/n} I$.

Nó rời rạc và chuẩn tắc, như trong phần 3 của @prop:gliea-components. Với $n = 2$, nó là $\{I, -I\}$, hạt nhân của $SU(2) \to SO(3)$.
:::

::: pitfall pit:gliea-connected-hypothesis
Phần 3 cần một nhóm liên thông. Trong nhóm hữu hạn $S_3$, một nhóm Lie có số chiều $0$, các phép quay tạo thành một nhóm con chuẩn tắc không nằm trong tâm. Điều tương tự xảy ra trong $O(2)$ (@exr:gliea-o2-normal).
:::

::: check chk:gliea-components
1. $O(3)$ có bao nhiêu thành phần, và thành phần nào là một nhóm con?
2. Nhóm $\mathbb{R}^\times$ có nhóm con mở $\mathbb{R}_{>0}$. Vì sao điều này không mâu thuẫn với phần 2 của @prop:gliea-components?
3. Tìm mọi nhóm con chuẩn tắc có hai phần tử của một nhóm Lie liên thông có tâm là $\{e\}$.
:::
