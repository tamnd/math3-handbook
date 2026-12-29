---
title: "Công thức động học và công thức Crofton"
source: content/G26-convex-geometry/12-valuations/07-vltn-kinematic.md
source_hash: "bc28e30c"
translator: agent
reviewed_by: ""
---

Di chuyển một vật thể lồi $L$ một cách ngẫu nhiên và lấy giao của nó với một vật thể cố định $K$. Giá trị trung bình của $V_j(K \cap gL)$ là bao nhiêu? Định lý Hadwiger trả lời câu hỏi này hai lần, một lần theo $K$ và một lần theo $L$, và các hình cầu cho ta các hằng số. Sau đó một phép lấy giới hạn cho **công thức Crofton** cho các mặt phẳng ngẫu nhiên, và **bài toán cái kim Buffon** là trường hợp đầu tiên của công thức này.

## Độ đo trên các phép dời hình

Gọi $G_n$ là nhóm các phép dời hình thuận $g(x) = \rho x + t$ của $\mathbb{R}^n$, với $\rho \in SO(n)$ và $t \in \mathbb{R}^n$. Ta đồng nhất $g$ với cặp $(\rho, t)$. Gọi $\nu$ là độ đo xác suất bất biến trên $O(n)$ của @lem:mixv-rotation-measure.

::: lemma lem:vltn-motion-measure (Độ đo trên các phép dời hình) {lean="none: Mathlib có haarMeasure, nhưng không có độ đo này trên các phép dời hình"}
Ta có $\nu(SO(n)) = 1/2$. Vì vậy $\nu_+ = 2\nu$, thu hẹp lên các tập Borel của $SO(n)$, là một độ đo xác suất trên $SO(n)$. Độ đo này không đổi dưới các ánh xạ $\rho \mapsto \sigma\rho$, $\rho \mapsto \rho\sigma$ với $\sigma \in SO(n)$, và $\rho \mapsto \rho^{-1}$. Độ đo tích $dg = d\nu_+(\rho)\, dt$ trên $G_n$ không đổi dưới các ánh xạ $g \mapsto hg$, $g \mapsto gh$ với $h \in G_n$, và $g \mapsto g^{-1}$.
:::

::: proof
Gọi $r$ là ma trận chéo có các phần tử $-1, 1, \dots, 1$. Khi đó $r\,SO(n) = O(n) \setminus SO(n)$, nên hai tập này có cùng độ đo $1/2$. Tính bất biến trái và bất biến phải của $\nu_+$ suy ra từ tính bất biến tương ứng của $\nu$. Độ đo $\tilde\nu(E) = \nu(E^{-1})$ là một độ đo xác suất Borel trên $O(n)$ thỏa mãn $\tilde\nu(gE) = \nu(E^{-1}g^{-1}) = \nu(E^{-1}) = \tilde\nu(E)$. Theo tính duy nhất trong @lem:mixv-rotation-measure, $\tilde\nu = \nu$, và điều này cho tính bất biến của $\nu_+$ dưới ánh xạ $\rho \mapsto \rho^{-1}$.

Cho $h = (\sigma, s)$ và cho $F \ge 0$ là một hàm Borel trên $G_n$. Khi đó $hg = (\sigma\rho, \sigma t + s)$, $gh = (\rho\sigma, \rho s + t)$ và $g^{-1} = (\rho^{-1}, -\rho^{-1} t)$. Độ đo Lebesgue không đổi dưới các ánh xạ trực giao và các phép tịnh tiến. Vì vậy với $\rho$ cố định, tích phân bên trong $\int F \, dt$ không đổi khi ta thay $t$ bởi $\sigma t + s$, $\rho s + t$ hoặc $-\rho^{-1}t$. Khi đó tính bất biến của $\nu_+$ và @thm:fub-tonelli cho $\int F(hg)\, dg = \int F(gh)\, dg = \int F(g^{-1})\, dg = \int F(g)\, dg$.
:::

Do đó $\nu_+$ là độ đo Haar của $SO(n)$ có khối lượng $1$. Với $n = 1$, nó là khối lượng đơn vị tại ánh xạ đồng nhất.

