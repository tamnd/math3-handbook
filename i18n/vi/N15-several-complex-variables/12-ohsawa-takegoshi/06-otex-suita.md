---
title: "Giả thuyết Suita"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/06-otex-suita.md
source_hash: "9452fa80"
translator: agent
reviewed_by: ""
---

Với $n = 1$, định lý thác triển bắt đầu từ chỉ một điểm. Trường hợp này trả lời một câu hỏi về các miền phẳng, và ta kiểm tra câu trả lời trên một hình vành khăn. Sau đó ta thác triển từ một đường thẳng phức và xem nhân Bergman tăng như thế nào ở gần biên.

## Dung lượng và nhân Bergman

Nhắc lại rằng $K_D(a, a)$ là giá trị lớn nhất của $\lvert F(a) \rvert^2$ đối với các hàm $F \in A^2(D)$ có chuẩn không vượt quá 1 (@thm:berg-kernel).

::: corollary cor:otex-suita (Bất đẳng thức Suita) {lean="none: thư viện không có hệ quả này"}
Cho $D \subset \mathbb{C}$ là một miền bị chặn và $a \in D$. Khi đó
$$ c_D(a)^2 \le \pi \, K_D(a, a) . $$ {#eq:otex-suita}
:::

::: proof
Ta có thể giả sử $a = 0$. Ta dùng @thm:otex-extension với $n = 1$, $\Omega = D$ và $\varphi = 0$, cùng với giá trị 1 tại điểm 0. Định lý cho ta $F \in \mathcal{O}(D)$ thỏa mãn $F(0) = 1$ và $\lVert F \rVert^2 \le \pi / c_D(0)^2$. Vậy $K_D(0, 0) \ge \lvert F(0) \rvert^2 / \lVert F \rVert^2 \ge c_D(0)^2 / \pi$.
:::

Năm 1972, Suita hỏi bất đẳng thức này có đúng hay không [@suita1972]. Mệnh đề này từng được gọi là **giả thuyết Suita**. Błocki chứng minh mệnh đề này cho các miền phẳng bị chặn vào năm 2013 [@blocki2013].

::: example ex:otex-disc-equality (Đẳng thức trong đĩa)
Với $D = \Delta$, ta có $c_\Delta(a) = (1 - \lvert a \rvert^2)^{-1}$ theo @eq:otex-disc-capacity, và $K_\Delta(a, a) = \frac{1}{\pi} (1 - \lvert a \rvert^2)^{-2}$. Vậy @eq:otex-suita là một đẳng thức tại mỗi điểm.
:::

Guan và Zhou đã tìm ra mọi trường hợp có đẳng thức [@guanzhou2015]. Ta phát biểu định lý của họ cho các miền bị chặn. Nếu $c_D(a)^2 = \pi K_D(a, a)$ tại một điểm $a$ thì có một ánh xạ song chỉnh hình từ $D$ lên $\Delta \setminus E$. Ở đây $E$ là một tập con đóng của $\Delta$, và mỗi điểm của $E$ có một lân cận liên thông $U$ cùng với một hàm điều hòa dưới $v \not\equiv -\infty$ trên $U$ sao cho $v = -\infty$ trên $E \cap U$. Tập $E$ có thể rỗng, và điều ngược lại cũng đúng.

## Một hình vành khăn

Cho $0 < r < 1$ và $A = \{ r < \lvert z \rvert < 1 \}$. Ta biết nhân từ @eq:berg-annulus. Để tính dung lượng, ta cần hàm Green. Đặt $q = r^2$ và
$$ P(x) = (1 - x) \prod_{k=1}^\infty (1 - q^k x) \Bigl( 1 - \frac{q^k}{x} \Bigr) , \qquad x \in \mathbb{C} \setminus \{0\} . $$
Tích này hội tụ đều địa phương, và $P$ bằng 0 khi và chỉ khi $x$ là một trong các lũy thừa $q^j$ với $j \in \mathbb{Z}$. Dịch các thừa số đi một chỗ, ta được
$$ P(1/x) = - \frac{P(x)}{x} , \qquad P(q x) = - \frac{P(x)}{x} . $$ {#eq:otex-shift}

::: proposition prop:otex-annulus (Hàm Green của một hình vành khăn) {lean="none: thư viện không có mệnh đề này"}
Với $a \in A$, ta có
$$ G_A(z, a) = \log \Bigl\lvert \frac{P(z / a)}{P(\bar a z)} \Bigr\rvert + \log \lvert a \rvert - \frac{\log \lvert a \rvert}{\log r} \, \log \lvert z \rvert , $$ {#eq:otex-annulus-green}
$$ c_A(a) = \exp \Bigl( \frac{(\log \lvert a \rvert)^2}{\log (1/r)} \Bigr) \; \frac{\prod_{k=1}^\infty (1 - q^k)^2}{P(\lvert a \rvert^2)} . $$ {#eq:otex-annulus-capacity}
:::

::: proof
Gọi $\Gamma$ là vế phải của @eq:otex-annulus-green. Với $z \in \overline{A}$, ta có $q < \lvert \bar a z \rvert < 1$, nên $P(\bar a z) \ne 0$. Ngoài ra, $r < \lvert z / a \rvert < 1/r$ với $z \in A$, nên $P(z/a) = 0$ chỉ tại $z = a$, và không điểm này là đơn. Do đó $\Gamma$ liên tục trên $\overline{A} \setminus \{a\}$ và điều hòa trên $A \setminus \{a\}$, và $\Gamma - \log \lvert z - a \rvert$ điều hòa ở gần $a$.

*Giá trị biên.* Ta dùng $\lvert P(\bar x) \rvert = \lvert P(x) \rvert$ và @eq:otex-shift. Với $\lvert z \rvert = 1$, ta có $z = 1/\bar z$, nên
$$ \lvert P(z/a) \rvert = \lvert P(1/(\bar a z)) \rvert = \lvert P(\bar a z) \rvert / \lvert a \rvert , $$
và $\Gamma(z) = 0$. Với $\lvert z \rvert = r$, ta có $z = q / \bar z$, nên $\lvert P(z/a) \rvert = \lvert P(q x) \rvert$ với $x = 1/(\bar a z)$. Số này bằng $\lvert P(x) \rvert / \lvert x \rvert = \lvert P(1/x) \rvert = \lvert P(\bar a z) \rvert$. Ta lại có $\Gamma(z) = 0$.

*So sánh.* Theo nguyên lý cực đại, $\Gamma \le 0$, nên $\Gamma \in \mathcal{G}_a$. Với $v \in \mathcal{G}_a$ và $0 < \varepsilon < 1$, hàm $v - (1 - \varepsilon) \Gamma$ dần đến $-\infty$ tại $a$ và có các giới hạn trên không vượt quá 0 ở biên. Vậy hàm này không vượt quá 0, và khi $\varepsilon \to 0$ ta được $v \le \Gamma$.

*Dung lượng.* Khi $z \to a$, thương $\lvert P(z/a) \rvert / \lvert z - a \rvert$ dần đến $\lvert a \rvert^{-1} \prod (1 - q^k)^2$. Từ đó ta được @eq:otex-annulus-capacity.
:::

::: example ex:otex-annulus (Các con số)
Lấy $\lvert a \rvert = \sqrt{r}$ và $r = 0.1$. Tính bằng tay, thừa số chứa hàm mũ trong @eq:otex-annulus-capacity là $10^{1/4} = 1.77828$, tử số là $0.97990$ và $P(0.1) = 0.80836$. Vậy $c_A(a) = 2.15564$, và bình phương của số này là $4.6468$. Chương trình của ta tính được:

| $r$ | $c_A(a)^2$ | $\pi K_A(a, a)$ | thương |
|---|---|---|---|
| 0.2 | 4.76261 | 4.76297 | 0.99992 |
| 0.1 | 4.64677 | 4.66085 | 0.99698 |
| 0.01 | 10.40608 | 12.89817 | 0.80679 |

Trong @fig:otex-suita, ta không phân biệt được hai đường cong ứng với $r = 0.1$. Với $r = 0.01$, có một khoảng trống ở giữa.
:::

::: figure fig:otex-suita {fig=n15-otex-suita width=0.95 panels=2}
Các số $c_A(a)^2$ và $\pi K_A(a, a)$ theo $\lvert a \rvert$, trên thang lôgarit. Bên trái: $r = 0.1$. Bên phải: $r = 0.01$.
:::

## Nhân ở gần biên

Một tập mở bị chặn $\Omega$ có *biên thuộc lớp $C^1$* nếu mỗi $p \in \partial \Omega$ có một lân cận $U$ và một hàm thực $\rho \in C^1(U)$ sao cho $\nabla \rho \ne 0$ trên $U$ và $\Omega \cap U = \{ \rho < 0 \}$. Gọi $d(z)$ là khoảng cách từ $z$ đến $\partial \Omega$.

::: corollary cor:otex-blowup (Độ tăng của nhân) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega \subset \mathbb{C}^n$ là một tập mở giả lồi bị chặn có biên thuộc lớp $C^1$. Khi đó có $c > 0$ sao cho
$$ K_\Omega(z, z) \ge \frac{c}{d(z)^2} \qquad \text{với mọi } z \in \Omega . $$ {#eq:otex-blowup}
:::

::: proof
**Bước 1: các hình nón ở ngoài.** Ta khẳng định: có $r_0 > 0$ và với mỗi $p \in \partial \Omega$ có một vectơ đơn vị $\nu(p)$ sao cho $x \notin \Omega$ mỗi khi
$$ 0 < \lvert x - p \rvert < r_0 \quad \text{và} \quad \operatorname{Re} \langle x - p , \nu(p) \rangle \ge \tfrac12 \lvert x - p \rvert . $$ {#eq:otex-cone}
Với mỗi $b \in \partial \Omega$, lấy $\rho$ như trên và một hình cầu $B(b, 2 s) \subseteq U$ mà trên đó $\lvert \nabla \rho(x) - \nabla \rho(b) \rvert \le \frac14 \lvert \nabla \rho(b) \rvert$. Một số hữu hạn các hình cầu $B(b, s)$ phủ $\partial \Omega$, và ta gọi $r_0$ là số nhỏ nhất trong các bán kính của chúng. Với $p \in B(b, s) \cap \partial \Omega$, đặt $\nu(p) = \nabla \rho(b) / \lvert \nabla \rho(b) \rvert$. Khi đó $\rho(p) = 0$. Với $x$ như trong @eq:otex-cone, ta lấy tích phân của $\nabla \rho$ dọc theo đoạn thẳng từ $p$ đến $x$:
$$ \rho(x) \ge \lvert \nabla \rho(b) \rvert \bigl( \tfrac12 - \tfrac14 \bigr) \lvert x - p \rvert > 0 . $$

**Bước 2: một đĩa ở ngoài.** Cho $d = d(z) < r_0 / 7$. Lấy $p \in \partial \Omega$ sao cho $\lvert z - p \rvert = d$, và đặt $\nu = \nu(p)$. Ta khẳng định rằng hình cầu $B(z + 5 d \nu, d/2)$ không có điểm chung với $\Omega$. Một điểm $x$ của hình cầu này có dạng $p + (z - p) + 5 d \nu + e$ với $\lvert e \rvert < d/2$. Vậy $\operatorname{Re} \langle x - p, \nu \rangle \ge 5 d - \frac32 d = \frac72 d$, và $\lvert x - p \rvert \le \frac{13}{2} d < r_0$. Đây chính là tình huống của @eq:otex-cone.

**Bước 3: một hàm trên đường thẳng.** Gọi $E$ là tập mở gồm tất cả các $\tau \in \mathbb{C}$ sao cho $z + \tau \nu \in \Omega$. Theo Bước 2, hàm $f(\tau) = (5 d)^2 / (\tau - 5 d)^2$ chỉnh hình trên $E$, và $f(0) = 1$. Trong tọa độ cực quanh $5 d$, ta có
$$ \int_E \lvert f \rvert^2 \, d\lambda \le 625 \, d^4 \int_{d/2}^\infty \frac{2 \pi \varrho}{\varrho^4} \, d\varrho = 2500 \, \pi d^2 . $$

**Bước 4: thác triển.** Sau một phép tịnh tiến và một phép đổi tọa độ unita, ta có $z = 0$ và $\nu$ là vectơ đơn vị thứ nhất. Theo @thm:berg-transform, việc này không làm thay đổi $K_\Omega(z, z)$. Gọi $R$ là đường kính của $\Omega$. Như trong chứng minh của @cor:otex-point, ta thác triển $f$ qua $n - 1$ bước, và cái giá của mỗi bước là thừa số $\pi R^2$. Kết quả $F \in \mathcal{O}(\Omega)$ có $F(z) = 1$. Vậy
$$ K_\Omega(z, z) \ge \frac{1}{\lVert F \rVert^2} \ge \frac{1}{(\pi R^2)^{n-1} \; 2500 \, \pi \, d(z)^2} . $$
Với $d(z) \ge r_0 / 7$, hàm hằng 1 cho ta $K_\Omega(z, z) \ge 1/\lambda(\Omega)$, và số này không nhỏ hơn $(r_0/7)^2 / (\lambda(\Omega) \, d(z)^2)$.
:::

Vậy $\log K_\Omega(z, z)$ là một hàm đa điều hòa dưới dần đến $\infty$ tại mọi điểm biên. Trong đĩa, $\pi K_\Delta(z, z) = (1 - \lvert z \rvert^2)^{-2}$ xấp xỉ bằng $1/(4 d(z)^2)$ ở gần biên, nên số mũ 2 là đúng với $n = 1$.

::: check chk:otex-suita
1. Vì sao @cor:otex-suita không cần giả thiết nào về biên của $D$?
2. Cho $D = \Delta \setminus \{0\}$ và $a \in D$. Bất đẳng thức @eq:otex-suita có là một đẳng thức tại $a$ hay không?
3. Chỉ ra rằng $c_A(a) = c_A(r/a)\, r / \lvert a \rvert^2$ đối với hình vành khăn $A$. Ánh xạ nào cho ta đẳng thức này?
:::
