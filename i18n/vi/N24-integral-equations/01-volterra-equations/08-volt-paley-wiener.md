---
title: "Định lý Paley-Wiener"
source: content/N24-integral-equations/01-volterra-equations/08-volt-paley-wiener.md
source_hash: "85653e71"
translator: agent
reviewed_by: ""
---

Cho $a$ khả tích trên toàn bộ nửa đường thẳng $(0, \infty)$. Nhân giải $r$ của $a$ thuộc $L^1_{\mathrm{loc}}$. Khi nào $r$ cũng khả tích trên $(0, \infty)$? Nếu $r$ khả tích, thì $u = g + r * g$ bị chặn với mỗi $g$ bị chặn. Khi đó ta gọi nhân là *ổn định*.

Điều quan trọng là $1 - \hat a$ bằng 0 ở đâu, như trong @ex:volt-exponential-kernel. Ta viết $L^1$ thay cho $L^1(0, \infty)$. Biến đổi $\hat a(z)$ tồn tại trên nửa mặt phẳng đóng $\operatorname{Re} z \ge 0$.

::: lemma lem:volt-half-plane (Biến đổi trên nửa mặt phẳng) {lean="none: Mathlib không có biến đổi Laplace trên một nửa mặt phẳng"}
Cho $a \in L^1$. Khi đó $|\hat a(z)| \le \lVert a \rVert_1$ với $\operatorname{Re} z \ge 0$. Hàm $\hat a$ liên tục trên $\operatorname{Re} z \ge 0$ và chỉnh hình với $\operatorname{Re} z > 0$, và $\hat a(z) \to 0$ khi $|z| \to \infty$ trong $\operatorname{Re} z \ge 0$.
:::

::: proof
Với $\operatorname{Re} z \ge 0$ và $t > 0$, ta có $|e^{-zt}| \le 1$. Từ đó suy ra cận, và định lý hội tụ bị trội cho tính liên tục. Tích phân của $\hat a$ trên biên của một tam giác đóng trong $\operatorname{Re} z > 0$ bằng 0 theo định lý Fubini, vì $z \mapsto e^{-zt}$ là hàm nguyên. Vậy $\hat a$ chỉnh hình trong nửa mặt phẳng mở này theo định lý Morera (@thm:cif-morera).

Đối với giới hạn, trước hết cho $a = \mathbf{1}_{(b, c)}$. Khi đó $\hat a(z) = \frac{e^{-bz} - e^{-cz}}{z}$, và $|\hat a(z)| \le \frac{2}{|z|}$. Vậy giới hạn bằng 0 với mỗi hàm bậc thang. Với $a \in L^1$ và $\varepsilon > 0$, có một hàm bậc thang $b$ thỏa mãn $\lVert a - b \rVert_1 < \varepsilon$ (@thm:lsp-dense). Khi đó $|\hat a(z)| < \varepsilon + |\hat b(z)| < 2\varepsilon$ nếu $|z|$ đủ lớn.
:::

## Một đại số cho nửa đường thẳng

Phương trình $r = a + a * r$ sẽ có nghĩa là $(1 - a) * (1 + r) = 1$, nếu $L^1$ có một phần tử đơn vị đối với tích chập. Không gian này không có phần tử đơn vị, nên ta thêm vào một phần tử như vậy.