::: lemma lem:vltn-sections (Các thiết diện ngẫu nhiên) {lean="none: Mathlib không có vật thể lồi loại này"}
Cho $K, L, M \in \mathcal{K}^n$ và $0 \le j \le n$, và đặt $f(g) = V_j(K \cap gL)$, với $V_j(\varnothing) = 0$.

1. Hàm $f$ nửa liên tục trên, $0 \le f \le V_j(K)$, và $f = 0$ bên ngoài một tập có độ đo hữu hạn. Vì vậy $f$ khả tích theo $dg$.
2. Nếu $C_i \to C$ trong $\mathcal{K}^n$ và $C \cap \operatorname{int} M \ne \varnothing$, thì $C_i \cap M \to C \cap M$.
3. Cho $\rho \in SO(n)$ và $T = \{t : K \cap (\rho L + t) \ne \varnothing\}$. Nếu $\operatorname{int} K \ne \varnothing$, thì tập các $t \in T$ với $\operatorname{int} K \cap (\rho L + t) = \varnothing$ là một tập có độ đo không. Nếu $\operatorname{int} L \ne \varnothing$, thì điều tương tự đúng cho tập các $t \in T$ với $K \cap (\rho \operatorname{int} L + t) = \varnothing$.
:::

::: proof
Phần 1. Theo @thm:mixv-steiner và @def:mixv-intrinsic-volume, $V_j$ là một bội dương của một thể tích hỗn hợp, nên theo phần 6 của @thm:mixv-rules, nó đơn điệu đối với quan hệ bao hàm. Điều này cho $f \le V_j(K)$. Cho $g_i = (\rho_i, t_i) \to g$, và chuyển sang một dãy con mà dọc theo nó $f(g_i)$ tiến tới $\limsup f(g_i)$. Nếu vô hạn tập $K \cap g_i L$ là rỗng, thì giới hạn bằng $0 \le f(g)$. Trong trường hợp ngược lại, @thm:cbod-blaschke cho một dãy con nữa với $K \cap g_iL \to D$. Mỗi $x \in D$ là giới hạn của các điểm $x_i \in K \cap g_iL$, nên $x \in K$; và $\rho_i^{-1}(x_i - t_i) \in L$ tiến tới $\rho^{-1}(x - t)$, nên $x \in gL$. Do đó $D \subseteq K \cap gL$, và theo @prop:vltn-intrinsic và tính đơn điệu, $\lim f(g_i) = V_j(D) \le f(g)$. Nếu $K, L \subseteq RB$, thì $f(g) \ne 0$ kéo theo $|t| \le 2R$.

Phần 2. Chọn $z \in C$ và $r > 0$ với $z + rB \subseteq M$, và lấy $x \in C \cap M$ và $0 < s \le 1$. Điểm $y = (1 - s)x + sz$ nằm trong $C$, và $y + srB = (1-s)x + s(z + rB) \subseteq M$. Nếu $d_H(C_i, C) < sr$, thì có $y_i \in C_i$ với $|y_i - y| < sr$, nên $y_i \in C_i \cap M$ và $|y_i - x| \le s \operatorname{diam} C + d_H(C_i, C)$. Vì vậy mỗi điểm của $C \cap M$ cách $C_i \cap M$ không quá $s \operatorname{diam} C + d_H(C_i, C)$, với mọi $s$ và mọi $i$ đủ lớn. Ngược lại, nếu có các điểm $w_i \in C_i \cap M$ cách $C \cap M$ ít nhất $\varepsilon$ với vô hạn chỉ số $i$, thì một điểm giới hạn $w$ của chúng sẽ nằm trong $C \cap M$, điều này sai.

