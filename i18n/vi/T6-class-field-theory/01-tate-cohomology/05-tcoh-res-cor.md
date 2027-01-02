---
title: "Ánh xạ hạn chế, ánh xạ đối hạn chế và đồng cấu chuyển"
source: content/T6-class-field-theory/01-tate-cohomology/05-tcoh-res-cor.md
source_hash: "e7fa5740"
translator: agent
reviewed_by: ""
---

Một nhóm con $H$ của $G$ cho các ánh xạ giữa các nhóm Tate của $G$ và của $H$ theo cả hai chiều. Ở các bậc dương, chúng là ánh xạ hạn chế và ánh xạ đối hạn chế của Tập A10. Ở bậc $-2$, ánh xạ hạn chế là một ánh xạ $G^{\mathrm{ab}} \to H^{\mathrm{ab}}$. Nó là đồng cấu chuyển của lý thuyết nhóm, và ta tìm công thức của nó bằng các đại diện của lớp kề.

Trong mục này $H$ là một nhóm con của nhóm hữu hạn $G$, và $X$ là một giải thức đầy đủ của $G$. Theo nhận xét trước @prop:tcoh-induced-trivial, $X$ cũng là một giải thức đầy đủ của $H$. Ta cố định phía của các lớp kề theo hai cách khác nhau, như các công thức cần:

1. $T$ là một tập các đại diện của các lớp kề phải, tức là $G = \bigsqcup_{t \in T} Ht$;
2. các tổng $\sum_{gH \in G/H}$ chạy trên các lớp kề trái $gH$, với một đại diện $g$ bất kỳ.

## Hai ánh xạ

Một ánh xạ $G$-tuyến tính là $H$-tuyến tính, nên $\operatorname{Hom}_G(X_q, M) \subseteq \operatorname{Hom}_H(X_q, M)$. Theo chiều ngược lại, ta dùng ánh xạ $\operatorname{Tr}$ của @eq:grco-transfer,
$$ (\operatorname{Tr} f)(x) = \sum_{gH \in G/H} g f(g^{-1}x) \qquad (f \in \operatorname{Hom}_H(X_q, M)) . $$
Lập luận sau @eq:grco-transfer cho thấy rằng $\operatorname{Tr} f$ được định nghĩa tốt và $G$-tuyến tính, và rằng $\operatorname{Tr}$ giao hoán với $f \mapsto f\partial$. Vậy phép bao hàm và $\operatorname{Tr}$ là các cấu xạ phức.

::: definition def:tcoh-res-cor (Ánh xạ hạn chế và ánh xạ đối hạn chế) {lean="none: Mathlib không có ánh xạ hạn chế và ánh xạ đối hạn chế trên tateCohomology của nó"}
*Ánh xạ hạn chế* $\operatorname{res}\colon \widehat{H}^q(G, M) \to \widehat{H}^q(H, M)$ là ánh xạ trên đối đồng điều của phép bao hàm $\operatorname{Hom}_G(X, M) \subseteq \operatorname{Hom}_H(X, M)$. *Ánh xạ đối hạn chế* $\operatorname{cor}\colon \widehat{H}^q(H, M) \to \widehat{H}^q(G, M)$ là ánh xạ trên đối đồng điều của $\operatorname{Tr}$.
:::

Một cấu xạ $\Phi\colon X \to X'$ của các giải thức đầy đủ của $G$ như trong @prop:tcoh-independent cũng là một cấu xạ của các giải thức đầy đủ của $H$. Vì $\Phi$ là $G$-tuyến tính, $f \mapsto f\Phi$ giao hoán với phép bao hàm và với $\operatorname{Tr}$. Vậy $\operatorname{res}$ và $\operatorname{cor}$ không phụ thuộc vào $X$. Với $q \geq 1$ và $X = X(P)$, chúng là các ánh xạ $\operatorname{res}$ và $\operatorname{cor}$ của Tập A10 (@eq:grco-restriction, @eq:grco-transfer).

