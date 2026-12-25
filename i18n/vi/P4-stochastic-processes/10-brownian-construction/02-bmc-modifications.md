---
title: Bản sửa đổi
source: content/P4-stochastic-processes/10-brownian-construction/02-bmc-modifications.md
source_hash: "13c81c8d"
translator: agent
reviewed_by: ""
---

Hai quá trình trên cùng một không gian xác suất có thể trùng nhau theo nghĩa yếu, tại mỗi thời điểm cố định, hoặc theo nghĩa mạnh, dọc theo cả quỹ đạo.

::: definition def:bmc-modification (Bản sửa đổi)
Cho $X = (X_t)_{t \in T}$ và $Y = (Y_t)_{t \in T}$ là các quá trình trên cùng một không gian xác suất, nhận giá trị trong cùng một không gian. Nếu $\mathbb{P}(X_t = Y_t) = 1$ với mỗi $t \in T$, thì $Y$ là một **bản sửa đổi của một quá trình** $X$, còn gọi là một phiên bản của nó.
:::

::: lean def:bmc-modification
:::

::: definition def:bmc-indistinguishable (Các quá trình không phân biệt được)
Hai quá trình $X$ và $Y$ là **không phân biệt được** nếu có một biến cố $\Omega_0$ với $\mathbb{P}(\Omega_0) = 1$ sao cho $X_t(\omega) = Y_t(\omega)$ với mọi $\omega \in \Omega_0$ và mọi $t \in T$.
:::

::: lean def:bmc-indistinguishable
:::

Trong định nghĩa thứ nhất, tập có độ đo không $\{X_t \ne Y_t\}$ có thể phụ thuộc vào $t$. Trong định nghĩa thứ hai, một tập có độ đo không dùng chung cho mọi thời điểm. Ta đòi hỏi một biến cố $\Omega_0$, vì tập $\{X_t = Y_t \text{ với mọi } t\}$ không nhất thiết là một biến cố khi $T$ không đếm được.

Hai quá trình không phân biệt được thì là bản sửa đổi của nhau. Một bản sửa đổi có cùng các phân phối hữu hạn chiều với quá trình: với $t_1, \ldots, t_m$, các vectơ $(X_{t_i})$ và $(Y_{t_i})$ trùng nhau bên ngoài một hợp của $m$ tập có độ đo không.

::: example ex:bmc-jump (Một bản sửa đổi có bước nhảy)
Cho $B$ là một chuyển động Brown có mọi quỹ đạo liên tục, cho $U$ có phân phối đều trên $[0, 1]$ và độc lập với $B$, và đặt $B'_t = B_t + \mathbf{1}_{\{t = U\}}$. Với mỗi $t$, $\mathbb{P}(B'_t \ne B_t) = \mathbb{P}(U = t) = 0$, nên $B'$ là một bản sửa đổi của $B$. Nhưng mỗi quỹ đạo của $B'$ khác quỹ đạo của $B$ tại một thời điểm $U(\omega)$. Vậy $\{B'_t = B_t \text{ với mọi } t\}$ là tập rỗng, và hai quá trình không phải là không phân biệt được. @fig:bmc-modification vẽ một cặp quỹ đạo.
:::

::: figure fig:bmc-modification {fig=p4-bmc-modification width=1.0 panels=2}
Một quỹ đạo Brown mô phỏng $B$ trong (a) và bản sửa đổi $B'$ của nó trong (b), với hạt giống numpy $3$. Quỹ đạo của $B'$ có giá trị $B_U + 1$ tại thời điểm ngẫu nhiên $U$, ở đây $U = 0.832$, và nó trùng với $B$ tại mọi thời điểm khác.
:::

Một lưới các thời điểm cố định bỏ sót bước nhảy với xác suất $1$. Ai nhìn vào mọi thời điểm thì thấy được bước nhảy, và tính liên tục theo biến thời gian loại trừ nó.

::: proposition prop:bmc-indistinguishable (Các bản sửa đổi chính quy thì không phân biệt được)
Cho $X$ và $Y$ là các quá trình thực trên $[0, \infty)$, và cho $Y$ là một bản sửa đổi của $X$. Nếu hầu hết mọi quỹ đạo của $X$ và hầu hết mọi quỹ đạo của $Y$ đều liên tục phải, thì $X$ và $Y$ không phân biệt được.
:::

::: proof
Cho $\Omega_0$ là một biến cố có xác suất $1$ mà trên đó ba điều sau đúng. Quỹ đạo của $X$ liên tục phải, quỹ đạo của $Y$ liên tục phải, và $X_q = Y_q$ với mọi số hữu tỉ $q \ge 0$. Điều kiện cuối là một giao đếm được của các biến cố có xác suất $1$, nên một biến cố như vậy tồn tại. Cho $\omega \in \Omega_0$ và $t \ge 0$. Chọn các số hữu tỉ $q_n > t$ với $q_n \to t$. Khi đó
$$ X_t(\omega) = \lim_n X_{q_n}(\omega) = \lim_n Y_{q_n}(\omega) = Y_t(\omega) . $$
:::

::: lean prop:bmc-indistinguishable
:::

Chứng minh này cũng đúng trên $[0, 1]^d$ cho các quá trình có quỹ đạo liên tục, vì các điểm hữu tỉ trù mật. Vậy, nếu đồng nhất các quá trình không phân biệt được với nhau, thì một quá trình có nhiều nhất một bản sửa đổi liên tục. Việc còn lại là tìm ra một bản như vậy.

Cần tính liên tục phải của cả hai quá trình, về cùng một phía. Quá trình Poisson $N$ và các giới hạn trái $N_{t-}$ của nó là bản sửa đổi của nhau, một quá trình liên tục phải và quá trình kia liên tục trái. Theo @exr:bmc-left-limits, chúng không phải là không phân biệt được.

::: check chk:bmc-modifications
1. Cho $T$ đếm được. Hãy chứng tỏ rằng một bản sửa đổi của $X$ không phân biệt được với $X$.
2. Cho $Z \sim N(0, 1)$, $X_t = tZ$ và $Y_t = -tZ$. Hai quá trình $X$ và $Y$ có cùng các phân phối hữu hạn chiều không? Quá trình $Y$ có phải là một bản sửa đổi của $X$ không?
3. Trong @ex:bmc-jump, cho $U$ nhận các giá trị $\frac13$ và $\frac23$ với xác suất $\frac12$ mỗi giá trị. Quá trình $B'$ có còn là một bản sửa đổi của $B$ không?
:::
