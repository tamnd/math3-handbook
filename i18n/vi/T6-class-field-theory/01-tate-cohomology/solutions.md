---
title: "Lời giải"
source: content/T6-class-field-theory/01-tate-cohomology/solutions.md
source_hash: "b8768201"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tcoh-opening
1. Với $M = \mathbb{Z}$ ta có $M_G = M^G = \mathbb{Z}$, và ánh xạ chuẩn là phép nhân với $n$. Hạt nhân của nó là $0$ và đối hạt nhân của nó là $\mathbb{Z}/n$. Với $M = \mathbb{Z}/n$ ta có $M_G = M^G = \mathbb{Z}/n$, và phép nhân với $n$ bằng $0$. Vậy hạt nhân và đối hạt nhân đều là $\mathbb{Z}/n$.
2. Trong $\mathbb{Z}[G]/\mathbb{Z}N_G$, lớp của $1$ là một cơ sở, và $\tau \cdot 1 = \tau = N_G - 1 \equiv -1$. Với $\mathbb{Z}^-$ ta được $M^G = 0$ và $I_GM = \{\tau m - m\} = 2\mathbb{Z}$, nên ánh xạ chuẩn là ánh xạ không $\mathbb{Z}/2 \to 0$. Ngoài ra $N_G$ tác động như $1 + (-1) = 0$.
3. Ở đây $I_GM = I_G$, nên $\varepsilon$ cho $M_G = \mathbb{Z}[G]/I_G \cong \mathbb{Z}$. Một phần tử được $G$ cố định khi và chỉ khi mọi hệ số của nó bằng nhau, nên $M^G = \mathbb{Z}N_G$. Vì $N_Gx = \varepsilon(x)N_G$, ánh xạ chuẩn là $1 \mapsto N_G$, một đẳng cấu $\mathbb{Z} \to \mathbb{Z}N_G$.
:::

::: answer chk:tcoh-degrees-zero
1. Nếu $2m = m$, thì $m = 0$, nên $M^G = 0$ và $\widehat{H}^0(G, M) = 0$. Chuẩn là phép nhân với $1 + 2 + 4 + 8 = 15 \equiv 0$, nên $\ker(N_G) = M$. Vì $\sigma m - m = m$, ta được $I_GM = M$ và $\widehat{H}^{-1}(G, M) = 0$.
2. Chuẩn $1 + \tau$ tác động trên $\mathbb{Z}^-$ như $0$, nên $\ker(N_G) = \mathbb{Z}$. Nhóm $I_GM$ được sinh bởi $\tau m - m = -2m$, nên nó là $2\mathbb{Z}$. Vậy $\widehat{H}^{-1}(G, \mathbb{Z}^-) = \mathbb{Z}/2$.
3. Các nhóm là $\widehat{H}^{-1}(G, \mathbb{Z}) = 0$, $\widehat{H}^{-1}(G, \mathbb{Z}/2) = \mathbb{Z}/2$, và $\widehat{H}^0 = \mathbb{Z}/2$ với cả ba môđun, và $H^1(G, \mathbb{Z}) = \operatorname{Hom}(G, \mathbb{Z}) = 0$. Ánh xạ $\alpha_*$ trên $\widehat{H}^0$ là phép nhân với $2$ trên $\mathbb{Z}/2$, nên nó bằng $0$. Theo tính khớp, $\delta\colon \widehat{H}^{-1}(G, \mathbb{Z}/2) \to \widehat{H}^0(G, \mathbb{Z})$ là đơn ánh và toàn ánh, và $\beta_*$ trên $\widehat{H}^0$ là đơn ánh và toàn ánh. Vậy $\delta$ và $\beta_*$ là các đẳng cấu. Công thức cho cùng kết quả: $1 \in \mathbb{Z}/2$ được nâng lên $b = 1$, và $N_Gb = 2 = \alpha(1)$.
:::

