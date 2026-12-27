---
title: "Liên kết: sóng trên một đĩa và trong một hình cầu"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/10-bsfn-link-boundary-value-problems.md
source_hash: "ab1a50b8"
translator: agent
reviewed_by: ""
---

Trong @sec:bsfn-opening, ta đã lấy các dạng dao động của mặt trống từ N4. Dưới đây là con đường từ phương trình của màng đến các dạng dao động. Cũng cách ấy dùng được cho một hình cầu trong không gian, và ở đó các cấp $n + \frac12$ của @sec:bsfn-addition tự xuất hiện.

## Sóng trên một đĩa và trong một hình cầu {#sec:bsfn-link-ball link=N9}

Một màng trên đĩa đơn vị $B$ chuyển động theo $u_{tt} = \Delta u$ với $u = 0$ trên mép, theo đơn vị mà vận tốc là 1. [[separation-of-variables-pde|Phương pháp tách biến]] tìm các nghiệm $u = R(r) \, \Theta(\theta) \, T(t)$. Khi đó mỗi thừa số trong ba thừa số có phương trình riêng của nó:
$$ T'' = -\lambda T , \qquad \Theta'' = -n^2 \, \Theta , \qquad r^2 R'' + r R' + (\lambda r^2 - n^2) R = 0 . $$
Chu kỳ $2\pi$ buộc $n$ là một số nguyên. Chỉ có thể có $\lambda > 0$, như chứng minh của @thm:psv-disc cho thấy. Một nghiệm $R$ bị chặn tại 0 là một bội của $J_n(\sqrt\lambda \, r)$, và điều kiện trên mép cho $\sqrt\lambda = j_{n,k}$ (@sec:psv-disc). @thm:psv-disc chứng minh rằng các dạng dao động là đầy đủ, bằng định lý phổ cho một toán tử compact. @thm:bsfn-complete của ta cho cùng kết quả ấy bằng giải tích phức, và đúng với mọi cấp $\nu > -1$. Hình cầu trong không gian cần các cấp không nguyên.

Bây giờ cho $B$ là hình cầu đơn vị trong $\mathbb{R}^3$ và $S$ là biên của nó. Thay cho $\cos n\theta$ và $\sin n\theta$, ta lấy một [[spherical-harmonic|hàm điều hòa cầu]] $Y$ bậc $l$. Là một hàm không đổi trên các tia, $Y$ thỏa mãn $-\Delta Y = \frac{l(l+1)}{r^2} Y$ (@prop:psv-dimension). Vậy với $u = R(r) \, Y$, phương trình $-\Delta u = \lambda u$ trở thành
$$ r^2 R'' + 2r R' + \big( \lambda r^2 - l(l + 1) \big) R = 0 . $$
Với $\lambda = \kappa^2$ và $\kappa > 0$, đây là phương trình của hàm $j_l(\kappa r)$ trong @def:bsfn-spherical. Vậy với các không điểm của $J_{l+1/2}$, ta được các dạng dao động
$$ u(x) = j_l(j_{l+1/2,k} \, r) \; Y\big( \tfrac xr \big) , \qquad -\Delta u = j_{l+1/2,k}^2 \, u , \qquad u = 0 \text{ trên } S . $$ {#eq:bsfn-ball-modes}
Chúng có đạo hàm mọi cấp cả tại 0. Thật vậy, $j_l(\kappa r)$ là $r^l$ nhân với một chuỗi lũy thừa theo $r^2$, và $r^l \, Y(x/r)$ là một đa thức.

*Mọi dạng dao động.* Cho $Y$ chạy qua một cơ sở trực chuẩn của các hàm điều hòa cầu ở mỗi bậc. Ta chỉ ra rằng các dạng dao động @eq:bsfn-ball-modes là đầy đủ trong $L^2(B)$. Giả sử $f \in L^2(B)$ trực giao với tất cả các dạng ấy, và với một $Y$ bậc $l$, đặt $g(r) = \int_S f(r\omega) \, \overline{Y(\omega)} \, dS(\omega)$. Theo bất đẳng thức Cauchy-Schwarz, $\int_0^1 |g(r)|^2 r^2 \, dr < \infty$, nên $\sqrt r \, g(r)$ thuộc $L^2((0, 1), r \, dr)$. Với mỗi $k$, ta có, với một hằng số $c_k \ne 0$,
$$ 0 = \int_0^1 g(r) \, j_l(j_{l+1/2,k} r) \, r^2 \, dr = c_k \int_0^1 \sqrt r \, g(r) \; J_{l+1/2}(j_{l+1/2,k} r) \, r \, dr . $$
Theo @thm:bsfn-complete với $\nu = l + \frac12$, ta được $g = 0$ hầu khắp nơi. Điều này đúng với mỗi hàm $Y$ trong họ đếm được ấy. Vậy với hầu hết $r$, hàm $f(r\omega)$ trực giao với mọi hàm điều hòa cầu, và theo @thm:psv-spherical-harmonics, hàm này bằng 0 hầu khắp nơi trên $S$. Do đó $f = 0$.

Vậy các âm của một hình cầu với $u = 0$ trên biên là các không điểm của các hàm $J_{l+1/2}$, mỗi âm có bội $2l + 1$:

| $l$ | $j_{l+1/2,k}$ thấp nhất | bội | tỉ số với âm thấp nhất |
|---|---|---|---|
| 0 | $j_{1/2,1} = \pi = 3.14159$ | 1 | $1$ |
| 1 | $j_{3/2,1} = 4.49341$ | 3 | $1.43030$ |
| 2 | $j_{5/2,1} = 5.76346$ | 5 | $1.83457$ |
| 0 | $j_{1/2,2} = 2\pi = 6.28319$ | 1 | $2$ |

Các âm với $l = 0$ có tỉ số $1 : 2 : 3 : \cdots$, như đối với một sợi dây. Lý do là $r u$ là nghiệm của phương trình sợi dây nếu $u$ chỉ phụ thuộc $r$ và $t$. Đối với mặt trống, các âm không có tỉ số như thế, và @ex:psv-drum cho thấy hệ quả của điều đó đối với tai người nghe.

Không phần nào về sau phụ thuộc vào mục này.

::: check chk:bsfn-link-ball
1. Điều kiện nào về $R$ tại $r = 0$ loại bỏ nghiệm thứ hai của phương trình cho $R$ trong hình cầu? Nghiệm thứ hai với $l = 0$ có dạng thế nào?
2. Bây giờ điều kiện trên biên là $\frac{\partial u}{\partial r} = 0$, như đối với âm thanh trong một hình cầu kín. Phương trình nào cho các âm với $l = 0$?
:::
