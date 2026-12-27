---
title: "Các miền giả lồi"
source: content/N15-several-complex-variables/04-pseudoconvexity/05-plsh-pseudoconvex.md
source_hash: "f68811aa"
translator: agent
reviewed_by: ""
---

Mục này lặp lại các ý tưởng của Chương 3, với các hàm đa điều hòa dưới thay cho các hàm $\log \lvert f \rvert$ có $f$ chỉnh hình.

Với một tập mở $\Omega \ne \mathbb{C}^n$, gọi
$$ d_\Omega(z) = \min \{ \lvert z - p \rvert : p \in \mathbb{C}^n \setminus \Omega \} , \qquad z \in \Omega , $$ {#eq:plsh-distance}
là khoảng cách Euclid đến phần bù. Ta có $\lvert d_\Omega(z) - d_\Omega(z') \rvert \le \lvert z - z' \rvert$, nên $-\log d_\Omega$ liên tục. Hàm này dần tới $\infty$ tại mỗi điểm biên. Một hàm liên tục $p \colon \Omega \to \mathbb{R}$ là một *hàm vét cạn* nếu tập $\{ z \in \Omega : p(z) \le c \}$ compact với mỗi $c \in \mathbb{R}$.

::: definition def:plsh-pseudoconvex (Miền giả lồi) {lean="none: thư viện không có định nghĩa này"}
Một tập mở $\Omega \subseteq \mathbb{C}^n$ là một **miền giả lồi** nếu trên $\Omega$ có một hàm vét cạn đa điều hòa dưới liên tục. Như trong @def:dhol-domain, $\Omega$ không nhất thiết liên thông.
:::

Tập $\mathbb{C}^n$ giả lồi với $p(z) = \lvert z \rvert^2$, và tập rỗng giả lồi với hàm rỗng. Theo @eq:plsh-ball, hình cầu $B_n$ giả lồi với $p(z) = -\log(1 - \lvert z \rvert^2)$.

::: definition def:plsh-hull (Bao đa điều hòa dưới) {lean="none: thư viện không có định nghĩa này"}
Cho $K$ là một tập con compact của một tập mở $\Omega \subseteq \mathbb{C}^n$. Khi đó **bao đa điều hòa dưới** của $K$ trong $\Omega$ là
$$ \hat K_\Omega^{\mathrm{psh}} = \Bigl\{ z \in \Omega : v(z) \le \max_K v \text{ với mọi } v \in \operatorname{PSH}(\Omega) \Bigr\} , $$ {#eq:plsh-hull}
và $\hat K_\Omega^{\mathrm{psh}} = \emptyset$ với $K = \emptyset$.
:::

Giá trị lớn nhất tồn tại, vì $v$ nửa liên tục trên và $K$ compact. Trong số các hàm $v$ có các hàm $\log \lvert f \rvert$ với $f \in \mathcal{O}(\Omega)$, và các hàm này cho ta các điều kiện của @def:dhol-hull. Vậy
$$ K \subseteq \hat K_\Omega^{\mathrm{psh}} \subseteq \hat K_\Omega . $$ {#eq:plsh-two-hulls}

Một *đĩa chỉnh hình* là một ánh xạ liên tục $\varphi \colon \overline\Delta \to \mathbb{C}^n$, chỉnh hình trong $\Delta$. Một *họ liên tục các đĩa* là một ánh xạ liên tục $(t, \zeta) \mapsto \varphi_t(\zeta)$ từ $[0, 1] \times \overline\Delta$ vào $\mathbb{C}^n$ sao cho mỗi $\varphi_t$ là một đĩa chỉnh hình.

::: theorem thm:plsh-pseudoconvex (Bốn dạng của tính giả lồi) {lean="none: thư viện không có định lý này"}
Đối với một tập mở $\Omega \subsetneq \mathbb{C}^n$, các phát biểu sau tương đương.

1. Hàm $-\log d_\Omega$ đa điều hòa dưới trên $\Omega$.
2. Tập $\Omega$ giả lồi.
3. Với mỗi tập compact $K \subset \Omega$, bao $\hat K_\Omega^{\mathrm{psh}}$ là tập con của một tập con compact của $\Omega$.
4. Cho $(\varphi_t)$ là một họ liên tục các đĩa có $\varphi_0(\overline\Delta) \subset \Omega$ và $\varphi_t(\partial\Delta) \subset \Omega$ với mọi $t \in [0, 1]$. Khi đó $\varphi_t(\overline\Delta) \subset \Omega$ với mọi $t \in [0, 1]$.

Với $\Omega = \mathbb{C}^n$, các phát biểu (2), (3) và (4) đều đúng.
:::

Phát biểu (4) là **nguyên lý liên tục cho các đĩa**. Nói bằng lời: một đĩa di động mà biên luôn ở trong $\Omega$ thì không thể ra khỏi $\Omega$. Chứng minh đi theo một vòng khép kín. Ở bước từ (4) đến (1), ta đặt một đĩa quanh một điểm $a$, và tại mỗi điểm của đĩa ta cộng thêm một vectơ ngắn hơn khoảng cách đến phần bù. Khi đó tâm của đĩa cho ta biết $d_\Omega(a)$ lớn đến mức nào.

::: proof
**Từ (1) suy ra (2).** Đặt $p(z) = \lvert z \rvert^2 - \log d_\Omega(z)$. Hàm này liên tục và đa điều hòa dưới. Cố định một điểm $q \notin \Omega$. Khi đó $d_\Omega(z) \le \lvert z \rvert + \lvert q \rvert$, nên
$$ p(z) \ge \lvert z \rvert^2 - \log(\lvert z \rvert + \lvert q \rvert) . $$ {#eq:plsh-exhaustion-bound}
Cho $c \in \mathbb{R}$. Theo cận này, tập $\{ p \le c \}$ bị chặn. Trên tập đó $-\log d_\Omega \le c$, nên $d_\Omega \ge e^{-c}$. Một điểm giới hạn của tập này có khoảng cách đến phần bù của $\Omega$ không nhỏ hơn $e^{-c}$, nên thuộc $\Omega$. Vì $p$ liên tục nên tập này đóng trong $\mathbb{C}^n$, và do đó compact.

**Từ (2) suy ra (3).** Cho $p$ là một hàm vét cạn như trong @def:plsh-pseudoconvex. Với $K \ne \emptyset$, đặt $c = \max_K p$. Định nghĩa của bao với $v = p$ cho ta $\hat K_\Omega^{\mathrm{psh}} \subseteq \{ p \le c \}$.

**Từ (3) suy ra (4).** Tập $K = \{ \varphi_t(\zeta) : t \in [0, 1], \lvert \zeta \rvert = 1 \}$ là một tập con compact của $\Omega$. Cho $L \subset \Omega$ là một tập compact chứa bao của $K$, và gọi $T$ là tập mọi $t$ có $\varphi_t(\overline\Delta) \subset \Omega$. Ta có $0 \in T$.

*Tập $T$ mở.* Tập mọi $(t, \zeta)$ có $\varphi_t(\zeta) \in \Omega$ mở trong $[0, 1] \times \overline\Delta$. Nếu tập này chứa $\{ t \} \times \overline\Delta$ thì cũng chứa $\{ t' \} \times \overline\Delta$ với mọi $t'$ gần $t$, vì $\overline\Delta$ compact.

*Tập $T$ đóng.* Cho $t \in T$ và $v \in \operatorname{PSH}(\Omega)$. Trên $\overline\Delta$, hàm $v \circ \varphi_t$ nửa liên tục trên, và trong $\Delta$ hàm này điều hòa dưới. Trên $\partial\Delta$, hàm này không vượt quá $\max_K v$. Theo nguyên lý cực đại, $v(\varphi_t(\zeta)) \le \max_K v$ với mọi $\zeta \in \overline\Delta$. Bất đẳng thức này đúng với mọi $v$, nên $\varphi_t(\overline\Delta) \subseteq \hat K_\Omega^{\mathrm{psh}} \subseteq L$. Nếu bây giờ $t_k \in T$ và $t_k \to t$ thì $\varphi_t(\zeta) = \lim \varphi_{t_k}(\zeta) \in L$ với mỗi $\zeta$, và do đó $t \in T$.

Đoạn $[0, 1]$ liên thông, nên $T = [0, 1]$.

**Từ (4) suy ra (1).** Cho $a \in \Omega$ và $w \in \mathbb{C}^n$ sao cho $a + \zeta w \in \Omega$ với $\lvert \zeta \rvert \le 1$. Ta chứng minh @eq:plsh-psh-mean cho $v = -\log d_\Omega$. Cho $\varepsilon > 0$. Theo @cor:sw-trigonometric có một đa thức lượng giác thực $g$ với
$$ -\log d_\Omega(a + e^{i\theta} w) < g(\theta) < -\log d_\Omega(a + e^{i\theta} w) + \varepsilon \qquad \text{với mọi } \theta . $$ {#eq:plsh-trig}
Viết $g(\theta) = c_0 + \sum_{k=1}^m (\alpha_k \cos k\theta + \beta_k \sin k\theta)$. Khi đó $g(\theta) = \operatorname{Re} f(e^{i\theta})$ với đa thức $f(\zeta) = c_0 + \sum_{k=1}^m (\alpha_k - i \beta_k) \zeta^k$. Cho $b \in \mathbb{C}^n$ có $\lvert b \rvert \le 1$, và đặt
$$ \varphi_t(\zeta) = a + \zeta w + t \, e^{-f(\zeta)} \, b , \qquad 0 \le t \le 1 , \ \lvert \zeta \rvert \le 1 . $$ {#eq:plsh-moving}
Đây là một họ liên tục các đĩa, và $\varphi_0(\overline\Delta) \subset \Omega$. Với $\zeta = e^{i\theta}$, vectơ cộng thêm có độ dài không vượt quá $e^{-g(\theta)} < d_\Omega(a + \zeta w)$. Vậy $\varphi_t(\partial\Delta) \subset \Omega$ với mọi $t$. Theo (4), điểm $\varphi_1(0) = a + e^{-c_0} b$ thuộc $\Omega$. Vì $b$ là một vectơ tùy ý có $\lvert b \rvert \le 1$ nên ta có $d_\Omega(a) \ge e^{-c_0}$. Do đó
$$ -\log d_\Omega(a) \le c_0 = \frac{1}{2\pi} \int_0^{2\pi} g(\theta) \, d\theta \le \frac{1}{2\pi} \int_0^{2\pi} -\log d_\Omega(a + e^{i\theta} w) \, d\theta + \varepsilon . $$
Bây giờ cho $\varepsilon \to 0$.

**Trường hợp $\Omega = \mathbb{C}^n$.** Phát biểu (2) đúng với $\lvert z \rvert^2$, chứng minh của (3) từ (2) không dùng $\Omega \ne \mathbb{C}^n$, và (4) là hiển nhiên.
:::

::: example ex:plsh-discs (Một đĩa ra khỏi một hình Hartogs)
Cho $H$ là hình Hartogs @eq:dhol-figure: các điểm của $\Delta^2$ có $\lvert z \rvert < a$ hoặc $\lvert w \rvert > b$. Lấy $z_0$ với $a \le \lvert z_0 \rvert < 1$ và $c$ với $b < c < 1$, và các đĩa $\varphi_t(\zeta) = (t z_0, c \zeta)$ với $0 \le t \le 1$. Đĩa $\varphi_0$ là tập con của $H$, và mọi đường tròn biên là tập con của $H$ vì $c > b$. Nhưng $\varphi_1(0) = (z_0, 0)$ không thuộc $H$. Vậy (4) sai, và $H$ không giả lồi. Các đĩa $(x, \frac12 \zeta)$ của Mục 4.1 cho ta cùng kết luận đối với vỏ cầu $S$. Cả hai họ đĩa có trong @fig:plsh-discs.
:::

::: figure fig:plsh-discs {fig=n15-plsh-discs width=0.95 panels=2}
Các họ đĩa trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$. Một đĩa có $z$ cố định là một đoạn thẳng đứng, và đường tròn biên của đĩa là đầu mút phía trên. Bên trái: một hình Hartogs với $a = 0.4$ và $b = 0.6$. Các đoạn thẳng di chuyển sang phải và ra khỏi miền. Bên phải: một phần của vỏ cầu $S$. Các đoạn thẳng di chuyển sang trái, và đoạn cuối cùng chạm mặt cầu trong tại $(\frac12, 0)$.
:::

## Một tính chất địa phương

Phát biểu (1) nói về khoảng cách đến toàn bộ phần bù. Ở gần một điểm biên, chỉ phần gần đó của phần bù là có vai trò.

::: corollary cor:plsh-local (Tính giả lồi là một tính chất của biên) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega \subsetneq \mathbb{C}^n$ là tập mở.

1. Nếu có một tập mở $W \supseteq \partial\Omega$ sao cho $-\log d_\Omega$ đa điều hòa dưới trên $\Omega \cap W$ thì $\Omega$ giả lồi.
2. Nếu mỗi $p \in \partial\Omega$ có một lân cận mở $U$ sao cho $\Omega \cap U$ giả lồi thì $\Omega$ giả lồi.
:::

::: proof
*Phần 1.* Tập $A = \Omega \setminus W = \overline\Omega \setminus W$ đóng trong $\mathbb{C}^n$. Với $k = 0, 1, 2, \ldots$, hàm $-\log d_\Omega$ có giá trị lớn nhất trên tập compact gồm mọi $z \in A$ có $\lvert z \rvert^2 \le k + 1$. Vậy có các số $1 \le M_0 \le M_1 \le \cdots$ sao cho
$$ -\log d_\Omega(z) < M_k \qquad \text{với } z \in A , \ \lvert z \rvert^2 \le k + 1 . $$
Hàm
$$ \chi(s) = M_0 + \sum_{j=0}^\infty M_{j+2} \max(0, s - j) , \qquad s \in \mathbb{R} , $$ {#eq:plsh-convex-bound}
chỉ có hữu hạn số hạng khác 0 trên một khoảng bị chặn. Vậy hàm này liên tục, lồi và tăng. Với $k \le s \le k + 1$, ta có $\chi(s) \ge M_k$: với $k = 0$ là nhờ số hạng đầu tiên, và với $k \ge 1$ là nhờ số hạng ứng với $j = k - 1$, số hạng này không nhỏ hơn $M_{k+1}$. Do đó $\chi(\lvert z \rvert^2) > -\log d_\Omega(z)$ với mọi $z \in A$.

Đặt $p_0(z) = \max \bigl( -\log d_\Omega(z), \chi(\lvert z \rvert^2) \bigr)$. Trên $\Omega \cap W$, hàm này đa điều hòa dưới vì là giá trị lớn nhất của hai hàm như vậy. Ở gần mỗi điểm của $A$, hàm này bằng $\chi(\lvert z \rvert^2)$, vì cả hai hàm đều liên tục. Vậy $p_0 \in \operatorname{PSH}(\Omega)$. Đặt $p(z) = \lvert z \rvert^2 + p_0(z)$. Khi đó $p(z) \ge \lvert z \rvert^2 - \log d_\Omega(z)$, và các tập $\{ p \le c \}$ compact như trong chứng minh từ (1) suy ra (2).

*Phần 2.* Cho $p \in \partial\Omega$, cho $U$ như trong khẳng định, và cho $r > 0$ có $B(p, 2r) \subseteq U$. Với $z \in \Omega \cap B(p, r)$, ta có $d_\Omega(z) \le \lvert z - p \rvert < r$, và mỗi điểm ở ngoài $U$ cách $z$ ít nhất là $r$. Vậy
$$ d_{\Omega \cap U}(z) = d_\Omega(z) \qquad \text{với } z \in \Omega \cap B(p, r) . $$ {#eq:plsh-same-distance}
Theo @thm:plsh-pseudoconvex, $-\log d_{\Omega \cap U}$ đa điều hòa dưới. Vậy $-\log d_\Omega$ đa điều hòa dưới trên $\Omega \cap B(p, r)$. Gọi $W$ là hợp của các hình cầu này với mọi $p \in \partial\Omega$, và dùng phần 1.
:::

Với các miền chỉnh hình, ta chưa thấy một hệ quả nào như vậy: định nghĩa dùng các hàm trên toàn bộ $\Omega$, và ta không thể dán các hàm chỉnh hình bằng cách lấy giá trị lớn nhất.

::: proposition prop:plsh-operations (Các phép toán với miền giả lồi) {lean="none: thư viện không có mệnh đề này"}
1. *Thành phần.* Một tập mở trong $\mathbb{C}^n$ giả lồi khi và chỉ khi mỗi thành phần của tập đó giả lồi.
2. *Giao.* Nếu các tập $\Omega_\alpha \subseteq \mathbb{C}^n$ giả lồi với mọi $\alpha$ trong một tập chỉ số khác rỗng thì phần trong của $\bigcap_\alpha \Omega_\alpha$ giả lồi.
3. *Hợp tăng.* Nếu các tập $\Omega_1 \subseteq \Omega_2 \subseteq \cdots$ giả lồi thì $\bigcup_k \Omega_k$ giả lồi.
4. *Nghịch ảnh.* Cho $\Omega \subseteq \mathbb{C}^n$ và $D \subseteq \mathbb{C}^m$ là các miền giả lồi và $F \colon \Omega \to \mathbb{C}^m$ là ánh xạ chỉnh hình. Khi đó $F^{-1}(D)$ giả lồi. Một tập mở song chỉnh hình với một miền giả lồi thì giả lồi.
5. *Tập mức dưới.* Cho $\Omega \subseteq \mathbb{C}^n$ là miền giả lồi, $v \in \operatorname{PSH}(\Omega)$ và $c \in \mathbb{R}$. Khi đó $\{ z \in \Omega : v(z) < c \}$ giả lồi.
:::

::: proof
Trong các phần 1 đến 3, gọi $\Omega$ là tập trong khẳng định (tập mở, phần trong hoặc hợp). Ta có thể giả sử $\Omega \ne \mathbb{C}^n$ và chỉ ra rằng $-\log d_\Omega$ đa điều hòa dưới.

*Phần 1.* Một hình cầu trong $\Omega$ liên thông, nên là tập con của một thành phần. Do đó $d_\Omega = d_C$ trên mỗi thành phần $C$ của $\Omega$.

*Phần 2.* Ta bỏ đi các tập $\Omega_\alpha = \mathbb{C}^n$. Một hình cầu là tập con của $\Omega$ khi và chỉ khi hình cầu đó là tập con của mọi $\Omega_\alpha$. Vậy $d_\Omega = \inf_\alpha d_{\Omega_\alpha}$ trên $\Omega$, và $-\log d_\Omega = \sup_\alpha (-\log d_{\Omega_\alpha})$. Vế trái liên tục, nên ta áp dụng được phần 2 của @prop:plsh-calculus.

*Phần 3.* Cho $z \in \Omega_m$ và $0 < \rho < d_\Omega(z)$. Hình cầu đóng bán kính $\rho$ quanh $z$ compact, nên là tập con của $\Omega_k$ với mọi $k$ đủ lớn. Do đó các hàm $-\log d_{\Omega_k}$ với $k \ge m$ giảm dần về $-\log d_\Omega$ trên $\Omega_m$.

*Phần 4.* Cho $p$ và $q$ là các hàm vét cạn đa điều hòa dưới liên tục của $\Omega$ và $D$. Hai hàm này bị chặn dưới, nên có một số $M$ sao cho $p \ge -M$ và $q \ge -M$. Hàm $p + q \circ F$ liên tục và đa điều hòa dưới trên $F^{-1}(D)$. Tập mức dưới của hàm này ứng với $c$ là tập con của tập compact gồm mọi $z$ có $p(z) \le c + M$ và $q(F(z)) \le c + M$, và đóng trong tập compact đó. Nếu $G \colon \Omega' \to \Omega$ song chỉnh hình thì $p \circ G$ là một hàm vét cạn của $\Omega'$.

*Phần 5.* Thay $v$ bằng $v - c$, sao cho $c = 0$. Theo phần 1, ta có thể giả sử $\Omega$ liên thông. Với $v = -\infty$, tập đang xét là $\Omega$. Trong trường hợp còn lại, cho $p$ là một hàm vét cạn đa điều hòa dưới liên tục của $\Omega$. Chọn $\varepsilon_1 > \varepsilon_2 > \cdots \to 0$ sao cho $\{ p \le j \} \subset \Omega_{\varepsilon_j}$, và gọi $v_{\varepsilon_j}$ là các hàm đã làm trơn ở @eq:plsh-psh-mollified. Gọi $\Omega_j$ là tập mọi $z \in \Omega$ có $p(z) < j$ và $v_{\varepsilon_j}(z) < 0$. Các tập này tăng dần đến $\{ v < 0 \}$, vì các giá trị $v_{\varepsilon_j}(z)$ giảm dần về $v(z)$. Trên $\Omega_j$, hàm
$$ p_j = \frac{1}{j - p} + \frac{1}{-v_{\varepsilon_j}} $$
đa điều hòa dưới theo phần 3 của @prop:plsh-calculus. Cả hai số hạng đều dương. Vậy từ $p_j \le c$ với $c > 0$ suy ra $p \le j - \frac1c$ và $v_{\varepsilon_j} \le -\frac1c$, và tập $\{ p_j \le c \}$ compact. Bây giờ dùng phần 3.
:::

Với $n = 1$, mỗi tập mở $\Omega \ne \mathbb{C}$ đều giả lồi, vì $-\log d_\Omega(z)$ là supremum của các hàm điều hòa $-\log \lvert z - p \rvert$ với $p \notin \Omega$.

## Các miền chỉnh hình

::: theorem thm:plsh-holomorphy (Các miền chỉnh hình là giả lồi) {lean="none: thư viện không có định lý này"}
Mỗi miền chỉnh hình trong $\mathbb{C}^n$ đều giả lồi.
:::

::: proof
Cho $\Omega \ne \mathbb{C}^n$ là một miền chỉnh hình và $K \subset \Omega$ là tập compact. Theo @thm:dhol-cartan-thullen, bao $\hat K_\Omega$ compact. Theo @eq:plsh-two-hulls, bao này chứa $\hat K_\Omega^{\mathrm{psh}}$. Vậy phát biểu (3) của @thm:plsh-pseudoconvex đúng.
:::

Vậy $-\log d_\Omega$ đa điều hòa dưới với mỗi miền chỉnh hình $\Omega \ne \mathbb{C}^n$. Câu hỏi về chiều ngược lại là *bài toán Levi*: mỗi miền giả lồi có là miền chỉnh hình không? Trên $\mathbb{R}^n$, câu hỏi tương tự là dễ, vì các hàm kiểm tra tính lồi là các hàm tuyến tính và ta có thể viết chúng ra. Ở đây ta có một hàm đa điều hòa dưới, và ta cần các hàm chỉnh hình. Chương 6 dựng các hàm này bằng phương trình $\bar\partial u = f$.

::: check chk:plsh-pseudoconvex
1. Vì sao @thm:plsh-pseudoconvex loại trừ $\mathbb{C}^n$ trong phát biểu (1)?
2. Trong phát biểu (4), hãy bỏ điều kiện $\varphi_0(\overline\Delta) \subset \Omega$. Nêu một tập mở trong $\mathbb{C}$ và một đĩa chỉ ra rằng phát biểu mới sai với các miền giả lồi.
3. Cho $f_1, \ldots, f_m \in \mathcal{O}(\mathbb{C}^n)$. Vì sao tập mọi $z$ có $\lvert f_1(z) \rvert^2 + \cdots + \lvert f_m(z) \rvert^2 < 1$ là giả lồi?
:::