::: answer chk:tcoh-complete
1. Ở đây $\varepsilon = e_1^* + e_\tau^*$ và $\partial_0(x) = \varepsilon(x)\varepsilon$. Vậy $\partial_0(1) = \partial_0(\tau) = e_1^* + e_\tau^*$, và ma trận là $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$. Qua $e_g^* \mapsto g$, phần tử $\varepsilon$ trở thành $N_G = 1 + \tau$, và $\partial_0(x) = \varepsilon(x)N_G = N_Gx$. Vậy $\partial_0$ là phép nhân với $N_G$.
2. Theo @lem:tcoh-dual-tensor với $P = \mathbb{Z}[G]$, mỗi $f$ là $\Psi(1 \otimes m)$ với $m = f(e_1^*)$. Khi đó $f(\varepsilon) = \sum_g \varepsilon(g)\, gm = N_Gm$.
3. Cả năm nhóm đều là $\mathbb{Z}/n$. Ở bậc $0$, $M^G/N_GM = (\mathbb{Z}/n)/0$. Ở bậc $-1$, $\ker(N_G)/I_GM = (\mathbb{Z}/n)/0$. Theo @thm:grco-cyclic, $H^1 = \ker(N_G)/(\sigma - 1)M = \mathbb{Z}/n$ và $H^2 = M^G/N_GM = \mathbb{Z}/n$. Với $\widehat{H}^{-2} = H_1(G, \mathbb{Z}/n)$, lấy tích tensor của giải thức tuần hoàn trong chứng minh @thm:grco-cyclic với $M$. Mọi ánh xạ của phức $M \leftarrow M \leftarrow M$ đều bằng $0$, vì $\sigma$ tác động như $1$ và $N_G$ như $n = 0$. Vậy $H_1 = \mathbb{Z}/n$.
:::

::: answer chk:tcoh-induced
1. Nhóm $I_G$ là $\mathbb{Z}(\tau - 1)$, và $\tau(\tau - 1) = 1 - \tau$. Vậy $I_G \cong \mathbb{Z}^-$, và $I_G \otimes \mathbb{Z} \cong \mathbb{Z}^-$. Theo @prop:tcoh-shift, $\widehat{H}^1(G, \mathbb{Z}^-) \cong \widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/2$ và $\widehat{H}^{-1}(G, \mathbb{Z}^-) \cong \widehat{H}^{-2}(G, \mathbb{Z}) \cong G^{\mathrm{ab}} = \mathbb{Z}/2$.
2. Nếu $\sum_\sigma \sigma\theta = 0$, thì cơ sở $(\sigma\theta)$ thỏa mãn một hệ thức với mọi hệ số bằng $1$, điều này không thể xảy ra.
3. Nhóm Galois là $\{1, \varphi\}$ với $\varphi(x) = x^2$. Các phần tử $0$ và $1$ không thỏa mãn. Với $\theta = \omega$, các liên hợp là $\omega$ và $\omega^2 = \omega + 1$, một cơ sở. Với $\theta = \omega + 1$, chúng là $\omega + 1$ và $\omega$. Vậy $\theta = \omega$ và $\theta = \omega + 1$.
:::

::: answer chk:tcoh-res-cor
1. Theo @prop:tcoh-res-cor-low, $\operatorname{res}\colon \mathbb{Z}/4 \to \mathbb{Z}/2$ là phép rút gọn $[m] \mapsto [m]$. Ánh xạ đối hạn chế là $[m] \mapsto [N_{G/H}m] = [2m]$, nên nó ánh xạ $\mathbb{Z}/2$ lên $\{0, 2\} \subseteq \mathbb{Z}/4$. Hợp $\operatorname{cor} \circ \operatorname{res}$ là phép nhân với $2 = [G : H]$.
2. Với $T = \{1\}$ ta được $1 \cdot g = g \cdot 1$, nên $h(g, 1) = g$ và $\operatorname{Ver}(g) = g$. Trong @def:tcoh-transfer, ánh xạ hạn chế từ $G$ về $G$ là ánh xạ đồng nhất, vì phép bao hàm của các đối xích là ánh xạ đồng nhất.
3. Lớp kề $Hk$ là $\{k, ik, -k, -ik\} = \{k, -j, -k, j\}$. Vậy $1 \cdot j = (-i)k$, và $kj = -i = (-i) \cdot 1$. Do đó $\operatorname{Ver}(j) = (-i)(-i) = -1$, cùng giá trị như với $T = \{1, j\}$.
:::

