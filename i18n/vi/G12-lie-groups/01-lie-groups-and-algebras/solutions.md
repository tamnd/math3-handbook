---
title: "Lời giải"
source: content/G12-lie-groups/01-lie-groups-and-algebras/solutions.md
source_hash: "628928c2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gliea-opening
1. $R_x(\pi)$ và $R_y(\pi)$ là các ma trận đường chéo $(1, -1, -1)$ và $(-1, 1, -1)$. Chúng giao hoán, và mỗi ma trận là nghịch đảo của chính nó. Vậy $P(\pi) = I$. Công thức cho $4\arcsin 1 = 2\pi$, một vòng đầy đủ, cũng là $I$.
2. $\sin^2 30^\circ = \frac14$, và $4\arcsin\frac14 = 57.9^\circ$.
3. Ta cần $\sin^2\frac t2 \le \sin 0.25^\circ = 0.004363$, nên $\sin\frac t2 \le 0.06606$ và $t \le 7.57^\circ$.
:::

::: answer chk:gliea-classical
1. $A^{\mathsf{T}}A = I$ nói rằng $\sum_k a_{kj}^2 = 1$, và các bình phương của các số phức có thể triệt tiêu nhau. Chẳng hạn $\cosh^2 t + (-i\sinh t)^2 = 1$ với mọi $t$.
2. $X \in \mathbb{H}$ với $\bar X = -X$, nên $X = xi + yj + zk$. Các ma trận phức của các $X$ này theo @eq:gliea-quaternionic là các ma trận phản Hermite có vết $0$, tức là $\mathfrak{su}(2)$.
3. $SU(2, 1)$ có $m = 3$, nên số chiều là $8$. $Sp(4, \mathbb{R})$ có $n = 2$, nên số chiều là $10$.
:::

::: answer chk:gliea-components
1. Hai. Theo @prop:gliea-connected, $SO(3)$ liên thông, và các ma trận có định thức $-1$ là lớp kề $-SO(3)$. Chỉ $SO(3)$ chứa $I$, nên nó là nhóm con.
2. $\mathbb{R}^\times$ không liên thông. Nhóm con mở chứa thành phần đơn vị, và ở đây nó bằng thành phần đơn vị.
3. Không có nhóm nào. Một nhóm con hữu hạn thì rời rạc, nên theo phần 3 của @prop:gliea-components, nó nằm trong $Z(G) = \{e\}$.
:::

::: answer chk:gliea-functor
1. Hạt nhân là $2\pi\mathbb{Z}$, có số chiều $0$. Hạng là $1$, và $1 - 1 = 0$.
2. Không. Theo phần 3 của @prop:gliea-constant-rank, vi phân của nó sẽ là một ánh xạ tuyến tính đơn ánh từ một không gian có số chiều $3$ đến một không gian có số chiều $2$.
3. $\mathbb{R}^2$ và $\mathbb{R} \times U(1)$.
:::

