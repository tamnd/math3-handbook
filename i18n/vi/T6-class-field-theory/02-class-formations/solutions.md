---
title: "Lời giải"
source: content/T6-class-field-theory/02-class-formations/solutions.md
source_hash: "4db2f977"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:clfm-opening
1. Theo @eq:clfm-model-groups, $\delta\chi \mapsto \chi(F)$ là một đẳng cấu $H^2(G, \mathbb{Z}) \to \frac16\mathbb{Z}/\mathbb{Z}$. Vậy $\delta\chi$ là một phần tử sinh khi và chỉ khi $\chi(F)$ sinh ra $\frac16\mathbb{Z}/\mathbb{Z}$, tức là khi $\chi(F) = \frac16$ hoặc $\chi(F) = \frac56$.
2. Nhóm con $H$ có cấp $2$, nên nó ứng với mở rộng con có bậc $6/2 = 3$, tức là $k_3$. Phép hạn chế giao hoán với $\delta$, nên $\operatorname{res}\delta\chi_0 = \delta(\chi_0|_H)$. Ở đây $\chi_0(F^3) = \frac36 = \frac12$, nên $\chi_0|_H$ là đặc trưng khác không của $H$, và $\operatorname{res}\delta\chi_0$ sinh ra $H^2(H, \mathbb{Z}) \cong \mathbb{Z}/2$.
3. Theo @def:tcoh-tate-low, $\widehat{H}^{-1}(G, M)$ là hạt nhân của $N_G$ trên $M$ modulo $I_GM$. Với tác động tầm thường, $N_G$ là phép nhân với $n$, có hạt nhân $\frac1n\mathbb{Z}/\mathbb{Z}$, và $(g - 1)m = 0$ với mọi $g$ và $m$. Vậy $I_GM = 0$.
:::

::: answer chk:clfm-cup
1. Theo @prop:clfm-character-cup với $n = 3$ và phần tử nâng $\tilde\chi(\sigma^2) = \frac23$, ta được $\overline{\sigma^2} \cup \delta\chi = 3 \cdot \frac23 + 3\mathbb{Z} = 2 + 3\mathbb{Z}$.
2. Chuẩn $1 + \tau$ tác động lên $\mathbb{Z}^-$ như $x \mapsto x - x = 0$, và $I_G\mathbb{Z}^- = (\tau - 1)\mathbb{Z}^- = 2\mathbb{Z}$. Vậy $\widehat{H}^{-1}(G, \mathbb{Z}^-) = \mathbb{Z}/2$, và $b = 1$ cho một lớp. Đặt $f(1) = 0$ và $f(\tau) = 1$. Quy tắc duy nhất cần kiểm tra là $f(\tau^2) = f(\tau) + \tau f(\tau) = 1 - 1 = 0 = f(1)$, nên $f$ là một đồng cấu chéo. Nhóm $G$ tác động lên $\mathbb{Z}^- \otimes \mathbb{Z}^-$ bằng $(-1)(-1) = 1$, nên môđun này là $\mathbb{Z}$ với tác động tầm thường, và $\widehat{H}^0$ của nó là $\mathbb{Z}/2$. Theo @eq:clfm-low, $[b] \cup [f] = -[1 \otimes f(1) + \tau 1 \otimes f(\tau)] = -[(-1) \otimes 1] = [1]$. Đây là phần tử khác không của $\mathbb{Z}/2$.
3. Dùng dãy thứ hai, $0 \to I_G \otimes A_k \to \mathbb{Z}[G] \otimes A_k \to A_k \to 0$. Đồng cấu nối của nó đi từ bậc $-3$ đến bậc $-2$, nên nó dời lớp về phía $0$. Phép quy nạp cho $\delta\mu = \delta\mu'$ trên lớp đó, và ta muốn $\mu = \mu'$. Bước này cần $\delta$ là đơn ánh. Điều đó đúng, vì số hạng ở giữa không có đối đồng điều Tate.
:::

::: answer chk:clfm-tate-theorem
1. Cho $\sigma$ sinh ra $G$. Các lớp là $u = \delta\chi$ với $\chi(\sigma) = \frac bn$ và $\gcd(b, n) = 1$, tức là các phần tử sinh của $H^2(G, \mathbb{Z})$. Mỗi nhóm con $H$ là cyclic, $H^1(H, \mathbb{Z}) = \operatorname{Hom}(H, \mathbb{Z}) = 0$, và $H^2(H, \mathbb{Z})$ có cấp $\lvert H \rvert$ theo @eq:grco-characters. Vậy @rem:clfm-tate-generator chỉ ra rằng mọi phần tử sinh $u$ thỏa mãn các giả thiết. Một lớp không phải là phần tử sinh thì không thỏa mãn giả thiết 2 với $H = G$.
2. Môđun $\mathbb{Z}[G]$ là môđun cảm sinh, nên đồng cấu nối của $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ cho $H^2(H, I_G) \cong H^1(H, \mathbb{Z})$. Nhóm này là $\operatorname{Hom}(H, \mathbb{Z})$, và nó bằng $0$ vì $H$ hữu hạn.
3. Nâng $\chi_\tau$ thành $\tilde\chi(1) = 0$ và $\tilde\chi(\tau) = \frac12$. Khi đó $\varphi(\tau, \tau) = \tilde\chi(\tau) - \tilde\chi(1) + \tilde\chi(\tau) = 1$, và $\varphi = 0$ tại các cặp còn lại. Theo @eq:clfm-splitting-action, $\tau x_\tau = x_1 - x_\tau + \varphi(\tau, \tau) = 1 - x_\tau$.
:::

