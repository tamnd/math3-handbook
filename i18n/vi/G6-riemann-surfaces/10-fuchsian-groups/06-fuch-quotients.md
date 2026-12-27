---
title: "Không gian thương và đường cong modula"
source: content/G6-riemann-surfaces/10-fuchsian-groups/06-fuch-quotients.md
source_hash: "61b0fb18"
translator: agent
reviewed_by: ""
---

Bây giờ ta biến $H/\Gamma$ thành một mặt Riemann, kể cả tại các điểm eliptic. Với các nhóm con của nhóm modula, ta thêm các điểm nhọn và được một mặt compact. Khi đó ta có thể đếm giống của nó.

## Các bản đồ

Cho $\Gamma \subset \operatorname{PSL}(2, \mathbb{Z})$ là một nhóm con có chỉ số hữu hạn. Các phần tử parabolic của $\operatorname{PSL}(2, \mathbb{Z})$ cố định các điểm của $\mathbb{P}^1(\mathbb{Q}) = \mathbb{Q} \cup \{ \infty \}$, theo phương trình bậc hai trong chứng minh của @prop:fuch-trace-types. Mỗi điểm như vậy có dạng $\sigma \infty$ với $\sigma \in \operatorname{PSL}(2, \mathbb{Z})$, vì phân số tối giản $\frac{a}{c}$ là ảnh của $\infty$ qua một ma trận có cột thứ nhất là $(a, c)$. Một lũy thừa nào đó của $\sigma T \sigma^{-1}$ nằm trong $\Gamma$. Vậy $\mathbb{P}^1(\mathbb{Q})$ là tập các điểm nhọn của $\Gamma$. Số $h \geq 1$ nhỏ nhất với $\sigma T^h \sigma^{-1} \in \Gamma$ là *bề rộng* của điểm nhọn $\sigma \infty$. Đặt $X(\Gamma) = (H \cup \mathbb{P}^1(\mathbb{Q}))/\Gamma$. Với $U_A = \{ \operatorname{Im} z > A \}$, các tập $\sigma(U_A) \cup \{ \sigma \infty \}$, $A \geq 1$, là các lân cận cơ sở của $\sigma \infty$ trong $H \cup \mathbb{P}^1(\mathbb{Q})$, và $X(\Gamma)$ mang tôpô thương.

::: theorem thm:fuch-quotient (Không gian thương của nửa mặt phẳng) {lean="none: Mathlib không có cấu trúc phức trên một thương của nửa mặt phẳng trên tại các điểm eliptic và tại các điểm nhọn"}
1. Cho $\Gamma$ là một nhóm Fuchs. Khi đó $H/\Gamma$ là một mặt Riemann và $q \colon H \to H/\Gamma$ là chỉnh hình. Nếu $|\Gamma_p| = m$ và $w$ là một tọa độ đĩa với $w(p) = 0$ thì $w^m$ là một bản đồ tại $q(p)$, và $q$ có chỉ số phân nhánh $m$ tại $p$.
2. Giả sử $\Gamma$ có chỉ số hữu hạn trong $\operatorname{PSL}(2, \mathbb{Z})$. Khi đó $X(\Gamma)$ là một mặt Riemann compact chứa $H/\Gamma$. Tại một điểm nhọn $\sigma \infty$ có bề rộng $h$, hàm $e^{2 \pi i \sigma^{-1}(z)/h}$ là một bản đồ.
:::

::: proof
1. Ánh xạ $q$ là mở (@prop:spq-orbit-open), nên $H/\Gamma$ liên thông và có cơ sở đếm được. Nó Hausdorff, như ta đã thấy trong chứng minh của @thm:fuch-poincare-polygon với mọi nhóm Fuchs. Lấy $U$ quanh $p$ từ @thm:fuch-discrete. Hai điểm của $U$ nằm trên cùng một quỹ đạo đúng khi một phép quay $w \mapsto \zeta w$ với $\zeta^m = 1$ đưa điểm này tới điểm kia. Nói cách khác, điều đó xảy ra khi $w^m$ nhận cùng một giá trị tại hai điểm. Vậy $w^m$ là một phép đồng phôi từ $q(U)$ lên một đĩa. Ở xa các tâm, một phép đổi bản đồ về mặt địa phương là hợp của các ánh xạ chỉnh hình. Đó là một nhánh của căn bậc $m$, một phần tử của $\Gamma$, và một lũy thừa. Tại một tâm, nó liên tục, nên nó chỉnh hình theo @thm:laur-riemann-removable.

