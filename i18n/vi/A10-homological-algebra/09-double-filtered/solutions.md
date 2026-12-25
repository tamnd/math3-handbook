---
title: "Lời giải"
source: content/A10-homological-algebra/09-double-filtered/solutions.md
source_hash: "90dc313b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dbcx-opening
1. Tại $s$, ta có $d_{II}d_Is = d_{II}t = g$ và $d_Id_{II}s = d_Ih = g$. Tại $y$, ta có $d_{II}d_Iy = d_{II}w = 0$ và $d_Id_{II}y = d_Iu = 0$.
2. Chẳng hạn $x, u, y, w$ và $a, v$. Khi đó còn lại $e$ và $b$ trong cả hai thứ tự.
3. Cột trước cho $e, x, a, w$ như cũ. Hàng trước cho $e, y, w, b$, và $d_{II}y = u$ không còn lớp nào nữa. Vậy cả hai phép đếm cho $4$. Đối đồng điều toàn phần có các số chiều $1, 1, 2, 0, 0$, với các lớp của $e$, $x + y$, $w$ và $a + b$.
:::

::: answer chk:dbcx-filtered
1. Mọi trang từ $E_1$ trở đi, vì $d$ là một đẳng cấu trên mỗi tầng.
2. Trong các trang đầu tiên. Với $r = 0$, điều kiện này cho $dF^{p+1}C \subseteq F^{p+1}C$, và với $r = 1$, nó cho $F^{p+1}C \subseteq Z_1^p$.
3. Các tầng là $0, 1, 2$. Vậy $d_0$ trong mỗi tầng, $d_1$ từ $0$ đến $1$ và từ $1$ đến $2$, và $d_2$ từ $0$ đến $2$.
:::

::: answer chk:dbcx-double
1. Tại vị trí $(1, 3)$ của lưới. Vi phân $d_2$ đi đến vị trí $(5, 0)$, là vị trí $(0, 5)$ của lưới.
2. Nó là $0$, vì $d_{II} = 3$ là một đẳng cấu trên $\mathbb{Q}$.
3. $d_1$ trong cả hai hàng, và $d_2$ từ hàng $1$ đến hàng $0$. Vi phân $d_r$ đi xuống $r - 1$ hàng.
:::

::: answer chk:dbcx-uses
1. $a_3$ vẫn là toàn cấu. Vị trí của $\operatorname{coker} a_3$ chỉ gặp $d_2$ đến $\ker a_5 = 0$. Bây giờ $\operatorname{coker} a_1$ có thể có ảnh khác $0$ trong hạt nhân của $a_3$.
2. Phức đó nằm trong một nửa mặt phẳng $q \geq 0$, nhưng cột $0$ chỉ có một số hạng khác không, nên nó không khớp. Các hàng là khớp, nhưng không có $p_0$ nào. Và đường chéo $p + q = 0$ là vô hạn.
3. Dãy thứ hai chỉ có các vị trí với $p = 0$ trong lưới. Vậy $H^n(\operatorname{Tot}(C))$ là đối đồng điều của phức với các số hạng $\ker(d_I\colon C^{0,q} \to C^{1,q})$ và vi phân $d_{II}$.
:::

::: answer chk:dbcx-change-rings
1. $S = R[t]$ là tự do trên $R$, nên chỉ còn hàng $0$. Nó nói rằng $\operatorname{Tor}_n^R(A, B) \cong \operatorname{Tor}_n^{R[t]}(A[t], B)$ với mỗi $R[t]$-môđun $B$.
2. Ở các bậc trong $m$ và $m + 1$. Bây giờ $\operatorname{Tor}_1^R(k, S)$ là $k$ ở bậc trong $m$, và $\operatorname{Tor}_n^S \cong \operatorname{Tor}_{n-2}^S$ sai khác một phép dịch chuyển $m$ bậc.
3. Nó là $0 \to \operatorname{Ext}_S^1(A, \operatorname{Hom}_R(S, B)) \to \operatorname{Ext}_R^1(A, B) \to \operatorname{Hom}_S(A, \operatorname{Ext}_R^1(S, B)) \to \operatorname{Ext}_S^2(A, \operatorname{Hom}_R(S, B)) \to \operatorname{Ext}_R^2(A, B)$.
:::