::: answer chk:gliea-semidirect
1. $(b, R)^{-1} = (-R^{-1}b, R^{-1})$, vì $(b, R)(-R^{-1}b, R^{-1}) = (b - b, I)$.
2. Các phép nhân trùng nhau đúng khi $\alpha_h(n') = n'$ với mọi $h$ và $n'$, nên chỉ với tác động tầm thường.
3. $\delta(A)b' = Ab'$, nên móc là $(Ab' - A'b, \, AA' - A'A)$.
:::

::: answer chk:gliea-adjoint
1. Đặt $a = e^{tx'}$ và cho $b$ có đạo hàm $y'$ tại $t = 0$. Đạo hàm của $(x, ay - bx)$ là $(0, x'y - y'x)$. Đó là $\operatorname{ad}(x', y')(x, y)$. Hãy đổi tên của hai vectơ cho nhau.
2. $\operatorname{Ad}(\exp X)X = e^{\operatorname{ad}X}X = X + [X, X] + \cdots = X$. Hơn nữa, $\exp X$ giao hoán với $\exp tX$.
3. $SU(2)$ liên thông, nên hạt nhân là tâm $\{I, -I\}$ (@ex:gliea-center-sun).
:::

::: answer chk:gliea-complex
1. Không. Nó là một không gian con phức, nên $\mathfrak{g} \cap i\mathfrak{g} = \mathfrak{g} \ne 0$, và tổng không trực tiếp.
2. $i\mathbb{R}$. Mỗi đường thẳng thực qua $0$ trong $\mathbb{C}$ là một dạng thực, nên có vô hạn dạng thực. Mỗi dạng là một đại số Lie abel có số chiều $1$, nên chỉ có một, sai khác một đẳng cấu.
3. $\operatorname{Ad}(G)$ không bị chặn. Với $H$ có đường chéo $(1, -1)$, ánh xạ $\operatorname{Ad}(\exp tH)$ có trị riêng $e^{2t}$.
:::

::: answer chk:gliea-computing
1. Dạng này là $x_1x_1'$. $A$ bảo toàn nó đúng khi hàng thứ nhất của $A$ là $(1, 0)$ hoặc $(-1, 0)$. Hàng thứ hai tùy ý, với phần tử cuối khác $0$. Số chiều là $2$.
2. $Sp(5)$ tác động lên $\mathbb{R}^{20}$. Có $400$ ẩn, và bốn dạng cho $4 \cdot 400 = 1600$ phương trình.
3. Không. Cho $\mathbb{R}$ tác động lên $\mathbb{R}^2$ bởi $A$ có đường chéo $(1, \lambda)$, $0 < \lambda \le 1$. Đại số $\mathbb{R}^2 \rtimes \mathbb{R}$ có tâm $0$ và ký số $(1, 0)$, vì giá trị của $\kappa$ tại phần tử sinh của $\mathbb{R}$ là $1 + \lambda^2$. Các $\lambda$ khác nhau cho các đại số khác nhau theo @exr:gliea-bianchi.
:::

## Bài tập

::: solution exr:gliea-dims
$\dim U(2) = 4$, $\dim SU(4) = 16 - 1 = 15$, $\dim Sp(3) = 3 \cdot 7 = 21$ và $\dim SO(7) = 7 \cdot 6/2 = 21$. Các nhóm $Sp(3)$ và $SO(7)$ không đẳng cấu với nhau. $Sp(3)$ chứa $-I \ne I$, và $-I$ nằm trong tâm của nó. Một phần tử $A$ của tâm của $SO(7)$ giao hoán với các ma trận đường chéo trong $SO(7)$ có đúng hai phần tử $-1$. Với $j \ne k$, mặt phẳng của $e_j$ và $e_k$ là không gian mà trên đó một ma trận như vậy bằng $-1$, nên $A$ bảo toàn nó. Hai mặt phẳng như vậy cắt nhau theo đường thẳng của $e_j$, nên $A$ là ma trận đường chéo. Nó giao hoán với các phép xoay một phần tư vòng trong các mặt phẳng này, nên $A = \pm I$, và $\det A = 1$ cho $A = I$. (Chương 10 cho thấy các đại số Lie cũng khác nhau.)
:::

::: solution exr:gliea-plane-motions
Theo Mục 1.5, mỗi phép đẳng cự là $x \mapsto Rx + b$ với $R \in O(2)$, nên $E(2)$ là đa tạp $\mathbb{R}^2 \times O(2)$. Đường tròn $SO(2)$ và lớp kề $O(2) \setminus SO(2)$ của nó liên thông và mở, nên $E(2)$ có hai thành phần $\mathbb{R}^2 \times SO(2)$ và $\mathbb{R}^2 \times (O(2) \setminus SO(2))$. Thành phần thứ nhất gồm các phép tịnh tiến và các phép quay quanh mọi điểm. Thành phần thứ hai gồm các phép phản xạ và các phép đối xứng trượt, tức là các ánh xạ đảo ngược định hướng.
:::

::: solution exr:gliea-affine
Cho $X = xv_1 + yv_2$. Với $k \ge 1$, ma trận $X^k$ có hàng thứ nhất $(x^k, x^{k-1}y)$ và hàng thứ hai $0$. Vậy với $x \ne 0$
$$ \exp X = \Big( e^x, \, \frac{e^x - 1}{x} y \Big) , $$
và $\exp X = (1, y)$ với $x = 0$. Theo @ex:gliea-ad-affine, $\operatorname{Ad}(a, b)$ có ma trận $\begin{pmatrix} 1 & 0 \\ -b & a \end{pmatrix}$ trong cơ sở $v_1, v_2$, và $\operatorname{ad} X$ có ma trận $D = \begin{pmatrix} 0 & 0 \\ -y & x \end{pmatrix}$. Ở đây $D^k$ có hàng thứ hai $(-x^{k-1}y, x^k)$. Với $x \ne 0$, chuỗi $e^D$ có hàng thứ hai $\big( -\frac{e^x - 1}{x}y, e^x \big)$, tức là $(-b, a)$. Với $x = 0$, đó là $(-y, 1)$, và đó lại là $(-b, a)$.
:::

::: solution exr:gliea-centers
*$U(n)$.* Cho $A$ nằm trong tâm. $A$ giao hoán với $SU(n)$, nên với $n \ge 2$, lập luận của @ex:gliea-center-sun cho $A = zI$, lần này với $|z| = 1$ và không có điều kiện nào khác. Với $n = 1$, nhóm là abel. Vậy $Z(U(n)) = \{ zI : |z| = 1 \}$, một đường tròn.

*$SO(4)$.* Lập luận cho $SO(7)$ trong @exr:gliea-dims dùng được với mỗi $n \ge 3$, vì các mặt phẳng của $e_j, e_k$ và của $e_j, e_l$ với $l \ne k$ cắt nhau theo đường thẳng của $e_j$. Vậy một phần tử $A$ của tâm là $I$ hoặc $-I$. Với $n = 4$, cả hai có định thức $1$. Tâm của $SO(4)$ là $\{I, -I\}$.
:::

::: solution exr:gliea-gl-components
1. Đa thức $p(z) = \det(I + z(A - I))$ có $p(0) = 1$ và $p(1) = \det A \ne 0$. Nó không phải là đa thức không, nên nó có hữu hạn không điểm. Mặt phẳng $\mathbb{C}$ bỏ đi hữu hạn điểm liên thông đường: trong vô hạn cung tròn từ $0$ đến $1$, chỉ có hữu hạn cung gặp một không điểm. Dọc theo một đường đi $z(t)$ từ $0$ đến $1$ tránh các không điểm, $I + z(t)(A - I)$ là một đường đi trong $GL(n, \mathbb{C})$ từ $I$ đến $A$.
2. Cho $\det A = d > 0$, và cho $D_s$ là ma trận đường chéo $(s, 1, \dots, 1)$. Khi đó $D_{1/d}A \in SL(n, \mathbb{R})$. Nhóm này liên thông theo @prop:gliea-connected. Vậy $A$ nối được với $D_d$ trong $GL(n, \mathbb{R})$, và $D_d$ nối được với $I$ qua $D_s$ với $s$ nằm giữa $1$ và $d$. Các ma trận có $\det A < 0$ là lớp kề $D_{-1} \cdot \{ \det > 0 \}$. Vậy hai tập này liên thông. Chúng mở, vì $\det$ liên tục, và chúng rời nhau.
:::

::: solution exr:gliea-un-quotient
1. Các vô hướng giao hoán với các ma trận, nên $F$ là một đồng cấu. Cho $B \in U(n)$, và chọn $z$ với $z^n = \det B$. Khi đó $|z| = 1$, $\det(z^{-1}B) = 1$, và $F(z^{-1}B, z) = B$. Hạt nhân là $\{ (z^{-1}I, z) : z \in U(1), \, z^{-n} = 1 \}$. Ánh xạ $(z^{-1}I, z) \mapsto z$ đưa nó đến các căn bậc $n$ của đơn vị, một nhóm cyclic cấp $n$.
2. Cho $D(w)$ là ma trận đường chéo $(w, 1, \dots, 1)$. Ánh xạ $B \mapsto \big( B \, D(\det B)^{-1}, \det B \big)$ từ $U(n)$ đến $SU(n) \times U(1)$ trơn, và $(A, w) \mapsto A \, D(w)$ là ánh xạ ngược trơn của nó. Nó không phải là một đồng cấu khi $n \ge 2$.
3. Tâm của $SU(n) \times U(1)$ là $\{ (\zeta I, z) : \zeta^n = 1 \}$, một hợp của $n \ge 2$ đường tròn. Theo @exr:gliea-centers, tâm của $U(n)$ là một đường tròn. Một đẳng cấu sẽ cho một phép đồng phôi giữa các tâm.
:::

::: solution exr:gliea-o2-normal
Với $m \ge 3$, cho $N_m$ là nhóm gồm các phép quay với góc là bội của $2\pi/m$. Với một phép phản xạ $S$ và một phép quay $R$ ta có $SRS^{-1} = R^{-1}$. Vậy $N_m$ chuẩn tắc trong $O(2)$. Nó hữu hạn, nên nó rời rạc. Một phép quay nằm trong tâm thỏa mãn $R = R^{-1}$, nên $R = \pm I$. Vì $m \ge 3$, $N_m$ chứa các phép quay khác. Nhóm $O(2)$ không liên thông, nên điều này không mâu thuẫn với @prop:gliea-components.
:::

::: solution exr:gliea-sp-intersection
Theo @prop:gliea-quaternionic, $A \in Sp(n)$ nói rằng ma trận phức $B$ thỏa mãn $B^*B = I$ và $BJ = JB$. Với $v \in \mathbb{C}^{2n}$, @eq:gliea-j là $J(v) = -J_n\bar v$. Vậy $BJ = JB$ nghĩa là $BJ_n\bar v = J_n\bar B\bar v$ với mọi $v$, tức là $BJ_n = J_n\bar B$. Với $B$ unita ta có $\bar B = (B^{\mathsf{T}})^{-1}$. Vậy điều kiện là $BJ_nB^{\mathsf{T}} = J_n$. Điều này nói rằng $B^{\mathsf{T}} \in Sp(2n, \mathbb{C})$. Lấy nghịch đảo của cả hai vế và dùng $J_n^{-1} = -J_n$: ta được $(B^{\mathsf{T}})^{-1}J_nB^{-1} = J_n$, nên $J_n = B^{\mathsf{T}}J_nB$. Các bước có thể đảo ngược. Vậy $Sp(n) = U(2n) \cap Sp(2n, \mathbb{C})$.
:::

::: solution exr:gliea-heisenberg
$(x, y, z)$ giao hoán với $(x', y', z')$ đúng khi $xy' = x'y$. Điều này đúng với mọi $x', y'$ chỉ khi $x = y = 0$. Vậy tâm là $\{ (0, 0, z) \}$.

Nghịch đảo của $(x, y, z)$ là $(-x, -y, -z + xy)$. Khi đó $(x, y, z)(a, b, c)(x, y, z)^{-1}$ là
$$ (x + a, \, y + b, \, z + c + xb)(-x, -y, -z + xy) = (a, \, b, \, c + xb - ya) . $$
Tọa độ cuối là $z + c + xb - z + xy - (x + a)y$. Công thức tuyến tính theo $(a, b, c)$, nên nó cũng là $\operatorname{Ad}(x, y, z)(a, b, c)$ trên đại số Lie $\mathbb{R}^3$. Nó bằng $(a, b, c)$ với mọi $a, b$ đúng khi $x = y = 0$, và đó là tâm. Với @eq:gliea-ad, hãy lấy một đường cong $g(t)$ với $g(0) = e$ và $g'(0) = (x, y, z)$. Đạo hàm của $\operatorname{Ad}(g(t))(a, b, c)$ là $(0, 0, xb - ya)$. Móc với $[x, y] = z$ cho các vectơ cơ sở cho cùng kết quả.
:::

::: solution exr:gliea-ker-ad
$\mathfrak{g} = \mathfrak{so}(2)$ là một đường thẳng, sinh bởi phép xoay một phần tư vòng $Q$. Một phép quay $R$ giao hoán với $Q$, nên $\operatorname{Ad}(R) = 1$. Với một phép phản xạ $S$, $SQS^{-1} = Q^{-1} = -Q$, nên $\operatorname{Ad}(S) = -1$. Vậy $\ker \operatorname{Ad} = SO(2)$. Tâm không chứa phép phản xạ nào, vì $SRS^{-1} = R^{-1} \ne R$ với một phép quay $R \ne \pm I$. Theo cùng công thức đó, một phép quay nằm trong tâm là $\pm I$, và các ma trận này giao hoán với mọi ma trận. Vậy tâm là $\{I, -I\}$.

Với $R \in SO(2)$, $C_R$ và ánh xạ đồng nhất có cùng vi phân tại $e$. Chúng chỉ trùng nhau trên thành phần đơn vị. Bước “vì $G$ liên thông, chúng bằng nhau” bị hỏng.
:::

::: solution exr:gliea-dim-two
Đại số abel $\mathbb{R}^2$ ứng với $\mathbb{R}^2$ và với xuyến $U(1) \times U(1)$. Một nhóm compact còn nhóm kia thì không. Đại số có $[x, y] = y$ ứng với nhóm các ánh xạ $x \mapsto ax + b$ với $a > 0$, vì $[v_1, v_2] = v_2$. Nhóm này liên thông, vì nó là một nửa mặt phẳng.
:::

::: solution exr:gliea-aut-heisenberg
Cho $D$ là một tự đẳng cấu. Tâm của $\mathfrak{n}_3$ sinh bởi $z$, nên $Dz = \lambda z$ với $\lambda \ne 0$. Viết $Dx = ax + cy + ez$ và $Dy = bx + dy + fz$. Khi đó $[Dx, Dy] = (ad - bc)z$, và nó phải bằng $D[x, y] = \lambda z$. Vậy $\lambda = ad - bc$. Các móc khác của cơ sở bằng $0$ ở cả hai vế. Vậy các tự đẳng cấu là các ma trận
$$ \begin{pmatrix} a & b & 0 \\ c & d & 0 \\ e & f & ad - bc \end{pmatrix} , \qquad ad - bc \ne 0 . $$
Chúng tạo thành một nhóm, đóng trong $GL(3, \mathbb{R})$. Vậy đó là một nhóm Lie ma trận. Như một đa tạp, nó là $GL(2, \mathbb{R}) \times \mathbb{R}^2$, có số chiều $4 + 2 = 6$. Theo @exr:gliea-gl-components, nó có hai thành phần.
:::

::: solution exr:gliea-momentum
Cho $g = (c, \Lambda)$ với $c \in \mathbb{R}^{1,3}$ và $\Lambda \in O(1, 3)$, và cho $X$ nằm trong iđêan $V = \mathbb{R}^{1,3}$ của các phép tịnh tiến. Theo @eq:gliea-conjugation, phép liên hợp với $(0, \Lambda)$ đưa phép tịnh tiến theo $X$ đến phép tịnh tiến theo $\Lambda X$. Phép liên hợp với $(c, I)$ không làm thay đổi các phép tịnh tiến. Vậy $\operatorname{Ad}(g)X = \Lambda X$ trên $V$. Cho $p$ là vectơ hàng $(p_0, \dots, p_3)$ của thu hẹp của $\ell$ lên $V$. Vectơ hàng của $g \cdot \ell$ là $p' = p\Lambda^{-1}$.

Đặt $S = I_{1,3}$. Con số của bài tập là $pSp^{\mathsf{T}}$. Từ $\Lambda^{\mathsf{T}}S\Lambda = S$ ta được $\Lambda^{-1} = S\Lambda^{\mathsf{T}}S$, vì $S^2 = I$. Vậy
$$ \Lambda^{-1}S(\Lambda^{-1})^{\mathsf{T}} = S\Lambda^{\mathsf{T}}S \cdot S \cdot S\Lambda S = S\Lambda^{\mathsf{T}}S\Lambda S = S \cdot S \cdot S = S . $$
Khi đó $p'S(p')^{\mathsf{T}} = pSp^{\mathsf{T}}$. Trong vật lý, con số này là bình phương của khối lượng, trong hệ đơn vị mà tốc độ ánh sáng bằng $1$.
:::

::: solution exr:gliea-sl2-real-forms
Dạng Killing $\kappa$ của $\mathfrak{g}$ là thu hẹp của $4\operatorname{tr}(XY)$, và nó không suy biến trên $\mathfrak{g}$: một cơ sở của $\mathfrak{g}$ là một cơ sở phức của $\mathfrak{sl}(2, \mathbb{C})$, nơi dạng này không suy biến.

*Trường hợp 1: $\kappa(X, X) > 0$ với một $X \in \mathfrak{g}$ nào đó.* Như một ma trận, $X$ có các trị riêng $\mu, -\mu$ với $8\mu^2 = \kappa(X, X) > 0$. Vậy $\mu$ thực, và một thừa số thực làm cho $\mu = 1$. Gọi kết quả là $H$. Trong một cơ sở gồm các vectơ riêng của $\mathbb{C}^2$, nó là ma trận đường chéo, và ở đó $\operatorname{ad} H$ có các trị riêng $2, 0, -2$ trên $\mathfrak{sl}(2, \mathbb{C})$. Ma trận của $\operatorname{ad} H$ trên $\mathfrak{g}$ thực, với cùng các trị riêng. Vậy $\mathfrak{g}$ có các vectơ $E, F \ne 0$ với $[H, E] = 2E$ và $[H, F] = -2F$. Theo đồng nhất thức Jacobi, $[H, [E, F]] = 0$, nên $[E, F] = cH$ với $c$ thực. Trong $\mathfrak{sl}(2, \mathbb{C})$, các vectơ $E$ và $F$ là các bội khác không của hai đơn vị ma trận, nên $c \ne 0$. Thay $F$ bằng $F/c$. Khi đó $H, E, F$ có các móc của $\mathfrak{sl}(2, \mathbb{R})$.

*Trường hợp 2: $\kappa(X, X) \le 0$ với mọi $X \in \mathfrak{g}$.* Một dạng không suy biến và không dương ở đâu cả thì xác định âm. Theo @eq:kill-skew, mỗi $\operatorname{ad} X$ phản đối xứng trong một cơ sở trực chuẩn của $-\kappa$. Vậy $\operatorname{ad}$ là một đồng cấu từ $\mathfrak{g}$ đến $\mathfrak{so}(3)$. Hạt nhân của nó là tâm của $\mathfrak{g}$, và tâm này bằng $0$, vì một vectơ nằm trong tâm thì nằm trong hạt nhân của $\kappa$. Cả hai đại số có số chiều $3$. Vậy $\mathfrak{g} \cong \mathfrak{so}(3)$. Đại số $\mathfrak{su}(2)$ cũng thuộc trường hợp 2, nên $\mathfrak{su}(2) \cong \mathfrak{so}(3) \cong \mathfrak{g}$.
:::

::: solution exr:gliea-schur-commuting
*Dạng tam giác.* Một họ ma trận phức giao hoán với nhau có một vectơ riêng chung. Nếu tất cả là bội của $I$ thì mỗi vectơ khác không là một vectơ như vậy. Nếu không, có một $S$ trong họ với một không gian riêng không phải là toàn bộ không gian. Không gian riêng này bất biến dưới các ma trận khác, vì chúng giao hoán với $S$, và ta dùng quy nạp theo số chiều. Áp dụng điều này cho thương theo vectơ riêng chung, và cứ thế tiếp tục. Vậy có một cơ sở làm cho mọi ma trận của $\mathcal{A}$ thành tam giác trên.

*Cận.* Ta theo [@mirzakhani1998]. Ta chứng minh bằng quy nạp theo $n$ rằng một không gian $\mathcal{A}$ gồm các ma trận tam giác trên giao hoán với nhau có số chiều nhiều nhất là $\lfloor n^2/4 \rfloor + 1$. Với $n = 1$, cận là $1$. Cho $n \ge 2$. Với $A \in \mathcal{A}$, cho $A'$ là khối bỏ đi hàng đầu và cột đầu, và $A''$ là khối bỏ đi hàng cuối và cột cuối. Với các ma trận tam giác, $A \mapsto A'$ và $A \mapsto A''$ bảo toàn các tích, nên các không gian $\mathcal{A}'$ và $\mathcal{A}''$ gồm mọi khối này cũng giao hoán và tam giác. Theo quy nạp, các số chiều của chúng nhiều nhất là $k = \lfloor (n-1)^2/4 \rfloor + 1$.

Hạt nhân $\mathcal{T}$ của $A \mapsto A'$ gồm các ma trận trong $\mathcal{A}$ chỉ có hàng đầu $t$ khác $0$. Hạt nhân $\mathcal{S}$ của $A \mapsto A''$ gồm các ma trận chỉ có cột cuối $s$ khác $0$. Với $T \in \mathcal{T}$ và $S \in \mathcal{S}$, $TS$ có phần tử $t \cdot s = \sum_i t_is_i$ ở vị trí $(1, n)$ và $0$ ở các chỗ khác. Hơn nữa, $(ST)_{ij} = s_iT_{nj} = 0$, vì hàng cuối của $T$ bằng $0$ khi $n \ge 2$. Vì $TS = ST$, ta có $t \cdot s = 0$. Vậy các hàng $t$ và các cột $s$ tạo thành các không gian con của $\mathbb{C}^n$ triệt tiêu lẫn nhau, và $\dim \mathcal{T} + \dim \mathcal{S} \le n$. Một trong hai số chiều nhiều nhất là $\lfloor n/2 \rfloor$. Công thức hạng cho ánh xạ tương ứng cho
$$ \dim \mathcal{A} \le k + \lfloor n/2 \rfloor = \lfloor (n-1)^2/4 \rfloor + \lfloor n/2 \rfloor + 1 = \lfloor n^2/4 \rfloor + 1 . $$
Bước cuối: với $n = 2m$, đó là $m(m - 1) + m = m^2$, và với $n = 2m + 1$, đó là $m^2 + m$.

*Cận đạt được.* Cho $p = \lfloor n/2 \rfloor$ và $q = n - p$. Lấy mọi ma trận $cI + N$, ở đó $N$ có một khối tự do $p \times q$ ở góc trên bên phải và $0$ ở các chỗ khác. Tích của hai ma trận $N$ như vậy bằng $0$. Vậy đó là một đại số giao hoán có số chiều $pq + 1 = \lfloor n^2/4 \rfloor + 1$.
:::

::: solution exr:gliea-bianchi
*$\dim \mathfrak{g}' = 0$.* $\mathfrak{g}$ abel, nên $\mathfrak{g} \cong \mathbb{R}^3$.

*$\dim \mathfrak{g}' = 1$.* Cho $\mathfrak{g}' = \mathbb{R}z$ và $[x, y] = \beta(x, y)z$ với một dạng phản đối xứng $\beta \ne 0$ trên $\mathfrak{g}$. Một dạng phản đối xứng khác không trong số chiều 3 có hạng 2, nên căn của nó, tức là tâm của $\mathfrak{g}$, là một đường thẳng. Nếu $z$ nằm trong tâm, hãy chọn $x, y$ với $\beta(x, y) = 1$. Khi đó $[x, y] = z$ và $\mathfrak{g} \cong \mathfrak{n}_3$. Nếu không, có một $x$ với $[x, z] = z$ sau khi nhân với một hệ số. Không gian sinh bởi $x, z$ là đại số không abel có số chiều 2. Tâm $\mathbb{R}c$ không nằm trong không gian này, vì $\beta$ không suy biến trên đó. Vậy $\mathfrak{g}$ là tích của đại số không abel ấy và $\mathbb{R}$.

*$\dim \mathfrak{g}' = 2$.* Trước hết, $\mathfrak{g}'$ abel. Nếu không, nó có một cơ sở $u, v$ với $[u, v] = v$. Mỗi $\operatorname{ad} x$ thu hẹp thành một phép suy dẫn của $\mathfrak{g}'$, và mọi phép suy dẫn của đại số này có giá trị trong $\mathbb{R}v$ (@exr:lalg-der-two). Vậy $[x, u]$, $[x, v]$ và $[u, v]$ nằm trong $\mathbb{R}v$ với một vectơ cơ sở thứ ba $x$, và $\mathfrak{g}'$ sẽ là một đường thẳng. Bây giờ lấy $x \notin \mathfrak{g}'$. Khi đó $\mathfrak{g}' = [x, \mathfrak{g}']$, nên $A = \operatorname{ad} x$ thu hẹp lên $\mathfrak{g}' = \mathbb{R}^2$ khả nghịch. Đại số là $\mathbb{R}^2 \rtimes \mathbb{R}$ với $\delta(1) = A$. Đảo lại, mỗi $A$ khả nghịch cho một đại số như vậy. Một cơ sở khác của $\mathfrak{g}'$ thay $A$ bằng một ma trận liên hợp. Một cách chọn khác $x' = cx + w$ với $c \ne 0$, $w \in \mathfrak{g}'$ thay $A$ bằng $cA$. Một đẳng cấu bảo toàn $\mathfrak{g}'$. Vậy các đại số của $A$ và $B$ đẳng cấu với nhau đúng khi $B$ liên hợp với $cA$ với một $c \ne 0$ nào đó. Với các ma trận đường chéo $(1, \lambda)$ có $0 < \lambda \le 1$, tỉ số của các trị riêng cho thấy mọi đại số này đều khác nhau. Vậy có vô hạn đại số.

*$\dim \mathfrak{g}' = 3$.* Đồng nhất $\mathfrak{g}$ với $\mathbb{R}^3$. Các móc của các vectơ cơ sở xác định một ánh xạ tuyến tính $L$ với $[x, y] = L(x \times y)$. $L$ là toàn ánh, nên nó khả nghịch. Với $x \in \mathfrak{g}$, cho $\operatorname{tr} \operatorname{ad} x$ là vết. Nó bằng $0$ trên các móc, nên nó bằng $0$ trên $\mathfrak{g}' = \mathfrak{g}$. Vết của $y \mapsto L(x \times y)$ là $\sum_i L^{\mathsf{T}}e_i \cdot (x \times e_i) = x \cdot \sum_i e_i \times L^{\mathsf{T}}e_i$. Vết này bằng $0$ với mọi $x$ chỉ khi $L$ đối xứng. Vậy một cơ sở đã xoay $e_1, e_2, e_3$ gồm các vectơ riêng, và
$$ [e_1, e_2] = \lambda_3 e_3 , \quad [e_2, e_3] = \lambda_1 e_1 , \quad [e_3, e_1] = \lambda_2 e_2 , \qquad \lambda_1 \lambda_2 \lambda_3 \ne 0 . $$
Đặt $f_i = c_ie_i$ với $c_1 = |\lambda_2\lambda_3|^{-1/2}$, và $c_2, c_3$ theo cùng cách. Khi đó $\lambda_i$ trở thành $\lambda_i c_jc_k/c_i = \pm 1$ với dấu cũ. Ánh xạ $x \mapsto -x$ đổi cả ba dấu. Vậy ta có thể lấy các dấu $(+, +, +)$ hoặc $(+, +, -)$, sai khác một thứ tự vòng quanh. Trường hợp thứ nhất là $\mathfrak{so}(3)$. Trường hợp thứ hai là $\mathfrak{sl}(2, \mathbb{R})$: ở đó $\kappa$ có một giá trị dương, chẳng hạn $\kappa(e_1, e_1) = -2\lambda_2\lambda_3 = 2$. Đại số $\mathfrak{sl}(2, \mathbb{R})$ có $\mathfrak{g}' = \mathfrak{g}$ và không phải là $\mathfrak{so}(3)$, nên nó phải là đại số thứ hai.
:::

::: solution exr:gliea-cubic
Đường cong $e^{tX}$ nằm trong nhóm đúng khi $f(e^{tX}v)$ là hằng theo $t$ với mọi $v$. Đạo hàm của nó tại $t$ là $df_w(Xw)$ tại $w = e^{tX}v$. Vậy đại số Lie gồm các $X$ có $df_v(Xv) = 0$ với mọi $v$. Vế trái là một dạng bậc ba theo $v$, có mười hệ số tuyến tính theo chín phần tử của $X$. Chương trình viết chúng ra, với một dạng được cho như một ánh xạ từ các số mũ đến các hệ số:

```go file=examples/G12/liealgebra/groups.go region=cubic
func (f Cubic) Equations() Matrix {
    row := map[[3]int]int{}
    eqs := Matrix{}
    for e, coeff := range f {
        for i := 0; i < 3; i++ {
            if e[i] == 0 {
                continue
            }
            // the term d/dx_i of the monomial times X[i][j] x_j
            for j := 0; j < 3; j++ {
                m := e
                m[i]--
                m[j]++
                r, ok := row[m]
                if !ok {
                    r = len(eqs)
                    row[m] = r
                    eqs = append(eqs, New(1, 9)[0])
                }
                x := eqs[r][3*i+j]
                x.Add(x, big.NewRat(coeff*int64(e[i]), 1))
            }
        }
    }
    return eqs
}
```

Khi đó `Algebra(3, f.Equations())` là một cơ sở của đại số Lie.

Với $xyz$, điều kiện là $yz(Xv)_1 + xz(Xv)_2 + xy(Xv)_3 = 0$. Hệ số của $y^2z$ là $X_{12}$, và theo cùng cách, mọi phần tử ngoài đường chéo bằng $0$. Hệ số của $xyz$ là vết. Vậy số chiều là $2$: các ma trận đường chéo có vết $0$. Với $x^3 + y^3 + z^3$, điều kiện là $\sum_{i,j} v_i^2X_{ij}v_j = 0$. Mọi đơn thức $v_i^2v_j$ đều khác nhau, nên $X = 0$. Không gian null bằng $0$ đúng khi có một định thức con $9 \times 9$ của hệ tuyến tính khác $0$. Điều này đúng với $x^3 + y^3 + z^3$, nên nó đúng ngoài các không điểm của một đa thức không phải là đa thức không. Vậy phần lớn các dạng bậc ba của ba biến có một nhóm rời rạc. Các phép kiểm thử của `examples/G12/liealgebra` cũng tìm được $0$ cho $100$ dạng có hệ số ngẫu nhiên từ $-9$ đến $9$. Với các dạng toàn phương, số chiều ít nhất là $3$.
:::

::: solution exr:gliea-lean
Cả hai vế khai triển thành hai tích. Các thừa số $g^{-1}g$ ở giữa triệt tiêu.

```lean
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Algebra.Lie.OfAssociative
import Mathlib.Basic.Real.Basic

example {n : Type*} [Fintype n] [DecidableEq n] (g : (Matrix n n ℝ)ˣ)
    (X Y : Matrix n n ℝ) :
    (g : Matrix n n ℝ) * ⁅X, Y⁆ * (↑g⁻¹ : Matrix n n ℝ) =
      ⁅(g : Matrix n n ℝ) * X * (↑g⁻¹ : Matrix n n ℝ),
        (g : Matrix n n ℝ) * Y * (↑g⁻¹ : Matrix n n ℝ)⁆ := by
  simp only [Ring.lie_def, mul_sub, sub_mul, mul_assoc, Units.inv_mul_cancel_left]
```

Với các nhóm ma trận, đó là mệnh đề rằng $\operatorname{Ad}(g)$ bảo toàn các móc.
:::
