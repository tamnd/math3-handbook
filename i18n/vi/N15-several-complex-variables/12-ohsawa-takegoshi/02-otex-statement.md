---
title: "Hàm Green và phát biểu của định lý"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/02-otex-statement.md
source_hash: "d6d8db82"
translator: agent
reviewed_by: ""
---

Hằng số của định lý bắt nguồn từ miền giá trị $D$ của tọa độ cuối. Đó là một số cho biết một hàm điều hòa dưới âm trên $D$ có thể dần đến $-\infty$ nhanh đến mức nào tại một điểm.

## Hàm Green của một miền phẳng

Cho $D \subset \mathbb{C}$ là một miền bị chặn và $a \in D$. Gọi $\mathcal{G}_a$ là tập tất cả các hàm điều hòa dưới $v \le 0$ trên $D$ sao cho $v(z) - \log \lvert z - a \rvert$ bị chặn trên với $z \ne a$ ở gần $a$. Ta đặt
$$ G_D(z, a) = \sup \{ v(z) : v \in \mathcal{G}_a \} , \qquad z \in D . $$ {#eq:otex-green}
Đây là *hàm Green* của $D$ với cực điểm $a$, với dấu được chọn sao cho hàm này âm.

::: proposition prop:otex-green (Hàm Green) {lean="none: thư viện không có mệnh đề này"}
Đặt $R = \sup_{z \in D} \lvert z - a \rvert$, cho $r > 0$ thỏa mãn $D(a, r) \subseteq D$, và viết $G = G_D(\cdot, a)$.

1. Ta có $\log \frac{\lvert z - a \rvert}{R} \le G(z)$ trên $D$, và $G(z) \le \log \frac{\lvert z - a \rvert}{r}$ trên $D(a, r)$.
2. Ta có $G \in \mathcal{G}_a$. Hơn nữa, $G$ điều hòa trên $D \setminus \{a\}$ và $G < 0$ trên $D$.
3. Hàm $H(z) = G(z) - \log \lvert z - a \rvert$ trên $D \setminus \{a\}$ thác triển được thành một hàm điều hòa trên $D$, và $\frac1R \le e^{H(a)} \le \frac1r$.
:::

::: proof
Ta có thể giả sử $a = 0$.

*Phần 1.* Hàm $\log(\lvert z \rvert / R)$ thuộc $\mathcal{G}_0$, nên hàm này không vượt quá $G$. Cho $v \in \mathcal{G}_0$, $0 < s < r$ và $0 < \varepsilon < 1$. Trên tập $0 < \lvert z \rvert < s$, ta xét hàm điều hòa dưới
$$ v(z) - (1 - \varepsilon) \log \frac{\lvert z \rvert}{s} . $$
Giới hạn trên của hàm này không vượt quá 0 tại mỗi điểm của đường tròn $\lvert z \rvert = s$, và hàm này dần đến $-\infty$ tại 0. Theo phần 1 của @prop:plsh-subharmonic, hàm này không vượt quá 0. Cho $\varepsilon \to 0$ và $s \to r$. Vậy $v(z) \le \log(\lvert z \rvert / r)$ với $0 < \lvert z \rvert < r$. Khi đó các trung bình của $v$ trên các đường tròn nhỏ quanh 0 dần đến $-\infty$, nên ta cũng có $v(0) = -\infty$.

*Phần 2, một phép thay thế.* Cho $\overline{D}(b, \rho) \subset D \setminus \{0\}$, và gọi $-M$ là giá trị nhỏ nhất của $\log(\lvert z \rvert / R)$ trên đĩa này. Lấy $v \in \mathcal{G}_0$ thỏa mãn $v \ge \log(\lvert z \rvert / R)$. Theo @eq:plsh-regular, có các hàm liên tục $g_k$ trên đường tròn $\lvert z - b \rvert = \rho$ giảm dần về $v$. Theo công thức của các hàm này, $-M \le g_k \le 0$. Theo @thm:harm-dirichlet-disc, có các hàm $h_k$ liên tục trên $\overline{D}(b, \rho)$, điều hòa ở bên trong và bằng $g_k$ trên đường tròn. Theo nguyên lý cực đại, các hàm $h_k$ giảm theo $k$ và có giá trị giữa $-M$ và 0. Nguyên lý Harnack, @thm:harm-harnack-principle, áp dụng cho $-h_k$, nói rằng $h = \lim h_k$ điều hòa trên $D(b, \rho)$. Đặt $v^* = h$ trên $D(b, \rho)$ và $v^* = v$ trên phần còn lại của $D$.

Theo phần 2 của @prop:plsh-subharmonic, ta có $v \le h_k$, nên $v \le v^* \le 0$. Tại một điểm $p$ của đường tròn, giới hạn trên của $h$ không vượt quá $g_k(p)$ với mỗi $k$, nên $v^*$ nửa liên tục trên. Với các đường tròn nhỏ quanh $p$, ta có $v^*(p) = v(p) \le M_v(p, \cdot) \le M_{v^*}(p, \cdot)$. Vậy $v^* \in \mathcal{G}_0$.

*Phần 2, kết luận.* Supremum trong @eq:otex-green không thay đổi nếu ta chỉ lấy các hàm $v^*$, vì $\max(v, \log(\lvert z \rvert/R)) \in \mathcal{G}_0$ với $v \in \mathcal{G}_0$. Trên $D(b, \rho)$, các hàm $-v^*$ điều hòa và có giá trị trong $[0, M]$. Theo bất đẳng thức Harnack, @thm:harm-harnack,
$$ \lvert v^*(z) - v^*(b) \rvert \le \frac{2s}{\rho - s} \, M \qquad \text{với } \lvert z - b \rvert \le s < \rho . $$
Supremum $G$ thỏa mãn cùng bất đẳng thức này, nên $G$ liên tục tại $b$. Vì $b$ tùy ý nên $G$ liên tục trên $D \setminus \{0\}$, và $G$ điều hòa dưới trên tập này theo phần 2 của @prop:plsh-calculus. Theo phần 1, $G(0) = -\infty$ và $G(z) \to -\infty$ khi $z \to 0$. Vậy $G$ điều hòa dưới trên $D$, và $G \in \mathcal{G}_0$. Bây giờ $G^* \in \mathcal{G}_0$ cho ta $G^* \le G \le G^*$. Do đó $G$ điều hòa trên $D(b, \rho)$. Nếu $G$ nhận giá trị 0 thì theo nguyên lý cực đại, $G$ là hằng số trên $D$, trái với $G(0) = -\infty$.

*Phần 3.* Theo phần 1, $-\log R \le H \le - \log r$ trên đĩa thủng bán kính $r$. Cho $0 < s < r$, và gọi $w$ là hàm liên tục trên $\overline{D}(0, s)$, điều hòa ở bên trong và bằng $H$ trên đường tròn. Với $\varepsilon > 0$, các hàm điều hòa $\pm (H - w) + \varepsilon \log(\lvert z \rvert / s)$ trên $0 < \lvert z \rvert < s$ có giới hạn trên không vượt quá 0 tại mọi điểm biên. Vậy các hàm này không vượt quá 0, và khi $\varepsilon \to 0$, ta được $H = w$. Các cận đúng tại 0 do tính liên tục.
:::

::: definition def:otex-capacity (Dung lượng đối với một điểm) {lean="none: thư viện không có định nghĩa này"}
Với một miền bị chặn $D \subset \mathbb{C}$, **dung lượng lôgarit đối với một điểm** $a$ của $D$ là số
$$ c_D(a) = \exp \lim_{z \to a} \bigl( G_D(z, a) - \log \lvert z - a \rvert \bigr) > 0 . $$ {#eq:otex-capacity}
:::

Một miền $D$ nhỏ có $c_D$ lớn: nếu $D_1 \subseteq D$ thì $G_D \le G_{D_1}$ trên $D_1$, nên $c_D(a) \le c_{D_1}(a)$. Số này không thay đổi qua các phép tịnh tiến.

::: example ex:otex-disc (Các đĩa)
Với $D = D(a, R)$, ta có thể lấy $r = R$ trong phần 1. Vậy $G_D(z, a) = \log(\lvert z - a \rvert / R)$ và $c_D(a) = 1/R$.

Cho $D = \Delta$ và $a \in \Delta$. Đặt $T(z) = (z - a)/(1 - \bar a z)$. Đây là một ánh xạ song chỉnh hình từ $\Delta$ lên chính nó với $T(a) = 0$. Ánh xạ $v \mapsto v \circ T$ đi từ $\mathcal{G}_0$ lên $\mathcal{G}_a$, vì ở gần $a$, tỉ số $\lvert T(z) \rvert / \lvert z - a \rvert$ có một cận trên hữu hạn và một cận dưới dương. Vậy
$$ G_\Delta(z, a) = \log \Bigl\lvert \frac{z - a}{1 - \bar a z} \Bigr\rvert , \qquad c_\Delta(a) = \frac{1}{1 - \lvert a \rvert^2} . $$ {#eq:otex-disc-capacity}
:::

Trong @fig:otex-green ta thấy các đường mức của $G$ trên một hình vành khăn. Ở gần cực điểm, các đường này gần như là đường tròn, và ở xa cực điểm, chúng đi theo biên.

::: figure fig:otex-green {fig=n15-otex-green width=0.6}
Các đường mức của hàm Green trên hình vành khăn có các bán kính 0.1 và 1, với cực điểm trên nửa trục thực dương, cách tâm một khoảng 0.316. Các giá trị là $-2, -1, -0.5, -0.2, -0.1$ (nét liền) và $-0.03$ (nét đứt).
:::

Các giá trị của $G$ không nhất thiết dần đến 0 tại mỗi điểm biên. Nếu ta bỏ điểm $\frac12$ khỏi $\Delta$ thì $G_D(z, 0)$ vẫn là $\log \lvert z \rvert$, và bạn chứng minh điều này trong phần tự kiểm tra bên dưới. Ta sẽ không dùng các giá trị biên.

## Định lý

Ta viết $z = (z', z_n)$ với $z' \in \mathbb{C}^{n-1}$. Trên siêu phẳng $\{ z_n = 0 \}$, ta dùng độ đo Lebesgue của $\mathbb{C}^{n-1}$. Với $n = 1$, không gian này là một điểm có độ đo 1.

::: theorem thm:otex-extension (Định lý Ohsawa-Takegoshi) {lean="none: thư viện không có định lý này"}
Cho $n \ge 1$, cho $D \subset \mathbb{C}$ là một miền bị chặn với $0 \in D$, và cho $\Omega \subseteq \mathbb{C}^{n-1} \times D$ là một tập mở giả lồi. Cho $\varphi \in \operatorname{PSH}(\Omega)$, và cho $f$ là một hàm chỉnh hình trên $\Omega' = \{ z' \in \mathbb{C}^{n-1} : (z', 0) \in \Omega \}$ thỏa mãn
$$ I = \int_{\Omega'} \lvert f(z') \rvert^2 e^{-\varphi(z', 0)} \, d\lambda(z') < \infty . $$
Khi đó tồn tại $F \in \mathcal{O}(\Omega)$ sao cho $F(z', 0) = f(z')$ với mọi $z' \in \Omega'$ và
$$ \int_\Omega \lvert F \rvert^2 e^{-\varphi} \, d\lambda \le \frac{\pi}{c_D(0)^2} \int_{\Omega'} \lvert f(z') \rvert^2 e^{-\varphi(z', 0)} \, d\lambda(z') . $$ {#eq:otex-extension}
:::

Đây là **định lý Ohsawa-Takegoshi** [@ohsawatakegoshi1987] với hằng số của Błocki [@blocki2013]. Hằng số ban đầu lớn hơn. Bốn nhận xét sau giải thích phát biểu này.

1. Hằng số chỉ phụ thuộc vào $D$. Hằng số không phụ thuộc vào $n$, vào $\varphi$ hay vào hình dạng của $\Omega$. Với đĩa $D = D(0, R)$, hằng số là $\pi R^2$, và theo ví dụ của Mục 12.1, đây là số tốt nhất.
2. Tập $\Omega$ có thể không bị chặn theo các hướng của $z'$, và $\Omega$ và $\Omega'$ không nhất thiết liên thông. Nếu $\Omega'$ rỗng thì $F = 0$ là một thác triển.
3. Ta đặt $e^{-\varphi} = \infty$ tại các điểm có $\varphi = -\infty$, và $0 \cdot \infty = 0$. Nếu $\varphi = -\infty$ trên một thành phần của $\Omega'$ thì $I < \infty$ buộc $f = 0$ trên thành phần đó. Nếu $\varphi = -\infty$ trên một thành phần của $\Omega$ thì @eq:otex-extension buộc $F = 0$ trên thành phần đó.
4. Trường hợp $I = \infty$ được bỏ qua, vì khi đó mỗi thác triển đều thỏa mãn bất đẳng thức. Với $n \ge 2$, có một thác triển theo @thm:lvpb-hyperplane.

::: example ex:otex-ball (Từ một đĩa lên một hình cầu)
Cho $\Omega = B_2$ là hình cầu đơn vị trong $\mathbb{C}^2$ với các tọa độ $(z, w)$, và cho $\varphi = 0$ và $f = 1$ trên mặt cắt $w = 0$, là đĩa $\Delta$. Ở đây $D = \Delta$, và định lý bảo đảm có một thác triển với bình phương chuẩn không vượt quá $\pi \cdot \pi = \pi^2$.

Ta tìm được thác triển tốt nhất. Cho $F$ là một thác triển bất kỳ trong $A^2(B_2)$. Trung bình của $F$ theo các phép quay $w \mapsto e^{i\theta} w$ lại là một thác triển, và theo bất đẳng thức Cauchy-Schwarz, chuẩn của trung bình này không lớn hơn chuẩn của $F$. Trung bình này không thay đổi khi ta quay $w$, nên trong chuỗi lũy thừa của hàm này không có lũy thừa nào của $w$. Do đó trung bình này là $F(z, 0) = 1$. Thác triển tốt nhất là hằng số 1 với bình phương chuẩn $\lambda(B_2) = \frac{\pi^2}{2}$. Ở xa mặt cắt, hình cầu mỏng hơn $\Delta \times \Delta$, và đó là lý do có thừa số $\frac12$.
:::

::: check chk:otex-statement
1. Khi $n = 1$, $\varphi = 0$ và $f = 1$, @thm:otex-extension nói gì?
2. Cho $D = \Delta \setminus \{ \frac12 \}$ và $v \in \mathcal{G}_0$ trên $D$. Chỉ ra rằng $v(z) \le \log \lvert z \rvert$, bằng cách dùng hàm $v(z) + \varepsilon \log \frac{\lvert z - 1/2 \rvert}{2} - (1 - \varepsilon) \log \lvert z \rvert$.
3. Cho $\Omega \subseteq \mathbb{C}^{n-1} \times D(0, R)$, và giả sử có một $F$ thỏa mãn @eq:otex-extension. Hàm $F$ này có phải là hàm duy nhất như vậy không?
:::
