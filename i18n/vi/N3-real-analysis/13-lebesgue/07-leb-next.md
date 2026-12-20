---
title: Tiếp theo là gì
source: content/N3-real-analysis/13-lebesgue/07-leb-next.md
source_hash: "b7bd7370"
translator: agent
reviewed_by: ""
---

Tích phân của @sec:leb-riesz-integral mở rộng tích phân Riemann. Nó có được chỗ đứng nhờ các định lý giới hạn của nó, mà mục này phát biểu không chứng minh. Các chứng minh dùng lại hai bổ đề của @thm:leb-monotone-lemmas, giờ cho các hàm trên thay cho các hàm bậc thang. Chúng thuộc về tập N6 về độ đo và tích phân, tập này xây dựng cùng tích phân đó từ một độ đo.

## Giới hạn dưới dấu tích phân

::: theorem thm:leb-monotone-convergence (Hội tụ đơn điệu)
Cho $f_1 \le f_2 \le \dots$ hầu khắp nơi là các hàm khả tích Lebesgue trên $[a, b]$ với tích phân bị chặn. Khi đó $(f_n(x))$ hội tụ với hầu hết mọi $x$ tới một hàm khả tích Lebesgue $f$, và
$$ \int_a^b f = \lim_{n \to \infty} \int_a^b f_n . $$
:::

::: theorem thm:leb-dominated-convergence (Hội tụ bị trội)
Cho $f_n$ là các hàm khả tích Lebesgue trên $[a, b]$ với $f_n \to f$ hầu khắp nơi. Giả sử có một hàm khả tích Lebesgue $g$ với $|f_n| \le g$ hầu khắp nơi với mọi $n$. Khi đó $f$ khả tích Lebesgue, và
$$ \int_a^b f = \lim_{n \to \infty} \int_a^b f_n . $$
:::

::: lean thm:leb-dominated-convergence
:::

Với tích phân Riemann, Chương 7 đổi chỗ giới hạn và tích phân khi hội tụ đều (@prop:nsp-integral-limit). Tích phân Lebesgue chỉ cần hội tụ hầu khắp nơi và một chặn. Chẳng hạn, $\mathbf 1_{S_k}$ giảm tới $\mathbf 1_S$, tất cả bị chặn bởi $1$, và các tích phân $\frac12 + 2^{-k-1}$ tiến tới $\frac12 = \int_0^1 \mathbf 1_S$. Không thể bỏ chặn $g$: các hàm $f_n = n \mathbf 1_{(0, 1/n)}$ tiến tới $0$ tại mỗi điểm của $[0, 1]$, nhưng $\int_0^1 f_n = 1$ với mọi $n$.

## Tính đầy đủ

Với các hàm khả tích Lebesgue, $d_1(f, g) = \int_a^b |f - g|$ được xác định, và như trong @sec:leb-almost-everywhere nó là một mêtric trên các lớp hàm bằng nhau hầu khắp nơi. Không gian các lớp này được ký hiệu là $L^1[a, b]$.

::: theorem thm:leb-l1-complete (Không gian $L^1$ đầy đủ)
Không gian $L^1[a, b]$ với mêtric $d_1$ là đầy đủ, và các lớp của các hàm bậc thang trù mật trong nó. Vậy $L^1[a, b]$ là một bổ sung đầy đủ của các hàm bậc thang với khoảng cách $d_1$.
:::

::: lean thm:leb-l1-complete
:::

Điều này trả lời @prop:leb-l1-not-complete. Dãy Cauchy $(\mathbf 1_{S_k})$ có giới hạn $\mathbf 1_S$ trong $L^1[0, 1]$. Theo @thm:cmpl-completion-exists, hai bổ sung đầy đủ bất kỳ của một không gian mêtric là đẳng cự với nhau. Vậy các hàm khả tích Lebesgue, sai khác một đẳng thức hầu khắp nơi, là bổ sung đầy đủ trừu tượng của các hàm bậc thang, với tích phân được mở rộng theo tính liên tục. Các hàm khả tích Riemann nằm giữa hai lớp này, và chúng không đầy đủ. @exr:leb-l1-complete phác thảo một chứng minh của @thm:leb-l1-complete bằng @thm:leb-monotone-convergence.

