---
title: "Lời giải"
source: content/G16-symplectic-geometry/07-convexity-toric/solutions.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:delz-opening
1. Nếu $a_{33} = 0$, thì $a_{11} + a_{22} = 4$. Đây là cạnh từ $(3, 1)$ đến $(1, 3)$. Nếu $a_{33} = 3$, thì $a_{11} + a_{22} = 1$. Đây là cạnh từ $(1, 0)$ đến $(0, 1)$.
2. Hai phần tử đầu của các hoán vị là $(1, 1)$, $(1, 0)$ và $(0, 1)$. Chúng là các đỉnh của tam giác.
3. Theo @thm:momt-torus-dimension, xuyến có số chiều nhiều nhất bằng nửa số chiều của đa tạp. Với $\mathcal{O}_\lambda$, nửa này là $3$.
:::

::: answer chk:delz-normal-form
1. $C_0$ là cả đường thẳng, vì cả hai dấu đều xuất hiện. Thớ là $\{\lvert z_1\rvert = \lvert z_2\rvert\}$. Nó là một nón trên một mặt xuyến với đỉnh $0$, nên nó liên thông.
2. Phần tử $t$ giữ cố định $(1, 0)$ khi và chỉ khi $2t$ là một số nguyên. Vậy $H = \{0, \frac12\}$, $H_0$ là tầm thường, $K = T$ và $\Gamma = H$. Không gian $\mathbb{C}^{n - r}$ là tọa độ thứ hai, và $\frac12$ tác động lên nó bởi $e^{-\pi i} = -1$.
3. Tính chất 2 sai. Trong một hình cầu nhỏ, thớ phía trên $c \ne 0$ là một hypebol có hai nhánh. Tính chất thứ nhất đúng với nón $\mathbb{R}$.
:::

::: answer chk:delz-local-global
1. Nó được dùng trong @lem:delz-components, ở đó các thớ có hữu hạn thành phần và $Y$ là compact. Nó lại được dùng trong @lem:delz-length-metric, ở đó các điểm $m_i$ có một giới hạn. Trong hình vành khăn, hai điểm ở hai phía đối nhau của lỗ thủng không có đường ngắn nhất nào nối chúng, nên các điểm $m_i$ không có giới hạn trong không gian.
2. Điều kiện về các thớ sai tại hai điểm yên ngựa. Ở gần chúng, một thớ có hai nhánh. Tại cực đại và cực tiểu, các nón là các nửa đường thẳng.
3. Không. Ảnh sẽ mở trong $\mathbb{R}^k$ và compact, và nó khác rỗng. Với $k \ge 1$ không có tập nào như vậy.
:::

::: answer chk:delz-convexity
1. Ảnh là một khoảng có hai đầu mút khác nhau. Theo phần 2, nó là bao lồi của các giá trị tại các điểm bất động, nên cả hai đầu mút là các giá trị như vậy.
2. Ảnh là tam giác, và các điểm bất động là $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$ phía trên ba đỉnh.
3. Bao hàm $P \subseteq \Delta$ dùng nó. Bao hàm kia dùng các nón địa phương của phần 3.
:::

::: answer chk:delz-schur-horn
1. Có. Nó là trung điểm của $(3, 1, 0)$ và $(1, 3, 0)$.
2. Các đường chéo là các điểm $(s, 1 - s)$ với $0 \le s \le 1$. Một ma trận có đường chéo $(\frac12, \frac12)$ có định thức $0$, nên $\lvert a_{12}\rvert = \frac12$. Các ma trận này lập thành một đường tròn.
3. Tập $\mathcal{O}_\lambda$ là một đa tạp symplectic compact liên thông với mỗi $\lambda$, và định lý lồi không có điều kiện nào về số chiều của nó hay về tác động.
:::

::: answer chk:delz-construction
1. Có. Các pháp tuyến của nó là $(1, 0)$, $(0, 1)$, $(-1, -1)$, như với tam giác nhỏ. $M_\Delta$ là $\mathbb{C}P^2$ có đường thẳng với diện tích $3$.
2. Điều kiện là $t_1 = t_3$ và $t_2 = 2t_3$, nên $N$ gồm các phần tử $(t, 2t, t)$. Phía trên đỉnh $(0, 1)$ ta có $s = (0, 1, 0)$, nên điểm $z = (0, 1/\sqrt\pi, 0)$ nằm trong $Z$. Phần tử với $t = \frac12$ giữ cố định nó.
3. Các pháp tuyến là $(1, 0)$, $(0, 1)$, $(-1, 0)$, $(0, -1)$. Vậy $N = \{(t, t', t, t')\}$, một xuyến có số chiều $2$.
:::

