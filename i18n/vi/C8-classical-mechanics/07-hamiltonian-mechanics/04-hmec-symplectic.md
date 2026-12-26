---
title: "Không gian pha và dạng chính tắc của nó"
source: content/C8-classical-mechanics/07-hamiltonian-mechanics/04-hmec-symplectic.md
source_hash: "4acae57d"
translator: agent
reviewed_by: ""
---

Các phương trình Hamilton có cùng một dạng trong mọi bản đồ tự nhiên. Đằng sau điều này là một đối tượng hình học trên $T^*Q$, đó là $2$-dạng chính tắc của G4.

## Dạng chính tắc

Ta nhắc lại ba điều. Trước hết, [[tautological-one-form|1-dạng chính tắc]] $\lambda$ trên $T^*Q$ là $\sum p_i\,dq^i$ trong mỗi bản đồ tự nhiên (@def:dfm-tautological-form). Dạng chính tắc là $\omega = -d\lambda$. Trong mỗi bản đồ tự nhiên, theo @thm:dfm-symplectic-canonical,
$$ \omega = \sum_{i=1}^n dq^i \wedge dp_i . $$ {#eq:hmec-omega}
Nó là một [[symplectic-form|dạng symplectic]] (@def:dfm-symplectic-form): nó đóng, và $i_X\omega = 0$ chỉ đúng với $X = 0$. Vậy một hàm trơn $H$ có đúng một [[hamiltonian-vector-field|trường vectơ Hamilton]] $X_H$, với $i_{X_H}\omega = dH$ (@def:dfm-hamiltonian-field).

::: definition def:hmec-phase-space (Không gian pha) {lean="none: math3-lean có định nghĩa này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho một hệ có không gian cấu hình $Q$. Khi đó **không gian pha** của hệ là phân thớ đối tiếp xúc $T^*Q$ với dạng $\omega = -d\lambda$. Tổng quát hơn, một không gian pha là một đa tạp $P$ với một dạng symplectic $\omega$. Một hàm Hamilton trên nó là một hàm trơn $H$ trên $P$, cũng có thể phụ thuộc $t$. Các chuyển động của nó là các nghiệm của $z' = X_H(z)$, trong đó $X_H$ được lấy tại mỗi thời điểm.
:::

Với con lắc $Q = S^1$, và $T^*S^1$ là một hình trụ, như trong @fig:hmec-cotangent. Góc đi vòng quanh, và động lượng là độ cao. Hai đầu của @fig:hmec-opening tại $q = \pm\pi$ là một đường thẳng trên hình trụ, và hai điểm yên ngựa là một điểm.

::: figure fig:hmec-cotangent {fig=c8-hmec-cotangent width=0.62}
Không gian pha $T^*S^1$ của con lắc với các mức của $H = \frac12p^2 - \cos q$. Mỗi đường thẳng đứng là một không gian đối tiếp xúc $T_q^*S^1$. Đường phân lưu $H = 1$ đi hai lần qua trạng thái nghỉ ở đỉnh. Các dao động (phần tô bóng) bên trong nó có diện tích $16$, còn các chuyển động quay đi vòng quanh hình trụ.
:::

::: proposition prop:hmec-coordinates (Các phương trình Hamilton không dùng tọa độ) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
1. Trong mỗi bản đồ tự nhiên của $T^*Q$, các nghiệm của $z' = X_H(z)$ là các nghiệm của các phương trình Hamilton @eq:hmec-hamilton. Vậy các phương trình này có cùng một dạng trong mọi bản đồ tự nhiên.
2. Cho $F \colon P \to P'$ là một vi phôi giữa các không gian pha với $F^*\omega' = \omega$, và cho $H'$ là một hàm trên $P'$. Khi đó $F$ đưa các chuyển động của $H' \circ F$ sang các chuyển động của $H'$.
:::

::: proof
1. Cho $X$ có các thành phần $a^i$ theo $q^i$ và $b_i$ theo $p_i$. Theo @eq:hmec-omega, $i_X\omega = \sum(a^i\,dp_i - b_i\,dq^i)$. Nó bằng $dH$ khi và chỉ khi $a^i = \partial H/\partial p_i$ và $b_i = -\partial H/\partial q^i$. Định nghĩa của $X_H$ không dùng bản đồ nào.
2. Cho $X$ là trường Hamilton của $H' \circ F$, và cho $Y = F_*X$ là trường trên $P'$ mà $F$ đưa nó sang. Khi đó $F^*(i_Y\omega') = i_X(F^*\omega') = i_X\omega = d(H' \circ F) = F^*dH'$. Vì $F$ là một vi phôi, $i_Y\omega' = dH'$, nên $Y = X_{H'}$.
:::

::: pitfall pit:hmec-conventions (Các dấu, và các bản đồ của q)
Một số sách định nghĩa $\omega = d\lambda = \sum dp_i \wedge dq^i$, hoặc định nghĩa $X_H$ bởi $i_{X_H}\omega = -dH$. Với cả hai thay đổi, các phương trình Hamilton giữ nguyên. Nếu chỉ thay đổi một trong hai, mọi mũi tên đều đổi chiều. Sách này dùng $\omega = -d\lambda$ và $i_{X_H}\omega = dH$. Ngoài ra, một bản đồ mới của $Q$ làm $p$ thay đổi cùng với $q$. Nếu bạn dùng tọa độ cực cho $q$ mà giữ $p_x$ và $p_y$, thì @eq:hmec-hamilton sai.
:::

::: example ex:hmec-polar-chart (Tọa độ cực trên mặt phẳng)
Trên $T^*\mathbb{R}^2$ bỏ đi các điểm nằm trên $0$, đối vectơ $p_x\,dx + p_y\,dy$ bằng $p_r\,dr + p_\theta\,d\theta$. Từ $x = r\cos\theta$ và $y = r\sin\theta$ ta được $p_r = (xp_x + yp_y)/r$ và $p_\theta = xp_y - yp_x$. Vì $\lambda$ là một dạng trên $T^*Q$, $dx \wedge dp_x + dy \wedge dp_y = dr \wedge dp_r + d\theta \wedge dp_\theta$ mà không cần tính toán gì thêm.
:::

## Một không gian pha không phải là phân thớ đối tiếp xúc

Cho $S^2$ là mặt cầu đơn vị trong $\mathbb{R}^3$ với định hướng ra ngoài và dạng diện tích của nó
$$ \omega_u(a, b) = \det(u, a, b) , \qquad a, b \in T_uS^2 . $$ {#eq:hmec-sphere-form}
Nó đóng, vì nó là một $2$-dạng trên một mặt. Nó là symplectic, vì $\omega_u(a, u \times a) = \lvert a\rvert^2$.

::: proposition prop:hmec-sphere (Độ cao trên mặt cầu)
Cho $n$ là một vectơ đơn vị và $H(u) = n \cdot u$. Trên $S^2$ với dạng @eq:hmec-sphere-form, $X_H(u) = n \times u$. Dòng của nó trong thời gian $t$ là phép quay quanh $n$ một góc $t$, ngược chiều kim đồng hồ khi nhìn từ đầu mút của $n$. Tổng quát hơn, nếu $F$ là một hàm trơn gần $S^2$, thì trường của hạn chế của nó là $X_F(u) = \nabla F(u) \times u$. Dạng $\omega$ không phải là $d\alpha$ với bất kỳ $1$-dạng $\alpha$ nào trên $S^2$.
:::

::: proof
Vectơ $\nabla F(u) \times u$ vuông góc với $u$, nên nó thuộc $T_uS^2$. Với $b \in T_uS^2$,
$$ \det(u, \nabla F \times u, b) = b \cdot \bigl( u \times (\nabla F \times u) \bigr) = b \cdot \bigl( \nabla F - (u \cdot \nabla F)u \bigr) = b \cdot \nabla F = dF(b) . $$
Vậy $i_{X_F}\omega = dF$. Với $F(u) = n \cdot u$ gradient là $n$. Phương trình $u' = n \times u$ giữ nguyên $n \cdot u$, và nó quay phần của $u$ vuông góc với $n$ với tốc độ góc $1$ theo chiều dương quanh $n$. Nếu $\omega = d\alpha$, thì $\int_{S^2}\omega = 0$ theo @thm:stk-stokes, vì $S^2$ không có biên. Nhưng tích phân này là diện tích $4\pi$.
:::

::: lean prop:hmec-sphere
:::

Trên $T^*Q$ dạng chính tắc là $-d\lambda$. Vậy mặt cầu với dạng diện tích của nó không phải là một phân thớ đối tiếp xúc với dạng chính tắc. Nó vẫn là một không gian pha: mỗi hàm trên nó cho một dòng, và các định lý của hai mục tiếp theo đúng cho nó. Với $n = e_3$ mệnh đề trùng với @eq:dfm-rotation-interior, và @fig:hmec-sphere cho thấy dòng này.

::: figure fig:hmec-sphere {fig=c8-hmec-sphere width=0.55}
Dòng của độ cao $H(u) = u_3$ trên mặt cầu đơn vị. Các mức của $H$ là các đường vĩ tuyến. Mọi điểm quay với cùng một tốc độ góc quanh trục. Miền tô bóng chuyển tới miền đậm hơn, và diện tích của nó giữ nguyên.
:::

Hai cực là các trạng thái nghỉ, vì gradient của $H$ dọc theo mặt cầu chỉ triệt tiêu ở đó.

::: check chk:hmec-symplectic
1. Tìm $X_H$ trên $T^*\mathbb{R}$ với $H = qp$, và tìm dòng của nó. Các chuyển động đi trên những đường cong nào?
2. Chứng tỏ rằng $F(q, p) = (-p, q)$ giữ nguyên $dq \wedge dp$. Nó đưa các chuyển động của $\frac12(p^2 + \nu^2q^2)$ sang các chuyển động của hàm nào?
3. Tìm trường của $H(u) = \frac12u_3^2$ trên mặt cầu đơn vị. Những điểm nào đứng yên?
:::