::: answer chk:tcoh-cyclic
1. Ở đây $M^G = \ker(N) = \mathbb{Z}/n$, và $NM = (\sigma - 1)M = 0$. Vậy $\widehat{H}^q(G, \mathbb{Z}/n) = \mathbb{Z}/n$ với mọi $q$.
2. Các nhóm của $\mathbb{Z}[G]$ bằng $0$, nên cả hai ánh xạ $\delta$ của lục giác đều là đẳng cấu. Vậy $\widehat{H}^0(G, J_G) \cong \widehat{H}^1(G, \mathbb{Z}) = 0$ có cấp $1$, và $\widehat{H}^1(G, J_G) \cong \widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/4$ có cấp $4$.
3. Môđun này là $\mathbb{Z}[G]$, nên cả hai nhóm đều bằng $0$. Tính trực tiếp: $M^G = \{(a, a)\} = NM$, và $\ker N = \{(a, -a)\} = (\sigma - 1)M$.
:::

::: answer chk:tcoh-herbrand
1. $h(\mathbb{Z}[G]) = h(I_G)\, h(\mathbb{Z})$ cho $1 = h(I_G)\, p$, nên $h(I_G) = 1/p$.
2. $M \cong \mathbb{Z}^r$ là một tổng trực tiếp, và một dãy khớp chẻ ra là khớp, nên $h(M) = h(\mathbb{Z})^r = n^r$ theo @prop:tcoh-herbrand-exact.
3. Theo đáp án của chk:tcoh-induced, $I_G \cong \mathbb{Z}^-$. Cơ sở $1 + \sigma$, $1 - \sigma$ của $\mathbb{R}[G]$ cho $\mathbb{R}[G] \cong \mathbb{R} \oplus \mathbb{R}^-$. Vậy định lý áp dụng được, và $h(\mathbb{Z})\, h(\mathbb{Z}^-) = 2 \cdot \frac12 = 1 = h(\mathbb{Z}[G])$.
:::

::: answer chk:tcoh-cohomologically-trivial
1. Các nhóm con là $1$ và $G$. Mọi nhóm Tate của nhóm tầm thường đều bằng $0$, và theo @thm:tcoh-periodic, mỗi nhóm Tate trên $G$ là $\widehat{H}^0$ hoặc $\widehat{H}^1$.
2. Theo @prop:tcoh-shift, $\widehat{H}^{q+1}(H, I_G \otimes M) \cong \widehat{H}^q(H, M) = 0$ và $\widehat{H}^q(H, J_G \otimes M) \cong \widehat{H}^{q+1}(H, M) = 0$ với mọi $q$ và mọi $H$.
3. Bước 1 dùng việc $G/H$ là cyclic, cho tính tuần hoàn. Các Bước 1 và 2 dùng việc $G$ là một $p$-nhóm, cho nhóm con chuẩn tắc có chỉ số $p$ và cho phép quy nạp. Bước 3 đưa một nhóm tổng quát về các nhóm con Sylow của nó.
:::

::: answer chk:tcoh-computing
1. Bậc $-3$ ứng với $k = 2$, nên hạng là $(6 - 1)^2 = 25$.
2. Bậc $-2$ có một ký hiệu duy nhất $[\tau]$, và bậc $-1$ có ký hiệu rỗng. Theo @eq:tcoh-boundary, $[\tau] \otimes m \mapsto [\,] \otimes \tau^{-1}m - [\,] \otimes m = 0$, nên ma trận là $(0)$. Ánh xạ từ bậc $-1$ đến bậc $0$ là $N_G = 2$, là đơn ánh, nên $\widehat{H}^{-1} = 0$. Ánh xạ từ bậc $-3$ gửi $[\tau | \tau] \otimes m$ đến $[\tau] \otimes m - [1] \otimes m + [\tau] \otimes m = 2[\tau] \otimes m$, vì $[1] = 0$. Vậy $\widehat{H}^{-2} = \mathbb{Z}/2$.
3. Theo @prop:qfld-units, các phần tử khả nghịch là $\pm\varepsilon^k$ với $\varepsilon = 2 + \sqrt 3$, và $\sigma(\varepsilon) = \varepsilon^{-1}$. Mọi chuẩn đều bằng $1$, nên $\widehat{H}^0 = \{\pm 1\}/\{1\}$ có cấp $2$. Các thương $\sigma(u)/u$ là các lũy thừa $\varepsilon^{-2k}$, nên $\widehat{H}^1 = E/\langle \varepsilon^2 \rangle$ có cấp $4$. Vậy $h = 2/4 = 1/2$.
:::