::: answer chk:delz-uniqueness
1. $A_f$ là tác động của phần tử $(\frac12, 0)$ của $T^2$. Với $f$ tuyến tính, ánh xạ $A_f$ là ánh xạ đồng nhất khi và chỉ khi các hệ số của $f$ là các số nguyên.
2. Nó được dùng cho phần 2 của @lem:delz-local-automorphisms. Ở đó ánh xạ đến xuyến được nâng lên $\mathbb{R}^n$, và $f$ là một tích phân dọc theo các đoạn thẳng.
3. Cho $\theta(a) = \frac{1}{\lvert a\rvert^2}(-a_2, a_1)$. Đây là gradient của góc cực một cách địa phương, nên $(q, a) \mapsto (q + \theta(a), a)$ là symplectic. Nếu nó là $A_f$, thì $\nabla f - \theta$ sẽ là hằng. Nhưng tích phân của $\theta$ dọc theo một đường tròn quanh lỗ thủng là $2\pi$, còn các tích phân của một gradient và của một hằng là $0$.
:::

::: answer chk:delz-reading
1. Thể tích là $2$, và có bốn đỉnh, nên $\chi = 4$. Theo @exr:delz-second-betti, $b_2 = 4 - 2 = 2$.
2. Diện tích là $3 - 1 = 2$, và số tự giao là $1 - 1 = 0$.
3. Nó sẽ là một đa tạp toric với $b_1 = 4$, trái với @prop:delz-euler.
:::

## Bài tập

::: solution exr:delz-two-spheres
Ảnh là hình chữ nhật $[0, 1] \times [0, 2]$. Các trọng là các vectơ cạnh nguyên thủy. Chúng là $(1, 0), (0, 1)$ tại $(0, 0)$, và $(-1, 0), (0, 1)$ tại $(1, 0)$. Tại $(1, 2)$ chúng là $(-1, 0), (0, -1)$, và tại $(0, 2)$ chúng là $(1, 0), (0, -1)$.
:::

::: solution exr:delz-four-triangles
Ta đi vòng theo ngược chiều kim đồng hồ và lấy các định thức của các vectơ cạnh nguyên thủy liên tiếp.

1. Các vectơ là $(1, 0)$, $(0, 1)$, $(-1, -1)$, với các định thức $1, 1, 1$. Đây là một đa giác Delzant.
2. Các vectơ là $(1, 0)$, $(-3, 2)$, $(0, -1)$. Định thức tại $(3, 0)$ là $2$, nên nó không phải là đa giác Delzant.
3. Các vectơ là $(2, 1)$, $(-1, 1)$, $(-1, -2)$. Định thức thứ nhất là $3$, nên nó không phải là đa giác Delzant.
4. Các vectơ là $(1, 2)$, $(-1, -1)$, $(0, -1)$. Các định thức là $-1 + 2 = 1$, $1$ và $1$. Đây là một đa giác Delzant.
:::

::: solution exr:delz-real-two
Một ma trận như vậy là phép chiếu trực giao lên một đường thẳng. Với đường thẳng sinh bởi $(\cos s, \sin s)$, nó là
$$ \begin{pmatrix} \cos^2 s & \cos s\sin s \\ \cos s\sin s & \sin^2 s \end{pmatrix} . $$
Các đường chéo là các điểm của đoạn thẳng từ $(1, 0)$ đến $(0, 1)$. Phần tử ngoài đường chéo thỏa mãn $a_{12}^2 = a_{11}a_{22}$. Vậy có một ma trận phía trên mỗi đầu mút, và có hai ma trận phía trên mỗi điểm trong. Trong trường hợp Hermite, có một đường tròn phía trên mỗi điểm trong, và nó liên thông.
:::

::: solution exr:delz-cut-volume
Lấy tam giác $(0, 0)$, $(3, 0)$, $(0, 3)$, và cắt $(0, 0)$ với cỡ $1$ và $(3, 0)$ với cỡ $\frac32$. Điều này được phép, vì sau lần cắt thứ nhất các cạnh tại $(3, 0)$ có các độ dài $2$ và $3$. Thể tích là $\frac92 - \frac12 - \frac98 = \frac{23}{8}$. Cạnh dưới còn lại độ dài $3 - 1 - \frac32 = \frac12$. Cạnh trái có độ dài $2$, cạnh cũ thứ ba có $\frac32$, và các cạnh mới có $1$ và $\frac32$.
:::

