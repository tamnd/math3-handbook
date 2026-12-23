---
title: "Từ các tập đến các hệ"
source: content/N16-ergodic-theory/11-multiple-recurrence/02-fmr-correspondence.md
source_hash: "f2d180db"
translator: agent
reviewed_by: ""
---

Một tập $E$ các số nguyên là một dãy các số không và số một. Phép dịch làm dãy này dịch chuyển, và tỉ lệ các số một trong một khoảng dài là một trung bình dọc theo một quỹ đạo. Khi qua giới hạn, các trung bình trở thành một độ đo.

::: theorem thm:fmr-correspondence (Nguyên lý tương ứng Furstenberg)
Cho $E \subseteq \mathbb{Z}$. Khi đó có một hệ chuẩn khả nghịch $(X, \mathcal{B}, \mu, T)$ và một tập $A \in \mathcal{B}$ với $\mu(A) = d^*(E)$, sao cho với mọi $k \ge 1$ và mọi $n_1, \dots, n_k \in \mathbb{Z}$
$$ d^*\big( E \cap (E - n_1) \cap \dots \cap (E - n_k) \big) \ge \mu\big( A \cap T^{-n_1}A \cap \dots \cap T^{-n_k}A \big) . $$ {#eq:fmr-correspondence}
:::

Đây là **nguyên lý tương ứng Furstenberg**. Tập ở vế trái chứa $a$ khi và chỉ khi tất cả các số $a, a + n_1, \dots, a + n_k$ thuộc $E$. Vậy một hệ mà trong đó $A$ có nhiều lần quay lại đồng thời cho nhiều hình mẫu trong $E$.

::: proof
*Điểm.* Đặt $X = \{0, 1\}^{\mathbb{Z}}$. Đây là một không gian mêtric compact, và phép dịch $(Tx)_n = x_{n+1}$ là một phép đồng phôi. Đặt $A = \{ x : x_0 = 1 \}$. Tập $A$ vừa mở vừa đóng. Gọi $\omega \in X$ là dãy có $\omega_m = 1$ với $m \in E$ và $\omega_m = 0$ với $m \notin E$. Với mọi số nguyên $m$ và $n$
$$ T^m \omega \in T^{-n}A \iff \omega_{m + n} = 1 \iff m + n \in E \iff m \in E - n . $$ {#eq:fmr-dictionary}

*Độ đo.* Theo @eq:fmr-banach-density có các khoảng $I_i = [M_i, M_i + N_i)$ với $N_i \to \infty$ và $\frac{1}{N_i} \lvert E \cap I_i \rvert \to d^*(E)$. Đặt
$$ \mu_i = \frac{1}{N_i} \sum_{m \in I_i} \delta_{T^m \omega} . $$
Mỗi $\mu_i$ là một độ đo xác suất trên $X$. Không gian $C(X)$ khả li (@cor:sw-separable). Vậy có một dãy con của các phiếm hàm $f \mapsto \int f \, d\mu_i$ hội tụ tại mỗi $f \in C(X)$, theo @prop:wtop-sequential. Ta vẫn dùng ký hiệu $\mu_i$ cho dãy con. Giới hạn là một phiếm hàm dương có giá trị $1$ tại hàm $1$. Theo @thm:rmk-riesz nó là $f \mapsto \int f \, d\mu$ với một độ đo xác suất Borel $\mu$ trên $X$.

*Tính bất biến.* Với $f \in C(X)$ các tổng của $f(T^{m+1}\omega)$ và của $f(T^m \omega)$ theo $m \in I_i$ khác nhau ở hai số hạng. Vậy $\int f \circ T \, d\mu_i - \int f \, d\mu_i$ có giá trị tuyệt đối không quá $\frac{2}{N_i} \max \lvert f \rvert$. Do đó $\int f \circ T \, d\mu = \int f \, d\mu$ với mỗi $f \in C(X)$, và $T$ bảo toàn $\mu$ theo tính duy nhất trong @thm:rmk-riesz. Vậy $(X, \mathcal{B}, \mu, T)$ là một hệ chuẩn khả nghịch.

*Tập.* Hàm chỉ thị của $W = A \cap T^{-n_1}A \cap \dots \cap T^{-n_k}A$ liên tục, vì $A$ vừa mở vừa đóng. Theo @eq:fmr-dictionary
$$ \mu_i(W) = \frac{1}{N_i} \Big\lvert I_i \cap E \cap (E - n_1) \cap \dots \cap (E - n_k) \Big\rvert . $$
Vế trái dần tới $\mu(W)$. Vế phải không quá $\frac{s_{N_i}}{N_i}$, trong đó $s_N$ là số phần tử lớn nhất mà $E \cap (E - n_1) \cap \dots \cap (E - n_k)$ có trong một khoảng có độ dài $N$. Thương này dần tới mật độ Banach trên. Vậy @eq:fmr-correspondence đúng. Cũng công thức đó, khi không có các tập $E - n_j$, cho $\mu(A) = \lim \frac{1}{N_i} \lvert I_i \cap E \rvert = d^*(E)$.
:::

Trong @fig:fmr-correspondence khoảng có $24$ vị trí. Định lý lấy các khoảng ngày càng dài.

::: figure fig:fmr-correspondence {fig=n16-fmr-correspondence width=0.95}
Một tập $E$ được xem như một điểm của phép dịch. Mỗi vị trí bắt đầu $m$ trong khoảng $I$ với $m \in E$ và $m + 2 \in E$ là một điểm $T^m \omega$ trong $A \cap T^{-2}A$. Tỉ lệ các vị trí bắt đầu này là độ đo của $A \cap T^{-2}A$ đối với độ đo trung bình.
:::

::: example ex:fmr-odd-even (Các số lẻ và các tập ngẫu nhiên)
Với các số lẻ, hệ có hai điểm với độ đo $\frac12$ mà $T$ đổi chỗ cho nhau, và $A$ là một trong hai điểm đó. Số $\mu(A \cap T^{-n}A)$ bằng $\frac12$ với $n$ chẵn và bằng $0$ với $n$ lẻ. Bây giờ đưa mỗi số nguyên vào $E$ với xác suất $\frac12$, một cách độc lập. Hầu chắc chắn $E$ chứa các khối có mọi độ dài, nên $d^*(E) = 1$, và $\mu$ có thể là khối lượng điểm tại dãy toàn số một. Các khoảng $[1, N]$ cho phép dịch Bernoulli, với $\mu(A) = \frac12$.
:::

## Điều ta phải chứng minh

Cho $k \ge 1$, và cho $A$ là một tập có độ đo dương trong một hệ. Ta nói rằng $A$ *quay lại dọc theo các cấp số cộng có độ dài $k$* nếu
$$ \liminf_{N \to \infty} \frac1N \sum_{n=0}^{N-1} \mu\big( A \cap T^{-n}A \cap T^{-2n}A \cap \dots \cap T^{-(k-1)n}A \big) > 0 . $$ {#eq:fmr-positive}
Định lý Furstenberg nói rằng điều này đúng với mỗi hệ, mỗi $A$ có $\mu(A) > 0$ và mỗi $k$ (@thm:fmr-multiple-recurrence).

Ta hãy xem vì sao như thế là đủ. Cho $d^*(E) > 0$, và lấy hệ cùng tập $A$ của @thm:fmr-correspondence. Nếu @eq:fmr-positive đúng, thì vô hạn số hạng của tổng là dương, nên có một số hạng như vậy với $n \ge 1$. Theo @eq:fmr-correspondence với $n_j = jn$, tập mọi số $a$ có $a, a + n, \dots, a + (k-1)n \in E$ có mật độ Banach trên dương. Nói riêng, tập này khác rỗng, và $E$ chứa một cấp số cộng $k$ số hạng.

Với $k = 1$ trung bình trong @eq:fmr-positive là $\mu(A)$. Với $k = 2$ định lý ergodic trung bình cho giới hạn $\int \lvert P 1_A \rvert^2 \, d\mu \ge \mu(A)^2$, trong đó $P$ là phép chiếu lên các hàm bất biến. Từ $k = 3$ trở đi, không định lý nào về một lũy thừa của $T$ là đủ.

Vì sao ta đòi hỏi một trung bình dương, chứ không chỉ một $n$ tốt? Chứng minh xây dựng hệ từ các mảnh nhỏ, và ở mỗi bước nó cần nhiều thời điểm tốt của mảnh trước đó.

::: check chk:fmr-correspondence
1. Cho $E$ là tập các bội của $5$. Mô tả hệ và $A$, rồi tính cả hai vế của @eq:fmr-correspondence với $k = 1$ và $n_1 = 1$, $n_1 = 5$.
2. Chứng minh dùng tính vừa mở vừa đóng của $A$ ở đâu?
3. Cho $E$ gồm các số nguyên dương chẵn và các số nguyên âm $m$ với $m \equiv 0$ hoặc $1 \pmod 5$. Tính $d^*(E)$ và cả hai vế của @eq:fmr-correspondence với $n_1 = 1$, với hệ của chứng minh.
:::
