---
title: "Từ môđun đến bó"
source: content/G13-schemes/08-quasi-coherent-sheaves/03-qcoh-tilde.md
source_hash: "fb6983c5"
translator: agent
reviewed_by: ""
---

## Bó của một môđun

Cho $A$ là một vành, $X = \operatorname{Spec} A$, và $M$ là một $A$-môđun. Ta muốn có một bó mà các lát cắt trên $D(f)$ là các phần tử của $M_f$. Phần khó đã được làm trong Chương 2, nơi ta chứng minh @thm:aff-exact cho mọi môđun.

::: theorem thm:qcoh-tilde (Bó của một môđun)
Cho $M$ là một môđun trên một vành $A$, và $X = \operatorname{Spec} A$.

1. Có một $\mathcal{O}_X$-môđun $\widetilde{M}$ sao cho $\widetilde{M}(D(f)) = M_f$ với mỗi $f \in A$. Với $D(g) \subseteq D(f)$, phép thu hẹp là ánh xạ chính tắc $M_f \to M_g$.
2. Nó là duy nhất sai khác một đẳng cấu duy nhất của các $\mathcal{O}_X$-môđun, và đẳng cấu này là đồng nhất trên các tập $D(f)$.
3. Ta có $\Gamma(X, \widetilde{M}) = M$, và thớ của bó tại một điểm $\mathfrak{p}$ là $M_{\mathfrak{p}}$.
:::

::: proof
*Một bó trên cơ sở.* Các tập $D(f)$ là một cơ sở của $X$ đóng đối với giao hữu hạn. Nếu $D(g) \subseteq D(f)$ thì $f$ là phần tử khả nghịch trong $A_g$ (@lem:aff-basic-inclusion), nên có một ánh xạ chính tắc duy nhất $M_f \to M_g$ của các $A$-môđun. Với $D(f) = D(g)$ nó là một đẳng cấu, và ta có thể đặt $\widetilde{M}(D(f)) = M_f$. (Với @eq:aff-values, giá trị được định nghĩa mà không cần chọn $f$.) Cho $D(f)$ là hợp của $D(f_1), \dots, D(f_n)$. Ảnh của các $f_i$ sinh ra iđêan đơn vị của $A_f$. Vậy @thm:aff-exact cho vành $A_f$ và môđun $M_f$ chính là điều kiện bó cho phủ này. Mỗi $D(f)$ là tựa compact. Theo @prop:lrs-finite-covers, các phủ hữu hạn là đủ, nên ta có một bó trên cơ sở.

*Mở rộng.* Theo @thm:lrs-basis, nó mở rộng thành một bó trên $X$, duy nhất sai khác một đẳng cấu duy nhất, với thớ $\varinjlim_{f \notin \mathfrak{p}} M_f = M_{\mathfrak{p}}$. Với một tập mở $U$, một lát cắt trên $U$ là một họ các phần tử $m_f \in M_f$ cho các $D(f) \subseteq U$, tương thích với phép thu hẹp. Một hàm $a \in \mathcal{O}_X(U)$ nhân họ này với $a|_{D(f)} \in A_f$. Điều đó làm cho $\widetilde{M}$ thành một $\mathcal{O}_X$-môđun. Đẳng cấu của phần 2 là tuyến tính, vì nó tuyến tính trên các tập $D(f)$. Với $f = 1$ ta được $\Gamma(X, \widetilde{M}) = M$.
:::

::: lean thm:qcoh-tilde
:::

Ta gọi $\widetilde{M}$ là **bó liên kết với một môđun** $M$. Với $M = A$ nó là $\mathcal{O}_X$.

Trong @fig:qcoh-tilde có một ví dụ.

::: figure fig:qcoh-tilde {fig=g13-qcoh-tilde width=0.95}
Bó của môđun $M = k[t] \oplus k[t]/(t^2(t - 1))$ trên bốn tập mở cơ bản của đường thẳng. Đường thẳng dài là số hạng $k[t]$. Các dấu phía trên nó cho thấy số hạng thứ hai, một môđun có độ dài $2$ tại $t = 0$ và có độ dài $1$ tại $t = 1$. Một vòng tròn rỗng là một điểm không nằm trong tập mở. Giá trị của bó được ghi ở bên phải.
:::

::: example ex:qcoh-z12 (Bó của $\mathbb{Z}/12$)
Cho $\mathcal{F}$ là bó trên $\operatorname{Spec}\mathbb{Z}$ liên kết với $\mathbb{Z}/12$. Khi đó
$$ \mathcal{F}(D(2)) = (\mathbb{Z}/12)[1/2] = \mathbb{Z}/3, \qquad \mathcal{F}(D(3)) = \mathbb{Z}/4, \qquad \mathcal{F}(D(6)) = 0 . $$
Các thớ của bó là $\mathbb{Z}/4$ tại $(2)$, $\mathbb{Z}/3$ tại $(3)$ và $0$ tại mọi điểm khác. Sau khi lấy tích tensor với trường thặng dư, ta được $\mathbb{F}_2$ và $\mathbb{F}_3$. Vậy số chiều của thớ thặng dư là $1$ tại $(2)$ và tại $(3)$. Nó không nhìn thấy rằng thớ của bó tại $(2)$ có độ dài $2$ (@fig:qcoh-z12).
:::

