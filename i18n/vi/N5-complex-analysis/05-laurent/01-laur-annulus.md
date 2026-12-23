---
title: Chuỗi Laurent
source: content/N5-complex-analysis/05-laurent/01-laur-annulus.md
source_hash: "a97080ea"
translator: agent
reviewed_by: ""
---

Một chuỗi lũy thừa hội tụ trên một đĩa. Một chuỗi theo các lũy thừa âm của $z - a$ là một chuỗi lũy thừa theo $w = 1/(z - a)$, nên nó hội tụ bên ngoài một đĩa. Một chuỗi có cả hai loại lũy thừa hội tụ ở nơi cả hai phần cùng hội tụ, và tập này là một hình vành khăn.

## Hình vành khăn và chuỗi Laurent

::: definition def:laur-annulus (Hình vành khăn)
Cho $a \in \mathbb{C}$ và $0 \le r < R \le \infty$. **Hình vành khăn** có tâm $a$ và các bán kính $r$ và $R$ là tập mở
$$ A(a; r, R) = \{ z \in \mathbb{C} : r < |z - a| < R \} . $$
:::

::: lean def:laur-annulus
:::

Với $r = 0$ hình vành khăn là đĩa thủng $D'(a, R) = D(a, R) \setminus \{a\}$. Với $R = \infty$ nó là phần bên ngoài của đĩa đóng $\bar D(a, r)$, và $A(a; 0, \infty)$ là mặt phẳng bỏ đi điểm $a$.

