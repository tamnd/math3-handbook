---
title: "Các đa tạp con Lagrange khớp"
source: content/G16-symplectic-geometry/04-lagrangian-submanifolds/07-lagr-exact.md
source_hash: "226bf09f"
translator: agent
reviewed_by: ""
---

Trên một đa tạp con Lagrange $L$ của $T^*Q$, dạng $\lambda$ là đóng, vì $d\lambda = -\omega$ bằng không ở đó. Ta hỏi nó có khớp không.

::: definition def:lagr-exact (Đa tạp con Lagrange khớp) {lean="none: Mathlib has no differential forms on cotangent bundles of manifolds"}
Cho $L$ là một đa tạp con Lagrange của $T^*Q$, hoặc của $\mathbb{R}^{2n} = T^*\mathbb{R}^n$. Nó là một **đa tạp con Lagrange khớp** nếu $\lambda|_L = df$ với một hàm trơn $f$ trên $L$. Một phép dìm Lagrange $w \colon L \to T^*Q$ là khớp nếu $w^*\lambda$ khớp.
:::

Các thớ và các phân thớ đối pháp là khớp, vì $\lambda$ bằng không trên chúng. Đồ thị $\Gamma_\alpha$ là khớp khi và chỉ khi $\alpha$ khớp, theo @prop:lagr-tautological.