::: solution exr:delz-cp3
Theo @ex:momt-cpn-simplex, được co giãn để đường thẳng có diện tích $1$, ảnh là đơn hình $a_1, a_2, a_3 \ge 0$, $a_1 + a_2 + a_3 \le 1$. Các pháp tuyến là $e_1, e_2, e_3$ và $(-1, -1, -1)$. Ba vectơ bất kỳ trong số đó có định thức $\pm 1$. Thể tích là $\frac16$, và $\chi = 4$. Sáu cạnh có các phương $e_i$ và $e_i - e_j$, và các vectơ này nguyên thủy. Mỗi cạnh có độ dài theo dàn $1$, nên mỗi mặt cầu có diện tích $1$.
:::

::: solution exr:delz-schur
Giả sử $x$ không nằm trong bao lồi. Như trong chứng minh của @thm:delz-convexity, có một vectơ $\xi$ với $\langle x, \xi\rangle > \langle\lambda_\sigma, \xi\rangle$ với mọi $\sigma$. Hoán vị các hàng của $P$ và các phần tử của $\lambda$, cùng với các cột của $P$, sao cho $\xi_1 \ge \dots \ge \xi_n$ và $\lambda_1 \ge \dots \ge \lambda_n$. Với mỗi $k$
$$ X_k := x_1 + \dots + x_k = \sum_{j = 1}^n q_j\lambda_j , \qquad q_j = \sum_{i \le k} p_{ij} \in [0, 1] , \quad \sum_j q_j = k . $$
Một tổng như vậy không lớn hơn $\Lambda_k := \lambda_1 + \dots + \lambda_k$, vì $\Lambda_k - X_k = \sum_{j \le k} (1 - q_j)(\lambda_j - \lambda_k) + \sum_{j > k} q_j(\lambda_k - \lambda_j) \ge 0$. Ngoài ra $X_n = \Lambda_n$. Bây giờ
$$ \langle x, \xi\rangle = \sum_{k < n} (\xi_k - \xi_{k + 1})X_k + \xi_nX_n \le \sum_{k < n} (\xi_k - \xi_{k + 1})\Lambda_k + \xi_n\Lambda_n = \langle\lambda, \xi\rangle , $$
và đây là một mâu thuẫn.
:::

::: solution exr:delz-largest-eigenvalue
Mỗi vectơ $\lambda_\sigma$ có các phần tử $\le \lambda_1$, và mỗi điểm của bao lồi cũng vậy. Bây giờ cho $a_{11} = \lambda_1$. Khi đó $A$ là một điểm cực đại của thành phần $\pi a_{11}$ của ánh xạ mômen trên $\mathcal{O}_\lambda$. Vậy vi phân của nó là $0$ tại $A$, và theo @eq:momt-moment-map, trường của $e_1 \in \mathfrak{t}$ là $0$ tại $A$. Do đó đường tròn các ma trận $\operatorname{diag}(e^{-2\pi it}, 1, \dots, 1)$ giữ cố định $A$. Nó nhân $a_{1j}$ với $e^{-2\pi it}$ với $j \ne 1$, nên $a_{1j} = 0$.
:::

::: solution exr:delz-subcircle
Ánh xạ mômen là $m_1\mu_1 + m_2\mu_2$. Ảnh của nó là ảnh của tam giác qua $(a_1, a_2) \mapsto m_1a_1 + m_2a_2$. Đây là khoảng từ số nhỏ nhất đến số lớn nhất trong các số $0$, $cm_1$, $cm_2$. Đường tròn tác động bởi $[z_1 : z_2 : z_3] \mapsto [e^{-2\pi im_1t}z_1 : e^{-2\pi im_2t}z_2 : z_3]$. Một điểm là bất động khi và chỉ khi các số mũ, lấy trong $m_1$, $m_2$, $0$, của các tọa độ khác không của nó bằng nhau. Vậy có đúng ba điểm bất động nếu $0$, $m_1$, $m_2$ khác nhau. Nếu hai số trong chúng bằng nhau, thì có một đường thẳng gồm các điểm bất động.
:::

