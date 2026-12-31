---
title: "Định lý ergodic"
source: content/C13-monte-carlo-methods/06-general-state-chains/07-gssc-ergodic.md
source_hash: "a0eb9fe5"
translator: agent
reviewed_by: ""
---

Bảng của @sec:gssc-opening cho thấy các trung bình dọc theo một quỹ đạo của xích AR(1) tiến gần tới $\pi(f)$. Bây giờ ta chứng minh rằng điều này xảy ra với mọi $f$ khả tích và từ mọi điểm xuất phát, dưới các giả thiết (H1), (H2) và (H3) của @sec:gssc-harris. Sau đó ta đưa ra một phép thử cho (H2) và (H3) bằng một hàm giảm theo trung bình ở ngoài $C$, và ta áp dụng nó cho xích AR(1).

::: theorem thm:gssc-ergodic-theorem (Định lý ergodic cho xích Harris) {lean="none: the split chain and the cycles are not in Mathlib"}
Giả sử có (H1), (H2) và (H3), và cho $\pi$ là xác suất bất biến của @thm:gssc-invariant-from-cycles. Khi đó với mọi $f \in L^1(\pi)$ và mọi phân phối $\mu$ trên $E$,
$$ \frac{1}{n} \sum_{k=0}^{n-1} f(X_k) \to \pi(f) \qquad \mathbb{P}_\mu\text{-hầu chắc chắn.} $$ {#eq:gssc-ergodic}
:::

Đây là **định lý ergodic cho xích Harris**. Với một xích đếm được và $C = \{x\}$, nó là @thm:cmc-ergodic. Giới hạn đúng từ mọi điểm xuất phát, kể cả từ một điểm $x$ có $\pi(\{x\}) = 0$. Định lý ergodic của Birkhoff cho các quá trình dừng, chủ đề của cuốn N16 về lý thuyết ergodic, chỉ cho giới hạn với $\pi$-hầu mọi điểm xuất phát. Ở đây các chu kỳ sau chu kỳ đầu tiên không phụ thuộc vào điểm xuất phát, và điều này cho ta nhiều hơn.

::: proof
*Kế hoạch.* (i) Làm việc trên xích tách, nơi các lần tái sinh đến vô số lần. (ii) Cắt tổng tại các thời điểm tái sinh thành các chu kỳ trọn vẹn và hai đoạn lẻ. (iii) Các tổng trên chu kỳ là i.i.d. với trung bình $m \pi(f)$ theo công thức chu kỳ, và số chu kỳ cho đến $n$ tăng như $n/m$ theo tốc độ của một quá trình đổi mới. (iv) Với $f \ge 0$, hai đoạn lẻ bị kẹp giữa hai tổng trên các chu kỳ trọn vẹn.

*Bước 1: đưa về trường hợp đơn giản.* Viết $f = f^+ - f^-$. Cả hai phần đều thuộc $L^1(\pi)$, và @eq:gssc-ergodic cho mỗi phần cho ta @eq:gssc-ergodic cho $f$. Vậy cho $f \ge 0$. Dựng xích tách $\check{\mathbb{P}}_{\check{\mu}}$ của @def:gssc-split-chain. Tập các quỹ đạo $x_0, x_1, \ldots$ trong $E^{\mathbb{N}}$ mà dọc theo chúng các trung bình của $f(x_k)$ dần tới $\pi(f)$ là đo được. Theo Phần 1 của @thm:gssc-nummelin-split, $(X_n)$ có phân phối $\mathbb{P}_\mu$ dưới $\check{\mathbb{P}}_{\check{\mu}}$. Vậy chỉ cần chứng minh @eq:gssc-ergodic dưới $\check{\mathbb{P}}_{\check{\mu}}$.

*Bước 2: các tổng trên chu kỳ.* Theo Bước 3 của chứng minh @thm:gssc-invariant-from-cycles, xích tách thăm $\alpha$ vô số lần, và @prop:gssc-cycles-iid áp dụng được. Cho
$$ Z_k = \sum_{n = T_k}^{T_{k+1} - 1} f(X_n) , \qquad k \ge 0 , $$
là tổng của $f$ trên chu kỳ $\mathsf{C}_k$. Mỗi $Z_k$ là một tổng hữu hạn, nên $Z_0 < \infty$ hầu chắc chắn. Các cặp $(L_k, Z_k)$ với $k \ge 1$ là i.i.d., với phân phối của $(T_1, Z_0)$ dưới $\check{\mathbb{P}}_{\check{\nu}}$. Cho $\lambda = m \pi$ là độ đo ở Bước 4 của chứng minh đó. Với một hàm chỉ tiêu $f = \mathbf{1}_A$, định nghĩa của $\lambda$ cho $\check{\mathbb{E}}_{\check{\nu}}[Z_0] = \lambda(A)$. Nhờ tính tuyến tính, điều này mở rộng cho các hàm đơn giản, và nhờ hội tụ đơn điệu, cho mọi $f \ge 0$ đo được. Vậy
$$ \check{\mathbb{E}}[Z_1] = \check{\mathbb{E}}_{\check{\nu}}[Z_0] = m \pi(f) < \infty , \qquad \check{\mathbb{E}}[L_1] = m < \infty . $$

*Bước 3: số chu kỳ.* Cho $N(n) = \max\{k \ge 0 : T_k \le n\}$, tức là số thời điểm tái sinh trong $\{1, \ldots, n\}$. Các thời điểm $S_j = L_1 + \cdots + L_j$ tạo thành một quá trình đổi mới với các khoảng cách $L_j \ge 1$ và trung bình $m$ (@def:renw-process), và $T_{j+1} = T_1 + S_j$. Cho $N'_t$ là quá trình đếm @eq:renw-count của nó. Với $n \ge T_1$, ta có $N(n) = 1 + N'_{n - T_1}$. Vì $T_1$ hữu hạn, @eq:renw-rate cho
$$ \frac{N(n)}{n} \to \frac{1}{m} \quad \text{hầu chắc chắn.} $$
Nói riêng, $N(n) \to \infty$.

*Bước 4: phép kẹp.* Theo định nghĩa của $N(n)$, ta có $T_{N(n)} \le n < T_{N(n)+1}$. Tổng $\sum_{k<n} f(X_k)$ chứa mọi số hạng với $k < T_{N(n)}$, và không chứa số hạng nào với $k \ge T_{N(n)+1}$. Vì $f \ge 0$,
$$ \sum_{j=0}^{N(n) - 1} Z_j \le \sum_{k=0}^{n-1} f(X_k) \le \sum_{j=0}^{N(n)} Z_j . $$ {#eq:gssc-squeeze}
Theo luật mạnh (@prop:slaw-iid-truncation), $\frac{1}{N} \sum_{j=1}^{N} Z_j \to m \pi(f)$ hầu chắc chắn khi $N \to \infty$. Vì $N(n) \to \infty$ qua mọi số nguyên đủ lớn, Bước 3 cho
$$ \frac{1}{n} \sum_{j=1}^{N(n)} Z_j = \frac{N(n)}{n} \cdot \frac{1}{N(n)} \sum_{j=1}^{N(n)} Z_j \to \frac{1}{m} \cdot m \pi(f) = \pi(f) , $$
và cùng giới hạn đó đúng với $N(n) - 1$ thay cho $N(n)$, vì $(N(n) - 1)/n \to 1/m$ nữa. Đoạn trễ cho $Z_0 / n \to 0$. Vậy cả hai cận trong @eq:gssc-squeeze, chia cho $n$, đều dần tới $\pi(f)$, và đại lượng ở giữa cũng vậy.
:::

Bước 4 là nửa hầu chắc chắn của đổi mới có thưởng: phần thưởng $Z_j$ của một chu kỳ đi kèm với độ dài $L_j$ của nó, và phần thưởng trên một đơn vị thời gian dần tới $\mathbb{E} Z_1 / \mathbb{E} L_1$. Với $f = \mathbf{1}_A$, định lý nói rằng tỉ lệ thời gian trước $n$ ở trong $A$ dần tới $\pi(A)$, từ mọi điểm xuất phát. Với xích AR(1) và $A = [-1, 1]$, dòng cuối của bảng trong @sec:gssc-opening cho $0.6809$ sau $10^6$ bước, so với $\pi(A) = 0.682689$.

Cận (H3) chỉ được dùng qua $m < \infty$. Không có nó, các chu kỳ vẫn có thể là i.i.d. trong khi độ dài trung bình của chúng là vô hạn. Khi đó $N(n)/n \to 0$, và các trung bình không nhất thiết dần tới giá trị của một xác suất bất biến nào (@exr:gssc-null-recurrent). Định lý cũng không cần tính không tuần hoàn: một xích luân phiên giữa hai tập vẫn có các trung bình hội tụ. @sec:gssc-next quay lại điểm này.

## Một phép thử bằng hàm độ trôi

Các điều kiện (H2) và (H3) nói về các thời điểm quay lại, vốn khó tính. Bổ đề sau thay chúng bằng một bước của hạch. Đó là lập luận của tiêu chuẩn Foster trong P4, viết cho một không gian tổng quát.

::: lemma lem:gssc-return-time (Một cận cho thời điểm quay lại) {lean="none: Mathlib has no hitting times of chains on a general space"}
Cho $C \in \mathcal{E}$, cho $V : E \to [0, \infty)$ đo được, và cho $b > 0$. Giả sử
$$ PV(x) \le V(x) - b \quad \text{với } x \notin C , \qquad K = \sup_{x \in C} PV(x) < \infty . $$ {#eq:gssc-drift}
Khi đó $\mathbb{E}_x \tau_C \le V(x)/b$ với $x \notin C$, và $\mathbb{E}_x \tau_C^+ \le 1 + K/b$ với $x \in C$. Nói riêng, (H2) và (H3) đúng, với $M \le 1 + K/b$.
:::

::: proof
Cố định $x \notin C$ và viết $\tau = \tau_C$. Với $n \ge 0$, cho
$$ a_n = \mathbb{E}_x\bigl[ V(X_{n \wedge \tau}) + b \, (n \wedge \tau) \bigr] \in [0, \infty] . $$
Tách $a_{n+1}$ theo biến cố $\{\tau \le n\}$ và phần bù của nó. Trên $\{\tau \le n\}$, biến bên trong không thay đổi từ $n$ đến $n + 1$. Trên $\{\tau > n\}$, ta có $X_n \notin C$, và $\{\tau > n\} \in \mathcal{F}_n$. Tính Markov cho hàm $V \ge 0$ và @eq:gssc-drift cho
$$ \mathbb{E}_x[V(X_{n+1}) ; \tau > n] = \mathbb{E}_x[PV(X_n) ; \tau > n] \le \mathbb{E}_x[V(X_n) - b ; \tau > n] . $$
Vậy $\mathbb{E}_x[V(X_{n+1}) + b(n + 1) ; \tau > n] \le \mathbb{E}_x[V(X_n) + bn ; \tau > n]$, và $a_{n+1} \le a_n$. Vì $a_0 = V(x) < \infty$, mọi $a_n$ đều không lớn hơn $V(x)$. Vì $V \ge 0$, ta được $b \, \mathbb{E}_x[n \wedge \tau] \le a_n \le V(x)$. Cho $n \to \infty$: hội tụ đơn điệu cho $\mathbb{E}_x \tau \le V(x)/b$.

Với $z \in C$, ta có $\tau_C = 0$ dưới $\mathbb{P}_z$, nên $\mathbb{E}_z \tau_C \le V(z)/b$ đúng với mọi $z \in E$. Với $x \in C$, @eq:gssc-return-one-step cho
$$ \mathbb{E}_x \tau_C^+ = 1 + \int P(x, dz) \, \mathbb{E}_z \tau_C \le 1 + \frac{PV(x)}{b} \le 1 + \frac{K}{b} . $$
Cuối cùng, $\mathbb{E}_x \tau_C < \infty$ cho $\mathbb{P}_x(\tau_C < \infty) = 1$ với $x \notin C$, và điều này là hiển nhiên với $x \in C$. Vậy (H2) và (H3) đúng.
:::

Hàm $V$ là một *hàm độ trôi*: ở ngoài $C$, nó giảm ít nhất $b$ theo trung bình ở mỗi bước, và nó không thể xuống dưới $0$. Vậy xích không thể ở ngoài $C$ lâu.

## Thời điểm quay lại của xích AR(1)

Lấy xích AR(1) @eq:gssc-ar1 với $\rho \in (0, 1)$ và $s = \sqrt{1 - \rho^2}$, tập $C = [-1, 1]$, và $V(x) = |x|$. Cho $Z$ là một biến chuẩn tắc. Khi đó $PV(x) = \mathbb{E}|\rho x + s Z|$.

::: proposition prop:gssc-ar1-drift (Một hàm độ trôi cho xích AR(1)) {lean="none: a computation with the normal law, done in the text"}
Cho $b = 1 - \mathbb{E}|\rho + sZ|$. Khi đó $b > 0$, $PV(x) \le |x| - b$ với $|x| > 1$, và $\sup_{x \in C} PV(x) = 1 - b$. Vậy xích AR(1) thỏa mãn (H1), (H2) và (H3) với $C = [-1, 1]$, và $\mathbb{E}_x \tau_C^+ \le 1 + (1 - b)/b = 1/b$ với $x \in C$.
:::

::: proof
Hàm $PV$ chẵn, vì $-Z$ có phân phối của $Z$. Nó lồi, vì là trung bình của các hàm lồi $x \mapsto |\rho x + s z|$. Với $0 \le x < x'$, bất đẳng thức tam giác cho $|\rho x' + sZ| - |\rho x + sZ| \le \rho (x' - x)$, nên $PV(x') - PV(x) \le \rho (x' - x)$ và
$$ PV(x') - x' \le PV(x) - x - (1 - \rho)(x' - x) . $$
Vậy $PV(x) - x$ giảm trên $[0, \infty)$. Với $x > 1$, nó không lớn hơn $PV(1) - 1 = -b$, và nhờ tính chẵn, điều đó cũng đúng với $x < -1$.

Biến $Y = \rho + sZ$ có $\mathbb{E} Y^2 = \rho^2 + s^2 = 1$. Bất đẳng thức Cauchy-Schwarz cho $\mathbb{E}|Y| \le (\mathbb{E} Y^2)^{1/2} = 1$, với dấu bằng chỉ khi $|Y|$ là hằng số hầu chắc chắn. Một biến chuẩn có phương sai dương không có giá trị tuyệt đối là hằng số, nên $\mathbb{E}|Y| < 1$ và $b > 0$. Một hàm lồi chẵn trên $[-1, 1]$ đạt giá trị lớn nhất tại $\pm 1$, nên $\sup_C PV = PV(1) = 1 - b$. Bây giờ @lem:gssc-return-time cho (H2) và (H3), và @prop:gssc-ar1-small cho (H1).
:::

Với $\rho = 0.9$, chương trình tính $PV(1) = \mathbb{E}|0.9 + sZ| = 0.90621$ từ công thức $\mathbb{E}|a + sZ| = \frac{2s}{\sqrt{2\pi}} \, e^{-a^2/(2s^2)} + a (1 - 2\Phi(-a/s))$, nên $b = 0.09379$. @lem:gssc-return-time cho $\mathbb{E}_3 \tau_C \le 3/b = 31.99$. Một mô phỏng $10^5$ lần chạy từ $x = 3$ với hạt giống $(2026, 68)$ cho trung bình $10.415$ với sai số chuẩn $0.019$. Cận đúng, nhưng lỏng: với $|x| \ge 2$, độ trôi vào khoảng $-(1 - \rho)|x| = -0.1|x|$, mạnh hơn nhiều so với $-b$. Trên $C$, cận là $\mathbb{E}_x \tau_C^+ \le 1/b = 10.66$, và cùng các lần chạy đó cho $1.067 \pm 0.002$ từ $x = 0$ và $2.623 \pm 0.011$ từ $x = 1$. Với $M \le 10.66$, @thm:gssc-invariant-from-cycles cho $m \le 2M/\varepsilon \le 547.5$, trong khi độ dài chu kỳ trung bình thật là $37.61$. Vậy xích AR(1) thỏa mãn @thm:gssc-ergodic-theorem với mọi $f \in L^1(\mathcal{N}(0, 1))$ và mọi điểm xuất phát, và điều này giải thích bảng của @sec:gssc-opening.

Hàm bậc hai $V(x) = 1 + x^2$ có vẻ tự nhiên hơn, vì $PV(x) = 1 + \rho^2 x^2 + s^2$ là chính xác. Nhưng
$$ PV(x) - V(x) = -(1 - \rho^2)(x^2 - 1) , $$
và đại lượng này dần tới $0$ khi $|x| \downarrow 1$. Vậy không có $b > 0$ cố định nào dùng được ở ngoài $[-1, 1]$. Ở ngoài tập lớn hơn $[-2, 2]$, khoảng chênh lệch ít nhất là $3(1 - \rho^2)$ (@exr:gssc-quadratic-drift). Việc chọn $V$ và việc chọn $C$ đi cùng nhau.

::: check chk:gssc-ergodic

1. Trong chứng minh của @thm:gssc-ergodic-theorem, bước nào dùng điểm xuất phát $\mu$, và vì sao giới hạn không phụ thuộc vào nó?
2. Với $f \ge 0$ có $\pi(f) = \infty$, chứng minh cho ta điều gì?
3. Với xích AR(1) có $\rho = 0.9$, @lem:gssc-return-time cho gì về $\mathbb{E}_5 \tau_C$ với $V(x) = |x|$?
:::
