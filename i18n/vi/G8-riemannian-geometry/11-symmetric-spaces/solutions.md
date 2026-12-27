---
title: "Lời giải"
source: content/G8-riemannian-geometry/11-symmetric-spaces/solutions.md
source_hash: "409af5d9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rsym-opening
1. Ta có $\langle s_p x, s_p y \rangle = 4\langle x, p \rangle \langle y, p \rangle - 2\langle x, p \rangle \langle p, y \rangle - 2\langle x, p \rangle \langle p, y \rangle + \langle x, y \rangle = \langle x, y \rangle$. Một điểm bất động có $x = \langle x, p \rangle p$, nên nó là $p$ hoặc $-p$.
2. Có: phép quay góc $180°$ quanh đường thẳng đi qua điểm đó và cắt trục theo một góc vuông.
3. Đó là $A \mapsto 16A^{-1}$. Nó là $S$, thực hiện sau phép đẳng cự $A \mapsto \frac{1}{4}A$ và trước $A \mapsto 4A$.
:::

::: answer chk:rsym-definition
1. Ở cuối chứng minh: đường trắc địa mới chạy đến $2t_0$, và chỉ với $t_0 > \frac{b}{2}$ thì số này mới lớn hơn $b$.
2. Không. Nó không đầy đủ, trái với @thm:rsym-homogeneous.
3. Đó là phép quay góc $t$ quanh trục của đường xích đạo. Nó là ánh xạ đồng nhất với $t \in 2\pi\mathbb{Z}$.
:::

::: answer chk:rsym-local
1. Không. Tenxơ $R$ đưa ba vectơ đến một vectơ, nên bốn dấu triệt tiêu nhau, và không có điều kiện nào.
2. Không gian $M$ không đơn liên, vì $\pi_1(L(5, 1)) \cong \mathbb{Z}/5$. Ánh xạ $L$ thì bảo toàn độ cong.
3. Không. Nó đối xứng địa phương, nhưng nhóm cơ bản của nó không phải là abel, trái với @exr:rsym-abelian.
:::

::: answer chk:rsym-pairs
1. Quy tắc thứ hai và quy tắc thứ ba có thể không đúng. Quy tắc thứ nhất đúng với mỗi nhóm con.
2. Nhóm $K$ được nhúng, nên từ $h_i \to e$ trong $G$ suy ra $h_i \to e$ trong $K$. Nó đóng, nên $G/K$ là một không gian Hausdorff. Tính compact chỉ được dùng cho tích trong trong @thm:rsym-pair.
3. Phần tử $(a, a)$ tác động bằng $x \mapsto axa^{-1}$, nên nó tác động lên $T_1U$ bằng $\mathrm{Ad}(a)$. Với $\mathrm{SU}(2)$, đó là các phép quay của $\mathbb{R}^3$.
:::

::: answer chk:rsym-curvature
1. Vectơ $R(X, Y)Z$ không đổi, và $K$ được chia cho $c$.
2. Chỉ khi $[\mathfrak{p}, \mathfrak{p}] = 0$, vì $[\mathfrak{p}, \mathfrak{p}] \subseteq \mathfrak{k}$ và $\mathfrak{k} \cap \mathfrak{p} = 0$. Theo cùng cách đó, một hệ bộ ba Lie là một đại số con khi và chỉ khi nó là abel.
3. Theo @eq:rcur-cpn, $R(u, v)v = u + 3\langle u, iv \rangle iv$ với $u, v$ trực chuẩn. Lấy $u = e_1$ và $v = \frac{1}{\sqrt{2}}(ie_1 + e_2)$. Khi đó $\langle u, iv \rangle \ne 0$, và $iv = \frac{1}{\sqrt{2}}(-e_1 + ie_2)$ không nằm trong mặt phẳng của $u$ và $v$.
:::

::: answer chk:rsym-duality
1. Không thuộc kiểu nào trong ba kiểu. Các nhân tử là $M_+ = S^2$ và $M_- = \mathbb{H}^2$, còn $M_0$ là một điểm.
2. Nó là không gian phẳng, vì $R^* = 0$ theo @prop:rsym-dual.
3. Ma trận $i \cdot 1$ nằm trong $\mathfrak{k}$ và giao hoán với mọi phần tử của $\mathfrak{p}$.
:::

