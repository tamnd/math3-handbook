---
title: "Một hàm tách điểm khỏi tập compact"
source: content/N15-several-complex-variables/06-levi-problem/02-lvpb-separate.md
source_hash: "998b3e1b"
translator: agent
reviewed_by: ""
---

Ta muốn chỉ ra rằng một miền giả lồi là lồi chỉnh hình. Vậy với một điểm $a$ ở ngoài bao của $K$, ta cần một hàm trong $\mathcal{O}(\Omega)$ lớn tại $a$ và nhỏ trên $K$. Cái ta có là một hàm thực: theo @cor:plsh-hull, có một hàm trơn, đa điều hòa dưới $p$ với $p(a) > 0$ và $p < 0$ trên $K$. Ta đưa $p$ vào trọng.

Trong @fig:lvpb-separate ta thấy ý tưởng này trên một đường thẳng qua $a$. Hàm $\chi$ bằng 1 ở gần $a$, và sai số của hàm này nằm ở nơi $p$ lớn. Nếu trọng là một bội lớn của $p$ thì sai số nhỏ theo chuẩn có trọng. Hàm hiệu chỉnh $u$ cũng nhỏ theo chuẩn đó. Trên $K$, trọng không lớn, và ở đó $u$ nhỏ theo nghĩa thông thường. Cực điểm tại $a$ buộc $u(a) = 0$.

::: figure fig:lvpb-separate {fig=n15-lvpb-separate width=0.95 panels=2}
Trục thực trong trường hợp $\Omega = \mathbb{C}$, $K = \overline\Delta$, $a = 2$ và $p = \lvert z \rvert^2 - 1.2$. Bên trái: hàm $p$ với các mức $c = p(a)/2$ và $c/2$, và ở phía dưới là hàm cắt $\chi$. Đạo hàm của $\chi$ khác 0 chỉ trong các phần được tô, nơi có $p > c$. Bên phải: trọng $t \max(p - c/2, 0) + 2 \log \lvert z - a \rvert$ với $t = 1$ và $t = 3$. Trên $K$, hai trọng này bằng nhau.
:::

