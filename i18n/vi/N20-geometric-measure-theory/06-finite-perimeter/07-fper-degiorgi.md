---
title: "Định lý cấu trúc De Giorgi"
source: content/N20-geometric-measure-theory/06-finite-perimeter/07-fper-degiorgi.md
source_hash: "73146029"
translator: agent
reviewed_by: ""
---

Tại một điểm của biên rút gọn, các pháp tuyến phù hợp với nhau trong các hình cầu nhỏ. Mục này cho thấy khi đó chính tập hợp trông giống một nửa không gian, và độ đo $|D1_E|$ là diện tích của biên rút gọn.

Với $x \in U$ và $r > 0$, đặt $E_{x,r} = \{ \frac{y - x}{r} : y \in E \}$. Đó là $E$ nhìn qua một kính lúp đặt tại $x$, và nó là một tập con của $\frac{U - x}{r}$. Với một vectơ đơn vị $\nu$, đặt $H_\nu = \{ z \in \mathbb{R}^n : z \cdot \nu < 0 \}$, và gọi $\nu^\perp$ là mặt phẳng biên của nó.

::: theorem thm:fper-degiorgi (De Giorgi)
Cho $n \ge 2$, và cho $E$ có chu vi hữu hạn địa phương trong tập mở $U \subset \mathbb{R}^n$.