::: answer chk:dbcx-kunneth
1. Trang chỉ có hàng $0$, và định lý nói rằng $H_n(C \otimes_R N) = \operatorname{Tor}_n^R(M, N)$. Đây là định nghĩa.
2. $\mathbb{Z}/4$ là tự do trên chính nó. Vậy trang chỉ có các vị trí $(0, 0)$ và $(0, 1)$, với các nhóm $H_0(C)$ và $H_1(C)$.
3. Mọi $E^2_{p,q}$ là $0$, và dãy hội tụ.
:::

::: answer chk:dbcx-fails
1. $\mathbb{Z}/2$ với $n \geq 0$, và $0$ với $n < 0$. Dãy thứ nhất như cũ, chỉ với các cột $p \geq 0$. Bây giờ mọi đường chéo là hữu hạn, nên cả hai phức toàn phần trùng nhau. Các hàng không còn khớp tại $p = 0$.
2. $d(2^p) = 2^{p+2}$. Vậy $E_1 = E_2$, với $\mathbb{Z}/2$ với mỗi $p \geq 0$ ở cả hai bậc. Ánh xạ $d_2$ là một đẳng cấu từ tầng $p$ ở bậc $0$ đến tầng $p + 2$ ở bậc $1$. Trên $E_3 = E_\infty$ còn lại các tầng $0$ và $1$ ở bậc $1$. Điều này là đúng: $H^0(C) = 0$ và $H^1(C) = \mathbb{Z}/4$.
3. Định lý đòi hỏi một $p_0$ với $C^{p,q} = 0$ với $p < p_0$, và không có số nào như vậy.
:::

## Lời giải

::: solution exr:dbcx-subcomplex
$E_1^{0,q} = H^q(C/B)$ và $E_1^{1,q} = H^{q+1}(B)$. Theo @prop:dbcx-first-differential, $d_1$ là cấu xạ nối $\delta\colon H^q(C/B) \to H^{q+1}(B)$. Trang $E_2 = E_\infty$ có $\ker \delta$ và $\operatorname{coker} \delta$. Vậy có các dãy khớp
$$ 0 \to \operatorname{coker}\big(H^{n-1}(C/B) \to H^n(B)\big) \to H^n(C) \to \ker\big(H^n(C/B) \to H^{n+1}(B)\big) \to 0 . $$
Nối lại với nhau, chúng là dãy khớp dài của $0 \to B \to C \to C/B \to 0$.
:::

::: solution exr:dbcx-square
Các cột có vi phân $0$, nên ${}^{I}E_1 = C$. Khi đó ${}^{I}E_2$ có $k$ tại $(0, 1)$ và tại $(1, 1)$. Với dãy thứ hai, đối đồng điều của các hàng là $k$ tại cùng các vị trí đó của lưới, và ${}^{II}E_1 = {}^{II}E_2$ có $k$ tại các vị trí $(1, 0)$ và $(1, 1)$ của nó. Trong cả hai trường hợp, $H^1$ và $H^2$ có số chiều $1$.
:::

::: solution exr:dbcx-one-row
Dãy thứ hai từ trang $1$ trở đi: ${}^{II}E_1^{0,n} = H_I^{n,0}(C)$ là đối đồng điều của hàng, và không có vị trí nào khác. Dãy thứ nhất từ trang $2$ trở đi: ${}^{I}E_1^{p,0} = C^{p,0}$ với $d_1 = d_I$, và ${}^{I}E_2^{p,0}$ là đối đồng điều của hàng.
:::

::: solution exr:dbcx-brutal
Tầng $p$ là $C^p$ ở bậc $p$. Vậy $E_1^{p,0} = C^p$ và $E_1^{p,q} = 0$ với $q \neq 0$. Với $x \in C^p$, ta có $d_1x = dx$. Vậy $E_2^{p,0} = H^p(C)$, và đây là giới hạn.
:::

::: solution exr:dbcx-snake
Đặt $A, B, C$ vào hàng $0$ và $A', B', C'$ vào hàng $1$, trong các cột $1, 2, 3$, với $d_{II} = a, b, c$. Các hàng là khớp trừ tại $A$ và tại $C'$. Vậy dãy thứ hai chỉ có vị trí khác không ở các bậc toàn phần $1$ và $4$, và $H^2 = H^3 = 0$.