## Độ đo

Với một tập $A \subseteq [a, b]$ có hàm chỉ tiêu khả tích Lebesgue, số
$$ \lambda(A) = \int_a^b \mathbf 1_A $$
là độ đo Lebesgue của $A$. Một khoảng có độ đo bằng độ dài của nó, một tập có độ đo không có độ đo $0$, và tập Cantor béo có độ đo $\frac12$. Độ đo này cộng tính đếm được: nếu $A_1, A_2, \dots$ rời nhau, thì $\lambda(\bigcup_n A_n) = \sum_n \lambda(A_n)$, theo @thm:leb-monotone-convergence áp dụng cho các tổng riêng của các hàm chỉ tiêu.

Với độ đo, tích phân có thể được tính bằng cách cắt miền giá trị thay vì miền xác định. Lebesgue đã mô tả tích phân của ông theo cách này. Chọn các mức $y_0 < y_1 < \dots < y_m$ phủ hết các giá trị của $f$, và lập tổng
$$ \sum_{i = 1}^{m} y_{i-1} \, \lambda \big( \{ x : y_{i-1} \le f(x) < y_i \} \big) . $$
Với một hàm bị chặn $f$ có các tập mức có độ đo, các tổng này tiến tới $\int_a^b f$ khi khoảng cách lớn nhất $y_i - y_{i-1}$ tiến tới $0$. @fig:leb-slicing so sánh hai cách cắt. Tập N6 bắt đầu từ độ đo. Nó định nghĩa các tập và hàm đo được, và nó lấy tích phân theo các độ đo khác với độ dài, chẳng hạn các độ đo Lebesgue-Stieltjes của các hàm tích phân theo của Chương 12. Xác suất với mật độ, trong tập P1, dùng cùng tích phân này.

::: figure fig:leb-slicing {fig=n3-leb-slicing width=0.9}
(a) Tích phân Riemann cắt miền xác định thành các mảnh và dùng một giá trị của $f$ trên mỗi mảnh. (b) Tích phân Lebesgue cắt miền giá trị tại các mức $y_i$ và đo tập các điểm mà $y_{i-1} \le f < y_i$. Các cột trên tập này có chiều cao $y_{i-1}$. Giữa hai mức cao nhất, tập này là hợp của hai khoảng, được đánh dấu trên trục.
:::

@fig:leb-integrable-classes đặt các ví dụ của chương vào các lớp hàm đã gặp cho tới giờ.

::: figure fig:leb-integrable-classes {fig=n3-leb-integrable-classes width=0.75}
Các lớp hàm trên $[0, 1]$: các hàm liên tục, nằm trong các hàm khả tích Riemann, nằm trong các hàm khả tích Lebesgue. Hàm Thomae và các hàm bậc thang khả tích Riemann và không liên tục. Hàm chỉ tiêu của tập Cantor béo, hàm Dirichlet và $x^{-1/2}$ khả tích Lebesgue và không khả tích Riemann. Hàm $1/x$, với giá trị $0$ tại $0$, không khả tích Lebesgue.
:::

::: check chk:leb-next
1. Dùng @thm:leb-dominated-convergence để tìm $\lim_{n \to \infty} \int_0^1 x^n \, dx$ mà không tính tích phân.
2. Vì sao dãy $f_n = n \mathbf 1_{(0, 1/n)}$ không có hàm khả tích $g$ nào với $|f_n| \le g$ với mọi $n$?
3. $\lambda$ của tập các số vô tỉ trong $[0, 1]$ bằng bao nhiêu?
:::
