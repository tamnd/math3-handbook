---
title: "Định lý Gromov"
source: content/G17-geometric-group-theory/03-growth/08-grow-gromov.md
source_hash: "3a8199ee"
translator: agent
reviewed_by: ""
---

Bây giờ ta ghép các phần lại. Định lý có một chiều mà ta đã biết, và một chiều cần đến bốn mục trước mục này.

::: theorem thm:grow-gromov (Định lý Gromov)
Một nhóm hữu hạn sinh có tăng trưởng đa thức khi và chỉ khi nó lũy linh ảo.
:::

Đây là **định lý Gromov về tăng trưởng đa thức** [@gromov1981b]. Chứng minh dưới đây theo Kleiner [@kleiner2010]. Lập luận sơ cấp cho các ma trận trong Mục 3.7 theo Shalom và Tao [@shalomtao2010]. Chứng minh có ba bước, và @fig:grow-steps cho thấy các bước đó.

1. Nhóm tác động bằng các ánh xạ trực giao lên một không gian $V$ hữu hạn chiều và khác $0$. Các phần tử của không gian này là các hàm Lipschitz điều hòa, sai khác các hằng số.
2. Một nhóm con chỉ số hữu hạn có một đồng cấu lên toàn bộ $\mathbb{Z}$.
3. Hạt nhân của đồng cấu này có bậc tăng trưởng nhỏ hơn. Vậy nó lũy linh ảo theo quy nạp, và định lý Milnor-Wolf kết thúc chứng minh.

::: figure fig:grow-steps {fig=g17-grow-steps width=1.0}
Chứng minh của @thm:grow-gromov. Hàng trên gồm các kết quả được dùng, và hàng dưới gồm những gì ta biết về $G$ sau mỗi bước. Mũi tên quay lại là phép quy nạp theo bậc $d$.
:::

Ta cần hai bổ đề. Bổ đề thứ nhất nói rằng hạt nhân mất đi một bậc.

::: lemma lem:grow-kernel (Sự tăng trưởng của một hạt nhân)
Cho $b_G(n) \leq Cn^d$ với mọi $n \geq 1$, và cho $\pi \colon G \to \mathbb{Z}$ là một đồng cấu toàn ánh. Khi đó hạt nhân $K$ là hữu hạn sinh, $d \geq 1$, và có $C'$ với $b_K(n) \leq C' n^{d-1}$ với mọi $n \geq 1$.
:::

::: proof
Theo @lem:grow-milnor, $K$ có một tập phần tử sinh hữu hạn đối xứng $T$. Chọn $t$ với $\pi(t) = 1$, và lấy $S = T \cup \{ t, t^{-1} \}$ cho $G$. Điều này chỉ thay đổi $C$. Các phần tử $kt^i$ với $k \in B_K(n)$ và $0 \leq i \leq n$ là khác nhau, và độ dài của chúng không quá $2n$. Vậy $(n + 1) \, b_K(n) \leq b_G(2n) \leq 2^d C n^d$. Vì $b_K(n) \geq 1$, điều này đòi hỏi $d \geq 1$, và nó cho cận cần tìm với $C' = 2^d C$.
:::

::: lemma lem:grow-invariant-product (Một tích vô hướng bất biến)
Cho một nhóm $G$ tác động bằng các ánh xạ tuyến tính lên một không gian vectơ thực $V$ hữu hạn chiều. Cho $\|\cdot\|$ là một chuẩn trên $V$ thỏa mãn $\|gv\| = \|v\|$ với mọi $g \in G$. Khi đó $V$ có một tích vô hướng mà $G$ bảo toàn.
:::

::: proof
Cho $\mathcal{Q}$ là tập các dạng song tuyến tính đối xứng nửa xác định dương $q$ trên $V$ thỏa mãn $q(v, v) \leq \|v\|^2$ với mọi $v$. Tập này compact và lồi, và nó chứa một dạng xác định dương, vì mọi chuẩn trên $V$ đều tương đương. Nhóm $G$ tác động lên $\mathcal{Q}$ bởi $(gq)(v, w) = q(g^{-1}v, g^{-1}w)$. Cố định một cơ sở của $V$, và cho $\det q$ là định thức của ma trận của $q$. Ánh xạ $g$ đưa hình cầu đơn vị của chuẩn lên chính nó, nên nó bảo toàn thể tích của hình cầu này, và $\det g = \pm 1$. Do đó $\det(gq) = \det q$.