::: answer chk:rsym-spd
1. Các khoảng cách là $\sqrt{2}\log 4 \approx 1.961$ và $\sqrt{3}\log 4 \approx 2.401$.
2. Với $V, W$ độc lập tuyến tính, điều kiện này đúng khi và chỉ khi $VW = WV$, vì $\operatorname{tr}([V, W]^2) = -|[V, W]|^2$.
3. Có, trong cả hai trường hợp. Các đường trắc địa là $4^t \cdot 1$ và $\operatorname{diag}(1, 4^t)$, và chúng chạy trên các đoạn thẳng đó.
:::

::: answer chk:rsym-rank
1. Cả hai có hạng $2$. Một đường trắc địa trong mỗi nhân tử cho một không gian con phẳng của $S^2 \times \mathbb{H}^2$.
2. Đó là các ma trận có hai phần tử trên đường chéo bằng nhau. Chúng giao hoán với những ma trận không phải là ma trận đường chéo.
3. Nhân tử $\mathbb{R}$. Nó cộng thêm $1$ vào hạng $n - 1$.
:::

::: answer chk:rsym-uses
1. Có. Cho $C \supseteq \mathrm{O}(n)$ là một nhóm compact. Nó có một điểm bất động $P$ trong đa tạp Hadamard $\mathcal{P}_n$. Như trong @cor:rsym-maximal-compact, $P = c \cdot 1$, nên $gg^{\mathsf{T}} = 1$ với $g \in C$.
2. Không. Với trọng số bằng nhau, $f$ đạt giá trị nhỏ nhất tại hai điểm, đó là hai trung điểm nằm giữa hai điểm đã cho.
3. Chúng giao hoán với nhau, nên khối tâm là $\operatorname{diag}(\sqrt[3]{8}, \sqrt[3]{27}) = \operatorname{diag}(2, 3)$.
:::

## Bài tập

::: solution exr:rsym-cylinder
Ánh xạ $s(e^{i\theta}, y) = (e^{i(2a - \theta)}, 2b - y)$ là một phép đẳng cự của tích, cố định điểm đã cho và có đạo hàm $-1$ tại đó. Một điểm bất động có $y = b$ và $e^{i\theta} = \pm e^{ia}$. Vậy có hai điểm như vậy.
:::

::: solution exr:rsym-diagonal
Ta có $A^{-1}B = \operatorname{diag}(2, 1, \frac{1}{4})$. Các lôgarit là $\log 2$, $0$ và $-2\log 2$, nên $d = \sqrt{5}\log 2 \approx 1.550$. Hai ma trận giao hoán với nhau, nên trung điểm là $A^{1/2}B^{1/2} = \operatorname{diag}(\sqrt{2}, 2, 2)$.
:::

::: solution exr:rsym-rank-products
Với $S^2 \times S^2$, ta có $\mathfrak{p} = \mathfrak{p}_1 \oplus \mathfrak{p}_2$, và hai phần này giao hoán với nhau. Một không gian con abel có các ảnh abel trong $\mathfrak{p}_1$ và $\mathfrak{p}_2$. Các ảnh này có số chiều không quá $1$, vì $S^2$ có $K = 1$. Vậy hạng là $2$, và một tích của hai đường tròn lớn là một không gian con phẳng tối đại. Xuyến $T^2$ phẳng, nên hạng của nó là $2$, và không gian con phẳng tối đại là chính nó.
:::

::: solution exr:rsym-h2-brackets
Ta có $[E_1, E_2] = 2U$, $[U, E_1] = -2E_2$ và $[U, E_2] = 2E_1$. Ở đây $\mathfrak{p} = \mathbb{R}E_1 + \mathbb{R}E_2$ và $\mathfrak{k} = \mathbb{R}U$. Vậy $[\mathfrak{p}, \mathfrak{p}] \subseteq \mathfrak{k}$, $[\mathfrak{k}, \mathfrak{p}] \subseteq \mathfrak{p}$ và $[\mathfrak{k}, \mathfrak{k}] = 0$.
:::

