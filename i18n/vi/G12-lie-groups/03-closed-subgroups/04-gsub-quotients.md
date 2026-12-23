---
title: "Các không gian lớp kề"
source: content/G12-lie-groups/03-closed-subgroups/04-gsub-quotients.md
source_hash: "9081ac02"
translator: agent
reviewed_by: ""
---

Cho $H$ là một nhóm con của một nhóm Lie $G$, và cho $\pi \colon G \to G/H$, $\pi(g) = gH$, là ánh xạ đến tập các [[coset|lớp kề]]. Ta cho $G/H$ tôpô thương: một tập $V \subseteq G/H$ mở đúng khi $\pi^{-1}(V)$ mở. Khi đó $\pi$ là một ánh xạ mở. Thật vậy, nếu $U \subseteq G$ mở thì $\pi^{-1}(\pi(U)) = UH$ là hợp của các tập mở $Uh$.

::: example ex:gsub-rq (Một thương không phải là không gian Hausdorff)
Cho $G = \mathbb{R}$ và $H = \mathbb{Q}$. Một tập mở khác rỗng $V$ của $\mathbb{R}/\mathbb{Q}$ có nghịch ảnh chứa một khoảng. Nghịch ảnh này là hợp của các lớp kề $x + \mathbb{Q}$, và mỗi lớp kề gặp khoảng đó. Vậy $V$ là toàn bộ không gian. Hai điểm khác nhau không có các lân cận rời nhau, và $\mathbb{R}/\mathbb{Q}$ không phải là một không gian Hausdorff. Nó có nhiều điểm như $\mathbb{R}$.
:::

## Định lý

::: theorem thm:gsub-quotient (Đa tạp thương) {lean="none: Mathlib không có cấu trúc trơn trên thương G/H"}
Cho $H$ là một nhóm con đóng của một nhóm Lie $G$.

1. $G/H$ là một không gian Hausdorff, và nó có đúng một cấu trúc trơn mà với nó $\pi \colon G \to G/H$ là một [[submersion|phép ngập]]. Số chiều của nó là $\dim G - \dim H$.
2. Tác động $G \times G/H \to G/H$, $(g, xH) \mapsto gxH$, trơn và bắc cầu.
3. $d\pi_e$ là toàn ánh với hạt nhân $\mathfrak{h}$. Vậy $T_{eH}(G/H) = \mathfrak{g}/\mathfrak{h}$.
:::

::: proof
*Tôpô.* Ảnh của các tập trong một cơ sở đếm được của $G$ tạo thành một cơ sở đếm được của $G/H$, vì $\pi$ mở. Cho $xH \ne yH$. Tập $\{ (a, b) \in G \times G : a^{-1}b \in H \}$ đóng vì $H$ đóng, và $(x, y)$ không nằm trong nó. Vậy có các tập mở $A \ni x$ và $B \ni y$ sao cho $a^{-1}b \notin H$ với $a \in A$, $b \in B$. Khi đó $\pi(A)$ và $\pi(B)$ mở và rời nhau.