## Bài tập

::: solution exr:tcoh-trivial-module
Ở đây $A^G = A$ và $N_G$ là phép nhân với $n$, nên $\widehat{H}^0(G, A) = A/nA$. Mỗi $ga - a$ bằng $0$, nên $I_GA = 0$ và $\widehat{H}^{-1}(G, A) = \ker(n) = A[n]$.
:::

::: solution exr:tcoh-complex-norm
Nhóm bất biến là $\mathbb{R}$, và $N_G(z) = 2\operatorname{Re} z$ nhận mọi giá trị thực. Vậy $\widehat{H}^0 = 0$. Hạt nhân của $N_G$ là $i\mathbb{R}$, và $I_G\mathbb{C} = \{\bar z - z\} = i\mathbb{R}$. Vậy $\widehat{H}^{-1} = 0$. Điều này phù hợp với @cor:tcoh-additive cho $\mathbb{C}/\mathbb{R}$.
:::

::: solution exr:tcoh-rationals
Phép nhân với $\lvert G \rvert$ là một tự đẳng cấu của môđun $\mathbb{Q}$. Vì $\operatorname{Hom}_G(X_q, -)$ là cộng tính, nó cảm sinh phép nhân với $\lvert G \rvert$ trên $\widehat{H}^q(G, \mathbb{Q})$, và phép nhân này do đó là song ánh. Theo @cor:tcoh-killed, nó cũng bằng $0$, nên $\widehat{H}^q(G, \mathbb{Q}) = 0$. Trong dãy khớp dài của $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$, mỗi $\delta\colon \widehat{H}^q(G, \mathbb{Q}/\mathbb{Z}) \to \widehat{H}^{q+1}(G, \mathbb{Z})$ nằm giữa hai nhóm bằng $0$, nên nó là một đẳng cấu. Với $q = 1$: một đồng cấu chéo vào một môđun có tác động tầm thường là một đồng cấu, và các đồng cấu chéo chính bằng $0$. Vậy $H^2(G, \mathbb{Z}) \cong H^1(G, \mathbb{Q}/\mathbb{Z}) = \operatorname{Hom}(G, \mathbb{Q}/\mathbb{Z})$.
:::

::: solution exr:tcoh-minus-two
Theo @prop:tcoh-agree và @prop:grco-h1-homology, $\widehat{H}^{-2}(G, \mathbb{Z}) \cong G^{\mathrm{ab}}$. Với $S_3$, nhóm con hoán tử là $A_3$, nên $G^{\mathrm{ab}} \cong \mathbb{Z}/2$. Với $Q_8$, hoán tử $iji^{-1}j^{-1} = k \cdot k = -1$, nên nhóm con hoán tử là $\{\pm 1\}$. Nhóm thương có cấp $4$, và mỗi bình phương nằm trong $\{\pm 1\}$, nên $Q_8^{\mathrm{ab}} \cong (\mathbb{Z}/2)^2$. Cả hai đều phù hợp với bảng.
:::

