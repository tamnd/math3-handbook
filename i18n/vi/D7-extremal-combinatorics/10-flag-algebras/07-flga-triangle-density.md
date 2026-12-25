---
title: "Tam giác và cạnh"
source: content/D7-extremal-combinatorics/10-flag-algebras/07-flga-triangle-density.md
source_hash: "70346765"
translator: agent
reviewed_by: ""
---

## Những cặp mật độ nào xuất hiện?

Cho $\varphi$ là một giới hạn đồ thị, trong lớp mọi đồ thị. Giới hạn này cho hai số, mật độ cạnh $\rho = \varphi(K_2)$ và mật độ tam giác $\tau = \varphi(K_3)$. Những điểm $(\rho, \tau)$ nào của hình vuông đơn vị xuất hiện? @fig:flga-triangle-density cho câu trả lời.

::: figure fig:flga-triangle-density {fig=d7-flga-triangle-density width=0.85}
Miền các cặp gồm mật độ cạnh $\rho$ và mật độ tam giác $\tau$. Biên trên là $\tau = \rho^{3/2}$. Biên dưới bằng 0 cho đến $\rho = \frac12$, và sau đó là đường cong Razborov, một chuỗi các cung nối các điểm ứng với các đồ thị Turán. Parabol nét đứt là cận Goodman, $\tau = \rho(2\rho - 1)$. Parabol này chỉ chạm biên dưới tại các điểm đó.
:::

*Biên trên.* Muốn có nhiều tam giác thì phải có nhiều cạnh. Theo @exr:sset-lovasz-steps, một đồ thị có $\binom x2$ cạnh, với $x \ge 3$ là số thực, có không quá $\binom x3$ tam giác. Nếu một đồ thị trên $n$ đỉnh có $\rho \binom n2$ cạnh với $\rho > 0$ cố định, thì $x = (\sqrt\rho + o(1))\, n$. Do đó mật độ tam giác không vượt quá $\rho^{3/2} + o(1)$. Một clique trên $\sqrt\rho\, n$ đỉnh, với các đỉnh còn lại cô lập, cho thấy đây là giá trị đúng.

*Parabol.* Theo @thm:flga-cauchy-schwarz với $f = e$, ta có $\rho^2 \le \varphi([\![ e^2 ]\!]) = \varphi(\frac13 D_2 + D_3)$. Kết hợp với mật độ cạnh $\rho = \varphi(\frac13 D_1 + \frac23 D_2 + D_3)$, ta được $\tau \ge \rho (2\rho - 1)$. Các bước chi tiết nằm trong @exr:flga-many-triangles. Với một đồ thị hữu hạn có $n \ge 3$ đỉnh, @prop:tur-triangle-count cho mật độ tam giác một cận nhỏ hơn một chút, là $\rho (2\rho - 1) - \frac{2 \rho (1 - \rho)}{n - 2}$. Với $\rho > \frac12$, số $\rho (2\rho - 1)$ là số dương.

Khi nào parabol là chặt? Trong chứng minh, phương sai của các bậc phải bằng 0, và $D_1$ phải có mật độ 0. Do đó hầu như không có ba đỉnh nào sinh ra đúng một cạnh, như trong một đồ thị nhiều phần đầy đủ. Với $t$ phần bằng nhau, ta có $\rho = 1 - \frac1t$ và $\tau = (1 - \frac1t)(1 - \frac2t)$, và đây là một điểm của parabol. Giữa hai giá trị như vậy của $\rho$, parabol không chặt.

## Các phần không bằng nhau

Với $\rho$ nằm giữa $1 - \frac1t$ và $1 - \frac1{t+1}$, lấy một đồ thị nhiều phần đầy đủ có $t$ phần lớn bằng nhau và một phần nhỏ hơn.