::: figure fig:qcoh-z12 {fig=g13-qcoh-z12 width=0.9}
Bó của $\mathbb{Z}/12$ trên $\operatorname{Spec}\mathbb{Z}$. Số ô trên một số nguyên tố là độ dài của thớ của bó tại đó. Ô đậm là thớ thặng dư, một không gian vectơ trên trường thặng dư. Hàng bên dưới cho số chiều của nó. Vòng tròn rỗng là điểm tổng quát.
:::

::: example ex:qcoh-skyscraper (Các bó chọc trời)
Cho $x$ là một điểm đóng của $\operatorname{Spec} A$ với iđêan tối đại $\mathfrak{m}$. Bó của $A/\mathfrak{m}$ có thớ $(A/\mathfrak{m})_{\mathfrak{m}} = \kappa(x)$ tại $x$. Tại một điểm $\mathfrak{p}$ khác, có $f \in \mathfrak{m}$ không nằm trong $\mathfrak{p}$, nên thớ của bó là $0$. Trên $D(f)$ các lát cắt là $\kappa(x)$ nếu $x \in D(f)$, và là $0$ nếu không. Vậy $\widetilde{A/\mathfrak{m}}$ là bó chọc trời tại $x$ với giá trị $\kappa(x)$ (@ex:lrs-skyscraper).
:::

## Hàm tử