::: proposition prop:tcoh-res-cor-low (Các ánh xạ ở các bậc thấp) {lean="none: Mathlib không có ánh xạ hạn chế và ánh xạ đối hạn chế trên tateCohomology của nó"}
Ở các bậc $0$ và $-1$, với các nhóm của @def:tcoh-tate-low:

1. $\operatorname{res}[m] = [m]$ trên $\widehat{H}^0$, và $\operatorname{cor}[m] = [N_{G/H}m]$ với $N_{G/H}m = \sum_{gH \in G/H} gm$;
2. $\operatorname{res}[m] = [\sum_{t \in T} tm]$ trên $\widehat{H}^{-1}$, và $\operatorname{cor}[m] = [m]$.

Ở các bậc $q \leq -2$, qua đẳng cấu với $H_{-q-1}$, ánh xạ hạn chế đến từ ánh xạ $P \otimes_G M \to P \otimes_H M$, $p \otimes m \mapsto \sum_{t \in T} tp \otimes tm$, và ánh xạ đối hạn chế đến từ phép chiếu $P \otimes_H M \to P \otimes_G M$.
:::

::: proof
Ta dùng $X = X(P)$ và các ánh xạ $j$, $\varepsilon \otimes 1$ và $\Psi$ của @prop:tcoh-agree và @lem:tcoh-dual-tensor, với một chỉ số dưới $G$ hoặc $H$ cho nhóm.

*Bậc $0$.* Ánh xạ $j(m)(x) = \varepsilon(x)m$ là như nhau cho $G$ và cho $H$, nên $\operatorname{res}[m] = [m]$. Với $m \in M^H$ ta được $(\operatorname{Tr} j_H(m))(x) = \sum_{gH} g\,\varepsilon(g^{-1}x)m = \varepsilon(x) N_{G/H}m$, nên $\operatorname{Tr} j_H(m) = j_G(N_{G/H}m)$.

*Các bậc âm.* Cho $p \in P_k$ và $m \in M$. Mỗi $g \in G$ có một dạng duy nhất $g = ht$ với $h \in H$ và $t \in T$. Vậy
$$ \Psi_G(p \otimes m)(\lambda) = \sum_{t \in T} \sum_{h \in H} \lambda(htp)\, htm = \sum_{t \in T} \Psi_H(tp \otimes tm)(\lambda) . $$
Điều này cho khẳng định về $\operatorname{res}$. Với $\operatorname{Tr}$, cho $f = \Psi_H(p \otimes m)$. Theo @eq:tcoh-dual-action, $f(g^{-1}\lambda) = \sum_{h \in H} \lambda(ghp)\, hm$. Vậy
$$ (\operatorname{Tr} f)(\lambda) = \sum_{gH \in G/H} \sum_{h \in H} \lambda(ghp)\, ghm = \sum_{g \in G} \lambda(gp)\, gm = \Psi_G(p \otimes m)(\lambda) . $$
Vậy $\operatorname{Tr}$ tương ứng với phép chiếu $p \otimes m \mapsto p \otimes m$. Ở bậc $-1$ ta áp dụng $\varepsilon \otimes 1$. Vì $\varepsilon(tp) = \varepsilon(p)$, lớp của $\varepsilon(p)m$ đi đến lớp của $\sum_t \varepsilon(p)\, tm$ qua $\operatorname{res}$, và đến lớp của $\varepsilon(p)m$ trong $M_G$ qua $\operatorname{cor}$.
:::

Trong phần 2, lớp của $\sum_{t} tm$ trong $M/I_HM$ không phụ thuộc vào $T$, vì $htm - tm \in I_HM$. Ở bậc $0$, ánh xạ hạn chế đến từ phép bao hàm $M^G \subseteq M^H$, như với $H^0$ trong Tập A10. Ánh xạ đối hạn chế ở bậc $0$ là chuẩn $N_{G/H}\colon M^H/N_HM \to M^G/N_GM$. Nó được định nghĩa tốt, vì $N_{G/H}N_H = N_G$.