::: solution exr:delz-three-fixed-points
Đa tạp là toric, và ảnh của nó là một đa giác Delzant. Đa giác này có các điểm trong, nên nó có ít nhất ba đỉnh. Mỗi điểm phía trên một đỉnh là bất động. Nếu có đúng ba điểm bất động, thì đa giác là một tam giác. Theo @exr:delz-triangles, một phép đổi cơ sở của $\mathbb{Z}^2$, tức là một tự đẳng cấu của xuyến, và một phép tịnh tiến cho tam giác $(0, 0)$, $(c, 0)$, $(0, c)$. Theo @thm:delz-uniqueness, đa tạp là $\mathbb{C}P^2$ có đường thẳng với diện tích $c$.
:::

::: solution exr:delz-second-betti
Một đa tạp symplectic có định hướng. Theo @prop:drc-poincare-duality, $b_4 = b_0 = 1$ và $b_3 = b_1$, và $b_1 = 0$ theo @prop:delz-euler. Một đa giác có $d$ cạnh thì có $d$ đỉnh. Vậy $d = \chi(M) = 2 + b_2$.
:::

::: solution exr:delz-triangles
Cho $\nu_1, \nu_2, \nu_3$ là các pháp tuyến theo thứ tự ngược chiều kim đồng hồ. Các định thức $\det(\nu_1, \nu_2)$, $\det(\nu_2, \nu_3)$ và $\det(\nu_3, \nu_1)$ bằng $1$. Một ma trận $g \in GL_2(\mathbb{Z})$ trên mặt phẳng biến đổi các pháp tuyến bởi ma trận chuyển vị nghịch đảo. Vậy ta có thể giả sử $\nu_1 = (1, 0)$ và $\nu_2 = (0, 1)$. Với $\nu_3 = (p, q)$, các định thức là $-p = 1$ và $-q = 1$. Do đó tam giác là $a_1 \ge c_1$, $a_2 \ge c_2$, $a_1 + a_2 \le c_3$. Một phép tịnh tiến làm cho $c_1 = c_2 = 0$, và $c = c_3 - c_1 - c_2$ là dương.
:::

::: solution exr:delz-circle-valued
Trường là $\xi_M = 2\partial_q$, và $\omega(\xi_M, \cdot) = 2\,dp$. Vậy $f(q, p) = 2p$ modulo $1$ có tính chất đó. Thớ phía trên $c$ gồm các đường tròn $p = \frac c2$ và $p = \frac{c + 1}2$. Tác động không có ánh xạ mômen nào với giá trị trong $\mathbb{R}$, vì $2\,dp$ không khớp trên mặt xuyến.
:::

::: solution exr:delz-first-step
Ta viết $b_j = -e_j$, nên $\nu_{j - 1} + \nu_{j + 1} = b_j\nu_j$. Hai pháp tuyến kề nhau có định thức $1$.

