---
title: "Nghiệm tích phân"
source: content/N9-partial-differential-equations/10-conservation-laws/02-pcs-integral.md
source_hash: "bb7c9bf7"
translator: agent
reviewed_by: ""
---

Như trong @sec:pfo-generalized, ta nhân phương trình với một hàm $\psi \in C^1(\mathbb{R} \times [0, \infty))$ có giá compact, với các giá trị tại $t = 0$ không nhất thiết bằng $0$. Nếu $u$ là một nghiệm lớp $C^1$ trên $\mathbb{R} \times [0, \infty)$ thì phép lấy tích phân từng phần chuyển mọi đạo hàm sang $\psi$. Phương trình còn lại có nghĩa với các hàm bị chặn.

::: definition def:pcs-integral-solution (Nghiệm tích phân)
Cho $f \in C^1(\mathbb{R})$, và cho $g$ bị chặn và đo được trên $\mathbb{R}$. Một hàm đo được bị chặn $u$ trên $\mathbb{R} \times (0, \infty)$ là một **nghiệm tích phân** của @eq:pcs-law nếu
$$ \iint \big( u\psi_t + f(u)\psi_x \big) \, dx \, dt + \int_{-\infty}^\infty g(x)\psi(x, 0) \, dx = 0 $$ {#eq:pcs-integral}
với mọi hàm $\psi$ lớp $C^1$ trên $\mathbb{R} \times [0, \infty)$ có giá compact.
:::

::: lean def:pcs-integral-solution
:::

Nhiều sách gọi đây là *nghiệm yếu*. Định nghĩa bỏ qua những thay đổi của $u$ trên một tập có độ đo $0$. Một nghiệm tích phân thuộc lớp $C^1$ trên một tập mở thì thỏa mãn phương trình trên tập đó. Thật vậy, với các hàm thử $\psi$ trên tập này, @eq:pcs-integral cho $\iint (u_t + f(u)_x)\psi = 0$, nên hàm liên tục $u_t + f(u)_x$ bằng $0$.

Trong thực hành, ta kiểm tra riêng phương trình với $t > 0$ và riêng dữ kiện. Với một hàm $w(t)$, ta viết $w(t) \to c$ khi $t \to 0$ *với hầu hết $t$* nếu có một tập $N \subset (0, \infty)$ có độ đo $0$ sao cho $w(t) \to c$ khi $t \to 0$ với $t \notin N$.

::: lemma lem:pcs-start (Dữ kiện) {lean="none: needs a cutoff in time with integrals of the data over bounded intervals, a computation not done here"}
Cho $u$ bị chặn và đo được, cho $\iint (u\psi_t + f(u)\psi_x) \, dx \, dt = 0$ với mọi hàm thử $\psi$ trên $\mathbb{R} \times (0, \infty)$, và cho
$$ \int_{-R}^R |u(x, t) - g(x)| \, dx \to 0 \quad \text{khi } t \to 0 \text{ với hầu hết } t , \text{ với mỗi } R > 0 . $$ {#eq:pcs-data}
Khi đó $u$ là một nghiệm tích phân của @eq:pcs-law.
:::

::: proof
Cho $\psi$ như trong định nghĩa, và cho $\chi_\delta \in C^1(\mathbb{R})$ là một hàm không giảm, bằng $0$ khi $t \le \delta$ và bằng $1$ khi $t \ge 2\delta$. Khi đó $\psi\chi_\delta$ là một hàm thử, nên
$$ \iint \big( u\psi_t + f(u)\psi_x \big) \chi_\delta \, dx \, dt + \int_\delta^{2\delta} \chi_\delta'(t) \Big( \int u\psi \, dx \Big) dt = 0 . $$
Khi $\delta \to 0$, số hạng thứ nhất dần tới tích phân không có $\chi_\delta$, theo định lý hội tụ bị trội. Theo @eq:pcs-data, tích phân bên trong của số hạng thứ hai dần tới $\int g(x)\psi(x, 0) \, dx$ khi $t \to 0$ với hầu hết $t$. Vì $\chi_\delta' \ge 0$ và $\int \chi_\delta' = 1$, số hạng thứ hai là một trung bình của các giá trị này trên $[\delta, 2\delta]$ và có cùng giới hạn.
:::

## Tốc độ của một bước nhảy

Bây giờ cho $u$ nhảy dọc theo một đường cong $x = \sigma(t)$, trong đó $\sigma$ thuộc lớp $C^1$ trên một khoảng mở $I$. Cho $D \subset \mathbb{R} \times I$ là một tập mở chứa một đoạn của đường cong, và cho $D_-$ và $D_+$ là các phần của $D$ nơi $x < \sigma(t)$ và nơi $x > \sigma(t)$. Ta nói $u$ có một bước nhảy dọc theo đường cong trong $D$ nếu

- hàm $u$ bị chặn, và thuộc lớp $C^1$ với $u_t + f(u)_x = 0$ trong $D_-$ và trong $D_+$;
- các giới hạn $u_-(t)$ và $u_+(t)$ của $u(x, t)$ khi $x \to \sigma(t)$ từ bên trái và từ bên phải tồn tại tại mỗi điểm của đường cong trong $D$, và chúng liên tục theo $t$.

Bước nhảy có thể bằng $0$: ta cho phép $u_- = u_+$. Với một đại lượng $q$, ta viết $[q] = q_+ - q_-$ cho giá trị bên phải trừ giá trị bên trái. Chẳng hạn $[f(u)] = f(u_+) - f(u_-)$. @fig:pcs-jump minh họa tình huống này.

::: figure fig:pcs-jump {fig=n9-pcs-jump width=0.6}
Một đường cong $x = \sigma(t)$ trong mặt phẳng $(x, t)$, với giới hạn $u_-$ ở bên trái và $u_+$ ở bên phải. Vectơ $(1, -\sigma'(t))$ vuông góc với đường cong. Hình tròn là giá của một hàm thử.
:::

::: theorem thm:pcs-rankine-hugoniot (Tốc độ của một bước nhảy) {lean="none: needs the divergence theorem on the two sides of a C1 curve in the plane, which Mathlib does not have"}
Cho $f \in C^1(\mathbb{R})$ và cho $u$ có một bước nhảy dọc theo đường cong $x = \sigma(t)$ trong $D$. Khi đó
$$ \iint \big( u\psi_t + f(u)\psi_x \big) \, dx \, dt = \int_I \big( \sigma'(t) \, [u] - [f(u)] \big) \, \psi(\sigma(t), t) \, dt $$ {#eq:pcs-jump-integral}
với mọi hàm thử $\psi$ trên $D$. Vậy vế trái bằng $0$ với mọi hàm $\psi$ như vậy khi và chỉ khi
$$ \sigma'(t) \, [u] = [f(u)] $$ {#eq:pcs-rankine-hugoniot}
tại mỗi điểm của đường cong trong $D$.
:::

::: proof
Ta lấy tích phân trên miền $x < \sigma(t) - \varepsilon$ trước, rồi cho $\varepsilon \to 0$, và làm tương tự ở bên phải.

Cho $\psi$ là một hàm thử trên $D$, và đặt $u\psi = 0$ bên ngoài $D$. Trên $D_-$, phương trình cho $u\psi_t + f(u)\psi_x = (u\psi)_t + (f(u)\psi)_x$.

Với $\varepsilon > 0$ và $t \in I$, đặt $m(t) = \int_{-\infty}^{\sigma(t) - \varepsilon} u\psi \, dx$. Hàm $u\psi$ thuộc lớp $C^1$ trên miền $x < \sigma(t)$ và bằng $0$ khi $|x|$ lớn. Vậy $m$ khả vi, và nó bằng $0$ gần hai đầu mút của $I$. Đạo hàm của nó là
$$ m'(t) = \int_{-\infty}^{\sigma(t) - \varepsilon} (u\psi)_t \, dx + \sigma'(t) \, (u\psi)(\sigma(t) - \varepsilon, t) . $$
Tích phân của $(f(u)\psi)_x$ trên cùng nửa đường thẳng đó là $(f(u)\psi)(\sigma(t) - \varepsilon, t)$. Ta cộng hai số hạng và lấy tích phân theo $t$. Vì $\int_I m' \, dt = 0$ nên
$$ \int_I \int_{-\infty}^{\sigma(t) - \varepsilon} \big( u\psi_t + f(u)\psi_x \big) \, dx \, dt = \int_I \big( f(u) - \sigma'(t)u \big) \, \psi \, \Big|_{x = \sigma(t) - \varepsilon} \, dt . $$
Bây giờ cho $\varepsilon \to 0$. Mọi hàm dưới dấu tích phân đều bị chặn và triệt tiêu bên ngoài một tập compact cố định. Vậy định lý hội tụ bị trội cho tích phân trên miền $x < \sigma(t)$ ở vế trái, và $f(u_-) - \sigma'u_-$ nhân với $\psi(\sigma(t), t)$ ở vế phải.

Trên nửa đường thẳng $x > \sigma(t)$, các số hạng biên có dấu ngược lại, nên phần này cho $-(f(u_+) - \sigma'u_+)$. Tổng của hai phần là @eq:pcs-jump-integral. Nếu biểu thức trong ngoặc ở @eq:pcs-jump-integral bằng $0$ thì vế trái cũng vậy. Nếu biểu thức trong ngoặc khác $0$ tại một điểm nào đó của đường cong thì nó có dấu cố định gần điểm này, vì nó liên tục. Với một hàm thử $\psi \ge 0$ có giá nhỏ quanh điểm đó và $\psi > 0$ tại điểm đó, tích phân khác $0$.
:::

Phương trình @eq:pcs-rankine-hugoniot là **điều kiện Rankine-Hugoniot**. Khi $[u] \ne 0$, nó nói rằng tốc độ $s = \sigma'$ của một bước nhảy là
$$ s = \frac{f(u_+) - f(u_-)}{u_+ - u_-} , $$ {#eq:pcs-speed}
tức là độ dốc của dây cung của đồ thị $f$ giữa $u_-$ và $u_+$. Theo định lý giá trị trung bình, đó là tốc độ $f'(w)$ của một giá trị $w$ nằm giữa $u_-$ và $u_+$.

::: example ex:pcs-speeds (Hai thông lượng)
1. Với phương trình Burgers, $s = \frac{u_+^2 - u_-^2}{2(u_+ - u_-)} = \frac12 (u_- + u_+)$, trung bình của hai giá trị. Dữ kiện $1$ khi $x < 0$ và $0$ khi $x > 0$ có nghiệm tích phân $u = 1$ khi $x < \frac t2$ và $u = 0$ khi $x > \frac t2$. Nghiệm nhận dữ kiện theo nghĩa của @eq:pcs-data, vì $\int |u(x, t) - g| \, dx = \frac t2$.
2. Với thông lượng giao thông, $s = 1 - u_- - u_+$. Với $u_- = \alpha$ và $u_+ = 1$, tốc độ này là $-\alpha$, tức là tốc độ của cuối hàng xe trong @sec:pcs-opening.
:::

Nếu $[u] = 0$ thì điều kiện đúng với mọi đường cong. Vậy một hàm liên tục thỏa mãn phương trình ở cả hai phía của một đường cong thì thỏa mãn phương trình tích phân, ngay cả khi các đạo hàm của nó nhảy.

Về sau, nhiều đường cong sẽ gặp nhau tại một điểm $p$. Một điểm đơn lẻ không gây hại gì. Cho $u$ bị chặn, và cho phương trình tích phân đúng với mọi hàm thử có giá không chứa $p$. Cho $\omega_r$ là một hàm lớp $C^1$ bằng $0$ trên hình tròn bán kính $r$ quanh $p$ và bằng $1$ bên ngoài hình tròn bán kính $2r$, với $0 \le \omega_r \le 1$ và $|\nabla \omega_r| \le \frac2r$. Ta dùng $\psi\omega_r$. Các số hạng chứa $\nabla \omega_r$ không vượt quá một hằng số nhân $\frac1r$ trên một tập có diện tích $4\pi r^2$, nên chúng dần tới $0$ cùng với $r$. Từ đó suy ra phương trình tích phân cho $\psi$. Lập luận tương tự cũng đúng cho các bất đẳng thức của @sec:pcs-entropy.

::: pitfall pit:pcs-multiply (Cùng một phương trình trơn, một luật khác)
Nhân phương trình Burgers với $u$. Với $u$ trơn, kết quả $(\frac12 u^2)_t + (\frac13 u^3)_x = 0$ tương đương với phương trình ban đầu tại những nơi $u \ne 0$. Với các bước nhảy, đó là một luật khác, với một tốc độ khác (@exr:pcs-other-law). Đại lượng được bảo toàn quyết định luật nào là đúng.
:::

::: check chk:pcs-integral
1. Tìm tốc độ của một bước nhảy từ $u_- = 2$ tới $u_+ = -1$ với các thông lượng $\frac12 u^2$ và $u^3$.
2. Cho $f(u) = bu$. Những tốc độ nào có thể xảy ra? So sánh với @ex:pfo-jump.
3. Hàm $u = 0$ khi $x < \frac t2$ và $u = 1$ khi $x > \frac t2$ có phải là một nghiệm tích phân của phương trình Burgers không?
:::
