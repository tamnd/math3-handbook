---
title: "Môđun cảm sinh và định lý cơ sở chuẩn tắc"
source: content/T6-class-field-theory/01-tate-cohomology/04-tcoh-induced.md
source_hash: "4c04268d"
translator: agent
reviewed_by: ""
---

Một số môđun có mọi nhóm Tate bằng $0$. Chúng là công cụ của mục này. Với chúng, ta chuyển một nhóm Tate lên hoặc xuống một bậc, và ta thấy rằng $\lvert G \rvert$ triệt tiêu mọi nhóm Tate. Trường $L$ của một mở rộng Galois $L/K$ là một môđun như vậy, nhờ **định lý cơ sở chuẩn tắc**.

Trong mục này $G$ là một nhóm hữu hạn, và $\otimes$ nghĩa là $\otimes_{\mathbb{Z}}$. Với hai $G$-môđun $A$ và $M$, nhóm $A \otimes M$ là một $G$-môđun với tác động chéo $g(a \otimes m) = ga \otimes gm$. Môđun $I_G$ là tự do như một nhóm abel, trên các phần tử $g - 1$ với $g \neq 1$.

## Môđun cảm sinh

::: definition def:tcoh-induced (Môđun cảm sinh) {lean="none: Mathlib có biểu diễn cảm sinh tổng quát Rep.ind; trường hợp riêng này trên nhóm con tầm thường không có tên ở đó"}
Cho $A$ là một nhóm abel. Nhóm $\mathbb{Z}[G] \otimes A$ là một $G$-môđun với tác động $g(x \otimes a) = gx \otimes a$, tức là $G$ chỉ tác động lên $\mathbb{Z}[G]$. Một $G$-môđun là *cảm sinh* khi nó đẳng cấu với một môđun như vậy.
:::

Đây là môđun $\operatorname{Ind}_1^G A$ của [[induced-module]] (@def:hadj-induced-module), với nhóm con tầm thường thay cho $H$ và $\mathbb{Z}$ thay cho trường $k$. Mỗi phần tử của $\mathbb{Z}[G] \otimes A$ có một dạng duy nhất $\sum_{g} g \otimes a_g$ với $a_g \in A$. Cho $\pi\colon \mathbb{Z}[G] \otimes A \to A$ là hệ số của $1$, tức là $\pi(\sum_g g \otimes a_g) = a_1$. Nó là một đồng cấu của các nhóm abel, và $\pi(k^{-1}x)$ là hệ số của $k$ trong $x$.

::: lemma lem:tcoh-diagonal (Tác động chéo cho một môđun cảm sinh) {lean="none: Mathlib không có phát biểu rằng tích tensor này của các biểu diễn là cảm sinh"}
Cho $M$ là một $G$-môđun, và cho $M_0$ là nhóm abel $M$ không có tác động. Ánh xạ $\varphi(h \otimes m) = h \otimes h^{-1}m$ với $h \in G$ là một đẳng cấu của các $G$-môđun từ $\mathbb{Z}[G] \otimes M$, với tác động chéo, lên môđun cảm sinh $\mathbb{Z}[G] \otimes M_0$.
:::

::: proof
Các phần tử $h \otimes m$ với $h \in G$ sinh ra $\mathbb{Z}[G] \otimes M$, và $\varphi$ cộng tính theo $m$, nên $\varphi$ là một đồng cấu của các nhóm abel được định nghĩa tốt. Ánh xạ $h \otimes m \mapsto h \otimes hm$ là nghịch đảo của nó. Với $g \in G$ ta được $\varphi(g(h \otimes m)) = \varphi(gh \otimes gm) = gh \otimes (gh)^{-1}gm = gh \otimes h^{-1}m = g\,\varphi(h \otimes m)$.
:::

