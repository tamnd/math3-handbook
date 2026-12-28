---
title: "Xấp xỉ"
source: content/N15-several-complex-variables/06-levi-problem/05-lvpb-runge.md
source_hash: "59f86439"
translator: agent
reviewed_by: ""
---

Cho $f$ là một hàm chỉ chỉnh hình ở gần một tập compact $K$. Trên $K$, ta có thể xấp xỉ $f$ bằng các hàm chỉnh hình trên toàn bộ $\Omega$ không? Trong trường hợp một biến, ta biết điều gì có thể cản trở.

::: example ex:lvpb-circle (Một cực điểm trong một lỗ)
Cho $K$ là đường tròn đơn vị và $f(z) = \frac1z$. Với mỗi đa thức $P$, tích phân của $P$ trên $K$ bằng 0, nên
$$ 2\pi = \Bigl\lvert \int_{\lvert z \rvert = 1} \Bigl( \frac1z - P(z) \Bigr) \, dz \Bigr\rvert \le 2\pi \, \max_K \Bigl\lvert \frac1z - P \Bigr\rvert . $$ {#eq:lvpb-circle}
Vậy khoảng cách từ $\frac1z$ đến các đa thức trên $K$ ít nhất là 1. Khoảng cách này đúng bằng 1, vì $P = 0$ cho giá trị đó.
:::

Tương tự, đường tròn $\lvert z \rvert = \frac32$ cho cận $\frac23$ đối với hình vành khăn $1 < \lvert z \rvert < 2$. Ở cuối @sec:hart-dolbeault, hình vành khăn này đã chỉ ra rằng phép xấp xỉ có thể thất bại.

Bao của đường tròn là đĩa đóng, và $f$ không chỉnh hình ở gần bao đó. Đây là trở ngại duy nhất, kể cả với $n > 1$.

::: theorem thm:lvpb-runge (Xấp xỉ) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là miền giả lồi và $K \subset \Omega$ là tập compact có $\hat K_\Omega = K$. Cho $f$ là hàm chỉnh hình trên một tập mở $U \supseteq K$, và cho $\varepsilon > 0$. Khi đó có $F \in \mathcal{O}(\Omega)$ với $\lvert F - f \rvert \le \varepsilon$ trên $K$.
:::

Chứng minh giống như chứng minh của @lem:lvpb-separate, nhưng trọng không có cực điểm. Ta phải đặt sai số ở nơi trọng lớn. Vì thế ta chọn hàm vét cạn trước và chọn hàm cắt sau.

::: proof
Với $K = \emptyset$ thì không có gì phải chứng minh. Ta có thể thay $U$ bằng $U \cap \Omega$. Theo @cor:lvpb-hulls, $\hat K_\Omega^{\mathrm{psh}} = K \subseteq U$. Vậy @thm:plsh-exhaustion cho ta một hàm trơn, đa điều hòa dưới $p$ trên $\Omega$ với $p < 0$ trên $K$ và $p > 0$ trên $\Omega \setminus U$, sao cho $L = \{ p \le 0 \}$ compact. Ta có $L \subset U$.

*Sai số.* Cho $\chi \in C^\infty_c(U)$ với $\chi = 1$ trên một lân cận của $L$, và thác triển $\chi f$ lên $\Omega$ bằng cách cho hàm này giá trị 0 ở ngoài $U$. Khi đó $g = \bar\partial(\chi f) = f \, \bar\partial\chi$ là một dạng trơn trên $\Omega$ với $\bar\partial g = 0$. Giá $S$ của dạng này compact và không cắt $L$. Vậy $p > 0$ trên $S$, và có $c > 0$ với $p \ge 2c$ trên $S$.

*Hàm hiệu chỉnh.* Với $t > 0$, đặt $\varphi_t = t \max(p - c, 0)$. Như trước, $\varphi_t \in \operatorname{PSH}(\Omega)$. Trên $S$ ta có $\varphi_t \ge tc$. Vậy với $A = \int_S \lvert g \rvert^2 \, d\lambda$, phần 3 của @thm:dbar-smooth cho ta $u \in C^\infty(\Omega)$ với $\bar\partial u = g$ và
$$ \int_\Omega \frac{\lvert u \rvert^2 e^{-\varphi_t}}{(1 + \lvert z \rvert^2)^2} \, d\lambda \le \frac A2 \, e^{-tc} . $$ {#eq:lvpb-runge-bound}
Khi đó $F = \chi f - u$ chỉnh hình trên $\Omega$.

*Ở gần $K$.* Gọi $V$ là tập các điểm trong của $\{ \chi = 1 \}$ có $p < c$. Đây là một lân cận mở của $K$, và ở đó $F - f = -u$ chỉnh hình. Trên $V$, trọng bằng 0. Như trong bước 4 của chứng minh @lem:lvpb-separate, @eq:hsev-l2-bound cho ta $\lvert u \rvert^2 \le C e^{-tc}$ trên $K$ với một hằng số $C$ không phụ thuộc vào $t$. Lấy $t$ đủ lớn.
:::

Mối nguy hiểm là một phần của $S$ mà trên đó $p$ nhỏ. Nếu $\chi$ chỉ bằng 1 ở gần $K$ thì có thể có một phần như vậy. Đó là lý do ta lấy $\chi$ bằng 1 ở gần tập lớn hơn $\{ p \le 0 \}$.

## Đa thức

Với $\Omega = \mathbb{C}^n$, bao $\hat K_\Omega$ là bao đa thức của @def:dhol-polynomial. Trên $K$, một hàm nguyên là giới hạn đều của các tổng riêng của chuỗi Taylor của nó. Vậy định lý nói rằng: *nếu $K$ là một tập lồi đa thức trong $\mathbb{C}^n$ thì mỗi hàm chỉnh hình ở gần $K$ là giới hạn đều của các đa thức trên $K$.* Đây là **định lý Oka-Weil**.

Chẳng hạn, cho $K_2 = \{ (\zeta, \bar\zeta) : \lvert \zeta \rvert = 1 \}$ là đường tròn thứ hai của @ex:dhol-circles. Tập này lồi đa thức. Hàm $\frac1z$ chỉnh hình ở gần $K_2$, và trên $K_2$ hàm này bằng đa thức $w$. Trên đường tròn thứ nhất, với $w = 0$, @ex:lvpb-circle chỉ ra rằng không thể xấp xỉ được.

Trong mặt phẳng, ta có thể nhận ra tính lồi đa thức từ phần bù của $K$.

::: corollary cor:lvpb-runge-plane (Các tập lồi đa thức trong mặt phẳng) {lean="none: dựa trên thm:lvpb-runge"}
Một tập compact $K \subset \mathbb{C}$ lồi đa thức khi và chỉ khi $\mathbb{C} \setminus K$ liên thông. Trong trường hợp này, mỗi hàm chỉnh hình trên một tập mở $U \supseteq K$ là giới hạn đều của các đa thức trên $K$.
:::

::: proof
Khẳng định thứ hai là định lý Oka-Weil. Với $K = \emptyset$, cả hai điều kiện đều đúng. Vậy cho $K \ne \emptyset$. Trong @sec:dhol-polynomial ta đã thấy rằng một tập lồi đa thức có phần bù liên thông. Bây giờ giả sử $\mathbb{C} \setminus K$ liên thông. Ta dời một cực điểm từ nơi rất xa đến từng điểm cho trước, như ở bên trái trong @fig:lvpb-runge.

*Tập $A$.* Gọi $A$ là tập mọi $a \in \mathbb{C} \setminus K$ sao cho $\frac{1}{z - a}$ là giới hạn đều của các đa thức trên $K$. Khi đó các lũy thừa của $\frac{1}{z - a}$ cũng là những giới hạn như vậy. Gọi $d_K(a)$ là khoảng cách từ $a$ đến $K$.

*Ở rất xa.* Với $\lvert a \rvert > \max_K \lvert z \rvert$, chuỗi $\frac{1}{z - a} = - \sum_{k \ge 0} z^k a^{-k-1}$ hội tụ đều trên $K$. Vậy $a \in A$.

*Từng bước.* Cho $a \in A$ và $\lvert b - a \rvert < d_K(a)$. Khi đó chuỗi
$$ \frac{1}{z - b} = \sum_{k=0}^\infty \frac{(b - a)^k}{(z - a)^{k+1}} $$ {#eq:lvpb-pole}
hội tụ đều trên $K$. Vậy $b \in A$, và $A$ là tập mở.

*Giới hạn.* Cho $b \in \mathbb{C} \setminus K$ là giới hạn của các điểm $a_j \in A$. Với $j$ lớn ta có $\lvert b - a_j \rvert < \frac12 d_K(b)$, do đó $d_K(a_j) > \frac12 d_K(b) > \lvert b - a_j \rvert$. Theo @eq:lvpb-pole, $b \in A$. Vậy $A$ đóng trong $\mathbb{C} \setminus K$.

Vì $\mathbb{C} \setminus K$ liên thông và $A \ne \emptyset$, ta có $A = \mathbb{C} \setminus K$.

*Bao.* Cho $a \in \mathbb{C} \setminus K$ và đặt $M = \max_K \lvert z - a \rvert > 0$. Có một đa thức $P$ với $\bigl\lvert \frac{1}{z - a} - P(z) \bigr\rvert \le \frac{1}{2M}$ trên $K$. Đa thức $q(z) = 1 - (z - a) P(z)$ có $q(a) = 1$, và trên $K$
$$ \lvert q(z) \rvert = \lvert z - a \rvert \, \Bigl\lvert \frac{1}{z - a} - P(z) \Bigr\rvert \le \frac12 . $$
Vậy $a \notin \hat K$. Do đó $\hat K = K$.
:::

::: figure fig:lvpb-runge {fig=n15-lvpb-runge width=0.95 panels=2}
Bên trái: một cung của đường tròn đơn vị. Phần bù liên thông, và một cực điểm có thể đi từ nơi rất xa đến điểm 0 qua từng bước. Trong mỗi bước, tâm mới thuộc một đĩa quanh tâm cũ, và đĩa đó không cắt cung. Bên phải: cả đường tròn. Không có dãy đĩa nào dẫn từ bên ngoài đến 0.
:::

::: example ex:lvpb-arc (Từ cung đến đường tròn)
Đặt $K_\alpha = \{ e^{i\theta} : \lvert \theta \rvert \le \alpha \}$ với $0 < \alpha < \pi$, như ở phần bên trái của @fig:lvpb-runge. Phần bù của tập này liên thông, nên $\frac1z$ là giới hạn đều của các đa thức trên $K_\alpha$. Tốc độ hội tụ là bao nhiêu? Gọi $E_m(\alpha)$ là giá trị nhỏ nhất của $\max_{K_\alpha} \lvert \frac1z - P \rvert$ đối với các đa thức $P$ có bậc không quá $m$. Chương trình tính số này qua nhiều bước bằng phương pháp bình phương tối thiểu có trọng số.

| $m$ | 0 | 5 | 10 | 20 |
|---|---|---|---|---|
| $E_m(\pi/2)$ | 1.000 | 0.213 | 0.0377 | 0.00118 |
| $E_m(3\pi/4)$ | 1.000 | 0.854 | 0.579 | 0.262 |

Với $\alpha = \pi/2$, sau mỗi bước sai số được nhân với khoảng $0.707$, còn với $\alpha = 3\pi/4$ thì với khoảng $0.924$. Các số này là $\sin(\alpha/2)$. Khi $\alpha \to \pi$, thừa số này dần tới 1, và trên cả đường tròn thì không có tiến triển nào. @exr:lvpb-arc yêu cầu thực hiện phép tính này.
:::

## Các cặp miền

::: definition def:lvpb-runge-pair (Cặp Runge) {lean="none: thư viện không có định nghĩa này"}
Cho $\Omega_1 \subseteq \Omega_2$ là các tập con mở của $\mathbb{C}^n$. Hai tập này lập thành một **cặp miền Runge** nếu với mỗi $f \in \mathcal{O}(\Omega_1)$, mỗi tập compact $K \subset \Omega_1$ và mỗi $\varepsilon > 0$, có $F \in \mathcal{O}(\Omega_2)$ với $\lvert F - f \rvert \le \varepsilon$ trên $K$.
:::

::: proposition prop:lvpb-runge-pair (Tiêu chuẩn dùng bao) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega_1 \subseteq \Omega_2$ là các tập con giả lồi của $\mathbb{C}^n$. Các phát biểu sau tương đương.

1. Cặp $(\Omega_1, \Omega_2)$ là một cặp Runge.
2. Với mỗi tập compact $K \subset \Omega_1$, tập $\hat K_{\Omega_2} \cap \Omega_1$ compact.
3. Với mỗi tập compact $K \subset \Omega_1$, ta có $\hat K_{\Omega_2} = \hat K_{\Omega_1}$.
:::

::: proof
Cho $K \ne \emptyset$. Hạn chế của mỗi hàm trong $\mathcal{O}(\Omega_2)$ trên $\Omega_1$ thuộc $\mathcal{O}(\Omega_1)$, nên $\hat K_{\Omega_1} \subseteq \hat K_{\Omega_2} \cap \Omega_1$. Theo @thm:lvpb-levi, mọi bao trong $\Omega_1$ và trong $\Omega_2$ đều compact.

*Từ (1) suy ra (2).* Cho $a \in \Omega_1 \setminus \hat K_{\Omega_1}$. Có $f \in \mathcal{O}(\Omega_1)$ với $\lvert f(a) \rvert > \max_K \lvert f \rvert$. Trên tập compact $K \cup \{ a \}$, ta xấp xỉ $f$ bằng một hàm $F \in \mathcal{O}(\Omega_2)$ đủ tốt để bất đẳng thức cũng đúng với $F$. Vậy $a \notin \hat K_{\Omega_2}$. Do đó $\hat K_{\Omega_2} \cap \Omega_1 = \hat K_{\Omega_1}$, và tập này compact.

*Từ (2) suy ra (3).* Tập $L = \hat K_{\Omega_2}$ là bao của chính nó trong $\Omega_2$. Tập này là hợp của tập compact $L_1 = L \cap \Omega_1$ và tập compact $L_2 = L \setminus \Omega_1$. Hai tập đó rời nhau, nên có một hàm bằng 0 ở gần $L_1$ và bằng 1 ở gần $L_2$, và hàm này chỉnh hình ở gần $L$. Theo @thm:lvpb-runge, có $F \in \mathcal{O}(\Omega_2)$ với $\lvert F \rvert \le \frac13$ trên $L_1$ và $\lvert F - 1 \rvert \le \frac13$ trên $L_2$. Vì $K \subseteq L_1$, một điểm của $L_2$ sẽ không thuộc bao của $K$. Vậy $L_2 = \emptyset$ và $L \subset \Omega_1$.

Bây giờ cho $a \in L$ và $f \in \mathcal{O}(\Omega_1)$. Hàm $f$ chỉnh hình ở gần $L$, nên theo @thm:lvpb-runge, hàm này là giới hạn đều trên $L$ của các hàm $F \in \mathcal{O}(\Omega_2)$. Từ $\lvert F(a) \rvert \le \max_K \lvert F \rvert$, qua giới hạn ta được $\lvert f(a) \rvert \le \max_K \lvert f \rvert$. Vậy $a \in \hat K_{\Omega_1}$.

*Từ (3) suy ra (1).* Cho $f \in \mathcal{O}(\Omega_1)$ và cho $K \subset \Omega_1$ là tập compact. Tập $L = \hat K_{\Omega_2} = \hat K_{\Omega_1}$ là một tập con compact của $\Omega_1$, và là bao của chính nó trong $\Omega_2$. Hàm $f$ chỉnh hình ở gần $L$. Dùng @thm:lvpb-runge.
:::

Trong mặt phẳng, đĩa $\Delta$ và $\mathbb{C}$ lập thành một cặp Runge, còn $\Delta \setminus \{ 0 \}$ và $\mathbb{C}$ thì không. Tổng quát hơn, cho $\Omega$ là miền giả lồi và $v$ là hàm liên tục, đa điều hòa dưới trên $\Omega$. Khi đó $\{ v < c \}$ và $\Omega$ lập thành một cặp Runge: với một tập con compact $K$ của tập nhỏ hơn, bao $\hat K_\Omega$ là tập con của $\{ v \le \max_K v \}$ theo @cor:lvpb-hulls, và do đó là một tập con compact của $\{ v < c \}$.

::: check chk:lvpb-runge
1. Cho $K = \{ z \in \mathbb{C} : \lvert z \rvert = 1 \}$ và $\Omega = \mathbb{C} \setminus \{ 0 \}$. Đẳng thức $\hat K_\Omega = K$ có đúng không? @thm:lvpb-runge nói gì về $f(z) = \frac{1}{z - 2}$?
2. Ở chỗ nào trong chứng minh của @thm:lvpb-runge ta dùng việc $f$ chỉnh hình trên toàn bộ $U$?
3. Cho $\Omega_1 = \Delta \times \Delta$ và $\Omega_2 = \mathbb{C}^2$. Hai tập này có lập thành một cặp Runge không? Tìm trực tiếp các hàm xấp xỉ.
:::
