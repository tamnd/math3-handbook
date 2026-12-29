---
title: "Quy hoạch tuyến tính trong thời gian đa thức"
source: content/C17-convex-analysis/12-path-following/07-pfol-linear.md
source_hash: "d30edd41"
translator: agent
reviewed_by: ""
---

Một phương pháp bám đường chỉ tiến gần đến nghiệm. Với một quy hoạch tuyến tính có dữ liệu hữu tỉ, một điểm đủ gần có thể được làm tròn thành một đỉnh tối ưu chính xác. Độ dài bit của @def:lpcx-bit-size cho biết thế nào là đủ gần, như nó đã làm với phương pháp ellipsoid ở @sec:lpcx-ellipsoid.

::: theorem thm:pfol-rounding (Nghiệm chính xác bằng phương pháp bám đường) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $A \in \mathbb{Q}^{m \times n}$, $b \in \mathbb{Q}^m$ và $c \in \mathbb{Q}^n$ có độ dài bit $L$. Giả sử $P = \{ x : A x \le b \}$ bị chặn, và ta biết một điểm $y_0$ và một bán kính $r \in (0, 1]$ với $B(y_0, r) \subseteq P$. Khi đó phương pháp của @thm:pfol-milestone với hàm chắn lôgarit và $\varepsilon = 2^{-3L}$, rồi thêm không quá $n$ bước làm sạch, tìm ra một đỉnh tối ưu của $\min \{ c^{\mathsf{T}} x : x \in P \}$. Nó dùng $O \big( \sqrt{m} \, (L + \log(1/r)) \big)$ bước Newton.
:::

::: proof
Cho $L_0 < L$ là số của @lem:lpcx-vertex-bits ứng với hệ $A x \le b$, và cho $c^*$ là giá trị nhỏ nhất. Vì $P$ bị chặn và khác rỗng, $c^*$ là giá trị tại một đỉnh. Nếu $c = 0$ thì mọi đỉnh đều tối ưu, và phép làm sạch ở (2) cho một đỉnh từ $y_0$ mà không cần bước Newton nào. Vậy ta giả sử $c \ne 0$, như @thm:pfol-milestone đòi hỏi.

(1) Các giá trị khác nhau tại các đỉnh sai khác nhau nhiều hơn $2^{-2L}$. Theo @lem:lpcx-vertex-bits, mỗi đỉnh có dạng $v = \alpha / \beta$ với các số nguyên và $\lvert \beta \rvert < 2^{L_0}$. Viết $c_j = p_j / q_j$ ở dạng tối giản và $q = \prod_j q_j < 2^{\operatorname{size}(c)}$. Khi đó $q \beta \, c^{\mathsf{T}} v$ là một số nguyên. Vậy hai giá trị khác nhau $c^{\mathsf{T}} v \ne c^{\mathsf{T}} v'$ sai khác nhau ít nhất $1 / (q \lvert \beta \beta' \rvert) > 2^{- \operatorname{size}(c) - 2 L_0} \ge 2^{-2L}$.

(2) Phép làm sạch. Cho $x \in P$. Nếu các hàng chặt tại $x$ có hạng $n$ thì $x$ là một đỉnh. Nếu không, chọn $d \ne 0$ sao cho $a_i^{\mathsf{T}} d = 0$ với mọi hàng chặt và $c^{\mathsf{T}} d \le 0$. Vì $P$ bị chặn, có một $\tau$ lớn nhất với $x + \tau d \in P$. Tại $x + \tau d$, một hàng mới $a_j$ chặt, với $a_j^{\mathsf{T}} d > 0$, nên $a_j$ không nằm trong không gian sinh bởi các hàng chặt cũ. Hạng tăng thêm ít nhất một, và $c^{\mathsf{T}} x$ không tăng. Sau không quá $n$ bước như vậy ta đến một đỉnh $v$ với $c^{\mathsf{T}} v \le c^{\mathsf{T}} x$.

