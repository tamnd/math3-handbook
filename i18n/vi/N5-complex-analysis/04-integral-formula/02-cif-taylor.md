---
title: Hàm chỉnh hình là giải tích
source: content/N5-complex-analysis/04-integral-formula/02-cif-taylor.md
source_hash: "68872f76"
translator: agent
reviewed_by: ""
---

Chương 2 đã chứng tỏ rằng một chuỗi lũy thừa chỉnh hình trong đĩa hội tụ của nó (@thm:cps-holomorphic). Công thức Cauchy cho điều ngược lại. Một hàm chỉnh hình là một chuỗi lũy thừa gần mỗi điểm, và chuỗi hội tụ trên đĩa lớn nhất quanh điểm đó nằm trong miền xác định.

## Chuỗi Taylor

Ý tưởng là khai triển trọng số $1/(\zeta - z)$ của @eq:cif-formula thành một chuỗi hình học theo $z - a$. Với $|z - a| < |\zeta - a|$,
$$ \frac{1}{\zeta - z} = \frac{1}{(\zeta - a) - (z - a)} = \frac{1}{\zeta - a} \cdot \frac{1}{1 - \frac{z - a}{\zeta - a}} = \sum_{n = 0}^{\infty} \frac{(z - a)^n}{(\zeta - a)^{n + 1}} . $$ {#eq:cif-geometric}

::: theorem thm:cif-analytic (Hàm chỉnh hình là giải tích)
Cho $f$ chỉnh hình trên một tập mở $U$, và cho $D(a, R) \subseteq U$ với $0 < R \le \infty$. Khi đó
$$ f(z) = \sum_{n = 0}^{\infty} a_n (z - a)^n \quad \text{với } |z - a| < R, \qquad a_n = \frac{1}{2\pi i} \oint_{C(a, r)} \frac{f(\zeta)}{(\zeta - a)^{n + 1}} \, d\zeta , $$ {#eq:cif-coefficients}
trong đó $r$ là một bán kính bất kỳ với $0 < r < R$. Các hệ số không phụ thuộc vào $r$, và $a_n = f^{(n)}(a)/n!$.
:::

::: proof
Cố định $z$ với $|z - a| < R$ và chọn $r$ với $|z - a| < r < R$. Đĩa đóng $\bar D(a, r)$ nằm trong $U$, nên @eq:cif-formula đúng. Với $\zeta$ trên $C(a, r)$ đặt $q = |z - a|/r < 1$. Số hạng thứ $n$ của @eq:cif-geometric nhân với $f(\zeta)$ có môđun không quá $M q^n / r$, trong đó $M$ là giá trị lớn nhất của $|f|$ trên đường tròn. Theo tiêu chuẩn M (@prop:cps-m-test), chuỗi hội tụ đều theo $\zeta$ trên đường tròn. Vậy có thể lấy tích phân từng số hạng (@prop:cint-uniform-limit):
$$ f(z) = \frac{1}{2\pi i} \oint_{C(a, r)} \sum_{n = 0}^{\infty} \frac{f(\zeta) (z - a)^n}{(\zeta - a)^{n + 1}} \, d\zeta = \sum_{n = 0}^{\infty} a_n(r) (z - a)^n , $$
với $a_n(r)$ là tích phân của @eq:cif-coefficients trên $C(a, r)$. Vậy trên $D(a, r)$ hàm $f$ là tổng của một chuỗi lũy thừa, và theo @prop:cps-coefficients các hệ số của nó là $a_n(r) = f^{(n)}(a)/n!$. Giá trị này không phụ thuộc vào $r$, nên một chuỗi dùng được cho mọi $z$ trong $D(a, R)$.
:::

::: lean thm:cif-analytic
:::

Đây là định lý làm cho giải tích phức khác với giải tích thực. Với một hàm thực, có đạo hàm tại mỗi điểm không cho đạo hàm cấp hai, và ngay cả một hàm có mọi đạo hàm cũng không nhất thiết là tổng của chuỗi Taylor của nó (@ex:ps-flat). Với một hàm phức, một đạo hàm phức tại mỗi điểm của một tập mở cho tất cả các đạo hàm.

::: corollary cor:cif-smooth (Đạo hàm mọi cấp)
Một hàm chỉnh hình trên một tập mở $U$ có đạo hàm phức mọi cấp trên $U$, và mỗi đạo hàm đó đều chỉnh hình. Phần thực và phần ảo của nó có đạo hàm riêng liên tục mọi cấp, và chúng là hàm điều hòa.
:::

::: proof
Gần mỗi điểm, $f$ là một chuỗi lũy thừa, và một chuỗi lũy thừa có đạo hàm mọi cấp trong đĩa của nó (@cor:cps-smooth). Các đạo hàm riêng của $u$ và $v$ đến từ $f' = u_x + i v_x = v_y - i u_y$ theo @thm:hol-cauchy-riemann, áp dụng lại cho $f'$, $f''$, và cứ thế. Vậy tất cả chúng đều liên tục, và @cor:hol-harmonic-parts áp dụng được mà không cần giả thiết bổ sung của nó.
:::

::: lean cor:cif-smooth
:::

Vậy các từ chỉnh hình và giải tích gọi tên cùng một lớp hàm trên các tập mở. Một chiều là @cor:cps-analytic-holomorphic, và chiều kia là @thm:cif-analytic.

## Công thức cho đạo hàm

Công thức hệ số @eq:cif-coefficients cho $f^{(n)}(a)$ dưới dạng một tích phân trên một đường tròn tâm $a$. Cùng lập luận đó, với khai triển quanh $z$ thay cho $a$, cho một công thức tại các điểm không phải là tâm.

::: theorem thm:cif-derivative-formula (Công thức Cauchy cho đạo hàm)
Cho $f$ chỉnh hình trên một tập mở chứa $\bar D(a, r)$. Khi đó với mỗi $n \ge 0$ và mỗi $z$ với $|z - a| < r$,
$$ f^{(n)}(z) = \frac{n!}{2\pi i} \oint_{C(a, r)} \frac{f(\zeta)}{(\zeta - z)^{n + 1}} \, d\zeta . $$ {#eq:cif-derivatives}
:::

::: proof
Cho $F(z)$ là vế phải của @eq:cif-formula. Với $n = 0$, phát biểu chính là @thm:cif-integral-formula. Thương sai phân của tích phân là
$$ \frac{F(z + h) - F(z)}{h} = \frac{1}{2\pi i} \oint_{C(a, r)} \frac{f(\zeta)}{(\zeta - z - h)(\zeta - z)} \, d\zeta . $$
Khi $h \to 0$, hàm dưới dấu tích phân hội tụ đều trên đường tròn tới $f(\zeta)/(\zeta - z)^2$, vì $|\zeta - z|$ luôn không nhỏ hơn $r - |z - a| > 0$. Vậy $f'(z)$ là tích phân với bình phương, theo @prop:cint-uniform-limit. Cùng bước đó, áp dụng cho tích phân với lũy thừa $n + 1$, cho đạo hàm tiếp theo với thừa số $n + 1$, và quy nạp theo $n$ hoàn tất chứng minh.
:::

::: lean thm:cif-derivative-formula
:::

Công thức có thể đọc theo hai cách. Nó tính đạo hàm từ các giá trị trên một đường tròn, và nó tính tích phân từ đạo hàm. Chẳng hạn,
$$ \oint_{|\zeta| = 1} \frac{e^{\zeta}}{\zeta^3} \, d\zeta = \frac{2\pi i}{2!} \, \frac{d^2}{d\zeta^2} e^\zeta \Big|_{\zeta = 0} = \pi i , \qquad \oint_{|\zeta| = 2} \frac{\sin \zeta}{(\zeta - 1)^2} \, d\zeta = 2\pi i \cos 1 . $$

## Bán kính của chuỗi Taylor

@thm:cif-analytic cho một cận dưới của bán kính hội tụ của chuỗi Taylor quanh $a$: nó ít nhất bằng bán kính của đĩa lớn nhất tâm $a$ nằm trong $U$. Khi $U \neq \mathbb{C}$, đây là khoảng cách từ $a$ tới phần bù của $U$. Với một hàm nguyên, bán kính là $\infty$, nên các chuỗi của $e^z$, $\sin z$ và của mọi đa thức hội tụ trên toàn $\mathbb{C}$.

::: example ex:cif-radius (Vì sao chuỗi của $1/(1 + x^2)$ dừng ở $1$)
Trên đường thẳng thực, $f(x) = 1/(1 + x^2)$ có đạo hàm mọi cấp, và không có gì trong đồ thị của nó cho thấy trở ngại tại $|x| = 1$. Thế nhưng chuỗi $\sum_n (-1)^n x^{2n}$ của nó quanh $0$ có bán kính $1$. Trong mặt phẳng phức, lý do hiển nhiên. Hàm $1/(1 + z^2)$ chỉnh hình trên $\mathbb{C} \setminus \{i, -i\}$, và $|\pm i| = 1$. Chuỗi không thể hội tụ trên một đĩa lớn hơn, vì một chuỗi lũy thừa bị chặn trên các đĩa đóng nhỏ hơn, trong khi $|f(z)| \to \infty$ khi $z \to i$. Quanh $a = 1.5$, bán kính là $|1.5 - i| = \sqrt{3.25} \approx 1.80$.
:::

@fig:cif-taylor-disc vẽ hai đĩa này. Cùng lập luận đó cho bán kính chính xác trong nhiều trường hợp: nếu $f$ chỉnh hình trên $D(a, R)$ và không bị chặn gần một điểm nào đó của đường tròn $C(a, R)$, thì bán kính của chuỗi của nó quanh $a$ đúng bằng $R$.

::: figure fig:cif-taylor-disc {fig=n5-cif-taylor-disc width=0.55}
Hàm $1/(1 + z^2)$ chỉnh hình ngoài hai điểm $\pm i$, được vẽ thành các lỗ. Đĩa lớn nhất tâm $0$ trong miền có bán kính $1$, và đĩa lớn nhất tâm $1.5$, được tô, có bán kính $\sqrt{3.25} \approx 1.80$. Đây là các bán kính của hai chuỗi Taylor.
:::

::: check chk:cif-taylor
1. Tìm bán kính hội tụ của chuỗi Taylor của $\frac{1}{z^2 - 3z + 2}$ quanh $0$, quanh $3i$ và quanh $1.5$.
2. Tính $\oint_{|\zeta| = 1} \frac{\cos \zeta}{\zeta^5} \, d\zeta$.
3. Hàm $|x|^3$ trên $\mathbb{R}$ có hai đạo hàm liên tục. Giải thích vì sao không có hàm chỉnh hình nào trên một đĩa $D(0, r)$ trùng với nó trên khoảng $(-r, r)$.
:::
