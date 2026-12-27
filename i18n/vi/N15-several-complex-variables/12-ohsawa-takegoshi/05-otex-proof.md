---
title: "Chứng minh định lý thác triển"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/05-otex-proof.md
source_hash: "aa112eb1"
translator: agent
reviewed_by: ""
---

Ta nhân hàm $f(z')$ với một hàm cắt để chỉ giữ lại phần ở gần mặt cắt, và hiệu chỉnh sai số bằng một hàm $u$ bằng 0 trên mặt cắt. Trọng kỳ dị trên mặt cắt, nên trước hết ta bỏ mặt cắt khỏi miền. Bổ đề sau đưa mặt cắt trở lại.

::: lemma lem:otex-removable (Có thể thêm lại mặt cắt) {lean="none: thư viện không có bổ đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và $S = \{ z \in \Omega : z_n = 0 \}$. Cho $u \in L^2_{\mathrm{loc}}(\Omega)$, và cho $\alpha$ là một dạng kiểu $(0, 1)$ có hệ số thuộc $L^2_{\mathrm{loc}}(\Omega)$. Nếu $\bar\partial u = \alpha$ trên $\Omega \setminus S$ theo nghĩa phân bố thì $\bar\partial u = \alpha$ trên $\Omega$.
:::

::: proof
Cho $\beta \in C^\infty_c(\Omega)$ có giá $Q$. Cho $\theta \in C^\infty(\mathbb{R})$ thỏa mãn $\theta = 0$ trên $(-\infty, 1]$ và $\theta = 1$ trên $[2, \infty)$, và đặt $\eta_\varepsilon(z) = \theta(\lvert z_n \rvert / \varepsilon)$. Hàm $\eta_\varepsilon \beta$ là một hàm thử trên $\Omega \setminus S$. Vậy
$$ - \int_\Omega \alpha_j \, \eta_\varepsilon \, \beta \, d\lambda = \int_\Omega u \, \eta_\varepsilon \, \bar\partial_j \beta \, d\lambda + \int_\Omega u \, \beta \, \bar\partial_j \eta_\varepsilon \, d\lambda . $$
Hàm dưới dấu tích phân cuối cùng chỉ khác 0 trên tập $Q_\varepsilon = \{ z \in Q : \varepsilon \le \lvert z_n \rvert \le 2 \varepsilon \}$, và trên tập này $\lvert \bar\partial_j \eta_\varepsilon \rvert \le C / \varepsilon$. Độ đo của $Q_\varepsilon$ không vượt quá $C' \varepsilon^2$. Theo bất đẳng thức Cauchy-Schwarz, tích phân cuối cùng không vượt quá
$$ \sup \lvert \beta \rvert \; \frac{C}{\varepsilon} \, \bigl( C' \varepsilon^2 \bigr)^{1/2} \Bigl( \int_{Q_\varepsilon} \lvert u \rvert^2 \, d\lambda \Bigr)^{1/2} \to 0 . $$
Trong hai tích phân còn lại, $\eta_\varepsilon \to 1$ ở ngoài $S$, và ta dùng định lý hội tụ bị trội.
:::

Giả thiết $u \in L^2_{\mathrm{loc}}$ là cần thiết. Với $n = 1$, hàm $1/z$ thỏa mãn $\bar\partial u = 0$ ở ngoài 0, nhưng không thỏa mãn phương trình này trên $\mathbb{C}$.

## Kế hoạch

Chứng minh của @thm:otex-extension có năm bước.

1. Chuyển sang một tập nhỏ hơn $\Omega_0$ có bao đóng compact trong $\Omega$ và sang một trọng trơn.
2. Đặt $t = - 2 G_D(z_n, 0)$, và dùng các trọng $\varphi + 2 G_D + h_T(t)$ và $g_T(t)$ trên $\Omega_0 \setminus S$. Dạng cần xét là $\alpha = \bar\partial \bigl( f(z') \chi_T(t) \bigr)$.
3. Giải $\bar\partial u = \alpha$ bằng @thm:otex-two-weight. Đồng nhất thức của Mục 12.3 loại các thừa số ở vế trái.
4. Chỉ ra rằng $u = 0$ trên mặt cắt. Khi đó $F = f(z') \chi_T(t) - u$ là một thác triển.
5. Cho $\Omega_0$ lớn dần đến $\Omega$ và cho các trọng trơn giảm dần về $\varphi$.

Trong @fig:otex-cutoff, dạng $\alpha$ chỉ khác 0 trên một lớp vỏ mỏng, và lớp vỏ này tiến về mặt cắt khi $T \to \infty$.

::: figure fig:otex-cutoff {fig=n15-otex-cutoff width=0.95 panels=2}
Bên trái: hàm $\chi_T(t)$ với $T = 3$, tăng từ 0 đến 1 trên một khoảng ngắn. Bên phải: mặt phẳng của $z_n$ với $D = \Delta$, trong đó $t = - 2 \log \lvert z_n \rvert$. Dạng $\alpha$ chỉ khác 0 trên hình vành khăn được tô màu, và $f(z') \chi_T(t) = f(z')$ ở phía trong hình này.
:::

## Năm bước

::: proof thm:otex-extension
Viết $G(z_n) = G_D(z_n, 0)$, $c = c_D(0)$ và $R = \sup_{D} \lvert z_n \rvert$.

**Bước 1: các tập nhỏ hơn.** Xét các thành phần của $\Omega$ mà trên đó $\varphi = -\infty$. Trên mặt cắt của các thành phần này, $f = 0$, vì $I < \infty$ và $f$ liên tục, và ta lấy $F = 0$ trên các thành phần này. Hợp của các thành phần còn lại là giả lồi theo phần 1 của @prop:plsh-operations. Vậy ta có thể giả sử rằng trên mỗi thành phần, $\varphi$ không đồng nhất bằng $-\infty$. Gọi $p$ là hàm của @thm:plsh-exhaustion và đặt $\Omega_m = \{ p < m \}$. Tập này là giả lồi, và bao đóng của tập này là tập con của tập compact $\{ p \le m \} \subset \Omega$. Như trong chứng minh của @thm:dbar-singular, có các số $\varepsilon_1 > \varepsilon_2 > \cdots \to 0$ sao cho hàm đã làm trơn $\varphi_{\varepsilon_m}$ trơn và đa điều hòa dưới ở gần $\{ p \le m \}$. Ta đặt
$$ \varphi_m = \varphi_{\varepsilon_m} + \frac{\lvert z \rvert^2}{m} . $$
Các hàm này trơn và có dạng Levi xác định dương ở gần $\{ p \le m \}$, và chúng giảm dần về $\varphi$. Ta khẳng định: *với mỗi $m$ tồn tại $F_m \in \mathcal{O}(\Omega_m)$ sao cho $F_m(z', 0) = f(z')$ trên mặt cắt của $\Omega_m$ và*
$$ \int_{\Omega_m} \lvert F_m \rvert^2 e^{-\varphi_m} \, d\lambda \le \frac{\pi}{c^2} \, I + \frac1m . $$ {#eq:otex-claim}
Các bước 2 đến 4 chứng minh khẳng định này với một $m$ cố định. Ta viết $\Omega_0$ thay cho $\Omega_m$, viết $\varphi_0$ thay cho $\varphi_m$ và đặt $Q = \{ p \le m \}$.

**Bước 2: các trọng và dạng.** Đặt $S = \{ z_n = 0 \}$. Tập $\Omega_0 \setminus S$ là nghịch ảnh của $D \setminus \{0\}$ qua ánh xạ $z \mapsto z_n$, nên tập này là giả lồi theo phần 4 của @prop:plsh-operations. Trên tập này, $t = -2 G(z_n)$ là hàm trơn. Các giá trị $z_n$ của $z \in Q$ lập thành một tập con compact của $D$. Trên tập con này, $G$ có giá trị lớn nhất âm, nên $t \ge t_0$ với một $t_0 > 0$ nào đó. Các tập $\{ t = T \}$ rời nhau với các $T$ khác nhau, nên trong số đó có nhiều nhất là đếm được tập có độ đo dương. Ta tránh các số $T$ này. Đặt
$$ \Phi = \varphi_0 + 2 G(z_n) + h_T(t) , \qquad \psi = g_T(t) . $$ {#eq:otex-weights}
Khi đó $\psi$ bị chặn, vì $g_T$ bị chặn trên $[t_0, \infty)$, và $\bar\partial \psi = g_T'(t) \, \bar\partial t$ hầu khắp nơi.

*Dạng Levi.* Các hàm $G(z_n)$ và $t$ điều hòa theo $z_n$, nên dạng Levi của chúng bằng 0. Theo @eq:plsh-levi-chi,
$$ L_\Phi(z; w) = L_{\varphi_0}(z; w) + h_T''(t) \, \Bigl\lvert \sum_{j=1}^n \partial_j t \; w_j \Bigr\rvert^2 . $$
Dạng này xác định dương vì $h_T'' \ge 0$. Theo @lem:dbar-levi-norm, ta được
$$ \lvert \bar\partial t \rvert_\Phi^2 \le \frac{1}{h_T''(t)} \qquad \text{tại các điểm có } h_T''(t) > 0 . $$ {#eq:otex-dt}
Vậy với $t < T$, ta có $\lvert \bar\partial \psi \rvert_\Phi^2 \le (g')^2 / h'' < 1$ theo @lem:otex-ode. Với $t > T$, ta có $\bar\partial \psi = 0$.

*Dạng $\alpha$.* Theo phần 1 của @prop:otex-green, $\lvert z_n \rvert \le R e^{G} = R e^{-t/2}$. Vậy các điểm của $Q$ có $t \ge T$ thỏa mãn $\lvert z_n \rvert \le \varrho_T = R e^{-T/2}$. Cho $\delta > 0$ là một số nhỏ hơn khoảng cách từ $Q$ đến phần bù của $\Omega$. Nếu $\varrho_T < \delta$ thì $(z', 0) \in \Omega$ đối với các điểm này. Gọi $Q'$ là tập tất cả các $z'$ ứng với các điểm của $Q$ có $\lvert z_n \rvert \le \delta$. Đó là một tập con compact của $\Omega'$. Vậy hàm
$$ f_T(z) = f(z') \, \chi_T(t) \ \text{ với } t > T , \qquad f_T(z) = 0 \ \text{ với } t \le T , $$
trơn trên $\Omega_0$. Trên $S$, ta đặt $t = \infty$ và $\chi_T = 1$. Đặt $\alpha = \bar\partial f_T$. Trên $\Omega_0 \setminus S$, ta có $\alpha = f(z') \, \chi_T'(t) \, \bar\partial t$. Vậy $\alpha = 0$ ở gần $S$, và $\alpha \ne 0$ chỉ khi $T < t < T + 1$, và ở đó $\bar\partial \psi = 0$.

**Bước 3: đánh giá.** *Vế phải.* Trên $\Omega_0 \setminus S$, ta có
$$ e^{2\psi - \Phi} = e^{2 g_T(t) - h_T(t) + t} \, e^{-\varphi_0} . $$ {#eq:otex-factor}
Theo @eq:otex-dt, vế phải của @eq:otex-two-weight không vượt quá
$$ E_T = \int_{\{ T < t < T + 1 \} \cap \Omega_0} \lvert f(z') \rvert^2 e^{-\varphi_0(z)} \, B(t) \, e^t \, d\lambda(z) , \qquad B = \frac{(\chi_T')^2}{h_T''} \, e^{2 g(T) - h_T} . $$
Gọi $J(\zeta)$ là tích phân của $\lvert f(z') \rvert^2 e^{-\varphi_0(z', \zeta)}$ trên tập tất cả các $z'$ sao cho $(z', \zeta) \in \Omega_0$. Theo định lý Tonelli,
$$ E_T \le \sup_{\lvert \zeta \rvert \le \varrho_T} J(\zeta) \cdot \int_{\{ T < t < T + 1 \} \cap D} B(t) \, e^{t} \, d\lambda(z_n) . $$ {#eq:otex-split}

*Thừa số thứ nhất.* Với $\lvert \zeta \rvert \le \delta$, hàm dưới dấu tích phân của $J(\zeta)$ bằng 0 ở ngoài $Q'$ và bị chặn bởi một số chung. Khi $\zeta \to 0$, giới hạn trên của hàm này tại $z'$ không vượt quá $\lvert f(z') \rvert^2 e^{-\varphi_0(z', 0)}$, và bằng 0 nếu $(z', 0) \notin Q$, vì $Q$ đóng. Theo bổ đề Fatou cho giới hạn trên (với cận là hằng số trên $Q'$),
$$ \limsup_{\zeta \to 0} J(\zeta) \le \int_{\Omega'} \lvert f(z') \rvert^2 e^{-\varphi(z', 0)} \, d\lambda(z') = I , $$
vì $\varphi_0 \ge \varphi$.

*Thừa số thứ hai.* Theo phần 3 của @prop:otex-green, $G(\zeta) = \log \lvert \zeta \rvert + H(\zeta)$ ở gần 0 với $H$ điều hòa và $e^{H(0)} = c$. Cho $\ell$ là một hàm chỉnh hình ở gần 0 thỏa mãn $\operatorname{Re} \ell = H$. Hàm $\omega = \zeta e^{\ell(\zeta)}$ có $\lvert \omega'(0) \rvert = c$, nên hàm này có một hàm ngược chỉnh hình $\zeta(\omega)$ ở gần 0, và $\lvert \omega \rvert = e^{G} = e^{-t/2}$. Trong tọa độ $\omega$, với $T$ lớn, thừa số thứ hai là
$$ \int B(t) \, \lvert \omega \rvert^{-2} \, \lvert \zeta'(\omega) \rvert^2 \, d\lambda(\omega) \le \sup_{\lvert \omega \rvert \le e^{-T/2}} \lvert \zeta'(\omega) \rvert^2 \cdot \pi \int_T^{T + 1} B(t) \, dt . $$ {#eq:otex-polar}
Ở đây ta đã dùng tọa độ cực với $\lvert \omega \rvert = \varrho = e^{-t/2}$, nên $2 \pi \varrho^{-2} \varrho \, d\varrho$ trở thành $\pi \, dt$. Theo @eq:otex-tail, tích phân cuối cùng không vượt quá 1. Supremum dần đến $\lvert \zeta'(0) \rvert^2 = c^{-2}$. Kết hợp lại, ta được
$$ \limsup_{T \to \infty} E_T \le \frac{\pi}{c^2} \, I . $$ {#eq:otex-limit}

*Vế trái.* Theo @thm:otex-two-weight, tồn tại $u$ trên $\Omega_0 \setminus S$ sao cho $\bar\partial u = \alpha$ và
$$ \int_{\Omega_0 \setminus S} \lvert u \rvert^2 \bigl( 1 - \lvert \bar\partial \psi \rvert_\Phi^2 \bigr) \, e^{2 g_T(t) - h_T(t) + t} \, e^{-\varphi_0} \, d\lambda \le E_T . $$ {#eq:otex-left}
Với $t < T$, thừa số của $\lvert u \rvert^2 e^{-\varphi_0}$ không nhỏ hơn 1 theo @eq:otex-ode. Với $t > T$, thừa số này là $e^{2 g(T) - h_T(t) + t}$, và số này không nhỏ hơn 1 theo phần 2 của @lem:otex-tail. Vậy
$$ \int_{\Omega_0} \lvert u \rvert^2 e^{-\varphi_0} \, d\lambda \le E_T . $$ {#eq:otex-u-bound}

**Bước 4: thác triển.** Trọng $\varphi_0$ bị chặn trên $\Omega_0$, nên $u \in L^2(\Omega_0)$. Theo @lem:otex-removable, $\bar\partial u = \alpha$ trên toàn bộ $\Omega_0$. Dạng $\alpha$ trơn. Theo phần 1 của @thm:dbar-smooth, ta có thể lấy $u \in C^\infty(\Omega_0)$.

*Giá trị trên mặt cắt.* Với $t > T + 1$, hàm $h_T$ không đổi. Vậy @eq:otex-left cho thấy $\int \lvert u \rvert^2 e^{t} \, d\lambda < \infty$ trên tập này. Ở gần $S$, số $e^t = e^{-2 G(z_n)}$ không nhỏ hơn $C \lvert z_n \rvert^{-2}$ với $C > 0$. Tích phân của $\lvert z_n \rvert^{-2}$ trên mỗi lân cận của một điểm của $S$ đều vô hạn, như ta thấy khi dùng tọa độ cực đối với $z_n$. Theo @lem:dbar-vanish, $u = 0$ trên $S \cap \Omega_0$.

Đặt $F = f_T - u$. Khi đó $\bar\partial F = 0$, nên $F$ chỉnh hình trên $\Omega_0$, và $F(z', 0) = f(z')$ trên mặt cắt. Hàm $f_T$ bị chặn bởi một số chung với mọi $T$, và bằng 0 với $\lvert z_n \rvert > \varrho_T$. Vậy $\int_{\Omega_0} \lvert f_T \rvert^2 e^{-\varphi_0} \, d\lambda \to 0$ khi $T \to \infty$. Từ @eq:otex-u-bound và @eq:otex-limit, ta thấy rằng $F$ thỏa mãn @eq:otex-claim với $T$ đủ lớn.

**Bước 5: giới hạn.** Cố định $b$ và $l \ge b$. Với $m \ge l$, ta có $\varphi_m \le \varphi_l$ trên $\Omega_b$. Vậy @eq:otex-claim cho ta
$$ \int_{\Omega_b} \lvert F_m \rvert^2 e^{-\varphi_l} \, d\lambda \le \frac{\pi}{c^2} \, I + \frac1m \qquad \text{với } m \ge l . $$
Trọng $\varphi_l$ bị chặn trên $\Omega_b$. Theo @eq:hsev-l2-bound, các hàm $F_m$ bị chặn trên mỗi tập con compact của $\Omega_b$. Theo @thm:hsev-montel và cách chọn dãy đường chéo, một dãy con hội tụ đều địa phương trên $\Omega$ đến một hàm $F \in \mathcal{O}(\Omega)$, và $F(z', 0) = f(z')$ trên $\Omega'$. Theo @thm:mct-fatou, tích phân của $\lvert F \rvert^2 e^{-\varphi_l}$ trên $\Omega_b$ không vượt quá $\frac{\pi}{c^2} I$. Bây giờ cho $l \to \infty$ và dùng @thm:mct-monotone, rồi cho $b \to \infty$.
:::

## Từ một điểm

::: corollary cor:otex-point (Thác triển từ một điểm) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega \subset \mathbb{C}^n$ là một tập mở giả lồi bị chặn, và cho $R > 0$ thỏa mãn $\lvert z - w \rvert \le R$ với mọi $z, w \in \Omega$. Cho $\varphi \in \operatorname{PSH}(\Omega)$ và $a \in \Omega$ với $\varphi(a) > -\infty$. Khi đó tồn tại $F \in \mathcal{O}(\Omega)$ sao cho
$$ F(a) = 1 \qquad \text{và} \qquad \int_\Omega \lvert F \rvert^2 e^{-\varphi} \, d\lambda \le (\pi R^2)^n \, e^{-\varphi(a)} . $$ {#eq:otex-point}
:::

::: proof
Ta có thể giả sử $a = 0$. Với $0 \le k \le n$, gọi $\Omega^{(k)}$ là tập tất cả các $x \in \mathbb{C}^k$ sao cho $(x, 0) \in \Omega$, và đặt $\varphi^{(k)}(x) = \varphi(x, 0)$. Theo phần 4 của @prop:plsh-operations, $\Omega^{(k)}$ là giả lồi, và $\varphi^{(k)}$ là đa điều hòa dưới. Vì $0 \in \Omega$ và $\Omega$ mở nên mỗi tọa độ của một điểm của $\Omega$ có giá trị tuyệt đối nhỏ hơn $R$. Vậy $\Omega^{(k)} \subseteq \mathbb{C}^{k-1} \times D(0, R)$ với $k \ge 1$. Ta bắt đầu với giá trị 1 trên điểm $\Omega^{(0)}$, và tích phân ở đó là $e^{-\varphi(0)}$. Ta thác triển $n$ lần bằng @thm:otex-extension, từ $\Omega^{(k-1)}$ lên $\Omega^{(k)}$. Theo @ex:otex-disc, mỗi bước thêm vào một thừa số $\pi R^2$.
:::

::: example ex:otex-centers (Các hằng số tại tâm)
Cho $\varphi = 0$ và cho $\Omega$ là một tập Reinhardt chứa $0$ và có dạng hình sao đối với 0. Khi đó hàm $F$ tốt nhất với $F(0) = 1$ là hằng số 1, bằng cách lấy trung bình theo các phép quay như trong @ex:otex-ball. Vậy bình phương chuẩn nhỏ nhất là thể tích.

Ba ví dụ sau có $\lvert z_j \rvert < 1$ đối với mọi tọa độ, nên chứng minh ở trên cho ta cận $\pi^n$ với $D = \Delta$ trong mỗi bước. Đối với $\Delta$, thể tích là $\pi$, và cận là tốt nhất. Đối với $B_2$, thể tích là $\frac{\pi^2}{2} = 4.935$, và cận là $\pi^2 = 9.870$. Đối với ellipsoid $\lvert z \rvert^2 + \lvert w \rvert^4 < 1$ của @ex:berg-ellipsoid, thể tích là $\frac23 \pi^2 = 6.580$.
:::

::: check chk:otex-proof
1. Vì sao ta không thể áp dụng @thm:otex-two-weight trên chính $\Omega_0$ với trọng $\Phi$?
2. Tính chất nào của $h_T$ cho ta $u = 0$ trên mặt cắt?
3. Số $c_D(0)$ xuất hiện ở chỗ nào trong chứng minh?
4. Cho $\Omega = \Delta^n$, $\varphi = 0$ và $a = 0$. Hãy so sánh cận của @cor:otex-point với số nhỏ nhất có thể.
:::
