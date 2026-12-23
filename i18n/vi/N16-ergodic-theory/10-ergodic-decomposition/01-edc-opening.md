---
title: "Một ánh xạ biến mỗi đường tròn thành chính nó"
source: content/N16-ergodic-theory/10-ergodic-decomposition/01-edc-opening.md
source_hash: "62c7a755"
translator: agent
reviewed_by: ""
---

Cho $T(x, y) = (x, y + x)$ trên xuyến $\mathbb{T}^2$. Đó là một [[skew-product|tích lệch]] của ánh xạ đồng nhất với các phép quay, nên nó bảo toàn độ đo Lebesgue $m$ (@prop:mps-skew). Mỗi đường tròn $\{x\} \times \mathbb{T}$ được ánh xạ lên chính nó, và trên đó $T$ là phép quay theo $x$ (@fig:edc-opening). Hệ này không ergodic: tập $[0, \frac12) \times \mathbb{T}$ bất biến và có độ đo $\frac12$.

Với $x$ vô tỉ, phép quay theo $x$ là ergodic duy nhất (@thm:erg-rotation). Vậy với mỗi hàm liên tục $f$ và mỗi $y$
$$ A_N f(x, y) = \frac1N \sum_{n = 0}^{N - 1} f(x, y + nx) \to \int_0^1 f(x, t) \, dt \qquad (x \notin \mathbb{Q}) . $$ {#eq:edc-opening}
Giới hạn này không phải là tích phân của $f$ trên xuyến. Nó là trung bình của $f$ trên đường tròn của điểm xuất phát. Với $x$ hữu tỉ, mỗi quỹ đạo là hữu hạn, và giới hạn là trung bình trên quỹ đạo. Nhưng tất cả các đường tròn hữu tỉ hợp lại có độ đo $0$.

Ở đây σ-đại số $\mathcal{I}$ của các tập bất biến là gì? Với $f$ liên tục, @thm:bkh-birkhoff và @eq:edc-opening cho thấy $\mathbb{E}[f \mid \mathcal{I}](x, y) = \int_0^1 f(x, t) \, dt$ hầu khắp nơi. Đây là một hàm của $x$. Các hàm liên tục trù mật trong $L^1(m)$, và kỳ vọng có điều kiện là một phép co ở đó (@prop:cexp-contraction). Vậy với mỗi hàm khả tích $f$, hàm $\mathbb{E}[f \mid \mathcal{I}]$ hầu khắp nơi bằng một hàm của $x$. Lấy $f = 1_A$ với $A \in \mathcal{I}$: sai khác một tập có độ đo không, $A$ là một hợp của các đường tròn.

Vậy hệ này là một họ các phép quay ergodic, một phép quay cho hầu mọi $x$, và độ đo $m$ là trung bình của các độ đo $\delta_x \times m$ trên các đường tròn:
$$ m(A) = \int_0^1 (\delta_x \times m)(A) \, dx . $$ {#eq:edc-circles}
Ở đây $\delta_x$ là [[dirac-measure|độ đo Dirac]], và chữ $m$ thứ hai là độ đo Lebesgue trên đường tròn.

Với một hệ tổng quát ta chỉ biết σ-đại số $\mathcal{I}$. Các tập của σ-đại số này không nhất thiết có sẵn các tọa độ, và một phần riêng lẻ thường có độ đo $0$. Có phải mỗi hệ vẫn được ghép từ các hệ ergodic theo cách này không?

Với các không gian chuẩn, câu trả lời là có. Trước hết ta lập một độ đo trên phần của $x$ từ các số $\mathbb{E}[f \mid \mathcal{I}](x)$. Cách này dùng được cho mỗi σ-đại số $\mathcal{Y} \subseteq \mathcal{B}$. Sau đó định lý ergodic từng điểm cho thấy hầu mọi độ đo trong số này là ergodic.

::: check chk:edc-opening
1. Với ánh xạ của mục này, các trung bình của $f(x, y) = \cos 2\pi(y + 3x)$ có giới hạn là gì khi $x$ vô tỉ và khi $x = 0$?
2. Cho $g(x, y) = x$. Hàm $\mathbb{E}[g \mid \mathcal{I}]$ là gì?
3. Có hay không một điểm $(x, y)$ có quỹ đạo trù mật trong xuyến?
:::
