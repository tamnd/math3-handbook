---
title: "Các cặp đối xứng"
source: content/G8-riemannian-geometry/11-symmetric-spaces/04-rsym-pairs.md
source_hash: "8439868f"
translator: agent
reviewed_by: ""
---

Nếu $M$ đối xứng và $o \in M$, thì phép đối xứng $s_o$ tác động lên các phép đẳng cự bằng $\varphi \mapsto s_o \varphi s_o$. Đây là một phép đối hợp của nhóm. Bây giờ ta đi theo chiều ngược lại, từ một nhóm với một phép đối hợp đến không gian.

::: definition def:rsym-pair (Cặp đối xứng)
Cho $G$ là một nhóm Lie liên thông, và cho $\sigma \colon G \to G$ là một đồng cấu trơn với $\sigma \circ \sigma = \mathrm{id}$ và $\sigma \ne \mathrm{id}$. Đặt $G^\sigma = \{g \in G : \sigma(g) = g\}$, và gọi $(G^\sigma)_0$ là thành phần của nó chứa $e$. Cho $K \subseteq G$ là một nhóm con compact và là một đa tạp con nhúng, với
$$ (G^\sigma)_0 \subseteq K \subseteq G^\sigma . $$
Khi đó $(G, K)$ cùng với $\sigma$ là một **cặp đối xứng**.
:::