2. *Các điểm nhọn.* Cho $M \in \operatorname{PSL}(2, \mathbb{Z})$ có $c \neq 0$. Theo @eq:fuch-imaginary-part,
$$ \operatorname{Im}(Mz) \leq \frac{\operatorname{Im} z}{c^2 (\operatorname{Im} z)^2} \leq \frac{1}{\operatorname{Im} z} . $$ {#eq:fuch-horoball}
Vậy $M U_1 \cap U_1 = \varnothing$ trừ khi $M \infty = \infty$, và khi đó $M$ là một lũy thừa của $T$. Nếu $\sigma \infty$ và $\tau \infty$ không nằm trên cùng một quỹ đạo, ta áp dụng điều này cho $M = \tau^{-1} \gamma \sigma$. Nó cho thấy không có $\gamma \in \Gamma$ nào làm $\sigma U_1$ gặp $\tau U_1$. Nếu $K \subset H$ compact thì theo @eq:fuch-horoball, phần ảo bị chặn trên hợp của mọi $MK$. Vậy $\gamma K$ không gặp $\sigma U_A$ khi $A$ lớn. Do đó $X(\Gamma)$ Hausdorff. Hai điểm của $\sigma U_1$ nằm trên cùng một $\Gamma$-quỹ đạo đúng khi $\sigma T^{hk} \sigma^{-1}$ đưa điểm này tới điểm kia, với một $k \in \mathbb{Z}$ nào đó. Điều này có nghĩa là $e^{2 \pi i \sigma^{-1}(z)/h}$ bằng nhau. Vậy hàm này, với giá trị $0$ tại $\sigma \infty$, là một phép đồng phôi từ một lân cận lên một đĩa. Trên $H$, nó song chỉnh hình địa phương theo $z$, nên các phép đổi bản đồ là chỉnh hình.

*Tính compact.* Cho $\sigma_1, \dots, \sigma_\mu$ là đại diện của các lớp kề $\Gamma \sigma$. Theo @prop:fuch-modular-domain, các tập $\gamma \sigma_i F$ phủ $H$. Vậy $X(\Gamma)$ là hợp của ảnh của các tập compact $\sigma_i(F \cap \{ \operatorname{Im} z \leq 2 \})$ và của các tập $\sigma_i(\{ \operatorname{Im} z \geq 2 \} \cup \{ \infty \})$. Các tập sau là các đĩa đóng trong các bản đồ tại các điểm nhọn. Đây là hữu hạn tập compact.
:::

Vậy các nhóm Fuchs không có phần tử eliptic cho mọi mặt hyperbolic, như Mục 10.2 đã hứa.

::: definition def:fuch-modular-curve (Đường cong modula) {lean="none: định nghĩa dùng cấu trúc phức trên một thương của nửa mặt phẳng trên tại các điểm eliptic và tại các điểm nhọn, mà Mathlib không có"}
Cho $\Gamma \subset \operatorname{PSL}(2, \mathbb{Z})$ là một nhóm con chứa ảnh của $\Gamma(N)$ với một $N$ nào đó. Mặt Riemann compact $X(\Gamma)$ là **đường cong modula** của $\Gamma$. Với $\Gamma(1)$, $\Gamma_0(N)$ và $\Gamma(N)$, ta viết $X(1)$, $X_0(N)$ và $X(N)$.
:::

::: proposition prop:fuch-j-invariant (Đường cong $X(1)$) {lean="none: phát biểu dùng đường cong modula và mặt cầu Riemann như các đa tạp phức, mà Mathlib không có"}
Hàm $j$ của @def:ell-j-invariant cho một ánh xạ song chỉnh hình $X(1) \to \mathbb{P}^1$ với $j(i) = 1728$, $j(\rho) = 0$ và $j(\infty) = \infty$.
:::

::: proof
N5 chứng minh rằng $j$ chỉnh hình và bất biến, và tìm các giá trị tại $i$ và $\rho$. *Hàm $j$ đơn ánh trên $H/\operatorname{PSL}(2, \mathbb{Z})$.* Giả sử $j(\Lambda) = j(\Lambda')$. Bất biến $g_2$ triệt tiêu đúng khi $j = 0$, và $g_3$ triệt tiêu đúng khi $j = 1728$. Vậy theo @eq:ell-scaling, ta có thể co dãn $\Lambda'$ sao cho hai dàn có cùng $g_2$ và $g_3$. Nếu $g_2 \neq 0$, trước hết ta làm cho $g_2$ bằng nhau. Khi đó $g_3^2$ bằng nhau, vì $j$ bằng nhau, và thừa số $c = i$ đổi dấu $g_3$ mà không làm thay đổi $g_2$. Nếu $g_2 = 0$ thì nó bằng $0$ với cả hai dàn, và ta làm cho $g_3$ bằng nhau. Theo @prop:ell-wp-laurent, chuỗi là $\wp(z) = z^{-2} + \sum_{n \geq 1} a_n z^{2n}$, với $a_1 = \frac{g_2}{20}$ và $a_2 = \frac{g_3}{28}$. Hệ số của $z^{2n - 2}$ trong $\wp'' = 6 \wp^2 - \frac{1}{2} g_2$ (@eq:ell-wp-second) cho, với $n \geq 3$,
$$ \big( 2n (2n - 1) - 12 \big) a_n = 6 \sum_{k = 1}^{n - 2} a_k a_{n - 1 - k} . $$
Vậy $g_2$ và $g_3$ xác định mọi $a_n$. Hai hàm $\wp$ trùng nhau gần $0$, do đó trùng nhau khắp nơi, và chúng có cùng các cực điểm. Vậy $\Lambda = \Lambda'$ sau phép co dãn. Theo @prop:ell-similar-lattices, các điểm nằm trên cùng một quỹ đạo.

*Điểm nhọn.* Trong bản đồ tại $\infty$, hàm $j$ đơn ánh trên một đĩa thủng $D^*$. Ở đó nó bỏ qua các giá trị mà nó nhận trên một tập mở của $H/\operatorname{PSL}(2, \mathbb{Z})$ nằm xa $D^*$. Theo @thm:laur-casorati-weierstrass, điểm kỳ dị không phải là cốt yếu. Vậy $j$ là một ánh xạ chỉnh hình $X(1) \to \mathbb{P}^1$. Mỗi giá trị khác $j(\infty)$ được nhận nhiều nhất một lần, và một giá trị như vậy mà không là điểm rẽ nhánh có số nghịch ảnh bằng bậc. Vậy bậc là $1$ (@thm:brc-degree), và $j$ là song chỉnh hình. Nó hữu hạn trên $H$ và nhận giá trị $\infty$, nên $j(\infty) = \infty$.
:::

Điều này cũng chứng minh điều mà @thm:ell-uniformization phát biểu không chứng minh, rằng $j$ ánh xạ $H$ lên $\mathbb{C}$ và tách các quỹ đạo.

## Giống

::: theorem thm:fuch-genus-formula (Giống của một đường cong modula) {lean="none: chứng minh dùng công thức Riemann-Hurwitz và đường cong modula như một mặt, mà Mathlib không có"}
Giả sử $\Gamma$ có chỉ số hữu hạn $\mu$ trong $\operatorname{PSL}(2, \mathbb{Z})$. Cho $\nu_2$ và $\nu_3$ là số điểm của $H/\Gamma$ đến từ các điểm eliptic cấp $2$ và $3$, và $\nu_\infty$ là số điểm của $X(\Gamma)$ đến từ các điểm nhọn. Giống của $X(\Gamma)$ là
$$ g = 1 + \frac{\mu}{12} - \frac{\nu_2}{4} - \frac{\nu_3}{3} - \frac{\nu_\infty}{2} . $$ {#eq:fuch-genus}
:::

::: proof
Cho $\pi \colon X(\Gamma) \to X(1)$ là ánh xạ cảm sinh bởi ánh xạ đồng nhất của $H$. Nhờ các bản đồ, nó chỉnh hình. Nếu $z \in H$ có nhóm con ổn định tầm thường trong $\operatorname{PSL}(2, \mathbb{Z})$ thì quỹ đạo của nó gồm $\mu$ quỹ đạo của $\Gamma$. Vậy $\pi$ có bậc $\mu$. Tại ảnh của $z$, chỉ số phân nhánh là cấp của nhóm con ổn định của $z$ trong $\operatorname{PSL}(2, \mathbb{Z})$ chia cho $|\Gamma_z|$, và tại một điểm nhọn thì nó là bề rộng $h$.

Trên $j = 1728$, chỉ số bằng $1$ tại $\nu_2$ điểm và bằng $2$ tại mọi điểm khác. Vậy ở đó $\sum (e - 1) = \frac{1}{2} (\mu - \nu_2)$. Trên $j = 0$, chỉ số bằng $1$ tại $\nu_3$ điểm và bằng $3$ tại các điểm khác, và $\sum (e - 1) = \frac{2}{3} (\mu - \nu_3)$. Trên $\infty$, tổng là $\mu - \nu_\infty$. Giống của $X(1)$ là $0$, nên @thm:brc-riemann-hurwitz cho
$$ 2g - 2 = - 2 \mu + \frac{\mu - \nu_2}{2} + \frac{2 (\mu - \nu_3)}{3} + \mu - \nu_\infty = \frac{\mu}{6} - \frac{\nu_2}{2} - \frac{2 \nu_3}{3} - \nu_\infty . $$
:::

Với $\Gamma(7)$, ta có $\mu = 168$ và không có điểm eliptic. Nhóm này chuẩn tắc, và $T^h \in \Gamma(7)$ đúng khi $7 \mid h$. Vậy mỗi điểm nhọn có bề rộng $7$, và $\nu_\infty = \frac{168}{7} = 24$. Do đó $X(7)$ có giống $1 + 14 - 12 = 3$. Người ta biết rằng $X(7)$ là đường bậc bốn Klein $x^3 y + y^3 z + z^3 x = 0$ [@klein1879; @elkies1999]. Ở đây ta phát biểu điều này mà không chứng minh, và @exr:fuch-klein-modular dẫn tới một chứng minh.

Với $\Gamma_0(N)$, các số có thể được đếm trong một tập hữu hạn. Cho $\mathbb{P}^1(\mathbb{Z}/N)$ là tập các lớp $(c : d)$ của các cặp $c, d \in \mathbb{Z}/N$ với $\gcd(c, d, N) = 1$, trong đó $(uc : ud) = (c : d)$ với các phần tử khả nghịch $u$ của $\mathbb{Z}/N$.

::: proposition prop:fuch-x011 (Các đường cong $X_0(N)$) {lean="none: phát biểu dùng các đường cong modula X0(N) như các mặt compact, mà Mathlib không có"}
1. Ánh xạ gửi $M$ tới hàng thứ hai $(c : d)$ của nó cho một song ánh từ các lớp kề $\Gamma_0(N) M$ lên $\mathbb{P}^1(\mathbb{Z}/N)$. Số $\nu_2$ là số điểm với $(d : -c) = (c : d)$, và $\nu_3$ là số điểm với $(d : d - c) = (c : d)$. Số $\nu_\infty$ là số chu trình của $(c : d) \mapsto (c : c + d)$, và độ dài của chúng là các bề rộng.
2. Cho $N = p$ là số nguyên tố. Khi đó $\mu = p + 1$ và $\nu_\infty = 2$, với điểm nhọn $\infty$ có bề rộng $1$ và điểm nhọn $0$ có bề rộng $p$. Các số $\nu_2$ và $\nu_3$ là số nghiệm của $x^2 + 1 = 0$ và $x^2 - x + 1 = 0$ trong $\mathbb{F}_p$.
3. Đường cong $X_0(11)$ có $\mu = 12$, $\nu_2 = \nu_3 = 0$, $\nu_\infty = 2$ và giống $1$.
:::

::: proof
1. Phần tử ở góc dưới bên trái của $M' M^{-1}$ là $c'd - d'c$. Nó bằng $0$ modulo $N$ đúng khi $(c : d) = (c' : d')$. Thật vậy, giả sử nó bằng $0$ và $xc + yd = 1$, và đặt $u = xc' + yd'$. Khi đó $uc = c'$ và $ud = d'$ modulo $N$, và $u$ khả nghịch, vì $\gcd(c', d') = 1$. Chiều ngược lại là rõ ràng. Mỗi lớp đều xuất hiện. Với $c \in \{ 1, \dots, N \}$ và $d$ với $\gcd(c, d, N) = 1$, chọn $k$ sao cho không có ước nguyên tố nào của $c$ chia hết $d + kN$. Điều này làm được nhờ định lý phần dư Trung Hoa, vì các số nguyên tố chia hết cả $c$ và $N$ không chia hết $d$. Khi đó $c$ và $d + kN$ là hàng thứ hai của một ma trận.

Các điểm của $X(\Gamma)$ trên $j = 1728$ là các quỹ đạo của các điểm $Mi$. Chúng tương ứng với các quỹ đạo của nhóm con ổn định $\{ 1, S \}$ của $i$ trên các lớp kề $\Gamma M$, qua $\Gamma M \mapsto \Gamma M S$. Điểm $Mi$ là eliptic đối với $\Gamma$ đúng khi $M S M^{-1} \in \Gamma$, tức là $\Gamma M S = \Gamma M$. Phép nhân với $S$ đưa hàng $(c, d)$ tới $(d, - c)$. Tương tự, ta dùng $ST$, phần tử cố định $\rho$ và đưa $(c, d)$ tới $(d, d - c)$. Với điểm nhọn $M \infty$, ta dùng $T$, phần tử đưa $(c, d)$ tới $(c, c + d)$, và bề rộng là số $h$ nhỏ nhất với $\Gamma M T^h = \Gamma M$.

2. Có $p + 1$ điểm, là $(0 : 1)$ và các $(1 : x)$ với $x \in \mathbb{F}_p$. Ánh xạ ứng với $T$ cố định $(0 : 1)$, là điểm của $M = 1$, và đưa $x$ tới $x + 1$, tạo thành một chu trình có độ dài $p$ chứa điểm $(1 : 0)$ của $M = S$. Ánh xạ ứng với $S$ là $x \mapsto - \frac{1}{x}$ và ánh xạ ứng với $ST$ là $x \mapsto \frac{x - 1}{x}$. Chúng đưa $(0 : 1)$ tới $(1 : 0)$ và tới $(1 : 1)$.
3. Các số chính phương trong $\mathbb{F}_{11}$ là $0, 1, 3, 4, 5, 9$. Vậy $-1 = 10$ không là số chính phương, và biệt thức $-3 = 8$ của $x^2 - x + 1$ cũng vậy. Giống là $1 + 1 - 0 - 0 - 1 = 1$.
:::

@fig:fuch-x011 vẽ $12$ bản sao của $F$.

::: figure fig:fuch-x011 {fig=g6-fuch-x011 width=0.95}
Một miền cơ bản của $\Gamma_0(11)$ gồm $12$ ảnh của miền modula $F$: chính tập $F$ (tô đậm) và các tập $S T^k(F)$ với $-5 \leq k \leq 5$, chạm trục thực tại điểm nhọn $0$.
:::

Theo [@cremona1997], đường cong $X_0(11)$ có phương trình $y^2 + y = x^3 - x^2 - 10x - 20$. Ta không chứng minh điều này.

::: algorithm alg:fuch-genus (Giống của $X_0(N)$)
Đầu vào: một số nguyên $N \geq 1$.

Đầu ra: $\mu$, $\nu_2$, $\nu_3$, $\nu_\infty$ và giống $g$ của $X_0(N)$.
1. Liệt kê các điểm $(c : d)$ của $\mathbb{P}^1(\mathbb{Z}/N)$. Cho $\mu$ là số các điểm đó.
2. Cho $\nu_2$ và $\nu_3$ là số điểm với $(d : -c) = (c : d)$ và với $(d : d - c) = (c : d)$.
3. Cho $\nu_\infty$ là số chu trình của $(c : d) \mapsto (c : c + d)$.
4. Trả về các số này và $g$ từ @eq:fuch-genus.
:::

::: lean alg:fuch-genus
:::

Thuật toán cho giống $0$ với $N = 1$ tới $10$, $12$, $13$, $16$, $18$ và $25$, và giống $1$ với $N = 11$, $14$, $15$, $17$, $19$, $20$, $21$, $24$, $27$, $32$, $36$ và $49$. Với mọi $N \leq 100$ khác, giống ít nhất là $2$, chẳng hạn bằng $2$ với $N = 37$. Các số đếm có công thức tường minh [@diamond2005, Chapter 3], chẳng hạn $\mu = N \prod_{p \mid N} (1 + \frac{1}{p})$. Các phép kiểm thử so sánh chúng với chương trình với $N \leq 100$.

::: check chk:fuch-quotients
1. Tính bằng tay giống của $X_0(13)$.
2. Vì sao $\Gamma(1)$ chỉ có một điểm nhọn trong $X(1)$, và bề rộng của nó là bao nhiêu?
3. Giả sử $\Gamma \subset \operatorname{PSL}(2, \mathbb{Z})$ có chỉ số $\mu$ và không có phần tử eliptic. Chứng tỏ rằng $\mu$ chia hết cho $6$.
:::
