---
title: "Biến đối nghịch"
source: content/C13-monte-carlo-methods/03-variance-reduction/02-vred-antithetic.md
source_hash: "00126647"
translator: agent
reviewed_by: ""
---

P1 đã gặp các cặp đối nghịch trong một biến (@prop:sim-antithetic). Với $U$ có phân phối đều trên $(0, 1)$ và một hàm $h$ thỏa $\mathbb{E} h(U)^2 < \infty$, trung bình của cặp $A = \frac{1}{2}(h(U) + h(1 - U))$ có $\operatorname{Var} A = \frac{1}{2}\sigma^2(1 + \rho)$, trong đó $\rho$ là hệ số tương quan của $h(U)$ và $h(1 - U)$. P1 phát biểu rằng $\rho \le 0$ với một hàm $h$ đơn điệu và để phần chứng minh cho @exr:sim-antithetic-monotone. Trong mục này, ta chứng minh cùng điều đó trong $d$ biến.

Với $u \in [0, 1]^d$, viết $1 - u = (1 - u_1, \dots, 1 - u_d)$. Ước lượng **biến đối nghịch** với $m$ cặp là

$$ \hat{\theta}_{\mathrm{anti}} = \frac{1}{m} \sum_{i=1}^{m} \frac{f(U_i) + f(1 - U_i)}{2} , $$

với $U_1, \dots, U_m$ độc lập và có phân phối đều trên $[0, 1]^d$. Nó dùng $2m$ giá trị của $f$. Điểm $1 - U_i$ cũng có phân phối đều, nên ước lượng không chệch. Hai giá trị trong một cặp không độc lập, và đó chính là mục đích: ta muốn chúng tương quan âm.

## Các hàm tăng thì tương quan dương

Ta nói $f : \mathbb{R}^d \to \mathbb{R}$ *không giảm theo từng tọa độ* nếu $f(x) \le f(y)$ mỗi khi $x_j \le y_j$ với mọi $j$. Bổ đề sau được biết đến với tên bất đẳng thức Harris.

::: lemma lem:vred-monotone-correlation (Các hàm tăng của các tọa độ độc lập) {lean="none: Harris's inequality is not in Mathlib"}
Cho $U = (U_1, \dots, U_d)$ có các tọa độ thực độc lập, với các phân phối bất kỳ. Cho $f, g : \mathbb{R}^d \to \mathbb{R}$ là các hàm Borel bị chặn và không giảm theo từng tọa độ. Khi đó $\operatorname{Cov}(f(U), g(U)) \ge 0$.
:::

::: proof
*Trường hợp $d = 1$.* Cho $U'$ độc lập với $U = U_1$ và có cùng phân phối. Với mọi số thực $u$ và $u'$,

$$ (f(u) - f(u'))(g(u) - g(u')) \ge 0 , $$

