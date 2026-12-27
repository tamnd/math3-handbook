---
title: "Lời giải"
source: content/N15-several-complex-variables/02-hartogs-extension/solutions.md
source_hash: "9f7095ac"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hart-opening
1. Tại mọi điểm có $z = w$ hoặc $z = -w$. Đó là hai đường thẳng đi qua gốc tọa độ.
2. Ta có $a_0(z) = \frac{\sin z}{z}$, và $a_k = 0$ với $k \ge 1$, vì $f$ không phụ thuộc vào $w$. Khi $z \to 0$, ta được $a_0(z) \to 1$.
3. Tích phân ứng với $z = 0$ cần các giá trị của $f$ trên đường tròn $z = 0$, $\lvert \zeta \rvert = \frac12$. Đường tròn này là tập con của đường thẳng bị bỏ đi, nên $f$ không có giá trị nào trên đó. Điều này cũng đúng với mọi đường tròn khác trong đường thẳng này.
:::

::: answer chk:hart-figure
1. Thể tích còn thiếu là $\pi^2 (1 - a^2) a^2$. Với $t = a^2$, hàm $t (1 - t)$ lớn nhất tại $t = \frac12$. Vậy $a = \frac{1}{\sqrt2}$, và một phần tư của thể tích $\pi^2$ bị thiếu.
2. Hình Hartogs còn chứa các điểm $(\frac34, w)$ với $b < \lvert w \rvert < 1$. Hàm không chỉnh hình tại các điểm này, nên định lý không nói gì về hàm này.
3. Với $\lvert w \rvert < c$, tích phân của $\frac{z}{\zeta (\zeta - w)}$ trên đường tròn bằng 0. Với $w \ne 0$, các thặng dư tại 0 và tại $w$ là $- \frac zw$ và $\frac zw$, còn với $w = 0$, hàm $\frac{z}{\zeta^2}$ có thặng dư 0. Phần $\zeta^2$ cho ta $w^2$. Vậy tích phân là $w^2$. Hàm này không phải là một thác triển của $f$, vì $\frac zw$ khác 0 với $z \ne 0$.
:::

::: answer chk:hart-reinhardt
1. Câu trả lời là “không”. Điểm $(2, 0)$ thuộc tập này, còn điểm $(-2, 0)$ thì không.
2. Ta có $c_{(-1, 0)} = 1$ và $c_{(1, 1)} = 1$, và mọi hệ số còn lại bằng 0. Miền này không chứa điểm nào có $z = 0$.
3. Chuỗi này là $\sum_k (zw)^k$. Chuỗi hội tụ khi và chỉ khi $\lvert zw \rvert < 1$, và tập này mở. Vậy $G = \{ \lvert zw \rvert < 1 \}$, và $\log \lvert G \rvert$ là nửa mặt phẳng $s + t < 0$.
:::

::: answer chk:hart-pompeiu
1. Ta có $\frac{\partial f}{\partial \bar\zeta} = \zeta$. Số hạng thứ nhất là $\frac{1}{2\pi i} \int_{\lvert \zeta \rvert = 1} \frac{d\zeta}{\zeta} = 1$. Số hạng thứ hai là $- \frac1\pi \int_\Delta 1 \, d\lambda = -1$. Tổng là $0 = f(0)$.
2. Đó là tất cả các hàm $v = u + h$ với $h$ là một hàm nguyên, và không có hàm nào khác. Hiệu $v - u$ có đạo hàm $\bar\partial$ bằng 0 và thuộc lớp $C^1$, nên là một hàm nguyên.
3. Hàm $\varphi$ là một nghiệm có giá compact đối với $f$ này. Vậy @cor:hart-moments nói rằng mọi mômen đều bằng 0.
:::

