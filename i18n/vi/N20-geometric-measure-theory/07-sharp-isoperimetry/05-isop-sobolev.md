---
title: "Bất đẳng thức Sobolev với hằng số tốt nhất"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/05-isop-sobolev.md
source_hash: "489b83db"
translator: agent
reviewed_by: ""
---

Bất đẳng thức Sobolev với $p = 1$ chặn chuẩn của $u$ trong $L^{n/(n-1)}$ bằng tích phân của $|\nabla u|$. N11 chứng minh nó với hằng số $\frac{1}{2\sqrt n}$. Với $u = 1_E$, hai vế là $|E|^{(n-1)/n}$ và $P(E)$. Vậy hằng số tốt nhất cho các tập đã biết, và công thức đối diện tích chuyển nó sang các hàm.

::: theorem thm:isop-sobolev (Bất đẳng thức Sobolev với hằng số tốt nhất khi $p = 1$)
Cho $u \in BV(\mathbb{R}^n)$. Khi đó $u \in L^{n/(n-1)}(\mathbb{R}^n)$ và
$$ \lVert u \rVert_{n/(n-1)} \le \frac{1}{n \omega_n^{1/n}} \, |Du|(\mathbb{R}^n) . $$ {#eq:isop-sobolev}
Có dấu bằng khi $u = 1_B$ với một hình cầu $B$, nên không thể có hằng số nào nhỏ hơn.
:::

::: proof
Đặt $p = \frac{n}{n-1}$ và $\kappa = \frac{1}{n \omega_n^{1/n}}$.

*Bước 1: $u \ge 0$.* Cho $g \ge 0$ với $\lVert g \rVert_n = 1$. Với một tập $A$ có độ đo hữu hạn, bất đẳng thức Hölder cho $\int_A g \le |A|^{1/p}$. Các tập $\{u > t\}$ với $t > 0$ có độ đo hữu hạn. Vậy theo định lý Tonelli, @thm:isop-inequality và @thm:fper-coarea, ta có
$$ \int u g \, dx = \int_0^\infty \int_{\{u > t\}} g \, dx \, dt \le \int_0^\infty |\{u > t\}|^{1/p} \, dt \le \kappa \int_0^\infty P(\{u > t\}) \, dt = \kappa \, |Du|(\mathbb{R}^n) . $$ {#eq:isop-layers}
Đặt $w = \min(u, m)$ với $m > 0$. Hàm này bị chặn và khả tích, nên $w \in L^p$. Nếu $w \ne 0$ thì lấy $g = w^{p-1} / \lVert w \rVert_p^{p-1}$. Vì $(p - 1) n = p$, nó có $\lVert g \rVert_n = 1$. Vậy $\lVert w \rVert_p = \int w g \le \int u g \le \kappa |Du|(\mathbb{R}^n)$. Cho $m \to \infty$.

*Bước 2: $u$ bất kỳ.* Với $t > 0$, tập $\{|u| > t\}$ là hợp của $\{u > t\}$ và $\{u < -t\}$. Phần bù của tập thứ hai là $\{u \ge -t\}$. Tập này khác $\{u > -t\}$ một tập có độ đo không, với mọi $t$ trừ ra không quá đếm được giá trị. Theo @prop:fper-union và @thm:fper-coarea, ta có
$$ |D|u||(\mathbb{R}^n) \le \int_0^\infty P(\{u > t\}) \, dt + \int_0^\infty P(\{u > -t\}) \, dt = |Du|(\mathbb{R}^n) . $$ {#eq:isop-absolute-value}
Vậy @eq:isop-sobolev cho $|u|$ kéo theo bất đẳng thức này cho $u$. Trường hợp $u = 1_B$ là trường hợp dấu bằng trong @thm:isop-inequality.
:::

Hai bất đẳng thức này tương đương. Ta đã chứng minh bất đẳng thức cho các hàm từ bất đẳng thức cho các tập. Nếu ta đặt $u = 1_E$ vào @eq:isop-sobolev thì ta được lại bất đẳng thức cho các tập. Chứng minh của Mục 7.3 đã đi cùng bước này theo chiều ngược lại: @prop:isop-functions là @eq:isop-sobolev cho các hàm không âm trong $C_c^1(\mathbb{R}^n)$.

| $n$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- |
| hằng số tốt nhất $\frac{1}{n \omega_n^{1/n}}$ | $0.2821$ | $0.2068$ | $0.1677$ |
| hằng số $\frac{1}{2 \sqrt n}$ của N11 | $0.3536$ | $0.2887$ | $0.2500$ |

Một hàm trong $W^{1,1}(\mathbb{R}^n)$ khác $0$ không bao giờ cho dấu bằng, vì theo @exr:isop-extremal chỉ các bội của $1_B$ mới cho dấu bằng. Nhưng hằng số này cũng là tốt nhất cho các hàm đó. Lấy $u_\varepsilon(x) = \min \big( 1, \frac1\varepsilon (1 + \varepsilon - |x|)^+ \big)$, một hàm giảm từ $1$ xuống $0$ giữa hai bán kính $1$ và $1 + \varepsilon$. Khi đó $\int |\nabla u_\varepsilon| = \frac{\omega_n}{\varepsilon} \big( (1 + \varepsilon)^n - 1 \big) \to n \omega_n$, và $\lVert u_\varepsilon \rVert_{n/(n-1)} \to \omega_n^{(n-1)/n}$.

Với chuẩn của $\nabla u$ trong $L^p$ khi $1 < p < n$, hằng số tốt nhất là một hằng số khác, và có những hàm cho dấu bằng. Talenti tìm ra nó bằng phép sắp xếp lại của mục tiếp theo [@talenti1976].

::: check chk:isop-sobolev
1. Hai bất đẳng thức nào trong @eq:isop-layers phải là đẳng thức nếu $u$ cho dấu bằng trong @eq:isop-sobolev?
2. Kiểm tra @eq:isop-sobolev với $n = 2$ và hình nón $u(x) = (1 - |x|)^+$.
3. Cho $u = 1_{B} - 1_{B'}$ với hai hình cầu có cùng bán kính và có bao đóng rời nhau. Có dấu bằng trong @eq:isop-sobolev không?
:::
