---
title: "Đặc trưng Brauer"
source: content/A8-representations-of-finite-groups/11-modular-representations/04-modr-brauer.md
source_hash: "62d322ae"
translator: agent
reviewed_by: ""
---

Vết của một $k[G]$-môđun là một bất biến kém trong đặc số $p$. Chẳng hạn, vết của $1$ trên $k^p$ bằng $0$. Brauer nâng các trị riêng lên $\mathbb{C}$ và cộng chúng ở đó.

## Nâng các căn của đơn vị

Cho $|G| = n = p^am$ với $p \nmid m$, và cho $\zeta = e^{2\pi i/n}$. Cho $P$ là đa thức monic có bậc nhỏ nhất trên $\mathbb{Q}$ với $P(\zeta) = 0$. Nó có hệ số nguyên theo @prop:bpq-rational. Cho $f$ là một nhân tử bất khả quy monic của $P$ modulo $p$, và cho $F = \mathbb{F}_p[x]/(f)$. Ta cố định lựa chọn này trong suốt phần còn lại của chương.

Mỗi phần tử của $\mathbb{Z}[\zeta]$ có dạng $h(\zeta)$ với một $h \in \mathbb{Z}[x]$ nào đó. Đặt $\theta(h(\zeta)) = \bar h(\bar x)$, trong đó $\bar h$ là $h$ modulo $p$ và $\bar x$ là lớp của $x$ trong $F$. Ánh xạ này được định nghĩa tốt. Nếu $h(\zeta) = 0$ thì $P$ chia hết $h$, và vì $P$ monic nên thương nằm trong $\mathbb{Z}[x]$. Vậy $f$ chia hết $\bar h$. Do đó $\theta: \mathbb{Z}[\zeta] \to F$ là một đồng cấu vành toàn ánh. Cho $\mathfrak{p}$ là hạt nhân của nó, và cho $R$ là tập các $a/b$ với $a, b \in \mathbb{Z}[\zeta]$ và $b \notin \mathfrak{p}$. Khi đó $\theta(a/b) = \theta(a)/\theta(b)$ mở rộng $\theta$ lên $R$.

Cho $\mu_m$ là nhóm các căn bậc $m$ phức của đơn vị. Khi đó $\theta$ đơn ánh trên $\mu_m$. Thật vậy, $\prod_{j=1}^{m-1}(1 - \zeta_m^j) = m$, giá trị tại $1$ của $(x^m - 1)/(x - 1)$, trong đó $\zeta_m = \zeta^{p^a}$. Vì $\theta(m) \ne 0$, không nhân tử $1 - \zeta_m^j$ nào thuộc $\mathfrak{p}$, nên $\theta(\zeta_m^i) \ne \theta(\zeta_m^{i+j})$ với $0 < j < m$. Vậy $F$ có $m$ nghiệm phân biệt của $x^m - 1$, là các ảnh $\theta(\mu_m)$. Cho $\iota$ là ánh xạ ngược của $\theta: \mu_m \to \theta(\mu_m)$.

Ở đây $p$ không nhất thiết chia hết $|G|$. Với $|G| = 7$, ta có $\Phi_7 \equiv (x^3 + x + 1)(x^3 + x^2 + 1)$ modulo $2$, phù hợp với @prop:irrt-cyclotomic-mod-q, vì $2$ có cấp $3$ modulo $7$. Với $f = x^3 + x + 1$, ta được $F = \mathbb{F}_8$, và $\iota$ gửi $\bar x^j$ tới $\zeta^j$ (@fig:modr-lift).

::: figure fig:modr-lift {fig=a8-modr-lift width=0.9}
Bảy nghiệm của $x^7 - 1$ trong $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$, viết dưới dạng các vectơ bit, được ghép với các căn bậc bảy của đơn vị trên đường tròn bởi $\bar x^j \mapsto \zeta^j$.
:::

## Đặc trưng Brauer

Cho $k$ là một trường chứa $F$. Cho $V$ là một $k[G]$-môđun và cho $g$ là $p$-chính quy. Cấp của $g$ chia hết $m$, nên $\rho(g)$ là một nghiệm của $x^m - 1$. Đa thức này có $m$ nghiệm phân biệt trong $F$. Vậy $\rho(g)$ chéo hóa được, với các trị riêng $\lambda_1, \dots, \lambda_d$ thuộc $\theta(\mu_m)$.

::: definition def:modr-brauer-character (Đặc trưng Brauer)
Với $V$, ta gọi hàm $\varphi_V(g) = \iota(\lambda_1) + \dots + \iota(\lambda_d)$ trên các phần tử $p$-chính quy của $G$ là **đặc trưng Brauer** của nó.
:::

::: lean def:modr-brauer-character
:::

Nó là một hàm lớp với $\varphi_V(1) = \dim V$. Một môđun con $U$ cho một cơ sở trong đó $\rho(g)$ có dạng tam giác khối, nên $\varphi_V = \varphi_U + \varphi_{V/U}$. Vậy $\varphi_V$ là tổng các đặc trưng Brauer của các nhân tử hợp thành. Một môđun trên một trường con của $F$, chẳng hạn $\mathbb{F}_p$, trước hết được mở rộng vô hướng lên $F$.