::: solution exr:rsym-product
Nếu $M$ và $N$ là các không gian đối xứng, thì $(x, y) \mapsto (s_p(x), s_q(y))$ là phép đối xứng tại $(p, q)$.

Ngược lại, cho $s$ là phép đối xứng của $M \times N$ tại $(p, q)$. Tích này đầy đủ theo @thm:rsym-homogeneous, nên $M$ đầy đủ. Mỗi $x \in M$ là $\exp_p v$ với một $v$ nào đó. Theo @eq:rsym-exp, $s(\exp_p v, q) = (\exp_p(-v), q)$. Vậy $s$ biến $M \times \{q\}$ vào chính nó. Vì $s \circ s = \mathrm{id}$, nó biến tập này lên chính nó. Thu hẹp này là một phép đẳng cự của $M$ có điểm bất động $p$ và có đạo hàm $-1$. Điều tương tự đúng với $N$.
:::

::: solution exr:rsym-transport
Cho $c$ gồm các đường trắc địa từ $p_{i-1}$ đến $p_i$ với $i = 1, \dots, m$. Theo @prop:rsym-transvection, phép vận chuyển song song dọc theo đường thứ $i$ là đạo hàm tại $p_{i-1}$ của một phép tịnh tiến trắc địa $\varphi_i$ với $\varphi_i(p_{i-1}) = p_i$. Vậy phép vận chuyển dọc theo $c$ là đạo hàm tại $p$ của $\varphi_m \circ \dots \circ \varphi_1$. Nếu $q = p$, phép đẳng cự này cố định $p$.

Trên $S^2$, cho tam giác có các đỉnh $e_1, e_2, e_3$. Ba phép tịnh tiến trắc địa là các phép quay góc $90°$ quanh $e_3$, $e_1$ và $e_2$. Phép thứ nhất đưa $e_2$ đến $-e_1$, phép thứ hai cố định $-e_1$, và phép thứ ba đưa nó đến $e_3$. Vậy tích của chúng cố định $e_1$ và đưa $e_2$ đến $e_3$. Nó là phép quay góc $90°$ quanh $p = e_1$.
:::

::: solution exr:rsym-invariance
Các ánh xạ $A \mapsto A^{-1}$ và $A \mapsto CAC^{\mathsf{T}}$ là các phép đẳng cự theo @thm:rsym-spd, nên chúng bảo toàn $d$. Cho $P$ là trung điểm của đường trắc địa từ $A$ đến $B$. Theo @eq:rsym-exp, phép đối xứng $X \mapsto PX^{-1}P$ của nó hoán đổi $A$ và $B$.
:::

::: solution exr:rsym-closed-geodesics
Viết $M = G/K$ như trong @prop:rsym-converse. Nhóm $G$ compact theo @prop:hori-isometry-compact. Cho $X \in \mathfrak{p}$ là một vectơ đơn vị, và gọi $T$ là bao đóng của $\{\exp(tX)\}$ trong $G$. Nó là một nhóm abel compact liên thông, và là một nhóm Lie theo chứng minh của @thm:lgp-closed-subgroup. Vì $\sigma(\exp tX) = \exp(-tX)$, ta có $\sigma(a) = a^{-1}$ với mọi $a \in T$. Vậy đại số Lie của $T$ nằm trong $\mathfrak{p}$. Nó là abel và chứa $X$, và hạng là $1$, nên nó là $\mathbb{R}X$. Vậy $T$ là một nhóm compact liên thông có số chiều $1$, tức là một đường tròn, và $\exp(tX) = e$ với một $t > 0$ nào đó. Do đó $\exp(tX)o$ là một đường trắc địa đóng.

Cho $Y$ là một vectơ đơn vị khác trong $\mathfrak{p}$. Các đường thẳng $\mathbb{R}X$ và $\mathbb{R}Y$ là abel tối đại. Theo @thm:rsym-maximal-flats, có một $k \in K$ với $\mathrm{Ad}(k)X = \pm Y$. Vậy $k$ đưa đường trắc địa này đến đường trắc địa kia, có thể với chiều ngược lại, và các chu kỳ bằng nhau. Với các đường trắc địa xuất phát từ các điểm khác, dùng việc $G$ tác động bắc cầu.
:::

