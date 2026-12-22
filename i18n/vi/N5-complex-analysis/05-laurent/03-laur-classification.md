---
title: Điểm bất thường cô lập
source: content/N5-complex-analysis/05-laurent/03-laur-classification.md
source_hash: "40b090fd"
translator: agent
reviewed_by: ""
---

Một hàm như $\sin z / z$, $1/z^2$ hay $e^{1/z}$ chỉnh hình gần $0$ nhưng không xác định tại $0$. Chuỗi Laurent trên một đĩa thủng quanh điểm đó cho biết hàm hành xử thế nào ở đó.

## Ba loại

::: definition def:laur-isolated (Điểm bất thường cô lập)
Cho $f$ chỉnh hình trên một đĩa thủng $D'(a, r) = \{ 0 < |z - a| < r \}$ với $r > 0$. Khi đó $a$ là một **điểm bất thường cô lập** của $f$. Hàm có thể xác định tại $a$ hoặc không, và giá trị của nó tại đó không quan trọng.
:::

::: lean def:laur-isolated
:::

Theo @thm:laur-laurent với hình vành khăn $A(a; 0, r)$, hàm có một chuỗi Laurent
$$ f(z) = \sum_{n = -\infty}^{\infty} c_n (z - a)^n \quad (0 < |z - a| < r) . $$ {#eq:laur-punctured}

::: definition def:laur-principal-part (Phần chính)
**Phần chính** của $f$ tại điểm bất thường cô lập $a$ là phần âm $\sum_{n \ge 1} c_{-n} (z - a)^{-n}$ của chuỗi @eq:laur-punctured.
:::

::: lean def:laur-principal-part
:::

Phần âm của @eq:laur-punctured hội tụ khi $|z - a| > 0$, theo phần thảo luận sau @def:laur-laurent-series với $r = 0$. Vậy phần chính $P(z)$ chỉnh hình trên $\mathbb{C} \setminus \{a\}$, và $f - P$ là tổng của một chuỗi lũy thừa trên $D'(a, r)$. Với giá trị $c_0$ tại $a$, hàm $f - P$ chỉnh hình trên toàn bộ đĩa $D(a, r)$. Phần chính mang toàn bộ hành vi xấu của $f$ tại $a$, và ba loại dưới đây chỉ khác nhau ở phần này.

::: definition def:laur-removable (Điểm bất thường bỏ được)
Điểm bất thường cô lập $a$ của $f$ là một **điểm bất thường bỏ được** khi có một hàm $g$, chỉnh hình trên $D(a, r)$, với $g = f$ trên $D'(a, r)$.
:::

::: lean def:laur-removable
:::

::: definition def:laur-pole (Cực điểm)
Điểm bất thường cô lập $a$ của $f$ là một **cực điểm** khi phần chính của $f$ tại $a$ có ít nhất một và chỉ hữu hạn số hạng khác không.
:::

::: lean def:laur-pole
:::

::: definition def:laur-essential (Điểm bất thường cốt yếu)
Điểm bất thường cô lập $a$ của $f$ là một **điểm bất thường cốt yếu** khi phần chính của $f$ tại $a$ có vô hạn số hạng khác không.
:::

::: lean def:laur-essential
:::

Một điểm bất thường là bỏ được khi và chỉ khi phần chính của nó bằng $0$. Nếu phần chính bằng $0$, thì $g = f - P$ với $g(a) = c_0$ là hàm mở rộng. Nếu có một hàm mở rộng $g$, chuỗi Taylor của nó quanh $a$ hội tụ tới $f$ trên $D'(a, r)$, nên theo @prop:laur-uniqueness nó là chuỗi Laurent, và nó không có lũy thừa âm. Vậy mỗi điểm bất thường cô lập thuộc đúng một trong ba loại.

::: example ex:laur-types (Ba loại tại $0$)
1. Với $z \neq 0$, chuỗi của sin cho $\frac{\sin z}{z} = 1 - \frac{z^2}{3!} + \frac{z^4}{5!} - \cdots$. Phần chính bằng $0$, nên $0$ là một điểm bất thường bỏ được. Hàm mở rộng có giá trị $1$ tại $0$.
2. Hàm $\frac{1 + z}{z^2} = z^{-2} + z^{-1}$ có phần chính $z^{-2} + z^{-1}$ tại $0$, nên $0$ là một cực điểm.
3. Hàm $e^{1/z}$ có phần chính $\sum_{n \ge 1} z^{-n}/n!$ tại $0$, với vô hạn số hạng. Vậy $0$ là một điểm bất thường cốt yếu.
:::

@fig:laur-removable cho thấy hàm thứ nhất trên trục thực. Đồ thị của nó có một lỗ tại $0$, và hàm mở rộng lấp lỗ đó.

::: figure fig:laur-removable {fig=n5-laur-removable width=0.6}
Đồ thị của $\sin x / x$ với $-12 \le x \le 12$. Hàm không xác định tại $0$, nhưng nó dần tới $1$ ở đó, và điểm $(0, 1)$ lấp lỗ. Các không điểm nằm tại $x = k\pi$, $k \neq 0$.
:::

## Định lý Riemann

Làm sao thấy được một điểm bất thường là bỏ được mà không cần tính chuỗi Laurent? Chỉ cần $f$ bị chặn gần điểm đó.

::: theorem thm:laur-riemann-removable (Định lý Riemann về điểm bất thường bỏ được)
Cho $a$ là một điểm bất thường cô lập của $f$. Giả sử $|f(z)| \le M$ với $0 < |z - a| < s$, với một $s > 0$ nào đó. Khi đó $a$ là một điểm bất thường bỏ được của $f$. Tổng quát hơn, kết luận vẫn đúng khi $(z - a) f(z) \to 0$ khi $z \to a$.
:::

::: proof
Ta chứng minh dạng tổng quát. Cho $M(\rho)$ là giá trị lớn nhất của $|f|$ trên $C(a, \rho)$ với $\rho > 0$ nhỏ. Giả thiết nói rằng $\rho \, M(\rho) \to 0$ khi $\rho \to 0$. Với $n \ge 1$, @prop:laur-coefficients cho
$$ |c_{-n}| \le M(\rho) \, \rho^{n} = \rho M(\rho) \cdot \rho^{n - 1} \le \rho M(\rho) \quad (\rho \le 1) . $$
Vế phải dần tới $0$, và $c_{-n}$ không phụ thuộc vào $\rho$. Vậy $c_{-n} = 0$ với mỗi $n \ge 1$, và phần chính bằng $0$. Một hàm bị chặn thỏa $|(z - a) f(z)| \le M |z - a| \to 0$.
:::

::: lean thm:laur-riemann-removable
:::

Định lý có một dạng hữu ích. Cho $f$ chỉnh hình trên $D'(a, r)$ và liên tục tại $a$, hoặc chỉ bị chặn gần $a$. Khi đó $f$ mở rộng thành một hàm chỉnh hình trên $D(a, r)$, và hàm mở rộng giải tích tại $a$. Không cần điều kiện nào về đạo hàm tại $a$.

::: example ex:laur-riemann (Một thương có điểm bỏ được)
Cho $f(z) = (e^z - 1 - z)/z^2$ với $z \neq 0$. Gần $0$, chuỗi cho $|e^z - 1 - z| \le |z|^2 \sum_{n \ge 2} |z|^{n-2}/n! \le |z|^2 e^{|z|}$. Vậy $|f(z)| \le e$ với $0 < |z| < 1$, và @thm:laur-riemann-removable chứng tỏ rằng $0$ là bỏ được. Chuỗi cho giá trị $\frac12$ của hàm mở rộng tại $0$.
:::

::: pitfall pit:laur-real-bounded (Bị chặn trên trục thực là chưa đủ)
Hàm $f(z) = e^{-1/z^2}$ thỏa $0 < f(x) \le 1$ với $x \ne 0$ thực, và $f(x) \to 0$ khi $x \to 0$. Nhưng $0$ là một điểm bất thường cốt yếu, vì $e^{-1/z^2} = \sum_n (-1)^n z^{-2n}/n!$. Trên trục ảo $f(iy) = e^{1/y^2} \to \infty$. Định lý Riemann cần một cận trên cả một đĩa thủng.
:::

::: check chk:laur-classification
1. Phân loại điểm bất thường tại $0$ của $\frac{1 - \cos z}{z^2}$, của $\frac{\cos z}{z^3}$ và của $z \sin \frac1z$.
2. Tìm phần chính của $\frac{e^z}{z^2}$ tại $0$.
3. Cho $f$ chỉnh hình trên $D'(0, 1)$ với $|f(z)| \le |z|^{-1/2}$. Chứng tỏ rằng $0$ là bỏ được, nên thực ra $f$ bị chặn gần $0$.
:::
