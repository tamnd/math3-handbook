---
title: Phân tích Jordan
source: content/N6-measure/09-radon-nikodym/03-radn-jordan.md
source_hash: "8cd8dbb1"
translator: agent
reviewed_by: ""
---

Một phân tích Hahn $(P, N)$ cắt $\nu$ thành hai độ đo. Một độ đo chỉ thấy $P$, và độ đo kia chỉ thấy $N$.

::: definition def:radn-mutually-singular (Các độ đo kỳ dị lẫn nhau)
Hai độ đo $\lambda_1$ và $\lambda_2$ trên $\mathcal{A}$ là **kỳ dị lẫn nhau** nếu có một tập $E \in \mathcal{A}$ với $\lambda_1(E) = 0$ và $\lambda_2(X \setminus E) = 0$. Ta viết $\lambda_1 \perp \lambda_2$.
:::

Vậy $\lambda_1$ sống trên $X \setminus E$ và $\lambda_2$ sống trên $E$. Quan hệ này đối xứng: tập $X \setminus E$ cho thấy $\lambda_2 \perp \lambda_1$. Chẳng hạn $m \perp \delta_0$ trên $\mathbb{R}$, với $E = \{0\}$, nên cũng có $\delta_0 \perp m$.

::: theorem thm:radn-jordan (Phân tích Jordan)
Cho $\nu$ là một độ đo có dấu trên $(X, \mathcal{A})$ với một phân tích Hahn $(P, N)$. Khi đó
$$ \nu^+(A) = \nu(A \cap P) , \qquad \nu^-(A) = -\nu(A \cap N) \qquad (A \in \mathcal{A}) $$ {#eq:radn-jordan}
là các độ đo hữu hạn với $\nu = \nu^+ - \nu^-$ và $\nu^+ \perp \nu^-$, và chúng là cặp duy nhất như vậy. Nếu $\nu = \lambda_1 - \lambda_2$ với các độ đo hữu hạn bất kỳ $\lambda_1$ và $\lambda_2$, thì $\nu^+ \le \lambda_1$ và $\nu^- \le \lambda_2$.
:::

::: proof
Ánh xạ $A \mapsto \nu(A \cap P)$ cộng tính đếm được, và nó $\ge 0$ vì $P$ là tập dương. Nên $\nu^+$ là một độ đo hữu hạn, và $\nu^-$ cũng vậy. Vì $A$ là hợp rời của $A \cap P$ và $A \cap N$, nên $\nu(A) = \nu^+(A) - \nu^-(A)$. Ngoài ra $\nu^+(N) = 0$ và $\nu^-(P) = 0$, nên $\nu^+ \perp \nu^-$. Nếu $\nu = \lambda_1 - \lambda_2$, thì
$$ \nu^+(A) = \lambda_1(A \cap P) - \lambda_2(A \cap P) \le \lambda_1(A \cap P) \le \lambda_1(A) , $$
và tương tự $\nu^-(A) \le \lambda_2(A)$. @exr:radn-jordan-proof chứng minh tính duy nhất.
:::

Cặp $(\nu^+, \nu^-)$ là **phân tích Jordan của độ đo có dấu** $\nu$. Theo tính duy nhất trong @thm:radn-hahn, nó không phụ thuộc vào cách chọn $(P, N)$.

::: definition def:radn-total-variation (Biến phân toàn phần)
**Độ đo biến phân toàn phần** của một độ đo có dấu $\nu$ là $|\nu| = \nu^+ + \nu^-$.
:::

Khi đó $|\nu(A)| \le \nu^+(A) + \nu^-(A) = |\nu|(A)$, và một tập $A$ là tập không đối với $\nu$ đúng khi $|\nu|(A) = 0$. Số $|\nu|(X) = \nu(P) - \nu(N)$ là biến phân toàn phần của $\nu$. Khi $\nu$ có mật độ, các phần của nó cũng có mật độ.

::: proposition prop:radn-density-parts
Cho $f$ khả tích đối với $\mu$, và $\nu = f \cdot \mu$. Khi đó $\nu^+ = f^+ \cdot \mu$, $\nu^- = f^- \cdot \mu$ và $|\nu| = |f| \cdot \mu$.
:::

::: proof
Lấy phân tích Hahn $P = \{f \ge 0\}$ và $N = \{f < 0\}$. Khi đó $\nu^+(A) = \int_{A \cap P} f \, d\mu = \int_A f^+ \, d\mu$ và $\nu^-(A) = -\int_{A \cap N} f \, d\mu = \int_A f^- \, d\mu$. Cộng chúng lại, với $f^+ + f^- = |f|$.
:::

Với độ đo của @fig:radn-opening, $\nu^+([0, x]) = \int_0^x f^+ \, dm$ và $\nu^-([0, x]) = \int_0^x f^- \, dm$ được vẽ trong @fig:radn-jordan. Với không điểm $x_0 \approx 0.551$ của @sec:radn-signed và $\sin \pi x_0 = \sqrt{1 - 1/(4\pi^2)}$, các khối lượng toàn phần là $\nu^+(X) = 3 \sin \pi x_0 + \frac32 x_0 \approx 3.788$ và $\nu^-(X) = \nu^+(X) - \frac32 \approx 2.288$. Vậy $|\nu|(X) \approx 6.076$.

::: figure fig:radn-jordan {fig=n6-radn-jordan width=0.95}
Phân tích Jordan của $\nu = f \cdot m$, $f(x) = \pi \cos \pi x + \frac12$ trên $[0, 3]$. Các đường cong $x \mapsto \nu^+([0, x])$ và $x \mapsto \nu^-([0, x])$ tăng, và mỗi đường nằm ngang ở chỗ đường kia đi lên. Hiệu của chúng là $F(x) = \sin \pi x + \frac{x}{2}$, nét đứt, và tổng của chúng là $x \mapsto |\nu|([0, x])$, kết thúc ở $6.076$.
:::

Các đường cong của @fig:radn-jordan là các hàm tăng $p$ và $n$ của N3. Kết quả sau nói điều này cho mọi độ đo có dấu trên $\mathbb{R}$.

::: proposition prop:radn-distribution-jordan (Hai phân tích của Jordan)
Cho $\nu$ là một độ đo có dấu trên $\mathcal{B}(\mathbb{R})$, $F(x) = \nu((-\infty, x])$ và $a < b$. Khi đó $F \in BV[a, b]$, và các hàm $v$, $p$ và $n$ của @thm:bv-jordan là $v(x) = |\nu|((a, x])$, $p(x) = \nu^+((a, x])$ và $n(x) = \nu^-((a, x])$.
:::

::: proof
Cho $a = t_0 < \dots < t_k = x$, và $I_i = (t_{i-1}, t_i]$. Khi đó
$$ \sum_{i=1}^{k} |F(t_i) - F(t_{i-1})| = \sum_{i=1}^{k} |\nu(I_i)| \le \sum_{i=1}^{k} |\nu|(I_i) = |\nu|((a, x]) . $$
Vậy $F \in BV[a, b]$ và $v(x) \le |\nu|((a, x])$. Với chiều ngược lại, $F$ liên tục phải theo tính liên tục từ trên. Khi đó chứng minh của @prop:bv-variation-continuous ở phía bên phải cho thấy $v$ liên tục phải, và $p$ và $n$ cũng vậy. Theo @thm:omeas-stieltjes chúng là hàm phân phối của các độ đo hữu hạn $\mu_p$ và $\mu_n$ trên $(a, b]$. Vì $F(x) - F(a) = p(x) - n(x)$, các độ đo hữu hạn $\nu^+ + \mu_n$ và $\mu_p + \nu^-$ bằng nhau trên mỗi khoảng $(s, t] \subseteq (a, b]$. Theo @thm:salg-uniqueness chúng bằng nhau trên mọi tập Borel của $(a, b]$. Vậy $\nu = \mu_p - \mu_n$ ở đó. Các thu hẹp của $\nu^\pm$ về $(a, b]$ là phân tích Jordan của thu hẹp của $\nu$, nên @thm:radn-jordan cho $\nu^+ \le \mu_p$ và $\nu^- \le \mu_n$. Do đó $|\nu|((a, x]) \le p(x) + n(x) = v(x)$. Rồi $p$ và $n$ suy ra từ $p - n = F - F(a)$ và $p + n = v$.
:::

::: check chk:radn-jordan
1. Tìm $\nu^+$, $\nu^-$ và $|\nu|$ với $\nu = \delta_0 - 2\delta_1$.
2. $\nu \mapsto |\nu|(X)$ có phải là một chuẩn trên các độ đo có dấu trên $\mathcal{A}$ không?
3. Cho $\nu = f \cdot m$ trên $[0, 1]$ với $f(x) = 2x - 1$. Tìm $|\nu|([0, 1])$.
:::