*Một lát cắt.* Lấy $\mathfrak{m}$, $\Phi$ và $W$ từ chứng minh của @thm:gsub-closed-subgroup. Vậy $\Phi(Y, X) = \exp Y\exp X$ là một vi phôi từ $U_{\mathfrak{m}} \times U_{\mathfrak{h}}$ lên $W$, và $H \cap W = \exp U_{\mathfrak{h}}$. Cho $V \subseteq U_{\mathfrak{m}}$ là một quả cầu quanh $0$ nhỏ đến mức $\exp(-Y')\exp Y \in W$ với $Y, Y' \in V$. Ta khẳng định rằng
$$ \Psi \colon V \times H \to G , \qquad \Psi(Y, h) = (\exp Y)h $$ {#eq:gsub-tube}
là một vi phôi lên một tập mở của $G$.

Nó là đơn ánh. Cho $(\exp Y)h = (\exp Y')h'$. Khi đó $\exp(-Y')\exp Y = h'h^{-1}$ nằm trong $H \cap W$, nên nó là $\exp X$ với $X \in U_{\mathfrak{h}}$. Do đó $\Phi(Y, 0) = \exp Y = \exp Y'\exp X = \Phi(Y', X)$. Vì $\Phi$ là đơn ánh, $Y = Y'$ và $X = 0$, và khi đó $h = h'$. Vi phân của $\Psi$ khả nghịch tại các điểm $(Y, e)$, vì ở đó $\Psi$ là $\Phi$ trong các tọa độ $h = \exp X$. Vì $\Psi(Y, hh') = \Psi(Y, h)h'$, nó khả nghịch tại mọi điểm. Một ánh xạ đơn ánh với các vi phân khả nghịch là một vi phôi lên một tập mở.

*Các bản đồ.* Với $g \in G$, cho $\varphi_g \colon V \to G/H$, $\varphi_g(Y) = g(\exp Y)H$. Nó liên tục. Nó là đơn ánh, vì $\Psi$ là đơn ánh. Nếu $V' \subseteq V$ mở thì $\varphi_g(V') = \pi(g\Psi(V' \times H))$ mở. Vậy $\varphi_g$ là một phép đồng phôi lên một tập mở $N_g$ chứa $gH$. Với $x \in \pi^{-1}(N_g) = g\Psi(V \times H)$, cho $\sigma_g(x) \in V$ là thành phần thứ nhất của $\Psi^{-1}(g^{-1}x)$. Đó là một ánh xạ trơn, và
$$ \varphi_g^{-1}(xH) = \sigma_g(x) . $$ {#eq:gsub-chart}
Vậy phép đổi bản đồ là $\varphi_{g'}^{-1}\varphi_g(Y) = \sigma_{g'}(g\exp Y)$, và nó trơn. Các bản đồ $\varphi_g^{-1}$ tạo thành một tập bản đồ trơn có số chiều $\dim \mathfrak{m} = \dim G - \dim H$. Trong các bản đồ này, $\pi$ là $\sigma_g$, tức là một vi phôi rồi một phép chiếu. Vậy $\pi$ là một phép ngập.

*Tính duy nhất.* Giả sử rằng $\pi$ là một phép ngập với hai cấu trúc trơn. Ánh xạ đồng nhất từ cấu trúc thứ nhất đến cấu trúc thứ hai, hợp với $\pi$, là $\pi$, và nó trơn. Vậy ánh xạ đồng nhất trơn theo @cor:sie-characteristic. Điều tương tự đúng với nghịch đảo của nó.

*Phần 2 và phần 3.* Ánh xạ $\mathrm{id} \times \pi \colon G \times G \to G \times G/H$ là một phép ngập toàn ánh. Tác động hợp với nó là $(g, x) \mapsto \pi(gx)$, và nó trơn. Vậy tác động trơn theo @cor:sie-characteristic. Nó bắc cầu, vì $g(eH) = gH$. Cuối cùng, $d\pi_e$ là toàn ánh, và nó bằng $0$ trên $\mathfrak{h}$ vì $\pi$ là hằng trên $H$. Các số chiều cho thấy rằng hạt nhân là $\mathfrak{h}$.
:::

Đa tạp $G/H$ được gọi là một **không gian lớp kề của nhóm Lie**. Tập $\exp V$ là một lát cắt ngang qua các lớp kề (@fig:gsub-slice). Nó phải nhỏ. Trong hình, một đoạn thẳng cắt ngang $H$ dài hơn $1/\sqrt{13}$ gặp một lớp kề nào đó hai lần. Một ánh xạ $f$ từ $G/H$ đến một đa tạp trơn đúng khi $f \circ \pi$ trơn trên $G$, theo @cor:sie-characteristic.

::: figure fig:gsub-slice {fig=g12-gsub-slice width=1.0}
Một lát cắt với $G = T^2$ và $H = L_{2/3}$. (a) Lát cắt $\exp V$ là đoạn thẳng đậm. Nó cắt mỗi lớp kề ở gần $H$ một lần, nên $V \times H$ là một dải trên mặt xuyến. (b) Trong $G/H$, một đường tròn, mỗi lớp kề là một điểm, và lát cắt là một cung. Nó là một bản đồ quanh điểm $eH$.
:::

## Các nhóm thương

::: corollary cor:gsub-quotient-group (Nhóm thương và đồng cấu) {lean="none: chứng minh cần cấu trúc trơn trên thương G/H, mà Mathlib không có"}
Cho $G$ là một nhóm Lie và $N$ là một nhóm con chuẩn tắc đóng.

1. $G/N$ là một nhóm Lie. Đại số Lie $\mathfrak{n}$ của $N$ là một iđêan của $\mathfrak{g}$, và đại số Lie của $G/N$ là $\mathfrak{g}/\mathfrak{n}$.
2. Cho $F \colon G \to G'$ là một đồng cấu giữa các nhóm Lie. Khi đó $G/\ker F$ đẳng cấu với ảnh $F(G)$, một nhóm con Lie của $G'$. Nếu $F$ là toàn ánh và $G$ có một cơ sở đếm được thì $G/\ker F \cong G'$.
3. Cho $H$ là một nhóm con đóng với một cơ sở đếm được, sao cho $HN$ đóng. Khi đó $H/(H \cap N) \cong HN/N$.
4. Cho $M \supseteq N$ là một nhóm con chuẩn tắc đóng của $G$, với $G$ có một cơ sở đếm được. Khi đó $(G/N)/(M/N) \cong G/M$.
:::

::: proof
1\. Tích của $G/N$ hợp với phép ngập toàn ánh $\pi \times \pi$ là $(x, y) \mapsto \pi(xy)$, và nó trơn. Vậy tích trơn theo @cor:sie-characteristic, và theo cùng cách, nghịch đảo cũng trơn. Bây giờ $\pi$ là một đồng cấu giữa các nhóm Lie, và $d\pi_e$ là một đồng cấu giữa các đại số Lie. Nó là toàn ánh với hạt nhân $\mathfrak{n}$, nên $\mathfrak{n}$ là một iđêan và $\mathfrak{g}/\mathfrak{n}$ là đại số Lie của $G/N$.

2\. Cho $N = \ker F$, một nhóm con đóng. Ánh xạ $\bar F \colon G/N \to G'$, $gN \mapsto F(g)$, được định nghĩa tốt và là đơn ánh, và $\bar F \circ \pi = F$ trơn. Vậy $\bar F$ là một đồng cấu đơn ánh giữa các nhóm Lie, và ảnh của nó là một nhóm con Lie. Nếu $F$ là toàn ánh thì $\bar F$ là song ánh, và ta áp dụng được @cor:gliea-bijective.

3\. Nhóm $HN$ đóng, nên nó là một nhóm Lie với nhóm con chuẩn tắc đóng $N$. Mỗi lớp kề trong $HN/N$ có dạng $hN$. Vậy đồng cấu $H \to HN/N$, $h \mapsto hN$, là toàn ánh. Hạt nhân của nó là $H \cap N$. Dùng phần 2.

4\. Đồng cấu $G/N \to G/M$, $gN \mapsto gM$, trơn và là toàn ánh, với hạt nhân $M/N$. Dùng phần 2.
:::

::: example ex:gsub-quotients (Ba thương)
Đồng cấu $t \mapsto e^{2\pi it}$ cho $\mathbb{R}/\mathbb{Z} \cong U(1)$. Định thức $U(n) \to U(1)$ cho $U(n)/SU(n) \cong U(1)$. Đồng cấu của @thm:lgp-su2-so3 từ $SU(2)$ lên $SO(3)$ cho $SU(2)/\{\pm I\} \cong SO(3)$.
:::

::: pitfall pit:gsub-hn
Trong phần 3, tập $HN$ không nhất thiết đóng. Trong $\mathbb{R}$, cho $H = \mathbb{Z}$ và $N = \sqrt 2 \, \mathbb{Z}$. Cả hai đều đóng, nhưng $H + N$ trù mật và đếm được. Nếu một trong hai nhóm $H$ và $N$ compact thì $HN$ đóng.
:::

::: check chk:gsub-quotients
1. Các điểm và số chiều của $GL(n, \mathbb{R})/SL(n, \mathbb{R})$ là gì? Hãy gọi tên nhóm này.
2. Cho $H$ mở trong $G$. Hãy mô tả đa tạp $G/H$.
3. Đồng cấu nào cho thấy rằng $\mathbb{C}^*/\{ z : |z| = 1 \}$ đẳng cấu với $\mathbb{R}_{>0}$?
:::