Với $G = C_7 = \langle g \rangle$ và $p = 2$, môđun $F$, với $g$ tác động như $\bar x$, cho $\varphi(g^j) = \zeta^j$. Cũng không gian $F$ đó, xét trên $\mathbb{F}_2$, là một $\mathbb{F}_2[G]$-môđun đơn có số chiều $3$. Trên $F$, $g$ có các trị riêng $\bar x$, $\bar x^2$ và $\bar x^4$, nên $\varphi(g) = \zeta + \zeta^2 + \zeta^4 = (-1 + i\sqrt 7)/2$. Môđun này được định nghĩa trên $\mathbb{F}_2$, nhưng đặc trưng Brauer của nó không thực.

## Rút gọn modulo p

Một biểu diễn $\rho: G \to \mathrm{GL}_d(\mathbb{C})$ có thể cho bởi các ma trận có phần tử thuộc $R$. Điều này dựa trên hai sự kiện mà ta không chứng minh [@serre1977, Parts II and III]. Thứ nhất, $\rho$ tương đương với một biểu diễn trên $\mathbb{Q}(\zeta)$. Thứ hai, khi đó không gian trên $\mathbb{Q}(\zeta)$ có một cơ sở mà $R$-môđun sinh bởi nó ổn định dưới $G$.

::: definition def:modr-reduction (Rút gọn modulo p)
Cho $\rho$ có các ma trận thuộc $\mathrm{GL}_d(R)$. Khi đó $\bar\rho = \theta \circ \rho: G \to \mathrm{GL}_d(F)$ là một **rút gọn modulo p của một biểu diễn** $\rho$. Môđun của nó là $F^d$, hoặc $k^d$ với $k \supseteq F$.
:::

::: lean def:modr-reduction
:::

::: proposition prop:modr-reduction-character (Đặc trưng Brauer của một rút gọn) {lean="none: Mathlib chưa có lý thuyết đặc trưng Brauer và biểu diễn modular của nhóm hữu hạn, và chứng minh được để lại cho một lượt sau"}
Với mỗi phần tử $p$-chính quy $g$, $\varphi_{\bar\rho}(g) = \chi_\rho(g)$.
:::

::: proof
Đa thức đặc trưng của $\rho(g)$ là $c(x) = \prod_i(x - \varepsilon_i)$ với $\varepsilon_i \in \mu_m$, và các hệ số của nó thuộc $R$. Áp dụng $\theta$ cho các hệ số đó. Vì $\theta$ là một đồng cấu vành, kết quả là đa thức đặc trưng của $\bar\rho(g)$, và nó bằng $\prod_i(x - \theta(\varepsilon_i))$. Vậy các trị riêng của $\bar\rho(g)$ là các $\theta(\varepsilon_i)$, và $\varphi_{\bar\rho}(g) = \sum_i\varepsilon_i = \chi_\rho(g)$.
:::

Một biểu diễn có nhiều $R$-dạng, và các rút gọn của chúng không nhất thiết đẳng cấu. Với $C_2$ và $p = 2$, môđun tầm thường cộng môđun dấu, và môđun hoán vị của $\mathbb{Z}^2$, là hai $R$-dạng của $1 + \operatorname{sgn}$. Các rút gọn của chúng là $k \oplus k$ và $J_2$. Các nhân tử hợp thành thì trùng nhau.

::: theorem thm:modr-brauer-nesbitt (Brauer và Nesbitt) {lean="none: Mathlib chưa có lý thuyết đặc trưng Brauer và biểu diễn modular của nhóm hữu hạn, và chứng minh được để lại cho một lượt sau"}
Cho $k \supseteq F$ là đóng đại số. Các đặc trưng Brauer của các $k[G]$-môđun đơn độc lập tuyến tính trên $\mathbb{C}$. Vậy hai $k[G]$-môđun có cùng các nhân tử hợp thành đúng khi chúng có cùng đặc trưng Brauer.
:::

Ta dùng định lý này mà không chứng minh. @exr:modr-brauer-nesbitt hướng dẫn một chứng minh. Cùng với @prop:modr-reduction-character, các nhân tử hợp thành của $\bar\rho$ chỉ phụ thuộc vào $\chi_\rho$.

Trên $\mathbb{R}$, một đặc trưng bất khả quy có thể cần đến các quaternion mới thực hiện được (Chương 10 của tập này giải thích chỉ số Schur). Trên một trường hữu hạn, điều này không thể xảy ra. Vành tự đồng cấu của một $\mathbb{F}_q[G]$-môđun đơn là một vành chia hữu hạn, nên nó là một trường theo @thm:csa-little-wedderburn. Vậy mọi nhân tử của $\mathbb{F}_q[G]/J$ trong @thm:artw-artin-wedderburn là một vành ma trận trên một trường hữu hạn.

::: check chk:modr-brauer
1. Cho mỗi phần tử của $C_7$ tác động như ánh xạ đồng nhất trên $V = \mathbb{F}_2^2$. Hãy tìm $\varphi_V(1)$ và vết của $1$ trên $V$.
2. Với $p = 3$ và $|G| = 8$, trường $F$ nào xuất hiện?
3. Nếu $p \nmid |G|$, đặc trưng Brauer được định nghĩa trên những phần tử nào của $G$, và @prop:modr-reduction-character cho gì ở đó?
:::