Phần 3. Đặt $Q = K - \rho L$, là một vật thể lồi, khi đó $T = Q$. Lấy $q \in \operatorname{int} Q$, và chọn $z \in \operatorname{int} K$ và $y_0 \in L$. Với $\varepsilon > 0$ nhỏ, điểm $q' = q + \varepsilon(q - z + \rho y_0)$ nằm trong $Q$; viết $q' = k' - \rho y'$. Khi đó $q = \frac{1}{1+\varepsilon} q' + \frac{\varepsilon}{1+\varepsilon}(z - \rho y_0)$, và theo @lem:cvxh-segment, điểm $\frac{1}{1+\varepsilon} k' + \frac{\varepsilon}{1+\varepsilon} z$ nằm trong $\operatorname{int} K$. Vậy $q \in \operatorname{int} K - \rho L$, và tập đang xét nằm trong $\partial Q$. Trường hợp của $\operatorname{int} L$ cũng như vậy. Cuối cùng, $\operatorname{vol}(\partial Q) = 0$. Điều này đúng nếu $Q$ nằm trong một siêu phẳng. Trong trường hợp ngược lại, lấy $z \in \operatorname{int} Q$. Theo @lem:cvxh-segment, $z + (1-\varepsilon)(Q - z) \subseteq \operatorname{int} Q$, nên $\partial Q$ nằm trong $(z + (1+\varepsilon)(Q - z)) \setminus (z + (1 - \varepsilon)(Q - z))$, một tập có thể tích $((1+\varepsilon)^n - (1-\varepsilon)^n) \operatorname{vol} Q$.
:::

## Công thức động học