::: answer chk:clfm-class-formations
1. Theo @eq:clfm-zhat-inv, $\operatorname{inv}_{K_{12}/K_2}(\delta\chi) = \chi(F_{K_2}) = \frac56$. Nhóm $\operatorname{Gal}(K_{12}/K_2)$ có cấp $6$, và $\frac56$ sinh ra $\frac16\mathbb{Z}/\mathbb{Z}$ vì $\gcd(5, 6) = 1$. Vậy $\delta\chi$ là một phần tử sinh, và nó bằng $5u_{K_{12}/K_2}$.
2. Cho $\sigma = F_{K_1}$. Lớp $u_{K_2/K_1}$ là $\delta\chi$ với $\chi(\sigma) = \frac12$, và $u_{K_4/K_1}$ là $\delta\psi$ với $\psi(\sigma) = \frac14$. Lấy các phần tử nâng $\tilde\psi(\sigma^k) = \frac k4$ và $\tilde\chi(\sigma^k) = \frac{r}{2}$, với $0 \leq k < 4$ và $r$ là số dư của $k$ modulo $2$. Cho $\varphi_4 = d\tilde\psi$ và $\varphi_2 = d\tilde\chi$ là hai đối chu trình. Khi đó $2\tilde\psi - \tilde\chi \circ \pi$ là đối xích $c(\sigma^k) = \lfloor k/2 \rfloor$, với các giá trị nguyên. Vậy $2\varphi_4 - \inf\varphi_2 = dc$, và $\inf u_{K_2/K_1} = 2u_{K_4/K_1} = [K_4 : K_2]\,u_{K_4/K_1}$.
3. Các chứng minh của các Mục 2.5 và 2.6 dùng định lý của Tate cho mọi tầng. Giả thiết 2 của định lý cần $H^2(L/K)$ là nhóm cyclic cấp $[L : K]$, với một phần tử sinh. Một đơn ánh vào $\mathbb{Q}/\mathbb{Z}$ chỉ cho một nhóm cyclic có một cấp nào đó. Trong @exr:clfm-qz nhóm này bằng $0$.
:::

::: answer chk:clfm-reciprocity
1. Theo @ex:clfm-zhat-rec, $\operatorname{rec}_{K_6/K_1}(4) = 4F_{K_1} = 4 + 6\widehat{\mathbb{Z}}$. Ngoài ra $\operatorname{rec}_{K_6/K_2}(4) = 4F_{K_2} = 8 + 6\widehat{\mathbb{Z}} = 2 + 6\widehat{\mathbb{Z}}$.
2. Cho $a = N_{L/K}b$ với $b \in C_L$. Khi đó lớp $[a]$ trong $\widehat{H}^0(L/K) = C_K/N_{L/K}C_L$ bằng $0$. Tích cup là song tuyến tính, nên $a \cup \delta\chi = [a] \cup \delta\chi = 0 \cup \delta\chi = 0$.
3. Nhóm $\mathbb{Q}/\mathbb{Z}$ là abel, nên mỗi đặc trưng $\chi$ bằng $0$ trên nhóm con hoán tử. Vậy các đặc trưng không thể phân biệt hai phần tử có cùng ảnh trong $\operatorname{Gal}(L/K)^{\mathrm{ab}}$. Các đặc trưng của nhóm abel hữu hạn $\operatorname{Gal}(L/K)^{\mathrm{ab}}$ thì tách được các phần tử của nó.
:::

::: answer chk:clfm-functoriality
1. Với $K' = L$ và $a \in C_L$, quy tắc nói rằng $\operatorname{rec}_{L/K}(N_{L/K}a) = \iota\big(\operatorname{rec}_{L/L}(a)\big) = 1$, vì $\operatorname{Gal}(L/L) = 1$. Vậy nhóm chuẩn nằm trong hạt nhân của $\operatorname{rec}_{L/K}$. Điều này khớp với @thm:clfm-reciprocity.
2. Phần tử $\sigma$ không nhất thiết chuẩn hóa $G_K$ hay $G_L$, nên nó không tác động lên $\operatorname{Gal}(L/K)$. Nhóm $G_\Omega$ là giao của hữu hạn nhóm liên hợp của $G_L$, nên nó mở và chuẩn tắc trong $G$. Khi đó $\Omega/K$ và $\Omega/\sigma K$ đều là các tầng chuẩn tắc. Phép liên hợp bởi $\sigma$ trong $\Pi = G/G_\Omega$ ánh xạ $\operatorname{Gal}(\Omega/K)$ lên $\operatorname{Gal}(\Omega/\sigma K)$, và phần 1 đưa kết quả xuống $L$.
3. Chỉ số của $\operatorname{Gal}(K_{12}/K_6)$ trong $\operatorname{Gal}(K_{12}/K_2)$ là $3$. Với một nhóm abel, đồng cấu chuyển là phép nhân với chỉ số, theo lối cộng. Vậy $\operatorname{Ver}(F_{K_2}) = 3(2 + 12\widehat{\mathbb{Z}}) = 6 + 12\widehat{\mathbb{Z}} = F_{K_6}$.
:::

