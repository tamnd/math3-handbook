---
title: Kế hoạch của tập sách
source: content/N6-measure/01-riemann-not-enough/07-riem-plan.md
source_hash: "6e42c093"
translator: agent
reviewed_by: ""
---

Mục này trình bày cách sửa chữa, theo từng chương, và định lý mà tập sách hướng tới.

## Đo một số tập, không phải mọi tập

@sec:riem-vitali để ngỏ một con đường: giữ độ dài, tính bất biến tịnh tiến và tính cộng tính đếm được, và từ bỏ việc đo mọi tập. Các tập được đo vẫn phải cho phép mọi phép toán mà giới hạn sử dụng. Lát cắt của các giới hạn là các hợp đếm được (@eq:riem-union-of-slices), và $\{f \le t\}$ là phần bù của $\{f > t\}$. Vậy các tập được đo nên chứa các khoảng và đóng với phép lấy phần bù và hợp đếm được. Chương 2 gọi một họ như thế là một σ-đại số, chữ $\sigma$ ứng với "các tổng đếm được", và gọi một hàm cộng tính đếm được trên nó là một độ đo. σ-đại số nhỏ nhất chứa các khoảng là họ các tập Borel. Nó chứa mọi tập mà chương này đã gặp, trừ tập Vitali và các mảnh của @sec:riem-paradoxes: $\mathbb{Q}$, các tập mở $\{f > t\}$ của @prop:riem-level-sets-open, tập Cantor béo, tập $U$ của @sec:riem-length.

## Con đường

Các chương đi theo các bước theo thứ tự sau.

| Bước | Điều nó sửa chữa | Chương |
| --- | --- | --- |
| σ-đại số và độ đo | kích thước của các tập mà giới hạn tạo ra | 2 |
| độ đo Lebesgue | độ dài trên các tập Borel, với L1 đến L3 | 3 |
| hàm đo được | các hàm có lát cắt đo được | 4 |
| tích phân Lebesgue | tổng Lebesgue trở thành chính xác | 5 |
| các định lý hội tụ | @thm:riem-limit-not-integrable | 6 |
| Fubini-Tonelli | diện tích từ các lát cắt, @eq:riem-layer-cake | 7 |
| không gian $L^p$ | @thm:riem-not-complete | 8 |
| Radon-Nikodym | mật độ của các độ đo | 9 |
| phép vi phân | hàm Volterra, @rem:riem-volterra | 10 |
| đổi biến | tích phân dưới các ánh xạ trơn | 11 |
| biểu diễn Riesz | độ đo như các phiếm hàm | 12 |
| độ đo Hausdorff | kích thước của các tập fractal | 13 |

## Cột mốc

Mạch chính của tập sách kết thúc ở Chương 10 với một định lý về các giá trị trung bình. @fig:riem-milestone minh họa trường hợp đơn giản nhất. Cho $f = \mathbf{1}_{[0, 1]}$ và, với $h > 0$, đặt
$$ A_h f(x) = \frac{1}{2h} \int_{x - h}^{x + h} f = \frac{|[x - h, x + h] \cap [0, 1]|}{2h} , $$
là trung bình của $f$ trên cửa sổ nửa độ rộng $h$ quanh $x$. Tại $x = \frac12$ cửa sổ nằm trong $[0, 1]$ khi $h \le \frac12$, nên $A_h f(\frac12) = 1$. Tại $x = -\frac14$ cửa sổ không chạm $[0, 1]$ khi $h < \frac14$, nên $A_h f(-\frac14) = 0$. Tại $x = 0$ một nửa của mọi cửa sổ với $h \le 1$ nằm trong $[0, 1]$, nên $A_h f(0) = \frac12$.

::: figure fig:riem-milestone {fig=n6-riem-milestone width=0.95}
Bên trái: $f = \mathbf{1}_{[0, 1]}$, và dưới trục là các cửa sổ nửa độ rộng $h = 0.2$ quanh $x = -\frac14$, $0$ và $\frac12$. Bên phải: các trung bình $A_h f(x)$ theo $h$ tại cùng ba điểm đó. Khi $h \to 0$ chúng dần tới $0 = f(-\frac14)$, tới $1 = f(\frac12)$, và tới $\frac12$ tại bước nhảy $x = 0$, nơi $f(0) = 1$.
:::

Các trung bình khôi phục $f(x)$ ở mọi nơi trừ tại hai bước nhảy $0$ và $1$, một tập có độ đo không. Cột mốc nói rằng điều này xảy ra với mọi hàm khả tích.

::: remark rem:riem-milestone (Định lý vi phân Lebesgue)
Với mọi hàm $f$ khả tích Lebesgue trên $\mathbb{R}$,
$$ \lim_{h \to 0} \frac{1}{2h} \int_{x - h}^{x + h} f = f(x) \qquad \text{với hầu hết mọi } x . $$
Chương 10 chứng minh điều này bằng hàm cực đại của Hardy và Littlewood. Nó cho định lý cơ bản của giải tích với tích phân Lebesgue: nếu $F(x) = \int_a^x f$, thì $F' = f$ hầu khắp nơi. Và với một hàm $F$ có đạo hàm bị chặn, như hàm Volterra của @rem:riem-volterra, nó cho $\int_a^b F' = F(b) - F(a)$, với tích phân Lebesgue thay cho tích phân Riemann vốn không tồn tại.
:::

Với hàm Dirichlet các trung bình bằng $0$, và chúng dần tới $D(x)$ tại mọi $x$ vô tỉ.

::: check chk:riem-plan
1. Tính $A_h f(1)$ với $f = \mathbf{1}_{[0, 1]}$ và $0 < h \le 1$.
2. Chương nào trả lời cho mỗi thất bại trong ba thất bại của @sec:riem-limits?
3. Tập $\{D > t\}$ có phải là một tập Borel với mọi $t$ không? Nó là tập nào?
:::