1. Trong trường hợp thứ nhất, lấy các tọa độ với $\nu_p = (1, 0)$ và $\nu_q = (0, 1)$, và cho $h(x, y) = x + y$. Trong trường hợp thứ hai, cho $\nu_p = (1, 0)$, cho các pháp tuyến ở giữa nằm trong $y > 0$, và cho $h(x, y) = y$. Trong cả hai trường hợp, $h$ là một số nguyên dương trên các pháp tuyến ở giữa và $\ge 0$ tại $\nu_p$ và $\nu_q$. Trong trường hợp thứ nhất, các pháp tuyến ở giữa có các tọa độ $\ge 1$, nên $h \ge 2$ ở đó, và $h = 1$ ở hai đầu. Cho $\nu_j$ là pháp tuyến ở giữa đầu tiên có $h$ lớn nhất. Khi đó $h(\nu_{j - 1}) < h(\nu_j)$ và $h(\nu_{j + 1}) \le h(\nu_j)$. Trong trường hợp thứ hai, ít nhất một pháp tuyến kề với $\nu_j$ nằm ở giữa, nên trong cả hai trường hợp $h(\nu_{j - 1}) + h(\nu_{j + 1}) > 0$. Vì vậy $0 < b_jh(\nu_j) < 2h(\nu_j)$, và $b_j = 1$.
2. Cho $\nu_i$ là một pháp tuyến có độ dài Euclid lớn nhất. Khi đó $\lvert b_i\rvert\lvert\nu_i\rvert \le \lvert\nu_{i - 1}\rvert + \lvert\nu_{i + 1}\rvert \le 2\lvert\nu_i\rvert$. Dấu bằng đòi hỏi cả hai pháp tuyến kề song song với $\nu_i$, và điều này sai. Vậy $b_i \in \{1, 0, -1\}$. Với $b_i = 1$ ta đã xong. Còn lại $d - 3 \ge 2$ pháp tuyến khác, và chúng nằm giữa $\nu_{i + 1}$ và $\nu_{i - 1}$. Nếu $b_i = 0$, thì $\nu_{i - 1} = -\nu_{i + 1}$, và trường hợp thứ hai của phần 1 áp dụng được. Nếu $b_i = -1$, thì $\nu_{i - 1} = -\nu_i - \nu_{i + 1}$. Vậy $\det(\nu_{i + 1}, \nu_{i - 1}) = \det(\nu_i, \nu_{i + 1}) = 1$, và trường hợp thứ nhất áp dụng được.
3. Cho $e_j = -1$, nên $\nu_j = \nu_{j - 1} + \nu_{j + 1}$ và $\det(\nu_{j - 1}, \nu_{j + 1}) = 1$. Cho $\ell$ là độ dài theo dàn của cạnh thứ $j$, với các đầu mút $P$ và $Q$. Tại $P$ ta có $s_{j - 1} = 0$ và $s_{j + 1} = \ell$, và tại $Q$ hai giá trị đổi chỗ cho nhau. Vậy $s_j = s_{j - 1} + s_{j + 1} - \ell$. Cho $v$ là điểm với $s_{j - 1}(v) = s_{j + 1}(v) = 0$. Một pháp tuyến $\nu_i$ khác không nằm trong miền góc giữa $\nu_{j - 1}$ và $\nu_{j + 1}$, nên $\nu_i = \alpha\nu_{j - 1} + \beta\nu_{j + 1}$ với $\alpha < 0$ hoặc $\beta < 0$. Bây giờ $s_i(v) = s_i(P) - \beta\ell = s_i(Q) - \alpha\ell$. Cả $s_i(P)$ và $s_i(Q)$ đều $\ge 0$, nên $s_i(v) > 0$.

    Bỏ đi bất đẳng thức thứ $j$. Việc này thêm vào các điểm với $s_{j - 1}, s_{j + 1} \ge 0$ và $s_{j - 1} + s_{j + 1} < \ell$ mà tại đó các $s_i$ khác $\ge 0$. Chúng nằm trong tam giác $v, P, Q$, và mọi điểm của tam giác này thỏa mãn các bất đẳng thức khác. Vậy tập mới $\Delta'$ là $\Delta$ cùng với tam giác này. Nó compact và có $d - 1$ cạnh. Tại đỉnh mới $v$, các pháp tuyến $\nu_{j - 1}, \nu_{j + 1}$ là một cơ sở, và các đỉnh khác đã là đỉnh của $\Delta$. Theo @lem:delz-facets, $\Delta'$ là một đa giác Delzant. Các cạnh của $\Delta'$ tại $v$ dài hơn $\ell$, và $\Delta$ là $\Delta'$ có góc $v$ bị cắt với cỡ $\ell$.
:::

::: solution exr:delz-twelve
*Ba cạnh.* Theo @exr:delz-triangles, ta có thể lấy các pháp tuyến $(1, 0)$, $(0, 1)$, $(-1, -1)$. Tổng của chúng là $0$, nên $e_i = 1$ với mỗi $i$, và tổng là $3 = 12 - 9$.

*Bốn cạnh.* Ta có thể lấy $\nu_1 = (1, 0)$ và $\nu_2 = (0, 1)$. Các điều kiện $\det(\nu_2, \nu_3) = 1$ và $\det(\nu_4, \nu_1) = 1$ cho $\nu_3 = (-1, p)$ và $\nu_4 = (q, -1)$. Từ $\det(\nu_3, \nu_4) = 1 - pq = 1$ ta được $pq = 0$. Bây giờ $\nu_1 + \nu_3 = (0, p)$ cho $e_2 = -p$. Vectơ $\nu_2 + \nu_4 = (q, 0)$ cho $e_1 = -q$. Nếu $q = 0$, thì $e_3 = 0$. Nếu $p = 0$, thì $\nu_3 = (-1, 0)$ và $e_3 = q$. Vậy $e_3 = q$ trong cả hai trường hợp, và theo cùng cách đó $e_4 = p$. Tổng là $0$.