Một môđun cảm sinh đối với $G$ cũng là cảm sinh đối với mỗi nhóm con $H$. Chọn một tập $T$ các đại diện của các lớp kề phải, tức là $G = \bigsqcup_{t \in T} Ht$. Khi đó $\mathbb{Z}[G] = \bigoplus_{t \in T} \mathbb{Z}[H]t$ như các $\mathbb{Z}[H]$-môđun trái. Vậy
$$ \mathbb{Z}[G] \otimes A = \bigoplus_{t \in T} \mathbb{Z}[H]t \otimes A \cong \mathbb{Z}[H] \otimes A^{T} $$ {#eq:tcoh-induced-restrict}
như các $H$-môđun, trong đó $A^T$ là tổng trực tiếp của các bản sao của $A$ được đánh chỉ số bởi $T$. Cùng phép phân tích đó cho thấy một $G$-môđun tự do có hạng hữu hạn là tự do có hạng hữu hạn trên $H$. Vậy một giải thức đầy đủ $X$ của $G$ cũng là một giải thức đầy đủ của $H$, với cùng $\varepsilon$ và $\eta$. Từ đây ta dùng nó để tính $\widehat{H}^q(H, M)$, và @prop:tcoh-independent cho phép điều này.

::: proposition prop:tcoh-induced-trivial (Môđun cảm sinh không có đối đồng điều Tate) {lean="none: Mathlib không có đối đồng điều Tate của môđun cảm sinh; groupCohomology.coindIso là bổ đề Shapiro cho đối đồng điều thông thường"}
Cho $M$ là một $G$-môđun cảm sinh. Khi đó $\widehat{H}^q(H, M) = 0$ với mọi $q \in \mathbb{Z}$ và mọi nhóm con $H$ của $G$.
:::

::: proof
Theo @eq:tcoh-induced-restrict, chỉ cần lấy $H = G$ và $M = \mathbb{Z}[G] \otimes A$. Cho $X$ là một giải thức đầy đủ của $G$.

*Bước 1.* Với một $G$-môđun $F$, ánh xạ $f \mapsto \pi f$ là một đẳng cấu $\operatorname{Hom}_G(F, M) \cong \operatorname{Hom}_{\mathbb{Z}}(F, A)$. Nghịch đảo của nó gửi $u$ đến
$$ f_u(x) = \sum_{g \in G} g \otimes u(g^{-1}x) . $$
Ánh xạ $f_u$ là $G$-tuyến tính: $f_u(kx) = \sum_g g \otimes u(g^{-1}kx)$, và với $g = kg'$ tổng này là $k f_u(x)$. Ta có $\pi f_u = u$, vì chỉ $g = 1$ cho một số hạng tại $1$. Ngược lại, hệ số của $g$ trong $f(x)$ là $\pi(g^{-1}f(x)) = \pi f(g^{-1}x)$, nên $f = f_{\pi f}$. Đẳng cấu này tự nhiên theo $F$, nên nó cho một đẳng cấu phức $\operatorname{Hom}_G(X, M) \cong \operatorname{Hom}_{\mathbb{Z}}(X, A)$.

*Bước 2.* Phức $X$ co rút được trên $\mathbb{Z}$. Cho $B_q = \operatorname{im} \partial_{q+1} \subseteq X_q$. Theo tính khớp, $B_q = \ker \partial_q$. Nhóm $B_{q-1}$ là một nhóm con của nhóm abel tự do hữu hạn sinh $X_{q-1}$, nên nó là tự do, và toàn ánh $\partial_q\colon X_q \to B_{q-1}$ có một lát cắt. Vậy $X_q = B_q \oplus C_q$, trong đó $\partial_q$ ánh xạ $C_q$ đẳng cấu lên $B_{q-1}$. Định nghĩa $s_{q-1}\colon X_{q-1} \to X_q$ là nghịch đảo của $\partial_q|_{C_q}$ trên $B_{q-1}$ và bằng $0$ trên $C_{q-1}$. Với $b \in B_q$ ta được $\partial s(b) + s\partial(b) = b + 0$, và với $c \in C_q$ ta được $\partial s(c) + s\partial(c) = 0 + c$. Vậy $\partial s + s\partial$ là ánh xạ đồng nhất.

*Bước 3.* Hàm tử cộng tính $\operatorname{Hom}_{\mathbb{Z}}(-, A)$ giữ đồng luân này (@prop:chcx-additive-homotopy). Vậy ánh xạ đồng nhất của phức $\operatorname{Hom}_{\mathbb{Z}}(X, A)$ đồng luân với $0$, và mọi nhóm đối đồng điều của phức này bằng $0$. Theo Bước 1, điều này cũng đúng với $\operatorname{Hom}_G(X, M)$.
:::

Phần 1 của @prop:tcoh-agree cho lại sự kiện cũ rằng các môđun cảm sinh có $H^q = 0$ với $q \geq 1$. Phần 2 cho lại sự kiện cũ rằng $H_q = 0$ với $q \geq 1$ (@thm:grco-shapiro với $H = 1$). Các sự kiện mới là $\widehat{H}^0 = 0$ và $\widehat{H}^{-1} = 0$.

## Dịch chuyển số chiều

Ánh xạ bổ sung cho dãy khớp $0 \to I_G \to \mathbb{Z}[G] \xrightarrow{\varepsilon} \mathbb{Z} \to 0$. Ánh xạ $\mathbb{Z} \to \mathbb{Z}[G]$, $1 \mapsto N_G$, là đơn ánh và $G$-tuyến tính, vì $gN_G = N_G$. Đối hạt nhân của nó là
$$ J_G = \mathbb{Z}[G]/\mathbb{Z}N_G . $$ {#eq:tcoh-jg}
Các phần tử $g \neq 1$ và $N_G$ tạo thành một cơ sở của nhóm abel $\mathbb{Z}[G]$. Vậy $J_G$ là tự do như một nhóm abel, trên ảnh của các $g \neq 1$. Cả hai dãy chẻ ra trên $\mathbb{Z}$, vì $\mathbb{Z}$ và $J_G$ là tự do.

::: proposition prop:tcoh-shift (Dịch chuyển số chiều) {lean="none: Mathlib có dãy khớp dài TateCohomology.δ, nhưng không có phép dịch chuyển số chiều cho các nhóm Tate"}
Cho $M$ là một $G$-môđun, và cho $H$ là một nhóm con của $G$. Với mọi $q \in \mathbb{Z}$, các đồng cấu nối của dãy khớp dài là các đẳng cấu
$$ \widehat{H}^q(H, M) \xrightarrow{\ \cong\ } \widehat{H}^{q+1}(H, I_G \otimes M) , \qquad \widehat{H}^q(H, J_G \otimes M) \xrightarrow{\ \cong\ } \widehat{H}^{q+1}(H, M) . $$ {#eq:tcoh-shift}
Chúng tự nhiên theo $M$.
:::

::: proof
Các dãy $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ và $0 \to \mathbb{Z} \to \mathbb{Z}[G] \to J_G \to 0$ chẻ ra trên $\mathbb{Z}$, nên chúng vẫn khớp sau khi lấy $\otimes M$. Với $\mathbb{Z} \otimes M = M$, điều này cho các dãy khớp các $G$-môđun
$$ 0 \to I_G \otimes M \to \mathbb{Z}[G] \otimes M \to M \to 0 , \qquad 0 \to M \to \mathbb{Z}[G] \otimes M \to J_G \otimes M \to 0 . $$
Hai dãy này có trong @fig:tcoh-shift. Theo @lem:tcoh-diagonal, số hạng ở giữa là cảm sinh, nên theo @prop:tcoh-induced-trivial mọi nhóm Tate của nó trên $H$ bằng $0$. Trong dãy khớp dài @thm:tcoh-long-exact của $H$, mỗi đồng cấu nối nằm giữa hai nhóm bằng $0$, nên nó là một đẳng cấu. Một đồng cấu $M \to M'$ cho các cấu xạ giữa các dãy này, nên phần tính tự nhiên của @thm:tcoh-long-exact cho tính tự nhiên.
:::

::: figure fig:tcoh-shift {fig=t6-tcoh-shift width=0.95}
Hai dãy của phép dịch chuyển số chiều. Trong cả hai hàng, số hạng ở giữa trở thành cảm sinh sau khi lấy $\otimes M$, nên nó không có nhóm Tate khác $0$. Hàng thứ nhất chuyển lên một bậc, và hàng thứ hai chuyển xuống một bậc.
:::

Nếu ta áp dụng @eq:tcoh-shift $k$ lần, ta được
$$ \widehat{H}^q(H, M) \cong \widehat{H}^{q+k}(H, I_G^{\otimes k} \otimes M) \cong \widehat{H}^{q-k}(H, J_G^{\otimes k} \otimes M) \qquad (k \geq 0) . $$ {#eq:tcoh-shift-k}
Vậy mỗi nhóm Tate là một nhóm Tate bậc $0$ của một môđun khác, với $J_G^{\otimes q} \otimes M$ khi $q \geq 0$ và $I_G^{\otimes (-q)} \otimes M$ khi $q < 0$. Một khẳng định đúng ở bậc $0$ với mọi môđun, và được giữ qua các đẳng cấu, thì đúng ở mọi bậc.

::: corollary cor:tcoh-killed (Cấp của nhóm triệt tiêu các nhóm Tate) {lean="none: Mathlib không có đối đồng điều Tate ở các bậc âm với phát biểu này"}
Cho $M$ là một $G$-môđun và $H$ là một nhóm con của $G$. Khi đó $\lvert H \rvert \, x = 0$ với mỗi $x \in \widehat{H}^q(H, M)$ và mỗi $q \in \mathbb{Z}$.
:::

::: proof
Với $q = 0$ và một môđun $M'$: nếu $m \in M'^H$, thì $hm = m$ với mọi $h \in H$, nên $\lvert H \rvert\, m = N_H m \in N_H M'$. Vậy $\lvert H \rvert$ triệt tiêu $M'^H/N_HM'$. Với các $q$ khác, dùng @eq:tcoh-shift-k với môđun $M' = J_G^{\otimes q} \otimes M$ hoặc $M' = I_G^{\otimes (-q)} \otimes M$.
:::

## Định lý cơ sở chuẩn tắc

Cho $L/K$ là một mở rộng Galois hữu hạn có nhóm $G$ và bậc $n$. Một *cơ sở chuẩn tắc* của $L/K$ là một cơ sở có dạng $(\sigma\theta)_{\sigma \in G}$ với một $\theta \in L$. Nếu có một $\theta$ như vậy, thì $\sum_\sigma a_\sigma \sigma \mapsto \sum_\sigma a_\sigma \sigma(\theta)$ là một đẳng cấu $K[G] \cong L$ của các $K[G]$-môđun. Chứng minh cho một trường vô hạn $K$ cần một bổ đề về đa thức.

::: lemma lem:tcoh-nonzero-value (Một đa thức khác 0 có một giá trị khác 0) {lean="none: bổ đề này gần với MvPolynomial.funext_set với các tập con vô hạn, với các điểm lấy trong một trường con"}
Cho $K \subseteq L$ là các trường, với $K$ vô hạn, và cho $F \in L[T_1, \dots, T_n]$ là một đa thức khác $0$. Khi đó có $a \in K^n$ với $F(a) \neq 0$.
:::

::: proof
Ta quy nạp theo $n$. Với $n = 1$, đa thức $F$ có nhiều nhất $\deg F$ nghiệm trong $L$, và $K$ là vô hạn, nên có một $a \in K$ không phải là nghiệm. Với $n > 1$, viết $F = \sum_i F_i T_n^i$ với $F_i \in L[T_1, \dots, T_{n-1}]$. Có một $F_i$ khác $0$. Theo giả thiết quy nạp, có $a' \in K^{n-1}$ với $F_i(a') \neq 0$. Khi đó $F(a', T_n)$ là một đa thức một biến khác $0$, và trường hợp $n = 1$ cho $a_n \in K$ với $F(a', a_n) \neq 0$.
:::

::: theorem thm:tcoh-normal-basis (Định lý cơ sở chuẩn tắc) {lean="none: Mathlib không có định lý cơ sở chuẩn tắc"}
Cho $L/K$ là một mở rộng Galois hữu hạn có nhóm $G$. Khi đó $L/K$ có một cơ sở chuẩn tắc. Vậy $L \cong K[G]$ như các $K[G]$-môđun.
:::

::: proof
Kế hoạch trong bốn dòng:

1. Ta muốn có $\theta \in L$ sao cho $n$ phần tử $\sigma\theta$ độc lập tuyến tính trên $K$.
2. Với $K$ hữu hạn, $G$ là cyclic, và theo định lý Dedekind, đa thức tối tiểu của một phần tử sinh, như một ánh xạ $K$-tuyến tính của $L$, là $x^n - 1$.
3. Vậy nó bằng đa thức đặc trưng, $L$ là một $K[x]$-môđun cyclic, và một phần tử sinh là $\theta$.
4. Với $K$ vô hạn, định thức $\det(\sigma_i^{-1}\sigma_j\theta)$ là một đa thức khác $0$ theo các tọa độ của $\theta$, nên @lem:tcoh-nonzero-value cho $\theta$.

*$K$ hữu hạn.* Cho $K = \mathbb{F}_q$. Khi đó $L = \mathbb{F}_{q^n}$, và $G$ là cyclic cấp $n$, sinh bởi $\varphi(x) = x^q$ (@thm:ffld-galois-cyclic). Các ánh xạ $1, \varphi, \dots, \varphi^{n-1}$ là các đặc trưng phân biệt $L^\times \to L^\times$. Theo định lý Dedekind (@thm:ftgt-dedekind), không có hệ thức $\sum_{i < n} c_i \varphi^i = 0$ nào với $c_i \in K$, trừ khi mọi $c_i = 0$. Vậy không có đa thức khác $0$ nào bậc nhỏ hơn $n$ trong $K[x]$ triệt tiêu ánh xạ $K$-tuyến tính $\varphi$. Vì $\varphi^n = 1$, đa thức tối tiểu của nó là $x^n - 1$. Đa thức đặc trưng của $\varphi$ là monic bậc $n$, và đa thức tối tiểu chia hết nó, nên hai đa thức bằng nhau. Lấy một cơ sở của $L$ trên $K$ và cho $A$ là ma trận của $\varphi$. Theo @cor:canf-char-min, $K[x]$-môđun $L$, với $x$ tác động như $\varphi$, là cyclic. Vậy có $\theta \in L$ với $L = K[x]\theta$. Vì $\varphi^n = 1$, các phần tử $\theta, \varphi\theta, \dots, \varphi^{n-1}\theta$ sinh ra $L$. Chúng là $n$ phần tử của một không gian có số chiều $n$, nên chúng tạo thành một cơ sở.

*$K$ vô hạn.* Cho $e_1, \dots, e_n$ là một cơ sở của $L$ trên $K$, và cho $G = \{\sigma_1, \dots, \sigma_n\}$. Trước hết, nếu $\theta \in L$ và $\det(\sigma_i^{-1}\sigma_j\theta)_{i,j} \neq 0$, thì các $\sigma_j\theta$ là độc lập. Thật vậy, nếu $\sum_j c_j\sigma_j\theta = 0$ với $c_j \in K$, ta áp dụng $\sigma_i^{-1}$ và được $\sum_j c_j \sigma_i^{-1}\sigma_j\theta = 0$ với mỗi $i$. Vậy vectơ $c$ nằm trong hạt nhân của ma trận, và $c = 0$.

Cho $T_1, \dots, T_n$ là các biến, và đặt
$$ F(T) = \det\Bigl( \sum_{k=1}^{n} T_k\, \sigma_i^{-1}\sigma_j(e_k) \Bigr)_{i,j} \in L[T_1, \dots, T_n] . $$
Với $\theta = \sum_k a_k e_k$ và $a \in K^n$ ta được $F(a) = \det(\sigma_i^{-1}\sigma_j\theta)$, vì mỗi $\sigma$ là $K$-tuyến tính. Theo @lem:tcoh-nonzero-value, chỉ cần chỉ ra rằng $F \neq 0$.

Với $g \in G$ đặt $Y_g = \sum_k T_k\, g(e_k)$. Ma trận $(g(e_k))_{g,k}$ khả nghịch trên $L$. Thật vậy, nếu $\sum_g c_g\, g(e_k) = 0$ với mọi $k$, với $c_g \in L$, thì $\sum_g c_g\, g = 0$ trên $L$, nên $c = 0$ theo định lý Dedekind. Vậy $T \mapsto Y$ là một phép đổi biến tuyến tính khả nghịch trên $L$, và nó ánh xạ các đa thức khác $0$ thành các đa thức khác $0$. Theo các biến mới, $F$ trở thành $D(Y) = \det(Y_{\sigma_i^{-1}\sigma_j})_{i,j}$. Tại điểm có $Y_1 = 1$ và $Y_g = 0$ với $g \neq 1$, ma trận là ma trận đơn vị, vì $\sigma_i^{-1}\sigma_j = 1$ khi và chỉ khi $i = j$. Vậy $D \neq 0$, và $F \neq 0$.
:::

::: example ex:tcoh-normal-basis-zeta (Một cơ sở chuẩn tắc của trường chia đường tròn thứ năm)
Cho $\zeta = e^{2\pi i/5}$ và $L = \mathbb{Q}(\zeta)$, với cơ sở $1, \zeta, \zeta^2, \zeta^3$ trên $\mathbb{Q}$ và $\zeta^4 = -1 - \zeta - \zeta^2 - \zeta^3$. Nhóm $G$ có bốn phần tử $\zeta \mapsto \zeta^a$ với $a = 1, 2, 3, 4$. Với $\theta = \zeta$, các liên hợp $\zeta, \zeta^2, \zeta^3, \zeta^4$ có các cột tọa độ
$$ \begin{pmatrix} 0 & 0 & 0 & -1 \\ 1 & 0 & 0 & -1 \\ 0 & 1 & 0 & -1 \\ 0 & 0 & 1 & -1 \end{pmatrix} . $$
Đây là ma trận đồng hành của $x^4 + x^3 + x^2 + x + 1$, và định thức của nó là $(-1)^4 \cdot 1 = 1$. Vậy $\zeta$ cho một cơ sở chuẩn tắc, và thậm chí một cơ sở của $\mathbb{Z}[\zeta]$ trên $\mathbb{Z}$. Phần tử $\theta = 1$ không thỏa mãn, vì mọi liên hợp của nó đều là $1$. Chương trình của Mục 9 cho định thức $-3$ với $\theta = 1 + \zeta$: một cơ sở chuẩn tắc trên $\mathbb{Q}$, nhưng không phải một cơ sở của $\mathbb{Z}[\zeta]$.
:::

::: example ex:tcoh-normal-basis-f8 (Một cơ sở chuẩn tắc của trường tám phần tử)
Cho $L = \mathbb{F}_8 = \mathbb{F}_2[a]$ với $a^3 = a + 1$, và $\varphi(x) = x^2$. Khi đó $\varphi(a) = a^2$ và $\varphi^2(a) = a^4 = a^2 + a$. Với $\theta = a$, tổng $a + a^2 + (a^2 + a)$ bằng $0$, nên $\theta = a$ không thỏa mãn. Với $\theta = a + 1$, các liên hợp là $a + 1$, $a^2 + 1$ và $a^2 + a + 1$. Trong cơ sở $1, a, a^2$, các tọa độ của chúng là $(1, 1, 0)$, $(1, 0, 1)$ và $(1, 1, 1)$, và định thức là $-1 = 1$ trong $\mathbb{F}_2$. Vậy $a + 1$ cho một cơ sở chuẩn tắc. Chương trình của Mục 9 tìm ra rằng ba phần tử này là các phần tử chuẩn tắc duy nhất trong $\mathbb{F}_8$.
:::

::: corollary cor:tcoh-additive (Nhóm cộng của một mở rộng Galois) {lean="none: Mathlib không có định lý cơ sở chuẩn tắc và không có đối đồng điều Tate của môđun cảm sinh"}
Cho $L/K$ là một mở rộng Galois hữu hạn có nhóm $G$. Khi đó $\widehat{H}^q(H, L) = 0$ với mọi $q \in \mathbb{Z}$ và mọi nhóm con $H$ của $G$.
:::

::: proof
Theo @thm:tcoh-normal-basis, $L \cong K[G] = \mathbb{Z}[G] \otimes K$ như các $G$-môđun, với $G$ chỉ tác động lên $\mathbb{Z}[G]$. Vậy $L$ là cảm sinh, và @prop:tcoh-induced-trivial áp dụng được.
:::

Với $q \geq 1$ và $H = G$, đây là @thm:grco-additive. Ở bậc $0$, nó nói rằng vết $L \to K$ là toàn ánh. Ở bậc $-1$, nó nói rằng mỗi phần tử có vết $0$ nằm trong $I_GL$. Với $G$ cyclic có phần tử sinh $\sigma$, điều này nghĩa là phần tử đó có dạng $\sigma(y) - y$.

::: check chk:tcoh-induced
1. Cho $G$ có cấp $2$. Chỉ ra rằng $I_G \cong \mathbb{Z}^-$, và dùng @prop:tcoh-shift để tìm $\widehat{H}^1(G, \mathbb{Z}^-)$ và $\widehat{H}^{-1}(G, \mathbb{Z}^-)$.
2. Cho $(\sigma\theta)_{\sigma \in G}$ là một cơ sở chuẩn tắc của $L/K$. Chỉ ra rằng vết của $\theta$ khác $0$.
3. Cho $\mathbb{F}_4 = \mathbb{F}_2[\omega]$ với $\omega^2 = \omega + 1$. Tìm mọi $\theta \in \mathbb{F}_4$ cho một cơ sở chuẩn tắc trên $\mathbb{F}_2$.
:::
