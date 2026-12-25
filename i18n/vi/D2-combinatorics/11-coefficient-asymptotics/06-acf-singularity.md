---
title: Giải tích kỳ dị
source: content/D2-combinatorics/11-coefficient-asymptotics/06-acf-singularity.md
source_hash: "715bff64"
translator: agent
reviewed_by: ""
---

## Thang chuẩn {#sec:acf-singularity-link link=N1}

Mục này nối chương với [[binomial-series|chuỗi nhị thức]] và [[gamma-function|hàm gamma]] của N1. Chuỗi Catalan có một căn bậc hai tại điểm kỳ dị trội $1/4$ của nó, và không có cực điểm. Các hệ số của nó mang thừa số $n^{-3/2}$, trong khi một cực điểm cấp $m$ cho $n^{m-1}$. Cả hai trường hợp thuộc cùng một họ, các lũy thừa $(1 - z)^{-\alpha}$. Theo chuỗi nhị thức của N1 (@thm:binomial-series), với $\lvert z \rvert < 1$,
$$ (1 - z)^{-\alpha} = \sum_{n \ge 0} \binom{n + \alpha - 1}{n} z^n , \qquad \binom{n + \alpha - 1}{n} = \frac{\alpha (\alpha + 1) \cdots (\alpha + n - 1)}{n!} . $$ {#eq:acf-scale-coefficients}

::: theorem thm:acf-standard-scale (Thang chuẩn)
Cho $\alpha$ là một số thực khác $0, -1, -2, \dots$. Khi đó
$$ [z^n] \, (1 - z)^{-\alpha} \sim \frac{n^{\alpha - 1}}{\Gamma(\alpha)} . $$ {#eq:acf-standard-scale}
Với $\alpha = 0, -1, -2, \dots$ hàm là một đa thức, và các hệ số của nó bằng 0 khi $n > -\alpha$.
:::

::: proof
Ta chứng minh định lý cho các số nguyên và các nửa số nguyên lẻ, là các trường hợp chương này dùng. Cho $c_n(\alpha)$ là hệ số. Từ @eq:acf-scale-coefficients,
$$ \frac{c_n(\alpha + 1)}{c_n(\alpha)} = \frac{\alpha + n}{\alpha} \sim \frac{n}{\alpha} . $$
Vì $\Gamma(\alpha + 1) = \alpha \Gamma(\alpha)$, nếu định lý đúng với $\alpha$ thì nó đúng với $\alpha + 1$, và với $\alpha \ne 0$ thì cũng đúng theo chiều ngược lại. Với $\alpha = 1$ các hệ số bằng 1, và $\Gamma(1) = 1$. Vậy định lý đúng với $\alpha = 1, 2, 3, \dots$. Với $\alpha = \tfrac12$, hệ số là $\binom{2n}{n}/4^n$, và công thức Stirling (@thm:stirling) cho
$$ \binom{2n}{n} = \frac{(2n)!}{(n!)^2} \sim \frac{\sqrt{4\pi n} \, (2n/e)^{2n}}{2\pi n \, (n/e)^{2n}} = \frac{4^n}{\sqrt{\pi n}} . $$
Vậy $c_n(\tfrac12) \sim n^{-1/2}/\sqrt\pi$, và $\Gamma(\tfrac12) = \sqrt\pi$ theo N1. Đi lên và đi xuống từng bước 1 cho mọi $\alpha = \tfrac12 + k$ với $k$ nguyên. Trường hợp tổng quát dùng một tính chất của hàm gamma, $\Gamma(n + \alpha)/\Gamma(n + 1) \sim n^{\alpha - 1}$, với $c_n(\alpha) = \Gamma(n + \alpha)/\bigl(\Gamma(\alpha) \, \Gamma(n + 1)\bigr)$.
:::

::: lean thm:acf-standard-scale
:::

Trường hợp hay dùng nhất là $\alpha = -\tfrac12$. Ở đây $\Gamma(-\tfrac12) = \Gamma(\tfrac12)/(-\tfrac12) = -2\sqrt\pi$, nên
$$ [z^n] \sqrt{1 - z} \sim -\frac{1}{2\sqrt\pi \, n^{3/2}} . $$ {#eq:acf-sqrt}
@fig:acf-scale cho thấy thang này. Trên thang lôgarit theo cả $n$ và hệ số, mỗi $\alpha$ cho một đường thẳng có hệ số góc $\alpha - 1$. Một điểm kỳ dị tại $\rho$ thay cho 1 nhân các hệ số với $\rho^{-n}$, vì $[z^n] f(z/\rho) = \rho^{-n} [z^n] f(z)$.

::: figure fig:acf-scale {fig=d2-acf-scale width=0.9}
Giá trị tuyệt đối của các hệ số của $(1 - z)^{-\alpha}$ với $\alpha = -\tfrac12, \tfrac12, 1, 2, 3$, với $n$ từ 1 tới 1000, trên các thang lôgarit. Mỗi dãy gần với một đường thẳng có hệ số góc $\alpha - 1$, và các đường nét đứt là $n^{\alpha - 1}/\lvert \Gamma(\alpha) \rvert$. Các hệ số với $\alpha = -\tfrac12$ âm, và chúng giảm như $n^{-3/2}$.
:::

::: proposition prop:acf-catalan (Các số Catalan)
$C_n \sim 4^n / \bigl(\sqrt\pi \, n^{3/2}\bigr)$.
:::

::: proof
Theo D1, $C(z) = \bigl(1 - \sqrt{1 - 4z}\bigr)/(2z)$, nên $C_n = -\tfrac12 [z^{n+1}] \sqrt{1 - 4z}$. Theo @eq:acf-sqrt với $z$ thay bằng $4z$, số này là
$$ C_n \sim \frac12 \cdot \frac{4^{n+1}}{2\sqrt\pi \, (n + 1)^{3/2}} \sim \frac{4^n}{\sqrt\pi \, n^{3/2}} . $$
:::

::: lean prop:acf-catalan
:::

Tỉ số của $C_n$ với công thức bằng $0.81$ khi $n = 5$, $0.90$ khi $n = 10$ và $0.99$ khi $n = 100$, như @fig:acf-catalan cho thấy. Nó tiến tới 1 như $1 - \frac{9}{8n}$, nên sai số tương đối là $O(1/n)$, như với các hệ số nhị thức.

## Định lý chuyển

Hàm Catalan là một căn bậc hai chính xác. Hàm Motzkin thì không: $\sqrt{1 - 2z - 3z^2} = \sqrt{1 + z} \sqrt{1 - 3z}$, và thừa số $\sqrt{1 + z}$ giải tích gần $z = 1/3$ nhưng không phải là hằng số. Gần điểm kỳ dị, một hàm thuộc loại này có một khai triển
$$ A(z) = c_0 + c_1 (1 - z/\rho)^{1/2} + c_2 (1 - z/\rho) + c_3 (1 - z/\rho)^{3/2} + \cdots , $$
và các hệ số của mỗi số hạng có được từ @thm:acf-standard-scale. Các lũy thừa nguyên là đa thức và không đóng góp gì khi $n$ lớn. Định lý biện minh cho cách đọc từng số hạng này là **định lý chuyển** của P. Flajolet và A. Odlyzko [@flajoletodlyzko1990]. Định lý cần $A$ giải tích trên một miền lớn hơn đĩa một chút, một [miền Delta]{.idx}: một đĩa $\lvert z \rvert < R$ với $R > \rho$, bỏ đi một hình nêm mỏng quanh nửa đường thẳng từ $\rho$ đi ra ngoài. Trong một miền như vậy, căn bậc hai có một giá trị duy nhất.

::: theorem thm:acf-transfer (Định lý chuyển cho căn bậc hai) {lean="none: Delta domains and Hankel contours, long"}
Cho $A$ giải tích trên một miền Delta tại $\rho > 0$, và giả sử khi $z \to \rho$ trong miền này,
$$ A(z) = c_0 + c_1 \sqrt{1 - z/\rho} + O(1 - z/\rho) . $$
Khi đó
$$ [z^n] A(z) = -\frac{c_1}{2\sqrt\pi} \, \rho^{-n} n^{-3/2} \bigl(1 + O(n^{-1/2})\bigr) . $$ {#eq:acf-transfer}
Nếu số hạng $O$ có thêm một khai triển theo các lũy thừa của $\sqrt{1 - z/\rho}$ thì sai số là $O(1/n)$.
:::

Ta phát biểu định lý mà không chứng minh. Nó là trường hợp $\alpha = -\tfrac12$ của định lý của Flajolet và Odlyzko, định lý chuyển mỗi số hạng của một khai triển gần $\rho$ theo các lũy thừa của $(1 - z/\rho)$ thành một số hạng của khai triển các hệ số. Chứng minh của nó lấy tích phân trên một chu tuyến đi theo biên của miền Delta, và thuộc về giải tích phức (N5). Phương pháp này là **giải tích kỳ dị**: tìm các điểm kỳ dị trội, khai triển hàm gần mỗi điểm, và đọc ra các hệ số từng số hạng một bằng @thm:acf-standard-scale.

::: example ex:acf-motzkin (Các số Motzkin)
Theo @eq:smb-motzkin, $M(z) = \bigl(1 - z - \sqrt{1 + z} \sqrt{1 - 3z}\bigr)/(2z^2)$. Các điểm kỳ dị là $1/3$ và $-1$, nên $\rho = 1/3$ và tốc độ tăng là 3. Gần $1/3$, $\sqrt{1 + z} \to 2/\sqrt3$ và $1/(2z^2) \to 9/2$, nên
$$ M(z) = c_0 - 3\sqrt3 \, \sqrt{1 - 3z} + O(1 - 3z) , $$
và @thm:acf-transfer cho $M_n \sim \dfrac{3\sqrt3}{2\sqrt\pi} \, 3^n n^{-3/2}$. Tỉ số của $M_n$ với dạng này bằng $0.80$ tại $n = 10$ và $0.98$ tại $n = 100$.
:::

Các bước tương tự cho các số Schröder của @eq:smb-schroeder, với $\rho = 3 - 2\sqrt2$ và tốc độ tăng $3 + 2\sqrt2 \approx 5.83$, trong @exr:acf-schroeder. @fig:acf-catalan so sánh ba dãy với các dạng tiệm cận của chúng.

::: figure fig:acf-catalan {fig=d2-acf-catalan width=0.9}
Tỉ số của mỗi số đếm với dạng tiệm cận $C \rho^{-n} n^{-3/2}$ của nó, cho các số Catalan, Motzkin và Schröder với $n$ tới 200, trên thang lôgarit theo $n$. Ba tỉ số, được tô màu, tiến tới 1 từ phía dưới, với sai số cỡ $1/n$. Các đường cong của số Catalan và số Schröder gần như trùng nhau.
:::

Với các [[unlabelled-rooted-tree|cây có gốc không gán nhãn]] của Chương 7 không có dạng đóng. Chuỗi $H(z)$ của chúng thỏa mãn $H = z \exp\bigl(H(z) + \sum_{k \ge 2} H(z^k)/k\bigr)$ theo @eq:smb-rooted-trees, và các số hạng với $k \ge 2$ giải tích trên một đĩa lớn hơn. Điểm kỳ dị đến từ nghiệm của một phương trình $H = z e^{H} \cdot E(z)$, nghiệm này có một điểm kỳ dị căn bậc hai tại điểm $\rho$ nơi định lý hàm ẩn không còn đúng. G. Pólya chứng minh năm 1937 rằng $h_n \sim C \rho^{-n} n^{-3/2}$ [@polya1937], và R. Otter tìm ra các hằng số năm 1948 [@otter1948]:
$$ \frac1\rho \approx 2.955765 , \qquad C \approx 0.439924 . $$
Tỉ số của $h_n$ với dạng này bằng $1.015$ khi $n = 10$ và $1.001$ khi $n = 100$. Chương 12 nghiên cứu các phương trình như vậy bằng phép nghịch đảo Lagrange.

::: check chk:acf-singularity-link
1. Tìm dạng tiệm cận của $\binom{2n}{n}$ từ $(1 - 4z)^{-1/2}$, và của $[z^n](1 - z)^{-3/2}$.
2. Tìm dạng tiệm cận của các hệ số của $\sqrt{1 - 2z}/(1 - z)$. Điểm kỳ dị nào là trội?
3. Chứng minh rằng $\Gamma(-\tfrac12) = -2\sqrt\pi$, và tìm dạng tiệm cận của $[z^n](1 - z)^{3/2}$.
:::