Trang ${}^{I}E_1$ có các hạt nhân trong hàng $0$ và các đối hạt nhân trong hàng $1$. Vi phân $d_2$ duy nhất có thể có đi từ $(1, 1)$ đến $(3, 0)$. Các vị trí $(2, 0)$ và $(2, 1)$ của ${}^{I}E_2$ ở lại, ở các bậc toàn phần $2$ và $3$. Vậy chúng là $0$, và các dãy của các hạt nhân và của các đối hạt nhân là khớp ở giữa. Các vị trí $(1, 1)$ và $(3, 0)$ có các bậc toàn phần $2$ và $3$ và phải mất đi. Vậy
$$ d_2\colon \ker(\operatorname{coker} a \to \operatorname{coker} b) \to \operatorname{coker}(\ker b \to \ker c) $$
là một đẳng cấu. Cho $w \in A'$ với $f'w = by$. Theo @prop:dbcx-staircase với $p = 1$, ta có $d_2[w] = -[gy]$. Cấu xạ nối gửi $gy$ đến $[w]$. Vậy nó là $-d_2^{-1}$, và dãy dài là khớp tại $\ker c$ và tại $\operatorname{coker} a$.
:::

::: solution exr:dbcx-truncation
$\tau^{\leq n}C$ là $C^i$ với $i < n$, là các đối chu trình với $i = n$, và là $0$ với $i > n$. Vậy $\tau^{\leq -p-1}C \subseteq \tau^{\leq -p}C$. Phép nhúng là một đẳng cấu trên $H^i$ với $i < -p$, và chỉ phức lớn hơn có đối đồng điều ở bậc $-p$, là $H^{-p}(C)$. Vậy tầng $p$ chỉ có đối đồng điều $H^{-p}(C)$ ở bậc $-p$, và $E_1^{p,q} = H^{-p}(C)$ với $q = -2p$ và $0$ trong các trường hợp khác. Các vị trí khác không có bậc toàn phần $-p$. Vi phân $d_r$ đi đến tầng $p + r$ và đến bậc toàn phần $-p + 1$. Vị trí ở đó là $0$, vì $-p + 1 \neq -p - r$.
:::

::: solution exr:dbcx-first-differential
Cho $x \in F^pC^n$ với $dx \in F^{p+1}C$. Lớp của nó trong $F^pC/F^{p+1}C$ là một đối chu trình $\bar{x}$. Với cấu xạ nối của @eq:dbcx-two-layers, nâng $\bar{x}$ lên lớp của $x$ trong $F^pC/F^{p+2}C$, và áp dụng $d$. Kết quả là lớp của $dx$ trong $F^{p+1}C/F^{p+2}C$. Và $d_1[x] = [dx]$ theo định nghĩa.
:::

::: solution exr:dbcx-resolution-each
(a) Các cột của $C$ chỉ có đối đồng điều trong hàng $0$, và ở đó nó là $M^p$. Vậy $\eta$ và $\varepsilon$ là các đẳng cấu trên ${}^{I}E_1$. Trong phần 1, cả hai phức kép là $0$ với $q < 0$. Vậy ${}^{I}F$ bị chặn dưới theo chứng minh của @thm:dbcx-double. Trong phần 2, ta có ${}^{I}F^p = 0$ với $p > p_0$. Trong cả hai phần, bộ lọc là vét cạn, vì ta lấy các tổng trực tiếp. Vậy @prop:dbcx-comparison áp dụng được.

(b) Trong mỗi cột, phức $\cdots \to \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \to M^p \to 0$ là khớp với $M^p = \mathbb{Z}/2$. Vi phân của $M$ mà $d_I = 2$ cảm sinh là $0$, nên $H^p(M) = \mathbb{Z}/2$ với mọi $p$. Các hàng của $C$ là khớp, và ${}^{II}F^p = 0$ với $p > 0$. Vậy dãy thứ hai hội tụ đến $H(\operatorname{Tot}^{\oplus}(C))$ theo @thm:dbcx-bounded-below, và đối đồng điều này là $0$. Vậy $\varepsilon$ không là một tựa đẳng cấu.
:::

