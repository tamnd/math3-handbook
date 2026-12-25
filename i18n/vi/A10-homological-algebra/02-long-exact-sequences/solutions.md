---
title: "Lời giải"
source: content/A10-homological-algebra/02-long-exact-sequences/solutions.md
source_hash: "180e58f0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lexh-opening
1. $H_0(C) = \mathbb{Z}/3$ và $H_1(C) = 0$. Modulo $2$, ánh xạ $3$ là một đẳng cấu, nên đồng điều của $C/2C$ là $0$. Modulo $3$, ánh xạ là $0$, nên $C/3C$ có đồng điều $\mathbb{Z}/3$ ở cả hai bậc.
2. Các hạng cho $1 - 0 + 0 = 1$, và các số chiều cho $1 - 1 + 1 = 1$. Theo @prop:chcx-euler, cả hai là tổng đan dấu của các hạng của các số hạng: hạng của $C_i$ là số chiều của $C_i/2C_i$.
:::

::: answer chk:lexh-sequence
1. Nó là $0$. Lấy $a = 0$. Đây là một phần của tính khớp tại $H^i(C)$.
2. $\delta\colon H^i(C) \to H^{i+1}(A)$ là một đẳng cấu với mọi $i$, vì các số hạng kề nó là $0$.
3. Cả ba phức là acyclic, nên $\delta$ là cấu xạ $0 \to 0$.
:::

::: answer chk:lexh-bockstein
1. Theo @eq:lexh-bockstein, $H^3(C/4C) \cong (\mathbb{Z}/6)/4(\mathbb{Z}/6)$ và $H^2(C/4C) \cong {}_4(\mathbb{Z}/6) = \{0, 3\}$. Cả hai có cấp $\gcd(4, 6) = 2$. Các nhóm khác là $0$.
2. Nếu không, $n\colon C \to C$ không là đơn cấu. Với $C = \mathbb{Z}/2$ và $n = 2$, ta có $C/2C = C$, nên $H^{-1}(C/2C) = 0$. Nhưng ${}_2H^0(C) = \mathbb{Z}/2$.
3. $dc = 4 \cdot 1$, nên $\delta[c] = 1$, và $\delta\colon \mathbb{Z}/4 \to \mathbb{Z}/4$ là một đẳng cấu. Phép rút gọn $\mathbb{Z}/4 \to H^1(C/4C) = \mathbb{Z}/4$ cũng vậy. Vậy $\beta$ là một đẳng cấu.
:::

::: answer chk:lexh-cone
1. Chúng là $A[1]$ và $A$.
2. $\operatorname{cone}(f)$ là $\mathbb{Z} \xrightarrow{-2} \mathbb{Z} \to \mathbb{Z}/2$ ở các bậc $-2, -1, 0$. Nó là acyclic. Nó không co rút được, vì $f$ không là một tương đương đồng luân. Ta cũng thấy điều đó trực tiếp: ánh xạ lên $\mathbb{Z}/2$ không có lát cắt.
3. Khi đó $d^2(a, b) = (0,\ fda + dfa) = (0,\ 2fda)$, và biểu thức này nói chung khác $0$.
:::

