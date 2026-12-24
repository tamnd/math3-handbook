---
title: "Trộn bậc cao"
source: content/N16-ergodic-theory/04-mixing/06-wmx-orders.md
source_hash: "f9f0101a"
translator: agent
reviewed_by: ""
---

Định lý Szemerédi đòi hỏi các điểm $x, T^n x, T^{2n} x, \dots$ cùng nằm trong một tập, tức là xét nhiều thời điểm cùng một lúc. Trong một hệ trộn yếu, ta tìm được các trung bình của những tích như vậy. Công cụ ở đây dùng các sai phân của một dãy vectơ để kiểm soát trung bình của dãy.

::: lemma lem:wmx-van-der-corput (Van der Corput)
Cho $H$ là một không gian Hilbert và $(u_n)_{n \ge 0}$ là một dãy trong $H$ với $\lVert u_n \rVert \le C$. Với $h \ge 0$ cho $\gamma_h$ là giới hạn trên của $\big\lvert \frac1N \sum_{n<N} \langle u_{n+h}, u_n \rangle \big\rvert$ khi $N \to \infty$. Nếu $\frac1L \sum_{h<L} \gamma_h \to 0$ khi $L \to \infty$, thì $\big\lVert \frac1N \sum_{n<N} u_n \big\rVert \to 0$ khi $N \to \infty$.
:::

Đây là **bổ đề sai phân van der Corput**.

