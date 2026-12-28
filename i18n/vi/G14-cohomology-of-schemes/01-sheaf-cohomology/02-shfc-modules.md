---
title: "Môđun nội xạ trên một không gian vành"
source: content/G14-cohomology-of-schemes/01-sheaf-cohomology/02-shfc-modules.md
source_hash: "b8666360"
translator: agent
reviewed_by: ""
---

A10 làm việc với các bó nhóm abel. Trên một lược đồ $X$, các bó của ta là các môđun trên $\mathcal{O}_X$, và ta muốn $H^i(X, \mathcal{F})$ là một môđun trên vành các hàm trên $X$. Trong mục này $(X, \mathcal{O}_X)$ là một [[ringed-space|không gian vành]] bất kỳ với một bó vành giao hoán. Các bó nhóm abel là trường hợp $\mathcal{O}_X$ là bó hằng $\underline{\mathbb{Z}}$. Với một tập mở $U$, ta viết $\mathcal{O}_U = \mathcal{O}_X|_U$.

## Thác triển bởi 0

Một lát cắt của một bó trên một tập mở $U$ không nhất thiết thác triển được lên $X$. Nhưng ta có thể tạo ra một bó mới mà đối với nó chỉ có $U$ là đáng kể.

::: definition def:shfc-extension-zero (Thác triển bởi 0) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $j : U \to X$ là phép bao hàm của một tập mở và $\mathcal{F}$ là một $\mathcal{O}_U$-môđun. Bó **thác triển bởi 0** $j_!\mathcal{F}$ là bó hóa của tiền bó $P$ trên $X$ với
$$ P(V) = \mathcal{F}(V) \ \text{ nếu } V \subseteq U, \qquad P(V) = 0 \ \text{ nếu } V \not\subseteq U . $$ {#eq:shfc-extension-zero}
Các ánh xạ thu hẹp là các ánh xạ thu hẹp của $\mathcal{F}$ bên trong $U$, và là $0$ trong các trường hợp khác.
:::

Mỗi $P(V)$ là một môđun trên $\mathcal{O}_X(V)$, nên $j_!\mathcal{F}$ là một $\mathcal{O}_X$-môđun. Tập rỗng là tập con của $U$, và $P(\varnothing) = \mathcal{F}(\varnothing) = 0$. Với $U = \varnothing$, ta được $j_!\mathcal{F} = 0$. *Giá của một lát cắt* $s \in \mathcal{F}(W)$ là tập $\operatorname{Supp} s$ gồm các điểm $x \in W$ có $s_x \neq 0$. Tập này đóng trong $W$.

::: proposition prop:shfc-extension-zero (Các quy tắc của thác triển bởi 0) {lean="none: phát biểu dùng thác triển bởi 0, mà thư viện này chưa phát biểu"}
Cho $j : U \to X$ là phép bao hàm của một tập mở, $\mathcal{F}$ là một $\mathcal{O}_U$-môđun và $\mathcal{G}$ là một $\mathcal{O}_X$-môđun.

1. Thớ của bó $j_!\mathcal{F}$ tại $x$ là $\mathcal{F}_x$ với $x \in U$, và là $0$ với $x \notin U$. Hơn nữa $(j_!\mathcal{F})|_U = \mathcal{F}$.
2. Với mỗi tập mở $V$, nhóm $(j_!\mathcal{F})(V)$ là nhóm các lát cắt $s \in \mathcal{F}(U \cap V)$ có giá đóng trong $V$.
3. Ánh xạ $\operatorname{Hom}_{\mathcal{O}_X}(j_!\mathcal{O}_U, \mathcal{G}) \to \mathcal{G}(U)$, $\varphi \mapsto \varphi(1)$, là một song ánh. Ở đây $1$ là lát cắt $1 \in \mathcal{O}_U(U) = (j_!\mathcal{O}_U)(U)$.
4. Cho $i : Z \to X$ là phép bao hàm của phần bù của $U$, và $\mathcal{G}|_Z = i^{-1}\mathcal{G}$. Dãy các bó
$$ 0 \to j_!(\mathcal{G}|_U) \to \mathcal{G} \to i_\ast(\mathcal{G}|_Z) \to 0 $$ {#eq:shfc-open-closed}
là khớp.
:::

::: proof

1. Phép bó hóa không thay đổi các thớ của bó. Với $x \in U$, để tính thớ của $P$ chỉ cần dùng các tập mở $V \subseteq U$ có $x \in V$, và thớ đó là $\mathcal{F}_x$. Nếu $x \notin U$ thì không có tập mở nào quanh $x$ là tập con của $U$, và $P_x = 0$. Trên các tập con mở của $U$, tiền bó $P$ đã là bó $\mathcal{F}$.
2. Gọi $Q(V)$ là nhóm trong phát biểu. Điều kiện về giá có thể được kiểm tra trên một phủ mở của $V$. Vậy $Q$ là một bó con của $V \mapsto \mathcal{F}(U \cap V)$. Với $V \subseteq U$, ta có $Q(V) = \mathcal{F}(V)$. Vậy có một cấu xạ $P \to Q$, và cấu xạ này là một đẳng cấu trên các thớ tại các điểm của $U$. Cho $x \notin U$ và $s \in Q(V)$ với $x \in V$. Tập $S = \operatorname{Supp} s$ đóng trong $V$ và không chứa $x$. Thu hẹp của $s$ lên $V \setminus S$ bằng $0$, nên mầm của $s$ tại $x$ bằng $0$. Do đó $Q_x = 0 = P_x$. Cấu xạ $j_!\mathcal{F} \to Q$ là một đẳng cấu trên mọi thớ, nên nó là một đẳng cấu (@thm:shv-stalks-iso).
3. Một cấu xạ từ $j_!\mathcal{O}_U$ đến bó $\mathcal{G}$ là một cấu xạ tiền bó từ $P$ đến $\mathcal{G}$. Cấu xạ này tuyến tính trên $P(U) = \mathcal{O}_U(U)$, nên trên mỗi $V \subseteq U$ nó được xác định bởi ảnh $s$ của $1$, theo công thức $a \mapsto a\,s|_V$. Với $V \not\subseteq U$ thì không có gì để chọn. Ngược lại, mỗi $s \in \mathcal{G}(U)$ cho ta một cấu xạ theo công thức này.
4. Ánh xạ đầu tiên gửi một lát cắt có giá đóng đến thác triển bởi $0$ của lát cắt đó. Ta kiểm tra trên các thớ. Tại $x \in U$, dãy là $0 \to \mathcal{G}_x \to \mathcal{G}_x \to 0 \to 0$, và tại $x \in Z$, dãy là $0 \to 0 \to \mathcal{G}_x \to \mathcal{G}_x \to 0$.
:::

Phần 2 được minh họa trong @fig:shfc-flasque. Ở hình bên trái, $V$ được phủ bởi $U \cap V$ và tập mở $V \setminus \operatorname{Supp} s$, nên có thể thác triển lát cắt bằng giá trị $0$.

::: figure fig:shfc-flasque {fig=g14-shfc-flasque width=0.95}
Hai tập mở $U$ và $V$, với một lát cắt $s$ của một bó trên $U \cap V$. Tập được tô đậm là giá của $s$. Trái: giá đóng trong $V$, và $s$ là một lát cắt của $j_!\mathcal{F}$ trên $V$. Phải: giá chạm đến biên của $U$ bên trong $V$. Giá này không đóng trong $V$, và $s$ không phải là một lát cắt như vậy.
:::

Theo phần 3, cho một lát cắt $s \in \mathcal{G}(U)$ cũng chính là cho một cấu xạ $j_!\mathcal{O}_U \to \mathcal{G}$. Vậy các bó $j_!\mathcal{O}_U$, với mọi $U$, đảm nhận công việc mà môđun tự do $R$ đảm nhận đối với các $R$-môđun. Với mỗi $\mathcal{G}$, tổng của các cấu xạ này trên mọi cặp $(U, s)$ có $s \in \mathcal{G}(U)$ là một toàn cấu $\bigoplus j_!\mathcal{O}_U \to \mathcal{G}$.

::: example ex:shfc-two-point (Một không gian có hai điểm)
Cho $X = \{\eta, s\}$ với các tập mở $\varnothing$, $\{\eta\}$ và $X$. Đây là không gian của $\operatorname{Spec}$ của một vành định giá rời rạc. Một bó nhóm abel trên $X$ là một đồng cấu $A_s \to A_\eta$, trong đó $A_s = \mathcal{F}(X)$ và $A_\eta = \mathcal{F}(\{\eta\})$. Với $U = \{\eta\}$ và một nhóm $A$ trên $U$, bó $j_!A$ là $0 \to A$.

Nhóm các lát cắt toàn cục là thớ của bó tại $s$. Vậy $\Gamma(X, -)$ là khớp, và $H^i(X, \mathcal{F}) = 0$ với mọi $\mathcal{F}$ và mọi $i > 0$ (@ex:drvf-one-point). Một bó là [[flasque-sheaf|nhão]] khi và chỉ khi $A_s \to A_\eta$ là toàn ánh. Vậy bó $j_!A$ với $A \neq 0$ là acyclic đối với $\Gamma(X, -)$ và không nhão. Một giải thức nhão của bó này là
$$ 0 \to (0 \to A) \to (A \xrightarrow{1} A) \to (A \to 0) \to 0 . $$ {#eq:shfc-two-point-resolution}
Các lát cắt toàn cục của giải thức tạo thành phức $A \xrightarrow{1} A$, và phức này không có đối đồng điều, cả ở bậc $0$ lẫn ở bậc $1$.
:::

## Các bó môđun nội xạ

Một **bó môđun nội xạ** trên $X$ là một [[injective-object|vật nội xạ]] của phạm trù $\mathsf{Mod}(\mathcal{O}_X)$ gồm mọi $\mathcal{O}_X$-môđun. Để tìm được nhiều bó như vậy, ta đặt các môđun nội xạ tại các điểm. Với $x \in X$ và một $\mathcal{O}_{X, x}$-môđun $E$, gọi $x_\ast E$ là [[skyscraper-sheaf|bó chọc trời]], với $(x_\ast E)(V) = E$ khi $x \in V$ và $0$ khi $x \notin V$. Một hàm $a \in \mathcal{O}_X(V)$ tác động qua mầm của nó tại $x$. Như trong @eq:resl-skyscraper-adjoint, các mầm tại $x$ cho ta một song ánh
$$ \operatorname{Hom}_{\mathcal{O}_X}(\mathcal{F}, x_\ast E) \to \operatorname{Hom}_{\mathcal{O}_{X, x}}(\mathcal{F}_x, E) . $$ {#eq:shfc-skyscraper-adjoint}
Ánh xạ ngược gửi $u : \mathcal{F}_x \to E$ đến cấu xạ $s \mapsto u(s_x)$ trên các tập mở $V$ có $x \in V$.

::: theorem thm:shfc-injectives (Đủ môđun nội xạ) {lean="none: Mathlib có kết quả này cho các bó môđun trên một site, dưới dạng lớp EnoughInjectives của một phạm trù abel Grothendieck, tức là ở một dạng khác"}
Cho $(X, \mathcal{O}_X)$ là một không gian vành. Mỗi $\mathcal{O}_X$-môđun $\mathcal{F}$ có một đơn cấu vào một bó môđun nội xạ $\prod_{x \in X} x_\ast E_x$, trong đó mỗi $E_x$ là một $\mathcal{O}_{X, x}$-môđun nội xạ.
:::

::: proof
Cho $E$ là một $\mathcal{O}_{X, x}$-môđun nội xạ. Phép lấy thớ của bó tại $x$ là khớp. Theo @eq:shfc-skyscraper-adjoint, hàm tử $E \mapsto x_\ast E$ là liên hợp phải của hàm tử khớp này. Vậy $x_\ast E$ là nội xạ trong $\mathsf{Mod}(\mathcal{O}_X)$ (@prop:resl-adjoint). Tích của các môđun được lập trên từng tập mở, và một tích các vật nội xạ là nội xạ (@exr:resl-product).

Với mỗi $x$, chọn một $\mathcal{O}_{X, x}$-môđun nội xạ $E_x$ chứa $\mathcal{F}_x$. Một môđun như vậy tồn tại trên mọi vành (@thm:injf-enough-injectives). Các phép bao hàm $\mathcal{F}_x \to E_x$ cho ta một cấu xạ $\mathcal{F} \to \prod_x x_\ast E_x$. Cấu xạ này gửi một lát cắt $s$ đến họ các mầm của $s$. Một lát cắt có mọi mầm bằng $0$ thì bằng $0$, nên cấu xạ này là một đơn cấu.
:::

Vậy $\mathsf{Mod}(\mathcal{O}_X)$ có đủ vật nội xạ, và các hàm tử khớp trái trên phạm trù này có các hàm tử dẫn xuất phải. Bây giờ có hai cách định nghĩa đối đồng điều: dùng các môđun nội xạ, hoặc dùng các bó nhóm abel nội xạ. Đó là những bó khác nhau. Cho $X$ là một điểm với vành $\mathbb{F}_p$. Khi đó $\mathbb{F}_p$ là nội xạ khi xem như một môđun trên chính nó, nhưng không phải là một nhóm abel nội xạ, vì $\mathbb{F}_p$ không chia được. Bổ đề tiếp theo nêu điểm chung của hai loại bó này.

::: lemma lem:shfc-injective-flasque (Các môđun nội xạ là nhão) {lean="none: Mathlib không có phát biểu nào nối các bó môđun nội xạ với các bó nhão"}
Mỗi bó môđun nội xạ $\mathcal{I}$ trên $X$ là nhão.
:::

::: proof
Cho $j : U \to X$ là phép bao hàm của một tập mở. Theo phần 4 của @prop:shfc-extension-zero, cấu xạ $j_!\mathcal{O}_U \to \mathcal{O}_X$ là một đơn cấu. Vậy ánh xạ
$$ \operatorname{Hom}_{\mathcal{O}_X}(\mathcal{O}_X, \mathcal{I}) \to \operatorname{Hom}_{\mathcal{O}_X}(j_!\mathcal{O}_U, \mathcal{I}) $$
là toàn ánh. Theo phần 3, áp dụng cho $X$ và cho $U$, đây là ánh xạ thu hẹp $\mathcal{I}(X) \to \mathcal{I}(U)$.
:::

::: theorem thm:shfc-compare (Hai cách tính đối đồng điều) {lean="none: phát biểu so sánh các hàm tử dẫn xuất trên các bó môđun với các hàm tử dẫn xuất trên các bó nhóm abel, mà Mathlib không có"}
Cho $(X, \mathcal{O}_X)$ là một không gian vành và $R = \Gamma(X, \mathcal{O}_X)$. Với các $\mathcal{O}_X$-môđun $\mathcal{F}$, gọi $H^i_{\mathrm{mod}}(X, \mathcal{F})$ là các hàm tử dẫn xuất phải của $\Gamma(X, -) : \mathsf{Mod}(\mathcal{O}_X) \to \mathsf{Mod}_R$.

1. Nhóm abel của $R$-môđun $H^i_{\mathrm{mod}}(X, \mathcal{F})$ đẳng cấu tự nhiên với [[sheaf-cohomology|đối đồng điều bó]] $H^i(X, \mathcal{F})$. Các đẳng cấu này giao hoán với các cấu xạ nối, và là ánh xạ đồng nhất khi $i = 0$.
2. Với cấu trúc $R$-môđun lấy từ phần 1, các ánh xạ $H^i(X, \mathcal{F}) \to H^i(X, \mathcal{G})$ của một cấu xạ các $\mathcal{O}_X$-môđun là $R$-tuyến tính. Các cấu xạ nối của một dãy khớp ngắn các $\mathcal{O}_X$-môđun cũng vậy. Một phần tử $a \in R$ tác động trên $H^i(X, \mathcal{F})$ như ánh xạ cảm sinh bởi $a : \mathcal{F} \to \mathcal{F}$.
3. Cho $\mathcal{F} \to \mathcal{G}^\bullet$ là một giải thức gồm các $\mathcal{O}_X$-môđun nhão. Khi đó $H^i(X, \mathcal{F})$ là $R$-môđun $H^i(\Gamma(X, \mathcal{G}^\bullet))$.
:::

::: proof

1. Gọi $\varphi : \mathsf{Mod}(\mathcal{O}_X) \to \mathsf{Sh}(X, \mathsf{Ab})$ và $\psi : \mathsf{Mod}_R \to \mathsf{Ab}$ là các hàm tử quên cấu trúc môđun. Cả hai đều khớp, trong đó hàm tử thứ nhất khớp theo @prop:qcoh-abelian. Ta dùng @prop:drvf-exact-composite hai lần. Trước hết, $\psi$ là khớp, nên $\psi H^i_{\mathrm{mod}}(X, -)$ là hàm tử dẫn xuất của $\mathcal{F} \mapsto \psi\Gamma(X, \mathcal{F}) = \Gamma(X, \varphi\mathcal{F})$. Tiếp theo, $\varphi$ là khớp, và nó gửi các môđun nội xạ đến các bó nhão (@lem:shfc-injective-flasque). Các bó nhão là acyclic (@thm:drvf-flasque). Vậy hàm tử dẫn xuất của $\mathcal{F} \mapsto \Gamma(X, \varphi\mathcal{F})$ là $H^i(X, \varphi\mathcal{F})$.
2. Các hàm tử $H^i_{\mathrm{mod}}$ nhận giá trị trong phạm trù các $R$-môđun, nên các ánh xạ mà chúng cảm sinh và các cấu xạ nối của chúng đều là $R$-tuyến tính. Với khẳng định cuối cùng, cho $\mathcal{F} \to \mathcal{I}^\bullet$ là một giải thức nội xạ trong $\mathsf{Mod}(\mathcal{O}_X)$. Phép nhân với $a$ trên mọi $\mathcal{I}^n$ là một cấu xạ phức thác triển $a : \mathcal{F} \to \mathcal{F}$. Trên $\Gamma(X, \mathcal{I}^\bullet)$, phép nhân này là tác động của $a$.
3. Theo phần 1, các bó $\mathcal{G}^n$ là acyclic đối với $\Gamma(X, -) : \mathsf{Mod}(\mathcal{O}_X) \to \mathsf{Mod}_R$. Vậy có thể áp dụng @thm:drvf-acyclic vào hàm tử này.
:::

Từ đây trở đi, ta viết $H^i(X, \mathcal{F})$ cho cả hai. Với một tập mở $U$, nhóm $H^i(U, \mathcal{F})$ là một môđun trên $\Gamma(U, \mathcal{O}_X)$. Với $V \subseteq U$, ánh xạ thu hẹp $H^i(U, \mathcal{F}) \to H^i(V, \mathcal{F})$ là tuyến tính trên $\Gamma(U, \mathcal{O}_X)$. Bạn thấy tính chất này trên một giải thức gồm các môđun nhão, vì ở đó ánh xạ này là phép thu hẹp các lát cắt. Nói riêng, với một lược đồ $X$ trên một trường $k$, mọi nhóm này là các không gian vectơ trên $k$, và mọi ánh xạ của các dãy khớp dài là $k$-tuyến tính.

Có một hệ quả được dùng nhiều lần. Nếu $a \in \Gamma(X, \mathcal{O}_X)$ thỏa mãn $a\mathcal{F} = 0$ thì $aH^i(X, \mathcal{F}) = 0$ với mọi $i$. Trong dãy @eq:shfc-two-long, mọi ánh xạ là $k$-tuyến tính, nên việc đếm số chiều ở đó có nghĩa.

::: check chk:shfc-modules

1. Cho $X = \operatorname{Spec} R$ với một vành định giá rời rạc $R$ có trường các thương $K$, và cho $U = \{\eta\}$. Viết các bó $\mathcal{O}_X$, $j_!\mathcal{O}_U$ và $j_\ast\mathcal{O}_U$ dưới dạng các đồng cấu $A_s \to A_\eta$. Những bó nào trong số đó là nhão?
2. Cho $U$ và $V$ là các tập mở với $U \cap V = \varnothing$. Tính $\operatorname{Hom}(j_!\mathcal{O}_U, i_!\mathcal{O}_V)$ với phép bao hàm $j$ của $U$ và phép bao hàm $i$ của $V$.
3. Cho $n \geq 1$ là một số nguyên và cho $\mathcal{F}$ là một bó nhóm abel với $n\mathcal{F} = 0$. Chỉ ra bằng hai cách rằng $n$ làm triệt tiêu mọi $H^i(X, \mathcal{F})$.
4. Chứng minh của @lem:shfc-injective-flasque dùng ở chỗ nào các $\mathcal{O}_X$-môđun dạng $j_!\mathcal{O}_U$, vốn không nhất thiết tựa mạch lạc?
:::