::: answer chk:lexh-ses-cone
1. Nó là $0$. Thương $B/f(A)$ tựa đẳng cấu với $\operatorname{cone}(f)$, và nón này là acyclic.
2. $\theta = rds = rsd = 0$, nên $\delta = 0$ trong trường hợp abel.
3. Với $A = 0$, trụ là $B$. Với $B = 0$, nó là $\operatorname{cone}(1_A)$ sai khác thứ tự các số hạng và một dấu: các số hạng là $A^i \oplus A^{i+1}$ và $d(a, a') = (da - a',\ -da')$. Nó co rút được, vì nó tương đương đồng luân với $B = 0$.
:::

::: answer chk:lexh-rotation
1. Ở đây $f\colon 0 \to B$, $\operatorname{cone}(f) = B$ và $\iota = 1_B$. Định lý nói rằng $\operatorname{cone}(1_B)$ tương đương đồng luân với $0$.
2. $[\mathbb{Z}, C[i]] = H^i(C)$. Vậy nó là $0 \to H^{-1}(\operatorname{cone}(f)) \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to H^0(\operatorname{cone}(f)) \to 0$.
3. Lấy $X = A$ và $n = 0$. Hợp thành $[A, A] \to [A, B] \to [A, \operatorname{cone}(f)]$ là $0$, và nó gửi $1_A$ đến $\iota f$. Đồng luân là $s(a) = (a, 0)$: $ds(a) + sd(a) = (-da, fa) + (da, 0) = (0, fa)$.
:::

::: answer chk:lexh-mayer-vietoris
1. Khi đó $P = \ker f$ và $f$ là toàn cấu. Ta được dãy khớp dài của $0 \to \ker f \to B \to D \to 0$.
2. Bây giờ $z = b - c$ với $b = -e_{02}$ và $c = -(e_{01} + e_{12})$. Vậy $db = v_0 - v_2$ và $\delta[z] = [v_0 - v_2]$. Lớp này đổi dấu.
3. Theo các dãy khớp dài, $H^i(A) \cong H^i(B)$ và $H^i(C/A) \cong H^i(C/B)$ với mọi $i$.
:::

## Lời giải

::: solution exr:lexh-mod-three
Thương $H^0(C)/3H^0(C)$ là $\mathbb{Z}/3 \oplus \mathbb{Z}/3$, và ${}_3H^0(C) = \{0, 3, 6\} \cong \mathbb{Z}/3$. Theo @eq:lexh-bockstein, $H^0(C/3C) \cong (\mathbb{Z}/3)^2$, vì ${}_3H^1(C) = 0$, và $H^{-1}(C/3C) \cong \mathbb{Z}/3$. Các nhóm khác là $0$.
:::

::: solution exr:lexh-zero-map
Với $f = 0$, vi phân là $d(a, b) = (-da, db)$. Đây là vi phân của $A[1] \oplus B$. Trong @eq:lexh-cone-long các cấu xạ $H(f)$ là $0$, nên dãy tách thành các dãy khớp ngắn $0 \to H^i(B) \to H^i(A[1]) \oplus H^i(B) \to H^{i+1}(A) \to 0$, với phép nhúng và phép chiếu.
:::

::: solution exr:lexh-cone-iso
Cho $h(a, b) = (f^{-1}b, 0)$. Khi đó $dh(a, b) = (-df^{-1}b,\ b)$ và $hd(a, b) = (f^{-1}(fa + db),\ 0) = (a + df^{-1}b,\ 0)$. Tổng là $(a, b)$.
:::

::: solution exr:lexh-acyclic-term
Mọi $H^i(A)$ triệt tiêu. Vậy $H^i(B) \to H^i(C)$ là một đẳng cấu với mọi $i$, và $B \to C$ là một tựa đẳng cấu. Nếu chỉ $H^0(A)$ có thể khác không, thì $H^i(B) \cong H^i(C)$ với $i \neq -1, 0$, và có một dãy khớp $0 \to H^{-1}(B) \to H^{-1}(C) \to H^0(A) \to H^0(B) \to H^0(C) \to 0$.
:::

::: solution exr:lexh-natural
Cho $c\colon X \to C^i$ là một đối chu trình, và chọn $p$, $b$ và $a$ như trong @eq:lexh-chase. Viết $f'$ và $g'$ cho các cấu xạ của dãy thứ hai. Khi đó $\gamma c$ là một đối chu trình của $C'$, $g'\beta b = \gamma gb = \gamma cp$, và $f'\alpha a = \beta fa = \beta db = d\beta b$. Theo @prop:lexh-delta-formula cho dãy thứ hai, $\delta'[\gamma c]p = [\alpha a] = H(\alpha)[a] = H(\alpha)\delta[c]p$. Vì $p$ là toàn cấu, $\delta' H(\gamma)[c] = H(\alpha)\delta[c]$. Với $c$ là phép nhúng của $Z^i(C)$, có lớp là toàn cấu, khẳng định được suy ra. Các hình vuông khác giao hoán vì $H^i$ là một hàm tử.
:::

::: solution exr:lexh-homotopic-cones
1. Ta tính $du(a, b) = (-d\alpha a,\ f'\alpha a + d\beta b + dta)$ và $ud(a, b) = (-\alpha da,\ \beta fa + \beta db - tda)$. Các thành phần thứ nhất bằng nhau. Hiệu của các thành phần thứ hai là $(\beta f - f'\alpha - dt - td)a = 0$. Hơn nữa $u(0, b) = (0, \beta b)$, và thành phần thứ nhất của $u(a, b)$ là $\alpha a$.
2. Cho $f - f' = dt + td$. Lấy $\alpha = 1$ và $\beta = 1$. Khi đó $u(a, b) = (a,\ b + ta)$ là một cấu xạ $\operatorname{cone}(f) \to \operatorname{cone}(f')$, và $(a, b) \mapsto (a,\ b - ta)$ là nghịch đảo của nó ở từng bậc.
:::