::: answer chk:clfm-norm-groups
1. Chứng minh dùng nó trong chỉ số của $N_{E/K}C_E$. Vì $\operatorname{Gal}(E/K)$ là abel, $\lvert\operatorname{Gal}(E/K)^{\mathrm{ab}}\rvert = \lvert\operatorname{Gal}(E/K)\rvert = \lvert\Gamma^{\mathrm{ab}}\rvert$.
2. Chỉ số là $\lvert S_3^{\mathrm{ab}} \rvert = 2$, vì nhóm con hoán tử của $S_3$ là nhóm thay phiên $A_3$ cấp $3$.
3. Trường đó là $E = K_3$, vì $\mathcal{N}(K_3) = 3\mathbb{Z}$. Nó nằm trong $K_{12}$ vì $3 \mid 12$.
:::

## Bài tập

::: solution exr:clfm-graded-one
Cho $m\colon \mathbb{Z}/n \otimes \mathbb{Z}/n \to \mathbb{Z}/n$ là ánh xạ $x \otimes y \mapsto xy$. Nó là $G$-tuyến tính, và $m \circ t = m$ với ánh xạ đổi chỗ $t$.

1. Theo phần 2 của @prop:clfm-cup-rules với $p = q = 1$, $t_*(b \cup a) = -\,a \cup b$. Ta áp dụng $m_*$, điều này được phép theo tính chất 1 của @thm:clfm-cup. Vì $m_*t_* = m_*$, ta được $b \cup a = -\,a \cup b$ trong $H^2(G, \mathbb{Z}/n)$.
2. Đặt $b = a$ trong phần 1. Khi đó $a \cup a = -\,a \cup a$, nên $2(a \cup a) = 0$. Nhóm $H^2(G, \mathbb{Z}/n)$ bị triệt tiêu bởi $n$. Khi $n$ lẻ, $2$ khả nghịch modulo $n$, nên $a \cup a = 0$.
:::

::: solution exr:clfm-zhat-rec
1. Theo @ex:clfm-zhat-rec, $\operatorname{rec}_{K_{12}/K_2}(5) = 5F_{K_2} = 5(2 + 12\widehat{\mathbb{Z}}) = 10 + 12\widehat{\mathbb{Z}}$.
2. Vế trái là $\chi(\operatorname{rec}_{K_{12}/K_2}(5))$. Vế phải là $\operatorname{inv}(5 \cup \delta\chi)$. Theo tính song tuyến tính và phần 1 của @prop:clfm-cup-rules, $5 \cup \delta\chi = 5\,\delta\chi$. Theo @eq:clfm-zhat-inv, bất biến của nó là $5\chi(F_{K_2}) = \frac56$. Vậy $\chi(\operatorname{rec}_{K_{12}/K_2}(5)) = \frac56$. Đặc trưng $\chi$ là đơn ánh, và $\chi(5F_{K_2}) = \frac56$, nên điều này khớp với phần 1.
3. Với $a \in C_{K_2} = \mathbb{Z}$, @ex:clfm-zhat-rec cho $\operatorname{rec}_{K_{12}/K_2}(a) = 2a + 12\widehat{\mathbb{Z}}$. Giá trị này bằng $0$ khi và chỉ khi $12 \mid 2a$, tức là khi $a \in 6\mathbb{Z}$. Chuẩn $N_{K_{12}/K_2}$ là phép nhân với $6$, nên $N_{K_{12}/K_2}C_{K_{12}} = 6\mathbb{Z}$. Hai nhóm bằng nhau, như @thm:clfm-reciprocity nói.
:::

::: solution exr:clfm-cyclic-pairing
1. Chuẩn $N_G$ là phép nhân với $n$, và phép này bằng $0$ trên $\mathbb{Z}/n$. Với tác động tầm thường, $I_GB = 0$. Vậy $\widehat{H}^{-1}(G, B) = \mathbb{Z}/n$ và $\widehat{H}^0(G, A \otimes B) = (\mathbb{Z}/n)/n(\mathbb{Z}/n) = \mathbb{Z}/n$. Với tác động tầm thường, các đồng cấu chéo là các đồng cấu, và các đồng cấu chéo chính bằng $0$. Vậy $H^1(G, A) = \operatorname{Hom}(G, \mathbb{Z}/n)$, và $f \mapsto f(\sigma)$ đồng nhất nhóm này với $\mathbb{Z}/n$.
2. Theo @eq:clfm-low, $[f] \cup [b] = \big[\sum_{k=0}^{n-1} f(\sigma^k)\, b\big]$. Vì $f(\sigma^k) = kf(\sigma)$, tổng này là $\frac{n(n-1)}{2} f(\sigma)b$ trong $\mathbb{Z}/n$.
3. Với $n$ lẻ, $\frac{n-1}{2}$ là một số nguyên, nên $\frac{n(n-1)}{2} \equiv 0$ và phép ghép cặp bằng không. Với $n$ chẵn, $\frac{n(n-1)}{2} = \frac n2(n - 1) \equiv -\frac n2 \equiv \frac n2$ modulo $n$. Vậy $[f] \cup [b] = \frac n2 f(\sigma)b$, và giá trị này là $\frac n2 \neq 0$ khi $f(\sigma) = b = 1$. Phép ghép cặp $(x, y) \mapsto \frac n2 xy$ trên $\mathbb{Z}/n$ có $2$ trong hạt nhân trái của nó. Vậy nó đồng nhất mỗi nhóm với đối ngẫu của nhóm kia khi và chỉ khi $2 = 0$ trong $\mathbb{Z}/n$, tức là khi $n = 2$.
:::