Cho $q$ là một dạng trong $\mathcal{Q}$ có định thức lớn nhất. Khi đó $\det q > 0$, nên $q$ xác định dương. Chỉ có một dạng như vậy. Thật vậy, giả sử $q' \neq q$ là một dạng khác như thế. Trong một cơ sở trực chuẩn đối với $q$ và trực giao đối với $q'$, cho $q'$ có các phần tử $\lambda_i$ trên đường chéo. Tích của các $\lambda_i$ là $1$, và không phải tất cả chúng đều bằng $1$. Vậy ta có
$$ \det \frac{q + q'}{2} = \det q \cdot \prod_i \frac{1 + \lambda_i}{2} > \det q \cdot \prod_i \sqrt{\lambda_i} = \det q , $$
mặc dù $\frac12(q + q') \in \mathcal{Q}$. Đây là một mâu thuẫn. Dạng $gq$ có cùng định thức với $q$, nên $gq = q$ với mọi $g \in G$.
:::

Nói bằng lời: trong mọi ellipsoid chứa hình cầu đơn vị của chuẩn, có một ellipsoid có thể tích nhỏ nhất, và nó là duy nhất.

::: proof {of=thm:grow-gromov}
Một nhóm lũy linh ảo hữu hạn sinh có tăng trưởng đa thức, theo @thm:grow-nilpotent và @prop:grow-invariant. Với chiều kia, cho $b_G(n) \leq Cn^d$ với mọi $n \geq 1$. Ta có thể tăng $d$, nên cho $d \geq 0$ là một số nguyên. Ta dùng quy nạp theo $d$ và khẳng định như sau. Mỗi nhóm hữu hạn sinh có hàm tăng trưởng không quá một hằng số nhân với $n^d$ là lũy linh ảo.

Với $d = 0$, hàm $b_G$ bị chặn, nên $G$ hữu hạn, và nhóm con tầm thường có chỉ số hữu hạn. Cho $d \geq 1$, và giả sử khẳng định đúng với $d - 1$. Ta có thể giả sử $G$ là vô hạn.

*Bước 1: tác động.* Cho $\mathcal{H}$ là không gian các hàm Lipschitz điều hòa trên $G$. Theo @thm:grow-kleiner, nó hữu hạn chiều. Một nhóm có tăng trưởng đa thức thì có tăng trưởng dưới hàm mũ, nên theo @thm:grow-harmonic-exists có $F \in \mathcal{H}$ không phải là hàm hằng. Cho $V$ là không gian thương của $\mathcal{H}$ theo các hàm hằng. Khi đó $V \neq 0$. Nếu $\operatorname{Lip}(f) = 0$, thì $f$ là hàm hằng, nên $\operatorname{Lip}$ là một chuẩn trên $V$. Tác động $(g \cdot f)(x) = f(g^{-1}x)$ của $G$ là tuyến tính và bảo toàn chuẩn này. Theo @lem:grow-invariant-product, $G$ bảo toàn một tích vô hướng trên $V$. Trong một cơ sở trực chuẩn, ta được một đồng cấu $\Phi$ từ $G$ đến nhóm các ma trận trực giao có $\dim V$ hàng, và các ma trận này là unita.

*Bước 2: một đồng cấu lên toàn bộ $\mathbb{Z}$.* Ta tìm một nhóm con $G'$ có chỉ số hữu hạn trong $G$ cùng với một đồng cấu lên toàn bộ $\mathbb{Z}$.

Trước hết giả sử $\Phi(G)$ là vô hạn. Nó là một nhóm thương của $G$, nên nó có tăng trưởng đa thức. Theo @thm:grow-unitary, nó có một nhóm con abel $Q$ có chỉ số hữu hạn. Nhóm $Q$ là hữu hạn sinh và vô hạn, nên nó có một đồng cấu lên toàn bộ $\mathbb{Z}$ theo @thm:fab-structure. Đặt $G' = \Phi^{-1}(Q)$.

Bây giờ giả sử $\Phi(G)$ là hữu hạn. Khi đó hạt nhân $G'$ của $\Phi$ có chỉ số hữu hạn. Với $g \in G'$, các hàm $F$ và $g^{-1} \cdot F$ khác nhau một hằng số. Vậy có một số $c(g)$ với
$$ F(gx) - F(x) = c(g) \qquad \text{với mọi } x \in G . $$ {#eq:grow-cocycle}
Từ $F(ghx) - F(x) = (F(ghx) - F(hx)) + (F(hx) - F(x))$ ta thấy $c \colon G' \to \mathbb{R}$ là một đồng cấu. Giả sử $c = 0$. Khi đó $F$ là hằng trên mỗi lớp kề $G'x$. Có hữu hạn lớp kề như vậy, nên $F$ chỉ có hữu hạn giá trị, và theo @lem:grow-maximum, $F$ là hàm hằng. Điều này trái với cách chọn hàm đó. Vậy $c(G')$ là một nhóm con hữu hạn sinh của $\mathbb{R}$ và khác $0$. Nó không có phần tử nào cấp hữu hạn ngoài $0$, nên nó đẳng cấu với $\mathbb{Z}^r$ với $r \geq 1$ (@cor:fab-torsion-free), và nó có một đồng cấu lên toàn bộ $\mathbb{Z}$.

*Bước 3: hạt nhân.* Theo @prop:grow-invariant, $G'$ có tăng trưởng đa thức với cùng $d$ và một hằng số khác. Cho $K$ là hạt nhân của $G' \to \mathbb{Z}$, và cho $t \in G'$ có ảnh $1$. Theo @lem:grow-kernel, $K$ là hữu hạn sinh và $b_K(n) \leq C'n^{d-1}$. Theo khẳng định với $d - 1$, nhóm $K$ có một nhóm con lũy linh có chỉ số hữu hạn $m$ nào đó. Như trong Bước 2 của chứng minh của @thm:grow-milnor-wolf, cho $N$ là giao của mọi nhóm con có chỉ số $m$ trong $K$. Nhóm giao này lũy linh, $tNt^{-1} = N$, và $N\langle t \rangle$ có chỉ số hữu hạn trong $G'$, nên cũng có chỉ số hữu hạn trong $G$.

Nhóm $N \langle t \rangle$ là hữu hạn sinh. Nó cũng giải được, vì $N$ giải được và nhóm thương theo $N$ là cyclic (@thm:solv-closure). Nó có tăng trưởng đa thức, nên theo @thm:grow-milnor-wolf, nó lũy linh ảo. Một nhóm con lũy linh có chỉ số hữu hạn trong nó có chỉ số hữu hạn trong $G$. Điều này chứng minh khẳng định với $d$.
:::

Mỗi giả thiết có vai trò của nó. Việc $G$ là vô hạn cho ta hàm $F$. Tăng trưởng dưới hàm mũ là đủ cho $F$ và cho bổ đề Milnor. Lũy thừa $n^d$ cần cho số chiều hữu hạn, cho nhóm unita và cho phép quy nạp.

Chứng minh này không có tính xây dựng: nó không tìm ra nhóm con lũy linh hay một cận cho chỉ số của nhóm con đó. Nhưng nó cho nhiều hơn điều nó nói. Theo @eq:grow-bass, bậc của một nhóm lũy linh ảo là một số nguyên. Vậy một nhóm với $b(n) \leq Cn^{2.5}$ có $b(n) \leq C'n^2$.

## Tính cứng

::: corollary cor:grow-rigidity (Các nhóm giống nhóm lũy linh)
Cho $G$ và $H$ là các nhóm hữu hạn sinh tựa đẳng cự với nhau. Nếu $H$ lũy linh ảo, thì $G$ lũy linh ảo.
:::

::: proof
Nhóm $H$ có tăng trưởng đa thức. Theo @prop:grow-invariant, $b_G \lesssim b_H$, nên $G$ có tăng trưởng đa thức. Dùng @thm:grow-gromov.
:::

Vậy một tính chất đại số có thể nhìn thấy được từ rất xa. Hệ quả này không nói rằng $G$ và $H$ thông ước với nhau.

::: example ex:grow-rigid-plane (Các nhóm trông giống $\mathbb{Z}^k$ với $k$ nhỏ)
Cho $G$ tựa đẳng cự với $\mathbb{Z}^k$ trong đó $k \leq 3$. Khi đó $G$ có một nhóm con lũy linh $N$ có chỉ số hữu hạn với $\sum i r_i = k$, theo @eq:grow-bass. Theo @eq:grow-commutators, các hoán tử của các phần tử sinh của $N/\gamma_2$ sinh ra $\gamma_2/\gamma_3$. Nếu $r_1 \leq 1$, thì có không quá một phần tử sinh có cấp vô hạn, và $\gamma_2/\gamma_3$ hữu hạn. Vậy $r_2 \geq 1$ đòi hỏi $r_1 \geq 2$ và $k \geq 4$. Do đó $r_2 = 0$, và lại theo @eq:grow-commutators, mọi nhóm thương sau đó đều hữu hạn. Vậy $\gamma_2$ hữu hạn và $r_1 = k$.

Nhóm $N$ tác động lên nhóm hữu hạn $\gamma_2$ bằng phép liên hợp, và hạt nhân $M$ của tác động này có chỉ số hữu hạn. Các hoán tử của $M$ nằm trong $\gamma_2$ và giao hoán với $M$, nên $[u^m, v] = [u, v]^m = 1$ với $m = |\gamma_2|$ và $u, v \in M$. Khi đó tâm của $M$ chứa mọi $u^m$. Nó cũng chứa các hoán tử của $M$. Vậy nhóm thương của $M$ theo tâm của nó là abel và hữu hạn sinh, và trong đó $u^m = 1$ với mỗi $u$. Do đó nhóm thương này hữu hạn, và $G$ là $\mathbb{Z}^k$ ảo.
:::

::: check chk:grow-gromov
1. Với $G = \mathbb{Z}^2$, chứng minh cho $V$ nào, $\Phi$ nào và $c$ nào?
2. Với nhóm tự do $F_2$, bước nào thất bại đầu tiên?
3. Cho $b_G(n) \leq Cn^d$ với $d < 1$. Khi đó @lem:grow-kernel nói gì về $G$?
:::