::: solution exr:lexh-composite
Hình vuông với $\alpha = e$ và $\beta = 1_B$ giao hoán, vì $1_B \circ (fe) = f \circ e$. Vậy $u(a', b) = (ea', b)$ là một cấu xạ $\operatorname{cone}(fe) \to \operatorname{cone}(f)$, theo @exr:lexh-homotopic-cones với $t = 0$. Với mọi $X$, nó cho một cấu xạ giữa các dãy khớp dài @eq:lexh-hom-out của $fe$ và của $f$. Cấu xạ này là $[X, e[n]]$ trên các số hạng có $A'$ và $A$ và là đồng nhất trên các số hạng có $B$, và chúng là song ánh. Theo bổ đề năm, $[X, \operatorname{cone}(fe)] \to [X, \operatorname{cone}(f)]$ là song ánh với mọi $X$. Theo bổ đề Yoneda, $u$ là một đẳng cấu trong $\mathsf{K}(\mathcal{A})$. Với $gf$, dùng $\alpha = 1_A$ và $\beta = g$, nên $u(a, b) = (a, gb)$, theo cùng cách.
:::

::: solution exr:lexh-euler
1. Trong dãy khớp dài, mỗi nhóm đứng giữa hai nhóm của hai phức còn lại. Vậy $\dim H^i(B) \leq \dim H^i(A) + \dim H^i(C)$, và các cận tương tự đúng cho hai phức kia. Điều này cho tính hữu hạn. Khi đó dãy khớp dài là một phức khớp bị chặn các không gian hữu hạn chiều. Đặt $H^i(A)$, $H^i(B)$ và $H^i(C)$ ở các bậc $3i$, $3i + 1$ và $3i + 2$. Theo @prop:chcx-euler, tổng đan dấu của các số chiều là $0$. Vì $(-1)^{3i} = (-1)^i$, điều này nói rằng $\chi(A) - \chi(B) + \chi(C) = 0$.
2. Áp dụng phần 1 cho @eq:lexh-cone-ses. Ta có $\chi(A[1]) = \sum_i (-1)^i \dim H^{i+1}(A) = -\chi(A)$.
:::

::: solution exr:lexh-filtered
1. Viết $u_j\colon A_j \to B_j$ và $v_j\colon B_j \to C_j$, và $u$, $v$ cho các đối giới hạn. Đối giới hạn của các môđun có tập nền là đối giới hạn của các tập hợp, nên @prop:lim-filtered-set áp dụng được. Ta có $vu = 0$, vì mọi phần tử của $\operatorname{colim} A_j$ đến từ một $A_j$ nào đó. Cho $y \in \operatorname{colim} B_j$ thỏa $v(y) = 0$. Nó đến từ một $y_j \in B_j$ nào đó, và $v_j(y_j)$ trở thành $0$ trong một $C_k$ nào đó dưới một cấu xạ $j \to k$. Cho $y_k$ là ảnh của $y_j$ trong $B_k$. Khi đó $v_k(y_k) = 0$, nên $y_k = u_k(x_k)$, và $y = u(x)$ với $x$ là lớp của $x_k$.
2. Các hàm tử $J \to \mathsf{Mod}_R$ lập thành một phạm trù abel mà trong đó tính khớp được kiểm tra tại từng $j$ (@prop:abc-functor-category). Theo phần 1, hàm tử $\operatorname{colim}$ từ đó đến $\mathsf{Mod}_R$ là khớp. Một hàm tử $j \mapsto C_j$ đến các phức là một phức trong phạm trù hàm tử, với đối đồng điều $j \mapsto H^i(C_j)$. Vậy @prop:chcx-exact-functors cho đẳng cấu.
3. Đối giới hạn của các dãy khớp ngắn là một dãy khớp ngắn theo phần 1, và phần 2 đồng nhất các nhóm. Với $\delta$, dùng @prop:lexh-natural cho cấu xạ từ dãy có chỉ số $j$ đến đối giới hạn. Vậy $\delta$ của đối giới hạn trùng với đối giới hạn của các $\delta_j$ trên mọi lớp đến từ một $H^i(C_j)$ nào đó, và đó là mọi lớp.
:::