::: solution exr:rsym-determinant
Đặt $S = A^{-1/2}BA^{-1/2}$, với các trị riêng $\lambda_i > 0$. Khi đó $\det\gamma(t) = \det A \, (\det S)^t = \det A \, (\frac{\det B}{\det A})^t$. Đây là công thức cần tìm.

Trên đoạn thẳng, $(1 - t)A + tB = A^{1/2}((1 - t) + tS)A^{1/2}$ có định thức $\det A\prod_i(1 - t + t\lambda_i)$. Hàm lôgarit là hàm lõm, nên $\log(1 - t + t\lambda_i) \ge t\log\lambda_i$. Tích theo $i$ cho khẳng định. Với $0 < t < 1$, hàm lôgarit chỉ cho đẳng thức khi mọi $\lambda_i = 1$. Vậy hai số bằng nhau khi và chỉ khi $A = B$ hoặc $t \in \{0, 1\}$.
:::

::: solution exr:rsym-abelian
*Mỗi lớp chứa một vòng kín trắc địa.* Cho $\tilde{p}$ nằm trên $p$ trong phủ phổ dụng, là một không gian đầy đủ theo @cor:hori-covering-complete. Một vòng kín $c$ tại $p$ nâng lên thành một đường đi từ $\tilde{p}$ đến một $\tilde{p}'$ nào đó nằm trên $p$. Một đường trắc địa ngắn nhất từ $\tilde{p}$ đến $\tilde{p}'$ có cùng các đầu mút, nên ảnh của nó là một vòng kín trắc địa trong lớp của $c$.

*Phép đối xứng đảo chiều nó.* Cho $\gamma \colon \mathbb{R} \to M$ là một đường trắc địa khác hằng với $\gamma(0) = \gamma(1) = p$. Với các phép tịnh tiến trắc địa của nó, ta có $\gamma(t + 1) = \tau_t\tau_1(p) = \tau_t(p) = \gamma(t)$. Vậy $s_p(\gamma(t)) = \gamma(-t) = \gamma(1 - t)$, chính là vòng kín đó chạy theo chiều ngược lại.

Vậy đồng cấu $(s_p)_*$ của $\pi_1(M, p)$ là $\alpha \mapsto \alpha^{-1}$. Do đó $\beta^{-1}\alpha^{-1} = (\alpha\beta)^{-1} = \alpha^{-1}\beta^{-1}$ với mọi $\alpha, \beta$, và nhóm này là abel.
:::

::: solution exr:rsym-cpn-dual
*Phần 1.* Vì $\operatorname{Re} v^*w = 0$, ta có $v^*w = i\tau$ với $\tau \in \mathbb{R}$. Nhân các ma trận, ta được
$$ \begin{gathered} [X_v, X_w] = \begin{pmatrix} -2i\tau & 0 \\ 0 & wv^* - vw^* \end{pmatrix} , \\ [[X_v, X_w], X_w] = X_u \ \text{ với } \ u = (wv^* - vw^*)w + 2i\tau w = 3i\tau w - v . \end{gathered} $$
Theo @eq:rsym-curvature, $K = \langle -u, v \rangle = 1 - 3\operatorname{Re}((i\tau w)^*v) = 1 + 3\tau^2$. Ở đây $\tau^2 = \langle iw, v \rangle^2$, nên đây là @eq:rcur-cpn. Mọi $\tau \in [-1, 1]$ đều xảy ra, và $1 \le K \le 4$.

*Phần 2.* Theo @prop:rsym-dual, không gian đối ngẫu có các độ cong từ $-4$ đến $-1$. Với $\tau = \pm 1$, mặt phẳng là đường thẳng phức của $v$. Với $\tau = 0$, nó là một mặt phẳng với $v^*w = 0$. Trong cả hai trường hợp, $u$ nằm trong mặt phẳng, và móc với $X_v$ cũng vậy. Vậy các mặt phẳng này là các hệ bộ ba Lie. Chúng tiếp xúc với các mặt hoàn toàn trắc địa có $K = -4$ và có $K = -1$ (@prop:rsym-triple).
:::

