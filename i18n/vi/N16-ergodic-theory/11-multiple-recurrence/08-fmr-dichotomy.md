---
title: "Một trong hai trường hợp luôn xảy ra"
source: content/N16-ergodic-theory/11-multiple-recurrence/08-fmr-dichotomy.md
source_hash: "161d455f"
translator: agent
reviewed_by: ""
---

Từ một σ-đại số SZ, ta có thể đi lên bằng một mở rộng trộn yếu hoặc bằng một mở rộng compact. Ta còn phải chỉ ra rằng luôn có một trong hai con đường này.

::: theorem thm:fmr-dichotomy (Trộn yếu, hoặc có một mở rộng compact ở giữa)
Cho $(X, \mathcal{B}, \mu, T)$ là chuẩn, khả nghịch và ergodic, và cho $\mathcal{Y}$ là một σ-đại số bất biến. Giả sử $X$ không phải là một mở rộng trộn yếu của $\mathcal{Y}$. Khi đó có một σ-đại số bất biến $\mathcal{Z} \subseteq \mathcal{B}$ với $\mathcal{Y} \subseteq \mathcal{Z}$ và $\mathcal{Y} \ne \mathcal{Z}$ là một mở rộng compact của $\mathcal{Y}$.
:::

::: proof
*Một hàm mới.* Đặt $\lambda = \mu \times_{\mathcal{Y}} \mu$. Vì $T \times T$ không ergodic đối với $\lambda$, có một tập $W$ với $0 < \lambda(W) < 1$ bất biến dưới $T \times T$. Hàm $H = 1_W$ bất biến và không là hằng. Theo @lem:edc-kernel-detects có một hàm bị chặn $g$ và một hàm bị chặn $H'$ bất biến dưới $T \times T$, sao cho
$$ F = H' * g = H * g - \mathbb{E}[H * g \mid \mathcal{Y}] \ne 0 . $$
Vậy $F$ bị chặn và $\mathbb{E}[F \mid \mathcal{Y}] = 0$. Do đó $F$ không đo được theo $\mathcal{Y}$: nếu không thì $F = \mathbb{E}[F \mid \mathcal{Y}] = 0$. Theo phần 2 của @lem:edc-kernel-compact, áp dụng cho $H'$ và $g$, hàm $F$ hầu tuần hoàn có điều kiện trên $\mathcal{Y}$. Phần này dùng giả thiết $T$ ergodic.