::: solution exr:lexh-two-of-three
Theo @prop:lexh-natural, cấu xạ đó cho một biểu đồ giao hoán gồm hai dãy khớp dài. Cho $\alpha$ và $\gamma$ là tựa đẳng cấu. Năm số hạng $H^{i-1}(C)$, $H^i(A)$, $H^i(B)$, $H^i(C)$, $H^{i+1}(A)$ có các đẳng cấu ở mọi vị trí trừ vị trí giữa, nên @thm:chcx-five cho đẳng cấu ở giữa. Hai trường hợp kia dùng năm số hạng kề nhau quanh $H^i(C)$ và quanh $H^i(A)$.

Với ví dụ, lấy $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ ở bậc $0$, và phép nhân với $2$ trên cả ba nhóm. Nó là $0$ trên $\mathbb{Z}/2$, và nó gửi $1$ đến $2$ trong $\mathbb{Z}/4$.
:::

::: solution exr:lexh-not-split
1. Cho $s'$ và $r'$ là một cách chọn khác. Khi đó $g(s' - s) = 0$, nên $s' - s = fr(s' - s) = fu$ với $u = rs'$. Từ $fr' = 1 - s'g = fr - fug$, ta được $r' = r - ug$. Ngược lại, các công thức này thỏa @eq:lexh-split: chẳng hạn $r's' = rs + rfu - ugs - ugfu = u - u = 0$. Theo @eq:lexh-ds, $f\theta' = ds' - s'd = f\theta + f(du - ud)$, nên $\theta' = \theta + du - ud$.
2. Theo @eq:lexh-ds, $s'$ giao hoán với $d$ đúng khi $\theta' = 0$, tức là khi $\theta = -(du - ud) = d_{A[1]}u + ud$. Điều này nói rằng $u$, được đọc như một họ $C^i \to A[1]^{i-1}$, là một đồng luân từ $0$ đến $\theta$.
3. Dãy này là @eq:lexh-cone-ses với $f = 1_{\mathbb{Z}}$, nên nó chẻ ra ở từng bậc. Nếu nó chẻ ra như một dãy các phức, thì $\operatorname{cone}(1_{\mathbb{Z}}) \cong \mathbb{Z} \oplus \mathbb{Z}[1]$ sẽ có đối đồng điều khác không. Nhưng nó co rút được.
:::

::: solution exr:lexh-hexagon
1. Chứng minh của @thm:lexh-long-exact vẫn đúng với $i$ modulo $2$: @eq:chcx-four-term và bổ đề con rắn chỉ dùng $d^2 = 0$ ở các bậc kề nhau. Ta được lục giác khớp $H^0(A) \to H^0(B) \to H^0(C) \to H^1(A) \to H^1(B) \to H^1(C) \to H^0(A)$.
2. Trong một lục giác khớp các nhóm hữu hạn $G_1, \dots, G_6$, cho $k_j$ là cấp của ảnh của $G_{j-1} \to G_j$. Khi đó $|G_j| = k_j k_{j+1}$, với $k_7 = k_1$. Vậy $|G_1||G_3||G_5| = k_1 \cdots k_6 = |G_2||G_4||G_6|$. Tức là $|H^0(A)|\,|H^0(C)|\,|H^1(B)| = |H^0(B)|\,|H^1(A)|\,|H^1(C)|$, và đây là khẳng định cần chứng minh.
3. Cho $z_i$ và $b_i$ là cấp của hạt nhân và của ảnh trong $C^i$. Khi đó $|C^0| = z_0 b_1$ và $|C^1| = z_1 b_0$. Vậy $h(C) = (z_0/b_0)/(z_1/b_1) = z_0 b_1/(z_1 b_0) = |C^0|/|C^1|$.
:::

::: solution exr:lexh-triple
Phần 1. Tính khớp là @lem:chcx-three-by-three, phần 1, cho các cột $0 \to A \to A \to 0 \to 0$, $0 \to B \to C \to C/B \to 0$ và $0 \to B/A \to C/A \to C/B \to 0$.

Phần 2. Các mảnh giao hoán là các mảnh sau, với mọi $i$. Mỗi mảnh đến từ cấu xạ của các dãy khớp ngắn trong ngoặc, gồm các cấu xạ hiển nhiên.

1. $H^i(A) \to H^i(B) \to H^i(C)$ là $H^i(A) \to H^i(C)$, và $H^i(B) \to H^i(B/A) \to H^i(C/A)$ là $H^i(B) \to H^i(C) \to H^i(C/A)$ (từ $A, B, B/A$ đến $A, C, C/A$).
2. $H^i(B/A) \to H^i(C/A) \xrightarrow{\delta} H^{i+1}(A)$ là $\delta\colon H^i(B/A) \to H^{i+1}(A)$ (cùng cấu xạ đó).
3. $H^i(C) \to H^i(C/A) \to H^i(C/B)$ là $H^i(C) \to H^i(C/B)$, và $H^i(C/A) \to H^i(C/B) \xrightarrow{\delta} H^{i+1}(B)$ là $H^i(C/A) \xrightarrow{\delta} H^{i+1}(A) \to H^{i+1}(B)$ (từ $A, C, C/A$ đến $B, C, C/B$).
4. $H^i(C/B) \xrightarrow{\delta} H^{i+1}(B) \to H^{i+1}(B/A)$ là $\delta\colon H^i(C/B) \to H^{i+1}(B/A)$ (từ $B, C, C/B$ đến $B/A, C/A, C/B$). Đây là khẳng định về $\delta$ trong phần 1.

Các khẳng định có $\delta$ là @prop:lexh-natural, trong đó một trong ba cấu xạ là đồng nhất. Các khẳng định khác đúng vì $H^i$ là một hàm tử.
:::

::: solution exr:lexh-negative
1. Cho $(u, v, w)$ đẳng cấu với $(f, \iota, -\pi)$. Khi đó $(v, w, -u[1])$ đẳng cấu với $(\iota, -\pi, -f[1])$ bởi cùng ba đẳng cấu đó. Dãy âm của $\iota$ đẳng cấu với $(\iota, \pi, f[1])$ bởi $\rho$ trong @thm:lexh-rotation. Đẳng cấu $-1$ trên vật thứ ba $A[1]$, với đồng nhất trên hai vật kia, dẫn từ $(\iota, \pi, f[1])$ đến $(\iota, -\pi, -f[1])$. Vậy dãy cuối cùng là âm.
2. Cấu xạ thứ ba trở thành $-H(\pi)H(\varphi)^{-1}$, và đây là $\delta$ theo @eq:lexh-sign.
3. Phức $\operatorname{cone}(f)$ là $\mathbb{Z} \xrightarrow{3} \mathbb{Z}$ ở các bậc $-1$ và $0$. Một tự đồng cấu là một cặp số nguyên $(x, y)$ với $3x = 3y$, nên $x = y$. Một đồng luân là một số nguyên $s$, và nó cho $(3s, 3s)$. Vậy nhóm là $\mathbb{Z}/3$, sinh bởi $1$. Theo cùng cách, $[\mathbb{Z}, \operatorname{cone}(f)] = \mathbb{Z}/3$ được sinh bởi $\iota$, và $[\operatorname{cone}(f), \mathbb{Z}[1]] = \mathbb{Z}/3$ bởi $\pi$.

    Giả sử $(\alpha, \beta, \gamma)$ là một đẳng cấu từ $(f, \iota, \pi)$ đến một dãy $(g, \iota', -\pi')$. Theo @exr:lexh-homotopic-cones có $u\colon \operatorname{cone}(f) \to \operatorname{cone}(g)$ với $u\iota = \iota'\beta$ và $\pi'u = \alpha[1]\pi$, và $u$ là một đẳng cấu trong $\mathsf{K}(\mathsf{Ab})$ như trong @exr:lexh-composite. Đặt $\gamma' = u^{-1}\gamma$. Khi đó $\gamma'\iota = u^{-1}\iota'\beta = \iota$ và $-\pi\gamma' = -\alpha[1]^{-1}\pi'\gamma = \pi$. Viết $\gamma' = k \cdot 1$ với $k \in \mathbb{Z}/3$. Đẳng thức thứ nhất cho $k = 1$, và đẳng thức thứ hai cho $k = -1$. Đây là một mâu thuẫn.
:::

::: solution exr:lexh-couple
1. Lấy $p$ trên $D'$, $\rho'(px) = [\rho(x)]$ và $\delta'[e] = \delta(e)$. Nếu $px = 0$, thì $x = \delta(e)$ và $\rho(x) = \beta(e)$, nên $\rho'$ được định nghĩa tốt. Nếu $\beta(e) = 0$, thì $\delta(e) \in \ker \rho = pD$, và $\delta$ là $0$ trên $\operatorname{im} \beta$. Với tính khớp: $\rho'(px) = 0$ nghĩa là $\rho(x) = \rho\delta(e)$, tức là $x \in \delta(e) + pD$, tức là $px \in p^2D$. Tiếp theo, $\delta'[e] = 0$ nghĩa là $e = \rho(x)$. Cuối cùng, $y \in pD$ với $py = 0$ là $\delta(e)$ với $\rho\delta(e) = 0$.
2. Theo dạng chuẩn Smith, $C$ là một tổng của các phức $\mathbb{Z}$ và $\mathbb{Z} \xrightarrow{m} \mathbb{Z}$, nên cho $C$ là $\mathbb{Z} \xrightarrow{p^k} \mathbb{Z}$. Cho $e$ và $x$ là các phần tử sinh. Hợp thành của bước $r$ gửi $e$ đến lớp của $\rho(y)$, trong đó $\delta(e) = p^{r-1}y$. Ở đây $\delta(e) = p^{k-1}x$. Với $r < k$ ta lấy $y = p^{k-r}x$, và $\rho(y) = 0$. Vậy cả hai lớp sống sót. Với $r = k$ ta lấy $y = x$, và $\rho(x) \neq 0$.
3. Hạng của hợp thành của bước $k$ là số các hạng tử $\mathbb{Z}/p^k$, và các lớp sống sót qua mọi bước đến từ các hạng tử $\mathbb{Z}$. Vậy các bước xác định $H(C)$ sai khác phần xoắn có cấp nguyên tố cùng nhau với $p$.
:::

::: solution exr:lexh-realize
1. Cho $A$ và $C$ là các phức gồm các không gian đã cho với $d = 0$, và cho $\delta\colon C \to A[1]$ là cấu xạ đã cho. Đặt $B^i = A^i \oplus C^i$ với $d(a, c) = (\delta c, 0)$. Dãy $0 \to A \to B \to C \to 0$ có $\theta = \delta$, nên cấu xạ nối của nó là $\delta$. $H^i(B)$ của nó là $\operatorname{coker} \delta \oplus \ker \delta$. Không gian đã cho ở vị trí này có không gian con $\operatorname{coker} \delta$ với thương $\ker \delta$, và một phần bù cho một đẳng cấu phù hợp với hai cấu xạ.
2. Giả sử nó đến từ $0 \to A \xrightarrow{f} B \to C \to 0$. Cho $a \in A^1$ và $y \in B^1$ là các đối chu trình có các lớp sinh ra $H^1(A)$ và $H^1(B)$. Khi đó $fa = 2y + db_0$. Trên $\mathbb{Z}/4$ ta có $4y = 0$, nên $2fa = 2db_0$. Vậy $z = (2a, -2b_0)$ là một đối chu trình của $\operatorname{cone}(f)$, và $2z = 0$. Ảnh $[2a]$ của nó trong $H^1(A) = \mathbb{Z}/4$ khác $0$. Nhưng $H^0(\operatorname{cone}(f)) \cong H^0(C) = \mathbb{Z}/4$ đi vào $H^1(A)$ bằng $2$, nên mọi phần tử có cấp không quá $2$ đi đến $0$. Đây là một mâu thuẫn.
3. Cho $A$ là $\mathbb{Z} \xrightarrow{4} \mathbb{Z}$ ở các bậc $0$ và $1$, và cho $B$ là tổng của $\mathbb{Z}/2$ ở bậc $0$ và một bản sao của $A$. Cho $f(a) = (a \bmod 2,\ 2a)$ ở bậc $0$ và $f(a) = 2a$ ở bậc $1$. Các đối chu trình bậc $0$ của $\operatorname{cone}(f)$ là các $(-2b, e, b)$ với $b \in \mathbb{Z}$ và $e \in \mathbb{Z}/2$, và các đối bờ là các bội của $(-4, 1, 2)$. Vậy $H^0$ là $\mathbb{Z}/4$, sinh bởi $(-2, 0, 1)$, và hai lần phần tử sinh này là ảnh của $H^0(B)$. Nó đi đến $-2 = 2$ trong $H^1(A)$. Ở bậc $1$ ta tìm được $\mathbb{Z}/(2, 4) = \mathbb{Z}/2$. Dãy $0 \to A \to \operatorname{cyl}(f) \to \operatorname{cone}(f) \to 0$ cho khẳng định cần chứng minh.

    Dãy này cho một phần tử của $\operatorname{Ext}^3(\mathbb{Z}/2, \mathbb{Z}/2)$, và phần tử này là cản trở. Trên $\mathbb{Z}$, mọi $\operatorname{Ext}^3$ là $0$. Trên $\mathbb{Z}/4$, nhóm này có cấp $2$, và dãy đã cho là phần tử sinh của nó.
:::

::: solution exr:lexh-compute-bockstein
Cho $D_i$ là ma trận nguyên của $d\colon C^i \to C^{i+1}$. Tìm một cơ sở của $H^i(C/pC)$ bằng phép khử hàng modulo $p$, và nâng mỗi đối chu trình của cơ sở lên một vectơ nguyên $c$. Mọi phần tử của $D_i c$ chia hết cho $p$. Rút gọn $a = D_i c / p$ modulo $p$, và viết nó theo cơ sở của $H^{i+1}(C/pC)$ modulo các cột của $D_i$. Đây là cột của $\beta$. Hàm `Bockstein` trong `examples/A10/lexh` làm điều này, và bài kiểm thử của nó so sánh hạng với dạng chuẩn Smith.
:::

::: solution exr:lexh-lean-cone
Trong phạm trù đồng luân, các tựa đẳng cấu là các cấu xạ có nón acyclic, và Mathlib phát biểu điều này cho các tam giác phân biệt.

```lean
import Mathlib

open CategoryTheory

example {V : Type*} [Category V] [Abelian V] {A B : CochainComplex V ℤ}
    (f : A ⟶ B) (h : (CochainComplex.mappingCone f).Acyclic) : QuasiIso f := by
  rw [← HomologicalComplex.mem_quasiIso_iff,
    ← HomotopyCategory.quotient_map_mem_quasiIso_iff,
    HomotopyCategory.quasiIso_eq_trW_subcategoryAcyclic]
  exact ObjectProperty.trW.mk _
    (HomotopyCategory.mappingCone_triangleh_distinguished f)
    ((HomotopyCategory.quotient_obj_mem_subcategoryAcyclic_iff_acyclic _).2 h)
```
:::