::: answer chk:hart-compact
1. Câu trả lời là “có”, vì $\varphi$ chỉ phụ thuộc vào $w$ và $d\bar w \wedge d\bar w = 0$. Hệ số $\varphi(w)$ không phụ thuộc vào $z$. Vậy với $\varphi \ne 0$, dạng này không có giá compact trên $\mathbb{C}^2$.
2. Đó là bước $\bar\partial_j f_n = \bar\partial_n f_j$ với $j < n$. Không có điều kiện này, $u$ vẫn thuộc lớp $C^k$, ta vẫn có $\bar\partial_n u = f_n$, và $u(z', \cdot) = 0$ khi $\lvert z' \rvert$ lớn. Nhưng các phương trình khác có thể sai.
3. Câu trả lời là “có”. Trong @ex:hart-shell-form, lỗ $\lvert (z, w) \rvert < 1$ là tập con của giá của $u = \chi$ và không phải là tập con của giá của $f$. Chứng minh cho thấy giá của $u$ là tập con của hợp của $\operatorname{supp} f$ và các thành phần bị chặn của phần bù.
:::

::: answer chk:hart-extension
1. Câu trả lời thứ nhất là “có”. Mọi điểm có $w \ne 0$ tạo thành một tập liên thông, và mỗi điểm $(z, 0)$ với $\frac12 < \lvert z \rvert < 1$ được nối với tập này bằng một đoạn thẳng ngắn theo hướng của $w$. Hàm $\frac1w$ không chỉnh hình trên $\Omega \setminus K$, vì tập này chứa các điểm có $w = 0$. Vậy không có mâu thuẫn.
2. Ở cuối phần “Hàm $F$ là một thác triển của $f$”: đẳng thức $F = f$ chỉ được biết trên $V \cap \Omega$, và định lý đồng nhất mở rộng đẳng thức này ra toàn bộ $\Omega \setminus K$. Tính liên thông được dùng một lần nữa để chỉ ra rằng $\Omega$ liên thông.
3. Khi đó $F = f$ trên $\Omega$, vì thác triển là duy nhất. Theo @eq:hart-correction, $u = f - (1 - \chi) f = \chi f$ trên $\Omega$.
:::

::: answer chk:hart-removable
1. Câu trả lời là “có”, theo @cor:hart-connected với $g = zw$ trên miền $B_2$.
2. Câu trả lời là “có”. Một hàm liên tục bị chặn ở gần mỗi điểm, nên @thm:hart-riemann cho ta một thác triển $F \in \mathcal{O}(\Omega)$ của hạn chế của $f$ trên $\Omega \setminus Z$. Các hàm $F$ và $f$ liên tục trên $\Omega$ và trùng nhau trên tập trù mật $\Omega \setminus Z$. Vậy $f = F$.
3. Lấy $f = 1$ với $\operatorname{Im} z > 0$ và $f = 0$ với $\operatorname{Im} z < 0$. Tập này không phải là tập không điểm của một hàm chỉnh hình. Bước không còn đúng là bước chọn đường tròn: trong một đường thẳng không phải là tập con của tập này, mỗi đường tròn nhỏ có tâm $a$ đều cắt tập này.
:::

::: answer chk:hart-dolbeault
1. Kiểu của dạng là $(p, q + 1)$ với $q + 1 \le 1$. Vậy $q = 0$, và $p = 0$ hoặc $p = 1$. Viết $f = g \, d\bar z$ hoặc $f = g \, d\bar z \wedge dz$, và gọi $G$ là biến đổi @eq:hart-transform của $\psi g$ với một hàm cắt $\psi$. Khi đó $u = G$ hoặc $u = G \, dz$ là nghiệm của phương trình.
2. Vi phân cuối cùng là $d\bar w$, và $f = d\bar w \wedge (- \bar w \, d\bar z)$, nên $g = - \bar w \, d\bar z$ và $h = 0$. Đối với hệ số, ta cần $G$ sao cho $\frac{\partial G}{\partial \bar w} = - \bar w$. Lấy $u = - \frac12 \bar w^2 \, d\bar z$. Khi đó $\bar\partial u = - \bar w \, d\bar w \wedge d\bar z = \bar w \, d\bar z \wedge d\bar w = f$. Phép biến đổi sẽ cho ta một $G$ khác, sai khác một hàm chỉnh hình theo $w$.
3. Mỗi $v_m$ là một trong nhiều nghiệm. Hai nghiệm sai khác nhau một dạng có $\bar\partial$ bằng 0, và dạng này có thể lớn. Vậy dãy các $v_m$ không nhất thiết hội tụ.
:::

::: answer chk:hart-punctured
1. Tại $(1, 0)$, ta có $f = d\bar w$, và tại $(0, 1)$, ta có $f = - d\bar z$.
2. Cả hai dạng đều khớp. Theo @eq:hart-first, $zf = \bar\partial (\bar w / N)$. Hàm $zw$ chỉnh hình, nên $z^2 w f = \bar\partial (z w \bar w / N)$.
3. Câu trả lời là “có”. Trên tập này, $z \ne 0$, nên $u = \frac{\bar w}{zN}$ là một nghiệm, theo @eq:hart-first.
:::

## Bài tập

::: solution exr:hart-four-sets
Đặt $s = \log \lvert z \rvert$ và $t = \log \lvert w \rvert$.

1. Hình ảnh là một tam giác. Tập các lôgarit là $e^s + e^t < 1$. Hàm $e^s + e^t$ lồi, nên tập này lồi.
2. Tập các lôgarit là $e^{s/2} + e^{t/2} < 1$, và tập này lồi vì cùng lý do đó. Hình ảnh trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$ không lồi: đường cong biên cong về phía gốc tọa độ.
3. Tập các lôgarit là $s < t < 0$. Tập này lồi.
4. Tập các lôgarit được cho bởi $s, t < 0$ và bởi $s < - \log 2$ hoặc $t < - \log 2$. Tập này chứa $(-0.1, -1)$ và $(-1, -0.1)$, nhưng không chứa trung điểm $(-0.55, -0.55)$, vì $\log 2 > 0.69$. Vậy tập này không lồi.

Các tập 1, 2 và 3 lồi lôgarit, còn tập 4 thì không.
:::

::: solution exr:hart-double-power
Chuỗi này là $\sum_k (z w^2)^k$. Chuỗi hội tụ khi và chỉ khi $\lvert z \rvert \lvert w \rvert^2 < 1$. Tập này mở, nên là miền hội tụ. Trong mặt phẳng lôgarit, miền này là nửa mặt phẳng $s + 2t < 0$.

Tổng là $\frac{1}{1 - z w^2}$. Tại một điểm biên, $\lvert z w^2 \rvert = 1$. Nếu $z w^2 \ne 1$, thì công thức xác định một hàm chỉnh hình ở gần điểm đó, và đó là thác triển. Nếu $z w^2 = 1$, thì tổng không bị chặn ở gần điểm đó, và không có thác triển.
:::

::: solution exr:hart-segment
*Phần 1.* Cho $p$ và $q$ là hai điểm của $B \setminus K$, và gọi $L$ là đường thẳng thực chứa $K$. Nếu một đoạn thẳng từ $p$ đến một điểm $m$ cắt $K$, thì $m$ thuộc mặt phẳng thực đi qua $p$ và $L$ (hoặc thuộc $L$, nếu $p \in L$). Điều này cũng đúng với $q$. Hình cầu là một tập mở có số chiều thực $2n \ge 4$, nên hai mặt phẳng không phủ được hình cầu. Chọn $m \in B$ ở ngoài cả hai mặt phẳng. Hai đoạn thẳng từ $p$ đến $m$ và từ $m$ đến $q$ là tập con của $B$ và tránh $K$. Vậy $B \setminus K$ liên thông. Đoạn thẳng $K$ compact, và @thm:hart-extension cho ta thác triển.

*Phần 2.* Tập $K$ đóng trong $B_2$ và không chứa tập mở nào ngoài tập rỗng. Vậy chỉ cần thác triển $f$ ở gần mỗi điểm $a = (0, x) \in K$: ở nơi hai trong số các lân cận cắt nhau, các thác triển trùng nhau trên một tập trù mật.

Chọn $\delta > 0$ sao cho song đĩa $P = \{ \lvert z \rvert < \delta , \lvert w - x \rvert < \delta \}$ là tập con của $B_2$. Bây giờ $z$ là biến trong đĩa, và $w$ đóng vai trò của $z'$. Đặt $D = \{ \lvert w - x \rvert < \delta \}$, gọi $D_0$ là phần của $D$ có $\operatorname{Im} w \ne 0$, và lấy $b = 0$, $R = \delta$. Tập $H$ của @thm:hart-figure gồm mọi điểm của $P$ có $\operatorname{Im} w \ne 0$ hoặc $z \ne 0$. Đó là $P \setminus K$. Vậy $f$ thác triển được lên $P$.
:::

::: solution exr:hart-radial
Cho $z \ne 0$. Dùng tọa độ cực $\zeta = s e^{i\theta}$ (@thm:cvar-polar), ta có
$$ u(z) = \frac1\pi \int_0^\infty \varphi(s) \, s \int_0^{2\pi} \frac{d\theta}{z - s e^{i\theta}} \, ds . $$
Nếu $s < \lvert z \rvert$, thì $\zeta \mapsto \frac{1}{z - \zeta}$ chỉnh hình ở gần đĩa $\lvert \zeta \rvert \le s$. Theo @prop:cif-mean-value, tích phân bên trong là $\frac{2\pi}{z}$. Nếu $s > \lvert z \rvert$, thì
$$ \frac{1}{z - \zeta} = - \sum_{k \ge 0} \frac{z^k}{\zeta^{k+1}} $$
và chuỗi hội tụ đều trên $\lvert \zeta \rvert = s$. Tích phân của $e^{-i(k+1)\theta}$ bằng 0 với mỗi $k \ge 0$, nên tích phân bên trong bằng 0. Riêng một giá trị $s = \lvert z \rvert$ không ảnh hưởng đến tích phân. Từ đó ta được $u(z) = \frac2z \int_0^{\lvert z \rvert} \varphi(s) \, s \, ds$.

Phép tính này chỉ cần $\varphi$ bị chặn và đo được, nên cũng đúng với hàm $\varphi = 1$ trên $[0, 1)$ và bằng 0 sau đó. Với $\lvert z \rvert \le 1$, phép tính cho ta $\frac2z \cdot \frac{\lvert z \rvert^2}{2} = \bar z$, và với $\lvert z \rvert > 1$, phép tính cho ta $\frac2z \cdot \frac12 = \frac1z$. Đó là @ex:hart-disc.
:::

::: solution exr:hart-zeros-compact
Giả sử $Z$ compact. Khi đó $Z \ne \mathbb{C}^n$, nên $f$ không đồng nhất bằng 0, và $\mathbb{C}^n \setminus Z$ liên thông, theo @cor:hart-connected. Hàm $\frac1f$ chỉnh hình trên tập này. Theo @thm:hart-extension với $\Omega = \mathbb{C}^n$ và $K = Z$, hàm này có một thác triển $F \in \mathcal{O}(\mathbb{C}^n)$. Ta có $F f = 1$ trên $\mathbb{C}^n \setminus Z$, và theo @thm:hsev-identity, trên cả $\mathbb{C}^n$. Nhưng tại một điểm của $Z$, tích này bằng 0. Vậy $Z$ không compact.
:::

::: solution exr:hart-root-bound
Hàm $zf$ chỉnh hình với $z \ne 0$, và $\lvert zf \rvert \le \lvert z \rvert^{1/2} \le 1$. Theo @thm:hart-riemann, hàm này có một thác triển $h \in \mathcal{O}(\Delta^2)$. Từ $\lvert h(z, w) \rvert \le \lvert z \rvert^{1/2}$, ta được $h(0, w) = 0$ với mọi $w$.

Gọi $h = \sum c_{jk} z^j w^k$ là chuỗi Taylor trên $\Delta^2$. Khi đó $c_{0k} = 0$ với mọi $k$. Chuỗi $\sum_{j \ge 1} c_{jk} z^{j-1} w^k$ hội tụ tuyệt đối tại mỗi điểm của $\Delta^2$ có $z \ne 0$, nên theo @lem:hart-abel, chuỗi hội tụ trên toàn bộ $\Delta^2$ tới một hàm chỉnh hình $F$. Với $z \ne 0$, ta có $F = \frac hz = f$.

Cố định $w \in \Delta$ và $0 < r < 1$. Theo nguyên lý cực đại cho $F(\cdot, w)$ trên $\lvert z \rvert \le r$, ta có $\lvert F(z, w) \rvert \le r^{-1/2}$ với $\lvert z \rvert \le r$. Cho $r \to 1$. Từ đó ta được $\lvert F \rvert \le 1$ trên $\Delta^2$.
:::

::: solution exr:hart-values
Vì $F = f$ trên $S$, mỗi giá trị của $f$ là một giá trị của $F$. Cho $c$ là một số mà $f$ không nhận làm giá trị trên $S$. Khi đó $\frac{1}{f - c} \in \mathcal{O}(S)$, và theo @cor:hart-isolated, hàm này có một thác triển $g \in \mathcal{O}(B(0, R))$. Ta có $g \cdot (F - c) = 1$ trên $S$, và theo @thm:hsev-identity, trên cả hình cầu. Vậy $F$ cũng không nhận giá trị $c$.

Với $n = 1$, cho $f(z) = z$ trên hình vành khăn $r < \lvert z \rvert < R$. Thác triển $F(z) = z$ nhận giá trị 0, còn $f$ thì không.
:::

::: solution exr:hart-triangle
Tập $\lvert T \rvert$ được cho bởi $0 \le \rho_1 < \rho_2 < 1$, và tập này lồi. Vậy $T$ liên thông, và là một miền Reinhardt.

1. Câu trả lời là: khi và chỉ khi $j < 0$. Miền $T$ chứa các điểm có $z = 0$, nên $c_{jk} = 0$ với $j < 0$, theo phần 2 của @thm:hart-laurent. Với $j \ge 0$ và mỗi $k \in \mathbb{Z}$, hàm $z^j w^k$ chỉnh hình trên $T$, vì $w \ne 0$ trên $T$, và hệ số của hàm này là 1.
2. Cho $\lvert f \rvert \le M$. Với $j \ge 0$, lấy @eq:hart-laurent với các bán kính $\frac{\rho}{2}$ và $\rho$, trong đó $0 < \rho < 1$. Ta được
$$ \lvert c_{jk} \rvert \le M \Bigl( \frac\rho2 \Bigr)^{-j} \rho^{-k} = 2^j M \rho^{-(j + k)} . $$
Với $j + k < 0$, vế phải tiến tới 0 khi $\rho \to 0$. Vậy $c_{jk} = 0$.
3. Trên $T$, ta có $\lvert \frac{z^2}{w} \rvert = \lvert z \rvert \frac{\lvert z \rvert}{\lvert w \rvert} \le \lvert z \rvert$. Vậy hàm này có giá trị tuyệt đối không vượt quá 1 và tiến tới 0 tại gốc tọa độ. Giả sử hàm này có một thác triển $F \in \mathcal{O}(\Delta^2)$. Chuỗi Taylor của $F$ hội tụ chuẩn tắc trên mỗi hình xuyến $T_\rho \subset T$, nên theo phần 4 của @thm:hart-laurent, chuỗi này là chuỗi Laurent trên $T$. Nhưng chuỗi Laurent này chỉ có một số hạng $z^2 w^{-1}$, và không phải là một chuỗi Taylor. Vậy không có thác triển.
:::

::: solution exr:hart-three
Tính theo đơn vị $\log 2$, ba góc phần tư có các đỉnh $(0, 3)$, $(2, 2)$ và $(3, 0)$. Đỉnh ở giữa nằm phía trên đường thẳng $s + t = 3$ đi qua hai đỉnh kia. Vậy bao có hai cạnh xiên: đường thẳng $s + 2t = 6$ đi qua hai đỉnh đầu, và đường thẳng $2s + t = 6$ đi qua hai đỉnh cuối. Từ đó ta được
$$ \hat\Omega = \{ \lvert z \rvert < 8 , \ \lvert w \rvert < 8 , \ \lvert z \rvert \lvert w \rvert^2 < 64 , \ \lvert z \rvert^2 \lvert w \rvert < 64 \} . $$
Gọi $m(\rho)$ là cận trên của $\lvert w \rvert$ khi $\lvert z \rvert = \rho$. Theo @eq:hsev-volume, thể tích là $2\pi^2 \int \rho \, m(\rho)^2 \, d\rho$.

Với $\Omega$, cận này là 8 cho đến $\rho = 1$, sau đó là 4 cho đến $\rho = 4$, rồi là 1 cho đến $\rho = 8$. Vậy
$$ \lambda(\Omega) = 2\pi^2 \Bigl( \frac{64}{2} + 16 \cdot \frac{15}{2} + \frac{48}{2} \Bigr) = 2\pi^2 \cdot 176 = 352 \pi^2 . $$
Với $\hat\Omega$, cận này là 8 cho đến $\rho = 1$, sau đó là $\frac{8}{\sqrt\rho}$ cho đến $\rho = 4$, rồi là $\frac{64}{\rho^2}$ cho đến $\rho = 8$. Vậy
$$ \lambda(\hat\Omega) = 2\pi^2 \Bigl( 32 + \int_1^4 64 \, d\rho + \int_4^8 \frac{4096}{\rho^3} \, d\rho \Bigr) = 2\pi^2 (32 + 192 + 96) = 640 \pi^2 . $$

Với $(2, 2)$, đỉnh ở giữa là $(1, 1)$, và đỉnh này nằm phía dưới đường thẳng $s + t = 3$. Vậy đỉnh này không thêm gì vào bao, và $\hat\Omega = \{ \lvert z \rvert < 8, \lvert w \rvert < 8, \lvert zw \rvert < 8 \}$. Các thể tích là
$$ \lambda(\Omega) = 2\pi^2 \Bigl( 32 + 4 \cdot \frac32 + \frac{60}{2} \Bigr) = 136 \pi^2 , \qquad \lambda(\hat\Omega) = 2\pi^2 \Bigl( 32 + \int_1^8 \frac{64}{\rho} \, d\rho \Bigr) = 64 \pi^2 (1 + 6 \log 2) \approx 330.17 \, \pi^2 . $$
:::

::: solution exr:hart-moment-bumps
*Phần 1.* Trong tọa độ cực, ta có
$$ m_j(f_k) = \int_0^\infty s^{j + k + 1} \varphi(s) \, ds \int_0^{2\pi} e^{i(j - k)\theta} \, d\theta . $$
Số này bằng 0 với $j \ne k$. Với $j = k$, số này là $\mu_k = 2\pi \int_0^\infty s^{2k+1} \varphi(s) \, ds$, và $\mu_k > 0$ vì $\varphi \ge 0$ liên tục và không đồng nhất bằng 0.

*Phần 2.* Đặt $c_k = \frac{m_k}{\mu_k}$ với $0 \le k \le N$. Hàm $f - \sum c_k f_k$ thuộc $C^1_c(\mathbb{C})$. Các mômen của hàm này là $m_j - c_j \mu_j = 0$ với $j \le N$, và $m_j = 0$ với $j > N$. Theo @cor:hart-moments, có một nghiệm với giá compact.

*Phần 3.* Đặt $f(\zeta) = \varphi(\zeta - 1)$. Khi đó
$$ m_j = \int_{\mathbb{C}} (\zeta + 1)^j \varphi(\zeta) \, d\lambda(\zeta) = \mu_0 , $$
vì theo phần 1 với $k = 0$, chỉ số hạng $\zeta^0$ của $(\zeta + 1)^j$ có đóng góp khác 0. Vậy mọi $m_j$ đều bằng $\mu_0 > 0$. Một tổng hữu hạn $\sum c_k f_k$ chỉ có hữu hạn mômen khác 0, nên hiệu có các mômen khác 0. Theo @cor:hart-moments, với hiệu này không có nghiệm nào có giá compact.
:::

::: solution exr:hart-submanifold
Giả sử $k \ge 1$. Cố định một tọa độ $z_j$. Cho $p$ là một điểm của $M$. Theo @def:hsev-submanifold, một lân cận $M_p$ của $p$ trong $M$ là ảnh của một hình cầu trong $\mathbb{C}^k$ qua một ánh xạ chỉnh hình đơn ánh $G$ có $G(0) = p$. Hàm $z_j \circ G$ chỉnh hình trên hình cầu. Nếu $\lvert z_j(p) \rvert$ là giá trị lớn nhất của $\lvert z_j \rvert$ trên $M_p$, thì $z_j$ là hằng số trên $M_p$, theo @thm:hsev-maximum.

Cho $C$ là một thành phần liên thông của $M$. Tập $C$ đóng trong $M$, nên compact. Mỗi $M_p$ liên thông, nên $C$ chứa $M_p$ với mỗi $p \in C$. Cho $p \in C$ là một điểm mà tại đó $\lvert z_j \rvert$ đạt giá trị lớn nhất trên $C$, và gọi $A$ là tập mọi $q \in C$ có $z_j(q) = z_j(p)$. Tập này đóng trong $C$ và khác rỗng. Nếu $q \in A$, thì $\lvert z_j \rvert$ cũng đạt giá trị lớn nhất trên $C$ tại $q$, nên $z_j$ là hằng số trên $M_q$, và $M_q \subseteq A$. Vậy $A$ mở trong $C$. Vì $C$ liên thông, $A = C$, và $z_j$ là hằng số trên $C$.

Điều này đúng với mỗi $j$, nên $C$ là một điểm. Nhưng $C$ chứa một $M_p$ nào đó, và tập này vô hạn với $k \ge 1$. Vậy $k = 0$. Khi đó mỗi điểm của $M$ có một lân cận không chứa điểm nào khác của $M$. Hữu hạn lân cận trong số này phủ tập compact $M$, nên $M$ hữu hạn.
:::

::: solution exr:hart-l2
Tập $\Omega = \Delta^2 \setminus \{ z = 0 \}$ là một miền Reinhardt. Gọi $\sum c_{jk} z^j w^k$ là chuỗi Laurent của $f$. Ở đây $k \ge 0$, vì $\Omega$ chứa các điểm có $w = 0$. Với $0 < \rho_1, \rho_2 < 1$, viết @eq:hart-laurent theo các góc và dùng bất đẳng thức Cauchy-Schwarz:
$$ \lvert c_{jk} \rvert^2 \rho_1^{2j} \rho_2^{2k} \le \frac{1}{(2\pi)^2} \int_0^{2\pi} \int_0^{2\pi} \lvert f(\rho_1 e^{i\theta_1}, \rho_2 e^{i\theta_2}) \rvert^2 \, d\theta_1 \, d\theta_2 . $$
Nhân với $\rho_1 \rho_2$ và lấy tích phân trên $0 < \rho_1, \rho_2 < 1$:
$$ \lvert c_{jk} \rvert^2 \int_0^1 \rho_1^{2j + 1} \, d\rho_1 \int_0^1 \rho_2^{2k + 1} \, d\rho_2 \le \frac{1}{(2\pi)^2} \int \lvert f \rvert^2 \, d\lambda < \infty . $$
Với $j \le -1$, tích phân thứ nhất ở vế trái bằng vô hạn, và tích phân thứ hai dương. Vậy $c_{jk} = 0$ với $j < 0$. Chuỗi này là một chuỗi lũy thừa hội tụ tại mỗi điểm của $\Omega$. Theo @lem:hart-abel, chuỗi hội tụ trên $\Delta^2$, và tổng của chuỗi là thác triển.

Với lũy thừa bậc nhất, điều kiện tương ứng không đủ. Hàm $\frac1z$ không thác triển được, và theo @eq:hsev-volume, $\int \frac{1}{\lvert z \rvert} \, d\lambda = 4\pi^2 \int_0^1 d\rho_1 \int_0^1 \rho_2 \, d\rho_2 = 2\pi^2$.
:::

::: solution exr:hart-points
1. Hàm `Extend` của chương này cho ta các sai số sau:

| $N$ | $c = 0.6$ | $c = 0.7$ |
|---|---|---|
| 8 | $1.69 \cdot 10^{-2}$ | $4.10 \cdot 10^{-2}$ |
| 16 | $6.58 \cdot 10^{-5}$ | $5.24 \cdot 10^{-4}$ |
| 32 | $1.00 \cdot 10^{-9}$ | $9.38 \cdot 10^{-8}$ |

2. Tỉ số $\frac{0.3}{c}$ giảm và tỉ số $\frac{c}{1.2}$ tăng. Vậy tỉ số lớn hơn trong hai tỉ số này nhỏ nhất ở nơi chúng bằng nhau, tức là khi $c^2 = 0.36$ và $c = 0.6$. Khi đó cả hai tỉ số là $\frac12$. Với $c = 0.7$, tỉ số lớn hơn là $\frac{0.7}{1.2} \approx 0.583$. Từ 8 đến 16 điểm, ta dự đoán các thừa số $2^{-8} \approx 0.0039$ và $0.583^8 \approx 0.0134$. Bảng cho ta các thừa số 0.0039 và 0.0128.
:::

::: solution exr:hart-zero-q
Ta chứng minh một phát biểu mạnh hơn bằng quy nạp theo $q$, vì phép quy nạp cần các tham số.

*Khẳng định.* Cho $1 \le q < n$, và cho $T \subseteq \mathbb{C}^m$ là một tập mở với $m \ge 0$. Cho $f$ là một dạng kiểu $(0, q)$ theo $z \in \mathbb{C}^n$ có các hệ số là những hàm trơn của $(z, t) \in \mathbb{C}^n \times T$, chỉnh hình theo $t$, và bằng 0 khi $\lvert z \rvert > R$. Giả sử với mỗi $t$, ta có $\bar\partial f = 0$ theo các biến $z$. Khi đó có một số $R_1$ và một dạng $u$ kiểu $(0, q - 1)$ thỏa mãn $\bar\partial u = f$, có các hệ số trơn theo $(z, t)$, chỉnh hình theo $t$, và bằng 0 khi $\lvert z \rvert > R_1$.

Bài tập này là trường hợp $m = 0$, khi không có tham số nào.

*Trường hợp $q = 1$.* Gọi $u$ là biến đổi của $f_n$ theo $z_n$. Theo @prop:hart-transform, $u$ trơn theo $(z, t)$ và chỉnh hình theo $t$. Với mỗi $t$, đó là hàm trong chứng minh của @thm:hart-compact. Vậy $\bar\partial u = f$, và $u = 0$ khi $\lvert z \rvert > R$.

*Phép biến đổi khi $q \ge 2$.* Giả sử khẳng định đúng với $q - 1$ và mọi số chiều. Viết $z = (z', w)$ với $w = z_n$, và gọi $\bar\partial'$ là toán tử $\bar\partial$ theo các biến $z'$. Viết $f = d\bar w \wedge g + h$, trong đó $g$ và $h$ không chứa $d\bar w$. Gọi $G$ là dạng có các hệ số là biến đổi theo $w$ của các hệ số của $g$. Dạng này có kiểu $(0, q - 1)$, trơn theo $(z, t)$, chỉnh hình theo $t$, và bằng 0 khi $\lvert z' \rvert > R$. Ta có
$$ \bar\partial G = d\bar w \wedge g + \bar\partial' G , \qquad f - \bar\partial G = h - \bar\partial' G . $$
Đặt $k = h - \bar\partial' G$. Dạng này là $\bar\partial$-đóng và không chứa $d\bar w$. Các số hạng chứa $d\bar w$ trong $\bar\partial k$ cho thấy các hệ số của $k$ chỉnh hình theo $w$, với mọi $w \in \mathbb{C}$. Với $z'$ và $t$ cố định, các hệ số này tiến tới 0 khi $\lvert w \rvert \to \infty$. Thật vậy, dạng $h$ bằng 0 khi $\lvert w \rvert$ lớn. Các hệ số của $\bar\partial' G$ là tổng của các biến đổi của những hàm có giá compact, theo phần 2 của @prop:hart-transform. Theo định lý Liouville, $k = 0$. Vậy $\bar\partial G = f$.

*Giá.* Dạng $G$ không nhất thiết bằng 0 khi $\lvert w \rvert$ lớn. Với $\lvert w \rvert > R$, ta có $g = 0$ và $h = 0$. Vậy ở đó $G$ chỉnh hình theo $w$, và $\bar\partial' G = h - k = 0$. Bây giờ dùng khẳng định cho $q - 1$ theo các biến $z' \in \mathbb{C}^{n-1}$, với các tham số $(w, t)$ trong $\{ \lvert w \rvert > R \} \times T$. Ta được phép làm vậy, vì $1 \le q - 1 < n - 1$. Ta được một số $R_1$ và, với $\lvert w \rvert > R$, một dạng $V$ kiểu $(0, q - 2)$ theo $z'$ thỏa mãn $\bar\partial' V = G$. Dạng này chỉnh hình theo $w$ và $t$, và bằng 0 khi $\lvert z' \rvert > R_1$. Vậy ta cũng có $\bar\partial V = G$.

Cho $\chi$ là một hàm trơn trên $\mathbb{C}$ có $\chi(w) = 0$ với $\lvert w \rvert \le R + 1$ và $\chi(w) = 1$ với $\lvert w \rvert \ge R + 2$. Dạng $\chi V$, được cho bằng 0 ở những nơi khác, trơn trên $\mathbb{C}^n \times T$. Đặt
$$ u = G - \bar\partial (\chi V) . $$
Khi đó $\bar\partial u = \bar\partial G = f$, và $u$ chỉnh hình theo $t$. Với $\lvert w \rvert > R + 2$, ta có $u = G - \bar\partial V = 0$. Với $\lvert z' \rvert > \max(R, R_1)$, ta có $G = 0$ và $V = 0$, nên $u = 0$. Vậy $u$ bằng 0 với mọi $\lvert z \rvert$ lớn hơn một số nào đó, và khẳng định được chứng minh.

*Trường hợp $q = n$.* Cho $f = \varphi \, d\bar z_1 \wedge \cdots \wedge d\bar z_n$ với $\varphi \in C^\infty_c(\mathbb{C}^n)$ và $\int \varphi \, d\lambda \ne 0$. Khi đó $\bar\partial f = 0$, vì không có dạng khác 0 nào kiểu $(0, n + 1)$. Giả sử $u$ là một dạng trơn kiểu $(0, n - 1)$ có giá compact và $\bar\partial u = f$. Mỗi hệ số của $u$ ứng với một $j$, là chỉ số của vi phân $d\bar z_j$ bị thiếu. Nếu $u_j$ là hệ số này, thì $\varphi = \sum_j \pm \bar\partial_j u_j$. Tích phân của $\bar\partial_j u_j$ trên $\mathbb{C}^n$ bằng 0: hãy lấy tích phân theo hai tọa độ thực của $z_j$ trước (@thm:fub-fubini). Vậy $\int \varphi \, d\lambda = 0$, và điều này sai. Vậy không có $u$ nào như thế.
:::

::: solution exr:hart-meromorphic
*Phần 1.* Cố định $z \in D_0$. Với $b < \lvert w \rvert < 1$, ta có $q_z(w) f(z, w) = \sum_i \sum_l q_i a_l(z) w^{l + i}$. Hệ số của $w^{-k}$ là $\sum_i q_i a_{-k-i}(z)$. Hàm này thác triển được thành một hàm chỉnh hình trên $\Delta$, nên theo @prop:laur-uniqueness, mọi hệ số với $k \ge 1$ đều bằng 0.

*Phần 2.* Như trong chứng minh của @thm:hart-figure, mỗi $a_l(z) = \frac{1}{2\pi i} \int_{\lvert \zeta \rvert = c} f(z, \zeta) \zeta^{-l-1} \, d\zeta$ chỉnh hình trên $D$. Gọi $A(z)$ là ma trận có các hàng $k = 1, 2, 3, \ldots$, các cột $i = 0, \ldots, m$ và các phần tử $a_{-k-i}(z)$. Theo phần 1, các cột của $A(z)$ phụ thuộc tuyến tính với $z \in D_0$. Vậy mỗi định thức gồm $m + 1$ hàng của $A$ bằng 0 trên $D_0$. Định thức này chỉnh hình trên $D$, nên bằng 0 trên $D$, theo @thm:cif-identity.

Nếu mọi phần tử của $A$ bằng 0 trên $D$, lấy $q_0 = 1$ và $q_i = 0$ với $i \ge 1$. Trong trường hợp còn lại, gọi $r$ là số lớn nhất sao cho có một định thức gồm $r$ hàng và $r$ cột của $A$ không đồng nhất bằng 0 trên $D$. Khi đó $1 \le r \le m$. Cố định các hàng $k_1, \ldots, k_r$ và các cột $I$ như vậy, và thêm một cột $i_0 \notin I$. Với mỗi $k \ge 1$, xét định thức cấp $r + 1$ có các cột $I \cup \{i_0\}$, các hàng $k_1, \ldots, k_r$ và hàng cuối cùng là $k$. Định thức này bằng 0 trên $D$: nếu $k$ là một trong các $k_j$ thì hai hàng bằng nhau, còn trong trường hợp khác thì ta dùng việc $r$ là số lớn nhất. Khai triển định thức theo hàng cuối cùng. Ta được
$$ \sum_{i \in I \cup \{i_0\}} q_i(z) \, a_{-k-i}(z) = 0 \qquad \text{với mọi } k \ge 1 \text{ và } z \in D , $$
trong đó $q_i$ là một định thức cấp $r$ lấy từ các hàng $k_1, \ldots, k_r$, kèm theo một dấu. Hàm $q_i$ không phụ thuộc vào $k$ và chỉnh hình trên $D$. Hàm $q_{i_0}$ là định thức mà ta đã cố định, sai khác nhiều nhất một dấu, nên không đồng nhất bằng 0. Đặt $q_i = 0$ với các $i$ còn lại.

Đặt $Q = \sum_i q_i(z) w^i$. Với mỗi $z \in D$, chuỗi Laurent của $Q f$ theo $w$ không có lũy thừa âm. Định nghĩa $G$ bằng tích phân @eq:hart-integral với $Qf$ thay cho $f$. Theo hai bước đầu trong chứng minh của @thm:hart-figure, $G \in \mathcal{O}(D \times \Delta)$. Với $z$ cố định, hàm $(Q f)(z, \cdot)$ thác triển được thành một hàm chỉnh hình trên $\Delta$, nên công thức Cauchy cho ta $G = Q f$ với $b < \lvert w \rvert < 1$.

*Phần 3.* Cố định $z_0 \in D_0$ và $b < c < 1$. Hàm $h(z, \cdot)$ không có không điểm nào trên đường tròn $\lvert w \rvert = c$. Theo @thm:argp-argument-principle, số không điểm của hàm này trong $\lvert w \rvert < c$, mỗi không điểm được đếm theo cấp, là
$$ m(z) = \frac{1}{2\pi i} \int_{\lvert w \rvert = c} \frac{1}{h(z, w)} \, \frac{\partial h}{\partial w}(z, w) \, dw . $$
Theo @thm:mct-parameter-continuity, $m(z)$ liên tục theo $z$. Đây là một số nguyên, nên là hằng số trên một đĩa nhỏ $D_0'$ có tâm $z_0$. Gọi $m$ là số này. Với $z \in D_0'$, gọi $w_1, \ldots, w_m$ là các không điểm của $h(z, \cdot)$, và đặt $q_z(w) = \prod_i (w - w_i)$. Đây là một đa thức bậc $m$, khác 0. Mọi không điểm của $h(z, \cdot)$ trong $\Delta$ có $\lvert w \rvert \le b$, nên có mặt trong các $w_i$. Vậy $\frac{q_z(w)}{h(z, w)}$ thác triển được thành một hàm chỉnh hình của $w \in \Delta$, và $q_z(w) f(z, w)$ cũng vậy.
:::

::: solution exr:hart-bochner
Viết $\omega_j = (-1)^{j-1} \, d\bar z_1 \wedge \cdots \wedge \widehat{d\bar z_j} \wedge \cdots \wedge d\bar z_n$ và $\omega = d\bar z_1 \wedge \cdots \wedge d\bar z_n$. Khi đó $d\bar z_j \wedge \omega_j = \omega$, và $d\bar z_i \wedge \omega_j = 0$ với $i \ne j$. Vậy $f = \lvert z \rvert^{-2n} \sum_j \bar z_j \omega_j$.

*Phần 1.* Với $n = 2$, ta có $\omega_1 = d\bar z_2$ và $\omega_2 = - d\bar z_1$. Vậy $f = (\bar z_1 \, d\bar z_2 - \bar z_2 \, d\bar z_1) / \lvert z \rvert^4$, và đó là @eq:hart-form. Trong trường hợp tổng quát, $\bar\partial \lvert z \rvert^2 = \sum_i z_i \, d\bar z_i$, nên
$$ \bar\partial f = \frac{n \omega}{\lvert z \rvert^{2n}} - \frac{n}{\lvert z \rvert^{2n + 2}} \sum_i z_i \, d\bar z_i \wedge \sum_j \bar z_j \omega_j = \frac{n \omega}{\lvert z \rvert^{2n}} - \frac{n \lvert z \rvert^2 \omega}{\lvert z \rvert^{2n + 2}} = 0 . $$

*Phần 2.* Ta có $\bar\partial \lvert z \rvert = \frac{1}{2 \lvert z \rvert} \sum_i z_i \, d\bar z_i$, nên
$$ \bar\partial \varphi \wedge f = \frac{\chi'(\lvert z \rvert)}{2 \lvert z \rvert} \cdot \frac{\lvert z \rvert^2}{\lvert z \rvert^{2n}} \, \omega = \frac{\chi'(\lvert z \rvert)}{2 \lvert z \rvert^{2n - 1}} \, \omega . $$
Gọi $\sigma > 0$ là độ đo mặt của mặt cầu đơn vị trong $\mathbb{R}^{2n}$. Trong tọa độ cực (@thm:cvar-polar), tích phân của hệ số là
$$ \sigma \int_0^\infty \frac{\chi'(s)}{2 s^{2n-1}} \, s^{2n - 1} \, ds = \frac\sigma2 \bigl( \lim_{s \to \infty} \chi(s) - \chi(0) \bigr) = - \frac\sigma2 . $$

*Phần 3.* Giả sử $u$ là một dạng trơn kiểu $(0, n - 2)$ trên $\Omega$ thỏa mãn $\bar\partial u = f$. Dạng $\bar\partial \varphi$ bằng 0 với $\lvert z \rvert < 1$ và với $\lvert z \rvert > 2$. Vậy $v = \bar\partial \varphi \wedge u$, được cho bằng 0 tại gốc tọa độ, là một dạng trơn trên $\mathbb{C}^n$ có giá compact. Ta có
$$ \bar\partial v = - \bar\partial \varphi \wedge \bar\partial u = - \bar\partial \varphi \wedge f . $$
Theo phần 2, hệ số của vế phải có tích phân $\frac\sigma2 \ne 0$. Nhưng hệ số của $\bar\partial v$ là một tổng của các số hạng $\pm \bar\partial_j v_j$, trong đó các $v_j$ là những hàm trơn có giá compact, và tích phân của mỗi số hạng bằng 0, theo @thm:fub-fubini. Đây là một mâu thuẫn.
:::

::: solution exr:hart-lines
Các bước của bài tập này là do ta đặt ra. Bài báo [@maneelon2015] nghiên cứu các tập $E(F)$ trong trường hợp tổng quát và nêu các kết quả cũ hơn.

*Phần 1.* Ở đây $P_k(z, w) = k! \prod_{i=1}^k (w - t_i z)$, và đa thức này thuần nhất bậc $k$. Vậy $P_k(1, t) = k! \prod_{i \le k} (t - t_i)$. Với $k \ge j$, đa thức này bằng 0 tại $t = t_j$. Chuỗi $\sum_k P_k(1, t_j) z^k$ chỉ có hữu hạn số hạng khác 0, nên hội tụ ở khắp nơi.

*Phần 2.* Hệ số của $w^k$ trong $F$ là $k!$. Nếu $F$ hội tụ trên một hình cầu có tâm 0, thì $\sum_k k! \, w^k$ hội tụ với một $w \ne 0$ nào đó. Nhưng các số hạng của chuỗi này không tiến tới 0. Nếu một hàm chỉnh hình trên $B(0, \varepsilon)$ có chuỗi Taylor là $F$, thì $F$ hội tụ trên một đa đĩa, theo @thm:hsev-taylor. Ta lại gặp chính mâu thuẫn này.

*Phần 3.* Với $m \ge 1$, gọi $E_m$ là tập mọi $t \in \mathbb{C}$ có $\lvert P_k(1, t) \rvert \le m^k$ với mọi $k \ge 1$. Các hàm $P_k(1, \cdot)$ là đa thức, nên $E_m$ đóng. Chuỗi $\sum_k P_k(1, t) z^k$ có bán kính hội tụ dương khi và chỉ khi có một số $m$ sao cho $\lvert P_k(1, t) \rvert \le m^k$ với mọi $k \ge 1$. Vậy $E(F) = \bigcup_m E_m$.

Giả sử $E(F)$ chứa một đĩa. Khi đó $E(F)$ chứa một đĩa đóng $\overline{D}$, và đĩa này là một không gian mêtric đầy đủ. Đĩa đóng này là hợp của các tập đóng $E_m \cap \overline{D}$. Theo @thm:baire-category, một trong các tập này chứa một đĩa $D(t_0, \rho)$ với $\rho > 0$. Vậy $\lvert P_k(1, t) \rvert \le m^k$ với $\lvert t - t_0 \rvert < \rho$ và mọi $k \ge 1$.

Đa thức $P_k(1, t)$ có bậc không vượt quá $k$. Viết đa thức này dưới dạng $\sum_{l=0}^k b_l (t - t_0)^l$. Theo các ước lượng Cauchy, $\lvert b_l \rvert \le m^k \rho^{-l}$. Đặt $B = \max \bigl( 1, \frac{1 + \lvert t_0 \rvert}{\rho} \bigr)$. Với $\lvert t \rvert \le 1$, ta có
$$ \lvert P_k(1, t) \rvert \le \sum_{l=0}^k m^k \Bigl( \frac{1 + \lvert t_0 \rvert}{\rho} \Bigr)^l \le (k + 1) (m B)^k \le (2 m B)^k . $$
Ta có $P_k(1, t) = \sum_{i + j = k} c_{ij} t^j$. Các ước lượng Cauchy trên đường tròn đơn vị cho ta $\lvert c_{ij} \rvert \le A^{i + j}$ với $i + j \ge 1$, trong đó $A = 2mB$. Theo @lem:hart-abel với $\rho_1 = \rho_2 = \frac1A$, chuỗi $F$ hội tụ trên song đĩa $P(0, (\frac1A, \frac1A))$, và song đĩa này chứa hình cầu $B(0, \frac1A)$.

*Phần 4.* Ta có $E(F) = \bigcup_m E_m$ với các tập đóng $E_m$. Nếu một $E_m$ nào đó có điểm trong, thì $E(F)$ chứa một đĩa, và theo phần 3, chuỗi hội tụ trên một hình cầu. Vậy không $E_m$ nào có điểm trong.
:::

::: solution exr:hart-lean
```lean
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.Complex.CauchyIntegral

open Metric Set MeasureTheory

theorem cauchy_holomorphic_right {g : ℂ → ℂ} {c : ℝ} (hc : 0 < c)
    (hg : ContinuousOn g (sphere 0 c)) :
    DifferentiableOn ℂ (fun w => ∮ ζ in C(0, c), (ζ - w)⁻¹ * g ζ) (ball 0 c) := by
  have hint : CircleIntegrable g 0 c := hg.circleIntegrable hc.le
  lift c to NNReal using hc.le
  have h := (hasFPowerSeriesOn_cauchy_integral hint (mod_cast hc)).differentiableOn
  rw [Metric.eball_coe] at h
  refine (h.const_mul (2 * Real.pi * Complex.I : ℂ)).congr fun w _ => ?_
  simp only [smul_eq_mul]
  rw [mul_inv_cancel_left₀ Complex.two_pi_I_ne_zero]

theorem integral_holomorphic {U S : Set ℂ} (hU : IsOpen U) {γ k : ℝ → ℂ}
    (hγ : Continuous γ) (hS : ∀ θ, γ θ ∈ S) (hk : Continuous k) (b : ℝ)
    {f f' : ℂ → ℂ → ℂ}
    (hf : ContinuousOn (fun p : ℂ × ℂ => f p.1 p.2) (U ×ˢ S))
    (hf' : ContinuousOn (fun p : ℂ × ℂ => f' p.1 p.2) (U ×ˢ S))
    (hd : ∀ z ∈ U, ∀ ζ ∈ S, HasDerivAt (fun z => f z ζ) (f' z ζ) z) :
    DifferentiableOn ℂ (fun z => ∫ θ in (0 : ℝ)..b, k θ * f z (γ θ)) U := by
  have hcont : ∀ F : ℂ → ℂ → ℂ,
      ContinuousOn (fun p : ℂ × ℂ => F p.1 p.2) (U ×ˢ S) →
      ContinuousOn (fun p : ℂ × ℝ => k p.2 * F p.1 (γ p.2)) (U ×ˢ univ) := by
    intro F hF
    have h1 : ContinuousOn (fun p : ℂ × ℝ => (p.1, γ p.2)) (U ×ˢ univ) := by fun_prop
    exact (hk.comp continuous_snd).continuousOn.mul (hF.comp h1 fun p hp => ⟨hp.1, hS p.2⟩)
  have hslice : ∀ F : ℂ → ℂ → ℂ,
      ContinuousOn (fun p : ℂ × ℂ => F p.1 p.2) (U ×ˢ S) →
      ∀ z ∈ U, Continuous fun θ => k θ * F z (γ θ) := by
    intro F hF z hz
    have h1 : Continuous fun θ : ℝ => (z, θ) := by fun_prop
    exact (hcont F hF).comp_continuous h1 fun θ => ⟨hz, trivial⟩
  intro z₀ hz₀
  obtain ⟨r, hr, hrU⟩ := nhds_basis_closedBall.mem_iff.1 (hU.mem_nhds hz₀)
  obtain ⟨M, hM⟩ := ((isCompact_closedBall z₀ r).prod
    (isCompact_uIcc (a := 0) (b := b))).exists_bound_of_continuousOn
    ((hcont f' hf').mono (prod_mono hrU (subset_univ _)))
  have key := (intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (μ := volume) (a := 0) (b := b) (x₀ := z₀) (bound := fun _ => M)
    (F := fun z θ => k θ * f z (γ θ)) (F' := fun z θ => k θ * f' z (γ θ))
    (closedBall_mem_nhds z₀ hr)
    (by
      filter_upwards [closedBall_mem_nhds z₀ hr] with z hz
      exact (hslice f hf z (hrU hz)).aestronglyMeasurable)
    ((hslice f hf z₀ hz₀).intervalIntegrable _ _)
    (hslice f' hf' z₀ hz₀).aestronglyMeasurable
    (.of_forall fun θ hθ z hz => hM (z, θ) ⟨hz, uIoc_subset_uIcc hθ⟩)
    intervalIntegrable_const
    (.of_forall fun θ _ z hz => (hd z (hrU hz) _ (hS θ)).const_mul (k θ))).2
  exact key.differentiableAt.differentiableWithinAt

theorem cauchy_holomorphic_left {U : Set ℂ} (hU : IsOpen U) {c : ℝ} (hc : 0 < c)
    {f f' : ℂ → ℂ → ℂ}
    (hf : ContinuousOn (fun p : ℂ × ℂ => f p.1 p.2) (U ×ˢ sphere 0 c))
    (hf' : ContinuousOn (fun p : ℂ × ℂ => f' p.1 p.2) (U ×ˢ sphere 0 c))
    (hd : ∀ z ∈ U, ∀ ζ ∈ sphere (0 : ℂ) c, HasDerivAt (fun z => f z ζ) (f' z ζ) z)
    {w : ℂ} (hw : w ∈ ball 0 c) :
    DifferentiableOn ℂ (fun z => ∮ ζ in C(0, c), (ζ - w)⁻¹ * f z ζ) U := by
  have hk : Continuous fun θ => deriv (circleMap 0 c) θ * (circleMap 0 c θ - w)⁻¹ := by
    simp only [deriv_circleMap]
    exact ((continuous_circleMap 0 c).mul continuous_const).mul
      (((continuous_circleMap 0 c).sub continuous_const).inv₀ fun θ h =>
        circleMap_ne_mem_ball hw θ (sub_eq_zero.1 h))
  have h := integral_holomorphic hU (continuous_circleMap 0 c)
    (circleMap_mem_sphere 0 hc.le) hk (2 * Real.pi) hf hf' hd
  simpa only [circleIntegral, smul_eq_mul, mul_assoc] using h
```

Chứng minh thứ nhất dùng chuỗi lũy thừa của tích phân Cauchy. Mathlib phát biểu chuỗi này với thừa số $\frac{1}{2 \pi i}$, nên chứng minh nhân với $2 \pi i$.

Định lý thứ hai là @thm:mct-parameter-derivative cho một đường tròn. Bổ đề phụ `integral_holomorphic` xét một tích phân $\int_0^b k(\theta) f(z, \gamma(\theta)) \, d\theta$ với $\gamma$ và $k$ là hai hàm liên tục bất kỳ. Tích của một đĩa đóng nhỏ quanh $z_0$ và $[0, b]$ là compact, nên trên đó đạo hàm của hàm dưới dấu tích phân có một cận $M$. Đó là bước `hM`, và hằng số $M$ là cận khả tích mà định lý về đạo hàm cần đến. Định lý cuối cùng lấy đường tròn làm $\gamma$.
:::
