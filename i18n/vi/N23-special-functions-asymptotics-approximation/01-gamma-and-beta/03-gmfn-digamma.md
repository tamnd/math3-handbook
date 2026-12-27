---
title: "Hàm digamma"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/03-gmfn-digamma.md
source_hash: "962d7ac1"
translator: agent
reviewed_by: ""
---

## Chuỗi của hàm digamma

Tích thì khó lấy đạo hàm, còn tổng thì dễ. Đạo hàm lôgarit biến tích của $\Gamma$ thành một tổng. Theo @cor:gz-gamma-no-zeros, $\Gamma$ không có không điểm, nên thương trong định nghĩa sau đây chỉnh hình.

::: definition def:gmfn-digamma (Hàm digamma) {lean="none: liên kết với định nghĩa tương ứng của Mathlib sẽ có cùng với mô-đun Lean"}
**Hàm digamma** là
$$ \psi(z) = \frac{\Gamma'(z)}{\Gamma(z)} , \qquad z \in \mathbb{C} \setminus \{0, -1, -2, \dots\} . $$ {#eq:gmfn-digamma}
Các đạo hàm $\psi', \psi'', \dots$ của nó là **các hàm polygamma**. Ta viết $\psi^{(m)}$ cho đạo hàm cấp $m \ge 1$. Hàm đầu tiên, $\psi'$, có tên là *hàm trigamma*.
:::

::: theorem thm:gmfn-digamma-series (Chuỗi của hàm digamma) {lean="none: Mathlib chỉ có phần 3"}
Cho $z \in \mathbb{C} \setminus \{0, -1, -2, \dots\}$.

1. Với hằng số Euler $\gamma$,
$$ \psi(z) = -\gamma - \frac1z + \sum_{n=1}^{\infty} \Big( \frac1n - \frac{1}{n + z} \Big) . $$ {#eq:gmfn-digamma-series}
2. Với mỗi số nguyên $m \ge 1$,
$$ \psi^{(m)}(z) = (-1)^{m+1} \, m! \sum_{n=0}^{\infty} \frac{1}{(n + z)^{m+1}} . $$ {#eq:gmfn-polygamma}
3. Ta có $\psi(z + 1) = \psi(z) + \frac1z$.

Các chuỗi trong phần 1 và 2 hội tụ tuyệt đối, và hội tụ đều trên mỗi tập con compact của miền xác định.
:::

::: proof
*Sự hội tụ.* Cho $K$ là một tập con compact của miền xác định, và giả sử $|z| \le R$ trên $K$. Với $n \ge 2R$ và $z \in K$ ta có $|n + z| \ge \frac n2$, nên
$$ \Big| \frac1n - \frac{1}{n + z} \Big| = \frac{|z|}{n |n + z|} \le \frac{2R}{n^2} , \qquad \frac{1}{|n + z|^{m+1}} \le \frac{2^{m+1}}{n^{m+1}} . $$
Hữu hạn số hạng với $n < 2R$ đều bị chặn trên $K$. Vậy tiêu chuẩn M (@prop:nsp-m-test) cho sự hội tụ tuyệt đối và đều trên $K$.

*Tổng của chuỗi.* Đặt $P_N(z) = z e^{\gamma z} \prod_{n=1}^{N} (1 + \frac zn) e^{-z/n}$. Theo @eq:gz-weierstrass, $P_N \to 1/\Gamma$ đều địa phương trên $\mathbb{C}$, nên $P_N' \to (1/\Gamma)'$ theo @thm:cif-weierstrass. Trong miền xác định của $\psi$, hàm $1/\Gamma$ không có không điểm, và do đó $P_N'/P_N \to (1/\Gamma)' / (1/\Gamma) = -\psi$. Đạo hàm lôgarit của tích hữu hạn là
$$ \frac{P_N'(z)}{P_N(z)} = \frac1z + \gamma + \sum_{n=1}^{N} \Big( \frac{1}{n + z} - \frac1n \Big) . $$
Ta cho $N \to \infty$ và đổi dấu. Kết quả là phần 1.

*Các đạo hàm.* Một giới hạn đều địa phương của các hàm chỉnh hình có thể được lấy đạo hàm từng số hạng (@thm:cif-weierstrass). Đạo hàm cấp $m$ của $-\frac{1}{n + z}$ là $(-1)^{m+1} m! \, (n + z)^{-m-1}$. Số hạng $-\frac1z$ ứng với số hạng $n = 0$ của @eq:gmfn-polygamma.

*Hệ thức truy hồi.* Đạo hàm của $\Gamma(z + 1) = z \Gamma(z)$ là $\Gamma'(z + 1) = \Gamma(z) + z \Gamma'(z)$. Ta chia cho $\Gamma(z + 1) = z \Gamma(z)$.
:::

Một dạng khác của chuỗi thường có ích. Vì $\frac{1}{N + 1} \to 0$, các tổng riêng với $N$ số hạng trong @eq:gmfn-digamma-series cho thấy
$$ \psi(z) + \gamma = \sum_{n=0}^{\infty} \Big( \frac{1}{n + 1} - \frac{1}{n + z} \Big) . $$ {#eq:gmfn-digamma-shifted}

::: example ex:gmfn-digamma-values (Các giá trị tại số nguyên và tại một phần hai)
Tại $z = 1$ mọi số hạng của @eq:gmfn-digamma-shifted đều bằng 0, nên $\psi(1) = -\gamma$. Hệ thức truy hồi cho $\psi(n + 1) = H_n - \gamma$ với số điều hòa $H_n = 1 + \frac12 + \dots + \frac1n$. Chẳng hạn, $\psi(2) = 1 - \gamma = 0.4227843$.

Tại $z = \frac12$ các số hạng là $\frac{1}{n + 1} - \frac{2}{2n + 1} = 2 \big( \frac{1}{2n + 2} - \frac{1}{2n + 1} \big)$. Tổng của chúng là $-2 \big( 1 - \frac12 + \frac13 - \frac14 + \cdots \big) = -2 \ln 2$. Vậy
$$ \psi \big( \tfrac12 \big) = -\gamma - 2 \ln 2 = -1.9635100 . $$ {#eq:gmfn-digamma-half}
:::

Theo phần 2, $\psi'(x) = \sum_{n \ge 0} (n + x)^{-2} > 0$ với $x > 0$. Vậy $\ln \Gamma$ có đạo hàm cấp hai dương, và ta lại thấy rằng $\Gamma$ lồi loga. @fig:gmfn-digamma cho thấy $\psi$ trên đường thẳng thực. Giữa hai cực điểm liên tiếp, hàm này tăng từ $-\infty$ đến $\infty$.

::: figure fig:gmfn-digamma {fig=n23-gmfn-digamma width=0.72}
Hàm digamma trên $(-4, 4)$. Các đường nét đứt nằm tại các cực điểm $0, -1, -2, -3$ và tại $\pm 4$. Gần mỗi cực điểm $-n$, hàm $\psi(x)$ gần bằng $-\frac{1}{x + n}$. Chấm tròn là không điểm dương duy nhất, $x_0 = 1.4616$. Hình vuông là điểm $(1, -\gamma)$.
:::

::: example ex:gmfn-gamma-minimum (Giá trị nhỏ nhất của hàm gamma)
Trên $(0, \infty)$ hàm $\psi$ tăng ngặt, $\psi(1) = -\gamma < 0$ và $\psi(2) = 1 - \gamma > 0$. Vậy $\psi$ có đúng một không điểm $x_0$ trên khoảng này, và $x_0$ thuộc $(1, 2)$. Vì $\Gamma' = \psi \, \Gamma$ nên $\Gamma$ giảm trên $(0, x_0]$ và tăng trên $[x_0, \infty)$. Phương pháp Newton $x \mapsto x - \psi(x)/\psi'(x)$ bắt đầu từ $x = 1.5$ cho
$$ x_0 = 1.4616321450 , \qquad \Gamma(x_0) = 0.8856031944 . $$
Đây là giá trị nhỏ nhất của $\Gamma$ trên $(0, \infty)$.
:::

## Công thức phản xạ và lôgarit của hàm gamma

::: proposition prop:gmfn-digamma-reflection (Công thức phản xạ của hàm digamma) {lean="none: liên kết với kết quả tương ứng của Mathlib sẽ có cùng với mô-đun Lean"}
Với $z \in \mathbb{C} \setminus \mathbb{Z}$,
$$ \psi(1 - z) - \psi(z) = \pi \cot \pi z . $$ {#eq:gmfn-digamma-reflection}
:::

::: proof
Lấy đạo hàm lôgarit của cả hai vế của $\Gamma(z) \Gamma(1 - z) = \pi / \sin \pi z$ (@thm:gz-reflection). Vế trái cho $\psi(z) - \psi(1 - z)$, và vế phải cho $-\pi \cot \pi z$.
:::

Cả hai chuỗi của $\psi$ trong công thức này là các chuỗi phân thức, và gộp lại chúng là khai triển của côtang thành phân thức đơn giản (@prop:ent-cotangent).

Tiếp theo ta cần một lôgarit của $\Gamma$ trong mặt phẳng phức. Với $z$ thuộc mặt phẳng có vết cắt $\mathbb{C} \setminus (-\infty, 0]$ đặt
$$ \operatorname{Log} \Gamma(z) = -\gamma z - \operatorname{Log} z + \sum_{k=1}^{\infty} \Big( \frac zk - \operatorname{Log} \Big( 1 + \frac zk \Big) \Big) . $$ {#eq:gmfn-log-gamma}
Với $|z| \le R$ và $k \ge 2R$, môđun của số hạng thứ $k$ không vượt quá $|z/k|^2 \le R^2/k^2$, theo @prop:cps-log-series. Vậy chuỗi hội tụ đều địa phương, và tổng của nó chỉnh hình trên mặt phẳng có vết cắt. Tổng này thực với $z > 0$. Theo @eq:gz-weierstrass, hàm mũ của tổng là $\Gamma(z)$, và theo @eq:gmfn-digamma-series, đạo hàm của tổng là $\psi(z)$. Do đó với $z > 0$ tổng bằng $\ln \Gamma(z)$. Phương trình
$$ \operatorname{Log} \Gamma(z + 1) = \operatorname{Log} \Gamma(z) + \operatorname{Log} z $$ {#eq:gmfn-log-gamma-shift}
đúng với $z > 0$, và theo định lý đồng nhất nó đúng trên mặt phẳng có vết cắt.

Hàm $\operatorname{Log} \Gamma(z)$ không phải là lôgarit chính của số $\Gamma(z)$. Với $z = 1 + 5i$, một phép tính cho
$$ \operatorname{Log} \Gamma(1 + 5i) = -6.13032 + 3.81590 \, i , \qquad \operatorname{Log} \big( \Gamma(1 + 5i) \big) = -6.13032 - 2.46729 \, i . $$ {#eq:gmfn-two-logs}
Hai số này hơn kém nhau $2\pi i$. Hàm thứ nhất chỉnh hình, nên phần ảo của nó đi qua $\pi$ mà không có bước nhảy. Hàm thứ hai có bước nhảy ở đó.

::: proposition prop:gmfn-taylor (Chuỗi lũy thừa tại 1) {lean="none: Mathlib không có lôgarit chỉnh hình của hàm gamma"}
Với $|z| < 1$ và với hàm zeta $\zeta(k) = \sum_{n \ge 1} n^{-k}$, ta có
$$ \operatorname{Log} \Gamma(1 + z) = -\gamma z + \sum_{k=2}^{\infty} \frac{(-1)^k \zeta(k)}{k} \, z^k . $$ {#eq:gmfn-taylor}
:::

::: proof
Hàm $g(z) = \operatorname{Log} \Gamma(1 + z)$ chỉnh hình với $|z| < 1$, vì $\operatorname{Re}(1 + z) > 0$. Vậy trên đĩa này hàm bằng tổng của chuỗi Taylor của nó (@thm:cif-analytic). Ta có $g(0) = 0$ và $g'(0) = \psi(1) = -\gamma$. Với $k \ge 2$, @eq:gmfn-polygamma với $m = k - 1$ cho $g^{(k)}(0) = \psi^{(k-1)}(1) = (-1)^k (k - 1)! \, \zeta(k)$. Ta chia cho $k!$.
:::

Cùng chứng minh ấy dùng được tại mỗi số nguyên $c \ge 1$. Hàm $\operatorname{Log} \Gamma(c + w)$ chỉnh hình với $|w| < c$, và
$$ \operatorname{Log} \Gamma(c + w) = \ln (c - 1)! + (H_{c-1} - \gamma) w + \sum_{k=2}^{\infty} \frac{(-1)^k w^k}{k} \sum_{j=c}^{\infty} \frac{1}{j^k} , \qquad |w| < c . $$ {#eq:gmfn-taylor-integer}

::: example ex:gmfn-taylor-half (Một chuỗi cho một số đã biết)
Thay $z = -\frac12$ vào @eq:gmfn-taylor. Vế trái là $\ln \Gamma(\frac12) = \frac12 \ln \pi$. Vậy
$$ \frac{\ln \pi}{2} = \frac{\gamma}{2} + \sum_{k=2}^{\infty} \frac{\zeta(k)}{k \, 2^k} . $$
Với các số hạng đến $k = 10$, vế phải là $0.5722826$, và giá trị chính xác là $0.5723649$. Mỗi số hạng tiếp theo bằng khoảng một nửa số hạng đứng trước nó.
:::

## Một tích phân phụ thuộc tham số

::: example ex:gmfn-digamma-integral (Một tích phân cho hàm digamma)
Với $\operatorname{Re} z > 0$,
$$ \psi(z) + \gamma = \int_0^1 \frac{1 - t^{z - 1}}{1 - t} \, dt . $$ {#eq:gmfn-digamma-integral}
Ta khai triển $\frac{1}{1 - t} = \sum_{n \ge 0} t^n$ với $0 < t < 1$. Tích phân của số hạng thứ $n$ là $\int_0^1 (t^n - t^{n + z - 1}) \, dt = \frac{1}{n + 1} - \frac{1}{n + z}$, và tổng của các số này là $\psi(z) + \gamma$ theo @eq:gmfn-digamma-shifted. Còn phải đổi thứ tự của tổng và tích phân. Tổng của các giá trị tuyệt đối là
$$ \sum_{n=0}^{\infty} \int_0^1 t^n \big| 1 - t^{z - 1} \big| \, dt = \int_0^1 \frac{|1 - t^{z - 1}|}{1 - t} \, dt , $$
theo @prop:mct-series. Tổng này hữu hạn: gần $t = 1$ thương bị chặn, vì $t^{z - 1}$ có đạo hàm tại đó, và gần $t = 0$ thương không vượt quá một hằng số nhân với $1 + t^{\operatorname{Re} z - 1}$. Vậy @cor:mct-series-signed cho phép đổi thứ tự.
:::

Nhiều hàm của cuốn sách này là các tích phân trên nửa đường thẳng, với hàm dưới dấu tích phân phụ thuộc vào một số phức $z$. N5 có một bổ đề cho các tích phân trên một khoảng compact (@prop:cif-integral-holomorphic). Dưới đây là dạng mà ta cần.

::: lemma lem:gmfn-parameter (Các tích phân chỉnh hình trên nửa đường thẳng) {lean="none: Mathlib có một dạng với một cận cho đạo hàm"}
Cho $D \subseteq \mathbb{C}$ là một tập mở. Cho $f \colon (0, \infty) \times D \to \mathbb{C}$ là một hàm đo được, và giả sử $z \mapsto f(t, z)$ chỉnh hình trên $D$ với mỗi $t > 0$. Giả sử với mỗi tập compact $K \subset D$ có một hàm khả tích $g_K \colon (0, \infty) \to [0, \infty)$ sao cho
$$ |f(t, z)| \le g_K(t) \qquad \text{với mọi } t > 0 \text{ và } z \in K . $$
Khi đó $F(z) = \int_0^\infty f(t, z) \, dt$ chỉnh hình trên $D$, và với mỗi $n \ge 1$
$$ F^{(n)}(z) = \int_0^\infty \frac{\partial^n f}{\partial z^n}(t, z) \, dt , $$ {#eq:gmfn-parameter}
trong đó tích phân hội tụ tuyệt đối.
:::

::: proof
Cho $a \in D$, và giả sử đĩa đóng $K$ với tâm $a$ và bán kính $r > 0$ là tập con của $D$.

*Hàm $F$ liên tục.* Với mỗi $t$, hàm dưới dấu tích phân liên tục theo $z$, và có cận khả tích $g_K(t)$ với $z \in K$. Vậy $F$ liên tục trên $K$ theo @thm:mct-parameter-continuity.

*Hàm $F$ chỉnh hình.* Cho $T$ là một tam giác đóng trong phần trong của $K$, với đường cong biên $\partial T$ có độ dài $\ell$. Hàm $|f(t, z)|$ có cận $g_K(t)$ trên $(0, \infty) \times \partial T$, và tích phân của cận này là $\ell \int g_K < \infty$. Vậy định lý Fubini (@thm:fub-fubini) cho
$$ \oint_{\partial T} F(z) \, dz = \int_0^\infty \oint_{\partial T} f(t, z) \, dz \, dt = 0 , $$
vì tích phân bên trong bằng 0 theo định lý Cauchy. Theo định lý Morera (@thm:cif-morera), $F$ chỉnh hình trong phần trong của $K$.

*Các đạo hàm.* Gọi $C$ là đường tròn $|\zeta - a| = r$. Ta dùng công thức Cauchy cho đạo hàm (@thm:cif-derivative-formula) đối với $F$ và đối với $f(t, \cdot)$, và giữa hai lần đó ta dùng định lý Fubini với cận $g_K(t) \, r^{-n-1}$:
$$ F^{(n)}(a) = \frac{n!}{2\pi i} \oint_C \frac{F(\zeta) \, d\zeta}{(\zeta - a)^{n+1}} = \int_0^\infty \frac{n!}{2\pi i} \oint_C \frac{f(t, \zeta) \, d\zeta}{(\zeta - a)^{n+1}} \, dt = \int_0^\infty \frac{\partial^n f}{\partial z^n}(t, a) \, dt . $$
Định lý Fubini cũng nói rằng tích phân cuối hội tụ tuyệt đối.
:::

Nửa đường thẳng chỉ có mặt qua độ đo $dt$. Bổ đề và chứng minh của nó vẫn như cũ với bất kỳ khoảng nào thay cho $(0, \infty)$, và chúng tôi dùng bổ đề cho $(0, 1)$, cho $(x, \infty)$ và cho $\mathbb{R}$.

::: example ex:gmfn-gamma-derivatives (Các đạo hàm của hàm gamma)
Gọi $D$ là nửa mặt phẳng $\operatorname{Re} z > 0$ và đặt $f(t, z) = e^{-t} t^{z - 1}$. Trên một tập compact $K \subset D$ ta có $a \le \operatorname{Re} z \le b$ với $0 < a \le b$, nên $|f(t, z)| \le e^{-t} (t^{a - 1} + t^{b - 1})$, và vế phải khả tích. Bổ đề cho thấy một lần nữa rằng $\Gamma$ chỉnh hình với $\operatorname{Re} z > 0$, và
$$ \Gamma^{(n)}(z) = \int_0^\infty e^{-t} t^{z - 1} (\ln t)^n \, dt , \qquad \operatorname{Re} z > 0 , \; n \ge 0 . $$ {#eq:gmfn-gamma-derivatives}
:::

::: check chk:gmfn-digamma
1. Tính $\psi(\frac52)$ từ @eq:gmfn-digamma-half.
2. Tìm $\psi'(1)$ và thặng dư của $\psi$ tại điểm $-n$ với một số nguyên $n \ge 0$.
3. Đặt $f(t, z) = z \, e^{-t z^2}$ với $t > 0$ và $z \in \mathbb{C}$. Với $z$ thực, tích phân trên $(0, \infty)$ tồn tại. Giả thiết nào của @lem:gmfn-parameter không được thỏa mãn gần $z = 0$, và tích phân bằng bao nhiêu?
:::