::: proposition prop:tcoh-cor-res (Hợp của ánh xạ đối hạn chế và ánh xạ hạn chế) {lean="none: Mathlib không có ánh xạ hạn chế và ánh xạ đối hạn chế trên tateCohomology của nó"}
Với mọi $q \in \mathbb{Z}$, hợp $\operatorname{cor} \circ \operatorname{res}\colon \widehat{H}^q(G, M) \to \widehat{H}^q(G, M)$ là phép nhân với $[G : H]$. Các ánh xạ $\operatorname{res}$ và $\operatorname{cor}$ tự nhiên theo $M$ và giao hoán với các đồng cấu nối của @thm:tcoh-long-exact.
:::

::: proof
Cho $f \in \operatorname{Hom}_G(X_q, M)$. Khi đó $gf(g^{-1}x) = f(x)$ với mọi $g \in G$, nên $\operatorname{Tr} f = [G : H] f$. Một dãy khớp ngắn các môđun cho các dãy khớp ngắn của các phức $\operatorname{Hom}_G(X, -)$ và $\operatorname{Hom}_H(X, -)$. Phép bao hàm và $\operatorname{Tr}$ là các cấu xạ giữa chúng, nên @prop:lexh-natural cho khẳng định cuối cùng.
:::

Ở bậc $0$, mệnh đề nói rằng $N_{G/H}m = [G : H]m$ với $m \in M^G$. Ở bậc $-1$, nó nói rằng $\sum_t tm \equiv [G : H]m$ modulo $I_GM$.

::: corollary cor:tcoh-sylow (Các nhóm con Sylow) {lean="none: Mathlib không có ánh xạ hạn chế trên tateCohomology của nó"}
Cho $M$ là một $G$-môđun, $q \in \mathbb{Z}$, và với mỗi số nguyên tố $p$ cho $G_p$ là một $p$-nhóm con Sylow của $G$. Khi đó $\widehat{H}^q(G, M)$ là tổng trực tiếp của các phần $p$-nguyên sơ $\widehat{H}^q(G, M)(p)$ của nó với các số nguyên tố $p$ chia hết $\lvert G \rvert$, và ánh xạ hạn chế về $G_p$ là đơn ánh trên $\widehat{H}^q(G, M)(p)$. Vậy $x \in \widehat{H}^q(G, M)$ bằng $0$ khi $\operatorname{res}_{G_p} x = 0$ với mỗi $p$.
:::

::: proof
Một nhóm con Sylow tồn tại theo @thm:syl-first. Theo @cor:tcoh-killed, $\lvert G \rvert$ triệt tiêu $\widehat{H}^q(G, M)$, nên nhóm này là tổng của các $p$-phần của nó với các $p$ đó. Cho $x$ nằm trong $p$-phần với $\operatorname{res}_{G_p} x = 0$. Theo @prop:tcoh-cor-res, $[G : G_p]x = 0$. Cấp của $x$ là một lũy thừa của $p$, và $p$ không chia hết $[G : G_p]$, nên $x = 0$. Với khẳng định cuối cùng, viết $x = \sum_\ell x_\ell$ với $x_\ell$ nằm trong $\ell$-phần. Với $\ell \neq p$, phần tử $\operatorname{res}_{G_p} x_\ell$ nằm trong $\widehat{H}^q(G_p, M)$, nhóm này bị một lũy thừa của $p$ triệt tiêu theo @cor:tcoh-killed, và cấp của phần tử đó chia hết một lũy thừa của $\ell$. Vậy nó bằng $0$, và $\operatorname{res}_{G_p} x_p = \operatorname{res}_{G_p} x = 0$. Vậy $x_p = 0$ với mỗi $p$.
:::

Đây là dạng Tate của @cor:grco-sylow, mà A10 chỉ nêu cho $q \geq 1$.

## Phép liên hợp và bổ đề Shapiro