*Một σ-đại số.* Gọi $\mathcal{A}$ là tập mọi hàm hầu tuần hoàn có điều kiện trên $\mathcal{Y}$, và gọi $V$ là bao đóng của nó trong $L^2(\mu)$. Đặt
$$ \mathcal{Z} = \{ A \in \mathcal{B} : 1_A \in V \} . $$ {#eq:fmr-new-algebra}
Cho $u, v \in V$ bị chặn. Chọn $u_i \to u$ và $v_j \to v$ trong $L^2(\mu)$ với $u_i, v_j \in \mathcal{A}$. Theo @lem:fmr-ap-algebra, $u_i v_j \in \mathcal{A}$. Với $j$ cố định, hàm $v_j$ bị chặn, nên $u_i v_j \to u v_j$ và $u v_j \in V$. Hàm $u$ bị chặn, nên $u v_j \to uv$ và $uv \in V$. Vậy $\mathcal{Z}$ chứa giao của hai tập bất kỳ của nó. Nó chứa $X$ và chứa các phần bù, vì $1 \in \mathcal{A}$. Một hợp tăng của các tập của $\mathcal{Z}$ là một giới hạn trong $L^2(\mu)$, nên nó thuộc $\mathcal{Z}$. Do đó $\mathcal{Z}$ là một σ-đại số. Nó chứa $\mathcal{Y}$, vì các hàm bị chặn đo được theo $\mathcal{Y}$ thuộc $\mathcal{A}$.

*Các hàm của nó.* Ta chỉ ra rằng mỗi $f \in \mathcal{A}$ đo được theo $\mathcal{Z}$, sai khác một tập có độ đo không. Vì $\overline{f} \in \mathcal{A}$, ta có thể giả sử $f$ là hàm thực, với $\lvert f \rvert \le c$. Các đa thức của $f$ thuộc $\mathcal{A}$. Theo định lý Weierstrass (@thm:sw-weierstrass), $\varphi(f) \in V$ với mỗi hàm liên tục $\varphi$ trên $[-c, c]$. Với mỗi số thực $s$, hàm $1_{\{f > s\}}$ là một giới hạn của các hàm $\varphi_i(f)$ như vậy với $0 \le \varphi_i \le 1$. Vậy nó thuộc $V$, và $\{ f > s \} \in \mathcal{Z}$.

*Kết luận.* Toán tử $U$ và nghịch đảo của nó là các phép đẳng cự ánh xạ $\mathcal{A}$ tới $\mathcal{A}$, nên chúng ánh xạ $V$ tới $V$. Do đó $T^{-1}A$ và $TA$ thuộc $\mathcal{Z}$ với $A \in \mathcal{Z}$, và $\mathcal{Z}$ bất biến. Các hàm đơn giản của $\mathcal{Z}$ thuộc $V$, nên $L^2(X, \mathcal{Z}, \mu) \subseteq V$. Tập $\mathcal{A}$ nằm trong $L^2(X, \mathcal{Z}, \mu)$ và trù mật trong $V$. Vậy $\mathcal{Z}$ là một mở rộng compact của $\mathcal{Y}$. Hàm $F$ đo được theo $\mathcal{Z}$ nhưng không đo được theo $\mathcal{Y}$, nên $\mathcal{Z} \ne \mathcal{Y}$.
:::

Với $\mathcal{Y}$ tầm thường, định lý nói rằng một hệ không trộn yếu có một nhân tử Kronecker không tầm thường (@thm:kpm-kronecker).

## Định lý Furstenberg

::: theorem thm:fmr-multiple-recurrence (Định lý hồi quy bội Furstenberg)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ, tức là một không gian xác suất với một ánh xạ đo được bảo toàn độ đo. Cho $A \in \mathcal{B}$ với $\mu(A) > 0$ và $k \ge 1$. Khi đó
$$ \liminf_{N \to \infty} \frac1N \sum_{n=0}^{N-1} \mu\big( A \cap T^{-n}A \cap T^{-2n}A \cap \dots \cap T^{-(k-1)n}A \big) > 0 . $$ {#eq:fmr-furstenberg}
Nói riêng, có một $n \ge 1$ mà với nó độ đo này là dương.
:::

::: proof
Theo @prop:fmr-ergodic-reduction, ta có thể giả sử hệ là chuẩn, khả nghịch và ergodic. Gọi $\mathfrak{S}$ là tập mọi σ-đại số SZ (@def:fmr-sz), sắp thứ tự theo quan hệ bao hàm. Tập $\mathfrak{S}$ chứa σ-đại số gồm các tập có độ đo $0$ hoặc $1$. Theo @lem:fmr-chain, mỗi xích khác rỗng trong $\mathfrak{S}$ có một cận trên trong $\mathfrak{S}$. Theo bổ đề Zorn (@thm:fld-zorn), $\mathfrak{S}$ có một phần tử tối đại $\mathcal{Y}$.

Giả sử $X$ không phải là một mở rộng trộn yếu của $\mathcal{Y}$. Theo @thm:fmr-dichotomy có một mở rộng compact $\mathcal{Z}$ của $\mathcal{Y}$ thực sự lớn hơn $\mathcal{Y}$. Theo @thm:fmr-compact-extension nó là SZ. Nhưng $\mathcal{Y}$ tối đại, và đây là một mâu thuẫn. Vậy $X$ là một mở rộng trộn yếu của $\mathcal{Y}$. Theo @thm:fmr-weak-mixing-extension, $\mathcal{B}$ là SZ, và đây là điều phải chứng minh.
:::

Mỗi bước trong @fig:fmr-proof đều có chứng minh trong tập này hoặc trong một tập trước nó.

::: figure fig:fmr-proof {fig=n16-fmr-proof width=0.95}
Chứng minh của @thm:fmr-multiple-recurrence và @thm:fmr-szemeredi. Các ô có đánh số là các bước của kế hoạch trong @sec:fmr-extremes. Các dòng màu xám nêu tên các chương của tập này được dùng đến.
:::

## Định lý Szemerédi

::: theorem thm:fmr-szemeredi (Định lý Szemerédi)
Cho $E \subseteq \mathbb{Z}$ với $d^*(E) > 0$, và cho $k \ge 1$. Khi đó có một $n \ge 1$ sao cho tập mọi $a$ với $a, a + n, \dots, a + (k-1)n \in E$ có mật độ Banach trên dương. Nói riêng, $E$ chứa các cấp số cộng với mọi độ dài.
:::

::: proof
Lấy hệ và tập $A$ của @thm:fmr-correspondence. Khi đó $\mu(A) = d^*(E) > 0$. Theo @thm:fmr-multiple-recurrence có một $n \ge 1$ với $\mu(A \cap T^{-n}A \cap \dots \cap T^{-(k-1)n}A) > 0$. Tập trong khẳng định là $E \cap (E - n) \cap \dots \cap (E - (k-1)n)$. Theo @eq:fmr-correspondence, mật độ Banach trên của nó ít nhất bằng độ đo này.
:::

Đây là **định lý Szemerédi**. Nói riêng, giả thiết đúng nếu $\overline{d}(E) > 0$. Vậy giả thuyết của Erdős và Turán là đúng.

::: corollary cor:fmr-finite (Dạng hữu hạn)
Cho $k \ge 1$ và $\delta > 0$. Khi đó có một $N_0$ sao cho với mọi $N \ge N_0$, mỗi tập con của $\{1, \dots, N\}$ có ít nhất $\delta N$ phần tử đều chứa một cấp số cộng $k$ số hạng. Nói cách khác,
$$ \frac{r_k(N)}{N} \to 0 \qquad (N \to \infty) . $$ {#eq:fmr-finite}
:::

::: proof
Với $k \le 2$ chỉ cần $\delta N \ge 2$. Cho $k \ge 3$, và giả sử khẳng định sai với một $\delta$ nào đó. Khi đó có các số $N_1 < N_2 < \cdots$ và các tập $A_i \subseteq \{1, \dots, N_i\}$ không chứa cấp số cộng $k$ số hạng nào và có $\lvert A_i \rvert \ge \delta N_i$. Ta đặt các tập này nối tiếp nhau với các khoảng trống dài. Đặt $M_1 = 0$ và $M_{i+1} = 2(M_i + N_i) + N_{i+1}$. Gọi $E$ là hợp của các khối $E_i = M_i + A_i \subseteq (M_i, M_i + N_i]$. Khi đó $d^*(E) \ge \delta$. Theo @thm:fmr-szemeredi, $E$ chứa một cấp số cộng $k$ số hạng.

Cho $a < b < c$ là ba số hạng kề nhau của nó, và cho $c$ thuộc khối $E_{i+1}$. Giả sử $b$ thuộc một khối trước đó. Khi đó $c = 2b - a < 2b \le 2(M_i + N_i) < M_{i+1}$, mâu thuẫn. Vậy $b \in E_{i+1}$ và $c - b < N_{i+1}$. Giả sử $a$ thuộc một khối trước đó. Khi đó $b - a > M_{i+1} - (M_i + N_i) \ge N_{i+1}$. Điều này trái với $b - a = c - b$. Vậy $a$, $b$ và $c$ thuộc cùng một khối. Nếu $c \in E_1$, thì $a$ và $b$ cũng thuộc $E_1$, vì khối thứ nhất là khối thấp nhất.

Do đó mọi số hạng thuộc cùng một khối $E_i$, và $A_i$ chứa một cấp số cộng $k$ số hạng. Đây là một mâu thuẫn.
:::

Vậy các tỉ lệ $r_3(N)/N$ của @fig:fmr-opening dần tới $0$, và điều tương tự đúng với mỗi $k$. Nhanh đến mức nào? Chứng minh không cho câu trả lời. Nó lấy một giới hạn trong @thm:fmr-correspondence, và nó dùng bổ đề Zorn.

::: check chk:fmr-dichotomy
1. Chứng minh của @thm:fmr-dichotomy dùng giả thiết $T$ ergodic ở đâu?
2. Những bước nào trong chứng minh của @thm:fmr-multiple-recurrence dùng giả thiết không gian là chuẩn?
3. Trong chứng minh của @cor:fmr-finite, lấy $k = 3$ và các khoảng trống có độ dài $1$ giữa các khối. Bằng một ví dụ với các khối có một phần tử, hãy chỉ ra rằng $E$ có thể chứa một cấp số cộng mặc dù không khối nào chứa.
:::
