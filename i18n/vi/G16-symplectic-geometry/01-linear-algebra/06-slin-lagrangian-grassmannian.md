---
title: "Không gian các không gian con Lagrange"
source: content/G16-symplectic-geometry/01-linear-algebra/06-slin-lagrangian-grassmannian.md
source_hash: "a96019d2"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng, các không gian con Lagrange là các đường thẳng qua $0$. Một đường thẳng quay một góc $\pi$ thì trở về vị trí ban đầu, nên tập mọi đường thẳng là một đường tròn, và mỗi vòng các đường thẳng thực hiện một số nguyên nửa vòng quay. Mục này tìm cùng số nguyên đó cho các vòng gồm những không gian con Lagrange trong mọi số chiều.

## Không gian con Lagrange và ma trận unita

::: definition def:slin-lagrangian-grassmannian (Đa tạp Grassmann Lagrange) {lean="none: Mathlib has no Lagrangian subspaces"}
**Đa tạp Grassmann Lagrange** $\Lambda(n)$ là tập mọi không gian con Lagrange của $(\mathbb{R}^{2n}, \omega_0)$.
:::

Cho $u_1, \dots, u_n$ là một cơ sở trực chuẩn của một không gian con Lagrange $L$, đối với tích trong thông thường. Theo @eq:slin-hermitian, tích Hermite của $u_j$ và $u_k$ là $\delta_{jk} - i \cdot 0$. Vậy các $u_j$ là các cột của một ma trận unita $u$, và $L = u\mathbb{R}^n$. Ngược lại, $u\mathbb{R}^n$ là một không gian con Lagrange với mỗi $u \in U(n)$, vì $u$ là symplectic. Nếu $u\mathbb{R}^n = \mathbb{R}^n$, thì các cột của $u$ là thực và $u \in O(n)$. Vậy $U(n)$ tác động bắc cầu lên $\Lambda(n)$, và nhóm con ổn định của $\mathbb{R}^n$ là $O(n)$.

Để có một cấu trúc trơn, ta mô tả $L$ bằng ma trận $\Pi_L$ của phép chiếu trực giao lên $L$. Phần bù trực giao của $L$ là $J_0L$, theo @eq:slin-hermitian. Ta viết $L_A = \{ x + iAx : x \in \mathbb{R}^n \}$ cho đồ thị của một ma trận đối xứng $A$ (@ex:slin-graphs).

::: proposition prop:slin-lagrangian-grassmannian (Đa tạp các không gian con Lagrange) {lean="none: Mathlib has no quotient manifolds of Lie groups"}
Tập các ma trận $\Pi_L$ với $L \in \Lambda(n)$ là một đa tạp con compact liên thông của không gian các ma trận đối xứng $2n \times 2n$. Số chiều của nó là $n(n + 1)/2$. Nhóm $U(n)$ tác động trơn và bắc cầu lên nó, nên $\Lambda(n) = U(n)/O(n)$. Ánh xạ $A \mapsto L_A$ là một bản đồ của tập mở gồm mọi $L$ với $L \cap i\mathbb{R}^n = 0$.
:::

::: proof
Với $u \in U(n)$ ta có $\Pi_{uL} = u\,\Pi_L\,u^{-1}$. Vậy tập này là quỹ đạo của một ma trận dưới một nhóm compact và liên thông, nên nó compact và liên thông.

Nếu $L \cap i\mathbb{R}^n = 0$, thì $L$ chiếu đẳng cấu lên $\mathbb{R}^n$, và $L = L_A$ với một $A$ đối xứng. Cho $\Pi_{11}$ là khối phía trên bên trái của $\Pi_L$, và $\Pi_{21}$ là khối phía dưới bên trái. Với $L = L_A$, chúng là $(1 + A^2)^{-1}$ và $A(1 + A^2)^{-1}$. Vậy $A = \Pi_{21}\Pi_{11}^{-1}$, và $A \mapsto \Pi_{L_A}$ trơn với ánh xạ ngược trơn.