vì cả hai thừa số đều $\ge 0$ khi $u \ge u'$, và cả hai đều $\le 0$ khi $u < u'$. Lấy kỳ vọng. Theo @prop:indep-mean-product, $\mathbb{E}[f(U) g(U')] = \mathbb{E} f(U) \, \mathbb{E} g(U')$, và $U'$ có phân phối của $U$. Vậy kỳ vọng của tích là $2\mathbb{E}[f(U) g(U)] - 2\mathbb{E} f(U) \, \mathbb{E} g(U) = 2\operatorname{Cov}(f(U), g(U)) \ge 0$.

*Từ $d - 1$ đến $d$.* Cho $d \ge 2$, và giả sử bổ đề đúng với $d - 1$ tọa độ có các phân phối bất kỳ. Gọi $\mu'$ là phân phối của $U' = (U_1, \dots, U_{d-1})$ và $\nu$ là phân phối của $U_d$. Theo @prop:indep-product-law, phân phối của $U$ là tích $\mu' \otimes \nu$ (@def:fub-product-measure). Với $x' \in \mathbb{R}^{d-1}$, đặt

$$ F(x') = \int f(x', t) \, \nu(dt) , \quad G(x') = \int g(x', t) \, \nu(dt) , \quad H(x') = \int f(x', t) g(x', t) \, \nu(dt) . $$

Gọi $M$ là một cận của $\lvert f \rvert$ và $\lvert g \rvert$. Định lý Tonelli (@thm:fub-tonelli), áp dụng cho $f + M \ge 0$, cho thấy $F + M$ là hàm Borel, nên $F$ là hàm Borel. Điều tương tự đúng với $G$ và $H$. Cả ba hàm bị chặn bởi $M$ hoặc $M^2$.

Cố định $x'$. Các hàm $t \mapsto f(x', t)$ và $t \mapsto g(x', t)$ là hàm Borel, bị chặn và không giảm. Trường hợp $d = 1$ cho một biến có phân phối $\nu$ cho $H(x') \ge F(x') G(x')$. Ngoài ra, nếu $x'_j \le y'_j$ với mọi $j < d$, thì $f(x', t) \le f(y', t)$ với mọi $t$, nên $F(x') \le F(y')$. Vậy $F$ và $G$ là hàm Borel, bị chặn và không giảm theo từng tọa độ. Bổ đề cho $d - 1$ tọa độ cho $\int F G \, d\mu' \ge \int F \, d\mu' \int G \, d\mu'$.

Định lý Fubini (@thm:fub-fubini) cho các hàm bị chặn $fg$, $f$ và $g$ trên $\mu' \otimes \nu$ bây giờ cho

$$ \mathbb{E}[f(U) g(U)] = \int H \, d\mu' \ge \int F G \, d\mu' \ge \int F \, d\mu' \int G \, d\mu' = \mathbb{E} f(U) \, \mathbb{E} g(U) . $$
:::

Bổ đề vẫn đúng khi, với mỗi $j$, $f$ và $g$ cùng không giảm hoặc cùng không tăng theo $x_j$: thay $U_j$ bằng $-U_j$ với mỗi $j$ thuộc loại thứ hai; phép thay này giữ các tọa độ độc lập. Bổ đề sai với các tọa độ phụ thuộc, và @exr:vred-dependent-harris cho một ví dụ.

## Định lý về cặp đối nghịch

::: theorem thm:vred-antithetic-monotone (Cặp đối nghịch cho các hàm đơn điệu) {lean="none: not in Mathlib"}
Cho $U$ có phân phối đều trên $(0, 1)^d$, và cho $f : (0, 1)^d \to \mathbb{R}$ là hàm Borel, không giảm theo từng tọa độ, với $\sigma^2 = \operatorname{Var} f(U) < \infty$. Khi đó $\operatorname{Cov}(f(U), f(1 - U)) \le 0$, và

$$ \operatorname{Var} \frac{f(U) + f(1 - U)}{2} = \frac{\sigma^2 + \operatorname{Cov}(f(U), f(1 - U))}{2} \le \frac{\sigma^2}{2} . $$
:::

::: proof
Các tọa độ của $U$ độc lập và có phân phối đều trên $[0, 1]$ theo @prop:indep-product-law, vì độ đo Lebesgue trên hình lập phương là tích của các thừa số của nó. Ánh xạ $u \mapsto 1 - u$ giữ nguyên phân phối này, nên $f(1 - U)$ có phân phối của $f(U)$ và có phương sai $\sigma^2$.

*Hàm $f$ bị chặn.* Đặt $g(u) = -f(1 - u)$. Nếu $u_j \le v_j$ với mọi $j$, thì $1 - u_j \ge 1 - v_j$, nên $f(1 - u) \ge f(1 - v)$ và $g(u) \le g(v)$. Giả sử $\lvert f \rvert \le M$, khi đó cũng có $\lvert g \rvert \le M$. Mở rộng $f$ lên $\mathbb{R}^d$ bằng giá trị $-M$ tại những điểm có ít nhất một $x_j \le 0$, giá trị $M$ tại những điểm không có $x_j \le 0$ nào và có ít nhất một $x_j \ge 1$, và giá trị cũ trên $(0, 1)^d$; mở rộng $g$ theo cùng cách. Kiểm tra ba trường hợp với $x \le y$ cho thấy mỗi hàm mở rộng không giảm, và nó bị chặn và là hàm Borel. Vì $U \in (0, 1)^d$, các hàm mở rộng không làm thay đổi $f(U)$ và $g(U)$. @lem:vred-monotone-correlation cho $\operatorname{Cov}(f(U), -f(1 - U)) \ge 0$.

*Hàm $f$ bình phương khả tích.* Đặt $f_M = \max(-M, \min(f, M))$. Hàm này là hàm Borel, bị chặn và không giảm theo từng tọa độ, nên $\operatorname{Cov}(f_M(U), f_M(1 - U)) \le 0$. Khi $M \to \infty$, $f_M(U) \to f(U)$ tại từng điểm, với $\lvert f_M(U) - f(U) \rvert^2 \le f(U)^2$. Định lý hội tụ bị trội cho $f_M(U) \to f(U)$ trong $L^2$, và $f_M(1 - U) \to f(1 - U)$ trong $L^2$ vì cùng lý do. Hiệp phương sai liên tục trong $L^2$ theo bất đẳng thức Cauchy-Schwarz, nên $\operatorname{Cov}(f(U), f(1 - U)) \le 0$.

Công thức của phương sai suy ra từ @prop:jd-covariance-rules: phương sai của $\frac{1}{2}(X + Y)$ là $\frac{1}{4}(\operatorname{Var} X + 2\operatorname{Cov}(X, Y) + \operatorname{Var} Y)$, với $\operatorname{Var} X = \operatorname{Var} Y = \sigma^2$.
:::

Cận $\sigma^2/2$ là phương sai của trung bình của hai giá trị độc lập. Vậy với một hàm $f$ đơn điệu, một cặp đối nghịch không bao giờ tệ hơn hai điểm độc lập, và $m$ cặp không bao giờ tệ hơn $2m$ điểm thô. Với một hàm $f$ không đơn điệu, cặp có thể tệ hơn, và trong @exr:vred-antithetic-worse phương sai tăng gấp đôi.

## Hệ số lợi giảm theo số chiều

Lấy tích $f(x) = \prod_{j=1}^{d} e^{x_j}/(e - 1)$ của @eq:mcin-exp-product. Hàm này tăng theo từng tọa độ, nên định lý áp dụng được. Phương sai của nó là $\sigma_d^2 = 1.081977^d - 1$. Vì $e^{u} e^{1 - u} = e$ và các thừa số độc lập,

$$ \operatorname{Cov}(f(U), f(1 - U)) = \Big( \frac{e}{(e - 1)^2} \Big)^d - 1 = 0.920674^d - 1 . $$

Một cặp tốn hai giá trị của $f$, nên phương sai nhân chi phí của nó là $2 \operatorname{Var} A = \sigma_d^2 + \operatorname{Cov}$. Hệ số lợi so với lấy mẫu thô là $30.9$ với $d = 1$, $3.35$ với $d = 5$ và $1.88$ với $d = 10$. Hiệp phương sai không bao giờ xuống dưới $-1$ được, nhưng $\sigma_d^2$ tăng không bị chặn. Vậy hệ số tương quan tiến tới 0, và hệ số lợi tiến tới 1 khi $d$ tăng. @fig:vred-antithetic cho thấy trường hợp $d = 1$.

::: figure fig:vred-antithetic {fig=c13-vred-antithetic width=0.5}
Năm cặp đối nghịch cho $e^x$ trên $[0, 1]$, từ bộ sinh của NumPy với hạt giống 3400. Mỗi cặp $(u, e^u)$ và $(1 - u, e^{1 - u})$ được nối bằng một dây cung. Trung bình của cặp là độ cao của trung điểm của dây cung, nằm trên đường thẳng $x = \frac{1}{2}$. Cả năm trung điểm nằm gần đường nét đứt ở độ cao $e - 1$, trong khi các giá trị đơn lẻ trải từ 1 đến $e$.
:::

::: check chk:vred-antithetic

1. Cho $f(x) = x^2$ trên $[0, 1]$. Hiệp phương sai $\operatorname{Cov}(f(U), f(1 - U))$ có âm không? Hãy tính nó.
2. Chứng minh của bổ đề dùng giả thiết $f$ và $g$ bị chặn ở đâu?
3. Với $d = 5$, khoảng bao nhiêu cặp đối nghịch cho cùng phương sai như 1000 giá trị thô của $f$?
:::