::: solution exr:tcoh-f16
Các liên hợp của $a^3$ là $a^3$, $a^6 = a^3 + a^2$, $a^{12} = (a^3 + a^2)^2 = a^3 + a^2 + a + 1$ và $a^{24} = a^9 = a^3 + a$. Chỉ $a^{12}$ có hệ số của $1$ khác $0$, nên một hệ thức không thể chứa nó. Trong ba phần tử còn lại, chỉ $a^6$ chứa $a^2$ và chỉ $a^9$ chứa $a$, nên chúng cũng bị loại, và $a^3 \neq 0$. Vậy các liên hợp là độc lập. Về số lượng: theo chứng minh của @thm:tcoh-normal-basis, $L \cong \mathbb{F}_2[x]/(x^4 - 1)$ như một môđun trên $\mathbb{F}_2[x]$, và các phần tử chuẩn tắc tương ứng với các phần tử sinh, tức là các phần tử khả nghịch. Vì $x^4 - 1 = (x + 1)^4$, các phần tử khả nghịch là $8$ lớp có giá trị $1$ tại $x = 1$. Chương trình xác nhận số lượng này; hàm `NormalElements` của @sec:tcoh-computing là một chương trình như vậy.
:::

::: solution exr:tcoh-permutation
Ở đây $H$ tác động lên $\mathbb{Z}$ bằng tác động tầm thường, nên $\operatorname{Coind}_H^G\mathbb{Z}$ là nhóm các ánh xạ $\varphi\colon G \to \mathbb{Z}$ hằng trên các lớp kề phải $Hx$, với $(g\varphi)(x) = \varphi(xg)$. Đặt $\Phi(\varphi) = \sum_{Hx} \varphi(x)\, x^{-1}H$. Ánh xạ này được định nghĩa tốt, vì $(hx)^{-1}H = x^{-1}H$, và là song ánh, vì $Hx \mapsto x^{-1}H$ là một song ánh giữa các lớp kề. Với $y = xg$ ta được $\Phi(g\varphi) = \sum_{Hy} \varphi(y)\, gy^{-1}H = g\Phi(\varphi)$. Theo @thm:tcoh-shapiro, $\widehat{H}^q(G, \mathbb{Z}[G/H]) \cong \widehat{H}^q(H, \mathbb{Z})$. Nhóm $H$ là cyclic, nên theo @ex:tcoh-cyclic-integers các nhóm này là $\mathbb{Z}/\lvert H \rvert$ với $q = 0$ và $0$ với $q = 1$. Vậy $h(\mathbb{Z}[G/H]) = \lvert H \rvert$.
:::

::: solution exr:tcoh-abelian-transfer
Trong một nhóm abel, $h(g, t) = tgt'^{-1}$. Ánh xạ $t \mapsto t'$ là một hoán vị của $T$, nên $\prod_t h(g, t) = g^{[G : H]} \prod_t t \prod_t t'^{-1} = g^{[G : H]}$.
:::

::: solution exr:tcoh-odd-degrees
Theo @thm:tcoh-periodic, các nhóm ở bậc lẻ là $\ker(N)/(\sigma - 1)\mathbb{Z}$, và $N = n$ là đơn ánh trên $\mathbb{Z}$. Vậy chúng bằng $0$. Với $(\mathbb{Z}/2)^2$, bảng của @sec:tcoh-computing cho $\widehat{H}^{-3} = \mathbb{Z}/2$, trong khi $\widehat{H}^{-1} = 0$. Vậy các nhóm không có chu kỳ $2$. Các bậc $0$ và $2$, với $\mathbb{Z}/4$ và $(\mathbb{Z}/2)^2$, cũng cho thấy điều này.
:::

::: solution exr:tcoh-c2-periodic
Theo đáp án của chk:tcoh-induced, $I_G \cong \mathbb{Z}^-$. Với tác động chéo, $\tau(1 \otimes 1) = (-1) \otimes (-1) = 1 \otimes 1$, nên $I_G \otimes I_G \cong \mathbb{Z}$ với tác động tầm thường. Áp dụng @prop:tcoh-shift hai lần: $\widehat{H}^q(G, M) \cong \widehat{H}^{q+1}(G, I_G \otimes M) \cong \widehat{H}^{q+2}(G, I_G \otimes I_G \otimes M) \cong \widehat{H}^{q+2}(G, M)$, trong đó bước cuối dùng $G$-đẳng cấu $I_G \otimes I_G \otimes M \cong \mathbb{Z} \otimes M = M$.
:::