::: lemma lem:lvpb-separate (Tách) {lean="none: thư viện không có bổ đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là miền giả lồi, $K \subset \Omega$ là tập compact, $a \in \Omega \setminus \hat K_\Omega^{\mathrm{psh}}$ và $\varepsilon > 0$. Khi đó có một hàm $F \in \mathcal{O}(\Omega)$ với
$$ F(a) = 1 \qquad \text{và} \qquad \lvert F(z) \rvert \le \varepsilon \quad \text{với } z \in K . $$ {#eq:lvpb-separate}
:::

::: proof
Với $K = \emptyset$, lấy $F = 1$. Bây giờ cho $K \ne \emptyset$. Ta chọn $p$, $c$ và $\chi$ từ $K$ và $a$, sau đó chọn một trọng có tham số $t$, và cuối cùng ta lấy $t$ lớn.

**Bước 1: hàm cắt.** Gọi $p$ là hàm của @cor:plsh-hull: hàm này trơn và đa điều hòa dưới trên $\Omega$, với $p < 0$ trên $K$ và $p(a) > 0$. Đặt $c = p(a)/2$. Tập $\{ p > c \}$ mở và chứa $a$. Vậy có $\chi \in C^\infty_c(\Omega)$ có giá là tập con của $\{ p > c \}$ và $\chi = 1$ trên một lân cận của $a$. Đặt $f = \bar\partial \chi$. Dạng này trơn và $\bar\partial f = 0$. Giá $S$ của dạng này compact, là tập con của $\{ p > c \}$ và không chứa $a$.

**Bước 2: trọng.** Với $t > 0$, đặt
$$ \varphi_t(z) = t \max\bigl( p(z) - \tfrac c2, 0 \bigr) + 2n \log \lvert z - a \rvert . $$ {#eq:lvpb-weight}
Hàm $\log \lvert z - a \rvert$ đa điều hòa dưới theo @ex:plsh-standard. Giá trị lớn nhất của hai hàm đa điều hòa dưới và các tổng với hệ số dương của những hàm như vậy đều đa điều hòa dưới, theo phần 1 của @prop:plsh-calculus. Vậy $\varphi_t \in \operatorname{PSH}(\Omega)$. Trên $S$ ta có $\varphi_t \ge tc/2 + 2n \log \lvert z - a \rvert$, và do đó
$$ \int_\Omega \lvert f \rvert^2 e^{-\varphi_t} \, d\lambda \le A \, e^{-tc/2} , \qquad A = \int_S \lvert \bar\partial\chi \rvert^2 \lvert z - a \rvert^{-2n} \, d\lambda < \infty . $$ {#eq:lvpb-right}
Số $A$ hữu hạn, vì $\lvert z - a \rvert$ có giá trị nhỏ nhất dương trên $S$. Số này không phụ thuộc vào $t$.

**Bước 3: hiệu chỉnh.** Theo phần 3 của @thm:dbar-smooth, có $u \in C^\infty(\Omega)$ với $\bar\partial u = \bar\partial \chi$ và
$$ \int_\Omega \frac{\lvert u \rvert^2 e^{-\varphi_t}}{(1 + \lvert z \rvert^2)^2} \, d\lambda \le \frac A2 \, e^{-tc/2} . $$ {#eq:lvpb-left}
Đặt $F = \chi - u$. Khi đó $\bar\partial F = 0$, nên $F$ chỉnh hình theo phần 4 của @prop:hsev-dbar. Trên một lân cận bị chặn của $a$, các hàm $p$ và $(1 + \lvert z \rvert^2)^2$ bị chặn trên. Vậy theo @eq:lvpb-left, tích phân của $\lvert u \rvert^2 \lvert z - a \rvert^{-2n}$ trên lân cận này hữu hạn. Theo @lem:dbar-vanish ta có $u(a) = 0$, và $F(a) = \chi(a) = 1$.

**Bước 4: cận trên $K$.** Tập $V = \{ p < c/2 \}$ là một lân cận mở của $K$. Cho $\delta > 0$ đủ nhỏ, sao cho với mỗi $z \in K$, đa đĩa đóng có tâm $z$ và các bán kính $\delta$ là tập con của $V$. Hợp $K'$ của các đa đĩa này compact. Trên $V$, số hạng thứ nhất của $\varphi_t$ bằng 0 và $\chi = 0$. Vậy trên $V$ ta có $F = -u$, và thừa số của $\lvert u \rvert^2$ trong @eq:lvpb-left là
$$ \lvert z - a \rvert^{-2n} (1 + \lvert z \rvert^2)^{-2} . $$
Thừa số này có giá trị nhỏ nhất $m > 0$ trên $K'$, và $m$ không phụ thuộc vào $t$. Cận @eq:hsev-l2-bound cho $F$ trên đa đĩa quanh $z \in K$ dẫn tới
$$ \lvert F(z) \rvert^2 \le \frac{1}{(\pi \delta^2)^n} \int_{K'} \lvert u \rvert^2 \, d\lambda \le \frac{A}{2 m (\pi \delta^2)^n} \, e^{-tc/2} . $$ {#eq:lvpb-small}
Bây giờ chỉ còn $t$ là tự do. Với $t$ đủ lớn, vế phải không vượt quá $\varepsilon^2$.
:::

Hãy chú ý thứ tự của các phép chọn. Các số $A$, $m$ và $\delta$ có được từ $K$, $a$, $p$ và $\chi$. Chỉ sau đó ta mới chọn $t$. Hàm $u$ khác nhau với mỗi $t$, nhưng các hằng số thì vẫn như cũ. Hàm $F$ bằng $-u$ trên $K$ chứ không phải trên toàn bộ $\Omega$: trên giá của $\chi$, hàm này là $\chi - u$.

::: corollary cor:lvpb-hulls (Hai bao bằng nhau) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là miền giả lồi. Khi đó $\hat K_\Omega = \hat K_\Omega^{\mathrm{psh}}$ với mỗi tập compact $K \subset \Omega$.
:::

::: proof
Theo @eq:plsh-two-hulls, bao ứng với các hàm đa điều hòa dưới là bao nhỏ hơn. Cho $a \in \Omega$ ở ngoài bao này. Hàm $F$ của bổ đề ứng với $\varepsilon = \frac12$ thỏa mãn $\lvert F(a) \rvert = 1 > \frac12 \ge \lvert F \rvert$ trên $K$. Vậy $a \notin \hat K_\Omega$.
:::

Có nhiều hàm đa điều hòa dưới hơn hẳn so với các hàm $\log \lvert f \rvert$. Hệ quả nói rằng trên một miền giả lồi, các hàm bổ sung này không làm bao nhỏ đi.

## Bổ đề qua một phép tính bằng tay

::: example ex:lvpb-plane (Mặt phẳng, đĩa đơn vị và điểm 2)
Cho $\Omega = \mathbb{C}$, $K = \overline\Delta$ và $a = 2$. Các hàm $F_m(z) = (z/2)^m$ với $m \in \mathbb{N}$ thỏa mãn $F_m(2) = 1$ và $\lvert F_m \rvert \le 2^{-m}$ trên $K$. Với $\varepsilon = 0.01$ ta cần $m = 7$, vì $2^{-7} \approx 0.0078$ và $2^{-6} \approx 0.0156$.

Ta hãy tìm các hàm này trong chứng minh. Ta được phép dùng $\log \lvert z \rvert$ thay cho $p$, vì giá trị lớn nhất của hàm này và 0 là đa điều hòa dưới. Vậy đặt trọng là
$$ \varphi_s(z) = 2s \max(\log \lvert z \rvert, 0) + 2 \log \lvert z - 2 \rvert , \qquad s > 0 . $$
Cho $\chi$ bằng 1 với $\lvert z - 2 \rvert \le \frac14$ và bằng 0 với $\lvert z - 2 \rvert \ge \frac12$. Trên giá của $\bar\partial\chi$ ta có $\lvert z \rvert \ge \frac32$, nên vế phải của đánh giá không vượt quá $A \, (\frac23)^{2s}$. Trên đĩa $\lvert z \rvert \le 1 + \delta$, số hạng thứ nhất của trọng không vượt quá $2s \log(1 + \delta)$. Vậy bước 4 cho ta $\lvert F \rvert \le C_\delta \bigl( \frac23 (1 + \delta) \bigr)^s$ trên $K$ với mỗi $\delta > 0$ đủ nhỏ, trong đó $C_\delta$ là một hằng số mà ta không kiểm soát được.

Hàm hiệu chỉnh ứng với $F_m$ là $u = \chi - (z/2)^m$, và $u(2) = 0$. Với $\lvert z \rvert$ lớn, hàm dưới dấu tích phân ở vế trái của @eq:lvpb-left xấp xỉ bằng $4^{-m} \lvert z \rvert^{2m - 2s - 6}$. Tích phân của hàm này trên $\{ \lvert z \rvert > 3 \}$ hữu hạn khi và chỉ khi $2m - 2s - 6 < -2$, tức là khi $m < s + 2$. Trọng cho phép các đa thức có bậc đến mức này và không cho phép hàm nguyên nào khác. Với $s$ là số tự nhiên, ta có thể lấy $m = s + 1$, và khi đó $\lvert F \rvert \le 2^{-s-1}$ trên $K$. Cận này tốt hơn $(\frac23)^s$, vì lời giải bằng tay dùng vị trí của $a$ chứ không chỉ dùng vị trí của giá.
:::

Vậy một trọng lớn cho phép hàm tăng nhanh. Khi $t$ lớn hơn, hàm $F$ được phép tăng nhanh hơn ở nơi $p$ lớn, và sự tự do này làm cho $F$ nhỏ trên $K$.

::: check chk:lvpb-separate
1. Nếu trọng không có cực điểm tại $a$ thì chứng minh thất bại ở chỗ nào? Khẳng định nào về $F$ sẽ mất đi?
2. Trong bước 2, vì sao cực điểm này không gây hại gì ở vế phải của đánh giá?
3. Cho $K = \{ z \in \mathbb{C} : \lvert z \rvert = 1 \}$, $\Omega = \mathbb{C}$ và $a = 0$. Vì sao ta không áp dụng được bổ đề? Tìm một tập giả lồi $\Omega' \subset \mathbb{C}$ chứa $K$ và một điểm gần 0 mà ta áp dụng được bổ đề cho điểm đó.
:::