Gọi $\mathfrak{g}$ là đại số Lie của $G$, và đặt $\theta = d\sigma_e$. Khi đó $\theta^2 = 1$, và $\theta$ bảo toàn móc (@thm:lgp-homomorphism). Đặt
$$ \mathfrak{k} = \{X \in \mathfrak{g} : \theta X = X\} , \qquad \mathfrak{p} = \{X \in \mathfrak{g} : \theta X = -X\} , \qquad \mathfrak{g} = \mathfrak{k} \oplus \mathfrak{p} . $$
Với $X \in \mathfrak{k}$, ta có $\sigma(\exp tX) = \exp(t\theta X) = \exp tX$, nên $\exp tX \in (G^\sigma)_0 \subseteq K$. Trên $K$, ta có $\sigma = \mathrm{id}$, nên $\mathfrak{k}$ là toàn bộ đại số Lie của $K$. Các dấu của $\theta$ cho bảng của @fig:rsym-pairs:
$$ [\mathfrak{k}, \mathfrak{k}] \subseteq \mathfrak{k} , \qquad [\mathfrak{k}, \mathfrak{p}] \subseteq \mathfrak{p} , \qquad [\mathfrak{p}, \mathfrak{p}] \subseteq \mathfrak{k} . $$ {#eq:rsym-brackets}
Đặt $\mathrm{Ad}(g) = d(x \mapsto gxg^{-1})_e$. Với $k \in K$, ta có $\sigma(kgk^{-1}) = k\sigma(g)k^{-1}$, nên $\mathrm{Ad}(k)$ giao hoán với $\theta$ và biến $\mathfrak{p}$ thành chính nó.

::: figure fig:rsym-pairs {fig=g8-rsym-pairs width=0.95}
(a) Bảng các móc @eq:rsym-brackets. (b) Một ma trận đối xứng và một ma trận phản đối xứng cỡ $3 \times 3$, là các phần tử của $\mathfrak{p}$ và $\mathfrak{k}$ với cặp $(\mathrm{SL}(3, \mathbb{R}), \mathrm{SO}(3))$. Móc của hai ma trận đối xứng là phản đối xứng.
:::

## Thương là một đa tạp

Trong G4, một nhóm tác động lên một đa tạp cho trước. Ở đây ta phải tạo ra đa tạp đó.

::: lemma lem:rsym-quotient (Thương theo các nhóm con compact)
Cho $K$ là một nhóm con compact của một nhóm Lie $G$ và là một đa tạp con nhúng, và cho $\mathfrak{g} = \mathfrak{k} \oplus \mathfrak{p}$ với một không gian con $\mathfrak{p}$. Cho $\pi \colon G \to G/K$ là phép chiếu, và đặt $o = \pi(e)$. Có đúng một cấu trúc đa tạp trơn trên $G/K$ mà với nó $\pi$ là một phép ngập. Với cấu trúc này, $G$ tác động trơn lên $G/K$, và $Y \mapsto \pi(\exp Y)$ là một vi phôi từ một lân cận của $0$ trong $\mathfrak{p}$ lên một lân cận của $o$.
:::

::: proof
*Một lát cắt.* Cho $F \colon \mathfrak{p} \times K \to G$, $F(Y, k) = \exp(Y)k$. Đạo hàm của nó tại $(0, e)$ là $(Y, X) \mapsto Y + X$, một song ánh. Vì $F(Y, kk') = F(Y, k)k'$, đạo hàm tại $(Y, k)$ là một song ánh với mọi $k \in K$ nếu $Y$ nhỏ. Hơn nữa, $F$ đơn ánh trên $V \times K$ với một tập mở nhỏ $V \ni 0$. Nếu không, có $Y_i, Y_i' \to 0$ trong $\mathfrak{p}$ và $h_i \in K$ với $\exp(Y_i) h_i = \exp(Y_i')$ và $(Y_i, h_i) \ne (Y_i', e)$. Khi đó $h_i \to e$, và $F(Y_i, h_i) = F(Y_i', e)$. Điều này không thể xảy ra với $i$ lớn, vì $F$ đơn ánh gần $(0, e)$. Vậy $F$ là một vi phôi từ $V \times K$ lên một tập mở của $G$.

*Tôpô.* Trang bị cho $G/K$ tôpô thương. Ánh xạ $\pi$ là ánh xạ mở, vì $\pi^{-1}(\pi(U)) = UK$ mở với $U$ mở. Vậy $G/K$ có một cơ sở đếm được. Tập $\{(a, b) : a^{-1}b \notin K\}$ mở trong $G \times G$, vì $K$ đóng. Ảnh của nó qua ánh xạ mở $\pi \times \pi$ là phần bù của đường chéo. Vậy $G/K$ là một không gian Hausdorff.

*Các bản đồ.* Với $g \in G$, cho $\psi_g \colon V \to G/K$, $\psi_g(Y) = g\exp(Y)K$. Nó đơn ánh, liên tục và mở. Nếu $g\exp(Y)K = h\exp(Y')K$, thì $Y'$ là thành phần thứ nhất của $F^{-1}(h^{-1}g\exp(Y))$, một hàm trơn của $Y$. Vậy các ánh xạ ngược của các $\psi_g$ tạo thành một tập bản đồ. Trên $gF(V \times K)$, ánh xạ $\pi$ là $gF(Y, k) \mapsto Y$ trong bản đồ, một phép ngập.

*Tác động và tính duy nhất.* Ánh xạ $(a, g) \mapsto \pi(ag)$ trơn và phân tích qua phép ngập $\mathrm{id} \times \pi$. Vậy tác động là trơn theo @cor:sie-characteristic. Với hai cấu trúc, cùng hệ quả đó cho thấy ánh xạ đồng nhất của $G/K$ là một vi phôi.
:::

## Không gian đối xứng của một cặp

::: theorem thm:rsym-pair (Các cặp cho các không gian đối xứng)
Cho $(G, K)$ là một cặp đối xứng, đặt $M = G/K$, và đồng nhất $\mathfrak{p}$ với $T_oM$ bằng $d\pi_e$.

1. Các mêtric của $M$ mà với chúng $G$ tác động bằng các phép đẳng cự tương ứng với các tích trong của $\mathfrak{p}$ được $\mathrm{Ad}(K)$ bảo toàn. Có ít nhất một mêtric như vậy.
2. Với mỗi mêtric này, $M$ là một không gian đối xứng, và $s_o(gK) = \sigma(g)K$.
:::

::: proof
*Phần 1.* Với $k \in K$ và $Y \in \mathfrak{p}$, ta có $k\exp(tY)K = \exp(t \, \mathrm{Ad}(k)Y)K$. Vậy đạo hàm của $x \mapsto kx$ tại $o$ là $\mathrm{Ad}(k)$ trên $\mathfrak{p}$. Nếu $G$ tác động bằng các phép đẳng cự, thì $\mathrm{Ad}(K)$ bảo toàn tích trong tại $o$. Ngược lại, giả sử $\mathrm{Ad}(K)$ bảo toàn một tích trong của $\mathfrak{p} = T_oM$. Dùng $g$ chuyển tích trong này đến $gK$. Các phần tử $gk$ cho cùng một tích trong, nên nó được định nghĩa tốt, và $G$ bảo toàn nó. Gần $o$, ta có thể lấy $g = \exp Y$ tại $\pi(\exp Y)$. Phần tử này phụ thuộc trơn vào điểm theo @lem:rsym-quotient, nên mêtric trơn.

Có một tích trong được $\mathrm{Ad}(K)$ bảo toàn. Lấy một tích trong bất kỳ $\langle \, , \rangle'$ của $\mathfrak{p}$, rồi lấy trung bình của $\langle \mathrm{Ad}(k)X, \mathrm{Ad}(k)Y \rangle'$ trên $k \in K$, với thể tích bất biến của nhóm compact $K$, như trong chứng minh của @prop:rmet-biinvariant.

*Phần 2.* Đa tạp $M$ liên thông, vì $G$ liên thông. Vì $\sigma$ là ánh xạ đồng nhất trên $K$, ánh xạ $s(gK) = \sigma(g)K$ được định nghĩa tốt, và nó trơn theo @cor:sie-characteristic. Nó có $s \circ s = \mathrm{id}$ và $s(\exp(Y)K) = \exp(-Y)K$ với $Y \in \mathfrak{p}$, nên $ds_o = -1$. Với $a \in G$, ta có $s(ax) = \sigma(a)s(x)$. Vậy đạo hàm của $s$ tại $ao$ là tích của các đạo hàm của $a^{-1}$, của $s$ tại $o$, và của $\sigma(a)$, và các đạo hàm này đều đẳng cự. Do đó $s$ là một phép đẳng cự và là phép đối xứng tại $o$. Phép đối xứng tại $ao$ là $a \circ s \circ a^{-1}$.
:::

::: example ex:rsym-sphere-pair (Mặt cầu và không gian xạ ảnh)
Đặt $G = \mathrm{SO}(n + 1)$ với $n \ge 2$, $D = \operatorname{diag}(1, -1, \dots, -1)$ và $\sigma(g) = DgD$. Các ma trận với $\sigma(g) = g$ có hai khối, một số $\pm 1$ và một phần tử của $\mathrm{O}(n)$ có cùng định thức. Với $K = (G^\sigma)_0 \cong \mathrm{SO}(n)$ ta được $G/K = S^n$, và với $K = G^\sigma$ ta được $\mathbb{R}P^n$. Vậy một $\sigma$ có thể cho hai không gian. Ở đây $\mathfrak{p}$ gồm các ma trận phản đối xứng có mọi phần tử bằng không, trừ ở hàng đầu tiên và cột đầu tiên.
:::

::: example ex:rsym-group-pair (Một nhóm dưới dạng thương)
Đặt $U = \mathrm{SU}(2)$, $G = U \times U$ và $\sigma(a, b) = (b, a)$. Khi đó $K = G^\sigma$ là đường chéo, và $(a, b)K \mapsto ab^{-1}$ là một song ánh từ $G/K$ lên $U$. Nó biến tác động của $(a, b)$ thành $x \mapsto axb^{-1}$. Vậy các mêtric của $G/K$ là các mêtric song bất biến của $U$. Ta có $\mathfrak{p} = \{(X, -X)\}$, và $(\exp X, \exp(-X))$ đi đến $\exp(2X)$. Điều tương tự đúng với mỗi nhóm Lie compact liên thông $U$. Với $\mathrm{SU}(2) = S^3$, phép đối xứng tại $1$ là $q \mapsto q^{-1} = \bar{q}$.
:::

## Mỗi không gian đối xứng đến từ một cặp

::: proposition prop:rsym-converse (Từ không gian đến cặp)
Cho $M$ là một không gian đối xứng với $\dim M \ge 1$, và $o \in M$. Gọi $G$ là thành phần của $\mathrm{id}$ trong $\operatorname{Iso}(M)$, và đặt $K = \{g \in G : go = o\}$, $\sigma(g) = s_o g s_o$. Khi đó $(G, K)$ là một cặp đối xứng, và $gK \mapsto go$ là một phép đẳng cự từ $G/K$ lên $M$, với mêtric của $M$ được chuyển sang $G/K$.
:::

Chứng minh dùng một sự kiện mà cuốn sách này phát biểu không kèm chứng minh trong Mục 6.8: $\operatorname{Iso}(M)$ là một nhóm Lie tác động trơn lên $M$ [@myerssteenrod1939]. Điều này đúng với tôpô compact-mở.

::: proof
Các phép tịnh tiến trắc địa $\tau_t$ nằm trong $G$, vì $t \mapsto \tau_t$ là một đường đi liên tục từ $\mathrm{id}$. Theo @thm:rsym-homogeneous, mỗi điểm là $\tau_t(o)$ với một phép tịnh tiến trắc địa nào đó, nên $G$ tác động bắc cầu. Theo @thm:lgp-homogeneous, $K$ đóng và là một nhóm con Lie, còn $g \mapsto go$ là một phép ngập với các thớ $gK$. Vậy $G/K \to M$ là một vi phôi, do @cor:sie-characteristic áp dụng cho cả hai chiều.

*Nhóm $K$ compact.* Cho $k_i \in K$. Một dãy con của các phép đẳng cự tuyến tính $d(k_i)_o$ của $T_oM$ hội tụ đến một $I$ nào đó. Khi đó $k_i(\exp_o v) = \exp_o(d(k_i)_o v) \to \exp_o(Iv)$, đều với $v$ bị chặn. Vậy $k_i$ hội tụ, đều trên các tập bị chặn, đến một ánh xạ $k$ bảo toàn khoảng cách. Điều tương tự đúng với các ánh xạ ngược, nên $k$ là một song ánh và là một phép đẳng cự theo @thm:hori-myers-steenrod. Nó nằm trong nhóm đóng $K$.

*Nhóm các điểm bất động.* Với $k \in K$, @eq:rsym-conjugate cho $k s_o k^{-1} = s_o$, nên $K \subseteq G^\sigma$. Nếu $g \in G^\sigma$, thì $s_o(go) = go$. Điểm $o$ cô lập trong số các điểm bất động của $s_o$. Vậy $\{g \in (G^\sigma)_0 : go = o\}$ vừa mở vừa đóng trong $(G^\sigma)_0$, và nó chứa $e$. Do đó $(G^\sigma)_0 \subseteq K$. Cuối cùng $\sigma \ne \mathrm{id}$, vì $\sigma(\tau_t) = \tau_{-t}$ với các phép tịnh tiến trắc địa dọc theo một đường trắc địa qua $o$.
:::

::: check chk:rsym-pairs
1. Phần nào của @eq:rsym-brackets không còn đúng với một nhóm con tổng quát $K$ và một phần bù $\mathfrak{p}$?
2. Chứng minh của @lem:rsym-quotient dùng việc $K$ compact hoặc đóng ở đâu?
3. Trong @ex:rsym-group-pair, tác động của $K$ lên $T_1U$ là gì?
:::
