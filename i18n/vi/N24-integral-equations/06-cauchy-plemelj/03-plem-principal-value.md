---
title: "Giá trị chính"
source: content/N24-integral-equations/06-cauchy-plemelj/03-plem-principal-value.md
source_hash: "0ad22b61"
translator: agent
reviewed_by: ""
---

Cho $\varphi$ là một hàm trên $\Gamma$ và $t \in \Gamma$. Nói chung, hàm $\frac{\varphi(\tau)}{\tau - t}$ không khả tích ở gần $\tau = t$. Như trên đoạn thẳng, ta bỏ đi một phần nhỏ quanh $t$ và cho phần này co lại. Phần đó gồm các điểm cách $t$ một khoảng không vượt quá $\varepsilon$ (@fig:plem-principal).

::: definition def:plem-singular-operator (Giá trị chính và toán tử Cauchy kỳ dị) {lean="none: thư viện không có tích phân theo giá trị chính trên đường cong"}
Cho $\psi$ là một hàm trên $\Gamma \setminus \{t\}$ khả tích trên phần $|\tau - t| > \varepsilon$ với mỗi $\varepsilon > 0$. Giá trị chính của tích phân của $\psi$ là
$$ \operatorname{PV} \int_\Gamma \psi(\tau) \, d\tau = \lim_{\varepsilon \to 0} \int_{|\tau - t| > \varepsilon} \psi(\tau) \, d\tau , $$ {#eq:plem-principal}
nếu giới hạn này tồn tại. Với $\varphi \in C^\alpha(\Gamma)$, **toán tử Cauchy kỳ dị** $S$ là
$$ (S\varphi)(t) = \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau)}{\tau - t} \, d\tau , \qquad t \in \Gamma . $$ {#eq:plem-singular}
:::

Nếu hàm dưới dấu tích phân có hai điểm kỳ dị, chẳng hạn $t$ và $\tau_1$, thì ta bỏ đi một phần nhỏ quanh mỗi điểm.

::: figure fig:plem-principal {fig=n24-plem-principal width=0.72}
Để tính giá trị chính, ta bỏ đi phần của $\Gamma$ bên trong một đường tròn quanh $t$. Đầu bên trái và đầu bên phải của phần bỏ ra cách $t$ cùng một khoảng $\varepsilon$.
:::

Thừa số $\frac{1}{\pi i}$ làm cho các công thức đơn giản: ta sẽ tìm được $S1 = 1$ và $S^2 = I$. Công thức thứ nhất là một khẳng định trên đường cong. Tích phân của $\frac{d\tau}{\tau - z}$ trên $\Gamma$ bằng $2\pi i$ với $z$ ở miền trong và bằng 0 với $z$ ở miền ngoài. Với $z = t$ trên đường cong, giá trị chính là trung bình của hai số này, tức là $\pi i$. Mệnh đề tiếp theo cũng chứa một kết quả mà N5 không chứng minh: [[index-of-curve|chỉ số]] của $\Gamma$ đối với một điểm ở miền trong bằng 1.

::: proposition prop:plem-principal-value (Sự tồn tại của giá trị chính) {lean="none: thư viện không có tích phân theo giá trị chính và không có định lý đường cong Jordan"}
1. Chỉ số $n(\Gamma, z)$ thỏa mãn $n(\Gamma, z) = 1$ với $z \in D$ và $n(\Gamma, z) = 0$ với $z$ thuộc miền ngoài.
2. Ta có $S1 = 1$. Tổng quát hơn, cho $a, b \to 0$ là các số dương sao cho $\frac ab \to \kappa > 0$. Nếu ta bỏ đi các tham số nằm giữa $s - a$ và $s + b$, thay cho các điểm có $|\tau - t| \le \varepsilon$, trong đó $t = \gamma(s)$, thì
$$ \int \frac{d\tau}{\tau - t} \to \pi i + \log \kappa . $$ {#eq:plem-unequal}
3. Cho $\varphi \in C^\alpha(\Gamma)$ với $0 < \alpha \le 1$. Khi đó $(S\varphi)(t)$ tồn tại với mỗi $t \in \Gamma$, và
$$ (S\varphi)(t) = \varphi(t) + \frac{1}{\pi i} \int_\Gamma \frac{\varphi(\tau) - \varphi(t)}{\tau - t} \, d\tau , $$ {#eq:plem-subtracted}
trong đó tích phân hội tụ tuyệt đối. Với phần bỏ ra như trong phần 2, giới hạn của tích phân của $\frac{\varphi(\tau)}{\tau - t}$ là $\pi i \, (S\varphi)(t) + \varphi(t) \log \kappa$.
4. Các tích phân $\int_{|\tau - t| > \varepsilon} \frac{d\tau}{\tau - t}$ bị chặn bởi cùng một số với mọi $\varepsilon > 0$ và mọi $t \in \Gamma$.
:::

::: proof
*Phần 1.* Đặt $b_\rho(u) = \frac{\gamma'(s + u)}{\gamma(s + u) - z_\rho(s)} - \frac{1}{u - i\rho}$. Theo @lem:plem-comparison, $|b_\rho(u)| \le M$. Với $0 < |\rho| \le \rho_0$, chỉ số đối với $z_\rho(s)$ là
$$ \begin{aligned} & n(\Gamma, z_\rho(s)) = \frac{1}{2\pi i} \int_{-\pi}^\pi \frac{du}{u - i\rho} + \frac{1}{2\pi i} \int_{-\pi}^\pi b_\rho(u) \, du , \\ & \int_{-\pi}^\pi \frac{du}{u - i\rho} = \int_{-\pi}^\pi \frac{u + i\rho}{u^2 + \rho^2} \, du = 2i \arctan \frac{\pi}{\rho} . \end{aligned} $$ {#eq:plem-index-line}
Số hạng thứ nhất tiến tới $\frac12$ khi $\rho \to 0+$ và tiến tới $-\frac12$ khi $\rho \to 0-$. Với $u \ne 0$, ta có $b_\rho(u) \to b_0(u)$, nên theo @thm:mct-dominated, trong cả hai trường hợp, số hạng thứ hai tiến tới cùng một số $\beta = \frac{1}{2\pi i} \int_{-\pi}^\pi b_0(u) \, du$. Theo @thm:cint-index-integer, chỉ số là hằng số trên $D$, và bằng 0 trên miền ngoài. Với $\rho < 0$, các điểm thuộc miền ngoài, nên $-\frac12 + \beta = 0$. Do đó $\beta = \frac12$, và với $\rho > 0$, ta được chỉ số $\frac12 + \beta = 1$ trên $D$.

*Phần 2.* Khi bỏ đi các tham số nằm giữa $s - a$ và $s + b$, tích phân là
$$ \int_{-\pi}^{-a} \frac{du}{u} + \int_b^\pi \frac{du}{u} + \int_{-\pi}^{-a} b_0(u) \, du + \int_b^\pi b_0(u) \, du = \log \frac ab + \pi i + O(a + b) , $$ {#eq:plem-gap}
vì $\int_{-\pi}^\pi b_0 \, du = 2\pi i \beta = \pi i$. Điều này chứng minh @eq:plem-unequal. Còn phải chỉ ra rằng phần bỏ ra $|\tau - t| \le \varepsilon$ ứng với các tham số có $\frac ab \to 1$. Theo @eq:plem-taylor với $\rho = 0$, ta có $|\gamma(s + u) - \gamma(s)| = |\gamma'(s)| \, |u| \, (1 + O(u))$. Đạo hàm của $|\gamma(s + u) - \gamma(s)|^2$ theo $u$ là $2u |\gamma'(s)|^2 + O(u^2)$, nên đạo hàm này có cùng dấu với $u$ khi $0 < |u| \le u_1$, với cùng một số $u_1$ cho mọi $s$. Với $|u| \ge u_1$, khoảng cách ít nhất là $cu_1$. Vậy với $\varepsilon < cu_1$, phần bỏ ra là một khoảng từ $s - a$ đến $s + b$ với $|\gamma'(s)| \, a \, (1 + O(a)) = \varepsilon = |\gamma'(s)| \, b \, (1 + O(b))$. Do đó $\log \frac ab = O(\varepsilon)$, và giới hạn là $\pi i$.

*Phần 4.* Mọi cận trong phần 2 đúng với cùng các hằng số cho mọi $s$. Vậy tích phân bị chặn khi $\varepsilon < \varepsilon_1$, trong đó số $\varepsilon_1$ không phụ thuộc vào $t$. Với $\varepsilon \ge \varepsilon_1$, môđun của tích phân không vượt quá độ dài của $\Gamma$ chia cho $\varepsilon_1$.

*Phần 3.* Với mỗi phần bỏ ra,
$$ \int \frac{\varphi(\tau)}{\tau - t} \, d\tau = \varphi(t) \int \frac{d\tau}{\tau - t} + \int \frac{\varphi(\tau) - \varphi(t)}{\tau - t} \, d\tau . $$ {#eq:plem-split-value}
Hàm dưới dấu tích phân cuối cùng có môđun không vượt quá $\lVert \varphi \rVert_\alpha |\tau - t|^{\alpha - 1}$, nên tích phân cuối cùng hội tụ tuyệt đối trên cả $\Gamma$. Với tích phân thứ nhất, ta dùng phần 2.
:::

Công thức @eq:plem-subtracted cho thấy cách làm việc với $S$: tách giá trị $\varphi(t)$ ra khỏi mật độ. Phần còn lại là một tích phân thông thường.

::: example ex:plem-unequal-ellipse (Phần bỏ ra bằng nhau và không bằng nhau ở hai phía)
Cho $\Gamma$ là elip $\gamma(s) = 2 \cos s + i \sin s$ và $s = 1$. Một chương trình tính $\int \frac{d\tau}{\tau - t}$ khi bỏ đi các tham số từ $s - a$ đến $s + b$.

| $a$ | $b = a$ | $b = 2a$ |
| --- | --- | --- |
| 0.1 | $-0.04366 + 3.07751 i$ | $-0.75445 + 3.04740 i$ |
| 0.01 | $-0.00437 + 3.13519 i$ | $-0.69965 + 3.13201 i$ |
| 0.001 | $-0.00044 + 3.14095 i$ | $-0.69380 + 3.14063 i$ |

Các giới hạn là $\pi i$ và $\pi i - \log 2$, trong đó $\log 2 = 0.69315$.
:::

::: example ex:plem-pole (Mật độ có một cực điểm ở ngoài đường cong)
Cho $a \notin \Gamma$ và $\varphi(\tau) = \frac{1}{\tau - a}$. Với $\tau \ne t$, ta có
$$ \frac{1}{(\tau - a)(\tau - t)} = \frac{1}{t - a} \left( \frac{1}{\tau - t} - \frac{1}{\tau - a} \right) . $$
Ta lấy giá trị chính và chia cho $\pi i$. Số hạng thứ nhất cho $\frac{1}{t - a} \, S1 = \frac{1}{t - a}$, và từ đó ta trừ đi phần của số hạng thứ hai, là $\frac{2 n(\Gamma, a)}{t - a}$. Vậy
$$ S\varphi = -\varphi \quad \text{nếu } a \in D , \qquad S\varphi = \varphi \quad \text{nếu } a \text{ thuộc miền ngoài} . $$ {#eq:plem-pole}
Như vậy $S$ nhân một hàm như thế với 1 hoặc với $-1$. @sec:plem-involution chỉ ra những hàm nào có tính chất này.
:::

::: pitfall pit:plem-corner (Góc tại điểm đang xét)
Trong công thức $S1 = 1$, tiếp tuyến có vai trò quan trọng. Nếu $\Gamma$ có một điểm gãy tại $t$ với góc trong $\vartheta$, thì cung nhỏ quanh $t$ ở bên trong $D$ có góc $\vartheta$ chứ không phải $\pi$, và giá trị chính của $\int \frac{d\tau}{\tau - t}$ là $i\vartheta$. Khi đó phải sửa @eq:plem-subtracted tại $t$. Trong chương này không có điểm gãy.
:::

::: check chk:plem-principal-value
1. Cho $\Gamma$ là đường tròn đơn vị và $\varphi(\tau) = \tau$. Tính $S\varphi$ từ @eq:plem-subtracted.
2. Giá trị chính $\operatorname{PV} \int_\Gamma \frac{d\tau}{\tau - t}$ bằng bao nhiêu nếu ta chạy trên $\Gamma$ theo chiều âm?
3. Trong @eq:plem-unequal, cho $\kappa = 1$, nhưng giả sử $a - b$ có cỡ $a^2$. Giới hạn có thay đổi không?
:::
