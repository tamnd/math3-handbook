---
title: "Tính hàm tử"
source: content/T6-class-field-theory/02-class-formations/06-clfm-functoriality.md
source_hash: "85e0dc8e"
translator: agent
reviewed_by: ""
---

Các ánh xạ thuận nghịch của các tầng khác nhau không độc lập với nhau. Khi trường trên cùng lớn lên, khi trường cơ sở lớn lên, hoặc khi ta di chuyển một tầng bằng một phần tử của $G$, các ánh xạ thay đổi theo một cách cố định. Mục này chứng minh bốn quy tắc như vậy. Mỗi chứng minh dùng các quy tắc cho tích cup của Mục 2.2 và các quy tắc cho bất biến của Mục 2.4.

## Bốn quy tắc

Cho $(G, C)$ là một thành hệ lớp. Với các trường $K \subseteq K'$, trong đó $K'/K$ không nhất thiết chuẩn tắc, chuẩn $N_{K'/K}\colon C_{K'} \to C_K$ là
$$ N_{K'/K}(a) = \sum_{t G_{K'} \in G_K/G_{K'}} t a . $$
Tổng này không phụ thuộc vào các đại diện $t$, vì $G_{K'}$ giữ cố định $a$. Nó được $G_K$ giữ cố định, vì phép nhân bên trái với $G_K$ hoán vị các lớp kề. Với $\sigma \in G$, trường $\sigma K$ có nhóm $G_{\sigma K} = \sigma G_K \sigma^{-1}$. Khi đó $C_{\sigma K} = \sigma C_K$, và nếu $L/K$ là chuẩn tắc thì $\sigma L/\sigma K$ cũng vậy.

Đồng cấu chuyển $\operatorname{Ver}\colon \operatorname{Gal}(L/K)^{\mathrm{ab}} \to \operatorname{Gal}(L/K')^{\mathrm{ab}}$ là ánh xạ của @def:tcoh-transfer. Nó tương ứng với $\operatorname{res}\colon \widehat{H}^{-2}(\operatorname{Gal}(L/K), \mathbb{Z}) \to \widehat{H}^{-2}(\operatorname{Gal}(L/K'), \mathbb{Z})$, nên $\operatorname{res}\bar g = \overline{\operatorname{Ver}(g)}$. @thm:tcoh-transfer tính nó bằng các đại diện của lớp kề.

::: theorem thm:clfm-functorial (Tính hàm tử của ánh xạ thuận nghịch) {lean="none: Mathlib không có thành hệ lớp"}
Cho $K \subseteq K' \subseteq L \subseteq M$ là các trường của một thành hệ lớp, với $L/K$ và $M/K$ chuẩn tắc, và cho $\sigma \in G$.

1. *Phép chiếu.* Với $a \in C_K$, $\operatorname{rec}_{L/K}(a) = \pi\big(\operatorname{rec}_{M/K}(a)\big)$, trong đó $\pi\colon \operatorname{Gal}(M/K)^{\mathrm{ab}} \to \operatorname{Gal}(L/K)^{\mathrm{ab}}$ được cảm sinh bởi phép chiếu.
2. *Chuẩn và phép bao hàm.* Với $a \in C_{K'}$, $\operatorname{rec}_{L/K}(N_{K'/K}a) = \iota\big(\operatorname{rec}_{L/K'}(a)\big)$, trong đó $\iota\colon \operatorname{Gal}(L/K')^{\mathrm{ab}} \to \operatorname{Gal}(L/K)^{\mathrm{ab}}$ được cảm sinh bởi phép bao hàm.
3. *Phép bao hàm và đồng cấu chuyển.* Với $a \in C_K$, $\operatorname{rec}_{L/K'}(a) = \operatorname{Ver}\big(\operatorname{rec}_{L/K}(a)\big)$.
4. *Phép liên hợp.* Với $a \in C_K$, $\operatorname{rec}_{\sigma L/\sigma K}(\sigma a) = \sigma\operatorname{rec}_{L/K}(a)\sigma^{-1}$.
:::

@fig:clfm-functorial vẽ bốn quy tắc thành các hình vuông giao hoán. Trong mỗi hình vuông, các ánh xạ nằm ngang là các ánh xạ thuận nghịch, và ánh xạ thẳng đứng bên trái tác động lên các nhóm $C$.

::: figure fig:clfm-functorial {fig=t6-clfm-functorial width=0.97}
Bốn quy tắc của @thm:clfm-functorial dưới dạng các hình vuông giao hoán. Trên bên trái, phép chiếu: ánh xạ thương ở bên trái và $\pi$ ở bên phải. Trên bên phải, chuẩn $N_{K'/K}$ và ánh xạ $\iota$. Dưới bên trái, phép bao hàm $C_K \subseteq C_{K'}$ và đồng cấu chuyển. Dưới bên phải, tác động của $\sigma$ và phép liên hợp bởi $\sigma$.
:::

Các ánh xạ thẳng đứng bên trái được định nghĩa tốt trên các thương. Với phần 1, $N_{M/K} = N_{L/K} \circ N_{M/L}$, nên $N_{M/K}C_M \subseteq N_{L/K}C_L$. Với phần 2, $N_{K'/K} \circ N_{L/K'} = N_{L/K}$. Với phần 3, viết $\operatorname{Gal}(L/K)$ thành một hợp của các lớp kề phải $\operatorname{Gal}(L/K')\,t$; khi đó $N_{L/K}c = N_{L/K'}\big(\sum_t tc\big)$. Với phần 4, $\sigma N_{L/K}c = N_{\sigma L/\sigma K}(\sigma c)$.

## Các chứng minh

::: proof
Trong các phần 1, 2 và 4, ta chỉ ra rằng hai vế nhận cùng một giá trị tại mọi đặc trưng. Điều này là đủ, vì các đặc trưng của một nhóm abel hữu hạn tách các phần tử của nó. Ta viết $\Gamma = \operatorname{Gal}(L/K)$.

*Phần 1.* Cho $\chi$ là một đặc trưng của $\Gamma$. Khi đó $\chi \circ \pi$ là một đặc trưng của $\operatorname{Gal}(M/K)$, và $\delta(\chi \circ \pi) = \inf \delta\chi$, vì ánh xạ nâng giao hoán với $\delta$ (@prop:lexh-natural). Lớp của $a \in C_K = H^0(\Gamma, C_L)$ được nâng thành lớp của $a$ trong $H^0(\operatorname{Gal}(M/K), C_M)$. Theo @thm:clfm-cup, các tích $\widehat{H}^0 \times H^2 \to H^2$ đến từ tích cup của @def:grco-cup, nên phần 6 của @prop:clfm-cup-rules áp dụng được. Với @prop:clfm-character-formula và tiên đề 2 của @def:clfm-formation,
$$ \begin{aligned} \chi\big(\pi\operatorname{rec}_{M/K}(a)\big) &= \operatorname{inv}_{M/K}(a \cup \inf\delta\chi) = \operatorname{inv}_{M/K}\big(\inf(a \cup \delta\chi)\big) \\ &= \operatorname{inv}_{L/K}(a \cup \delta\chi) = \chi\big(\operatorname{rec}_{L/K}(a)\big) . \end{aligned} $$

*Phần 2.* Cho $\Delta = \operatorname{Gal}(L/K')$, và cho $\chi$ là một đặc trưng của $\Gamma$. Hạn chế $\chi|_\Delta$ của nó là một đặc trưng của $\Delta$ với $\delta(\chi|_\Delta) = \operatorname{res}\delta\chi$ (@prop:tcoh-cor-res). Trên $\widehat{H}^0$, ánh xạ đối hạn chế là $[a] \mapsto [N_{K'/K}a]$ (@prop:tcoh-res-cor-low). Ta dùng phần 4 của @prop:clfm-cup-rules và @prop:clfm-cor:
$$ \begin{aligned} \chi\big(\operatorname{rec}_{L/K}(N_{K'/K}a)\big) &= \operatorname{inv}_{L/K}(\operatorname{cor} a \cup \delta\chi) = \operatorname{inv}_{L/K}\big(\operatorname{cor}(a \cup \operatorname{res}\delta\chi)\big) \\ &= \operatorname{inv}_{L/K'}\big(a \cup \delta(\chi|_\Delta)\big) = \chi\big(\operatorname{rec}_{L/K'}(a)\big) . \end{aligned} $$
Giá trị cuối cùng là $\chi(\iota\operatorname{rec}_{L/K'}(a))$.

*Phần 3.* Cho $g = \operatorname{rec}_{L/K}(a)$, nên lớp của $a$ trong $\widehat{H}^0(L/K)$ là $\bar g \cup u_{L/K}$. Ánh xạ hạn chế trên $\widehat{H}^0$ là $[a] \mapsto [a]$ (@prop:tcoh-res-cor-low). Theo phần 3 của @prop:clfm-cup-rules và phần 1 của @prop:clfm-fundamental-class, lớp của $a$ trong $\widehat{H}^0(L/K')$ là
$$ \operatorname{res}(\bar g \cup u_{L/K}) = \operatorname{res}\bar g \cup \operatorname{res}u_{L/K} = \overline{\operatorname{Ver}(g)} \cup u_{L/K'} . $$
Theo định nghĩa của $\operatorname{rec}_{L/K'}$, điều này nói rằng $\operatorname{rec}_{L/K'}(a) = \operatorname{Ver}(g)$.

*Phần 4.* Phép liên hợp của Chương 1 làm việc bên trong một nhóm hữu hạn, nên trước hết ta chuyển sang một nhóm như vậy. Nhóm con $G_L$ chỉ có hữu hạn nhóm liên hợp $\tau G_L \tau^{-1}$, vì nhóm liên hợp chỉ phụ thuộc vào lớp kề $\tau G_L$. Giao của chúng là một nhóm con chuẩn tắc mở $G_\Omega$ của $G$, với một trường $\Omega \supseteq L$. Cho $K_0$ là trường với $G_{K_0} = G$. Đặt $\Pi = \operatorname{Gal}(\Omega/K_0) = G/G_\Omega$ và cho $\bar\sigma$ là ảnh của $\sigma$. Khi đó $H = \operatorname{Gal}(\Omega/K)$ và $H' = \operatorname{Gal}(\Omega/\sigma K) = \bar\sigma H\bar\sigma^{-1}$ là các nhóm con của $\Pi$. Ta viết $c_\sigma$ cho ánh xạ $c_{\bar\sigma}$ của @prop:tcoh-conjugation từ $H$ đến $H'$.

Bước 1: $c_\sigma$ trên $H^1$. Cho $A$ là một $\Pi$-môđun, và cho $f$ là một đồng cấu chéo $H \to A$. Ta chỉ ra rằng $c_\sigma[f]$ là lớp của $f'(h') = \sigma f(\sigma^{-1}h'\sigma)$. Dãy thứ hai của @eq:tcoh-shift cho một đồng cấu nối toàn ánh $\delta\colon \widehat{H}^0(H, J \otimes A) \to H^1(H, A)$, với $J = J_\Pi$. Vậy $[f] = \delta[m]$ với một $m \in (J \otimes A)^H$ nào đó. Theo @prop:tcoh-agree, $\delta$ là đồng cấu nối của đối đồng điều thông thường: nâng $m$ lên $\tilde m \in \mathbb{Z}[\Pi] \otimes A$, và khi đó $f(h) = h\tilde m - \tilde m$, sai khác một đối bờ. Theo phần 1 của @prop:tcoh-conjugation, và vì $c_\sigma$ giao hoán với $\delta$, ta có $c_\sigma[f] = \delta[\sigma m]$. Phần tử $\sigma\tilde m$ nâng $\sigma m$, nên $\delta[\sigma m]$ là lớp của
$$ h' \mapsto h'\sigma\tilde m - \sigma\tilde m = \sigma\big((\sigma^{-1}h'\sigma)\tilde m - \tilde m\big) , $$
và ánh xạ này là $f'$, sai khác một đối bờ. Với một đặc trưng $\psi$ của $H$ với giá trị trong $\mathbb{Q}/\mathbb{Z}$, điều này cho $c_\sigma\psi = \psi(\sigma^{-1} \cdot \sigma)$.

Bước 2: $c_\sigma$ giữ nguyên bất biến. Cho $x \in H^2(\Omega/K)$. Theo phần 1 của @prop:clfm-fundamental-class, $u_{\Omega/K} = \operatorname{res}^\Pi_H u_{\Omega/K_0}$, và lớp này sinh ra $H^2(\Omega/K)$, nên $x = k\operatorname{res}^\Pi_H u_{\Omega/K_0}$. Theo phần 3 của @prop:tcoh-conjugation,
$$ c_\sigma x = k\operatorname{res}^\Pi_{H'}u_{\Omega/K_0} = k u_{\Omega/\sigma K} . $$
Vì $[\Omega : \sigma K] = [\Omega : K]$, ta được $\operatorname{inv}_{\Omega/\sigma K}(c_\sigma x) = k/[\Omega : K] = \operatorname{inv}_{\Omega/K}(x)$.

Bước 3: tầng $\Omega/K$. Cho $\chi$ là một đặc trưng của $H'$, và cho $\chi^\sigma(h) = \chi(\sigma h\sigma^{-1})$, một đặc trưng của $H$. Theo bước 1, $c_\sigma\delta\chi^\sigma = \delta c_\sigma\chi^\sigma = \delta\chi$. Theo phần 1 của @prop:tcoh-conjugation, $c_\sigma[a] = [\sigma a]$ trong $\widehat{H}^0$. Theo phần 5 của @prop:clfm-cup-rules, bước 2 và @prop:clfm-character-formula,
$$ \begin{aligned} \chi\big(\operatorname{rec}_{\Omega/\sigma K}(\sigma a)\big) &= \operatorname{inv}_{\Omega/\sigma K}\big(c_\sigma(a \cup \delta\chi^\sigma)\big) = \operatorname{inv}_{\Omega/K}(a \cup \delta\chi^\sigma) \\ &= \chi^\sigma\big(\operatorname{rec}_{\Omega/K}(a)\big) = \chi\big(\sigma\operatorname{rec}_{\Omega/K}(a)\sigma^{-1}\big) . \end{aligned} $$
Vậy $\operatorname{rec}_{\Omega/\sigma K}(\sigma a) = \sigma\operatorname{rec}_{\Omega/K}(a)\sigma^{-1}$ trong $H'^{\mathrm{ab}}$.

Bước 4: tầng $L/K$. Các phép chiếu $\pi\colon H \to \operatorname{Gal}(L/K)$ và $\pi'\colon H' \to \operatorname{Gal}(\sigma L/\sigma K)$ thỏa mãn $\pi'(\sigma x\sigma^{-1}) = \sigma\pi(x)\sigma^{-1}$, vì cả hai vế đều là lớp kề của $\sigma x\sigma^{-1}$. Theo phần 1 cho $K \subseteq L \subseteq \Omega$ và cho $\sigma K \subseteq \sigma L \subseteq \Omega$, và theo bước 3,
$$ \operatorname{rec}_{\sigma L/\sigma K}(\sigma a) = \pi'\big(\sigma\operatorname{rec}_{\Omega/K}(a)\sigma^{-1}\big) = \sigma\,\pi\big(\operatorname{rec}_{\Omega/K}(a)\big)\sigma^{-1} = \sigma\operatorname{rec}_{L/K}(a)\sigma^{-1} . $$
:::

Với $\sigma \in G_K$, phần 4 nói rằng $\operatorname{rec}_{L/K}(a)$ và liên hợp của nó bởi $\sigma$ trùng nhau trong $\operatorname{Gal}(L/K)^{\mathrm{ab}}$. Điều này không có gì mới, vì $\operatorname{Gal}(L/K)^{\mathrm{ab}}$ là abel. Nội dung của phần 4 nằm ở các phần tử $\sigma \notin G_K$, là các phần tử di chuyển tầng.

## Lại các trường hữu hạn

::: example ex:clfm-zhat-functorial (Bốn quy tắc cho các trường hữu hạn)
Lấy $(\widehat{\mathbb{Z}}, \mathbb{Z})$ với $K = K_1$, $K' = K_2$, $L = K_6$ và $M = K_{12}$. Theo @ex:clfm-zhat-rec, $\operatorname{rec}_{K_n/K_m}(a) = aF_{K_m}$, và $F_{K_m} = m$ trong $\widehat{\mathbb{Z}}/n\widehat{\mathbb{Z}}$. Ta viết các nhóm Galois theo lối cộng.

1. $\operatorname{rec}_{K_{12}/K_1}(a) = a + 12\widehat{\mathbb{Z}}$ chiếu xuống $a + 6\widehat{\mathbb{Z}} = \operatorname{rec}_{K_6/K_1}(a)$.
2. $N_{K_2/K_1}$ là phép nhân với $2$. Vậy $\operatorname{rec}_{K_6/K_1}(N_{K_2/K_1}a) = 2a + 6\widehat{\mathbb{Z}}$. Và $\operatorname{rec}_{K_6/K_2}(a) = aF_{K_2} = 2a + 6\widehat{\mathbb{Z}}$.
3. $C_{K_1} \subseteq C_{K_2}$ là ánh xạ đồng nhất của $\mathbb{Z}$. Nhóm $\operatorname{Gal}(K_6/K_1)$ là abel, nên @thm:tcoh-transfer cho $\operatorname{Ver}(g) = [K_2 : K_1]g = 2g$. Thật vậy, trong một nhóm abel, tổng của các phần tử $h(g, t) = t + g - t'$ là $[G : H]g$, vì $t'$ chạy qua các đại diện khi $t$ chạy qua chúng. Vậy $\operatorname{Ver}(\operatorname{rec}_{K_6/K_1}(a)) = 2a + 6\widehat{\mathbb{Z}} = \operatorname{rec}_{K_6/K_2}(a)$. Nói bằng lời: đồng cấu chuyển gửi Frobenius của $K_1$ đến Frobenius của $K_2$.
4. $\widehat{\mathbb{Z}}$ là abel và $\mathbb{Z}$ có tác động tầm thường, nên cả hai vế của phần 4 đều là $\operatorname{rec}_{L/K}(a)$.

Tập lệnh của @fig:clfm-functorial kiểm tra ba đẳng thức đầu tiên với mọi $a$ modulo $12$. Nó cũng tính đẳng thức thứ tư với mọi $\sigma$ modulo $12$, nhưng ở đó hai vế là cùng một phần tử, vì nhóm là abel và tác động là tầm thường.
:::

::: check chk:clfm-functoriality
1. Trong phần 2 của @thm:clfm-functorial, lấy $K' = L$. Quy tắc nói gì?
2. Vì sao chứng minh của phần 4 dùng một trường $\Omega$ với $G_\Omega$ chuẩn tắc trong toàn bộ $G$, mà không chỉ trong $G_K$?
3. Trong $(\widehat{\mathbb{Z}}, \mathbb{Z})$, tính $\operatorname{Ver}\colon \operatorname{Gal}(K_{12}/K_2) \to \operatorname{Gal}(K_{12}/K_6)$ tại Frobenius của $K_2$.
:::