Ảnh là tập mọi $\Pi_L$ mà $\Pi_{11}$ khả nghịch, một tập con mở. Thật vậy, cho $\Pi_{11}x = 0$ với $x \ne 0$. Khi đó $|\Pi_L(x, 0)|^2 = \langle \Pi_L(x, 0), (x, 0) \rangle = 0$, nên $(x, 0)$ trực giao với $L$ và nằm trong $J_0L$. Khi đó $(0, x) = J_0(x, 0)$ nằm trong $L$, và $L \cap i\mathbb{R}^n \ne 0$. Vậy tập mọi $\Pi_L$ là một đa tạp con nhúng ở gần $\Pi_{\mathbb{R}^n}$, có số chiều của không gian các ma trận đối xứng $n \times n$. Các ánh xạ $\Pi \mapsto u\,\Pi\,u^{-1}$ mang điều này đến mọi điểm khác. Bây giờ @thm:lgp-homogeneous đồng nhất quỹ đạo với $U(n)/O(n)$; G4 chỉ phác thảo chứng minh của định lý đó.
:::

## Bình phương của định thức

Nếu $u\mathbb{R}^n = u'\mathbb{R}^n$, thì $u' = ur$ với $r \in O(n)$, nên $\det u' = \pm\det u$. Bình phương không phụ thuộc vào dấu. Vậy
$$ \rho(L) = \det(u)^2 , \qquad L = u\mathbb{R}^n , $$ {#eq:slin-rho}
là một ánh xạ liên tục $\rho \colon \Lambda(n) \to S^1$. Nếu các cột của ma trận phức $Z$ là một cơ sở thực bất kỳ của $L$, thì $Z = uG$ với một ma trận thực khả nghịch $G$. Điều này cho $\rho(L) = \det(Z)^2/|\det Z|^2$.

::: theorem thm:slin-maslov (Các vòng của không gian con Lagrange) {lean="none: Mathlib does not have the fundamental group of the unitary group"}
Ánh xạ $\rho$ cảm sinh một đẳng cấu $\pi_1(\Lambda(n), \mathbb{R}^n) \to \pi_1(S^1, 1) \cong \mathbb{Z}$ với mỗi $n \ge 1$.
:::

::: proof
Vòng $e^{\pi it}\mathbb{R} \oplus \mathbb{R}^{n-1}$ với $0 \le t \le 1$ có $\rho = e^{2\pi it}$, nên đồng cấu là toàn ánh.

Cho $L(t)$ là một vòng tại $\mathbb{R}^n$. Trước hết ta tìm một đường $u(t)$ trong $U(n)$ với $u(0) = I$ và $u(t)\mathbb{R}^n = L(t)$. Ma trận $s(L_A) = (1 + iA)(1 + A^2)^{-1/2}$ là unita, nó phụ thuộc liên tục vào $L_A$, và nó biến $\mathbb{R}^n$ thành $L_A$. Cho $\Lambda_0$ là miền của bản đồ này. Các tập $v\Lambda_0$ với $v \in U(n)$ là mở và phủ $\Lambda(n)$. Vậy có các thời điểm $0 = t_0 < \dots < t_N = 1$ sao cho $L$ ánh xạ $[t_{k-1}, t_k]$ vào một tập $v_k\Lambda_0$. Trên khoảng này, $v_ks(v_k^{-1}L(t))$ là một đường như ta muốn. Ta nhân nó từ bên phải với một phần tử không đổi của $O(n)$, sao cho nó bắt đầu ở nơi đường trước nó kết thúc.

Bây giờ cho $\rho \circ L$ có bậc $0$. Khi đó $\det u(t) = e^{2\pi i\theta(t)}$ với $\theta(0) = 0$, và $\rho(L(t)) = e^{4\pi i\theta(t)}$ cho $\theta(1) = 0$. Vậy $u(1) \in O(n)$ có định thức $1$. Nhóm $SO(n)$ liên thông: theo @cor:spec-real-normal-form, mỗi phần tử là một ma trận khối gồm các phép quay phẳng trong một cơ sở trực chuẩn nào đó, và ta có thể quay các góc về $0$. Ở đây hai trị riêng $-1$ là một phép quay góc $\pi$. Cho $r(t)$ là một đường trong $SO(n)$ từ $I$ đến $u(1)^{-1}$. Khi đó $u(t)r(t)$ là một vòng tại $I$ trong $U(n)$, nó cũng thỏa mãn $u(t)r(t)\mathbb{R}^n = L(t)$, và định thức $e^{2\pi i\theta(t)}$ của nó có bậc $0$. Theo @thm:slin-pi1, nó đồng luân với một vòng hằng. Các ảnh của $\mathbb{R}^n$ qua phép đồng luân này co vòng $L$ lại.
:::

Ta định nghĩa chỉ số Maslov $\mu(L)$ của một vòng $L \colon [0, 1] \to \Lambda(n)$ là bậc của $\rho \circ L$.

::: proposition prop:slin-maslov-rules (Các quy tắc cho chỉ số) {lean="none: Mathlib does not have the fundamental group of the unitary group"}
1. Hai vòng trong $\Lambda(n)$ đồng luân qua các vòng khi và chỉ khi chúng có cùng chỉ số.
2. Với các vòng $L$ trong $\Lambda(m)$ và $L'$ trong $\Lambda(n)$, vòng $L \oplus L'$ trong $\Lambda(m + n)$ có chỉ số $\mu(L) + \mu(L')$.
3. Nếu $P$ là một vòng trong $\operatorname{Sp}(2n)$ và $L$ là một vòng trong $\Lambda(n)$, thì $\mu(PL) = \mu(L) + 2\mu(P)$.
:::

::: proof
Bậc không đổi trong một phép đồng luân. Ngược lại, một đường trong $U(n)$ đưa $L(0)$ về $\mathbb{R}^n$ dời vòng $L$ thành một vòng tại $\mathbb{R}^n$ có cùng chỉ số, và khi đó áp dụng được @thm:slin-maslov. Đây là quy tắc 1. Với quy tắc 2, một ma trận unita cho $L \oplus L'$ có các khối $u$ và $u'$, nên $\rho(L \oplus L') = \rho(L)\rho(L')$. Với quy tắc 3, phép co rút @eq:slin-retraction cho một phép đồng luân từ $PL$ đến $UL$, trong đó $U$ là phần unita của $P$. Nếu $L = u\mathbb{R}^n$, thì $UL = (Uu)\mathbb{R}^n$ và $\rho(UL) = \det(U)^2\rho(L)$. Bậc của $\det(U)^2$ là $2\mu(P)$.
:::

::: example ex:slin-loops (Các vòng có chỉ số nhỏ)
Đường thẳng $e^{\pi it}\mathbb{R}$ quay ngược chiều kim đồng hồ một góc $\pi$ và có chỉ số $1$. Phép quay theo chiều kim đồng hồ có chỉ số $-1$, và một đường thẳng đu đưa rồi quay về có chỉ số $0$ (@fig:slin-maslov). Trong $\mathbb{C}^2$, vòng $e^{\pi it}\mathbb{R} \oplus \mathbb{R}$ có chỉ số $1$. Vòng $e^{\pi it}\mathbb{R}^2$ có $\rho = e^{4\pi it}$ và chỉ số $2$.
:::

::: figure fig:slin-maslov {fig=g16-slin-maslov width=1.0}
Hai vòng các đường thẳng trong mặt phẳng và các giá trị của $\rho$ trên đường tròn đơn vị. (a) Đường thẳng quay ngược chiều kim đồng hồ một góc $\pi$, và (b) $\rho$ chạy quanh đường tròn một lần, nên chỉ số là $1$. (c) Đường thẳng đu đưa sang cả hai phía rồi quay về. (d) Giá trị $\rho$ chuyển động trên một cung rồi trở lại, và chỉ số là $0$. Các số $0, 1, \dots$ cho thứ tự của các vị trí.
:::

::: check chk:slin-lagrangian-grassmannian
1. Tìm $\rho$ cho đường thẳng sinh bởi $1 + i$ trong $\mathbb{C}$ và cho không gian con $i\mathbb{R}^2$ của $\mathbb{C}^2$.
2. Tìm chỉ số của vòng $e^{2\pi it}\mathbb{R} \oplus e^{-\pi it}\mathbb{R}$, $0 \le t \le 1$.
3. Số chiều của $\Lambda(3)$ là bao nhiêu?
4. Dòng của $\pi|z|^2$ trên $\mathbb{R}^{2n}$ dời $\mathbb{R}^n$ theo một vòng với $0 \le t \le 1$. Tìm chỉ số của nó theo hai cách.
:::