Cho $g \in G$. Với $f \in \operatorname{Hom}_H(X_q, M)$, đặt
$$ (c_g f)(x) = g f(g^{-1}x) . $$ {#eq:tcoh-conjugation}
Với $h \in H$ ta được $(c_gf)(ghg^{-1}x) = gf(hg^{-1}x) = (ghg^{-1})\,(c_gf)(x)$. Vậy $c_gf$ là tuyến tính đối với nhóm con $gHg^{-1}$. Ánh xạ $c_g$ giao hoán với $f \mapsto f\partial$, vì $\partial$ là $G$-tuyến tính.

::: proposition prop:tcoh-conjugation (Phép liên hợp) {lean="none: Mathlib không có ánh xạ liên hợp trên tateCohomology của nó"}
Ánh xạ @eq:tcoh-conjugation cảm sinh một đẳng cấu $c_g\colon \widehat{H}^q(H, M) \to \widehat{H}^q(gHg^{-1}, M)$ với mỗi $q$. Đẳng cấu này không phụ thuộc vào $X$ và giao hoán với các đồng cấu nối. Hơn nữa:

1. ở các bậc $0$ và $-1$, nó là $[m] \mapsto [gm]$;
2. $c_h$ là ánh xạ đồng nhất của $\widehat{H}^q(H, M)$ với $h \in H$, và nói riêng, phép liên hợp bởi một $g \in G$ bất kỳ tác động như ánh xạ đồng nhất trên $\widehat{H}^q(G, M)$;
3. $c_g \circ \operatorname{res}^G_H = \operatorname{res}^G_{gHg^{-1}}$.
:::

::: proof
Ánh xạ $c_{g^{-1}}$ là nghịch đảo của $c_g$ trên các đối xích. Một cấu xạ $\Phi$ của các giải thức đầy đủ của $G$ là $G$-tuyến tính, nên $c_g(f\Phi) = (c_gf)\Phi$, và $c_g$ không phụ thuộc vào $X$. Nó tự nhiên theo $M$, nên nó giao hoán với các đồng cấu nối theo @prop:lexh-natural.

Với phần 1 ở bậc $0$: $c_g j(m)(x) = g\,\varepsilon(g^{-1}x)m = j(gm)(x)$. Ở bậc $-1$ ta dùng $X(P)$ và $\Psi$. Với $H' = gHg^{-1}$ ta được
$$ (c_g \Psi_H(p \otimes m))(\lambda) = \sum_{h \in H} \lambda(ghp)\, ghm = \sum_{h' \in H'} \lambda(h'gp)\, h'gm = \Psi_{H'}(gp \otimes gm)(\lambda) . $$
Sau đó $\varepsilon \otimes 1$ ánh xạ $gp \otimes gm$ đến $\varepsilon(p)\, gm$.

Với các phần 2 và 3: nếu $f$ là $H$-tuyến tính và $h \in H$, thì $hf(h^{-1}x) = f(x)$. Vậy $c_h$ đã là ánh xạ đồng nhất ngay trên các đối xích. Một $f$ là $G$-tuyến tính thì được mọi $c_g$ giữ cố định, và điều này cho phần 3.
:::

Chứng minh ngắn vì các đối xích của $H$ và của $gHg^{-1}$ là các ánh xạ trên cùng một phức $X$ các $G$-môđun. Chương 2 dùng phần 3 cho tính hàm tử của ánh xạ thuận nghịch.

Môđun đối cảm sinh $\operatorname{Coind}_H^G A$ của @eq:grco-coinduced gồm các ánh xạ $\varphi\colon G \to A$ sao cho $\varphi(hx) = h\varphi(x)$, với tác động $(g\varphi)(x) = \varphi(xg)$.

::: theorem thm:tcoh-shapiro (Bổ đề Shapiro cho các nhóm Tate) {lean="none: Mathlib có groupCohomology.coindIso chỉ cho đối đồng điều thông thường"}
Cho $A$ là một $H$-môđun. Với mọi $q \in \mathbb{Z}$, ánh xạ hạn chế về $H$, theo sau bởi ánh xạ cảm sinh bởi $\varphi \mapsto \varphi(1)$, là một đẳng cấu
$$ \widehat{H}^q(G, \operatorname{Coind}_H^G A) \xrightarrow{\ \cong\ } \widehat{H}^q(H, A) . $$
Nó tự nhiên theo $A$ và giao hoán với các đồng cấu nối.
:::

::: proof
Trên các đối xích, ánh xạ này gửi $F \in \operatorname{Hom}_G(X_q, \operatorname{Coind}_H^GA)$ đến $u(x) = F(x)(1)$. Chứng minh của @thm:grco-shapiro đúng với mọi $G$-môđun thay cho $P_n$: nó cho thấy rằng $u$ là $H$-tuyến tính, và rằng $u \mapsto F_u$ với $F_u(x)(y) = u(yx)$ là ánh xạ ngược. Các ánh xạ này giao hoán với $f \mapsto f\partial$. Vậy chúng cho một đẳng cấu phức $\operatorname{Hom}_G(X, \operatorname{Coind}_H^GA) \cong \operatorname{Hom}_H(X, A)$. Nó tự nhiên theo $A$. Môđun $\operatorname{Coind}_H^GA$ là một tích các bản sao của $A$, mỗi bản sao cho một lớp kề, nên một dãy khớp ngắn các $H$-môđun cho một dãy khớp ngắn các môđun đối cảm sinh. Vậy @prop:lexh-natural cho khẳng định cuối cùng.
:::

Với $H = 1$, môđun $\operatorname{Coind}_1^GA$ là môđun của mọi ánh xạ $G \to A$, và nó không có nhóm Tate khác $0$. Thật vậy, mọi môđun của nhóm tầm thường là cảm sinh, nên nhóm tầm thường có $\widehat{H}^q = 0$ với mọi $q$. Môđun này đẳng cấu với môđun cảm sinh $\mathbb{Z}[G] \otimes A$ qua $\varphi \mapsto \sum_g g^{-1} \otimes \varphi(g)$. Vậy @thm:tcoh-shapiro chứa @prop:tcoh-induced-trivial với $H = G$.

## Đồng cấu chuyển

Theo @prop:tcoh-agree và @prop:grco-h1-homology ta có $\widehat{H}^{-2}(G, \mathbb{Z}) = H_1(G, \mathbb{Z}) \cong G^{\mathrm{ab}}$, và điều tương tự cho $H$.

::: definition def:tcoh-transfer (Đồng cấu chuyển) {lean="none: Mathlib định nghĩa đồng cấu chuyển là MonoidHom.transfer bằng các đại diện của lớp kề, không bằng đối đồng điều Tate"}
*Đồng cấu chuyển* $\operatorname{Ver}\colon G^{\mathrm{ab}} \to H^{\mathrm{ab}}$ là ánh xạ tương ứng với $\operatorname{res}\colon \widehat{H}^{-2}(G, \mathbb{Z}) \to \widehat{H}^{-2}(H, \mathbb{Z})$ qua các đẳng cấu này.
:::

Tên $\operatorname{Ver}$ đến từ chữ tiếng Đức Verlagerung. Tập về lý thuyết nhóm hữu hạn, Tập A15, định nghĩa đồng cấu chuyển bằng các đại diện của lớp kề và dùng nó cho các định lý về nhóm hữu hạn. Định lý tiếp theo cho thấy rằng hai định nghĩa cho cùng một ánh xạ.

::: theorem thm:tcoh-transfer (Công thức của đồng cấu chuyển) {lean="none: định lý này so sánh MonoidHom.transfer của Mathlib với một ánh xạ hạn chế trong đối đồng điều Tate, thứ mà Mathlib không có"}
Cho $G = \bigsqcup_{t \in T} Ht$. Với $g \in G$ và $t \in T$, viết $tg = h(g, t)\, t'$ với $h(g, t) \in H$ và $t' \in T$. Khi đó
$$ \operatorname{Ver}(g) = \prod_{t \in T} h(g, t) \quad \text{trong } H^{\mathrm{ab}} , $$ {#eq:tcoh-transfer}
trong đó tích có thể lấy theo thứ tự bất kỳ.
:::

::: proof
Viết $I_G$ và $I_H \subseteq I_G$ cho các iđêan bổ sung. Theo @prop:grco-h1-homology, đẳng cấu $H_1(G, \mathbb{Z}) \cong I_G/I_G^2$ là đồng cấu nối của $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$, và $I_G/I_G^2 \cong G^{\mathrm{ab}}$ gửi $g - 1$ đến $g$. Theo @prop:tcoh-agree, đồng cấu nối này là đồng cấu nối Tate
$$ \delta_G\colon \widehat{H}^{-2}(G, \mathbb{Z}) \to \widehat{H}^{-1}(G, I_G) = I_G/I_G^2 . $$
Ở đây $\widehat{H}^{-1}(G, I_G)$ là toàn bộ $I_G/I_G^2$, vì $N_G(g - 1) = 0$.

Trên $H$ ta có hai dãy: dãy $0 \to I_H \to \mathbb{Z}[H] \to \mathbb{Z} \to 0$ với đồng cấu nối $\delta'_H$ vào $\widehat{H}^{-1}(H, I_H) = I_H/I_H^2$, và dãy của $G$ với đồng cấu nối $\delta_H$ vào $\widehat{H}^{-1}(H, I_G)$. Các phép bao hàm tạo thành một cấu xạ từ dãy thứ nhất đến dãy thứ hai, với ánh xạ đồng nhất trên $\mathbb{Z}$. Theo tính tự nhiên, $\iota_* \delta'_H = \delta_H$, trong đó $\iota_*\colon I_H/I_H^2 \to \widehat{H}^{-1}(H, I_G)$ ánh xạ một lớp $[x]$ đến $[x]$. Cả $\delta'_H$ và $\delta_H$ đều là đẳng cấu theo @prop:tcoh-shift, nên $\iota_*$ là một đẳng cấu.

Theo @prop:tcoh-cor-res, $\operatorname{res}\,\delta_G = \delta_H \operatorname{res}$. Vậy, sai khác các đẳng cấu, $\operatorname{Ver}(g)$ tương ứng với $\operatorname{res}[g - 1] \in \widehat{H}^{-1}(H, I_G)$, và ta phải tìm $y \in I_H$ với $\operatorname{res}[g - 1] = \iota_*[y]$. Theo @prop:tcoh-res-cor-low,
$$ \operatorname{res}[g - 1] = \Bigl[\sum_{t \in T} t(g - 1)\Bigr] \in \widehat{H}^{-1}(H, I_G) \subseteq I_G/I_HI_G . $$
Ta có $tg - t = h(g, t)t' - t$. Vì $Htg = Ht'$, ánh xạ $t \mapsto t'$ là một hoán vị của $T$, nên $\sum_t t' = \sum_t t$. Do đó
$$ \sum_{t} t(g - 1) = \sum_{t} (h(g, t) - 1)\, t' = \sum_{t} (h(g, t) - 1) + \sum_{t} (h(g, t) - 1)(t' - 1) . $$
Tổng cuối cùng nằm trong $I_HI_G$. Vậy $\operatorname{res}[g - 1] = \iota_*[y]$ với $y = \sum_t (h(g, t) - 1)$. Cuối cùng $ab - 1 = (a - 1) + (b - 1) + (a - 1)(b - 1)$ với $a, b \in H$, nên $y \equiv \prod_t h(g, t) - 1$ modulo $I_H^2$. Qua $I_H/I_H^2 \cong H^{\mathrm{ab}}$, đây là @eq:tcoh-transfer.
:::

::: example ex:tcoh-transfer-s3 (Đồng cấu chuyển từ nhóm đối xứng về nhóm con cấp ba của nó)
Cho $G = S_3$, $H = A_3 = \{1, r, r^2\}$ với $r = (1\,2\,3)$, và cho $s$ là một phép chuyển vị, nên $srs^{-1} = r^{-1}$ và $T = \{1, s\}$. Với $g = r$: $1 \cdot r = r \cdot 1$ và $s r = r^{-1} s$, nên $\operatorname{Ver}(r) = r \cdot r^{-1} = 1$. Với $g = s$: $1 \cdot s = 1 \cdot s$ và $s \cdot s = 1 \cdot 1$, nên $\operatorname{Ver}(s) = 1$. Vậy $\operatorname{Ver}$ là tầm thường. Điều này cũng suy ra từ các cấp, vì $G^{\mathrm{ab}}$ có cấp $2$ và $H$ có cấp $3$.
:::

::: example ex:tcoh-transfer-q8 (Đồng cấu chuyển từ nhóm quaternion về một nhóm con cyclic)
Cho $G = Q_8 = \{\pm 1, \pm i, \pm j, \pm k\}$ với $ij = k$, $jk = i$, $ki = j$ và $i^2 = j^2 = k^2 = -1$. Cho $H = \langle i \rangle$, có cấp $4$, và $T = \{1, j\}$.

1. Với $g = i$: $1 \cdot i = i \cdot 1$, và $ji = -k = (-i)j$. Vậy $\operatorname{Ver}(i) = i \cdot (-i) = 1$.
2. Với $g = j$: $1 \cdot j = 1 \cdot j$, và $jj = (-1) \cdot 1$. Vậy $\operatorname{Ver}(j) = -1$.
3. Với $g = k$: $1 \cdot k = i \cdot j$, và $jk = i \cdot 1$. Vậy $\operatorname{Ver}(k) = i \cdot i = -1$.

Vì $H$ là abel, $H^{\mathrm{ab}} = H$. Nhóm $G^{\mathrm{ab}}$ có cấp $4$, với các lớp của $1, i, j, k$. Vậy $\operatorname{Ver}$ ánh xạ $G^{\mathrm{ab}}$ lên $\{\pm 1\}$, với hạt nhân sinh bởi lớp của $i$. Chương trình của Mục 9 cho cùng các giá trị trên cả tám phần tử.
:::

## Ánh xạ nâng và ánh xạ hạn chế

Cho $H$ là một nhóm con chuẩn tắc của $G$. Với $q \geq 1$, các nhóm Tate là các nhóm $H^q$, và ánh xạ nâng từ nhóm thương (inflation) $\operatorname{inf}\colon H^q(G/H, M^H) \to H^q(G, M)$ là ánh xạ của Tập A10.

::: proposition prop:tcoh-inf-res (Ánh xạ nâng và ánh xạ hạn chế) {lean="none: Mathlib chỉ có ba số hạng đầu của dãy, ở bậc một"}
Cho $H$ là một nhóm con chuẩn tắc của $G$, cho $q \geq 1$, và cho $M$ là một $G$-môđun sao cho $\widehat{H}^i(H, M) = 0$ với $1 \leq i \leq q - 1$. Khi đó
$$ 0 \to \widehat{H}^q(G/H, M^H) \xrightarrow{\ \operatorname{inf}\ } \widehat{H}^q(G, M) \xrightarrow{\ \operatorname{res}\ } \widehat{H}^q(H, M) $$ {#eq:tcoh-inf-res}
là khớp.
:::

::: proof
Với $q \geq 1$, các nhóm Tate là các nhóm $H^q$ theo @prop:tcoh-agree, và ánh xạ hạn chế là ánh xạ của Tập A10. Vậy @eq:tcoh-inf-res là phần đầu của @eq:grss-inflation-restriction với $n = q$.
:::

Điều kiện là cần thiết: @exr:tcoh-inf-res-fails cho một môđun sao cho dãy không khớp ở bậc $2$.

::: check chk:tcoh-res-cor
1. Cho $G$ là nhóm cyclic cấp $4$ và $H$ là nhóm con cấp $2$ của nó, tác động lên $\mathbb{Z}$ bằng tác động tầm thường. Tính $\operatorname{res}$ và $\operatorname{cor}$ giữa $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/4$ và $\widehat{H}^0(H, \mathbb{Z}) = \mathbb{Z}/2$.
2. Lấy $H = G$ và $T = \{1\}$. Chỉ ra rằng $\operatorname{Ver}$ là ánh xạ đồng nhất bằng @eq:tcoh-transfer, và kiểm tra điều này bằng @def:tcoh-transfer.
3. Trong @ex:tcoh-transfer-q8, thay $T = \{1, j\}$ bằng $T = \{1, k\}$, và tính lại $\operatorname{Ver}(j)$.
:::