::: definition def:laur-laurent-series (Chuỗi Laurent)
Một **chuỗi Laurent** có tâm $a$ là một chuỗi
$$ \sum_{n = -\infty}^{\infty} c_n (z - a)^n $$ {#eq:laur-series}
với các hệ số phức $c_n$, $n \in \mathbb{Z}$. Nó hội tụ tại $z$ khi hai chuỗi $\sum_{n \ge 0} c_n (z - a)^n$ và $\sum_{n \ge 1} c_{-n} (z - a)^{-n}$ cùng hội tụ, và khi đó tổng của nó là tổng của hai tổng.
:::

::: lean def:laur-laurent-series
:::

Hai phần là phần không âm và phần âm của chuỗi. Đặt $1/R = \limsup |c_n|^{1/n}$ và $r = \limsup |c_{-n}|^{1/n}$, các giới hạn lấy khi $n \to \infty$. Theo công thức Cauchy và Hadamard (@thm:cps-cauchy-hadamard), phần không âm hội tụ tuyệt đối khi $|z - a| < R$ và phân kỳ khi $|z - a| > R$. Phần âm là chuỗi lũy thừa $\sum_{n \ge 1} c_{-n} w^n$ với $w = 1/(z - a)$, và bán kính của nó là $1/r$. Vậy nó hội tụ tuyệt đối khi $|z - a| > r$ và phân kỳ khi $|z - a| < r$.

Nếu $r < R$, chuỗi Laurent hội tụ tuyệt đối trên hình vành khăn $A(a; r, R)$, và hội tụ đều trên mỗi hình vành khăn đóng $\rho_1 \le |z - a| \le \rho_2$ với $r < \rho_1 \le \rho_2 < R$. Mỗi phần có tổng chỉnh hình, theo @thm:cps-holomorphic và quy tắc dây chuyền. Vậy tổng của một chuỗi Laurent là chỉnh hình trên hình vành khăn hội tụ của nó. Bên ngoài hình vành khăn đóng nó phân kỳ. Nếu $r > R$ nó không hội tụ ở đâu cả, và nếu $r = R$ nó chỉ có thể hội tụ trên đường tròn $|z - a| = r$.

::: example ex:laur-geometric (Một chuỗi có cả hai phần)
Chuỗi $\sum_{n \ge 1} z^{-n} 2^{-n} + \sum_{n \ge 0} z^n 3^{-n}$ có $r = 1/2$ và $R = 3$. Trên hình vành khăn $1/2 < |z| < 3$ cả hai chuỗi hình học đều hội tụ, và tổng là
$$ \frac{1/(2z)}{1 - 1/(2z)} + \frac{1}{1 - z/3} = \frac{1}{2z - 1} + \frac{3}{3 - z} . $$
Tổng là một hàm hữu tỉ có cực điểm tại $1/2$ và $3$, trên hai đường tròn bao hình vành khăn.
:::

## Định lý Laurent

Điều ngược lại là định lý chính của mục. Mỗi hàm chỉnh hình trên một hình vành khăn là tổng của một chuỗi Laurent ở đó. Chứng minh bắt đầu từ công thức Cauchy cho hai đường tròn, @eq:cif-annulus, và khai triển mỗi tích phân thành một chuỗi hình học, như Chương 4 đã làm cho một đường tròn. @fig:laur-two-circles cho thấy hai đường tròn.

::: figure fig:laur-two-circles {fig=n5-laur-two-circles width=0.5}
Hình vành khăn $A(a; r, R)$ với $r = 1$ và $R = 3$, các đường tròn $C(a, \rho_1)$ và $C(a, \rho_2)$ với $\rho_1 = 1.5$ và $\rho_2 = 2.5$, và một điểm $z$ với $|z - a| = 2$ nằm giữa chúng. Trên đường tròn ngoài $|z - a| / |\zeta - a| = 0.8$, và trên đường tròn trong $|\zeta - a| / |z - a| = 0.75$. Cả hai tỉ số đều nhỏ hơn $1$, nên cả hai chuỗi hình học đều hội tụ.
:::

::: theorem thm:laur-laurent (Định lý Laurent) {lean="none: Mathlib has no Laurent expansion on an annulus"}
Cho $f$ chỉnh hình trên hình vành khăn $A = A(a; r, R)$. Khi đó
$$ f(z) = \sum_{n = -\infty}^{\infty} c_n (z - a)^n \quad (z \in A), \qquad c_n = \frac{1}{2\pi i} \oint_{C(a, \rho)} \frac{f(\zeta)}{(\zeta - a)^{n + 1}} \, d\zeta , $$ {#eq:laur-coefficients}
trong đó $\rho$ là một bán kính bất kỳ với $r < \rho < R$. Các hệ số không phụ thuộc vào $\rho$. Chuỗi hội tụ tuyệt đối trên $A$, và hội tụ đều trên mỗi hình vành khăn đóng $\rho_1 \le |z - a| \le \rho_2$ với $r < \rho_1 \le \rho_2 < R$.
:::

::: proof
Với mỗi $n$ hàm $\zeta \mapsto f(\zeta) (\zeta - a)^{-n - 1}$ chỉnh hình trên $A$. Theo @eq:cint-annulus các tích phân của nó trên hai đường tròn trong $A$ có tâm $a$ bằng nhau, nên $c_n$ không phụ thuộc vào $\rho$.

Cho $z \in A$, và chọn $\rho_1$ và $\rho_2$ với $r < \rho_1 < |z - a| < \rho_2 < R$. Viết $C_1 = C(a, \rho_1)$ và $C_2 = C(a, \rho_2)$. Theo @eq:cif-annulus, với $a$ thay cho $c$,
$$ f(z) = \frac{1}{2\pi i} \oint_{C_2} \frac{f(\zeta)}{\zeta - z} \, d\zeta - \frac{1}{2\pi i} \oint_{C_1} \frac{f(\zeta)}{\zeta - z} \, d\zeta . $$
Trên $C_2$ đặt $q_2 = |z - a| / \rho_2 < 1$. Chuỗi hình học
$$ \frac{1}{\zeta - z} = \frac{1}{\zeta - a} \cdot \frac{1}{1 - \frac{z - a}{\zeta - a}} = \sum_{n = 0}^{\infty} \frac{(z - a)^n}{(\zeta - a)^{n + 1}} $$
có các số hạng với môđun không quá $q_2^n/\rho_2$. Nhân với $f(\zeta)$, hàm bị chặn trên $C_2$. Tiêu chuẩn M cho sự hội tụ đều trên $C_2$, nên ta có thể lấy tích phân từng số hạng (@prop:cint-uniform-limit). Tích phân thứ nhất trở thành $\sum_{n \ge 0} c_n (z - a)^n$.

Trên $C_1$ đặt $q_1 = \rho_1 / |z - a| < 1$. Bây giờ ta khai triển theo các lũy thừa của $(\zeta - a)/(z - a)$:
$$ -\frac{1}{\zeta - z} = \frac{1}{z - a} \cdot \frac{1}{1 - \frac{\zeta - a}{z - a}} = \sum_{m = 1}^{\infty} \frac{(\zeta - a)^{m - 1}}{(z - a)^m} . $$
Các số hạng có môđun không quá $q_1^{m-1}/|z - a|$, và chuỗi hội tụ đều trên $C_1$. Lại lấy tích phân từng số hạng. Số hạng thứ hai trở thành
$$ \sum_{m = 1}^{\infty} (z - a)^{-m} \, \frac{1}{2\pi i} \oint_{C_1} f(\zeta) (\zeta - a)^{m - 1} \, d\zeta = \sum_{m = 1}^{\infty} c_{-m} (z - a)^{-m} . $$
Vậy chuỗi Laurent hội tụ tới $f(z)$ tại mỗi điểm của $A$. Khi đó hai phần của nó hội tụ trên toàn bộ $A$, nên các bán kính trong phần thảo luận sau @def:laur-laurent-series thỏa $1/\limsup |c_n|^{1/n} \ge R$ và $\limsup |c_{-n}|^{1/n} \le r$. Sự hội tụ tuyệt đối và đều suy ra từ phần thảo luận đó.
:::

Công thức @eq:laur-coefficients với $n \ge 0$ trông giống công thức @eq:cif-coefficients cho các hệ số Taylor. Nhưng $c_n$ không phải là $f^{(n)}(a)/n!$, vì $f$ không nhất thiết xác định tại $a$. Nếu $f$ chỉnh hình trên toàn bộ đĩa $D(a, R)$, thì với $n \le -1$ hàm dưới dấu tích phân $f(\zeta)(\zeta - a)^{-n-1}$ chỉnh hình trên đĩa, và định lý Cauchy cho $c_n = 0$. Khi đó chuỗi Laurent là chuỗi Taylor.

## Tính duy nhất và độ lớn của các hệ số

::: proposition prop:laur-uniqueness (Tính duy nhất của chuỗi Laurent) {lean="none: needs the uniform convergence of a Laurent series on circles and an integration term by term; the proof is long"}
Cho $\sum_{n \in \mathbb{Z}} b_n (z - a)^n$ hội tụ tới $f(z)$ tại mỗi điểm của hình vành khăn $A(a; r, R)$. Khi đó $b_n = c_n$ với mọi $n$, với $c_n$ như trong @eq:laur-coefficients.
:::

::: proof
Chuỗi hội tụ trên $A$, nên như trên nó hội tụ đều trên mỗi đường tròn $C(a, \rho)$ với $r < \rho < R$. Nhân với $(z - a)^{-k-1}$, hàm bị chặn trên đường tròn, và lấy tích phân từng số hạng. Theo @prop:cint-circle-powers chỉ số hạng với $n - k - 1 = -1$ cho tích phân khác không, và
$$ \frac{1}{2\pi i} \oint_{C(a, \rho)} \frac{f(z)}{(z - a)^{k + 1}} \, dz = \sum_{n} b_n \, \frac{1}{2\pi i} \oint_{C(a, \rho)} (z - a)^{n - k - 1} \, dz = b_k . $$
:::

Vậy mọi phương pháp tạo ra một chuỗi Laurent của $f$ trên hình vành khăn đều tạo ra chính chuỗi Laurent đó. Mục tiếp theo dùng điều này để tính chuỗi từ các chuỗi lũy thừa đã biết, không cần tích phân.

Các hệ số tuân theo các ước lượng Cauchy, giờ đây với cả $n$ dương và âm.

::: proposition prop:laur-coefficients (Ước lượng các hệ số)
Cho $f$ chỉnh hình trên $A(a; r, R)$, cho $r < \rho < R$, và cho $M(\rho)$ là giá trị lớn nhất của $|f|$ trên $C(a, \rho)$. Khi đó với mọi $n \in \mathbb{Z}$,
$$ |c_n| \le \frac{M(\rho)}{\rho^n} . $$ {#eq:laur-estimate}
:::

::: proof
Đường tròn có độ dài $2\pi\rho$, và trên nó $|f(\zeta) (\zeta - a)^{-n-1}| \le M(\rho) \rho^{-n-1}$. Áp dụng ước lượng theo độ dài @thm:cint-estimate cho @eq:laur-coefficients.
:::

::: lean prop:laur-coefficients
:::

Với $n < 0$ cận là $M(\rho) \rho^{|n|}$, nhỏ khi $\rho$ nhỏ và $M(\rho)$ vẫn bị chặn. Đây là ý tưởng của định lý Riemann trong @sec:laur-classification.

::: pitfall pit:laur-which-annulus (Một hàm có nhiều chuỗi Laurent)
Một chuỗi Laurent thuộc về một hình vành khăn, không thuộc về một hàm. Hàm $1/(z(z - 1))$ có một chuỗi Laurent trên $0 < |z| < 1$ và một chuỗi khác trên $|z| > 1$, như mục tiếp theo cho thấy. Tính duy nhất đúng trên mỗi hình vành khăn, không đúng giữa các hình vành khăn khác nhau.
:::

::: check chk:laur-annulus
1. Chuỗi $\sum_{n \in \mathbb{Z}} 2^{-|n|} z^n$ hội tụ ở đâu? Tìm tổng của nó.
2. Cho $f$ chỉnh hình trên $A(0; 1, 3)$ với $|f| \le 5$ ở đó. Chứng tỏ rằng $|c_n| \le 5 \cdot 2^{-n}$ với mọi $n$.
3. Vì sao một chuỗi Laurent không thể hội tụ trên $|z| < 1$ và cả trên $|z| > 2$ mà không hội tụ trên $1 < |z| < 2$?
:::