*Nhiều cạnh hơn.* Với $d \ge 5$, đa giác nhận được từ một đa giác có $d - 1$ cạnh bằng cách cắt một góc (@exr:delz-first-step). Cạnh mới có $e = -1$. Một pháp tuyến $\nu$ kề với cạnh mới trước đó có các pháp tuyến kề $\nu'$ và $\nu''$ với $\nu' + \nu'' = -e\nu$. Bây giờ các pháp tuyến kề của nó là $\nu'$ và $\nu + \nu''$, nên số của nó là $e - 1$. Các số khác giữ nguyên. Vậy tổng thay đổi một lượng $-3$, và quy nạp cho công thức.
:::

::: solution exr:delz-real-schur-horn
Cho $D$ là tập các đường chéo của các ma trận đối xứng thực có phổ $\lambda$. Các ma trận hoán vị cho thấy $D$ đóng đối với các hoán vị của các tọa độ.

*Một bước.* Cho $y \in D$ là đường chéo của $A$, cho $y_j \ge y_k$ và $0 \le \delta \le y_j - y_k$. Ta khẳng định rằng $y - \delta(e_j - e_k) \in D$. Quay trong mặt phẳng của các tọa độ $j$ và $k$ một góc từ $0$ đến $\frac\pi2$. Các phần tử $y_j$ và $y_k$ thay đổi liên tục, tổng của chúng là hằng số, và cuối cùng chúng đổi chỗ cho nhau. Mọi phần tử khác trên đường chéo giữ nguyên. Theo định lý giá trị trung gian, phần tử thứ $j$ có giá trị $y_j - \delta$ với một góc nào đó.

*Nhiều bước.* Cho $x$ nằm trong bao lồi. Ta có thể giả sử $x$ và $\lambda$ được sắp từ lớn đến nhỏ. Tổng của $k$ phần tử đầu của mỗi $\lambda_\sigma$ không lớn hơn $\lambda_1 + \dots + \lambda_k$. Vậy các tổng riêng của $x$ thỏa mãn $X_k \le \Lambda_k$, với dấu bằng khi $k = n$. Ta bắt đầu với $y = \lambda \in D$. Giả sử $y \in D$ được sắp thứ tự với $X_k \le Y_k$, $X_n = Y_n$ và $y \ne x$. Phần tử đầu tiên mà tại đó $x$ và $y$ khác nhau có $x_i < y_i$. Cho $j$ là chỉ số lớn nhất với $x_j < y_j$. Vì các tổng bằng nhau, có một $k > j$ với $x_k > y_k$, và ta lấy số nhỏ nhất. Ở giữa $j$ và $k$ các phần tử trùng nhau. Cho $\delta = \min(y_j - x_j, x_k - y_k)$ và $y' = y - \delta(e_j - e_k)$. Khi đó $y'_j \ge x_j \ge x_k \ge y'_k$. Vậy $\delta \le y_j - y_k$ và $y' \in D$.

Vectơ $y'$ được sắp thứ tự, vì $y'_j \ge x_j$ và $y'_k \le x_k$, và các phần tử ở giữa là các phần tử của $x$. Với $j \le i < k$ ta có $Y_i - X_i = Y_{j - 1} - X_{j - 1} + y_j - x_j \ge \delta$, nên $X_i \le Y'_i$. Các tổng riêng khác không thay đổi. Vectơ $y'$ trùng với $x$ ở ít nhất một vị trí nhiều hơn so với $y$. Sau nhiều nhất $n$ bước ta đến $x$, nên $x \in D$.
:::