::: proposition prop:flga-unequal-parts (Một phần nhỏ)
Cho $t \ge 1$ và $1 - \frac1t \le \rho \le 1 - \frac1{t+1}$. Đặt
$$ w = \sqrt{t \bigl( t - \rho (t + 1) \bigr)} , \qquad c = \frac{t + w}{t(t+1)} . $$
Khi $n \to \infty$, xét các đồ thị $(t+1)$-phần đầy đủ có $n$ đỉnh, gồm $t$ phần có $\lfloor cn \rfloor$ đỉnh, và một phần nữa gồm các đỉnh còn lại. Mật độ cạnh của các đồ thị này tiến tới $\rho$, và mật độ tam giác của chúng tiến tới
$$ g(\rho) = \frac{(t - 1)(t - 2w)(t + w)^2}{t^2 (t + 1)^2} . $$ {#eq:flga-razborov-curve}
:::

::: proof
Với $\rho \le 1 - \frac{1}{t+1} = \frac{t}{t+1}$, số dưới dấu căn lớn hơn hoặc bằng 0, và với $\rho \ge 1 - \frac1t$, số đó không vượt quá 1. Do đó $0 \le w \le 1$, và $\frac{1}{t+1} \le c \le \frac1t$. Phần cuối cùng có tỉ lệ số đỉnh $c' = 1 - tc \in [0, c]$. Với $t = 1$ và $\rho = 0$, phần này là rỗng.

Hai đỉnh ngẫu nhiên không kề nhau nếu chúng nằm trong cùng một phần. Do đó trong giới hạn, mật độ cạnh là $1 - tc^2 - (1 - tc)^2 = 2tc - t(t+1) c^2$. Số $c$ là một nghiệm của $t(t+1) c^2 - 2tc + \rho = 0$, vì các nghiệm là $\frac{t \pm \sqrt{t^2 - \rho t (t+1)}}{t(t+1)}$. Do đó mật độ này bằng $\rho$.

Một tam giác có các đỉnh nằm trong ba phần khác nhau. Mật độ tam giác là $3! \bigl( \binom t3 c^3 + \binom t2 c^2 c' \bigr)$, và số này bằng
$$ t(t-1)c^2 \bigl( (t - 2) c + 3 (1 - tc) \bigr) = t (t - 1) c^2 \bigl( 3 - 2(t+1) c \bigr) . $$
Ở đây $2(t+1)c = \frac{2(t + w)}{t}$, nên nhân tử cuối cùng là $\frac{t - 2w}{t}$. Với $c^2 = \frac{(t+w)^2}{t^2(t+1)^2}$, ta được @eq:flga-razborov-curve.
:::

::: theorem thm:flga-razborov (Razborov, được phát biểu mà không chứng minh)
Cho $t \ge 1$ và $1 - \frac1t \le \rho \le 1 - \frac{1}{t+1}$. Mọi giới hạn đồ thị $\varphi$ với $\varphi(K_2) = \rho$ đều có $\varphi(K_3) \ge g(\rho)$, với $g$ trong @eq:flga-razborov-curve.
:::

Do đó cách xây dựng trong @prop:flga-unequal-parts là tốt nhất có thể với mọi $\rho$ [@razborov2008]. Với $t = 1$, công thức cho $g(\rho) = 0$, đúng như mong đợi. Với $\rho = 1 - \frac1t$, ta có $w = 1$, và $g$ có giá trị $\frac{(t-1)(t-2)}{t^2}$ đúng bằng giá trị của parabol tại điểm đó. Giữa các điểm này, đường cong nằm phía trên parabol. Mỗi cung đều lõm. Chứng minh dùng đại số cờ cùng với một công cụ mới, là một phép lấy đạo hàm. Công cụ này cho biết các mật độ thay đổi như thế nào khi ta xóa một đỉnh hoặc một cạnh của một giới hạn có $\tau$ nhỏ nhất.

::: example ex:flga-sixty (Mật độ cạnh 60 phần trăm)
Cho $\rho = 0.6$. Khi đó $t = 2$, và $w = \sqrt{2(2 - 1.8)} = \sqrt{0.4} \approx 0.632$. Từ đó $c \approx 0.439$, nên đồ thị có hai phần, mỗi phần gồm khoảng $43.9$ phần trăm số đỉnh, và một phần gồm $12.3$ phần trăm số đỉnh. Theo @eq:flga-razborov-curve, ta có $g(0.6) = \frac{(2 - 2w)(2 + w)^2}{36} \approx 0.1415$. Parabol chỉ cho $0.6 \cdot 0.2 = 0.12$. Biên trên là $0.6^{3/2} \approx 0.465$.
:::

## Các clique lớn hơn

Câu hỏi tương tự với $K_r$ thay cho $K_3$ có cùng các đồ thị cực trị. L. Lovász và M. Simonovits nêu giả thuyết rằng với mọi $r \ge 3$, các đồ thị trong @prop:flga-unequal-parts có mật độ $K_r$ nhỏ nhất trong mọi giới hạn có mật độ cạnh $\rho$. Với $r = 3$, đây là @thm:flga-razborov. V. Nikiforov chứng minh trường hợp $r = 4$ và cho một chứng minh mới với $r = 3$ [@nikiforov2011]. C. Reiher chứng minh giả thuyết với mọi $r$ [@reiher2016]. Các định lý này được phát biểu mà không chứng minh. Trước đó, B. Bollobás đã chỉ ra rằng hàm tuyến tính từng khúc đi qua các điểm ứng với các đồ thị Turán là một cận dưới [@bollobas1976].

::: check chk:flga-triangle-density
1. Những giá trị $t$ và $w$ nào ứng với $\rho = \frac34$, và $g(\frac34)$ bằng bao nhiêu?
2. Tìm một dãy đồ thị có $\rho = \frac12$ và có $\tau$ lớn nhất có thể. Khi đó $\tau$ bằng bao nhiêu?
3. Trong hình, mọi cung của biên dưới đều nằm phía trên parabol. @thm:flga-razborov nói gì về một điểm nằm giữa parabol và cung?
:::