::: solution exr:tcoh-lattice
Cho $M' = \mathbb{Z}^a \oplus \mathbb{Z}[G]^b$. Khi đó $M'_{\mathbb{R}} \cong M_{\mathbb{R}}$, nên @thm:tcoh-herbrand-lattice cho $h(M) = h(M')$. Một tổng trực tiếp là một dãy khớp chẻ ra, nên @prop:tcoh-herbrand-exact cho $h(M') = h(\mathbb{Z})^a h(\mathbb{Z}[G])^b = p^a$. Với $p = 2$, mỗi $v \in M_{\mathbb{R}}$ là $\frac12(v + \sigma v) + \frac12(v - \sigma v)$, nên $M_{\mathbb{R}}$ là tổng của hai không gian riêng, có số chiều $a$ và $b$. Vậy $M_{\mathbb{R}} \cong (\mathbb{Z}^a \oplus (\mathbb{Z}^-)^b)_{\mathbb{R}}$, và $h(M) = 2^a (1/2)^b$ theo @ex:tcoh-herbrand-first.
:::

::: solution exr:tcoh-divisible
Cho $n = \lvert G \rvert$ và cho $H$ là một nhóm con. Phép nhân với $n$ là một tự đẳng cấu của $H$-môđun $M$, nên nó cảm sinh một song ánh của $\widehat{H}^q(H, M)$, và song ánh này là phép nhân với $n$. Theo @cor:tcoh-killed, $\lvert H \rvert$ triệt tiêu nhóm này, và $\lvert H \rvert$ chia hết $n$. Vậy phép nhân với $n$ vừa là song ánh vừa bằng $0$, và nhóm này bằng $0$.
:::

::: solution exr:tcoh-inf-res-fails
Trước hết, $H^1(H, M) = \operatorname{Hom}(H, \mathbb{Z}/2) \cong \mathbb{Z}/2$. Trên $G/H = \{0, 1\}$, cho $f(1, 1) = 1$ và $f(x, y) = 0$ trong các trường hợp khác. Đây là số nhớ của phép cộng $x, y \in \{0, 1\}$, và tính kết hợp của phép cộng các số nguyên cho thấy rằng $f$ là một đối chu trình. Nếu $f = \delta\varphi$ với $\delta\varphi(x, y) = \varphi(y) - \varphi(x + y) + \varphi(x)$, thì $0 = f(0, 0) = \varphi(0)$, và $1 = f(1, 1) = 2\varphi(1) - \varphi(0) = 0$, một mâu thuẫn. Vậy $[f] \neq 0$ trong $H^2(G/H, M)$. Ảnh của nó qua ánh xạ nâng là $f'$, với $f'(x, y) = 1$ khi và chỉ khi $x$ và $y$ đều lẻ. Cho $\varphi(x)$ là chữ số nhị phân thứ hai của $x \in \{0, 1, 2, 3\}$, nên $\varphi = (0, 0, 1, 1)$. Chữ số thứ hai của $x + y$ theo môđun $4$ là $\varphi(x) + \varphi(y)$ cộng với số nhớ từ chữ số thứ nhất, tức là $f'(x, y)$. Vậy $f' = \delta\varphi$, và $\operatorname{inf}[f] = 0$.
:::

::: solution exr:tcoh-klein
Lời giải này do chúng tôi viết. Cho $G = \langle s \rangle \times \langle t \rangle$. Với $\langle s \rangle$, cho $P^s$ là giải thức tuần hoàn với $\mathbb{Z}[\langle s \rangle]$ ở mỗi bậc $i \geq 0$, với các ánh xạ $s - 1$ đi ra từ các $i$ lẻ và $1 + s$ đi ra từ các $i \geq 2$ chẵn; với $t$ cũng vậy.

