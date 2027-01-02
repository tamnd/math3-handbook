---
title: "Giải thức đầy đủ"
source: content/T6-class-field-theory/01-tate-cohomology/03-tcoh-complete.md
source_hash: "3e79eb3c"
translator: agent
reviewed_by: ""
---

Đối đồng điều đến từ một giải thức $P \to \mathbb{Z}$ đi về bên trái. Đồng điều đến từ cùng giải thức đó với $\otimes_G M$ thay cho $\operatorname{Hom}_G(-, M)$. Để đặt cả hai vào một phức duy nhất các nhóm Hom, ta cần một giải thức thứ hai đi về bên phải, và một chỗ nối ở giữa. Với một nhóm hữu hạn, đối ngẫu của $P$ là giải thức thứ hai này.

::: definition def:tcoh-complete-resolution (Giải thức đầy đủ) {lean="none: Mathlib nối phức xích và phức đối xích bằng Rep.tateNorm trong tateComplex, và không có giải thức đầy đủ ở dạng này"}
Cho $G$ là một nhóm hữu hạn. Một **giải thức đầy đủ** (complete resolution) của $G$ là một phức khớp $X = (X_q, \partial_q)_{q \in \mathbb{Z}}$ gồm các $G$-môđun tự do hữu hạn sinh, với $\partial_q\colon X_q \to X_{q-1}$. Nó đi kèm một đồng cấu toàn ánh $\varepsilon\colon X_0 \to \mathbb{Z}$ và một đồng cấu đơn ánh $\eta\colon \mathbb{Z} \to X_{-1}$ của các $G$-môđun sao cho $\partial_0 = \eta\varepsilon$.
:::