::: theorem thm:vltn-kinematic (Công thức động học) {lean="none: Mathlib không có thể tích nội tại"}
Cho $K, L \in \mathcal{K}^n$ và $0 \le j \le n$. Khi đó
$$ \int_{G_n} V_j(K \cap gL) \, dg = \sum_{k=j}^{n} c_{njk} V_k(K) V_{n+j-k}(L), \qquad c_{njk} = \frac{\binom{k}{j} \kappa_k \kappa_{n+j-k}}{\binom{n}{k-j} \kappa_n \kappa_j} . $$ {#eq:vltn-kinematic}
:::

::: proof
Gọi $\Phi(K, L)$ là vế trái; theo @lem:vltn-sections, vế trái hữu hạn.

Bước 1: hai lần dùng định lý Hadwiger. Nếu $K \cup K'$ lồi, thì $(K \cup K') \cap gL = (K \cap gL) \cup (K' \cap gL)$ cũng lồi, và $(K \cap K') \cap gL = (K \cap gL) \cap (K' \cap gL)$. Vì vậy $\Phi$ là một hàm định giá theo $K$, và theo cùng cách đó, cũng là một hàm định giá theo $L$. Vì $V_j(hK \cap gL) = V_j(K \cap h^{-1}gL)$, @lem:vltn-motion-measure cho $\Phi(hK, L) = \Phi(K, L) = \Phi(K, hL)$. Cho $\operatorname{int} L \ne \varnothing$ và $K_i \to K$. Nếu $K \cap gL = \varnothing$, thì $K_i \cap gL = \varnothing$ với $i$ lớn, vì hai tập compact rời nhau có khoảng cách dương. Nếu $K \cap \operatorname{int}(gL) \ne \varnothing$, thì theo phần 2 của @lem:vltn-sections, $V_j(K_i \cap gL) \to V_j(K \cap gL)$. Các phép $g$ còn lại với $K \cap gL \ne \varnothing$ lập thành một tập Borel, là hiệu của một tập đóng và một tập mở, và theo phần 3 và @thm:fub-tonelli, tập này có độ đo không. Với $i$ lớn, ta có $K_i \subseteq K + B$, nên $V_j(K_i \cap gL)$ không vượt quá $V_j(K + B)$ nhân với hàm chỉ thị của $\{g : (K + B) \cap gL \ne \varnothing\}$. Theo @thm:mct-dominated, $\Phi(K_i, L) \to \Phi(K, L)$. Vì vậy @thm:vltn-hadwiger cho các số $a_k(L)$ với $\Phi(K, L) = \sum_k a_k(L) V_k(K)$ với mọi $K$. Theo cùng cách đó, với $M = K$ trong phần 2, với mỗi $K$ có điểm trong, có các số $b_m(K)$ thỏa mãn $\Phi(K, L) = \sum_m b_m(K) V_m(L)$ với mọi $L$.

Bước 2: một đa thức theo cả hai vật thể. Cố định các bán kính $0 < r_0 < \dots < r_n$. Ma trận $(r_i^k V_k(B))_{i,k}$ khả nghịch, vì nó là tích của một ma trận Vandermonde với một ma trận chéo có các phần tử dương. Gọi $(w_{ki})$ là ma trận nghịch đảo của nó. Với $\operatorname{int} L \ne \varnothing$, Bước 1 cho $a_k(L) = \sum_i w_{ki} \Phi(r_iB, L) = \sum_m c_{km} V_m(L)$ với $c_{km} = \sum_i w_{ki} b_m(r_iB)$. Vậy $\Phi(K, L) = \sum_{k,m} c_{km} V_k(K) V_m(L)$. Với một $L$ tổng quát, các vật thể $K \cap g(L + \varepsilon B)$ giảm về $K \cap gL$ khi $\varepsilon \downarrow 0$. Nếu $K \cap gL = \varnothing$, thì theo tính compact, các vật thể đó là rỗng với $\varepsilon$ nhỏ. Trong trường hợp ngược lại, chúng tiến tới $K \cap gL$, vì các điểm của chúng cách $K \cap gL$ ít nhất $\delta$ sẽ có một điểm giới hạn nằm trong mọi vật thể đó, và do đó nằm trong $K \cap gL$. Với cận $V_j(K)$ trên tập $\{g : K \cap g(L + B) \ne \varnothing\}$, @thm:mct-dominated cho $\Phi(K, L + \varepsilon B) \to \Phi(K, L)$, và $V_m(L + \varepsilon B) \to V_m(L)$. Vậy công thức đúng với mọi $K$ và $L$.

Bước 3: các bậc. Với $s > 0$, ta có $sK \cap (\rho sL + t) = s(K \cap (\rho L + t/s))$, và $V_j$ thuần nhất bậc $j$. Đổi biến $t = st'$, ta được $\Phi(sK, sL) = s^{n+j} \Phi(K, L)$. Đặt $K = rB$ và $L = B$:
$$ \sum_{k,m} c_{km} V_k(B) V_m(B) \, r^k (s^{k+m} - s^{n+j}) = 0 \quad \text{với mọi } r, s > 0 . $$
Với $k$ cố định, hệ số của $r^k s^{k+m}$ với $k + m \ne n + j$ là $c_{km} V_k(B) V_m(B)$, nên $c_{km} = 0$ trừ khi $m = n + j - k$. Điều này đòi hỏi $k \ge j$. Viết $c_{njk} = c_{k, n+j-k}$.

Bước 4: các hằng số. Công thức Steiner cho $B^{(p)} + tB^{(p)} = (1+t)B^{(p)}$ trong $\mathbb{R}^p$ cho
$$ V_i(B^{(p)}) = \binom{p}{i} \frac{\kappa_p}{\kappa_{p-i}}, \qquad \int_{\{b \in \mathbb{R}^p : |b| \le 1\}} (1 - |b|^2)^{i/2} \, db = \frac{\kappa_{p+i}}{\kappa_i} ; $$ {#eq:vltn-balls}
tích phân suy ra từ @thm:fub-fubini áp dụng cho hình cầu đơn vị của $\mathbb{R}^p \times \mathbb{R}^i$, mà thiết diện tại $b$ là một hình cầu bán kính $(1 - |b|^2)^{1/2}$. Cố định $k \ge j$, đặt $B^{(k)} = B \cap (\mathbb{R}^k \times \{0\})$, và cho $0 < s < 1$. Theo @prop:mixv-intrinsic, $V_i(B^{(k)}) = 0$ với $i > k$ và $V_k(B^{(k)}) = \kappa_k$. Vì vậy vế phải của @eq:vltn-kinematic cho cặp $(B^{(k)}, sB)$ là một đa thức theo $s$ có số hạng bậc thấp nhất là $c_{njk} \kappa_k V_{n+j-k}(B) s^{n+j-k}$.

Ở vế trái, $\rho sB = sB$. Viết $t = (a, b)$ với $a \in \mathbb{R}^k$ và $b \in \mathbb{R}^{n-k}$. Nếu $|b| \le s$ và $|a| \le 1 - s$, thì $B^{(k)} \cap (sB + t)$ là một hình cầu $k$ chiều bán kính $(s^2 - |b|^2)^{1/2}$. Nếu $|b| > s$, thì giao này rỗng. Các $t$ còn lại thỏa mãn $1 - s < |a| \le 1 + s$ và $|b| \le s$, và tại đó $V_j \le s^j V_j(B)$. Theo @eq:vltn-balls, vế trái bằng
$$ \kappa_k (1-s)^k \, V_j(B^{(k)}) \, \frac{\kappa_{n-k+j}}{\kappa_j} \, s^{n+j-k} + O(s^{n+j-k+1}) . $$
So sánh các số hạng chứa $s^{n+j-k}$ và dùng @eq:vltn-balls cho $V_j(B^{(k)})$ và $V_{n+j-k}(B)$. Ta được giá trị của $c_{njk}$ trong @eq:vltn-kinematic.
:::

Các hằng số thỏa mãn $c_{njj} = c_{njn} = 1$. Trong mặt phẳng, $c_{2,0,1} = 2/\pi$. Trong không gian, $c_{3,0,1} = c_{3,0,2} = 1/2$ và $c_{3,1,2} = \pi/4$. Chương trình của chúng tôi kiểm tra các giá trị này, trường hợp $j = 0$ cho hai hình cầu đến $n = 5$, trong đó vế trái là $\kappa_n (r + s)^n$, và các tích phân trong @eq:vltn-balls.

Với $j = 0$, $V_0(K \cap gL)$ bằng $1$ nếu $K$ gặp $gL$ và bằng $0$ nếu không. Vì vậy @eq:vltn-kinematic đo tập các phép dời hình $g$ sao cho $gL$ gặp $K$. Trường hợp này là **công thức động học chính**.

::: corollary cor:vltn-principal (Công thức động học chính) {lean="none: Mathlib không có thể tích nội tại"}
Với $K, L \in \mathcal{K}^n$,
$$ \int_{G_n} V_0(K \cap gL) \, dg = \sum_{k=0}^n \frac{\kappa_k \kappa_{n-k}}{\binom{n}{k} \kappa_n} V_k(K) V_{n-k}(L) . $$
Trong mặt phẳng, cho $K$ và $L$ có các diện tích $A, A'$ và các chu vi $p, p'$, và đo các phép quay bằng góc, để $SO(2)$ có độ đo toàn phần $2\pi$. Khi đó độ đo của tập các phép dời hình $g$ với $K \cap gL \ne \varnothing$ bằng $2\pi(A + A') + pp'$.
:::

::: proof
Đặt $j = 0$ trong @eq:vltn-kinematic. Trong mặt phẳng, @eq:mixv-first-intrinsic và @eq:cbod-perimeter cho $V_1 = p/2$, nên tổng bằng $A + A' + (2/\pi)(p/2)(p'/2)$. Nhân với $2\pi$.
:::

## Công thức Crofton

Cho $0 \le q \le n - 1$, đặt $E_0 = \mathbb{R}^q \times \{0\}$, và đặt $E_0^\perp = \{0\} \times \mathbb{R}^{n-q}$. Mỗi không gian con afin $q$ chiều $E$ có dạng $\rho(E_0 + b)$ với $\rho \in SO(n)$ và $b \in E_0^\perp$. Với một hàm $F \ge 0$ của $E$, đặt
$$ \int F(E) \, d\mu_q(E) = \int_{SO(n)} \int_{E_0^\perp} F(\rho(E_0 + b)) \, db \, d\nu_+(\rho) . $$
Vậy $\mu_q$ là ảnh của tích của $\nu_+$ với độ đo Lebesgue qua ánh xạ $(\rho, b) \mapsto \rho(E_0 + b)$. Độ đo $\mu_q$ bất biến qua phép dời hình. Với $g(x) = \sigma x + t$, ta có $g(\rho(E_0 + b)) = \sigma\rho(E_0 + b + b')$, trong đó $b'$ là hình chiếu của $(\sigma\rho)^{-1} t$ lên $E_0^\perp$. Với $\rho$ cố định, phép dịch chuyển một đoạn $b'$ giữ nguyên độ đo Lebesgue trên $E_0^\perp$, và $\nu_+$ bất biến dưới ánh xạ $\rho \mapsto \sigma\rho$.

::: theorem thm:vltn-crofton (Công thức Crofton) {lean="none: Mathlib không có thể tích nội tại"}
Cho $K \in \mathcal{K}^n$ và $0 \le j \le q \le n - 1$. Khi đó
$$ \int V_j(K \cap E) \, d\mu_q(E) = c_{n,j,n+j-q} V_{n+j-q}(K) . $$ {#eq:vltn-crofton}
:::

::: proof
Theo lập luận của phần 1 của @lem:vltn-sections, hàm dưới dấu tích phân nửa liên tục trên theo $(\rho, b)$. Cho $K \subseteq RB$, đặt $B_0 = B \cap E_0$, và cho $s > R$. Trong $\Phi(K, sB_0)$, viết $t = \rho(a + b)$ với $a \in E_0$ và $b \in E_0^\perp$. Ánh xạ $t \mapsto \rho^{-1}t$ giữ nguyên độ đo Lebesgue, nên @thm:fub-tonelli cho
$$ \Phi(K, sB_0) = \int_{SO(n)} \int_{E_0^\perp} \int_{E_0} V_j(K \cap \rho(sB_0 + a + b)) \, da \, db \, d\nu_+(\rho) . $$
Đặt $D = K \cap \rho(E_0 + b)$. Một điểm $\rho(x + b)$ với $x \in E_0$ chỉ nằm trong $RB$ khi $|x| \le R$, nên $D \subseteq \rho(RB_0 + b)$. Nếu $|a| \le s - R$, thì hàm dưới dấu tích phân bằng $V_j(D)$; nếu $|a| > s + R$, thì nó bằng $0$; và nó không bao giờ lớn hơn $V_j(D)$. Vì vậy tích phân bên trong nằm giữa $\kappa_q (s - R)^q V_j(D)$ và $\kappa_q (s+R)^q V_j(D)$. Theo @thm:vltn-kinematic, $\Phi(K, sB_0) = \sum_k c_{njk} V_k(K) V_{n+j-k}(B_0) s^{n+j-k}$, và các số hạng với $n + j - k > q$ bằng không. Chia cho $\kappa_q s^q$ và cho $s \to \infty$. Vì $V_q(B_0) = \kappa_q$, chỉ còn lại số hạng $k = n + j - q$.
:::

Với $j = 0$ và $q = n - 1$, theo @eq:mixv-first-intrinsic, hằng số nhân với $V_1$ là bề rộng trung bình: độ đo của tập các siêu phẳng gặp $K$ bằng $w(K)$. Với $n = 2$ và $q = 1$, độ đo của tập các đường thẳng gặp $K$ bằng $(2/\pi) V_1(K) = \operatorname{per}(K)/\pi$. @fig:vltn-lines cho thấy các đường thẳng như vậy.

::: figure fig:vltn-lines {fig=g26-vltn-lines width=0.6}
Các đường thẳng ngẫu nhiên và một vật thể lồi. Mười sáu đường thẳng gặp một hình tròn (nét đứt); các đường thẳng gặp vật thể được tô màu. Độ đo của tập các đường thẳng gặp vật thể bằng chu vi của nó chia cho $\pi$.
:::

## Bài toán cái kim Buffon

::: corollary cor:vltn-buffon (Bài toán cái kim Buffon) {lean="none: Mathlib có trường hợp kim ngắn dưới tên BuffonsNeedle.buffon_short, nằm ngoài thư viện chính"}
Cho $d, \ell > 0$, đặt $N = [0, \ell e_1]$, và vẽ các đường thẳng $y = md$, $m \in \mathbb{Z}$, trong mặt phẳng. Cho $\rho$ có phân phối $\nu_+$ và cho $t$ có phân phối đều trên $[0,1] \times [0, d]$, độc lập với $\rho$. Khi đó giá trị trung bình của số đường thẳng gặp $\rho N + t$ bằng $2\ell/(\pi d)$. Nếu $\ell \le d$, thì số này cũng là xác suất để cái kim gặp một đường thẳng.
:::

::: proof
Gọi $X$ là số các đường thẳng như vậy. Tọa độ $x$ của $t$ không ảnh hưởng gì. Với $\rho$ cố định, các khoảng $[-md, -md + d)$ lát kín $\mathbb{R}$, nên @thm:fub-tonelli cho
$$ \mathbb{E} X = \frac{1}{d} \int_{SO(2)} \int_{\mathbb{R}} \mathbf{1}[(\rho N + s e_2) \cap \mathbb{R} e_1 \ne \varnothing] \, ds \, d\nu_+(\rho) . $$
Mặt khác, $\rho N + se_2$ gặp $\mathbb{R}e_1$ khi và chỉ khi $N$ gặp $\rho^{-1}(E_0 - se_2)$. Vì $\nu_+$ không đổi dưới ánh xạ $\rho \mapsto \rho^{-1}$, $\mathbb{E}X$ bằng $1/d$ nhân với $\mu_1$-độ đo của tập các đường thẳng gặp $N$. Theo @eq:vltn-crofton, số này bằng $c_{2,0,1} V_1(N)/d = 2\ell/(\pi d)$. Nếu $\ell \le d$ và $X \ge 2$, thì $\ell = d$ và $\rho N$ thẳng đứng. Điều này chỉ xảy ra với hai phép quay, một tập có độ đo không, vì độ đo bất biến $\nu_+$ gán cùng một khối lượng cho vô hạn điểm phân biệt. Vậy $X \in \{0, 1\}$ hầu chắc chắn, và $\mathbb{P}(X = 1) = \mathbb{E}X$.
:::

Với $\ell = d$, xác suất bằng $2/\pi \approx 0.6366$. Chương trình của chúng tôi ném $10^6$ cái kim với một hạt giống (seed) cố định cho các số ngẫu nhiên và được $0.636699$; với $\ell = 3d$, chương trình được giá trị trung bình $1.910182$, so với $6/\pi \approx 1.909859$. @fig:vltn-buffon cho thấy một vài lần ném.

```go file=examples/G26/valuations/valuations.go region=needle
// Needle throws n needles of length l on lines at distance d, with a fixed
// seed. It returns the share of needles that meet a line and the mean
// number of crossings.
func Needle(n int, l, d float64, seed int64) (hit, mean float64) {
    rng := rand.New(rand.NewSource(seed))
    hits, total := 0, 0
    for i := 0; i < n; i++ {
        y := rng.Float64() * d        // height of one end
        th := rng.Float64() * math.Pi // direction
        y2 := y + l*math.Sin(th)      // height of the other end
        c := int(math.Floor(y2 / d))  // lines y = kd crossed, k = 1..c
        if c > 0 {
            hits++
        }
        total += c
    }
    return float64(hits) / float64(n), float64(total) / float64(n)
}
```

::: figure fig:vltn-buffon {fig=g26-vltn-buffon width=0.75}
Bốn mươi cái kim có độ dài $\ell = d$, được ném ngẫu nhiên lên các đường thẳng cách nhau $d$. Các cái kim gặp một đường thẳng có màu xanh lá, và các cái kim còn lại có màu xám. Chúng tôi đã chọn hạt giống của các số ngẫu nhiên để hình dễ đọc, sao cho không có cái kim nào có đầu mút nằm gần một đường thẳng. Ở đây $26$ trong $40$ cái kim gặp một đường thẳng; về lâu dài, tỉ lệ này tiến tới $2/\pi$.
:::

::: check chk:vltn-kinematic

1. Cho $K = L$ là hình tròn đơn vị. Dùng @cor:vltn-principal để tìm độ đo của tập các phép dời hình thỏa mãn $K \cap gL \ne \varnothing$, với độ đo toàn phần của các phép quay bằng $2\pi$, và kiểm tra trực tiếp kết quả đó.
2. Tìm $\mu_1$-độ đo của tập các đường thẳng trong $\mathbb{R}^3$ gặp hình lập phương đơn vị.
3. Một cái kim có độ dài $\ell = 2d$. Tìm giá trị trung bình của số đường thẳng mà nó gặp. Vì sao số này không phải là một xác suất?
:::