*Các ánh xạ Hamilton giữ nguyên tính khớp.* Cho $\varphi_t = \varphi_H^t$ là một dòng Hamilton trên $T^*Q$ với trường $X_t$. Theo @lem:darb-time-derivative và công thức Cartan,
$$ \frac{d}{dt}\varphi_t^*\lambda = \varphi_t^*\bigl( i_{X_t}d\lambda + d(\lambda(X_t)) \bigr) = d\bigl( (\lambda(X_t) - H_t) \circ \varphi_t \bigr) . $$ {#eq:lagr-exact-flow}
Vậy $\varphi_t^*\lambda - \lambda$ là khớp, và $\varphi_t(L)$ khớp nếu $L$ khớp. Trong $\mathbb{R}^{2n}$ điều này đúng với mỗi vi phôi symplectic $\varphi$. Ở đó $\varphi^*\lambda - \lambda$ đóng, nên nó khớp theo @thm:drc-poincare-lemma.

## Các đường cong trong mặt phẳng

::: proposition prop:lagr-plane-exact (Không có đường cong đóng khớp trong mặt phẳng) {lean="none: Mathlib has no Jordan curve theorem and no Stokes theorem for domains with a smooth boundary"}
Cho $C \subset \mathbb{R}^2$ là một đường cong đóng nhúng. Khi đó $\bigl| \int_C \lambda \bigr|$ là diện tích bên trong $C$. Vậy $C$ không khớp.
:::

::: proof
Theo @thm:stk-jordan-brouwer, $\mathbb{R}^2 \setminus C$ có hai thành phần, một thành phần bị chặn $D$ và một thành phần không bị chặn, và $C$ là biên của mỗi thành phần. Ở gần một điểm của $C$, lấy một bản đồ trong đó $C$ là một đường thẳng. Mỗi nửa đĩa trong hai nửa đĩa nằm trong một thành phần, và cả hai thành phần đều đến gần điểm đó. Vậy một nửa đĩa nằm trong $D$ còn nửa kia thì không. Do đó $D \cup C$ là một miền compact có biên trơn $C$. Cho $C$ định hướng biên. Theo @thm:stk-stokes,
$$ \int_C \lambda = \int_D d\lambda = -\int_D dq \wedge dp = -\operatorname{area}(D) . $$ {#eq:lagr-area-inside}
Tập $D$ mở và khác rỗng, nên diện tích của nó khác $0$. Tích phân của một dạng khớp trên một đường cong đóng là $0$.
:::

Đường cong trong chứng minh chạy ngược chiều kim đồng hồ. Vậy với một đường cong chạy ngược chiều kim đồng hồ, diện tích là $\int_C -\lambda$. Một đường cong dìm có thể khớp. Nó cần có những phần chạy quanh một miền nào đó theo chiều ngược lại.

::: example ex:lagr-figure-eight (Một hình số tám)
Cho $z(t) = \cos t\,(1 + i\sin t)$ với $0 \le t \le 2\pi$. Vậy $q = \cos t$ và $p = \cos t\sin t$. Khi đó
$$ \lambda = p\,dq = -\cos t\sin^2 t\,dt = -d\bigl( \tfrac13\sin^3 t \bigr) , $$
và đường cong là khớp. Thùy bên phải của nó ứng với $-\frac\pi2 \le t \le \frac\pi2$. Thùy này chạy ngược chiều kim đồng hồ, và nó có diện tích $\int -\lambda = \frac23$. Thùy bên trái chạy theo chiều kim đồng hồ và có cùng diện tích. Đường cong đi qua $0$ hai lần, với $t = \pm\frac\pi2$, theo các hướng $\mp(1 \pm i)$.
:::

## Mặt cầu của Whitney

Hình số tám là thành viên đầu tiên của một họ.

::: proposition prop:lagr-whitney-sphere (Mặt cầu Whitney) {lean="none: Mathlib has no Lagrangian immersions"}
Với $n \ge 1$ cho $S^n = \{ (x, y) \in \mathbb{R}^n \times \mathbb{R} : |x|^2 + y^2 = 1 \}$ và
$$ w \colon S^n \to \mathbb{C}^n , \qquad w(x, y) = (1 + iy)\,x . $$ {#eq:lagr-whitney}
Đây là một phép dìm Lagrange khớp, gọi là **mặt cầu Whitney**. Nó đưa hai cực $(0, \pm1)$ đến $0$, và nó là đơn ánh trên phần còn lại của $S^n$. Các không gian tiếp xúc tại điểm kép là $(1 + i)\mathbb{R}^n$ và $(1 - i)\mathbb{R}^n$.
:::

::: proof
*Dạng.* Ở đây $q = x$ và $p = yx$. Trên mặt cầu $|x|^2 = 1 - y^2$. Vậy
$$ w^*\lambda = \sum_j yx_j\,dx_j = y\,d\bigl( \tfrac12|x|^2 \bigr) = y\,d\bigl( \tfrac12(1 - y^2) \bigr) = -y^2\,dy = -d\bigl( \tfrac13y^3 \bigr) . $$ {#eq:lagr-whitney-exact}
Do đó $w^*\lambda$ khớp, và $w^*\omega_0 = -d(w^*\lambda) = 0$.

*Phép dìm.* Cho $(\xi, \eta)$ tiếp xúc với $S^n$ tại $(x, y)$, nên $x \cdot \xi + y\eta = 0$. Ảnh của nó là $\xi + i(y\xi + \eta x)$. Nếu ảnh này bằng không, thì $\xi = 0$ và $\eta x = 0$. Nếu $x \ne 0$, thì $\eta = 0$. Nếu $x = 0$, thì $y = \pm1$, và phương trình của không gian tiếp xúc cho $\eta = 0$.

*Các điểm kép.* Cho $w(x, y) = w(x', y')$. Các phần thực cho $x = x'$, và các phần ảo cho $yx = y'x$. Nếu $x \ne 0$, thì $y = y'$. Nếu $x = 0$, cả hai điểm là các cực, và $w = 0$ ở đó. Các vectơ tiếp xúc tại các cực là $(\xi, 0)$, và ảnh của chúng là $(1 \pm i)\xi$.
:::

Với $n = 1$ ta đặt $x = \cos t$ và $y = \sin t$, và ta được hình số tám. @fig:lagr-whitney cho thấy nó, cùng với trường hợp $n = 2$. Với $n \ge 2$ mỗi $1$-dạng đóng trên $S^n$ là khớp, nên ở đó tính khớp không cần phép tính nào. Whitney dùng các phép dìm loại này, với một điểm kép, trong công trình của ông về các phép nhúng [@whitney1944].

::: figure fig:lagr-whitney {fig=g16-lagr-whitney width=0.95}
Mặt cầu Whitney. (a) Với $n = 1$ nó là một hình số tám trong mặt phẳng. Hai thùy có diện tích $\frac23$ mỗi thùy, và đường cong chạy quanh chúng theo hai chiều ngược nhau. (b) Với $n = 2$ mặt này nằm trong $\mathbb{R}^4$. Các đường cong là các mặt cắt của nó với $q_2 = 0$, $q_2 = 0.5$ và $q_2 = 0.8$ trong các tọa độ $(q_1, p_1)$. Tất cả chúng đi qua điểm giữa hai lần. Hai lần đi qua là cùng một điểm của mặt chỉ với $q_2 = 0$. Với $q_2 = c \ne 0$ chúng có $p_2 = \pm c\sqrt{1 - c^2}$.
:::

## Định lý Gromov và một câu hỏi mở

Ta có thể loại bỏ điểm kép không? Với $n = 1$ thì không, theo @prop:lagr-plane-exact. Định lý sau đây được phát biểu mà không chứng minh. *Gromov [@gromov1985] chứng minh rằng $\mathbb{R}^{2n}$ với $n \ge 1$ không chứa đa tạp con Lagrange khớp đóng nào.* Chứng minh dùng các đường cong chỉnh hình. Vậy một đa tạp con Lagrange đóng $L$ của $\mathbb{R}^{2n}$ luôn có $H^1(L) \ne 0$. Nói riêng, không mặt cầu $S^n$ nào với $n \ge 2$ là một đa tạp con như vậy. Với $n = 2$ ta đã thấy điều này trong @cor:lagr-euclidean, nhưng với $n = 3$ đặc trưng Euler không giúp được gì.

Trong một phân thớ đối tiếp xúc có các đa tạp con Lagrange khớp đóng, chẳng hạn lát cắt không, các đồ thị của các dạng khớp và các ảnh $\varphi_H(Q)$ của lát cắt không. *Giả thuyết về các đa tạp con Lagrange ở gần* nói rằng không có đa tạp con nào khác. Với một đa tạp đóng liên thông $Q$, mỗi đa tạp con Lagrange khớp, đóng, liên thông của $T^*Q$ phải là $\varphi(Q)$ với một $\varphi \in \operatorname{Ham}(T^*Q)$ nào đó. Với $Q = S^1$ đây là một phát biểu về các diện tích, và @exr:lagr-cylinder-circle xét các đồ thị. Ta phát biểu thêm hai kết quả. Hind chứng minh khẳng định này với $Q = S^2$ và mọi $L$ là mặt cầu [@hind2012]. Dimitroglou Rizell, Goodman và Ivrii chứng minh nó với $Q = T^2$ [@dimitroglourizellgoodmanivrii2016]. Vào mùa thu năm 2026 một bản thảo tuyên bố một phản ví dụ trong $T^*(S^9 \times S^{N-1})$ với một $N$ chẵn, lớn nào đó [@openai2026ca], một bản thảo khác tuyên bố một chứng minh cho chai Klein [@gaowuyuan2026], và ta không dùng chúng.

::: check chk:lagr-exact
1. Những đường cong $p = u(q)$ nào trong $T^*S^1$ với $q \in \mathbb{R}/\mathbb{Z}$ là khớp?
2. Xuyến $T(a_1, \dots, a_n)$ có khớp không? Tích phân của $\lambda$ trên đường tròn $j$ là bao nhiêu?
3. Mặt cầu Whitney được phóng theo một hệ số $c > 0$. Diện tích của các thùy là bao nhiêu với $n = 1$?
4. Vì sao định lý Gromov không mâu thuẫn với @prop:lagr-whitney-sphere?
:::