1. Cho $x \in \partial^*E$ và $\nu = \nu_E(x)$. Khi $r \to 0$, ta có $E_{x,r} \to H_\nu$ trong $L^1_{\mathrm{loc}}(\mathbb{R}^n)$, và
$$ r^{1-n} \int_U \varphi \Big( \frac{y - x}{r} \Big) \, d|D1_E|(y) \to \int_{\nu^\perp} \varphi \, d\mathcal{H}^{n-1} \qquad \text{với mọi } \varphi \in C_c(\mathbb{R}^n) . $$ {#eq:fper-blow-up}
Nói riêng, $\frac{P(E; B(x, r))}{\omega_{n-1} r^{n-1}} \to 1$.
2. Biên rút gọn là $(n-1)$-khả trường, và
$$ |D1_E| = \mathcal{H}^{n-1} \llcorner \partial^*E , \qquad D1_E = -\nu_E \, \mathcal{H}^{n-1} \llcorner \partial^*E . $$ {#eq:fper-structure}
Tại mọi $x \in \partial^*E$, mặt phẳng $\nu_E(x)^\perp$ là mặt phẳng tiếp xúc xấp xỉ của $\partial^*E$.
:::

Đây là **định lý cấu trúc De Giorgi**. Biên rút gọn của một tập có chu vi hữu hạn được phủ bởi một số đếm được các mặt thuộc lớp $C^1$, sai khác một tập có độ đo không (@thm:rcfb-c1). Diện tích của nó là chu vi. @fig:fper-blowup cho thấy phần thứ nhất.

::: figure fig:fper-blowup {fig=n20-fper-blowup width=0.95}
Tập của @ex:fper-bubbles trong hình tròn đơn vị quanh $0$, được phóng to $1$, $4$ và $16$ lần. Đó là các tập $E_{0,r}$ với $r = 1, \frac14, \frac1{16}$. Hình cuối cùng là nửa mặt phẳng $H_\nu$ với $\nu = (0, 1)$. Mỗi hình trong ba hình đầu đều có những hình tròn ở gần $0$, nhưng chúng trở nên nhỏ so với hình vẽ.
:::

*Kế hoạch chứng minh.* Các tập $E_{x,r}$ có chu vi bị chặn trong mỗi hình cầu, nên chúng có các giới hạn. Ở giới hạn, pháp tuyến là hằng $\nu$, và điều này buộc giới hạn là một nửa không gian. Các cận cho mật độ đặt $0$ lên biên của nửa không gian đó. Sau đó Chương 4 cho tính khả trường.

::: proof
*Bước 1: đổi tỉ lệ.* Cho $x \in \partial^*E$, $\nu = \nu_E(x)$, và viết $F_r = E_{x,r}$. Với $X \in C_c^1(\frac{U - x}{r}; \mathbb{R}^n)$, đặt $Y(y) = X(\frac{y - x}{r})$. Khi đó $\operatorname{div} Y = \frac1r (\operatorname{div} X)(\frac{y - x}{r})$, và phép đổi biến cho $\int_{F_r} \operatorname{div} X \, dz = r^{1-n} \int_E \operatorname{div} Y \, dy$. Vậy với mỗi tập Borel $A$ có bao đóng compact và với $r$ nhỏ, ta có
$$ D1_{F_r}(A) = r^{1-n} D1_E(x + rA) , \qquad |D1_{F_r}|(A) = r^{1-n} |D1_E|(x + rA) . $$ {#eq:fper-scaling}
Vế trái của @eq:fper-blow-up là $\int \varphi \, d|D1_{F_r}|$.

*Bước 2: một giới hạn.* Cho $r_j \to 0$. Theo @lem:fper-density, ta có $P(F_{r_j}; B(0, R)) \le 2n \omega_n R^{n-1}$ với mỗi $R$ và mọi $j$ lớn. Vậy theo @thm:fper-compactness, một dãy con của $F_{r_j}$ hội tụ trong $L^1_{\mathrm{loc}}(\mathbb{R}^n)$ đến một tập $F$ có chu vi hữu hạn địa phương, và $D1_{F_{r_j}} \to D1_F$ yếu-sao. Theo @thm:hcov-weak-compactness, ta cũng có thể giả sử $|D1_{F_{r_j}}| \to \lambda$ yếu-sao với một độ đo Radon $\lambda$.

Đặt $K = \overline{B}(0, R)$ với $\lambda(\partial K) = 0$, điều này đúng với mọi $R$, trừ một số đếm được. Theo @prop:hcov-weak-limits, ta có $D1_{F_{r_j}}(K) \to D1_F(K)$ và $|D1_{F_{r_j}}|(K) \to \lambda(K)$. Theo @eq:fper-scaling và @eq:fper-normal-limit, thương của $-\nu \cdot D1_{F_{r_j}}(K)$ và $|D1_{F_{r_j}}|(K)$ tiến đến $1$. Do đó
$$ \lambda(K) = -\nu \cdot D1_F(K) \le |D1_F|(K) \le \lambda(K) . $$ {#eq:fper-no-loss}
Bất đẳng thức cuối cùng là phần 3 của @prop:hcov-weak-limits, nói rằng $|D1_F| \le \lambda$ với mọi tập Borel. Vậy ta có đẳng thức. Vì $R$ có thể lớn tùy ý, nên $\lambda = |D1_F|$. Ta cũng có $\int_K (1 - \nu \cdot \nu_F) \, d|D1_F| = 0$, nên $\nu_F = \nu$ hầu khắp nơi đối với $|D1_F|$, và $D1_F = -\nu \lambda$.

*Bước 3: một pháp tuyến hằng cho một nửa không gian.* Đặt $u_\varepsilon = 1_F * \rho_\varepsilon$. Theo @eq:fper-parts, ta có $\nabla u_\varepsilon(z) = -\nu \int \rho_\varepsilon(z - y) \, d\lambda(y)$. Vậy $u_\varepsilon$ không thay đổi theo các hướng trực giao với $\nu$, và nó không tăng theo hướng $\nu$. Nó có dạng $u_\varepsilon(z) = g_\varepsilon(z \cdot \nu)$ với một hàm giảm $g_\varepsilon$. Với một dãy $\varepsilon \to 0$, ta có $u_\varepsilon \to 1_F$ hầu khắp nơi. Vậy $1_F(z) = g(z \cdot \nu)$ hầu khắp nơi, với một hàm giảm $g$ chỉ có các giá trị $0$ và $1$. Do đó $F = \{ z \cdot \nu < a \}$ với một $a \in [-\infty, \infty]$ nào đó.

*Bước 4: mặt phẳng chứa $0$.* Các cận @eq:fper-volume-density đúng cho $E$ trong $B(x, r_j R)$ với $j$ lớn. Sau khi đổi tỉ lệ và lấy giới hạn, ta được $|F \cap B(0, R)| \ge c R^n$ và $|B(0, R) \setminus F| \ge c R^n$ với mọi $R > 0$. Nếu $a > 0$ thì cận thứ hai sai với $R < a$. Nếu $a < 0$ thì cận thứ nhất sai với $R < |a|$. Vậy $a = 0$, $F = H_\nu$, và $\lambda = \mathcal{H}^{n-1} \llcorner \nu^\perp$ theo @prop:fper-lipschitz.

Mỗi dãy $r_j \to 0$ có một dãy con với cùng giới hạn này. Vậy sự hội tụ đúng khi $r \to 0$. Mặt cầu $\partial B(0, 1)$ là một tập có độ đo không đối với $\lambda$, và phần 2 của @prop:hcov-weak-limits cho $r^{1-n} P(E; B(x, r)) \to \mathcal{H}^{n-1}(\nu^\perp \cap B(0, 1)) = \omega_{n-1}$.

*Bước 5: độ đo.* Theo @prop:fper-reduced-full và phần 1, độ đo $\mu = |D1_E|$ thỏa mãn giả thiết của @thm:rcfb-measure với $m = n - 1$, $T_x = \nu_E(x)^\perp$ và $\Theta(x) = 1$. Định lý đó cũng đúng cho một độ đo Radon trên một tập mở, như @sec:rcfb-area nói. Vậy có một tập Borel $(n-1)$-khả trường $M \subset U$ với $\mu = \mathcal{H}^{n-1} \llcorner M$. Ta so sánh $M$ với $\partial^*E$. Thứ nhất, $\mathcal{H}^{n-1}(M \setminus \partial^*E) = \mu(M \setminus \partial^*E) = 0$. Thứ hai, đặt $N = \partial^*E \setminus M$. Khi đó $\mu(N) = 0$. Tại mỗi $x \in N$, mật độ $\Theta^{n-1}(\mu, x)$ là $1$ theo phần 1. Vậy phần 1 của @thm:hcov-density-comparison cho $\mathcal{H}^{n-1}(N) \le \mu(N) = 0$. Do đó $\mu = \mathcal{H}^{n-1} \llcorner \partial^*E$, và $\partial^*E$ là khả trường. Bây giờ @eq:fper-blow-up nói rằng $\nu_E(x)^\perp$ là mặt phẳng tiếp xúc xấp xỉ tại mỗi $x \in \partial^*E$.
:::

Bước 2 là chỗ mà biên rút gọn được dùng đến. Nói chung, một giới hạn của các độ đo có thể mất biến phân, như các tập điểm ảnh cho thấy. Ở đây không có gì bị mất, vì các pháp tuyến phù hợp với nhau.

Với $n = 1$, định lý đúng với $\mathcal{H}^0$, tức là độ đo đếm. Theo @prop:fper-line, ở gần một điểm của $\partial^*E$, tập này là một nửa đường thẳng.

::: example ex:fper-bubbles (Nhiều hình tròn nhỏ ở gần một điểm)
Cho $E \subset \mathbb{R}^2$ là hợp của $\{ y < \frac{x^2}{2} \}$ và của các hình tròn $D_j$ có tâm $(0, 2^{-j})$ và bán kính $\frac12 4^{-j}$ với $j \ge 1$. Các hình tròn này rời nhau, và chúng không gặp parabol. Hỏi có $0 \in \partial^*E$ không?

Một hình tròn $D_j$ chỉ gặp $\overline{B}(0, r)$ nếu $2^{-j} - \frac12 4^{-j} \le r$, vậy chỉ nếu $2^{-j} \le 2r$. Độ dài của các đường tròn này có tổng
$$ \sum_{2^{-j} \le 2r} \pi 4^{-j} \le \tfrac43 \pi (2r)^2 = \tfrac{16}{3} \pi r^2 . $$
Độ đo $D1_E$ là tổng các độ đo của các phần, vì các hợp hữu hạn hội tụ đến $E$ và tổng mọi độ dài là hữu hạn. Cung parabol trong hình tròn có độ dài $2r + O(r^3)$, và các pháp tuyến của nó tiến đến $(0, 1)$. Vậy thương trong @eq:fper-normal-limit tiến đến $(0, 1)$, và $0 \in \partial^*E$ với $\nu_E(0) = (0, 1)$. Nhưng không lân cận nào của $0$ có biên là một đường cong duy nhất. Biên rút gọn không nhất thiết là một mặt ở gần mỗi điểm của nó. Nó chỉ trông giống một mặt theo nghĩa các độ đo.
:::

::: check chk:fper-degiorgi
1. Bước nào của chứng minh không dùng được tại đỉnh của một hình vuông, và giới hạn của $E_{x,r}$ ở đó là gì?
2. Hãy tìm mật độ của $E$ tại một điểm $x \in \partial^*E$.
3. Cho $E$ là tập của @ex:fper-bubbles. Phần 2 của định lý nói gì về $P(E; B(0, 1))$?
:::