::: proof
Cố định $L \ge 1$ và đặt $v_n = \frac1L \sum_{h<L} u_{n+h}$. Nếu một tổng của $N$ số hạng liên tiếp $u_n$ được dời đi $h$ chỗ, nó thay đổi nhiều nhất $2hC$. Vậy $\frac1N \sum_{n<N} u_n$ và $\frac1N \sum_{n<N} v_n$ khác nhau nhiều nhất $2LC / N$. Theo tính lồi của bình phương của chuẩn,
$$ \Big\lVert \frac1N \sum_{n<N} v_n \Big\rVert^2 \le \frac1N \sum_{n<N} \lVert v_n \rVert^2 = \frac{1}{L^2} \sum_{h, h' < L} \frac1N \sum_{n<N} \langle u_{n+h}, u_{n+h'} \rangle . $$
Cho $h \ge h'$. Với một sai số nhiều nhất $2 h' C^2 / N$, trung bình bên trong là $\frac1N \sum_{n<N} \langle u_{n+h-h'}, u_n \rangle$, và giới hạn trên của môđun của nó là $\gamma_{h-h'}$. Với $h < h'$ lấy liên hợp phức. Với mỗi $h'$ một hiệu $\lvert h - h' \rvert = j$ xuất hiện nhiều nhất hai lần, nên
$$ \limsup_{N \to \infty} \Big\lVert \frac1N \sum_{n<N} u_n \Big\rVert^2 \le \frac{1}{L^2} \sum_{h, h' < L} \gamma_{\lvert h - h' \rvert} \le \frac{2}{L} \sum_{j<L} \gamma_j . $$ {#eq:wmx-vdc}
Vế trái không phụ thuộc vào $L$. Cho $L \to \infty$.
:::

::: theorem thm:wmx-multiple (Các trung bình dọc theo nhiều lũy thừa)
Cho $T$ trộn yếu, khả nghịch hay không, cho $k \ge 1$, và cho $f_1, \dots, f_k$ là các hàm đo được bị chặn. Khi đó trong $L^2(\mu)$
$$ \frac1N \sum_{n=0}^{N-1} (f_1 \circ T^n)(f_2 \circ T^{2n}) \cdots (f_k \circ T^{kn}) \to \int f_1 \, d\mu \int f_2 \, d\mu \cdots \int f_k \, d\mu . $$ {#eq:wmx-multiple}
:::

::: proof
Ta dùng quy nạp theo $k$. Trường hợp $k = 1$ là @thm:bkh-von-neumann, vì $T$ là ergodic. Cho $k \ge 2$.

*Quy về tích phân bằng không.* Đặt $a_j = \int f_j \, d\mu$ và $g_j = f_j - a_j$. Việc thay lần lượt từng thừa số cho
$$ \prod_{j=1}^{k} f_j \circ T^{jn} - \prod_{j=1}^{k} a_j = \sum_{i=1}^{k} \Big( \prod_{j<i} a_j \Big) \, (g_i \circ T^{in}) \prod_{j>i} f_j \circ T^{jn} . $$
Mỗi số hạng ở vế phải là một tích có cùng dạng, và thừa số thứ $i$ của nó có tích phân $0$. Vậy ta chỉ cần chứng tỏ rằng các trung bình trong @eq:wmx-multiple dần tới $0$ nếu $\int f_i \, d\mu = 0$ với một $i$ nào đó.

*Các sai phân.* Đặt $u_n = \prod_j f_j \circ T^{jn}$. Các hàm này bị chặn bởi $\prod_j \lVert f_j \rVert_\infty$. Với $h \ge 0$ đặt $F_j = (f_j \circ T^{jh}) \, \overline{f_j}$. Khi đó $\langle u_{n+h}, u_n \rangle$ là tích phân của $\prod_j F_j \circ T^{jn}$. Hàm này là $\big( F_1 \prod_{j \ge 2} F_j \circ T^{(j-1)n} \big) \circ T^n$, và $T^n$ bảo toàn $\mu$, nên
$$ \langle u_{n+h}, u_n \rangle = \int F_1 \, (F_2 \circ T^n) (F_3 \circ T^{2n}) \cdots (F_k \circ T^{(k-1)n}) \, d\mu . $$ {#eq:wmx-differences}
Bây giờ có $k - 1$ thừa số phụ thuộc vào $n$. Áp dụng giả thiết quy nạp cho $F_2, \dots, F_k$ rồi lấy tích vô hướng với $\overline{F_1}$, ta có $\frac1N \sum_{n<N} \langle u_{n+h}, u_n \rangle \to \prod_{j} \int F_j \, d\mu$, nên $\gamma_h = \prod_{j} \lvert \langle U^{jh} f_j, f_j \rangle \rvert$.

*Kết luận.* Đặt $b_m = \lvert \langle U^m f_i, f_i \rangle \rvert$. Khi đó $\gamma_h \le C' b_{ih}$ với hằng số $C' = \prod_{j \ne i} \lVert f_j \rVert_\infty^2$. Theo @eq:wmx-weak-functions và $\int f_i \, d\mu = 0$ các trung bình của $b_m$ dần tới $0$. Các số $ih$ với $h < L$ nằm trong số các $m < iL$. Vậy trung bình của $b_{ih}$ theo $h < L$ nhiều nhất bằng $i$ lần trung bình của $b_m$ theo $m < iL$, và nó dần tới $0$. Do đó @lem:wmx-van-der-corput cho $\frac1N \sum_{n<N} u_n \to 0$.
:::

Lấy $f_1 = \dots = f_k = 1_A$ và tích vô hướng với $1_A$. Trong một hệ trộn yếu
$$ \frac1N \sum_{n=0}^{N-1} \mu(A \cap T^{-n}A \cap \dots \cap T^{-kn}A) \to \mu(A)^{k+1} . $$ {#eq:wmx-szemeredi}
Vậy nếu $\mu(A) > 0$, thì có một điểm nào đó của $A$ quay lại $A$ sau $n, 2n, \dots, kn$ bước, với một $n \ge 1$ nào đó. Chương 11 chứng minh điều này cho mọi hệ và từ đó suy ra định lý Szemerédi. Với @eq:wmx-multiple tính ergodic là chưa đủ. Với $R_\alpha$, $f_1 = e_2$ và $f_2 = e_{-1}$ mỗi số hạng là $e_{2}(x + n\alpha) e_{-1}(x + 2n\alpha) = e_1(x)$, nên giới hạn là $e_1$ chứ không phải $0$.

::: definition def:wmx-order-k (Trộn bậc k)
Cho $k \ge 2$. Một hệ là **trộn bậc k** nếu $\mu(A_1 \cap T^{-n_2}A_2 \cap \dots \cap T^{-n_k}A_k) \to \mu(A_1) \cdots \mu(A_k)$ với mọi $A_1, \dots, A_k \in \mathcal{B}$ khi tất cả các khoảng hở $n_2, n_3 - n_2, \dots, n_k - n_{k-1}$ dần tới vô cực.
:::

Trộn bậc $2$ chính là trộn. Ánh xạ nhân đôi và các phép dịch Bernoulli trộn mọi bậc (@exr:wmx-doubling-orders). Chưa ai biết một hệ trộn nào mà không trộn bậc $3$. Một bản thảo của OpenAI, đề ngày 23 tháng 9 năm 2026, tuyên bố rằng mỗi hệ trộn đều trộn mọi bậc [@openai2026ai]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó.

::: check chk:wmx-orders
1. Cho $H = \mathbb{C}$ và $u_n = e^{2 \pi i n^2 \alpha}$ với $\alpha$ vô tỉ. Tìm $\gamma_h$ với $h \ge 1$. Khi đó @lem:wmx-van-der-corput nói gì về $n^2 \alpha \bmod 1$?
2. Viết @eq:wmx-differences với $k = 2$ và kiểm tra nó.
:::
