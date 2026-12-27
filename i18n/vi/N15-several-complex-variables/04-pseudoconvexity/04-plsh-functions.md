---
title: "Các hàm đa điều hòa dưới"
source: content/N15-several-complex-variables/04-pseudoconvexity/04-plsh-functions.md
source_hash: "af25d790"
translator: agent
reviewed_by: ""
---

Một hàm thực trên $\mathbb{R}^n$ là lồi nếu hàm đó lồi trên mỗi đường thẳng. Bây giờ ta thay các đường thẳng bằng các đường thẳng phức, và thay các hàm lồi bằng các hàm điều hòa dưới.

::: definition def:plsh-psh (Hàm đa điều hòa dưới) {lean="none: thư viện không có định nghĩa này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở. Một hàm $v \colon \Omega \to [-\infty, \infty)$ là một **hàm đa điều hòa dưới** trên $\Omega$ nếu hàm này nửa liên tục trên và nếu với mọi $a \in \Omega$ và $w \in \mathbb{C}^n$, hàm
$$ \tau \mapsto v(a + \tau w) \qquad \text{trên tập mở } \{ \tau \in \mathbb{C} : a + \tau w \in \Omega \} $$ {#eq:plsh-line-function}
là điều hòa dưới. Tập các hàm này là $\operatorname{PSH}(\Omega)$. Một hàm thực $v$ là *đa điều hòa* nếu $v$ và $-v$ đều đa điều hòa dưới.
:::

Như trong Mục 4.2, hàm $-\infty$ được phép, trên $\Omega$ hoặc trên một số thành phần của $\Omega$. Với $n = 1$, các hàm đa điều hòa dưới chính là các hàm điều hòa dưới, vì với $w \ne 0$, ánh xạ $\tau \mapsto a + \tau w$ là một phép quay kèm một phép vị tự.

Theo phần 2 của @prop:plsh-subharmonic, một hàm nửa liên tục trên $v$ là đa điều hòa dưới khi và chỉ khi
$$ v(a) \le \frac{1}{2\pi} \int_0^{2\pi} v(a + e^{i\theta} w) \, d\theta $$ {#eq:plsh-psh-mean}
với mọi $a \in \Omega$ và $w \in \mathbb{C}^n$ sao cho $a + \tau w \in \Omega$ khi $\lvert \tau \rvert \le 1$. Ta chỉ cần bất đẳng thức này với $\lvert w \rvert \le r_a$, trong đó mỗi $a$ có một $r_a > 0$ nào đó. Vậy tính chất này có tính địa phương.

## Dạng Levi

::: definition def:plsh-levi-form (Dạng Levi) {lean="none: thư viện không có định nghĩa này"}
Cho $v$ là một hàm thực thuộc lớp $C^2$ trên một tập mở $\Omega \subseteq \mathbb{C}^n$, và viết $v_{j \bar k} = \partial_j \bar\partial_k v$. Khi đó **dạng Levi** của $v$ tại $z \in \Omega$ là
$$ L_v(z; w) = \sum_{j, k = 1}^n v_{j \bar k}(z) \, w_j \bar w_k , \qquad w \in \mathbb{C}^n . $$ {#eq:plsh-levi-form}
:::

Vì $v$ là hàm thực nên $v_{k \bar j} = \overline{v_{j \bar k}}$. Vậy ma trận $(v_{j \bar k})$ là ma trận Hermite, và $L_v(z; w)$ là một số thực.

::: proposition prop:plsh-levi-form (Phép kiểm tra cho hàm trơn) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở và $v$ là một hàm thực thuộc lớp $C^2$ trên $\Omega$.

1. Hàm $v$ đa điều hòa dưới trên $\Omega$ khi và chỉ khi $L_v(z; w) \ge 0$ với mọi $z \in \Omega$ và $w \in \mathbb{C}^n$.
2. Cho $D \subseteq \mathbb{C}^m$ là tập mở và $F \colon D \to \Omega$ là ánh xạ chỉnh hình. Khi đó
$$ L_{v \circ F}(z; w) = L_v \bigl( F(z) ; F'(z) w \bigr) \qquad \text{với } z \in D , \ w \in \mathbb{C}^m . $$ {#eq:plsh-levi-map}
3. Cho $\chi$ là một hàm thực thuộc lớp $C^2$ trên một khoảng chứa các giá trị của $v$. Khi đó
$$ L_{\chi \circ v}(z; w) = \chi'(v(z)) \, L_v(z; w) + \chi''(v(z)) \, \Bigl\lvert \sum_{j=1}^n \partial_j v(z) \, w_j \Bigr\rvert^2 . $$ {#eq:plsh-levi-chi}
:::

::: proof
*Phần 2.* Các hàm $F_i$ chỉnh hình, nên $\bar\partial_k F_i = 0$ và $\bar\partial_k \overline{F_i} = \overline{\partial_k F_i}$. Quy tắc dây chuyền cho ta $\bar\partial_k (v \circ F) = \sum_l \bigl( (\bar\partial_l v) \circ F \bigr) \, \overline{\partial_k F_l}$. Đối với thừa số $\overline{\partial_k F_l}$, ta có $\partial_j \overline{\partial_k F_l} = 0$. Vậy
$$ \partial_j \bar\partial_k (v \circ F) = \sum_{i, l} (v_{i \bar l} \circ F) \, \partial_j F_i \, \overline{\partial_k F_l} . $$
Nhân với $w_j \bar w_k$ và lấy tổng.

*Phần 1.* Đặt $F(\tau) = a + \tau w$ với $m = 1$. Theo phần 2, $\partial_\tau \bar\partial_\tau \, v(a + \tau w) = L_v(a + \tau w; w)$. Bây giờ dùng phần 5 của @prop:plsh-subharmonic.

*Phần 3.* Ta có $\bar\partial_k (\chi \circ v) = \chi'(v) \, \bar\partial_k v$ và $\partial_j \bar\partial_k (\chi \circ v) = \chi'(v) \, v_{j \bar k} + \chi''(v) \, \partial_j v \, \bar\partial_k v$. Vì $v$ là hàm thực nên $\bar\partial_k v = \overline{\partial_k v}$.
:::

Nếu $L_v(z; w) > 0$ với mọi $z \in \Omega$ và mọi $w \ne 0$ thì ta gọi $v$ là *đa điều hòa dưới ngặt*. Một ví dụ là $\lvert z \rvert^2 = \sum z_j \bar z_j$ với $L(z; w) = \lvert w \rvert^2$.

::: example ex:plsh-levi (Một dạng Levi tại bốn điểm)
Cho $v(z, w) = \lvert z \rvert^2 - \lvert w \rvert^2 + \lvert zw \rvert^2$ trên $\mathbb{C}^2$. Ma trận của dạng Levi là
$$ \begin{pmatrix} v_{z \bar z} & v_{z \bar w} \\ v_{w \bar z} & v_{w \bar w} \end{pmatrix} = \begin{pmatrix} 1 + \lvert w \rvert^2 & \bar z w \\ z \bar w & \lvert z \rvert^2 - 1 \end{pmatrix} , \qquad \det = \lvert z \rvert^2 - \lvert w \rvert^2 - 1 . $$ {#eq:plsh-matrix}
Tại $(0, 0)$, ma trận là ma trận đường chéo với các phần tử $1$ và $-1$, nên dạng Levi nhận cả hai dấu. Tại $(1, 0)$, các phần tử là $1$ và $0$, và dạng này $\ge 0$ nhưng không xác định dương. Tại $(2, 0)$, các phần tử là $1$ và $3$. Tại $(1, 1)$, định thức là $-1$, và cả hai dấu lại xuất hiện. Phần tử thứ nhất dương, nên dạng Levi $\ge 0$ khi và chỉ khi định thức $\ge 0$. Do đó $v$ đa điều hòa dưới trên tập mở $\lvert z \rvert^2 > 1 + \lvert w \rvert^2$, và đa điều hòa dưới ngặt trên tập đó.
:::

Chương trình trong `examples/N15/levi/` tìm dạng Levi của các đa thức bằng các đạo hàm chính xác. Đây là hàm tính dạng Levi:

```go file=examples/N15/levi/levi.go region=form
// Form gives the Levi form of v at the point (z, w) for the vector (s, t).
func Form(v Poly, z, w, s, t complex128) float64 {
    a := v.D(Z).D(ZBar).Eval(z, w)
    b := v.D(Z).D(WBar).Eval(z, w)
    d := v.D(W).D(WBar).Eval(z, w)
    mixed := 2 * real(b*s*cmplx.Conj(t))
    return real(a)*abs2(s) + mixed + real(d)*abs2(t)
}
```

## Các quy tắc

::: proposition prop:plsh-calculus (Các quy tắc cho hàm đa điều hòa dưới) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở.

1. *Tổng và giá trị lớn nhất.* Nếu $v_1, v_2 \in \operatorname{PSH}(\Omega)$ và $c > 0$ thì $v_1 + v_2$, $c v_1$ và $\max(v_1, v_2)$ thuộc $\operatorname{PSH}(\Omega)$.
2. *Giới hạn và supremum.* Nếu $v_k \in \operatorname{PSH}(\Omega)$ và $v_1 \ge v_2 \ge \cdots$ thì $\lim v_k \in \operatorname{PSH}(\Omega)$. Cho $(v_\alpha)$ là một họ khác rỗng trong $\operatorname{PSH}(\Omega)$. Nếu $v = \sup_\alpha v_\alpha$ nửa liên tục trên với $v < \infty$ thì $v \in \operatorname{PSH}(\Omega)$.
3. *Hàm lồi.* Cho $T \in (-\infty, \infty]$, và cho $\chi \colon (-\infty, T) \to \mathbb{R}$ là một hàm lồi và tăng, với $\chi(-\infty) = \lim_{t \to -\infty} \chi(t)$. Nếu $v \in \operatorname{PSH}(\Omega)$ và $v < T$ thì $\chi \circ v \in \operatorname{PSH}(\Omega)$.
4. *Hàm đã làm trơn.* Cho $v \in \operatorname{PSH}(\Omega)$. Trên mỗi thành phần $C$ của $\Omega$, hoặc $v = -\infty$, hoặc $v$ khả tích trên mỗi tập con compact của $C$. Giả sử trường hợp thứ hai xảy ra với mỗi thành phần. Cho $\kappa$ là một hàm làm trơn trên $\mathbb{C}^n$ chỉ phụ thuộc vào $\lvert z \rvert$, và gọi $\Omega_\varepsilon$ là tập mọi $z$ mà hình cầu đóng có tâm $z$ và bán kính $\varepsilon$ là tập con của $\Omega$. Khi đó hàm
$$ v_\varepsilon(z) = \int_{\lvert \zeta \rvert \le 1} v(z + \varepsilon \zeta) \, \kappa(\zeta) \, d\lambda(\zeta) , \qquad z \in \Omega_\varepsilon , $$ {#eq:plsh-psh-mollified}
là đa điều hòa dưới và thuộc lớp $C^\infty$ trên $\Omega_\varepsilon$. Tại mỗi điểm, các giá trị $v_\varepsilon(z)$ giảm dần về $v(z)$ khi $\varepsilon$ giảm dần về 0.
5. *Ánh xạ chỉnh hình.* Cho $D \subseteq \mathbb{C}^m$ là tập mở và $F \colon D \to \Omega$ là ánh xạ chỉnh hình. Nếu $v \in \operatorname{PSH}(\Omega)$ thì $v \circ F \in \operatorname{PSH}(D)$.
6. *Nguyên lý cực đại.* Cho $v \in \operatorname{PSH}(\Omega)$. Nếu $\Omega$ liên thông và $v$ đạt giá trị lớn nhất thì $v$ là hàm hằng. Nếu $\Omega$ bị chặn, $m \in \mathbb{R}$, và $\limsup_{z \to p} v(z) \le m$ với mỗi $p \in \partial\Omega$, thì $v \le m$ trên $\Omega$.
:::

::: proof
Ta dùng @eq:plsh-psh-mean. Mọi trung bình đều tồn tại trong $[-\infty, \infty)$, vì trên mỗi đường tròn các hàm này đều bị chặn trên.

*Phần 1.* Tổng của hai hàm nửa liên tục trên có giá trị trong $[-\infty, \infty)$ là nửa liên tục trên, và giá trị lớn nhất của hai hàm cũng vậy. Bất đẳng thức @eq:plsh-psh-mean đúng cho các tổng và cho $c v_1$. Nếu $v_1(a) \ge v_2(a)$ thì giá trị của $\max(v_1, v_2)$ tại $a$ là $v_1(a)$. Số này không vượt quá trung bình của $v_1$, nên không vượt quá trung bình của $\max(v_1, v_2)$.

*Phần 2.* Cho $v = \lim v_k = \inf v_k$. Khi đó $\{ v < c \}$ là hợp của các tập mở $\{ v_k < c \}$. Bất đẳng thức cho $v_k$ chuyển qua giới hạn theo @thm:mct-monotone, áp dụng cho các hàm $v_1 - v_k \ge 0$, là những hàm xác định hầu khắp nơi trên đường tròn. (Nếu trung bình của $v_1$ là $-\infty$ thì $v_1(a) = -\infty$, và không có gì phải chứng minh.) Với supremum, $v_\alpha(a)$ không vượt quá trung bình của $v_\alpha$, nên không vượt quá trung bình của $v$. Lấy supremum theo $\alpha$.

*Phần 3.* Hàm $\chi$ liên tục và tăng trên $[-\infty, T)$, nên $\chi \circ v$ nửa liên tục trên. Nếu $v(a) = -\infty$ thì $\chi(v(a))$ là infimum của $\chi$, và bất đẳng thức đúng. Cho $t_0 = v(a) \in \mathbb{R}$. Theo @lem:mvt-three-chords, hệ số góc của các dây cung của $\chi$ tăng. Vậy có một số $s$ ở giữa các hệ số góc bên trái và bên phải $t_0$ sao cho $\chi(t) \ge \chi(t_0) + s (t - t_0)$ với mọi $t < T$, và $s \ge 0$ vì $\chi$ tăng. Khi $s > 0$, bất đẳng thức này cũng đúng với $t = -\infty$, vì vế phải là $-\infty$. Khi $s = 0$, ta hiểu vế phải là $\chi(t_0)$. Đặt $t = v(a + e^{i\theta} w)$ và lấy trung bình theo $\theta$. Trung bình của $v$ không nhỏ hơn $t_0$, nên trung bình của $\chi \circ v$ không nhỏ hơn $\chi(t_0)$.

*Phần 4.* Cho $b \in \Omega$, và giả sử hình cầu đóng bán kính $R$ quanh $b$ là tập con của $\Omega$. Với mỗi $\theta$, ánh xạ $\zeta \mapsto e^{i\theta} \zeta$ bảo toàn thể tích và biến hình cầu đơn vị $B_n$ thành chính nó. Vậy
$$ \int_{B_n} v(b + R \zeta) \, d\lambda(\zeta) = \int_{B_n} \Bigl( \frac{1}{2\pi} \int_0^{2\pi} v(b + R e^{i\theta} \zeta) \, d\theta \Bigr) d\lambda(\zeta) \ge v(b) \, \lambda(B_n) . $$ {#eq:plsh-ball-mean}
Ta áp dụng được định lý Tonelli, vì trên hình cầu này $v$ bị chặn trên. Đây là dạng tương tự của @eq:plsh-area-mean. Phần còn lại của khẳng định thứ nhất suy ra như trong phần 4 của @prop:plsh-subharmonic, với các hình cầu thay cho các đĩa.

Vì $\kappa(e^{i\theta} \zeta) = \kappa(\zeta)$ nên cùng bước đó cho ta
$$ v_\varepsilon(z) = \int_{\lvert \zeta \rvert \le 1} \Bigl( \frac{1}{2\pi} \int_0^{2\pi} v(z + \varepsilon e^{i\theta} \zeta) \, d\theta \Bigr) \kappa(\zeta) \, d\lambda(\zeta) . $$
Trung bình ở bên trong là trung bình trên đường tròn bán kính $\varepsilon$ của hàm $\tau \mapsto v(z + \tau \zeta)$. Theo phần 3 của @prop:plsh-subharmonic, trung bình này giảm dần về $v(z)$ khi $\varepsilon \to 0$. Định lý hội tụ đơn điệu cho ta $v_\varepsilon(z) \to v(z)$ từ phía trên. Như trong trường hợp một biến, $v_\varepsilon$ là tích phân của $v(\omega) \, \varepsilon^{-2n} \kappa \bigl( \frac{\omega - z}{\varepsilon} \bigr)$, nên thuộc lớp $C^\infty$. Bất đẳng thức @eq:plsh-psh-mean cho $v_\varepsilon$ suy ra từ bất đẳng thức cho $v$ theo định lý Fubini.

*Phần 5.* Hàm $v \circ F$ nửa liên tục trên. Khẳng định có tính địa phương, vì vậy cho $D$ là một hình cầu nhỏ quanh một điểm $a$, và cho $\Omega$ là một hình cầu quanh $F(a)$ sao cho $F(D) \subseteq \Omega_\varepsilon$ với mọi $\varepsilon$ đủ nhỏ. Với $v = -\infty$, khẳng định là hiển nhiên. Nếu $v \ne -\infty$ thì các hàm $v_\varepsilon \circ F$ đa điều hòa dưới theo phần 1 và 2 của @prop:plsh-levi-form. Các hàm này giảm dần về $v \circ F$, và ta áp dụng phần 2.

*Phần 6.* Đặt $m = \max v$, và giả sử $m \ne -\infty$. Tập $\{ v = m \}$ đóng trong $\Omega$. Nếu tập này chứa $a$ và $\Omega$ chứa hình cầu bán kính $r$ quanh $a$ thì $v = m$ trên mỗi đĩa $\{ a + \tau w : \lvert \tau \rvert < r \}$ có $\lvert w \rvert = 1$, theo phần 1 của @prop:plsh-subharmonic. Vậy tập này mở. Khẳng định thứ hai suy ra như với $n = 1$.
:::

::: example ex:plsh-standard (Các hàm mà ta thường dùng)
*Lôgarit.* Cho $f \in \mathcal{O}(\Omega)$. Trên một đường thẳng phức, $f$ chỉnh hình theo $\tau$, nên $\log \lvert f \rvert$ đa điều hòa dưới theo @ex:plsh-log. Nói riêng, $\max(\log \lvert z \rvert, \log \lvert w \rvert)$ đa điều hòa dưới trên $\mathbb{C}^2$. Hàm này âm tại một điểm khi và chỉ khi điểm đó thuộc $\Delta^2$.

*Lôgarit của tổng.* Trên $\mathbb{C}^m \setminus \{0\}$, đặt $u(\zeta) = \log \lvert \zeta \rvert^2$. Theo @eq:plsh-levi-chi với $\chi = \log$ và $v = \lvert \zeta \rvert^2$,
$$ L_u(\zeta; w) = \frac{\lvert w \rvert^2}{\lvert \zeta \rvert^2} - \frac{\lvert \langle w, \zeta \rangle \rvert^2}{\lvert \zeta \rvert^4} \ge 0 . $$ {#eq:plsh-log-norm}
Đây là bất đẳng thức Cauchy-Schwarz, và dạng này bằng 0 khi và chỉ khi $w$ là một bội của $\zeta$. Với $u(0) = -\infty$, hàm $u$ đa điều hòa dưới trên $\mathbb{C}^m$. Vậy theo phần 5, $\log(\lvert f_1 \rvert^2 + \cdots + \lvert f_m \rvert^2) \in \operatorname{PSH}(\Omega)$ với $f_1, \ldots, f_m \in \mathcal{O}(\Omega)$.

*Hình cầu.* Trên $B_n$, đặt $u(z) = -\log(1 - \lvert z \rvert^2)$. Hàm $\chi(t) = -\log(1 - t)$ lồi và tăng với $t < 1$, và
$$ L_u(z; w) = \frac{\lvert w \rvert^2}{1 - \lvert z \rvert^2} + \frac{\lvert \langle w, z \rangle \rvert^2}{(1 - \lvert z \rvert^2)^2} . $$ {#eq:plsh-ball}
Vậy $u$ đa điều hòa dưới ngặt, và $u$ dần tới $\infty$ ở biên.
:::

::: example ex:plsh-powers (Các lũy thừa của chuẩn)
Cho $a \in \mathbb{R}$, $a \ne 0$. Với $z \ne 0$, ta có $\lvert z \rvert^a = \chi(u)$, trong đó $u = \log \lvert z \rvert^2$ và $\chi(t) = e^{at/2}$.

Với $a > 0$, hàm $\chi$ lồi và tăng, và $\chi(-\infty) = 0$. Vậy $\lvert z \rvert^a$ đa điều hòa dưới trên $\mathbb{C}^n$ theo phần 3.

Với $a < 0$, hàm $\chi$ lồi và giảm. Nếu $n = 1$ thì $u$ điều hòa trên $\mathbb{C} \setminus \{0\}$. Chỉ còn lại số hạng thứ hai của @eq:plsh-levi-chi, và số hạng này dương. Vậy $\frac{1}{\lvert z \rvert}$ điều hòa dưới trên tập đó. Với $n \ge 2$, lấy $w \ne 0$ có $\langle w, z \rangle = 0$. Khi đó số hạng thứ hai bằng 0, và dạng Levi là $\frac a2 \lvert z \rvert^{a - 2} \lvert w \rvert^2 < 0$. Vậy với $n \ge 2$, hàm $\frac{1}{\lvert z \rvert}$ không đa điều hòa dưới ở gần bất kỳ điểm nào của $\mathbb{C}^n \setminus \{0\}$.
:::

## Dán các hàm

::: lemma lem:plsh-glue (Bổ đề dán) {lean="none: thư viện không có bổ đề này"}
Cho $\Omega' \subseteq \Omega \subseteq \mathbb{C}^n$ là các tập mở, $v_2 \in \operatorname{PSH}(\Omega)$ và $v_1 \in \operatorname{PSH}(\Omega')$. Giả sử
$$ \limsup_{\Omega' \ni z \to p} v_1(z) \le v_2(p) \qquad \text{với mỗi } p \in \Omega \cap \partial\Omega' . $$ {#eq:plsh-glue}
Khi đó hàm
$$ v = \max(v_1, v_2) \text{ trên } \Omega' , \qquad v = v_2 \text{ trên } \Omega \setminus \Omega' $$
là đa điều hòa dưới trên $\Omega$.
:::

::: proof
Trên $\Omega'$ và trên phần trong của $\Omega \setminus \Omega'$ thì không có gì phải chứng minh, vì tính chất này có tính địa phương. Cho $p \in \Omega \cap \partial\Omega'$. Khi đó $v(p) = v_2(p)$, và theo @eq:plsh-glue, giới hạn trên của $v$ tại $p$ không vượt quá $v_2(p)$. Vậy $v$ nửa liên tục trên. Với mọi $w$ đủ nhỏ, giá trị $v(p) = v_2(p)$ không vượt quá trung bình của $v_2$ trên đường tròn $p + e^{i\theta} w$. Vì $v \ge v_2$ trên $\Omega$ nên giá trị này không vượt quá trung bình của $v$.
:::

Trong @fig:plsh-glue, việc chuyển từ hàm này sang hàm kia xảy ra ở bên trong $\Omega'$.

::: figure fig:plsh-glue {fig=n15-plsh-glue width=0.8}
Các giá trị trên trục thực của $v_2(z) = \lvert z \rvert^2 - 1$ trên $\mathbb{C}$ và $v_1(z) = \frac15 \operatorname{Re} z - \frac35$ trên đĩa $\lvert z \rvert < \frac45$. Đường đậm là hàm sau khi dán. Ở hai đầu của khoảng, $v_1$ nằm dưới $v_2$.
:::

::: check chk:plsh-functions
1. Những hàm nào sau đây đa điều hòa dưới trên $\mathbb{C}^2$: $\operatorname{Re}(zw)$, $\lvert z \rvert^2 - \lvert w \rvert^2$, $\lvert zw \rvert$, $\log \lvert z \rvert + \log \lvert w \rvert$?
2. Tìm dạng Levi của $\lvert z + w \rvert^2$ trên $\mathbb{C}^2$. Với những vectơ nào thì dạng này bằng 0?
3. Cho $v_1 = 0$ trên đĩa $\lvert z \rvert < 1$ và $v_2 = -1$ trên $\mathbb{C}$. Vì sao không áp dụng được @lem:plsh-glue? Hàm $v$ của bổ đề có điều hòa dưới không?
:::