::: solution exr:dbcx-tor-z4
Cho $R = \mathbb{Z}$, $x = 4$ và $S = \mathbb{Z}/4$. Ta có $\operatorname{Tor}_0^{\mathbb{Z}} = \operatorname{Tor}_1^{\mathbb{Z}} = \mathbb{Z}/2$, và các nhóm khác là $0$. Đoạn cuối của dãy là
$$ 0 \to \operatorname{Tor}_2^S \to \operatorname{Tor}_0^S \to \operatorname{Tor}_1^{\mathbb{Z}} \to \operatorname{Tor}_1^S \to 0 . $$
Ở đây $\operatorname{Tor}_1^{\mathbb{Z}}$ và $\operatorname{Tor}_1^S$ có cấp $2$, nên ánh xạ giữa chúng là một đẳng cấu, và ánh xạ ngay trước nó là $0$. Vậy $\operatorname{Tor}_2^S \cong \operatorname{Tor}_0^S = \mathbb{Z}/2$. Với $n \geq 3$, các nhóm trên $\mathbb{Z}$ ở cả hai phía là $0$, nên $\operatorname{Tor}_n^S \cong \operatorname{Tor}_{n-2}^S$. Mọi nhóm là $\mathbb{Z}/2$.
:::

::: solution exr:dbcx-page-one
Lọc $F^pC$ bằng các $F^iC$ với $i \geq p$. Các tầng của nó là $F^iC/F^{i+1}C$ với $i \geq p$ và $0$ với $i < p$. Vậy $f$ là một đẳng cấu trên trang thứ nhất của $F^pC$ và $F^pC'$. Các bộ lọc bị chặn, và @prop:dbcx-comparison áp dụng được.

Cho $C$ là $k \xrightarrow{1} k$ ở các bậc $0$ và $1$, với $F^1C$ là số hạng bậc $1$, và cho $C' = 0$. Khi đó $d_1$ là một đẳng cấu, và $E_2 = 0$ với cả hai. Nhưng $F^1C$ có đối đồng điều $k$ ở bậc $1$.
:::

::: solution exr:dbcx-couple-agrees
Ở đây $D$ gồm các $H(F^pC)$, và $E$ gồm các $H(F^pC/F^{p+1}C)$. Ánh xạ $k$ gửi lớp của $c \in F^pC$ với $dc \in F^{p+1}C$ đến $[dc] \in H(F^{p+1}C)$. Ta tính hai phần của @eq:spsq-explicit trong $E_1^p = Z_1^p/(F^{p+1}C + dF^pC)$.

*Tử.* $k[c]$ đến từ $H(F^{p+r}C)$ đúng khi $dc = y + db$ với $y \in F^{p+r}C$ và $b \in F^{p+1}C$. Khi đó $c - b \in Z_r^p$ có cùng lớp với $c$. Vậy tử là ảnh của $Z_r^p$.

*Mẫu.* Một lớp $[z]$ với $z \in F^pC$ đi đến $0$ trong $H(F^{p-r+1}C)$ đúng khi $z = db$ với $b \in F^{p-r+1}C$. Đây là các $b \in Z_{r-1}^{p-r+1}$. Vậy mẫu là ảnh của $dZ_{r-1}^{p-r+1}$.

*Thương.* Nó là $Z_r^p$ modulo $\big(Z_r^p \cap (F^{p+1}C + dF^pC)\big) + dZ_{r-1}^{p-r+1}$. Vì $dF^pC \subseteq Z_r^p$, giao là $Z_{r-1}^{p+1} + dF^pC$. Và $F^pC \subseteq Z_{r-1}^{p-r+1}$. Vậy thương là @eq:dbcx-page.

*Vi phân.* Với $c \in Z_r^p$, lớp $k[c] = [dc]$ là ảnh của $[dc] \in H(F^{p+r}C)$ dưới $i^{r-1}$. Ánh xạ $j$ đưa lớp sau đến lớp của $dc$. Vậy $d_r[c] = [dc]$ trong cả hai mô tả.
:::

::: solution exr:dbcx-ext-second
Cho $P \to A$ là một giải thức xạ ảnh trên $R$ và $B \to J$ là một giải thức nội xạ trên $S$. Đặt
$$ C^{p,q} = \operatorname{Hom}_R(P_q, J^p) = \operatorname{Hom}_S(S \otimes_R P_q, J^p) . $$
Hàm tử $\operatorname{Hom}_S(-, J^p)$ là khớp. Vậy cột $p$ có đối đồng điều $\operatorname{Hom}_S(\operatorname{Tor}_q^R(S, A), J^p)$, và dãy thứ nhất có trang $E_2$ của bài tập. Hàm tử $\operatorname{Hom}_R(P_q, -)$ là khớp. Vậy hàng $q$ chỉ có đối đồng điều $\operatorname{Hom}_R(P_q, B)$ tại $p = 0$, và giới hạn là $\operatorname{Ext}_R^n(A, B)$.