::: solution exr:delz-corner-balls
1. Hình cầu cỡ $c$ nằm trong miền của bản đồ khi và chỉ khi $c$ không lớn hơn độ dài theo dàn của mỗi cạnh tại đỉnh đó. Với $c$ lớn hơn, hình cầu chứa một điểm thuộc về đầu kia của một cạnh. Với $c$ nhỏ hơn hoặc bằng, dùng chứng minh của @prop:delz-corner. Các cạnh có các độ dài $b$, $a$, $b$, $a + kb$. Vậy cỡ lớn nhất là $\min(a, b)$ ở hai đỉnh bên phải, và $\min(b, a + kb)$ ở hai đỉnh bên trái. Với $k \ge 1$, số cuối cùng là $b$.
2. Diện tích của $\Delta_{1, 1, 1}$ là $\frac32$. Một hình cầu tại đỉnh cỡ $c$ nằm phía trên một tam giác có diện tích $\frac{c^2}2$. Hai hình cầu tại cùng một đỉnh không rời nhau. Cho $c_1, c_2$ là các cỡ ở hai đầu của cạnh dưới, và $c_3, c_4$ ở hai đầu của cạnh trên, với $0$ nếu không có hình cầu nào. Mỗi cạnh trong hai cạnh này có độ dài theo dàn $1$, và trên cạnh dưới, các hình cầu phủ các đoạn có độ dài $c_1$ và $c_2$. Vậy $c_1 + c_2 \le 1$ và $c_3 + c_4 \le 1$. Khi đó $\frac12(c_1^2 + c_2^2 + c_3^2 + c_4^2) \le \frac12 + \frac12 = 1$, và đây là $\frac23$ của $\frac32$. Để đạt giá trị này, lấy các hình cầu cỡ $1$ tại $(0, 0)$ và $(0, 2)$. Hình cầu thứ nhất nằm phía trên các điểm với $x + y < 1$, nên $y < 1$. Hình cầu thứ hai nằm phía trên các điểm $(0, 2) + s(1, -1) + r(0, -1)$ với $s + r < 1$, nên $y > 1$.
:::

::: solution exr:delz-level-set
Các số là $s_1 = y$, $s_2 = 1 - x$, $s_3 = 1 + 2(1 - x) - y$ và $s_4 = x$. Các pháp tuyến thỏa mãn $\nu_2 + \nu_4 = 0$ và $\nu_1 + \nu_3 + 2\nu_4 = 0$. Vậy $Z$ được cho bởi
$$ \pi(\lvert z_2\rvert^2 + \lvert z_4\rvert^2) = 1 , \qquad \pi(\lvert z_1\rvert^2 + \lvert z_3\rvert^2 + 2\lvert z_4\rvert^2) = 3 . $$
Phép thử `TestLevel` trong `examples/G16/toric` kiểm tra chúng trên $1000$ điểm. Với thể tích, lấy bản đồ tại $(0, 0)$, với $x = \pi\lvert z_1\rvert^2$ và $y = \pi\lvert z_2\rvert^2$. Phép thử `TestVolume` lấy $10^6$ điểm ngẫu nhiên của một hình hộp trong $\mathbb{C}^2$ và đếm các điểm với $x < 1$ và $y < 1 + 2(1 - x)$. Nó in ra $2.001$. Thể tích chính xác là $ab + \frac12kb^2 = 2$.
:::

::: solution exr:delz-lean
Các hàng có tổng $1$ vì $UU^* = 1$, và các cột cũng vậy vì $U^*U = 1$. Khẳng định cuối cùng là công thức của tích.

```lean
open Matrix in
example {n : ℕ} (U : Matrix (Fin n) (Fin n) ℂ)
    (hU : U ∈ unitaryGroup (Fin n) ℂ) (l : Fin n → ℝ) :
    (of fun i j => Complex.normSq (U i j)) ∈ doublyStochastic ℝ (Fin n) ∧
    ∀ i, (U * diagonal (fun j => (l j : ℂ)) * Uᴴ) i i =
      ((∑ j, Complex.normSq (U i j) * l j : ℝ) : ℂ) := by
  have h1 : U * Uᴴ = 1 := mem_unitaryGroup_iff.mp hU
  have h2 : Uᴴ * U = 1 := mem_unitaryGroup_iff'.mp hU
  refine ⟨mem_doublyStochastic_iff_sum.mpr ⟨fun i j => ?_, fun i => ?_, fun j => ?_⟩, fun i => ?_⟩
  · exact Complex.normSq_nonneg _
  · have h := congrFun (congrFun h1 i) i
    simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.one_apply_eq, Complex.star_def,
      Complex.mul_conj] at h
    simp only [of_apply]
    exact_mod_cast h
  · have h := congrFun (congrFun h2 j) j
    simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.one_apply_eq, Complex.star_def,
      ← Complex.normSq_eq_conj_mul_self] at h
    simp only [of_apply]
    exact_mod_cast h
  · rw [Matrix.mul_apply]
    push_cast
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Matrix.mul_diagonal, Matrix.conjTranspose_apply, Complex.star_def, ← Complex.mul_conj]
    ring
```
:::