*Giải thức.* Cho $P = P^s \otimes P^t$, với $d(x \otimes y) = dx \otimes y + (-1)^i x \otimes dy$ khi $x$ có bậc $i$, và với $G$ tác động theo từng nhân tử. Bậc $n$ của nó là $\bigoplus_{i + j = n} \mathbb{Z}[\langle s \rangle] \otimes \mathbb{Z}[\langle t \rangle]$, tức là $\mathbb{Z}[G]^{n+1}$ với cơ sở $e_{ij} = 1 \otimes 1$. Trên $\mathbb{Z}$, $P^s$ tương đương đồng luân với $\mathbb{Z}$ đặt ở bậc $0$ (như trong Bước 2 của @prop:tcoh-induced-trivial), và tích tensor giữ các tương đương đồng luân. Vậy $P \simeq \mathbb{Z} \otimes \mathbb{Z} = \mathbb{Z}$, và $P$ là một giải thức tự do của $\mathbb{Z}$ trên $\mathbb{Z}[G]$.

*Các đối xích.* Một $G$-ánh xạ $f\colon P_n \to \mathbb{Z}$ được xác định bởi vectơ các giá trị $f_{ij} = f(e_{ij})$ của nó. Vì $f((s - 1)e) = 0$ và $f((1 + s)e) = 2f(e)$, đối bờ $\delta_n$ từ bậc $n$ đến bậc $n + 1$ là $(\delta_n f)_{ij} = c_i f_{i-1,j} + (-1)^i c_j f_{i,j-1}$ với $i + j = n + 1$, trong đó $c_k = 2$ với $k \geq 2$ chẵn và $c_k = 0$ trong các trường hợp khác. Vậy $\delta_n = 2D_n$, trong đó $D_n$ có các phần tử $0$ và $\pm 1$. Cho $r_n$ là hạng của $D_n$.

*Tính bão hòa.* Một cột $(k, l)$ của $D_n$ có các phần tử khác $0$ chỉ có thể nằm ở các hàng $(k + 1, l)$ và $(k, l + 1)$. Vậy đồ thị của các phần tử khác $0$ là một đường đi, không có chu trình. Khi đó trong một ma trận con vuông, có một hàng hoặc một cột có nhiều nhất một phần tử khác $0$, và bằng quy nạp, mọi định thức con đều bằng $0$ hoặc $\pm 1$. Vậy dạng chuẩn Smith của $D_n$ chỉ có các phần tử khác $0$ bằng $1$ (@thm:fab-smith), và $\operatorname{im} D_n$ là bão hòa. Điều tương tự đúng với ma trận chuyển vị.

*Đối đồng điều.* Theo @exr:tcoh-rationals, $\widehat{H}^n(G, \mathbb{Q}) = 0$ với $n \geq 1$. Vậy $\ker \delta_n$ và $\operatorname{im} D_{n-1}$ sinh ra cùng một $\mathbb{Q}$-không gian. Cả hai đều bão hòa, nên chúng bằng nhau, và $H^n(G, \mathbb{Z}) = \operatorname{im} D_{n-1}/2\operatorname{im} D_{n-1} \cong (\mathbb{Z}/2)^{r_{n-1}}$. Vì $c_1 = 0$, ta có $r_0 = 0$, và tính khớp trên $\mathbb{Q}$ tại bậc $n \geq 1$ cho $r_{n-1} + r_n = n + 1$, nên $r_{2k-1} = k + 1$ và $r_{2k} = k$. Điều này cho $H^{2k} = (\mathbb{Z}/2)^{k+1}$ và $H^{2k+1} = (\mathbb{Z}/2)^k$.

*Đồng điều.* Phức $P \otimes_G \mathbb{Z}$ có cùng các cơ sở, và vì $(s - 1)e \otimes 1 = e \otimes (s^{-1} - 1)1 = 0$, toán tử bờ của nó từ bậc $n + 1$ đến bậc $n$ là ma trận chuyển vị của $\delta_n$. Cùng lập luận đó với $\widehat{H}^{-n-1}(G, \mathbb{Q}) = 0$ cho $H_n(G, \mathbb{Z}) \cong (\mathbb{Z}/2)^{r_n}$ với $n \geq 1$. Vậy $\widehat{H}^{-2k} = H_{2k-1} \cong (\mathbb{Z}/2)^{k+1}$ và $\widehat{H}^{-2k-1} = H_{2k} \cong (\mathbb{Z}/2)^k$. Cuối cùng $\widehat{H}^0 = \mathbb{Z}/4$ và $\widehat{H}^{-1} = 0$ theo @ex:tcoh-low-examples.
:::