Nếu $S$ là phẳng như một $R$-môđun phải, thì $\operatorname{Ext}_R^n(A, B) \cong \operatorname{Ext}_S^n(S \otimes_R A, B)$. Trong @thm:dbcx-change-rings, môđun thứ nhất là một $S$-môđun và môđun thứ hai chỉ là một $R$-môđun. Ở đây thì ngược lại.
:::

::: solution exr:dbcx-power-series
Trên tầng $x^pk[x]/x^{p+1}k[x]$, phần tử $1 - x$ tác động như $1$. Vậy $E_1 = 0$. Nhưng $H^1(C) = k[x]/(1 - x) \cong k$. Bộ lọc là vét cạn với $\bigcap_p F^pC = 0$, và nó không bị chặn dưới. Trong $k[[x]]$, phần tử $1 - x$ có nghịch đảo $1 + x + x^2 + \cdots$. Vậy phức là acyclic, và trang và giới hạn phù hợp với nhau.
:::

::: solution exr:dbcx-tensor
Viết $\otimes$ cho tích tensor có lọc. Với $x \in Z_r^i(C)$ và $y \in Z_r^j(C')$, ta có $d(x \otimes y) = dx \otimes y \pm x \otimes dy \in F^{i+j+r}$. Vậy $x \otimes y \in Z_r^{i+j}$. Ta chỉ ra rằng $[x] \otimes [y] \mapsto [x \otimes y]$ được định nghĩa tốt trên $E_r$. Nếu $x \in Z_{r-1}^{i+1}$, thì $x \otimes y \in Z_{r-1}^{i+j+1}$. Nếu $x = dz$ với $z \in Z_{r-1}^{i-r+1}$, thì
$$ dz \otimes y = d(z \otimes y) \mp z \otimes dy . $$
Ở đây $z \otimes dy \in F^{i+j+1}$, và vi phân của nó là $dz \otimes dy$ (sai khác dấu), nằm trong $F^{i+j+r}$. Vậy $z \otimes dy \in Z_{r-1}^{i+j+1}$. Khi đó $z \otimes y \in F^{i+j-r+1}$ có vi phân trong $F^{i+j}$, nên nó nằm trong $Z_{r-1}^{i+j-r+1}$. Trường hợp của $y$ tương tự.

Các ánh xạ này giao hoán với $d_r$, theo công thức cho $d(x \otimes y)$. Với $r = 0$, ánh xạ là một đẳng cấu: chọn ở mỗi bậc một cách chẻ các bộ lọc của các không gian vectơ. Nếu nó là một đẳng cấu với $r$, thì theo định lý Künneth trên một trường (@thm:exto-kunneth), nó là một đẳng cấu với $r + 1$.
:::

::: solution exr:dbcx-triple
*Bước đầu.* Cho các vi phân là $d_1, d_2, d_3$ trên $C^{i,j,l}$. Khi đó $D = d_1 + (-1)^id_2 + (-1)^{i+j}d_3$ có $DD = 0$. Lọc theo $i$. Tầng $i$ là phức toàn phần của phức kép $C^{i,\bullet,\bullet}$, sai khác các dấu. Vậy $E_1$ là đối đồng điều của các phức toàn phần này với $d_1$ trên đó, và mỗi phức trong số chúng có hai dãy riêng. Bộ lọc theo $i + j$ có trang thứ nhất $H_3(C)$, đối đồng điều của $d_3$, và trang thứ hai của nó là đối đồng điều của phức toàn phần của $d_1$ và $d_2$ trên $H_3(C)$. Vậy mỗi thứ tự trong sáu thứ tự cho các nhóm là một xấp xỉ đầu tiên của giới hạn. Lấy các tổng của các khối lập phương, các mặt, các cạnh và các bậc thang dài hơn làm ví dụ.
:::

::: solution exr:dbcx-formal
*Được định nghĩa tốt.* Ta có $d(xc - (-1)^{|a|}ay) = abc - abc = 0$. Một cách chọn khác của $x$ hoặc $y$ cộng thêm một phần tử của $H(A)[c]$ hoặc $[a]H(A)$. Thay $a$ bằng $a + ds$. Khi đó $x + sb$ thay chỗ của $x$, và đối chu trình thay đổi một lượng $sbc - (-1)^{|a|}ds\,y = -(-1)^{|a|}d(sy)$. Trường hợp của $c$ tương tự. Với $b + ds$, lấy $x + (-1)^{|a|}as$ và $y + sc$. Khi đó đối chu trình không thay đổi.

*Các đại số hình thức.* Một tựa đẳng cấu của các dg đại số gửi các tích Massey đến các tích Massey, và nó là song ánh trên $H$, nên nó cũng là song ánh trên các lớp kề. Trong $H(A)$, ta có $d = 0$. Nếu $ab = bc = 0$, ta có thể lấy $x = y = 0$, và tích chứa $0$.

*Đại số Heisenberg.* Phức là đại số ngoài trên $\xi, \eta, \zeta$ bậc $1$ với $d\xi = d\eta = 0$ và $d\zeta = -\xi\eta$. Lấy $a = b = \xi$ và $c = \eta$. Khi đó $ab = 0$ và $bc = \xi\eta = d(-\zeta)$. Với $x = 0$ và $y = -\zeta$, tích là lớp của $-\xi\zeta$. Không gian $H^1$ được sinh bởi $\xi$ và $\eta$. Vậy $[a]H^1 + H^1[c]$ được sinh bởi lớp của $\xi\eta$, và lớp này là $0$. Các đối bờ ở bậc $2$ là các bội của $\xi\eta$, nên $[\xi\zeta] \neq 0$. Tích Massey không chứa $0$.
:::

::: solution exr:dbcx-random
Một phức kép ngẫu nhiên là một tổng của các hình vuông, các bậc thang và các vị trí đơn lẻ, trong một cơ sở ngẫu nhiên tại mỗi vị trí. Bài kiểm thử trong `examples/A10/dbcx/dbcx_test.go` tạo $100$ phức như vậy trong một lưới có $16$ vị trí. Trong mọi trường hợp, cả hai giới hạn có các số chiều của $H^n(\operatorname{Tot}(C))$. Trong $58$ phức, một trong hai dãy có một $d_2$ khác $0$, và trong $16$ phức trong số đó có một $d_3$ khác $0$.
:::

::: solution exr:dbcx-lean
Cho $D(a, b) = 0$. Khi đó $a = du$ với một $u$ nào đó, và $d(b + fu) = db + fa = 0$. Vậy $b + fu = dv$, và $D(-u, v) = (a, b)$. Bao hàm kia là $DD = 0$.

```lean
import Mathlib

variable {A B : Type*} [AddCommGroup A] [AddCommGroup B]

def totalD (d : A →+ A) (e : B →+ B) (f : A →+ B) (x : A × B) : A × B :=
  (-d x.1, f x.1 + e x.2)

theorem total_exact {d : A →+ A} {e : B →+ B} {f : A →+ B}
    (hd : Function.Exact d d) (he : Function.Exact e e)
    (hf : ∀ a, f (d a) = e (f a)) :
    Function.Exact (totalD d e f) (totalD d e f) := by
  rintro ⟨a, b⟩
  constructor
  · intro h
    have h1 : d a = 0 := by simpa [totalD] using congrArg Prod.fst h
    have h2 : f a + e b = 0 := congrArg Prod.snd h
    obtain ⟨u, rfl⟩ := (hd a).1 h1
    obtain ⟨v, hv⟩ := (he (b + f u)).1 (by
      rw [map_add, ← hf, add_comm]; exact h2)
    exact ⟨(-u, v), by simp [totalD, hv]⟩
  · rintro ⟨⟨u, v⟩, h⟩
    have ha : a = -d u := (congrArg Prod.fst h).symm
    have hb : b = f u + e v := (congrArg Prod.snd h).symm
    have h1 : d (d u) = 0 := (hd _).2 ⟨u, rfl⟩
    have h2 : e (e v) = 0 := (he _).2 ⟨v, rfl⟩
    simp [totalD, ha, hb, h1, h2, hf]
```
:::