::: solution exr:rsym-conjugate
Theo @eq:rsym-curvature, $R(Y, X)X = -[[Y, X], X] = -(\operatorname{ad} X)^2 Y$. Vế trái, xem như một ánh xạ theo $Y$, là đối xứng do các tính đối xứng của $R$. Viết một trường Jacobi dọc theo $\gamma$ dưới dạng $J(t) = d(\exp tX)j(t)$ với $j(t) \in \mathfrak{p}$. Các ánh xạ $d(\exp tX)$ là phép vận chuyển song song và bảo toàn $R$. Vậy $j'' = (\operatorname{ad} X)^2 j$.

Trong một cơ sở riêng $e_1, \dots, e_N$ của $\mathfrak{p}$, các nghiệm với $j(0) = 0$ là tổng của các hàm thuộc ba loại: $\sin(\lambda t)e_j$ ứng với trị riêng $-\lambda^2$, $te_j$ ứng với $0$, và $\sinh(\mu t)e_j$ ứng với $\mu^2 > 0$. Chỉ loại thứ nhất có không điểm với $t > 0$, tại $t = \frac{\pi m}{\lambda}$. Bội của $\gamma(t)$ là số các $e_j$ có trị riêng $-\lambda^2 < 0$ và $\lambda t \in \pi\mathbb{Z}$.

Với $S^n$, trị riêng $-1$ có bội $n - 1$, và các điểm liên hợp ở $\pi m$. Với $\mathbb{C}P^n$ và $X = X_w$, lời giải trước cho trị riêng $-4$ trên $iw$ và $-1$ trên $2n - 2$ phương với $v^*w = 0$. Vậy bội là $1$ tại $\frac{\pi}{2}, \frac{3\pi}{2}, \dots$ và là $2n - 1$ tại $\pi, 2\pi, \dots$. Với kiểu không compact, độ cong $\le 0$, nên không có trị riêng âm và không có điểm liên hợp.
:::

::: solution exr:rsym-polar
Đặt $A = gg^{\mathsf{T}}$. Đường trắc địa từ $1$ đến $A$ là $A^t$. Cho $p = A^{1/2}$ là trung điểm của nó và đặt $k = p^{-1}g$. Khi đó $kk^{\mathsf{T}} = p^{-1}Ap^{-1} = 1$, nên $k \in \mathrm{O}(n)$ và $g = pk$. Nếu cũng có $g = p'k'$, thì $p'^2 = gg^{\mathsf{T}} = A$. Vậy $p'$ là trung điểm của đường trắc địa duy nhất từ $1$ đến $A$, và $p' = p$, $k' = k$.

Ánh xạ $(p, k) \mapsto pk$ trơn, và nó là một song ánh. Theo @thm:rsym-spd, $\exp_1$ là một vi phôi, nên $A^{1/2} = \exp_1(\frac{1}{2}\exp_1^{-1}(A))$ phụ thuộc trơn vào $A$. Vậy $p$ và $k = p^{-1}g$ phụ thuộc trơn vào $g$.
:::

::: solution exr:rsym-sl3
Lấy một cơ sở riêng trực chuẩn của $V$ với các trị riêng $\mu_1, \mu_2, \mu_3$. Các phần tử của $[V, W]$ là $(\mu_a - \mu_b)W_{ab}$. Vậy ta có
$$ K(V, W) = -\tfrac{1}{4}|[V, W]|^2 = -\tfrac{1}{4}\sum_{a \ne b}(\mu_a - \mu_b)^2 W_{ab}^2 . $$
Ở đây $(\mu_a - \mu_b)^2 \le 2(\mu_a^2 + \mu_b^2) \le 2$ và $\sum W_{ab}^2 \le 1$, nên $K \ge -\frac{1}{2}$. Mặt phẳng của @ex:rsym-spd2, đặt vào hai tọa độ đầu, có $K = -\frac{1}{2}$.

