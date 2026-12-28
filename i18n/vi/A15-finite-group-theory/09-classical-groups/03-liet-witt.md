---
title: "Định lý mở rộng Witt"
source: content/A15-finite-group-theory/09-classical-groups/03-liet-witt.md
source_hash: "70b8d2dc"
translator: agent
reviewed_by: ""
---

Nhóm $\mathrm{GL}_n(q)$ có thể đưa mỗi cơ sở tới mỗi cơ sở khác. Một nhóm bảo toàn một dạng không thể làm như vậy, vì nó giữ nguyên các số $B(v, w)$. Định lý sau đây nói rằng không có trở ngại nào khác. Nó bắt nguồn từ Witt, người đã làm việc với các dạng toàn phương trên các trường có đặc số khác 2 [@witt1937]. Ta chứng minh **định lý mở rộng Witt** cho cả ba loại dạng.

::: theorem thm:liet-witt (Định lý mở rộng Witt) {lean="none: Mathlib không có định lý này cho các dạng này"}
Cho $V$ là một không gian với một dạng không suy biến như trong @def:liet-forms. Cho $U$ là một không gian con, và cho $g \colon U \to V$ là một phép đẳng cự. Trong trường hợp 3 với $q$ chẵn và $\dim V$ lẻ, giả sử thêm rằng $g(U \cap V^\perp) = g(U) \cap V^\perp$. Khi đó $g$ mở rộng được thành một phép đẳng cự $V \to V$.
:::

Điều kiện bổ sung là cần thiết. Một phép đẳng cự của $V$ biến $V^\perp$ thành chính nó. Trong không gian $\mathbb{F}_2^3$ với $Q = xy + z^2$, đặt $r = (0, 0, 1)$ và $u = (1, 1, 0)$. Khi đó $Q(r) = Q(u) = 1$, và $r \mapsto u$ là một phép đẳng cự giữa hai đường thẳng. Nó không có mở rộng nào, vì $r \in V^\perp$ và $u \notin V^\perp$.

::: proof
*Kế hoạch chứng minh.* Ta mở rộng $g$ mỗi lần thêm một chiều. Sau một phép hiệu chỉnh, $g$ là ánh xạ đồng nhất trên một siêu phẳng $U_0$ của $U$, và nó chuyển thêm một vectơ $u$ thành $u + p$. Nếu $B(p, u) \ne 0$, thì một phép đẳng cự đơn giản của $V$ làm được đúng việc ấy. Nếu không, thì $p$ đẳng hướng, và trước hết ta mở rộng $g$ ra siêu phẳng $\{p\}^\perp$ rồi sau đó ra $V$, xem @fig:liet-witt. Trường hợp $V^\perp \ne 0$ được xét ở cuối.

Trước hết giả sử $V^\perp = 0$. Ta dùng quy nạp theo $\dim U$. Với $U = 0$, ánh xạ đồng nhất là một mở rộng.