::: proposition prop:qcoh-tilde-functor (Các cấu xạ từ bó của một môđun)
Cho $X = \operatorname{Spec} A$, cho $M$ là một $A$-môđun và $\mathcal{F}$ là một $\mathcal{O}_X$-môđun bất kỳ. Ánh xạ
$$ \operatorname{Hom}_{\mathcal{O}_X}(\widetilde{M}, \mathcal{F}) \to \operatorname{Hom}_A(M, \Gamma(X, \mathcal{F})), \qquad \varphi \mapsto \varphi_X , $$ {#eq:qcoh-tilde-hom}
là song ánh. Nói riêng, $\operatorname{Hom}_{\mathcal{O}_X}(\widetilde{M}, \widetilde{N}) = \operatorname{Hom}_A(M, N)$ với các $A$-môđun $M$ và $N$.
:::

::: proof
Cho $u : M \to \Gamma(X, \mathcal{F})$ là tuyến tính. Trên $\mathcal{F}(D(f))$ hàm $f$ tác động như một song ánh. Vậy $u$ cho đúng một ánh xạ $A_f$-tuyến tính $M_f \to \mathcal{F}(D(f))$ với $m/f^n \mapsto f^{-n}\, u(m)|_{D(f)}$. Các ánh xạ này giao hoán với phép thu hẹp. Theo phần 3 của @thm:lrs-basis, chúng đến từ đúng một cấu xạ $\widetilde{M} \to \mathcal{F}$, và cấu xạ này là tuyến tính vì nó tuyến tính trên các tập $D(f)$.
:::

::: lean prop:qcoh-tilde-functor
:::

::: proposition prop:qcoh-tilde-rules (Các quy tắc cho bó của một môđun) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X = \operatorname{Spec} A$.

1. Một dãy $M \to N \to P$ các $A$-môđun là khớp đúng khi $\widetilde{M} \to \widetilde{N} \to \widetilde{P}$ là khớp.
2. Bó của $\bigoplus_i M_i$ là $\bigoplus_i \widetilde{M_i}$, và bó của $M \otimes_A N$ là $\widetilde{M} \otimes_{\mathcal{O}_X} \widetilde{N}$.
3. Cho $A \to B$ là một đồng cấu vành, và $f : \operatorname{Spec} B \to X$ là cấu xạ ứng với nó. Với một $B$-môđun $N$, bó $f_\ast\widetilde{N}$ là bó của $N$ xem như một $A$-môđun. Với một $A$-môđun $M$, bó $f^\ast\widetilde{M}$ là bó của $B \otimes_A M$.
:::

::: proof
1. Dãy các bó là khớp khi mọi dãy $M_{\mathfrak{p}} \to N_{\mathfrak{p}} \to P_{\mathfrak{p}}$ là khớp (@prop:qcoh-abelian). Nếu chúng khớp với mọi iđêan tối đại thì dãy các môđun là khớp, và khi đó tất cả chúng đều khớp (@prop:lclz-exact-local, @prop:injf-localization-exact).
2. Theo @eq:qcoh-tilde-hom, một cấu xạ từ bó của $\bigoplus_i M_i$ đến $\mathcal{F}$ là một họ các cấu xạ $\widetilde{M_i} \to \mathcal{F}$. Đó là tính chất phổ dụng của tổng trực tiếp. Với tích tensor, $m \otimes n \mapsto m \otimes n$ là một ánh xạ tuyến tính từ $M \otimes_A N$ đến $\Gamma(X, \widetilde{M} \otimes \widetilde{N})$, nên nó cho một cấu xạ của các bó. Trên các thớ của bó, nó là ánh xạ $(M \otimes_A N)_{\mathfrak{p}} \to M_{\mathfrak{p}} \otimes_{A_{\mathfrak{p}}} N_{\mathfrak{p}}$. Ánh xạ này là song ánh: theo @thm:injf-localization-tensor, cả hai vế là $A_{\mathfrak{p}} \otimes_A M \otimes_A N$.
3. Cho $a \in A$ có ảnh $b \in B$. Khi đó $f^{-1}(D(a)) = D(b)$, và $\Gamma(D(b), \widetilde{N}) = N_b = N_a$. Đó là khẳng định thứ nhất. Với mỗi $\mathcal{F}$ trên $\operatorname{Spec} B$ ta có
   $$ \begin{aligned} \operatorname{Hom}(f^\ast\widetilde{M}, \mathcal{F}) &= \operatorname{Hom}(\widetilde{M}, f_\ast\mathcal{F}) \\ &= \operatorname{Hom}_A(M, \Gamma(\operatorname{Spec} B, \mathcal{F})) = \operatorname{Hom}_B(B \otimes_A M, \Gamma(\operatorname{Spec} B, \mathcal{F})) , \end{aligned} $$
   theo @eq:qcoh-adjunction và @eq:qcoh-tilde-hom. Tập cuối cùng là $\operatorname{Hom}(\mathcal{F}', \mathcal{F})$ với bó $\mathcal{F}'$ của $B \otimes_A M$. Song ánh này tự nhiên theo $\mathcal{F}$, nên $f^\ast\widetilde{M} \cong \mathcal{F}'$.
:::

Phần 3 chứa phép thu hẹp lên một tập mở cơ bản: $\widetilde{M}|_{D(f)}$ là bó của $A_f$-môđun $M_f$.

::: proposition prop:qcoh-free-modules (Các môđun tự do địa phương) {lean="none: phát biểu dùng các bó tự do địa phương, mà thư viện này chưa phát biểu"}
Cho $M$ là một $A$-môđun trình bày hữu hạn. Bó $\widetilde{M}$ là tự do địa phương đúng khi $M$ là tự do địa phương theo nghĩa của A7, tức là khi $M_{\mathfrak{p}}$ là một $A_{\mathfrak{p}}$-môđun tự do với mỗi iđêan nguyên tố $\mathfrak{p}$.
:::

::: proof
Nếu $\widetilde{M}$ là tự do địa phương thì các thớ của nó là tự do. Ngược lại, cho $M_{\mathfrak{p}}$ là tự do. Nó hữu hạn sinh, nên nó có một cơ sở hữu hạn, và ta có thể chọn cơ sở này từ ảnh của $M$. Điều này cho $u : A^r \to M$ với $u_{\mathfrak{p}}$ là song ánh. Môđun $M$ có hữu hạn phần tử sinh và hữu hạn hệ thức. Vậy nghịch đảo của $u_{\mathfrak{p}}$ chỉ cần hữu hạn mẫu số, và nó đến từ một ánh xạ tuyến tính $v : M_f \to A_f^r$ với một $f \notin \mathfrak{p}$. Các đẳng thức $u_f v = 1$ và $v u_f = 1$ đúng trên $A_{\mathfrak{p}}$. Đó là các đẳng thức giữa ảnh của hữu hạn phần tử sinh, nên chúng đúng sau khi ta nghịch đảo thêm một $g \notin \mathfrak{p}$. Vậy $\widetilde{M}$ là tự do trên $D(fg)$.
:::

::: check chk:qcoh-tilde
1. Cho $M = k[t]/(t^3)$ trên đường thẳng. Tìm các lát cắt của $\widetilde{M}$ trên $D(t)$ và trên $D(t - 1)$, và tìm các thớ của bó.
2. Cho $K$ là trường các thương của một miền nguyên $A$. Tìm các lát cắt của $\widetilde{K}$ trên mỗi $D(f)$ khác rỗng và tìm mọi thớ của bó. Bó $\widetilde{K}$ có phải là một bó hằng không?
3. Cho $U$ là mặt phẳng bỏ đi gốc tọa độ trong $X = \mathbb{A}^2_k$, và $M = k[x, y]$. Tính $\Gamma(U, \widetilde{M})$. Vì sao @thm:qcoh-tilde không nói rằng $\Gamma(U, \widetilde{M}) = M_f$ với một $f$ nào đó?
4. Tính $f_\ast \mathcal{O}$ và $f^\ast$ của bó của $\mathbb{Z}/6$ với $f : \operatorname{Spec}\mathbb{Z}[1/2] \to \operatorname{Spec}\mathbb{Z}$.
:::