Đẳng thức $K = 0$ đúng khi và chỉ khi $V$ và $W$ giao hoán với nhau, tức là khi chúng là ma trận đường chéo trong cùng một cơ sở trực chuẩn. Đó là các mặt phẳng tiếp xúc của các không gian con phẳng tối đại qua $1$.

Một không gian con phẳng tối đại chứa $e^{tV}$ ứng với một không gian con abel tối đại có $V \in \mathfrak{a}$, nên nó ứng với ba đường thẳng riêng của $V$ trực giao với nhau. Nếu các $\mu_a$ khác nhau, có một không gian con phẳng như vậy. Nếu hai trong số chúng bằng nhau, mỗi cặp đường thẳng trực giao trong mặt phẳng của chúng cho một không gian con phẳng, và có vô hạn không gian như vậy.
:::

::: solution exr:rsym-tori
Mêtric cho một tích trong trên $\mathfrak{u}$ được $\mathrm{Ad}(U)$ bảo toàn. Vậy mỗi $\operatorname{ad} A$ phản đối xứng, và $\langle [Z, Y], H \rangle = \langle Z, [Y, H] \rangle$.

*Phần 1.* Các ánh xạ $(\operatorname{ad} A)^2$ với $A \in \mathfrak{t}$ đối xứng và giao hoán với nhau. Vậy $\mathfrak{u}$ có một cơ sở $e_j$ với $(\operatorname{ad} A)^2 e_j = q_j(A)e_j$, và $q_j(A)|e_j|^2 = -|[A, e_j]|^2$. Nếu $q_j = 0$, thì $e_j$ giao hoán với $\mathfrak{t}$, nên $e_j \in \mathfrak{t}$ do tính tối đại. Các tập không điểm của các dạng toàn phương $q_j$ còn lại không phủ hết $\mathfrak{t}$. Chọn $H$ nằm ngoài các tập không điểm này. Nếu $[H, X] = 0$ với $X = \sum x_j e_j$, thì $q_j(H)x_j = 0$ với mọi $j$. Vậy $X \in \mathfrak{t}$.

*Phần 2.* Cho hàm $\varphi(u) = \langle \mathrm{Ad}(u)X, H \rangle$ đạt giá trị lớn nhất trên nhóm compact $U$ tại $u$, và đặt $Y = \mathrm{Ad}(u)X$. Với mỗi $Z \in \mathfrak{u}$, đạo hàm của $\varphi(\exp(tZ)u)$ tại $t = 0$ là $0 = \langle [Z, Y], H \rangle = \langle Z, [Y, H] \rangle$. Vậy $[Y, H] = 0$ và $Y \in \mathfrak{t}$.

*Phần 3.* Cho $T$ và $T'$ là các xuyến tối đại với các đại số Lie $\mathfrak{t}$ và $\mathfrak{t}'$. Các đại số này là abel tối đại: với một $\mathfrak{s} \supseteq \mathfrak{t}$ abel, bao đóng của $\exp\mathfrak{s}$ là một xuyến chứa $T$, như trong Mục 11.8. Cho $H' \in \mathfrak{t}'$ như trong phần 1. Theo phần 2, có một $u$ với $\mathrm{Ad}(u)H' \in \mathfrak{t}$. Mọi phần tử của $\mathfrak{t}$ giao hoán với $\mathrm{Ad}(u)H'$, nên $\mathfrak{t} \subseteq \mathrm{Ad}(u)\mathfrak{t}'$. Cả hai đều tối đại, nên chúng bằng nhau, và $T = uT'u^{-1}$.

Cho $g \in U$. Theo @cor:hori-group-exp, $g = \exp X$ với một $X \in \mathfrak{u}$ nào đó. Với $u$ từ phần 2, $ugu^{-1} = \exp(\mathrm{Ad}(u)X) \in T$. Vậy $g$ nằm trong xuyến tối đại $u^{-1}Tu$.
:::