*Bước 1: rút gọn.* Cho $U_0$ là một không gian con của $U$ với $\dim U_0 = \dim U - 1$. Theo giả thiết quy nạp, có một phép đẳng cự $h$ của $V$ trùng với $g$ trên $U_0$. Nếu $h^{-1}g$ có một mở rộng $k$, thì $hk$ mở rộng $g$. Vậy ta có thể thay $g$ bằng $h^{-1}g$ và giả sử rằng $g(v) = v$ với $v \in U_0$. Cho $u \in U$ với $u \notin U_0$, và đặt $p = g(u) - u$. Nếu $p = 0$, thì ánh xạ đồng nhất là một mở rộng. Cho $p \ne 0$. Với $v \in U_0$, ta có $B(v, p) = B(gv, gu) - B(v, u) = 0$. Vậy $U_0 \subset \{p\}^\perp$. Vì $g$ bảo toàn dạng tại $u$,
$$
B(u, p) + B(p, u) + B(p, p) = 0, \qquad \text{và trong trường hợp 3 } \ B(p, u) + Q(p) = 0 .
$$ {#eq:liet-witt-p}

*Bước 2: trường hợp $\beta = B(p, u) \ne 0$.* Đặt $T(v) = v + \lambda_vp$ với $\lambda_v = \beta^{-1}B(p, v)$. Khi đó $T(v) = v$ trên $U_0$, và $T(u) = u + p = g(u)$. Ta kiểm tra rằng $T$ bảo toàn dạng. Trong trường hợp 3, $Q(Tv) = Q(v) + \lambda_v\cdot\beta\lambda_v + \lambda_v^2Q(p)$, và nó bằng $Q(v)$ theo @eq:liet-witt-p. Trong các trường hợp 1 và 2, $B(Tv, Tw) - B(v, w) = \lambda_wB(v, p) + \bar\lambda_vB(p, w) + \bar\lambda_v\lambda_wB(p, p)$, trong đó dấu gạch ngang là ánh xạ đồng nhất trong trường hợp 1. Trong trường hợp 1, $B(v, p) = -\beta\lambda_v$, $B(p, w) = \beta\lambda_w$ và $B(p, p) = 0$, nên tổng bằng 0. Trong trường hợp 2, $B(v, p) = \bar\beta\bar\lambda_v$ và $B(p, w) = \beta\lambda_w$, và $B(p, p) = -\beta - \bar\beta$ theo @eq:liet-witt-p. Tổng là $\bar\lambda_v\lambda_w(\bar\beta + \beta - \beta - \bar\beta) = 0$. Một ánh xạ tuyến tính $V \to V$ bảo toàn $B$ là đơn ánh, vì $V^\perp = 0$. Vậy $T$ là một phép đẳng cự, và nó mở rộng $g$.

*Bước 3: trường hợp $B(p, u) = 0$, mở rộng ra một siêu phẳng.* Theo @eq:liet-witt-p, vectơ $p$ đẳng hướng. Trong trường hợp 1, điều này không cần chứng minh. Đặt $H = \{p\}^\perp$. Nó có số chiều $\dim V - 1$, và nó chứa $p$, $U_0$, $u$ và $g(u) = u + p$. Vậy $U$ và $g(U)$ là các không gian con của $H$. Ta muốn có một không gian con $W$ với $H = U \oplus W = g(U) \oplus W$. Nếu $g(U) = U$, thì phần bù bất kỳ của $U$ trong $H$ đều dùng được. Nếu $g(U) \ne U$, thì $p \notin U$ và $p \notin g(U)$, và $U \oplus \langle p \rangle = U + g(U) = g(U) \oplus \langle p \rangle$. Cho $C$ là một phần bù của $U + g(U)$ trong $H$. Khi đó $W = \langle p \rangle \oplus C$ có tính chất cần tìm. Bây giờ mở rộng $g$ ra $H$ bằng $g(w) = w$ với $w \in W$. Ánh xạ $H \to H$ này là song ánh. Nó là một phép đẳng cự, vì với $w \in W$ và $v = v_0 + au$ trong đó $v_0 \in U_0$, ta có $B(gv, gw) - B(v, w) = B(ap, w) = 0$.

*Bước 4: mở rộng ra $V$.* Vì $\{p\}^\perp = H$, các vectơ của $H$ trực giao với $H$ là các bội của $p$. Phép đẳng cự $g \colon H \to H$ giữ nguyên đường thẳng này, nên $g(p) = \mu p$ với $\mu \ne 0$. Theo @lem:liet-hyperbolic, có một vectơ đẳng hướng $z$ với $B(p, z) = 1$. Khi đó $z \notin H$ và $V = H \oplus \langle z \rangle$. Ta tìm một vectơ đẳng hướng $z'$ với
$$
B(gh, z') = B(h, z) \quad \text{với mọi } h \in H .
$$ {#eq:liet-witt-z}
Vì $V^\perp = 0$ và $g$ là một song ánh của $H$, có một vectơ $z''$ thỏa mãn @eq:liet-witt-z. Mỗi vectơ $z'' + ap$ cũng thỏa mãn nó, vì $gh \in H$. Lấy $h = p$, ta thấy $B(p, z'') \ne 0$. Trong trường hợp 1, đặt $z' = z''$. Trong trường hợp 3, $Q(z'' + ap) = Q(z'') + aB(p, z'')$ bằng 0 với một giá trị của $a$. Trong trường hợp 2, giá trị của $B$ tại $z'' + ap$ là $B(z'', z'') + c + \bar c$ với $c = \bar aB(p, z'')$, và nó bằng 0 với một $c$ thích hợp, vì $c + \bar c$ nhận mọi giá trị trong $\mathbb{F}_q$. Vậy $z'$ tồn tại. Mở rộng $g$ ra $V$ bằng $g(z) = z'$. Ánh xạ tuyến tính này bảo toàn dạng trên $H$ và tại $z$, và nó bảo toàn $B(h, z)$ với $h \in H$. Vậy nó bảo toàn dạng trên $V$, và nó là một phép đẳng cự.

*Bước 5: trường hợp $V^\perp \ne 0$.* Theo @lem:liet-hyperbolic, đây là trường hợp 3 với $q$ chẵn và $\dim V$ lẻ, và $V^\perp = \langle r \rangle$ với $Q(r) \ne 0$. Nếu $r \notin U$, thì $r \notin g(U)$ theo giả thiết. Ta mở rộng $g$ ra $U \oplus \langle r \rangle$ bằng $g(r) = r$. Dạng được bảo toàn, vì $Q(v + ar) = Q(v) + a^2Q(r)$ với mọi $v$. Vậy cho $r \in U$. Khi đó $g(r) = ar$, và $Q(g(r)) = Q(r)$ cho $a^2 = 1$ và $a = 1$.

Trên $V/\langle r \rangle$, dạng $B$ cho một dạng thay phiên không suy biến, và $g$ cho một phép đẳng cự $U/\langle r \rangle \to V/\langle r \rangle$. Theo phần đầu, nó mở rộng được thành một phép đẳng cự $\tilde g$ của $V/\langle r \rangle$ trong trường hợp 1. Cho $v \in V$. Trong lớp kề $\tilde g(v + \langle r \rangle)$ có đúng một vectơ $v'$ với $Q(v') = Q(v)$, vì $Q(w + ar) = Q(w) + a^2Q(r)$ và phép bình phương là một song ánh của $\mathbb{F}_q$. Đặt $g(v) = v'$. Ánh xạ này trùng với $g$ cũ trên $U$. Với $v, w \in V$, ta có $B(v', w') = B(v, w)$, nên $Q(v' + w') = Q(v + w)$. Vậy $v' + w'$ là vectơ $(v + w)'$. Tương tự, $av' = (av)'$. Do đó $g$ là tuyến tính và bảo toàn $Q$. Nếu $v' = 0$, thì $v \in \langle r \rangle$ và $Q(v) = 0$, nên $v = 0$. Vậy $g$ là một phép đẳng cự.
:::

::: figure fig:liet-witt {fig=a15-liet-witt width=0.8}
Trường hợp thứ hai của chứng minh. Mặt phẳng màu xám là $H = \{p\}^\perp$. Phép đẳng cự chuyển $u$ thành $g(u) = u + p$, và trước hết nó được mở rộng ra $H$. Sau đó một vectơ $z$ nằm ngoài $H$ được chuyển thành một vectơ $z'$ có cùng các giá trị với $g(H)$ như $z$ có với $H$.
:::

::: example ex:liet-witt-steps (Mở rộng theo từng bước)
Cho $V = \mathbb{F}_3^3$ với $Q = x^2 + y^2 + z^2$. Ở đây $B(v, w) = 2(v_1w_1 + v_2w_2 + v_3w_3)$. Vectơ $u = (1, 1, 1)$ đẳng hướng.

*Phép đẳng cự thứ nhất:* $g(u) = (1, -1, 1)$. Khi đó $p = (0, 1, 0)$ và $\beta = B(p, u) = 2 \ne 0$. Theo Bước 2, $T(v) = v + v_2p$ mở rộng $g$. Đó là ánh xạ $(v_1, v_2, v_3) \mapsto (v_1, -v_2, v_3)$.

*Phép đẳng cự thứ hai:* $g(u) = -u$. Bây giờ $p = -2u = u$ và $B(p, u) = 0$. Trong $H = \{u\}^\perp$, ta có thể lấy $W = \langle w \rangle$ với $w = (1, -1, 0)$, nên $g(w) = w$. Vectơ $z = (-1, -1, 1)$ đẳng hướng, với $B(u, z) = 1$ và $B(w, z) = 0$. Cho Bước 4, ta cần $B(-u, z') = 1$ và $B(w, z') = 0$, và $z' = -z$ thỏa mãn cả hai. Phép mở rộng là $-1$ trên $\langle u, z \rangle$ và là 1 trên $\langle w \rangle$.
:::

Một ánh xạ tuyến tính song ánh giữa hai không gian con hoàn toàn đẳng hướng luôn là một phép đẳng cự.

::: corollary cor:liet-witt (Nhóm đẳng cự di chuyển được những gì) {lean="none: suy ra từ định lý mà Mathlib không có"}
Cho $V$ là một không gian với một dạng không suy biến, và cho $G$ là nhóm mọi phép đẳng cự của $V$.

1. $G$ bắc cầu trên các không gian con hoàn toàn đẳng hướng của mỗi số chiều $k$. Nhóm con ổn định của một không gian con $T$ như thế cảm sinh trên $T$ toàn bộ nhóm $\mathrm{GL}(T)$.
2. $G$ bắc cầu trên các vectơ đẳng hướng và trên các cặp hyperbolic.
3. Mỗi không gian con hoàn toàn đẳng hướng nằm trong một không gian con hoàn toàn đẳng hướng có số chiều bằng chỉ số Witt.
4. Cho $U_1, U_2$ là hai không gian con của $V$ đẳng cự với nhau, sao cho trên chúng $B$ có căn bằng 0. Khi đó $U_1^\perp$ và $U_2^\perp$ đẳng cự với nhau.
:::

::: proof
Nếu $T$ hoàn toàn đẳng hướng, thì $T \cap V^\perp = 0$, vì $V^\perp$ không đẳng hướng. Nếu $B$ có căn bằng 0 trên $U$, thì cũng có $U \cap V^\perp = 0$. Vậy điều kiện bổ sung trong định lý được thỏa mãn trong mọi trường hợp dưới đây.

Phần 1 là định lý cho một ánh xạ tuyến tính song ánh $T \to T'$ và cho các phần tử của $\mathrm{GL}(T)$. Trong phần 2, các ánh xạ là $v \mapsto v'$ và $e \mapsto e', f \mapsto f'$. Với phần 3, cho $T'$ là một không gian con hoàn toàn đẳng hướng có số chiều lớn nhất, và cho $T_1 \le T'$ với $\dim T_1 = \dim T$. Nếu $g(T_1) = T$, thì $T \le g(T')$. Với phần 4, mở rộng một phép đẳng cự $U_1 \to U_2$ thành $g \in G$. Khi đó $g(U_1^\perp) = U_2^\perp$.
:::

Phần 4 nói rằng ta có thể giản ước các hạng tử đẳng cự với nhau. T5 có định lý này cho các dạng toàn phương trên một trường tổng quát.

Các nhóm tác động lên các điểm đẳng hướng. Một *điểm* của $V$ là một không gian con có số chiều 1, như trong Chương 8, và nó đẳng hướng nếu các vectơ của nó đẳng hướng.

::: definition def:liet-polar-space (Không gian cực) {lean="none: không có trong Mathlib"}
Cho $V$ là một không gian với một dạng không suy biến. **Không gian cực** của $V$ là tập các điểm đẳng hướng cùng với các không gian con hoàn toàn đẳng hướng. Hai điểm đẳng hướng $x, y$ là *thẳng hàng (collinear)* nếu $B(x, y) = 0$.
:::

Vậy hai điểm thẳng hàng khác nhau sinh ra một mặt phẳng hoàn toàn đẳng hướng, và ta gọi nó là một *đường thẳng* của không gian cực. Nó có $q + 1$ điểm, hoặc $q^2 + 1$ điểm trong trường hợp Hermite. Bức tranh của Mục 9.1 là một ví dụ, và quy tắc mà ta đã tìm thấy ở đó đúng trong trường hợp tổng quát. Cho $x$ là một điểm đẳng hướng và $L$ là một đường thẳng. Các điểm $y$ trên $L$ với $B(x, y) = 0$ tạo thành hạt nhân của một dạng tuyến tính trên $L$. Vậy $x$ thẳng hàng với đúng một điểm của $L$ hoặc với mọi điểm của $L$.

::: check chk:liet-witt
1. Cho $V = \mathbb{F}_5^2$ với $Q = xy$. Những phép đẳng cự $V \to V$ nào mở rộng ánh xạ $(1, 0) \mapsto (2, 0)$?
2. Cho $V = \mathbb{F}_2^4$ với dạng của Mục 9.1. Có bao nhiêu phép đẳng cự của $V$ mở rộng ánh xạ đồng nhất của mặt phẳng $\{0, 1000, 0010, 1010\}$?
3. Chứng minh dùng việc $B(p, z'')$ khác 0 ở đâu?
:::
