---
title: Những gì σ-đại số tích không thấy được
source: content/P4-stochastic-processes/01-kolmogorov-extension/06-kext-countable.md
source_hash: "9c29daff"
translator: agent
reviewed_by: ""
---

Một tập trụ nhìn vào hữu hạn thời điểm. Các hợp và giao đếm được của các tập trụ nhìn vào đếm được thời điểm. Định lý tiếp theo nói rằng σ-đại số tích không chứa gì hơn thế.

::: theorem thm:kext-countable-coordinates (Các biến cố phụ thuộc vào đếm được tọa độ)
Cho $(E, \mathcal{E})$ là một không gian đo được và $T$ là một tập khác rỗng. Với mỗi $A \in \mathcal{E}^{\otimes T}$, có một tập đếm được $T_0 \subseteq T$ và một tập $B \in \mathcal{E}^{\otimes T_0}$ với $A = \pi_{T_0}^{-1}(B)$. Vậy nếu $\omega \in A$ và $\omega'$ trùng với $\omega$ trên $T_0$ thì $\omega' \in A$.
:::

::: proof
Gọi $\mathcal{G}$ là họ các tập $A \subseteq E^T$ có dạng $\pi_{T_0}^{-1}(B)$ với $T_0$ đếm được và $B \in \mathcal{E}^{\otimes T_0}$. Mỗi trụ đo được thuộc $\mathcal{G}$, với một $T_0$ hữu hạn. Nếu $A = \pi_{T_0}^{-1}(B)$ thì $E^T \setminus A = \pi_{T_0}^{-1}(E^{T_0} \setminus B)$. Cho $A_n = \pi_{T_n}^{-1}(B_n)$ với $n \ge 1$, và đặt $U = \bigcup_n T_n$, một tập đếm được. Phép thu hẹp từ $U$ xuống $T_n$ là đo được, như trong phần 1 của @prop:kext-cylinder-product. Vậy $A_n = \pi_U^{-1}(C_n)$ với $C_n \in \mathcal{E}^{\otimes U}$, và $\bigcup_n A_n = \pi_U^{-1}(\bigcup_n C_n)$. Vậy $\mathcal{G}$ là một σ-đại số chứa các trụ đo được, nên nó chứa $\mathcal{E}^{\otimes T}$ theo @prop:kext-cylinder-product. Khẳng định cuối đúng vì việc $\omega' \in A$ chỉ phụ thuộc vào $\omega'|_{T_0} = \omega|_{T_0}$.
:::

::: lean thm:kext-countable-coordinates
:::

@fig:kext-countable cho thấy ý nghĩa của định lý khi $T = [0, 1]$.

::: figure fig:kext-countable {fig=p4-kext-countable width=1.0 panels=2}
Các quỹ đạo trùng nhau trên một tập đếm được. (a) Một quỹ đạo liên tục $\omega$ và quỹ đạo $\omega'$ chỉ khác nó tại một thời điểm $s$. (b) Quỹ đạo $\omega$ và một quỹ đạo thứ hai $\omega''$ trùng với nó tại $16$ điểm đầu tiên của một dãy $T_0$ và vọt lên trên nó giữa các điểm đó.
:::

::: proposition prop:kext-continuous-not-measurable (Tính liên tục không phải là một biến cố)
Cho $T = [0, 1]$ và $S = \mathbb{R}$.

1. Tập $C[0, 1]$ các quỹ đạo liên tục không thuộc $\mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$.
2. Có hai quá trình $(B_t)$ và $(B'_t)$ trên cùng một không gian xác suất với cùng các phân phối hữu hạn chiều. Mọi quỹ đạo của $B$ đều liên tục, và không quỹ đạo nào của $B'$ liên tục.
:::

::: proof
1. Giả sử $C[0, 1] = \pi_{T_0}^{-1}(B)$ với một $T_0$ đếm được, như trong @thm:kext-countable-coordinates. Chọn $s \in [0, 1] \setminus T_0$, điểm này tồn tại vì $[0, 1]$ không đếm được. Quỹ đạo $\omega = 0$ liên tục, và $\omega' = \mathbf{1}_{\{s\}}$ trùng với nó trên $T_0$. Vậy $\omega' \in C[0, 1]$, điều này sai.
2. Cho $(B_t)$ là một chuyển động Brown trên $[0, 1]$ có quỹ đạo liên tục (@thm:brown-levy-construction), và cho $U$ có phân phối đều trên $[0, 1]$ và độc lập với nó. Đặt $B'_t = B_t + \mathbf{1}_{\{t = U\}}$. Với một $t$ cố định, $\mathbb{P}(B'_t \ne B_t) = \mathbb{P}(U = t) = 0$, nên với mỗi $J$ hữu hạn, các vectơ $(B_t)_{t \in J}$ và $(B'_t)_{t \in J}$ bằng nhau hầu chắc chắn. Mỗi quỹ đạo của $B'$ nhảy một bước $1$ tại thời điểm $U$.
:::

::: lean prop:kext-continuous-not-measurable
:::

Theo @prop:kext-unique, hai quá trình của phần 2 có cùng phân phối trên $\mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$. Vậy không biến cố nào của σ-đại số này phân biệt được chúng. P3 đã gặp ví dụ này sau @def:brown-brownian, ở đó hầu như không quỹ đạo nào của $B'$ liên tục. Điều tương tự đúng với tập $\{\sup_t X_t \le 1\}$ (@exr:kext-sup-not-measurable) và với các quỹ đạo bị chặn hoặc các quỹ đạo tăng (@exr:kext-not-measurable-sets).

Độ đo trên tích vẫn mang thông tin. Cho $\mu$ là phân phối của quá trình chính tắc với hiệp phương sai Brown trên $[0, 1]$. Mỗi tập $A \in \mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$ với $A \supseteq C[0, 1]$ đều có $\mu(A) = \mathbb{P}(B \in A) = 1$ theo @prop:kext-unique, vì các quỹ đạo của $B$ liên tục. Vậy $C[0, 1]$ có độ đo ngoài bằng $1$. Chương 10 của tập này sửa mỗi $X_t$ trên một tập có độ đo không để có các quỹ đạo liên tục, bằng định lý Kolmogorov-Chentsov.

::: check chk:kext-countable
1. Hãy chứng tỏ rằng $\{\omega : \omega(q) > 0 \text{ với mỗi số hữu tỉ } q \in [0, 1]\}$ thuộc $\mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$. Tập $T_0$ nào dùng được?
2. Với các quá trình của phần 2 ở trên, hãy tìm $\mathbb{P}(\sup_{t \in [0, 1]} (B'_t - B_t) = 1)$.
3. Hãy chứng tỏ rằng tập một điểm $\{0\}$ của $\mathbb{R}^{[0, 1]}$ không thuộc $\mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$.
:::