::: solution exr:clfm-cor-res
1. Theo @prop:tcoh-cor-res, $\operatorname{cor} \circ \operatorname{res}$ là phép nhân với $[G_K : G_{K'}] = [K' : K]$. Theo phần 1 của @prop:clfm-fundamental-class, $\operatorname{res} u_{L/K} = u_{L/K'}$, và theo phần 3, $\operatorname{cor} u_{L/K'} = [K' : K]u_{L/K}$. Hai cách cho cùng một kết quả.
2. Nhóm $H^2(L/K')$ là cyclic, sinh bởi $u_{L/K'} = \operatorname{res} u_{L/K}$. Vậy $\operatorname{res}$ là toàn ánh. Ngoài ra $\operatorname{res}(ku_{L/K}) = ku_{L/K'}$, và giá trị này bằng $0$ khi và chỉ khi $[L : K'] \mid k$. Vậy hạt nhân sinh bởi $[L : K']u_{L/K}$, và nó có cấp $[L : K]/[L : K'] = [K' : K]$.
3. Theo phần 3 của @prop:clfm-fundamental-class, $\operatorname{cor}(ku_{L/K'}) = k[K' : K]u_{L/K}$. Giá trị này bằng $0$ khi và chỉ khi $[L : K] \mid k[K' : K]$, tức là khi $[L : K'] \mid k$, tức là khi $ku_{L/K'} = 0$. Vậy $\operatorname{cor}$ là đơn ánh. Ảnh của nó sinh bởi $[K' : K]u_{L/K}$, và ảnh có cấp $[L : K']$.
:::

::: solution exr:clfm-transfer-extreme
1. Phần 2 với $K' = L$ nói rằng $\operatorname{rec}_{L/K}(N_{L/K}a) = 1$ với $a \in C_L$. Đây là một nửa của @thm:clfm-reciprocity: nhóm chuẩn nằm trong hạt nhân. Phần 3 nói rằng $\operatorname{rec}_{L/L}(a) = \operatorname{Ver}(\operatorname{rec}_{L/K}(a))$ trong nhóm tầm thường $\operatorname{Gal}(L/L)$. Cả hai vế đều bằng $1$. Điều này khớp với @thm:clfm-reciprocity cho $L/L$, vì $N_{L/L}$ là ánh xạ đồng nhất và $C_L/N_{L/L}C_L = 0$.
2. Nhóm $S_3^{\mathrm{ab}}$ có cấp $2$, và $A_3$ có cấp $3$. Mọi đồng cấu từ một nhóm cấp $2$ vào một nhóm cấp $3$ đều tầm thường, nên $\operatorname{Ver}$ là tầm thường. Cho $a \in C_K$. Khi đó $a \in C_{K'}$, và theo phần 3 của @thm:clfm-functorial, $\operatorname{rec}_{L/K'}(a) = \operatorname{Ver}(\operatorname{rec}_{L/K}(a)) = 1$. Theo @thm:clfm-reciprocity cho $L/K'$, $a \in N_{L/K'}C_L$.
:::

::: solution exr:clfm-s3
1. Nhóm con hoán tử của $S_3$ là $A_3$. Theo Mục 2.7, mở rộng con abel lớn nhất ứng với $\operatorname{Gal}(L/E) = A_3$, nên nó là $E$. Theo @thm:clfm-reciprocity, $[C_K : N_{L/K}C_L] = \lvert S_3^{\mathrm{ab}} \rvert = 2$.
2. Theo @eq:clfm-norm-tower, $N_{L/K}C_L \subseteq N_{K''/K}C_{K''}$. Cho $a \in C_K$. Khi đó $a \in C_{K''}$, và $N_{K''/K}a = \sum_t ta = 3a$, vì mỗi đại diện $t$ trong ba đại diện của $G_K/G_{K''}$ đều giữ nguyên $a$. Vậy $3a \in N_{K''/K}C_{K''}$. Chỉ số $2$ của phần 1 cho $2a \in N_{L/K}C_L \subseteq N_{K''/K}C_{K''}$. Vậy $a = 3a - 2a \in N_{K''/K}C_{K''}$.
3. Nhóm con $\operatorname{Gal}(L/K'')$ có cấp $2$, và nó không chuẩn tắc trong $S_3$. Vậy $K''/K$ không phải là một tầng chuẩn tắc, và @thm:clfm-norm-limitation không áp dụng cho nó. Ngoài ra, ở đây chỉ số của nhóm chuẩn không bằng bậc: nhóm chuẩn là toàn bộ $C_K$, nhưng $[K'' : K] = 3$.
:::

::: solution exr:clfm-splitting-c2
1. Nâng $\chi_\tau$ thành đối xích $\tilde\chi(1) = 0$, $\tilde\chi(\tau) = \frac12$ với các giá trị trong $\mathbb{Q}$. Khi đó $u$ là lớp của $d\tilde\chi(s, t) = \tilde\chi(t) - \tilde\chi(st) + \tilde\chi(s)$. Giá trị này là $1$ tại $(\tau, \tau)$ và $0$ tại ba cặp còn lại. Nó bằng $0$ tại mọi cặp $(1, s)$ và $(s, 1)$, như @def:clfm-splitting-module yêu cầu.
2. Nhóm $G$ tác động lên $C = \mathbb{Z}$ bằng tác động tầm thường. Theo @eq:clfm-splitting-action, $\tau x_\tau = x_{\tau^2} - x_\tau + \varphi(\tau, \tau) = 1 - x_\tau$, vì $x_1 = 0$.
3. Ma trận của $x_\tau$, $1 - x_\tau$ trong cơ sở $1$, $x_\tau$ có định thức $-1$. Vậy hai phần tử này tạo thành một cơ sở. Theo phần 2, $\tau x_\tau = 1 - x_\tau$ và $\tau(1 - x_\tau) = 1 - (1 - x_\tau) = x_\tau$. Vậy $x_\tau \mapsto 1$ và $1 - x_\tau \mapsto \tau$ cho một $G$-đẳng cấu $C(u) \to \mathbb{Z}[G]$. Môđun $\mathbb{Z}[G]$ là môđun cảm sinh, nên @prop:tcoh-induced-trivial cho $\widehat{H}^q(G, C(u)) = 0$ với mọi $q$. Điều này khớp với bước 2 của chứng minh của @thm:clfm-tate.
:::

::: solution exr:clfm-tate-sylow
Dựng $C(u)$ và dãy @eq:clfm-splitting-sequence như trong Mục 2.3. Bước 2 của chứng minh của @thm:clfm-tate cho một nhóm con $H$ chỉ dùng các giả thiết cho $H$. Vậy $H^1(H, C(u)) = H^2(H, C(u)) = 0$ với mỗi nhóm con $H$ có cấp là lũy thừa của một số nguyên tố.

Cho $p$ là một số nguyên tố, và cho $G_p$ là một $p$-nhóm con Sylow của $G$. Mỗi nhóm con của $G_p$ có cấp là lũy thừa của một số nguyên tố. Vậy @thm:tcoh-vanishing, áp dụng cho nhóm $G_p$, chỉ ra rằng $\widehat{H}^q(G_p, C(u)) = 0$ với mọi $q$. Theo @cor:tcoh-sylow, một phần tử của $\widehat{H}^q(G, C(u))$ có các hạn chế về mọi $G_p$ bằng $0$ thì chính nó bằng $0$. Vậy $\widehat{H}^q(G, C(u)) = 0$ với mọi $q$.

Các bước 3 và 4 của chứng minh chỉ dùng sự triệt tiêu này trên $G$ và môđun $\mathbb{Z}[G]$. Vậy $a \mapsto a \cup u$ là một đẳng cấu $\widehat{H}^q(G, \mathbb{Z}) \to \widehat{H}^{q+2}(G, C)$ với mọi $q$. Mỗi nhóm con $H$ của $G$ thỏa mãn cùng các giả thiết yếu hơn này, nên kết luận cũng đúng với $H$.
:::

::: solution exr:clfm-qz
1. Theo @cor:tcoh-killed, $k$ triệt tiêu $\widehat{H}^q(\Gamma, \mathbb{Q})$. Phép nhân với $k$ là một tự đẳng cấu của môđun $\mathbb{Q}$, nên nó cảm sinh một tự đẳng cấu của $\widehat{H}^q(\Gamma, \mathbb{Q})$. Một ánh xạ vừa bằng $0$ vừa là song ánh chỉ có trên nhóm $0$. Vậy $\widehat{H}^q(\Gamma, \mathbb{Q}) = 0$ với mọi $q$, và dãy khớp dài của @thm:tcoh-long-exact cho các đẳng cấu $\delta\colon \widehat{H}^q(\Gamma, \mathbb{Q}/\mathbb{Z}) \to \widehat{H}^{q+1}(\Gamma, \mathbb{Z})$.
2. Theo phần 1 và @eq:clfm-model-groups, $H^1(\Gamma, \mathbb{Q}/\mathbb{Z}) \cong H^2(\Gamma, \mathbb{Z}) \cong \frac1k\mathbb{Z}/\mathbb{Z}$. Ta có thể thấy điều này trực tiếp: nhóm đó là $\operatorname{Hom}(\Gamma, \mathbb{Q}/\mathbb{Z})$. Theo phần 1 và @thm:tcoh-periodic, $H^2(\Gamma, \mathbb{Q}/\mathbb{Z}) \cong H^3(\Gamma, \mathbb{Z}) \cong H^1(\Gamma, \mathbb{Z}) = \operatorname{Hom}(\Gamma, \mathbb{Z}) = 0$. Vậy tiên đề 1 không thỏa mãn, và không có đẳng cấu nào từ $H^2(K_n/K_m) = 0$ lên $\frac1k\mathbb{Z}/\mathbb{Z}$.
3. Môđun $\mathbb{Q}/\mathbb{Z}$ có đối đồng điều của $\mathbb{Z}$, dời xuống một bậc, nên các nhóm mà một thành hệ lớp cần ở bậc $2$ lại nằm ở bậc $1$.
:::

::: solution exr:clfm-cup-unique
1. Phép nhân với $c$ là tự nhiên, và nó giao hoán với $\delta$. Vậy $c\,(a \cup b)$ có các tính chất 1 và 3. Tính chất 2 yêu cầu $c\,(a \otimes b) = a \otimes b$ trong $\widehat{H}^0(G, A \otimes B)$ với mọi $G$, $A$, $B$, $a$, $b$. Lấy $G$ có cấp $m$ và $A = B = \mathbb{Z}$ với tác động tầm thường. Khi đó $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/m$, và $c \cdot 1 = 1$ trong $\mathbb{Z}/m$ với mọi $m$. Vậy $c = 1$.
2. Tính chất 1 đúng vì $\cup$ và $t_*$ là tự nhiên. Với tính chất 2, $t$ gửi $b \otimes a$ thành $a \otimes b$, và dấu là $1$. Với tính chất 3 theo biến thứ nhất, cho $a \in \widehat{H}^p(G, A'')$. Tính chất 3 của $\cup$ theo biến thứ hai của nó, với $b$ ở bậc $q$, cho
$$ \delta(a \cup' b) = (-1)^{pq}\, t_*\,\delta(b \cup a) = (-1)^{pq}(-1)^q\, t_*(b \cup \delta a) = (-1)^{pq + q + (p+1)q}\, \delta a \cup' b = \delta a \cup' b , $$
vì $pq + q + (p + 1)q = 2pq + 2q$ là số chẵn. Ở đây $t_*$ giao hoán với $\delta$ theo tính tự nhiên của đồng cấu nối. Với biến thứ hai, cho $b \in \widehat{H}^q(G, B'')$. Tính chất 3 của $\cup$ theo biến thứ nhất của nó cho
$$ \delta(a \cup' b) = (-1)^{pq}\, t_*(\delta b \cup a) = (-1)^{pq}(-1)^{p(q+1)}\, a \cup' \delta b = (-1)^p\, a \cup' \delta b . $$
3. Theo tính duy nhất trong @thm:clfm-cup, $\cup' = \cup$. Vậy $(-1)^{pq}\, t_*(b \cup a) = a \cup b$, và đây là phần 2 của @prop:clfm-cup-rules.
:::

::: solution exr:clfm-zp
1. Cho $U$ là một nhóm con mở. Các nhóm $p^k\mathbb{Z}_p$ tạo thành một cơ sở lân cận của $0$, nên $U \supseteq p^k\mathbb{Z}_p$ với một $k$ nào đó. Các nhóm con của $\mathbb{Z}_p/p^k\mathbb{Z}_p \cong \mathbb{Z}/p^k$ là các nhóm $p^j\mathbb{Z}/p^k\mathbb{Z}$ với $j \leq k$. Vậy $U = p^j\mathbb{Z}_p$. Ngược lại, mỗi $p^k\mathbb{Z}_p$ là mở.
2. Làm theo @ex:clfm-zhat với $\mathbb{Z}_p$ thay cho $\widehat{\mathbb{Z}}$ và $p^l$ thay cho $n$. Nhóm $\operatorname{Gal}(K_{p^l}/K_{p^j}) = p^j\mathbb{Z}_p/p^l\mathbb{Z}_p$ là nhóm cyclic cấp $p^{l-j}$, với phần tử sinh $F$. Vậy $H^1 = 0$, và $\delta\chi \mapsto \chi(F)$ là một đẳng cấu lên $\frac{1}{p^{l-j}}\mathbb{Z}/\mathbb{Z}$. Ánh xạ nâng gửi $F$ thành $F$. Với $j \leq j' \leq l$, phần tử sinh của $\operatorname{Gal}(K_{p^l}/K_{p^{j'}})$ là $p^{j'-j}F$, và điều này cho tiên đề 3.
3. Như trong @ex:clfm-zhat-rec, $\operatorname{rec}_{K_{p^l}/K_1}(a) = aF = a + p^l\mathbb{Z}_p$ với $a \in \mathbb{Z}$. Chuẩn là phép nhân với $p^l$, nên nhóm chuẩn của $K_{p^l}/K_1$ là $p^l\mathbb{Z}$.
4. Nhóm con $\ell\mathbb{Z}$ có chỉ số $\ell$ trong $C_{K_1} = \mathbb{Z}$. Theo phần 3, các nhóm chuẩn trên $K_1$ có các chỉ số $p^l$, và không lũy thừa nào của $p$ bằng $\ell$. Vậy $\ell\mathbb{Z}$ không phải là một nhóm chuẩn. Điều này bổ sung cho nhận xét trước @ex:clfm-zhat-lattice.
:::

::: solution exr:clfm-weil
Bài tập này do chúng tôi đặt ra.

1. Ta so sánh hai tích của ba phần tử:
$$ \begin{aligned} \big((a, \sigma)(b, \tau)\big)(c, \rho) &= \big(a + \sigma b + \varphi(\sigma, \tau) + \sigma\tau c + \varphi(\sigma\tau, \rho), \sigma\tau\rho\big) , \\ (a, \sigma)\big((b, \tau)(c, \rho)\big) &= \big(a + \sigma b + \sigma\tau c + \sigma\varphi(\tau, \rho) + \varphi(\sigma, \tau\rho), \sigma\tau\rho\big) . \end{aligned} $$
Chúng bằng nhau theo @eq:clfm-cocycle. Vì $\varphi(1, \tau) = \varphi(\sigma, 1) = 0$, phần tử $(0, 1)$ là phần tử trung hòa ở cả hai phía. Phần tử $(-\sigma^{-1}a - \sigma^{-1}\varphi(\sigma, \sigma^{-1}), \sigma^{-1})$ là một nghịch đảo phải của $(a, \sigma)$. Một tập hợp có một phép nhân kết hợp, một phần tử trung hòa và các nghịch đảo phải là một nhóm. Ngoài ra $(a, 1)(b, 1) = (a + b, 1)$. Ánh xạ $(a, \sigma) \mapsto \sigma$ là một đồng cấu lên $\Gamma$ với hạt nhân $C_L \times \{1\}$.
2. Ta có $(0, \sigma)(a, 1) = (\sigma a, \sigma)$ và $(\sigma a, 1)(0, \sigma) = (\sigma a, \sigma)$, vì $\varphi(\sigma, 1) = \varphi(1, \sigma) = 0$. Vậy $(0, \sigma)(a, 1)(0, \sigma)^{-1} = (\sigma a, 1)$.
3. Đối chu trình này là $d\tilde\chi$ với phần tử nâng $\tilde\chi(\sigma^k) = \frac kn$ của đặc trưng có $\chi(\sigma) = \frac1n$. Vậy nó biểu diễn $u_{K_n/K_1}$ theo @eq:clfm-zhat-inv. Ở đây $C_L = \mathbb{Z}$ với tác động tầm thường. Cho $\psi(a, \sigma^k) = na + k$. Tích $(a, \sigma^k)(b, \sigma^l)$ là $(a + b + \varphi, \sigma^r)$, trong đó $r$ là số dư của $k + l$ modulo $n$ và $k + l = n\varphi + r$. Vậy $\psi$ của tích là $na + nb + n\varphi + r = \psi(a, \sigma^k) + \psi(b, \sigma^l)$. Phép chia có dư chỉ ra rằng $\psi$ là song ánh. Vậy $W \cong \mathbb{Z}$, và $C_L$ trở thành $n\mathbb{Z}$.
:::

::: solution exr:clfm-periodic
1. Cho $g \in \widehat{H}^n(G, \mathbb{Z})$ như trong định nghĩa, và cho $H$ là một nhóm con. Tích cup với $g$ ánh xạ $\widehat{H}^{-n}(G, \mathbb{Z})$ lên $\widehat{H}^0(G, \mathbb{Z})$, nên có $h$ với $g \cup h = 1$. Theo phần 3 của @prop:clfm-cup-rules, $\operatorname{res} g \cup \operatorname{res} h = \operatorname{res} 1 = 1$. Theo phần 2, $\operatorname{res} h \cup \operatorname{res} g = \pm 1$. Với một $H$-môđun $A$, phần 1 cho $\operatorname{res} g \cup (\operatorname{res} h \cup a) = a$ và $\operatorname{res} h \cup (\operatorname{res} g \cup a) = \pm a$. Vậy tích cup với $\operatorname{res} g$ là song ánh, và $H$ có đối đồng điều tuần hoàn.
2. Cho $P = C_p \times C_p$, và giả sử rằng $g \in \widehat{H}^n(P, \mathbb{Z})$ cho tính tuần hoàn. Nếu $n > 0$, thì $H^n(P, \mathbb{Z}) \cong \widehat{H}^0(P, \mathbb{Z}) = \mathbb{Z}/p^2$. Nếu $n < 0$, thì $H^{-n}(P, \mathbb{Z}) \cong \widehat{H}^0(P, \mathbb{Z})$ với $-n \geq 1$. Trong cả hai trường hợp, một nhóm $H^q(P, \mathbb{Z})$ với $q \geq 1$ có một phần tử cấp $p^2$. Điều này mâu thuẫn với sự kiện đã cho. Một nhóm cấp $p^2$ là $C_{p^2}$ hoặc $C_p \times C_p$. Theo phần 1, một nhóm con cấp $p^2$ của một nhóm tuần hoàn là tuần hoàn, nên nó là $C_{p^2}$.
3. Cho $Z_0 = \mathbb{Z}$, cho $Z_i$ là hạt nhân của $F_{i-1} \to F_{i-2}$ với $1 \leq i \leq n - 1$, trong đó $F_{-1} = \mathbb{Z}$, và cho $Z_n = \mathbb{Z}$. Khi đó các dãy $0 \to Z_{i+1} \to F_i \to Z_i \to 0$ là khớp với $0 \leq i \leq n - 1$. Mỗi $Z_i$ là một nhóm con của một nhóm abel tự do, nên nó tự do trên $\mathbb{Z}$. Vậy các dãy vẫn khớp sau khi tensor với $A$. Mỗi $F_i \otimes A$ là một tổng của các bản sao của $\mathbb{Z}[G] \otimes A$, và môđun này là môđun cảm sinh theo @lem:tcoh-diagonal. Vậy $F_i \otimes A$ không có đối đồng điều Tate theo @prop:tcoh-induced-trivial. Vậy các đồng cấu nối cho $\widehat{H}^k(G, Z_i \otimes A) \cong \widehat{H}^{k+1}(G, Z_{i+1} \otimes A)$. Hợp thành của $n$ đẳng cấu này là $\widehat{H}^k(G, A) \cong \widehat{H}^{k+n}(G, A)$. Với mặt cầu, các ô tạo thành các $\mathbb{Z}[G]$-môđun tự do, vì $G$ hoán vị chúng một cách tự do. Các nhóm đồng điều duy nhất là $H_0 = \mathbb{Z}$ và $H_{n-1} = \mathbb{Z}$, với tác động tầm thường.
4. Các nhóm con Sylow $C_2$ và $C_3$ của $S_3$ là cyclic, nên $S_3$ không có nhóm con $C_p \times C_p$. Theo định lý của Cartan và Eilenberg mà [@hambleton2014, Section 2] trích dẫn, $S_3$ có đối đồng điều tuần hoàn. Định lý 2.1 của [@hambleton2014, Section 2], do Milnor [@milnor1957], nói điều sau. Nếu một nhóm hữu hạn tác động tự do bằng các phép đồng phôi lên một đa tạp là một mặt cầu đồng điều mod $2$, thì mỗi nhóm con cấp $2p$ là cyclic. Nhóm $S_3$ có cấp $2 \cdot 3$, và nó không cyclic. Vậy $S_3$ không tác động tự do bằng các phép đồng phôi lên mặt cầu nào, mặc dù nó có đối đồng điều tuần hoàn.
:::

::: solution exr:clfm-compute-c6
Phép kiểm thử `ExampleGroup_Iota` của gói `examples/T6/cup` in ra hai bảng, với $a$ theo các hàng và $b$ theo các cột, từ $0$ đến $n - 1$. Với $n = 6$, các hàng với $a$ chẵn là $0\ 0\ 0\ 0\ 0\ 0$, và các hàng với $a$ lẻ là $0\ 3\ 0\ 3\ 0\ 3$. Vậy giá trị là $3ab$ modulo $6$. Với $n = 5$, mọi giá trị đều bằng $0$. Phép kiểm thử cũng kiểm tra rằng tích cup với $\bar\sigma$ cho cùng giá trị với tổng $\sum_t \varphi(\sigma, t)$ của đối chu trình $\varphi$.

Theo tính song tuyến tính, $x_a \cup x_b = ab\,(x_1 \cup x_1)$. Với $n = 5$, @exr:clfm-graded-one cho $x_1 \cup x_1 = 0$. Với $n = 6$, nó cho $2(x_1 \cup x_1) = 0$, và bảng cho giá trị $3$, là phần tử cấp $2$ trong $\mathbb{Z}/6$. Theo @prop:clfm-character-cup, $\bar\sigma \cup \delta\chi_\sigma = 1$. Vậy tích cup với $\bar\sigma$ là nghịch đảo của đẳng cấu của @prop:clfm-periodic-cup, và $x_1 \cup x_1 \neq 0$ trong $H^2(C_6, \mathbb{Z}/6)$. Một phép tính bằng tay cho cùng kết quả: $\sum_{l=0}^{n-1} ab\,l = ab\frac{n(n-1)}{2}$, tức là $15ab \equiv 3ab$ modulo $6$ và $10ab \equiv 0$ modulo $5$.
:::

::: solution exr:clfm-lean-zmod
Phần hạt nhân quy về sự kiện rằng một số nguyên được ánh xạ thành $0$ trong `ZMod n` khi và chỉ khi $n$ chia hết nó. Tính toàn ánh là một bổ đề của Mathlib. Chứng minh này được viết từ các tên trong Mathlib và chưa được chạy.

```lean
import Mathlib

example (n : ℕ) :
    (Int.castAddHom (ZMod n)).ker = AddSubgroup.zmultiples (n : ℤ) ∧
      Function.Surjective (Int.castAddHom (ZMod n)) := by
  constructor
  · ext a
    simp only [AddMonoidHom.mem_ker, Int.coe_castAddHom, Int.mem_zmultiples_iff,
      ZMod.intCast_zmod_eq_zero_iff_dvd]
  · exact ZMod.intCast_surjective
```
:::