Gọi $\mathcal{A}$ là tập các tổng hình thức $\alpha \delta + f$ với $\alpha \in \mathbb{C}$ và $f \in L^1$. Chuẩn là $\lVert \alpha\delta + f \rVert = |\alpha| + \lVert f \rVert_1$, và tích là
$$ (\alpha \delta + f)(\beta \delta + g) = \alpha\beta \, \delta + (\alpha g + \beta f + f * g) . $$ {#eq:volt-algebra}
Không gian này đầy đủ, và $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$. Vậy $\mathcal{A} = \mathbb{C}\delta \oplus L^1(0, \infty)$ là một [[banach-algebra|đại số Banach]] giao hoán với phần tử đơn vị $\delta$, theo nghĩa của @def:gelf-banach-algebra. Theo @prop:gelf-maximal, một phần tử khả nghịch khi và chỉ khi không có đặc trưng nào bằng 0 tại phần tử đó. Vậy ta cần tất cả các đặc trưng.

::: lemma lem:volt-characters (Các đặc trưng của đại số) {lean="none: Mathlib không có đại số này"}
Các đặc trưng của $\mathcal{A} = \mathbb{C}\delta \oplus L^1(0, \infty)$ là ánh xạ $\varphi_\infty(\alpha\delta + f) = \alpha$ và các ánh xạ
$$ \varphi_z(\alpha\delta + f) = \alpha + \hat f(z) , \qquad \operatorname{Re} z \ge 0 . $$ {#eq:volt-characters}
Các ánh xạ này đôi một khác nhau.
:::

::: proof
Các ánh xạ này tuyến tính, bằng 1 tại $\delta$, và bảo toàn tích @eq:volt-algebra theo @eq:volt-laplace-product. Với $f = e^{-t}$, giá trị $\hat f(z) = \frac{1}{1 + z}$ khác 0, và các $z$ khác nhau cho các giá trị khác nhau. Vậy các ánh xạ này là các đặc trưng khác nhau.

Bây giờ cho $\varphi$ là một đặc trưng. Theo @lem:gelf-character-norm, $\varphi(\delta) = 1$ và $|\varphi(x)| \le \lVert x \rVert$. Nếu $\varphi = 0$ trên $L^1$, thì $\varphi = \varphi_\infty$. Trong trường hợp ngược lại, cố định $f \in L^1$ với $\varphi(f) \ne 0$.

*Bước 1: một hàm $\chi$.* Với $h \ge 0$, đặt $f_h(t) = f(t - h)$ khi $t > h$ và $f_h(t) = 0$ khi $t \le h$. Các biến đổi Laplace cho thấy $f_h * g = f * g_h$ với $g \in L^1$, vì cả hai vế có cùng biến đổi $e^{-hz} \hat f(z) \hat g(z)$. Vậy $\varphi(f_h) \varphi(g) = \varphi(f) \varphi(g_h)$. Với $\chi(h) = \varphi(f_h) / \varphi(f)$, đẳng thức này trở thành
$$ \varphi(g_h) = \chi(h) \, \varphi(g) \qquad (g \in L^1, \ h \ge 0) . $$
Lấy $g = f_{h'}$ để được $\chi(h + h') = \chi(h) \chi(h')$. Ngoài ra $\chi(0) = 1$, và $\chi$ liên tục vì $h \mapsto f_h$ là một ánh xạ liên tục vào $L^1$ (@prop:lsp-translation). Cuối cùng, $|\chi(h)| \le C = \lVert f \rVert_1 / |\varphi(f)|$ với mọi $h$. Vậy $|\chi(h)|^n = |\chi(nh)| \le C$ với mọi $n$, và $|\chi(h)| \le 1$.

*Bước 2: $\chi$ là một hàm mũ.* Chọn $c > 0$ sao cho $J = \int_0^c \chi(x) \, dx \ne 0$. Có thể chọn như vậy vì $\chi(0) = 1$ và $\chi$ liên tục. Khi đó $\chi(h) J = \int_0^c \chi(h + x) \, dx = \int_h^{h + c} \chi(x) \, dx$. Vế phải có đạo hàm liên tục theo $h$, nên $\chi$ cũng vậy. Lấy đạo hàm của $\chi(h + h') = \chi(h) \chi(h')$ theo $h'$ tại $h' = 0$. Ta được $\chi' = \chi'(0) \chi$, nên $\chi(h) = e^{-zh}$ với $z = -\chi'(0)$. Vì $|\chi| \le 1$, ta có $\operatorname{Re} z \ge 0$.

*Bước 3: $\varphi = \varphi_z$.* Ta chỉ ra rằng với mỗi $g \in L^1$
$$ \varphi(f * g) = \varphi(f) \int_0^\infty g(h) \, \chi(h) \, dh . $$ {#eq:volt-character-integral}
Cả hai vế đều liên tục theo $g$ đối với chuẩn của $L^1$, và cả hai đều tuyến tính. Vậy theo @thm:lsp-dense, ta có thể lấy $g = \mathbf{1}_{(b, c)}$. Chia $(b, c)$ thành $N$ khoảng $I_j$ có độ dài $\eta = \frac{c - b}{N}$, với các đầu mút trái $h_j$. Khi đó $(f * g)(t) = \int_b^c f_h(t) \, dh$, và theo định lý Tonelli
$$ \Big\lVert f * g - \sum_{j=1}^N \eta \, f_{h_j} \Big\rVert_1 \le \sum_{j=1}^N \int_{I_j} \lVert f_h - f_{h_j} \rVert_1 \, dh \le (c - b) \sup_{0 \le h \le \eta} \lVert f_h - f \rVert_1 . $$
Vế phải tiến tới 0 khi $N \to \infty$. Áp dụng $\varphi$: các số $\sum_j \eta \, \varphi(f) \chi(h_j)$ tiến tới $\varphi(f * g)$. Các số này là các tổng Riemann, và chúng tiến tới $\varphi(f) \int_b^c \chi$. Vậy @eq:volt-character-integral được chứng minh. Vế trái của đẳng thức này là $\varphi(f) \varphi(g)$. Chia cho $\varphi(f)$ để được $\varphi(g) = \int_0^\infty g(h) e^{-zh} \, dh = \hat g(z)$.
:::

Theo @lem:volt-half-plane, $\varphi_z(x) \to \varphi_\infty(x)$ khi $|z| \to \infty$.

## Định lý

::: theorem thm:volt-paley-wiener (Paley và Wiener) {lean="none: Mathlib không có định lý này"}
Cho $a \in L^1(0, \infty)$, và cho $r \in L^1_{\mathrm{loc}}$ là nhân giải của $a$. Khi đó $r \in L^1(0, \infty)$ khi và chỉ khi
$$ 1 - \hat a(z) \ne 0 \quad \text{với mọi } z \in \mathbb{C} \text{ sao cho } \operatorname{Re} z \ge 0 . $$ {#eq:volt-pw-condition}
Trong trường hợp này $\hat r = \dfrac{\hat a}{1 - \hat a}$ với $\operatorname{Re} z \ge 0$.
:::

::: proof
Kế hoạch có bốn bước.

1. Nếu $r$ khả tích, biến đổi phương trình $r = a + a * r$ và thấy rằng $1 - \hat a$ có nghịch đảo.
2. Nếu $1 - \hat a$ không có không điểm nào, thì mọi đặc trưng của $\mathcal{A}$ đều khác 0 tại $\delta - a$.
3. Vậy $\delta - a$ có nghịch đảo trong $\mathcal{A}$, và nghịch đảo đó là $\delta + b$ với $b \in L^1$.
4. Hàm $b$ là nghiệm của phương trình của nhân giải, do đó $b = r$.

*Bước 1.* Cho $r \in L^1$. Theo @eq:volt-laplace-product, $\hat r = \hat a + \hat a \hat r$ với $\operatorname{Re} z \ge 0$. Vậy $(1 - \hat a)(1 + \hat r) = 1 + \hat r - \hat a - \hat a \hat r = 1$, và $1 - \hat a(z) \ne 0$. Từ đó cũng suy ra công thức cho $\hat r$.

*Bước 2.* Giả sử @eq:volt-pw-condition đúng, và đặt $x = \delta - a \in \mathcal{A}$. Theo @lem:volt-characters, các giá trị của các đặc trưng tại $x$ là $\varphi_\infty(x) = 1$ và $\varphi_z(x) = 1 - \hat a(z)$ với $\operatorname{Re} z \ge 0$. Không có giá trị nào trong số này bằng 0.

*Bước 3.* Theo @prop:gelf-maximal, $x$ khả nghịch. Gọi $y = \beta\delta + b$ là nghịch đảo của $x$, với $b \in L^1$. Khi đó $1 = \varphi_\infty(xy) = \beta$.

*Bước 4.* Phương trình $(\delta - a)(\delta + b) = \delta$ nói rằng $b - a - a * b = 0$. Vậy $b = a + a * b$. Theo @prop:volt-convolution-resolvent, phương trình này chỉ có một nghiệm trong $L^1_{\mathrm{loc}}$, nên $r = b \in L^1$.
:::

Đây là **định lý Paley-Wiener về phương trình Volterra**. Trên đường thẳng $\operatorname{Re} z = 0$, hàm $\hat a$ chỉ liên tục, và ta cần điều kiện cả trên đường thẳng này. Tại vô cùng không cần điều kiện nào, vì $1 - \hat a \to 1$. Chứng minh không cho cận nào của $\lVert r \rVert_1$, vì @prop:gelf-maximal không xây dựng phần tử nghịch đảo.

::: corollary cor:volt-bounded (Nghiệm bị chặn) {lean="none: Mathlib không có định lý Paley-Wiener"}
Cho $a \in L^1(0, \infty)$ thỏa mãn @eq:volt-pw-condition, và cho $u = g + a * u$ với một hàm đo được bị chặn $g$. Khi đó $|u(t)| \le (1 + \lVert r \rVert_1) \sup |g|$ với hầu khắp $t$. Nếu $g(t) \to 0$ khi $t \to \infty$, thì hàm $u = g + r * g$ tiến tới 0.
:::

::: proof
Cận suy ra từ $u = g + r * g$ và $|(r * g)(t)| \le \lVert r \rVert_1 \sup |g|$. Cho $g(t) \to 0$. Với $s$ cố định, các số $g(t - s) \mathbf{1}_{\{s < t\}}$ tiến tới 0 khi $t \to \infty$. Vậy $(r * g)(t) = \int_0^\infty r(s) \, g(t - s) \mathbf{1}_{\{s < t\}} \, ds \to 0$ theo định lý hội tụ bị trội với cận $|r(s)| \sup |g|$.
:::

::: pitfall pit:volt-closed-half-plane (Các không điểm trên trục ảo cũng được tính)
Đặt $a(t) = e^{-t}$. Khi đó $1 - \hat a(z) = \frac{z}{1 + z}$, và không điểm duy nhất là $z = 0$, nằm trên biên. Ở đây $r = 1$, và với $g = 1$, nghiệm $u(t) = 1 + t$ không bị chặn.
:::

## Làm thế nào để thấy các không điểm

Thường không giải được phương trình $\hat a(z) = 1$ bằng tay. Khi đó hãy vẽ đường cong đóng $\hat a(iy)$ khi $y$ chạy từ $+\infty$ đến $-\infty$. Đường cong bắt đầu và kết thúc tại 0, như trong @fig:volt-half-plane. Nếu đường cong không đi qua điểm 1, thì số các không điểm của $1 - \hat a$ với $\operatorname{Re} z > 0$, kể cả bội, là số vòng quấn của đường cong quanh 1.

Đó là nguyên lý acgumen (@thm:argp-argument-principle) cho $1 - \hat a$ trên một nửa đĩa lớn, trong đó $1 - \hat a$ gần 1 trên cung tròn. Ta dịch nửa đĩa sang phải một chút, để $\hat a$ chỉnh hình trên biên của nó, và dùng tính liên tục của $\hat a$. Vậy nhân ổn định khi và chỉ khi đường cong không đi qua điểm 1 và cũng không quấn quanh điểm này.

::: figure fig:volt-half-plane {fig=n24-volt-half-plane width=1}
Các đường cong $\hat a(iy)$, $y \in \mathbb{R}$, của các nhân $a(t) = -\frac c2 t^2 e^{-t}$, và điểm 1. (a) Với $c = 4$, vòng nhỏ kết thúc tại $\frac12$. Đường cong không quấn quanh 1. (b) Với $c = 16$, vòng nhỏ kết thúc tại 2, và đường cong quấn quanh 1 hai lần. Phần của đường cong ở gần $-16$ nằm ngoài hình vẽ.
:::

::: example ex:volt-feedback (Một sự điều chỉnh đến muộn)
Đặt $a(t) = -\frac c2 t^2 e^{-t}$ với $c > 0$. Trong phương trình $u = 1 + a * u$, các giá trị trong quá khứ của $u$ kìm $u$ xuống, và mạnh nhất là sau 2 đơn vị thời gian. Ở đây $\hat a(z) = -\frac{c}{(1 + z)^3}$. Vậy $\hat a(z) = 1$ nghĩa là $(1 + z)^3 = -c$, và các không điểm là $z = -1 + c^{1/3} w$ với $w^3 = -1$. Ở đây $\hat a$ được hiểu là công thức này, kể cả ở những chỗ mà tích phân không hội tụ. Phần thực lớn nhất là $-1 + \frac12 c^{1/3}$, ứng với $w = e^{\pm i\pi/3}$. Số này âm khi và chỉ khi $c < 8$.

Với $c = 4$, số này là $-0.206$. Nghiệm có các dao động nhỏ dần, và nghiệm tiến tới $\frac{1}{1 + c} = \frac15$ theo @exr:volt-limit. Với $c = 16$, số này là $0.260$, và các dao động lớn dần.

| $t$ | 2 | 5 | 10 | 20 | 30 |
| --- | --- | --- | --- | --- | --- |
| $u(t)$, $c = 4$ | $-0.0431$ | $0.4705$ | $0.2845$ | $0.1985$ | $0.1985$ |
| $u(t)$, $c = 16$ | $-0.8200$ | $-1.2592$ | $-8.5781$ | $101.9982$ | $-1140.6459$ |

Vậy một nhân âm có thể làm cho nghiệm không ổn định, nếu sự điều chỉnh đến muộn và mạnh.
:::

::: check chk:volt-paley-wiener
1. Với những $\lambda$ thực nào thì nhân $a(t) = \lambda t e^{-t}$ ổn định?
2. Cho $a \in L^1$ là hàm thực với $\int_0^\infty a(t) \, dt > 1$. Chỉ ra rằng $1 - \hat a$ có một không điểm $z > 0$ trên trục thực.
3. Chứng minh của @lem:volt-characters thay đổi thế nào đối với đại số $\mathbb{C}\delta \oplus L^1(\mathbb{R})$? Danh sách các đặc trưng của đại số này là gì?
:::
