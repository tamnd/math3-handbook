---
title: Tính chất giá trị trung bình
source: content/N5-complex-analysis/08-harmonic/02-harm-mean-value.md
source_hash: "ac4b145b"
translator: agent
reviewed_by: ""
---

Một hàm chỉnh hình có giá trị tại tâm của một đường tròn bằng trung bình các giá trị của nó trên đường tròn (@prop:cif-mean-value). Phần thực của các hàm chỉnh hình thừa hưởng điều này, và các hàm điều hòa cũng vậy.

## Trung bình trên một đường tròn

::: definition def:harm-mean-value-property (Tính chất giá trị trung bình)
Một hàm liên tục $u \colon U \to \mathbb{R}$ trên một tập mở $U$ có **tính chất giá trị trung bình** khi mỗi $a \in U$ có một bán kính $\rho_a > 0$ sao cho
$$ u(a) = \frac{1}{2\pi} \int_0^{2\pi} u(a + re^{it}) \, dt \qquad \text{với } 0 < r < \rho_a . $$ {#eq:harm-mean}
:::

::: lean def:harm-mean-value-property
:::

Định nghĩa chỉ đòi hỏi trung bình trên các đường tròn nhỏ. Các hàm điều hòa có tính chất này trên mọi đường tròn mà, cùng với phần bên trong của chúng, nằm trong $U$.

::: theorem thm:harm-mean-value (Định lý giá trị trung bình cho hàm điều hòa)
Cho $u$ điều hòa trên một tập mở $U$, và cho $\bar D(a, r) \subseteq U$. Khi đó @eq:harm-mean đúng với $r$ này. Đặc biệt $u$ có tính chất giá trị trung bình.
:::

::: proof
Đĩa đóng là compact và $U$ mở, nên $D(a, R) \subseteq U$ với một $R > r$ nào đó. Theo @thm:harm-conjugate-exists có một hàm chỉnh hình $f$ trên $D(a, R)$ với $\operatorname{Re} f = u$. Lấy phần thực trong @eq:cif-mean-value.
:::

::: lean thm:harm-mean-value
:::

@fig:harm-mean-value cho thấy các giá trị của một hàm điều hòa trên một đường tròn. Chúng nằm trên và dưới giá trị tại tâm, và diện tích phần trên và phần dưới bằng nhau.

::: figure fig:harm-mean-value {fig=n5-harm-mean-value width=0.6}
Các giá trị $u(a + e^{it})$ với $0 \le t \le 2\pi$ của hàm điều hòa $u = e^x \cos y$ trên đường tròn đơn vị quanh $a = 0.5 + 0.3i$. Đường nằm ngang là giá trị $u(a) = e^{0.5} \cos 0.3 \approx 1.575$ tại tâm, và trung bình của đường cong là cùng số đó.
:::

## Nguyên lý cực đại

::: theorem thm:harm-maximum (Nguyên lý cực đại)
Cho $U$ là một miền và $u$ điều hòa trên $U$.

1. Nếu $u$ có một cực đại địa phương hoặc một cực tiểu địa phương tại một điểm của $U$, thì $u$ là hằng trên $U$.
2. Nếu $U$ bị chặn và $u$ thác triển thành một hàm liên tục trên $\bar U$, thì $u$ đạt giá trị lớn nhất và giá trị nhỏ nhất trên $\bar U$ tại các điểm của biên $\partial U$.
:::

::: proof
1. Cho $u$ có một cực đại địa phương $M = u(a)$, với $u \le M$ trên $D(a, \rho)$. Với $0 < r < \rho$, @thm:harm-mean-value cho
$$ 0 = \frac{1}{2\pi} \int_0^{2\pi} \big( M - u(a + re^{it}) \big) \, dt . $$
Hàm dưới dấu tích phân liên tục và không âm, nên nó bằng $0$. Do đó $u = M$ trên $D(a, \rho)$.

Cho $E$ là tập các điểm của $U$ có một lân cận trên đó $u = M$. Nó mở, và nó chứa $a$. Cho $b \in U$ là giới hạn của các điểm của $E$, và lấy một đĩa $D(b, s) \subseteq U$. Trên đĩa đó $u = \operatorname{Re} f$ với một hàm chỉnh hình $f$. Đĩa giao $E$ theo một tập mở khác rỗng, và ở đó $f' = u_x - iu_y = 0$. Theo [[identity-theorem|định lý đồng nhất]], $f' = 0$ trên $D(b, s)$, nên $f$ là hằng và $b \in E$. Vậy $E$ đóng trong $U$. Miền $U$ liên thông, nên $E = U$. Với một cực tiểu địa phương, áp dụng điều này cho $-u$.

2. Tập $\bar U$ compact, nên $u$ đạt giá trị lớn nhất tại một điểm $b$ nào đó. Nếu $b \in U$, phần 1 làm cho $u$ là hằng trên $U$, và do tính liên tục là hằng trên $\bar U$. Khi đó giá trị lớn nhất cũng đạt được trên $\partial U$, tập này khác rỗng vì $U$ bị chặn. Điều tương tự đúng với giá trị nhỏ nhất.
:::

::: lean thm:harm-maximum
:::

Chứng minh của phần 1 cho thấy nhiều hơn: một hàm điều hòa trên một miền mà là hằng trên một tập con mở khác rỗng thì là hằng. N2 đã chứng minh phần 2 bằng một phương pháp khác (@prop:hder-no-interior-max).

## Bài toán Dirichlet

::: definition def:harm-dirichlet-problem (Bài toán Dirichlet)
Cho $U$ là một miền bị chặn và $g \colon \partial U \to \mathbb{R}$ liên tục. **Bài toán Dirichlet** cho $U$ và $g$ đòi hỏi một hàm $u$ liên tục trên $\bar U$, điều hòa trên $U$, và bằng $g$ trên $\partial U$.
:::

::: lean def:harm-dirichlet-problem
:::

Trong vật lý, $g$ là một nhiệt độ được giữ cố định trên mép của một tấm, và $u$ là nhiệt độ dừng bên trong. Hoặc $g$ là thế điện trên biên của một miền không có điện tích, và $u$ là thế bên trong. @sec:harm-physics quay lại các mô hình này.

::: corollary cor:harm-uniqueness (Tính duy nhất cho bài toán Dirichlet)
Bài toán Dirichlet cho một miền bị chặn có nhiều nhất một nghiệm.
:::

::: proof
Cho $u_1$ và $u_2$ là các nghiệm. Khi đó $w = u_1 - u_2$ liên tục trên $\bar U$, điều hòa trên $U$ và bằng $0$ trên $\partial U$. Theo @thm:harm-maximum giá trị lớn nhất và giá trị nhỏ nhất của nó trên $\bar U$ đều bằng $0$. Vậy $w = 0$.
:::

::: lean cor:harm-uniqueness
:::

Hệ quả này cũng cho tính ổn định. Nếu $u_1$ và $u_2$ giải bài toán với các giá trị biên $g_1$ và $g_2$, thì $|u_1 - u_2| \le \max_{\partial U} |g_1 - g_2|$ trên $\bar U$. Sai số nhỏ trong các giá trị biên cho sai số nhỏ bên trong.

Sự tồn tại khó hơn. Với đĩa, @sec:harm-dirichlet viết nghiệm dưới dạng một tích phân. Với một miền bị chặn tổng quát, bài toán có thể không có nghiệm. Đĩa thủng $0 < |z| < 1$ là một ví dụ: @exr:harm-perron yêu cầu bạn chứng tỏ điều này, và xem khi nào phương pháp Perron thành công.

Tính bị chặn là cần thiết cho tính duy nhất. Trên nửa mặt phẳng trên, $u = 0$ và $u = \operatorname{Im} z$ đều điều hòa và đều triệt tiêu trên trục thực.

::: check chk:harm-mean-value
1. Kiểm tra @eq:harm-mean với $u = x^2 - y^2$, $a = 0$ và mọi $r > 0$ bằng cách tính tích phân trực tiếp.
2. Cho $u$ điều hòa trên $D(0, 2)$ với $u = 3$ trên đường tròn $|z| = 1$. $u(0)$ bằng bao nhiêu? $u$ bằng gì trên $D(0, 1)$?
3. Một hàm điều hòa khác hằng trên $D(0, 1)$ có thể đạt giá trị lớn nhất của nó trên $D(0, 1/2)$ tại điểm $0$ không?
:::