(3) Độ chính xác. Mỗi đỉnh có $\lvert v_j \rvert < 2^{L_0}$, và $\sum_j \lvert c_j \rvert < 2^{\operatorname{size}(c)}$. Vậy $\lvert c^{\mathsf{T}} v \rvert < 2^{\operatorname{size}(c) + L_0}$, và độ rộng $V$ của @sec:pfol-milestone thỏa mãn $V < 2^{\operatorname{size}(c) + L_0 + 1} \le 2^L$. Phương pháp dừng tại $x$ với $c^{\mathsf{T}} x - c^* \le \varepsilon V < 2^{-2L}$. Phép làm sạch cho một đỉnh $v$ với $c^{\mathsf{T}} v - c^* < 2^{-2L}$, và theo (1), $c^{\mathsf{T}} v = c^*$.

(4) Đếm số bước. Nếu $\pi = 0$ thì không có gì phải chặn. Nếu không, tâm giải tích $x_F$ và điểm biên $p = x_F + (y_0 - x_F)/\pi$ nằm trong $P \subseteq B(0, R)$ với $R = \sqrt{n} \, 2^{L_0}$, vì $P$ là bao lồi của các đỉnh của nó. Khi đó $y_0 - p = (1 - \pi)(x_F - p)$. Hình cầu $B(y_0, r)$ nằm trong $P$ và $p$ là một điểm biên, nên $r \le \lvert y_0 - p \rvert \le 2 R (1 - \pi)$. Thế $\nu = m$, $1/(1 - \pi) \le 2R/r$ và $1/\varepsilon = 2^{3L}$ vào @eq:pfol-milestone. Vì $\log m$ và $\log n$ không lớn hơn $L$, số bước là $O(\sqrt{m} (L + \log(1/r)))$.
:::

Định lý đếm các bước Newton trong số học thực chính xác. Một cận cho số phép toán bit cần các số đã làm tròn, như @thm:lpcx-rounded cung cấp cho phương pháp ellipsoid, và ở đây ta không thực hiện việc đó. Giả thiết về một hình cầu đã biết cũng không thiết yếu: phép nhúng tự đối ngẫu của @sec:pfol-primal-dual không cần điểm trong nào và giữ số lần lặp ở cấp $\sqrt{n} L$ [@yetoddmizuno1994]. Renegar đưa ra phương pháp bám đường đầu tiên cho quy hoạch tuyến tính có cận đa thức [@renegar1988], và Gonzaga đưa ra một phương pháp khác ngay sau đó [@gonzaga1989]. @tbl:pfol-ellipsoid so sánh hai phương pháp của cuốn sách này.

| | phương pháp ellipsoid (@thm:lpcx-khachiyan) | phương pháp bám đường (@thm:pfol-rounding) |
|---|---|---|
| số bước | $6 n (n + 1) L$ | $O(\sqrt{m} \, (L + \log(1/r)))$ |
| khối lượng tính toán mỗi bước | $O(m n + n^2)$ | $O(m n^2 + n^3)$ |
| cần gì | một hàng tách | hàm chắn và hai đạo hàm đầu tiên của nó |
| mở rộng cho | mọi tập lồi có một thủ tục tách | mọi tập lồi có một hàm chắn tính được |

: Phương pháp ellipsoid và phương pháp bám đường cho một quy hoạch tuyến tính có $m$ hàng, $n$ biến và độ dài bit $L$. Số bước của phương pháp ellipsoid là cho một lần kiểm tra tính chấp nhận được, và khối lượng tính toán mỗi bước đếm các phép toán số học. {#tbl:pfol-ellipsoid}

Hai số bước khác nhau nhiều nhất ở sự phụ thuộc vào số chiều. Phương pháp ellipsoid cần $O(n^2 L)$ bước với mọi số hàng. Phương pháp bám đường cần $O(\sqrt{m} \, L)$ bước Newton, và mỗi bước Newton là việc giải một hệ tuyến tính có cỡ bằng cỡ của bài toán.

::: check chk:pfol-linear
(a) Với bài toán quy hoạch của cuốn sách, hãy liệt kê các giá trị $3 x_1 + 2 x_2$ tại bốn đỉnh. Cận nào của khe bảo đảm rằng phép làm sạch cho nghiệm tối ưu? (b) Trong phần (2) của chứng minh, tại sao có một $\tau$ lớn nhất? (c) Với $m = 10^4$ hàng và $L = 10^6$, hãy so sánh $\sqrt{m} L$ với $n^2 L$ khi $n = 10^3$.
:::