Ở đây $\mathbb{Z}$ mang tác động tầm thường. Vì $\eta$ là đơn ánh, $\ker \partial_0 = \ker \varepsilon$. Vì $\varepsilon$ là toàn ánh, $\operatorname{im} \partial_0 = \operatorname{im} \eta$. Vậy tính khớp của $X$ tại $X_0$ và tại $X_{-1}$ nói rằng cả hai dãy
$$ \cdots \to X_1 \to X_0 \xrightarrow{\ \varepsilon\ } \mathbb{Z} \to 0 , \qquad 0 \to \mathbb{Z} \xrightarrow{\ \eta\ } X_{-1} \to X_{-2} \to \cdots $$ {#eq:tcoh-two-halves}
đều khớp. Nửa bên trái là một giải thức tự do của $\mathbb{Z}$, và nửa bên phải là một giải thức đi theo chiều kia.

## Đối ngẫu của một môđun

Với một $G$-môđun $F$, đặt $F^* = \operatorname{Hom}_{\mathbb{Z}}(F, \mathbb{Z})$, với tác động
$$ (g\lambda)(x) = \lambda(g^{-1}x) \qquad (g \in G,\ \lambda \in F^*,\ x \in F) . $$ {#eq:tcoh-dual-action}
Đây là một tác động trái, vì $((gk)\lambda)(x) = \lambda(k^{-1}g^{-1}x) = (g(k\lambda))(x)$. Với một đồng cấu $u\colon F \to F'$ của các $G$-môđun, ánh xạ đối ngẫu $u^*\colon F'^* \to F^*$, $\lambda \mapsto \lambda u$, lại là một đồng cấu của các $G$-môđun, vì $\lambda(g^{-1}u(x)) = \lambda(u(g^{-1}x))$.

Lấy $F = \mathbb{Z}[G]$, và cho $e_k^* \in F^*$ là tọa độ của $k$, tức là $e_k^*(y) = 1$ với $y = k$ và bằng $0$ với các phần tử $y \in G$ khác. Khi đó $(ge_k^*)(y) = e_k^*(g^{-1}y)$ bằng $1$ khi và chỉ khi $y = gk$, nên
$$ g\, e_k^* = e_{gk}^* . $$ {#eq:tcoh-dual-basis}
Vậy $e_g^* \mapsto g$ là một đẳng cấu $\mathbb{Z}[G]^* \cong \mathbb{Z}[G]$, và $e_1^*$ là một cơ sở của môđun tự do $\mathbb{Z}[G]^*$. Suy ra $F^*$ là tự do hữu hạn sinh khi $F$ là tự do hữu hạn sinh. Với một $F$ như vậy, ánh xạ $F \to F^{**}$, $x \mapsto (\lambda \mapsto \lambda(x))$, là một đẳng cấu của các $G$-môđun.

::: pitfall pit:tcoh-dual-action (Phần tử nghịch đảo trong tác động đối ngẫu)
Công thức $(g\lambda)(x) = \lambda(gx)$ không cho một tác động trái: nó cho $(gk)\lambda = k(g\lambda)$. Với công thức này $\mathbb{Z}[G]^*$ là một môđun phải, và $\operatorname{Hom}_G(F^*, M)$ không có nghĩa với một môđun trái $M$, trừ khi $G$ là abel. Phần tử nghịch đảo trong @eq:tcoh-dual-action là cần thiết.
:::

## Giải thức đầy đủ chuẩn

Cho $P \xrightarrow{\varepsilon} \mathbb{Z}$ là một giải thức bằng các $G$-môđun tự do hữu hạn sinh $P_q$, với các vi phân $d_q\colon P_q \to P_{q-1}$. Giải thức bar là một giải thức như vậy, vì $G$ hữu hạn (@thm:grco-bar). Ta đặt
$$ X_q = P_q , \qquad X_{-q-1} = P_q^* \qquad (q \geq 0) . $$ {#eq:tcoh-standard}
Các vi phân là $\partial_q = d_q$ với $q \geq 1$, các ánh xạ đối ngẫu $\partial_{-q} = d_q^*\colon P_{q-1}^* \to P_q^*$ với $q \geq 1$, và $\partial_0 = \varepsilon^*\varepsilon\colon P_0 \to P_0^*$. Ở đây $\varepsilon^*\colon \mathbb{Z} = \mathbb{Z}^* \to P_0^*$ ánh xạ $1$ đến $\varepsilon$, và ta lấy $\eta = \varepsilon^*$. @fig:tcoh-complete cho thấy phức này. Ta ký hiệu nó là $X(P)$.

::: proposition prop:tcoh-standard (Giải thức đầy đủ chuẩn) {lean="none: Mathlib không có giải thức đầy đủ; tateComplex của nó là phức sau khi lấy Hom, không phải một giải thức"}
$X(P)$ là một giải thức đầy đủ của $G$.
:::

::: proof
Các môđun là tự do hữu hạn sinh, $\varepsilon$ là toàn ánh, và $\eta = \varepsilon^*$ là đơn ánh, vì $\varepsilon \neq 0$. Theo nhận xét sau @def:tcoh-complete-resolution, chỉ còn phải chỉ ra rằng hai nửa @eq:tcoh-two-halves là khớp. Nửa bên trái là $P \to \mathbb{Z}$. Nửa bên phải là đối ngẫu của nửa bên trái. Nửa bên trái là một dãy khớp các nhóm abel tự do bị chặn ở bên phải. Các ảnh của nó là các nhóm con của các nhóm abel tự do, nên chúng là tự do. Vậy mỗi đoạn khớp ngắn $0 \to \ker d_q \to P_q \to \operatorname{im} d_q \to 0$ chẻ ra trên $\mathbb{Z}$, và đối ngẫu của một dãy khớp chẻ ra là khớp. Vậy dãy đối ngẫu $0 \to \mathbb{Z} \to P_0^* \to P_1^* \to \cdots$ là khớp.
:::

## Các nhóm Tate ở mọi bậc

::: definition def:tcoh-tate (Đối đồng điều Tate) {lean="none: Mathlib định nghĩa tateCohomology từ phức tateComplex của nó; định nghĩa này dùng một giải thức đầy đủ và không gắn với phức đó"}
Cho $X$ là một giải thức đầy đủ của $G$, và cho $M$ là một $G$-môđun. Phức $\operatorname{Hom}_G(X, M)$ có nhóm $\operatorname{Hom}_G(X_q, M)$ ở bậc $q$, và vi phân $f \mapsto f\partial_{q+1}$ từ bậc $q$ đến bậc $q + 1$. Các nhóm đối đồng điều của nó
$$ \widehat{H}^q(G, M) = H^q(\operatorname{Hom}_G(X, M)) \qquad (q \in \mathbb{Z}) $$ {#eq:tcoh-tate}
là các nhóm **đối đồng điều Tate** của $G$ với giá trị trong $M$.
:::

Theo @prop:tcoh-independent ở dưới, hai giải thức đầy đủ cho cùng các nhóm, sai khác một đẳng cấu duy nhất. Cho đến lúc đó ta dùng $X = X(P)$ với một giải thức $P$ cố định. Bổ đề tiếp theo biến các nhóm Hom của nửa bên phải thành các tích tensor.

::: lemma lem:tcoh-dual-tensor (Hom từ đối ngẫu là một tích tensor) {lean="none: Mathlib không có đẳng cấu như vậy cho đối ngẫu của một môđun tự do trên vành nhóm"}
Cho $P$ là một $G$-môđun tự do hữu hạn sinh, và cho $M$ là một $G$-môđun. Công thức
$$ \Psi(p \otimes m)(\lambda) = \sum_{g \in G} \lambda(gp)\, gm $$ {#eq:tcoh-psi}
định nghĩa một đẳng cấu $\Psi\colon P \otimes_G M \to \operatorname{Hom}_G(P^*, M)$. Nó tự nhiên theo $M$ và theo $P$: với một đồng cấu $u\colon P \to P'$ ta có $\Psi(u(p) \otimes m) = \Psi(p \otimes m) \circ u^*$.
:::

::: proof
*Nó được định nghĩa tốt.* Vế phải cộng tính theo $p$ và theo $m$. Trong $P \otimes_G M$ ta có $pk \otimes m = p \otimes km$, trong đó $pk = k^{-1}p$. Giá trị của $\Psi$ tại $k^{-1}p \otimes m$ là $\sum_g \lambda(gk^{-1}p)\, gm$. Với $g = g'k$, giá trị này là $\sum_{g'} \lambda(g'p)\, g'km$, tức là giá trị tại $p \otimes km$.

*Giá trị là $G$-tuyến tính theo $\lambda$.* Theo @eq:tcoh-dual-action, $\Psi(p \otimes m)(k\lambda) = \sum_g \lambda(k^{-1}gp)\, gm$. Với $g = kg'$, tổng này là $k \sum_{g'} \lambda(g'p)\, g'm = k\,\Psi(p \otimes m)(\lambda)$.

*Nó tự nhiên.* Với $u\colon P \to P'$ ta được $\Psi(u(p) \otimes m)(\lambda') = \sum_g \lambda'(u(gp))\, gm = \Psi(p \otimes m)(u^*\lambda')$. Công thức cũng tự nhiên theo $M$.

*Nó là song ánh.* Cả hai vế đều cộng tính theo $P$, nên theo tính tự nhiên, chỉ cần lấy $P = \mathbb{Z}[G]$. Mỗi phần tử của $\mathbb{Z}[G] \otimes_G M$ có dạng $1 \otimes m$, vì $g \otimes m = 1 \cdot g^{-1} \otimes m = 1 \otimes g^{-1}m$. Vậy $1 \otimes m \mapsto m$ là một đẳng cấu $\mathbb{Z}[G] \otimes_G M \cong M$. Vì $e_1^*$ là một cơ sở của $\mathbb{Z}[G]^*$ theo @eq:tcoh-dual-basis, ánh xạ $f \mapsto f(e_1^*)$ là một đẳng cấu $\operatorname{Hom}_G(\mathbb{Z}[G]^*, M) \cong M$. Cuối cùng $\Psi(1 \otimes m)(e_1^*) = \sum_g e_1^*(g)\, gm = m$. Vậy trong các tọa độ này, $\Psi$ là ánh xạ đồng nhất của $M$.
:::

::: proposition prop:tcoh-agree (Sự trùng khớp với các nhóm cũ) {lean="none: Mathlib chứng minh sự trùng khớp tương tự cho phức riêng của nó, dưới các tên TateCohomology.isoGroupCohomology và TateCohomology.isoGroupHomology"}
Cho $M$ là một $G$-môđun.

1. $\widehat{H}^q(G, M) = H^q(G, M)$ với $q \geq 1$.
2. $\widehat{H}^q(G, M) \cong H_{-q-1}(G, M)$ với $q \leq -2$.
3. $\widehat{H}^0(G, M)$ và $\widehat{H}^{-1}(G, M)$ là các nhóm $M^G/N_GM$ và $\ker(N_G)/I_GM$ của @def:tcoh-tate-low.

Các đẳng cấu này tự nhiên theo $M$. Chúng giao hoán với các đồng cấu nối của ba dãy khớp dài, và ở các bậc từ $-2$ đến $1$, với các ánh xạ của @prop:tcoh-norm-sequence.
:::

::: proof
Ta dùng $X = X(P)$. Ở bậc $q \geq 0$, phức $\operatorname{Hom}_G(X, M)$ là $\operatorname{Hom}_G(P, M)$. Đối đồng điều ở bậc $q \geq 1$ chỉ dùng các bậc $q - 1$, $q$ và $q + 1$, với cùng các ánh xạ như trong $\operatorname{Hom}_G(P, M)$. Theo @eq:grco-resolution, điều này cho phần 1.

Với phần 2, cho $k \geq 0$. Ở bậc $-k - 1$ ta có $\operatorname{Hom}_G(P_k^*, M)$, và theo @lem:tcoh-dual-tensor nhóm này là $P_k \otimes_G M$. Vi phân từ bậc $-k - 1$ đến bậc $-k$ là $f \mapsto f d_k^*$ với $k \geq 1$, và theo tính tự nhiên nó ứng với $d_k \otimes 1\colon P_k \otimes_G M \to P_{k-1} \otimes_G M$. Vậy ở các bậc $\leq -1$, phức $\operatorname{Hom}_G(X, M)$ là phức $P \otimes_G M$, với $P_k \otimes_G M$ ở bậc $-k - 1$. Với $q = -k - 1 \leq -2$, các bậc $q - 1$, $q$ và $q + 1$ đều $\leq -1$, nên $\widehat{H}^q(G, M) \cong H_k(P \otimes_G M) = H_k(G, M)$.

Với phần 3 ta tính ánh xạ ở giữa. Với $p \otimes m \in P_0 \otimes_G M$ và $x \in P_0$, ánh xạ $f \mapsto f\varepsilon^*\varepsilon$ cho
$$ \Psi(p \otimes m)(\varepsilon(x)\varepsilon) = \varepsilon(x) \sum_g \varepsilon(gp)\, gm = \varepsilon(x)\varepsilon(p)\, N_Gm . $$
Vậy, sai khác $\Psi$, vi phân từ bậc $-1$ đến bậc $0$ là hợp thành
$$ P_0 \otimes_G M \xrightarrow{\ \varepsilon \otimes 1\ } M_G \xrightarrow{\ N_G\ } M^G \xrightarrow{\ j\ } \operatorname{Hom}_G(P_0, M) , \qquad j(m)(x) = \varepsilon(x)m . $$ {#eq:tcoh-joint}
Ánh xạ thứ nhất là toàn ánh, và ánh xạ cuối là đơn ánh, vì $\varepsilon$ là toàn ánh.

Ở bậc $0$, một đối chu trình là một $f$ với $fd_1 = 0$. Vì $P_1 \to P_0 \to \mathbb{Z} \to 0$ là khớp, $f$ phân tích qua $\varepsilon$, nên $f = j(m)$ với một $m \in M$ nào đó, và $m \in M^G$ vì $f$ là $G$-tuyến tính. Các đối bờ là ảnh của @eq:tcoh-joint, tức là $j(N_GM)$. Vậy $j$ cảm sinh $M^G/N_GM \cong \widehat{H}^0(G, M)$.

Ở bậc $-1$, các đối chu trình là hạt nhân của @eq:tcoh-joint. Vì $j$ là đơn ánh, đó là tập các $x$ với $(\varepsilon \otimes 1)(x) \in \ker(N_G\colon M_G \to M^G)$. Các đối bờ là ảnh của $d_1 \otimes 1$, và ảnh này là hạt nhân của $\varepsilon \otimes 1$, vì $P_1 \otimes_G M \to P_0 \otimes_G M \to \mathbb{Z} \otimes_G M \to 0$ là khớp. Vậy $\varepsilon \otimes 1$ cảm sinh $\widehat{H}^{-1}(G, M) \cong \ker(N_G)/I_GM$.

Mọi ánh xạ này đều tự nhiên theo $M$. Một dãy khớp ngắn các môđun cho các dãy khớp ngắn của các phức $\operatorname{Hom}_G(P, -)$, $P \otimes_G -$ và $\operatorname{Hom}_G(X, -)$, và các phép đồng nhất ở trên là các cấu xạ giữa chúng. Mỗi đồng cấu nối đến từ cùng một quy tắc: nâng một đối chu trình lên, áp dụng vi phân, rồi kéo về. Vậy các đồng cấu nối trùng nhau ở các bậc mà tại đó các phức trùng nhau. Ở các bậc từ $-2$ đến $1$ ta so sánh với @prop:tcoh-norm-sequence. Từ bậc $-1$ đến bậc $0$, một đối chu trình $x$ với $(\varepsilon \otimes 1)(x) = c$ được nâng lên một $y$ với $(\varepsilon \otimes 1)(y) = b$ và $\beta(b) = c$. Theo @eq:tcoh-joint, vi phân cho $j(N_Gb)$, và $N_Gb = \alpha(a)$. Đây là ánh xạ $\delta$ ở giữa. Từ bậc $-2$ đến bậc $-1$, quy tắc là quy tắc của $\partial$, và kết quả nằm trong $\widehat{H}^{-1}(G, A) \subseteq A_G$. Từ bậc $0$ đến bậc $1$, một phần tử nâng của $j(c)$ là một ánh xạ $G$-tuyến tính $F\colon P_0 \to B$ với $\beta F = j(c)$. Với giải thức bar, $F$ ánh xạ phần tử cơ sở $[\,]$ đến một $b$ nào đó với $\beta(b) = c$, và $F d_1[g] = gb - b$. Đây là đồng cấu chéo của $\delta(c)$.
:::

::: example ex:tcoh-cyclic-integers (Môđun tầm thường trên một nhóm cyclic)
Cho $G$ là nhóm cyclic cấp $n$ và $M = \mathbb{Z}$ với tác động tầm thường. Theo @ex:tcoh-low-examples, $\widehat{H}^0 = \mathbb{Z}/n$ và $\widehat{H}^{-1} = 0$. Theo phần 1 và @thm:grco-cyclic, $\widehat{H}^1 = \ker(N_G)/(\sigma - 1)\mathbb{Z} = 0$ và $\widehat{H}^2 = \mathbb{Z}^G/N_G\mathbb{Z} = \mathbb{Z}/n$, trong đó $\sigma$ là một phần tử sinh. Theo phần 2 và @prop:grco-h1-homology, $\widehat{H}^{-2} = H_1(G, \mathbb{Z}) \cong G^{\mathrm{ab}} = G$, một nhóm cyclic cấp $n$. Vậy ở các bậc từ $-2$ đến $2$, các nhóm là $\mathbb{Z}/n, 0, \mathbb{Z}/n, 0, \mathbb{Z}/n$. Chương trình của Mục 9 cho cùng danh sách này, và cũng cho $\widehat{H}^{\pm 3} = 0$.
:::

## Dãy khớp dài và tính không phụ thuộc

::: theorem thm:tcoh-long-exact (Dãy khớp dài) {lean="none: cùng dãy này cho phức riêng của Mathlib là TateCohomology.exact₁, TateCohomology.exact₃ và TateCohomology.δ_naturality; phát biểu này dùng một giải thức đầy đủ"}
Một dãy khớp $0 \to A \xrightarrow{\alpha} B \xrightarrow{\beta} C \to 0$ các $G$-môđun cho một dãy khớp
$$ \cdots \to \widehat{H}^q(G, A) \xrightarrow{\alpha_*} \widehat{H}^q(G, B) \xrightarrow{\beta_*} \widehat{H}^q(G, C) \xrightarrow{\ \delta\ } \widehat{H}^{q+1}(G, A) \to \cdots $$ {#eq:tcoh-long-exact}
vô hạn về cả hai phía. Một cấu xạ giữa hai dãy như vậy cho một cấu xạ giữa các dãy khớp dài, và cấu xạ này giao hoán với $\delta$.
:::

::: proof
Mỗi $X_q$ là tự do, nên hàm tử $\operatorname{Hom}_G(X_q, -)$ là khớp. Vậy $0 \to \operatorname{Hom}_G(X, A) \to \operatorname{Hom}_G(X, B) \to \operatorname{Hom}_G(X, C) \to 0$ là một dãy khớp ngắn các phức. Dãy khớp dài @thm:lexh-long-exact cho @eq:tcoh-long-exact, và @prop:lexh-natural cho tính tự nhiên.
:::

Theo @prop:tcoh-agree, phần của @eq:tcoh-long-exact từ $\widehat{H}^{-2}$ đến $\widehat{H}^1$ là dãy @eq:tcoh-norm-sequence. Bên phải nó là dãy đối đồng điều, và bên trái nó là dãy đồng điều. Vậy câu trả lời cho câu hỏi của Mục 1 là có.

::: proposition prop:tcoh-independent (Tính không phụ thuộc vào giải thức) {lean="none: Mathlib dùng một phức cố định, tateComplex, và không chứng minh tính không phụ thuộc vào giải thức"}
Cho $(X, \varepsilon, \eta)$ và $(X', \varepsilon', \eta')$ là các giải thức đầy đủ của $G$.

1. Có một cấu xạ phức $\Phi\colon X \to X'$ với $\varepsilon'\Phi_0 = \varepsilon$ và $\Phi_{-1}\eta = \eta'$. Hai cấu xạ bất kỳ như vậy là đồng luân.
2. Ánh xạ $\Phi^*\colon H^q(\operatorname{Hom}_G(X', M)) \to H^q(\operatorname{Hom}_G(X, M))$ là một đẳng cấu không phụ thuộc vào cách chọn $\Phi$. Nó tự nhiên theo $M$ và giao hoán với các đồng cấu nối.
:::

::: proof
Kế hoạch: định lý so sánh cho $\Phi$ trên các nửa bên trái, và cùng định lý đó cho các đối ngẫu cho $\Phi$ trên các nửa bên phải. Hai phần khớp với nhau tại chỗ nối. Một đồng luân được dựng theo cùng cách, với giá trị $0$ tại chỗ nối.

*Nửa bên trái.* Theo @eq:tcoh-two-halves, $X_{\geq 0} \to \mathbb{Z}$ và $X'_{\geq 0} \to \mathbb{Z}$ là các giải thức tự do. Định lý so sánh (@thm:resl-comparison, phần 1, với $f$ là ánh xạ đồng nhất của $\mathbb{Z}$) cho $\Phi_q\colon X_q \to X'_q$ với $q \geq 0$ sao cho $\varepsilon'\Phi_0 = \varepsilon$, duy nhất sai khác một đồng luân.

*Nửa bên phải.* Dãy $0 \to \mathbb{Z} \to X_{-1} \to X_{-2} \to \cdots$ là khớp và gồm các nhóm abel tự do hữu hạn sinh. Như trong chứng minh của @prop:tcoh-standard, nó chẻ ra, nên đối ngẫu $\cdots \to X_{-2}^* \to X_{-1}^* \xrightarrow{\eta^*} \mathbb{Z} \to 0$ của nó là khớp. Vậy đó là một giải thức tự do của $\mathbb{Z}$, và điều này cũng đúng với $X'$. Định lý so sánh cho một cấu xạ $\Theta$ từ đối ngẫu của $X'_{\leq -1}$ đến đối ngẫu của $X_{\leq -1}$ với $\eta^*\Theta_{-1} = \eta'^*$, trong đó $\Theta_q\colon X_q'^* \to X_q^*$. Ta đặt $\Phi_q = \Theta_q^*$ với $q \leq -1$, và ta dùng $X_q^{**} = X_q$. Đối ngẫu của $\eta^*\Theta_{-1} = \eta'^*$ là $\Phi_{-1}\eta = \eta'$.

*Chỗ nối.* $\Phi_{-1}\partial_0 = \Phi_{-1}\eta\varepsilon = \eta'\varepsilon = \eta'\varepsilon'\Phi_0 = \partial'_0\Phi_0$. Vậy $\Phi$ là một cấu xạ phức.

*Đồng luân.* Cho $\Phi'$ là một cấu xạ thứ hai có hai tính chất trên, và cho $\Gamma = \Phi - \Phi'$. Theo phần duy nhất của định lý so sánh, có các ánh xạ $s_q\colon X_q \to X'_{q+1}$ với $q \geq 0$ sao cho $\Gamma_q = \partial'_{q+1}s_q + s_{q-1}\partial_q$ với $q \geq 1$ và $\Gamma_0 = \partial'_1 s_0$. Cũng vậy, đối ngẫu của một đồng luân giữa hai ánh xạ trên các đối ngẫu cho các $s_q$ với $q \leq -2$ sao cho $\Gamma_q = \partial'_{q+1}s_q + s_{q-1}\partial_q$ với $q \leq -2$ và $\Gamma_{-1} = s_{-2}\partial_{-1}$. Đặt $s_{-1} = 0$. Khi đó công thức $\Gamma_q = \partial'_{q+1}s_q + s_{q-1}\partial_q$ đúng với mọi $q$, kể cả $q = 0$ và $q = -1$. Vậy $\Phi \simeq \Phi'$ (@def:chcx-homotopy).

*Phần 2.* Các ánh xạ đồng luân cảm sinh cùng một ánh xạ trên đối đồng điều, nên $\Phi^*$ không phụ thuộc vào cách chọn. Với ba giải thức đầy đủ, hợp thành của hai cấu xạ như vậy lại là một cấu xạ như vậy, và ánh xạ đồng nhất của $X$ là một cấu xạ như vậy. Vậy ánh xạ từ $X'$ đến $X$ và ánh xạ từ $X$ đến $X'$ cảm sinh các ánh xạ nghịch đảo của nhau trên đối đồng điều. Ánh xạ $f \mapsto f\Phi$ tự nhiên theo $M$. Với một dãy khớp ngắn các môđun, nó là một cấu xạ giữa các dãy khớp ngắn các phức, nên theo @prop:lexh-natural nó giao hoán với $\delta$.
:::

Với hai giải thức đầy đủ chuẩn $X(P)$ và $X(P')$, ta có thể lấy $\Phi_q = \varphi_q$ với $q \geq 0$ và $\Phi_{-q-1} = \psi_q^*$, trong đó $\varphi\colon P \to P'$ và $\psi\colon P' \to P$ là các ánh xạ so sánh trên ánh xạ đồng nhất của $\mathbb{Z}$. Theo tính tự nhiên trong @lem:tcoh-dual-tensor, $\Phi^*$ trở thành $\psi \otimes 1$ trên các tích tensor. Vì $\varepsilon'\varphi_0 = \varepsilon$ và $\varepsilon\psi_0 = \varepsilon'$, các ánh xạ $j$ và $\varepsilon \otimes 1$ của chứng minh @prop:tcoh-agree được giữ nguyên. Vậy các phép đồng nhất của @prop:tcoh-agree ở các bậc $0$ và $-1$ không phụ thuộc vào $P$. Chương 2 dùng việc mọi đẳng cấu này giao hoán với các đồng cấu nối.

::: check chk:tcoh-complete
1. Cho $G = \{1, \tau\}$ và $P_0 = \mathbb{Z}[G]$. Viết ma trận của $\partial_0 = \varepsilon^*\varepsilon\colon P_0 \to P_0^*$ trong các cơ sở $1, \tau$ và $e_1^*, e_\tau^*$. Đồng nhất $P_0^*$ với $\mathbb{Z}[G]$ theo @eq:tcoh-dual-basis: $\partial_0$ là phép nhân với phần tử nào của $\mathbb{Z}[G]$?
2. Chỉ ra bằng @lem:tcoh-dual-tensor rằng ánh xạ $\operatorname{Hom}_G(\mathbb{Z}[G]^*, M) \to M$, $f \mapsto f(\varepsilon)$, là $N_G$, sai khác phép đồng nhất $\operatorname{Hom}_G(\mathbb{Z}[G]^*, M) \cong M$.
3. Cho $G$ là nhóm cyclic cấp $n$. Dùng @prop:tcoh-agree để tìm $\widehat{H}^q(G, \mathbb{Z}/n)$ với $-2 \leq q \leq 2$, với tác động tầm thường.
:::
