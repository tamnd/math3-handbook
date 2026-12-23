---
title: "Sữa trong cà phê"
source: content/N16-ergodic-theory/04-mixing/01-wmx-opening.md
source_hash: "ce568d04"
translator: agent
reviewed_by: ""
---

Cho $A$ là tập chứa sữa lúc đầu, và cho $B$ là một thìa ở một chỗ cố định. Các điểm của $A$ nằm trong $B$ tại thời điểm $n$ tạo thành tập $A \cap T^{-n}B$. Sữa được khuấy đều nếu tập này chiếm tỉ lệ $\mu(A)$ của thìa: $\mu(A \cap T^{-n}B) \approx \mu(A)\mu(B)$. Ta tính vế trái cho hai ánh xạ của xuyến, với $A = B = [0, \frac12) \times [0, 1)$, nên giá trị cần đạt là $\frac14$.

::: example ex:wmx-translation (Một phép tịnh tiến mang một tập đi vòng quanh)
Cho $R(x, y) = (x + \alpha, y + \beta)$ là một phép tịnh tiến của $\mathbb{T}^2$. Tập $R^{-n}A$ là $A$ được dời đi $-n\alpha$ theo tọa độ thứ nhất. Cho $\lVert t \rVert_{\mathbb{Z}}$ là khoảng cách từ $t$ tới số nguyên gần nhất. Hai nửa đường tròn lệch nhau một góc quay $t$ có phần chung dài $\frac12 - \lVert t \rVert_{\mathbb{Z}}$, nên
$$ m(A \cap R^{-n}A) = \tfrac12 - \lVert n\alpha \rVert_{\mathbb{Z}} . $$ {#eq:wmx-translation}
Với $\alpha$ vô tỉ, các số $n\alpha \bmod 1$ trù mật trong $[0, 1)$ (@thm:orb-irrational-rotation). Vậy độ đo của phần chung hết lần này đến lần khác tới gần $\frac12$ rồi lại tới gần $0$, và nó không có giới hạn.
:::

::: example ex:wmx-cat (Ánh xạ con mèo trải một tập ra)
Cho $T$ là ánh xạ con mèo, với ma trận $M$ có các hàng $(2, 1)$ và $(1, 1)$. Ta khẳng định rằng
$$ m(A \cap T^{-n}A) = \tfrac14 \qquad \text{với mỗi } n \ge 1 . $$ {#eq:wmx-cat}
Hàm $1_A$ không phụ thuộc vào $y$. Vậy chuỗi Fourier của nó chỉ có các sóng $e_{(l, 0)}$ với $l \in \mathbb{Z}$, và hệ số của $e_{(0, 0)}$ là $\frac12$. Theo @eq:mps-wave-toral hàm $1_A \circ T^n$ chỉ có các sóng $e_k$ với $k = M^n (l, 0)$, vì $M$ đối xứng. Cho $F_0 = 0, F_1 = 1, F_2 = 1, \dots$ là các số Fibonacci. Phép quy nạp cho thấy rằng $M^n$ có các hàng $(F_{2n+1}, F_{2n})$ và $(F_{2n}, F_{2n-1})$, nên $M^n (l, 0) = (l F_{2n+1}, l F_{2n})$. Với $n \ge 1$ và $l \ne 0$ tọa độ thứ hai khác $0$. Vậy $1_A$ và $1_A \circ T^n$ chỉ có chung sóng hằng, và theo @thm:hilb-parseval tích phân của tích của chúng là $\frac12 \cdot \frac12$.
:::

Với những tập khác, chẳng hạn một đĩa tròn, đẳng thức không còn chính xác, nhưng độ đo của phần chung dần tới tích các độ đo (@sec:wmx-mixing).

Giả sử $1, \alpha, \beta$ độc lập tuyến tính trên $\mathbb{Q}$. Khi đó phép tịnh tiến $R$ là ergodic, theo lập luận cho đường tròn: $e_k \circ R = e^{2 \pi i (k_1 \alpha + k_2 \beta)} e_k$, và thừa số này chỉ bằng $1$ khi $k = 0$. Ánh xạ con mèo cũng ergodic, như ta chứng minh trong @sec:wmx-averages. Vậy tính ergodic không thấy được khác biệt giữa khuấy tách và xoay tách.

@fig:wmx-correlations cho thấy độ đo của phần chung với ba hệ. Hệ thứ nhất không bao giờ ổn định, và hệ thứ hai hội tụ nhanh. Hệ thứ ba, lấy từ @sec:wmx-chacon, phần lớn thời gian ở gần tích, nhưng vẫn mãi mãi rời xa nó tại những thời điểm hiếm hoi.

::: figure fig:wmx-correlations {fig=n16-wmx-correlations width=0.95}
Độ đo của $A \cap T^{-n}A$ theo $n$. Trái: một phép quay của đường tròn và $A = [0, \frac12)$. Giữa: phép dịch Markov của @ex:mps-markov và $A = [0]$. Phải: phép biến đổi Chacon và một tập $A$ có độ đo $\frac23$. Đường đứt nét là $\mu(A)^2$.
:::

::: check chk:wmx-opening
1. Tính $m(A \cap R_\alpha^{-n}A)$ với $A = [0, \frac12)$, $\alpha = \frac13$ và $n = 1, 2, 3$.
2. Cho $T$ là ánh xạ con mèo và $B = [0, 1) \times [0, \frac12)$. Tìm $m(A \cap T^{-n}B)$ với mỗi $n \ge 0$, trong đó $A$ như ở trên.
:::
