---
title: "Nhóm modula"
source: content/G12-lie-groups/12-lattices/03-mahl-modular.md
source_hash: "93280875"
translator: agent
reviewed_by: ""
---

Cho $G = SL(n, \mathbb{R})$ và $\Gamma = SL(n, \mathbb{Z})$. Mục này mô tả $G/\Gamma$ với $n = 2$ và tính đối thể tích. Trước hết ta cần các tọa độ trên $G$ mà trong đó độ đo Haar đơn giản, và ta lấy chúng cho mọi $n$ cùng một lúc. Cho $K = SO(n)$, cho $A$ là nhóm các ma trận đường chéo $a = \operatorname{diag}(a_1, \dots, a_n)$ với $a_i > 0$ và $\det a = 1$, và cho $N$ là nhóm các ma trận tam giác trên có $1$ trên đường chéo.

::: lemma lem:mahl-kan (Độ đo Haar trong các tọa độ $KAN$) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mọi $g \in SL(n, \mathbb{R})$ viết được dưới dạng $g = kan$ theo đúng một cách, với $k \in K$, $a \in A$, $n \in N$. Ánh xạ $(k, a, n) \mapsto kan$ là một phép đồng phôi từ $K \times A \times N$ đến $G$. Một độ đo Haar của $G$ là
$$ d\mu_G(kan) = \rho(a) \, dk \, da \, dn , \qquad \rho(a) = \prod_{i < j} \frac{a_i}{a_j} , $$ {#eq:mahl-kan}
trong đó $dk$ và $da$ là các độ đo Haar của $K$ và $A$, và $dn = \prod_{i < j} dn_{ij}$.
:::

::: proof
Cho $v_1, \dots, v_n$ là các cột của $g$. Quá trình Gram-Schmidt cho các vectơ trực chuẩn $k_1, \dots, k_n$ và các số $a_i > 0$, $n_{ij}$ với
$$ v_j = a_jk_j + \sum_{i < j} a_in_{ij}k_i . $$ {#eq:mahl-gram}
Đây là $g = kan$. Các thừa số là duy nhất và phụ thuộc liên tục vào $g$. Hơn nữa $\det k = \pm 1$ có dấu của $\det g = 1$, nên $k \in K$ và $\det a = 1$.

Cho $B = AN$. Nhóm $K \times B$ tác động lên $G$ bởi $(k, b)\cdot g = kgb^{-1}$. Theo phần thứ nhất, tác động này bắc cầu, và chỉ phần tử đơn vị có điểm bất động, nên trên $G$ có đúng một độ đo Radon bất biến, sai khác một thừa số. Nhóm $G$ đơn modula (@prop:lhaa-unimodular), nên $\mu_G$ là một độ đo như vậy. Ta chứng minh rằng $\rho(a) \, dk \, da \, dn$ cũng là một độ đo như vậy. Nó bất biến dưới $K$. Phép nhân phải với $n' \in N$ thay $n$ bằng $nn'$. Phần tử mới $n_{ij} + n'_{ij} + \sum_{i < l < j} n_{il}n'_{lj}$ là $n_{ij}$ cộng với một hàm của các phần tử gần đường chéo hơn trong cùng hàng, nên $dn$ không đổi. Phép nhân phải với $a' \in A$ cho $kana' = k(aa')(a'^{-1}na')$. Phần tử $n_{ij}$ nhận thừa số $a'_j/a'_i$, nên $dn$ nhận thừa số $\rho(a')^{-1}$, và $\rho(aa') = \rho(a)\rho(a')$ triệt tiêu nó.
:::

Các số $t_i = a_i/a_{i + 1}$ với $1 \le i < n$ là các tọa độ trên $A$. Chúng đồng nhất $A$ với tích của $n - 1$ nhóm $(0, \infty)$, nên ta có thể lấy $da = \prod_i dt_i/t_i$. Trong $\rho$, số $t_l$ xuất hiện một lần cho mỗi cặp $i \le l < j$, nên $\rho(a) = \prod_l t_l^{l(n - l)}$.

Bây giờ cho $n = 2$. Viết $x = n_{12}$ và $y = a_2/a_1 = 1/t_1$. Vì $a_1a_2 = 1$, ta có $a_1 = y^{-1/2}$ và $a_2 = y^{1/2}$. Do đó
$$ d\mu_G = t_1 \, dk \, \frac{dt_1}{t_1} \, dx = dk \, \frac{dx \, dy}{y^2} , $$ {#eq:mahl-hyperbolic}
trong đó $K$ có khối lượng $1$. Cơ sở là $v_1 = y^{-1/2}k_1$, $v_2 = y^{-1/2}(xk_1 + yk_2)$. Nếu ta xem các vectơ là các số phức thì $v_2/v_1 = x + iy$. Vậy điểm $\tau(g) = v_2/v_1$ của nửa mặt phẳng trên là hình dạng của cơ sở, và $K$ xoay cơ sở đó.

Cho $\gamma = \begin{pmatrix} p & q \\ r & s \end{pmatrix} \in \Gamma$. Các cột của $g\gamma$ là $pv_1 + rv_2$ và $qv_1 + sv_2$, nên
$$ \tau(g\gamma) = \frac{s\,\tau(g) + q}{r\,\tau(g) + p} . $$ {#eq:mahl-moebius}
Vậy các quỹ đạo của các ánh xạ $\tau \mapsto (s\tau + q)/(r\tau + p)$ trên nửa mặt phẳng là các hình dạng của các dàn $g\mathbb{Z}^2$. Mỗi $\Lambda$ như vậy có một quỹ đạo, và bài toán là chọn một điểm trong mỗi quỹ đạo. @fig:mahl-modular cho thấy cách chọn.

::: theorem thm:mahl-modular (Nhóm modula là một dàn) {lean="none: Mathlib has the fundamental domain, but not its finite measure"}
Cho $\mathcal{F} = \{ \tau : \operatorname{Im}\tau > 0, \; |\tau| \ge 1, \; |\operatorname{Re}\tau| \le \frac12 \}$.

1. Mọi quỹ đạo của $SL(2, \mathbb{Z})$ trong nửa mặt phẳng trên gặp $\mathcal{F}$.
2. Nếu $\tau$ là một điểm trong của $\mathcal{F}$ và ảnh của nó dưới $\gamma \in SL(2, \mathbb{Z})$ nằm trong $\mathcal{F}$ thì $\gamma = \pm I$.
3. Diện tích của $\mathcal{F}$ theo $dx \, dy/y^2$ là $\pi/3$.
4. $SL(2, \mathbb{Z})$ là một dàn trong $SL(2, \mathbb{R})$. Với độ đo @eq:mahl-hyperbolic, đối thể tích của nó là $\pi/6$. Dàn này không đối compact.
:::

::: figure fig:mahl-modular {fig=g12-mahl-modular width=0.86}
Miền $\mathcal{F}$ (đậm) và một vài ảnh của nó dưới $SL(2, \mathbb{Z})$. Các mũi tên cho thấy biên của $\mathcal{F}$ được dán thế nào: $\tau \mapsto \tau + 1$ trên hai cạnh bên, và $\tau \mapsto -1/\tau$ trên cung tròn.
:::

::: proof
1\. Cho $\Lambda = g\mathbb{Z}^2$, và cho $w_1$ là một vectơ khác không ngắn nhất của $\Lambda$. Nó nguyên thủy, nên nó là vectơ thứ nhất của một cơ sở $w_1, w_2$ của $\Lambda$ (điều này được chứng minh trong chứng minh của @lem:gexp-discrete). Đổi dấu của $w_2$ nếu hướng là âm. Rồi cộng một bội của $w_1$ vào $w_2$ sao cho $\tau' = w_2/w_1$ có $|\operatorname{Re}\tau'| \le \frac12$. Vì $|w_2| \ge |w_1|$, ta có $|\tau'| \ge 1$, nên $\tau' \in \mathcal{F}$. Hai cơ sở dương của $\Lambda$ sai khác nhau bởi một phần tử của $SL(2, \mathbb{Z})$.

2\. Cho $v_1 = 1$ và $v_2 = \tau$. Vì $|\tau| > 1$ và $|\operatorname{Re}\tau| < \frac12$, với các số nguyên $m$ và $k \ne 0$ ta có
$$ |m + k\tau|^2 = m^2 + 2mk\operatorname{Re}\tau + k^2|\tau|^2 > m^2 - |mk| + k^2 \ge 1 . $$ {#eq:mahl-form-bound}
Vậy $\pm 1$ là các vectơ ngắn nhất duy nhất của dàn $\mathbb{Z} + \mathbb{Z}\tau$. Cho $w_1, w_2$ là cơ sở mà $\gamma$ cho, với $\tau' = w_2/w_1 \in \mathcal{F}$. Theo cùng phép tính với $\ge$ thay cho $>$, vectơ $w_1$ là một vectơ ngắn nhất với hình dạng $\tau'$. Do đó $w_1 = \pm 1$. Khi đó $w_2 = \pm(\tau + m)$ với $m \in \mathbb{Z}$, và $\tau' = \tau + m$. Vì $|\operatorname{Re}\tau| < \frac12$ và $|\operatorname{Re}\tau'| \le \frac12$, ta được $m = 0$. Vậy $\gamma = \pm I$.

3\. Diện tích là
$$ \int_{-1/2}^{1/2} \int_{\sqrt{1 - x^2}}^\infty \frac{dy}{y^2} \, dx = \int_{-1/2}^{1/2} \frac{dx}{\sqrt{1 - x^2}} = 2\arcsin\tfrac12 = \frac\pi3 . $$ {#eq:mahl-area}

4\. Cho $F = \{ g : \tau(g) \in \mathcal{F} \}$. Theo phần 1, nó gặp mọi lớp kề. Theo phần 2, nếu hình dạng của một lớp kề không nằm trên biên của $\mathcal{F}$ hay trên các ảnh của biên thì lớp kề đó gặp $F$ tại đúng hai điểm $\pm g$. Biên và các ảnh của nó (chỉ có đếm được ảnh) có độ đo $0$. Vậy @lem:mahl-count cho $\operatorname{covol}(\Gamma) = \mu_G(F)/2 = \pi/6$.

Nếu $G/\Gamma$ compact thì sẽ có một tập compact $C$ với $C\Gamma = G$. (Một số hữu hạn ảnh của các tập mở có bao đóng compact đã phủ thương.) Các số $|gv|$ với $g \in C$ và $v \in \mathbb{Z}^2 \setminus \{0\}$ có một cận dưới $c > 0$, vì $|gv| \ge |v|/\lVert g^{-1} \rVert$. Khi đó mọi dàn có đối thể tích $1$ sẽ có mọi vectơ khác không với độ dài $\ge c$. Nhưng $\operatorname{diag}(1/t, t)\mathbb{Z}^2$ có một vectơ có độ dài $1/t$.
:::

::: example ex:mahl-special-points (Hai hình dạng đặc biệt)
Dàn vuông $\mathbb{Z}^2$ có hình dạng $\tau = i$. Phép xoay góc $90°$ của nó cho một phần tử cấp $4$ trong $SL(2, \mathbb{Z})$ giữ cố định $i$. *Dàn lục giác* có hình dạng $\tau = \frac12 + \frac{\sqrt3}{2}i$, là một đỉnh của $\mathcal{F}$. Phép xoay góc $60°$ của nó cho một phần tử cấp $6$. Đỉnh kia $-\frac12 + \frac{\sqrt3}{2}i$ là cùng dàn đó với một cơ sở khác. Tại mọi điểm khác của $\mathcal{F}$, chỉ $\pm I$ giữ cố định điểm đó (@exr:mahl-hexagonal).
:::

Dàn ngẫu nhiên của Mục 12.1 giờ có một nghĩa chính xác. Độ đo xác suất bất biến trên $X_2$ là $6/\pi$ nhân với độ đo $\lambda$. Hình dạng của nó có mật độ $\frac{3}{\pi} \, dx \, dy/y^2$ trên $\mathcal{F}$, còn hướng của nó có phân phối đều và độc lập với hình dạng.

::: check chk:mahl-modular
1. Trong @eq:mahl-moebius, hãy tìm các ma trận cho $\tau \mapsto \tau + 1$ và $\tau \mapsto -1/\tau$.
2. Các dàn có hình dạng với $\operatorname{Im}\tau > 2$ chiếm tỉ lệ bao nhiêu trong mọi dàn?
3. Chứng minh của phần 2 cần $|\tau| > 1$ chứ không chỉ $|\tau| \ge 1$ ở chỗ nào?
:::