::: solution exr:tcoh-period-four
Cho $X_q = F_{q \bmod 4}$, với các ánh xạ đã cho và với chỗ nối $F_0 \to \mathbb{Z} \to F_3$ từ bậc $0$ đến bậc $-1$. Như trong nhận xét sau @def:tcoh-complete-resolution, $X$ khớp tại $F_0$ và tại $F_3$, nên nó là một giải thức đầy đủ, và $X_{q+4} = X_q$ với cùng các ánh xạ. Vậy $\operatorname{Hom}_G(X, M)$ lặp lại với chu kỳ $4$, và $\widehat{H}^q \cong \widehat{H}^{q+4}$. Với $M = \mathbb{Z}$: $\widehat{H}^0 = \mathbb{Z}/\lvert G \rvert$ và $\widehat{H}^{-1} = 0$ theo @ex:tcoh-low-examples, $\widehat{H}^{-2} \cong G^{\mathrm{ab}}$ theo @prop:tcoh-agree và @prop:grco-h1-homology, và $\widehat{H}^1 = \operatorname{Hom}(G, \mathbb{Z}) = 0$ vì $G$ hữu hạn. Hàng của $Q_8$ trong bảng phù hợp với quy luật này ở các bậc từ $-3$ đến $3$. Điều này không chứng minh rằng $Q_8$ có một dãy như vậy.
:::

::: solution exr:tcoh-real-quadratic-units
Theo @prop:qfld-units, các phần tử khả nghịch là $\pm\varepsilon^k$, và $\sigma(\varepsilon) = N(\varepsilon)\varepsilon^{-1}$. Vậy $E/\{\pm 1\} \cong \mathbb{Z}^-$, và $h(E) = h(\{\pm 1\})\, h(\mathbb{Z}^-) = 1/2$ theo @prop:tcoh-herbrand-exact, @prop:tcoh-herbrand-finite và @ex:tcoh-herbrand-first. Các chuẩn tạo thành nhóm $\{N(\varepsilon)^k\}$. Nếu $N(\varepsilon) = -1$, nhóm này là $\{\pm 1\} = E^G$, nên $\widehat{H}^0 = 0$ và $\lvert \widehat{H}^1 \rvert = 2$. Nếu $N(\varepsilon) = 1$, nhóm này là $\{1\}$, nên $\widehat{H}^0 \cong \mathbb{Z}/2$ và $\lvert \widehat{H}^1 \rvert = 4$. Một chương trình có thể tìm nghiệm nhỏ nhất của $x^2 - dy^2 = \pm 1$, hoặc của $x^2 - dy^2 = \pm 4$ khi $d \equiv 1 \pmod 4$. Chẳng hạn $1 + \sqrt 2$, $(1 + \sqrt 5)/2$, $3 + \sqrt{10}$ và $(3 + \sqrt{13})/2$ có chuẩn $-1$, và $2 + \sqrt 3$, $5 + 2\sqrt 6$ và $8 + 3\sqrt 7$ có chuẩn $1$.
:::

::: solution exr:tcoh-lean
Khai triển `Representation.norm` thành tổng theo `g` của `ρ g m`. Theo `LinearMap.sum_apply`, đây là tổng của các giá trị, và theo `Representation.trivial_apply`, mỗi giá trị là `m`. Tổng của một hằng trên `Finset.univ` là `Fintype.card G • m`, và `nsmul_eq_mul` biến nó thành tích. Một lời giải có thể là `simp [Representation.norm, Representation.trivial_apply, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]`. Chúng tôi chưa chạy Lean trên nó, nên hãy kiểm tra nó trước khi dựa vào nó.
:::