::: solution exr:rsym-negative
Đa tạp $M$ đầy đủ, nên $\tilde{M}$ đầy đủ, đơn liên và đối xứng địa phương. Theo @thm:rsym-global, nó là một không gian đối xứng. Vì $K < 0$ và $\dim \ge 2$, ta có $\operatorname{Ric} < 0$. Vậy nó có kiểu không compact. Nếu nó có một không gian con phẳng có số chiều $2$, thì các mặt phẳng tiếp xúc của không gian con đó sẽ có $K = 0$ theo @lem:rsym-flats và @eq:rsym-curvature. Vậy hạng là $1$.

Cho $X, Y$ là các vectơ đơn vị trong $\mathfrak{p}$. Các đường thẳng $\mathbb{R}X$ và $\mathbb{R}Y$ là abel tối đại, nên theo @thm:rsym-maximal-flats, có một $k \in K$ với $\mathrm{Ad}(k)X = \pm Y$. Nếu dấu là $-1$, hãy thực hiện phép đối xứng $s_o$ sau $k$. Vậy các phép đẳng cự cố định $o$ tác động bắc cầu trên các vectơ đơn vị tại $o$. Không gian này thuần nhất, nên các phép đẳng cự tác động bắc cầu trên mọi vectơ tiếp xúc đơn vị.

Ta phát biểu danh sách mà không chứng minh. Sai khác một thừa số tỉ lệ, $\tilde{M}$ là $\mathbb{H}^n$, hoặc là đối ngẫu của một trong ba loại không gian. Đó là không gian xạ ảnh phức $\mathbb{C}P^n$ hoặc không gian xạ ảnh quaternion, với $n \ge 2$, hoặc mặt phẳng Cayley, có số chiều $16$ [@helgason2001].
:::

::: solution exr:rsym-newton
Tại $X$, đặt $L_i = \log(X^{-1/2}A_iX^{-1/2}) = U_i\operatorname{diag}(\mu)U_i^{\mathsf{T}}$. Gradient đổi dấu là $S = \sum w_iL_i$. Dọc theo đường trắc địa đến $A_i$, độ cong theo phương của phần tử $(a, b)$, nhân với bình phương của độ dài, là $-\kappa^2$, theo @exr:rsym-sl3. Vậy các trường Jacobi là các bội của $\sinh$, và điều này cho thừa số $\kappa\coth\kappa$. Một bước Newton giải hệ phương trình tuyến tính $\sum w_iU_i(m_i \circ (U_i^{\mathsf{T}}DU_i))U_i^{\mathsf{T}} = S$ với ẩn là một ma trận đối xứng $D$. Ở đây $m_i$ là ma trận các thừa số, và $\circ$ là tích theo từng phần tử. Sau đó, bước này thay $X$ bằng $X^{1/2}e^DX^{1/2}$.

Hàm `Newton` trong `examples/G8/symmetric` làm việc này. Với mười ma trận ngẫu nhiên và điểm xuất phát $A_1$, độ dài của gradient như sau.

| Bước | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| Newton | $3.43$ | $0.399$ | $1.5 \cdot 10^{-3}$ | $2.8 \cdot 10^{-8}$ | $< 10^{-14}$ |
| @alg:rsym-mean | $3.43$ | $0.951$ | $0.549$ | $0.332$ | $0.210$ |

Vậy phương pháp Newton cần $4$ bước cho sai số $10^{-12}$, còn @alg:rsym-mean cần $68$ bước. Khối tâm của các ma trận $CA_iC^{\mathsf{T}}$ và ma trận $CXC^{\mathsf{T}}$ khớp nhau đến $10^{-9}$, đúng như phần 3 của @prop:rsym-mean nói.
:::

::: solution exr:rsym-lean
Hai dấu triệt tiêu nhau, theo `neg_lie` và `lie_neg`.

```lean
example {L : Type*} [LieRing L] [LieAlgebra ℝ L] (θ : L →ₗ⁅ℝ⁆ L) {X Y : L}
    (hX : θ X = -X) (hY : θ Y = -Y) : θ ⁅X, Y⁆ = ⁅X, Y⁆ := by
  rw [LieHom.map_lie, hX, hY, neg_lie, lie_neg, neg_neg]
```
:::
