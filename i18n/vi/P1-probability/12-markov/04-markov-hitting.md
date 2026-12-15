---
title: Xác suất chạm và phân tích bước đầu
source: content/P1-probability/12-markov/04-markov-hitting.md
source_hash: "12362c7a"
translator: agent
reviewed_by: ""
---

Một xích đi đến đâu, và mất bao lâu? Một con bạc muốn biết khả năng phá sản và độ dài của cuộc chơi. Đây là các câu hỏi về thời điểm đầu tiên mà xích đi vào một tập trạng thái. Mục này trả lời chúng bằng một ý tưởng: nhìn vào bước đầu tiên, rồi dùng sự kiện rằng xích bắt đầu lại.

::: definition def:hitting-probability (Thời điểm chạm và xác suất chạm)
Cho $A$ là một tập trạng thái. Thời điểm chạm của $A$ là
$$ H_A = \min\{n \ge 0 : X_n \in A\} , $$
với $H_A = \infty$ nếu xích không bao giờ đi vào $A$. Với mỗi trạng thái $i$, **xác suất chạm** $A$ từ $i$ là $h_i = \mathbb{P}_i(H_A < \infty)$, và thời gian chạm trung bình là $k_i = \mathbb{E}_i[H_A]$, một số trong $[0, \infty]$.
:::

Nếu $i \in A$ thì $H_A = 0$, nên $h_i = 1$ và $k_i = 0$. Trung bình $k_i$ bằng $\infty$ khi $h_i < 1$, vì $H_A = \infty$ với xác suất dương. Nó cũng có thể bằng $\infty$ khi $h_i = 1$.

## Các phương trình bước đầu

::: theorem thm:first-step-analysis (Phân tích bước đầu)
Cho $A$ là một tập trạng thái.

1. Các xác suất chạm thỏa mãn
$$ h_i = 1 \quad (i \in A) , \qquad h_i = \sum_{j \in S} P(i, j) \, h_j \quad (i \notin A) . $$ {#eq:markov-hit-eq}
Hơn nữa, $(h_i)$ là nghiệm không âm nhỏ nhất của các phương trình này: mỗi họ $(x_i)$ các số $x_i \ge 0$ thỏa mãn @eq:markov-hit-eq có $x_i \ge h_i$ với mọi $i$.
2. Các thời gian chạm trung bình thỏa mãn
$$ k_i = 0 \quad (i \in A) , \qquad k_i = 1 + \sum_{j \notin A} P(i, j) \, k_j \quad (i \notin A) , $$ {#eq:markov-time-eq}
và $(k_i)$ là nghiệm nhỏ nhất với giá trị trong $[0, \infty]$.
:::

::: proof
Phần 1, các phương trình. Cho $i \notin A$. Khi đó $H_A \ge 1$, và $H_A < \infty$ đúng khi xích $X_1, X_2, \dots$ đi vào $A$. Tách theo giá trị của $X_1$ bằng công thức xác suất toàn phần (@thm:total-probability). Biết $X_1 = j$, xích sau thời điểm 1 là xích bắt đầu tại $j$, theo @prop:markov-restart. Vậy
$$ h_i = \sum_j \mathbb{P}_i(X_1 = j) \, \mathbb{P}_i(H_A < \infty \mid X_1 = j) = \sum_j P(i, j) \, h_j . $$
Các số hạng với $P(i, j) = 0$ bằng 0, và các xác suất có điều kiện chỉ cần đến khi $P(i, j) > 0$.

Phần 1, tính nhỏ nhất. Cho $(x_i)$ là một nghiệm không âm. Ta chứng minh $x_i \ge \mathbb{P}_i(H_A \le n)$ với mọi $n \ge 0$ và mọi $i$, bằng quy nạp theo $n$. Với $n = 0$, $\mathbb{P}_i(H_A \le 0)$ bằng 1 khi $i \in A$ và bằng 0 trong trường hợp còn lại, còn $x_i = 1$ trên $A$ và $x_i \ge 0$ tại các trạng thái còn lại. Giả sử khẳng định đúng với $n$. Với $i \in A$ cả hai vế bằng 1. Với $i \notin A$, lập luận bước đầu ở trên cho $\mathbb{P}_i(H_A \le n + 1) = \sum_j P(i, j) \mathbb{P}_j(H_A \le n)$, nên
$$ x_i = \sum_j P(i, j) \, x_j \ge \sum_j P(i, j) \, \mathbb{P}_j(H_A \le n) = \mathbb{P}_i(H_A \le n + 1) . $$
Các biến cố $\{H_A \le n\}$ tăng theo $n$, và hợp của chúng là $\{H_A < \infty\}$. Theo tính liên tục của xác suất (@thm:continuity-of-probability), $\mathbb{P}_i(H_A \le n) \to h_i$, nên $x_i \ge h_i$.

Phần 2. Theo công thức đuôi (@prop:tail-formula), $k_i = \sum_{m \ge 1} \mathbb{P}_i(H_A \ge m)$; điều này cũng đúng khi $H_A$ có thể bằng $\infty$, với cả hai vế bằng $\infty$. Với $i \notin A$, $\mathbb{P}_i(H_A \ge 1) = 1$, và lập luận bước đầu cho $\mathbb{P}_i(H_A \ge m + 1) = \sum_j P(i, j) \mathbb{P}_j(H_A \ge m)$. Với $j \in A$ và $m \ge 1$ thừa số cuối bằng 0, nên chỉ các $j \notin A$ được tính. Cộng theo $m \ge 1$:
$$ k_i = 1 + \sum_{m \ge 1} \sum_{j \notin A} P(i, j) \, \mathbb{P}_j(H_A \ge m) = 1 + \sum_{j \notin A} P(i, j) \, k_j . $$
Thứ tự của các tổng có thể đổi vì mọi số hạng đều không âm. Về tính nhỏ nhất, cho $(x_i)$ với giá trị trong $[0, \infty]$ thỏa mãn @eq:markov-time-eq. Cùng phép quy nạp như trong phần 1 cho thấy $x_i \ge \sum_{m=1}^{n} \mathbb{P}_i(H_A \ge m)$ với mọi $n$: với $i \notin A$,
$$ x_i = 1 + \sum_{j \notin A} P(i, j) \, x_j \ge 1 + \sum_{j \notin A} P(i, j) \sum_{m=1}^{n} \mathbb{P}_j(H_A \ge m) = \sum_{m=1}^{n+1} \mathbb{P}_i(H_A \ge m) . $$
Cho $n \to \infty$.
:::

Phương pháp này là **phân tích bước đầu**. Tính nhỏ nhất có ý nghĩa khi các phương trình có nhiều hơn một nghiệm. Điều này xảy ra khi từ một số trạng thái xích có thể tránh $A$ mãi mãi.

::: example ex:markov-hitting (Chạm một trạng thái hấp thụ)
Trong xích của @ex:markov-classes, cho $A = \{5\}$. Các phương trình @eq:markov-hit-eq là
$$ h_1 = \tfrac12 h_2 + \tfrac12 h_3 , \quad h_2 = \tfrac13 h_1 + \tfrac13 h_2 + \tfrac13 h_5 , \quad h_3 = h_4 , \quad h_4 = \tfrac12 h_3 + \tfrac12 h_4 , \quad h_5 = 1 . $$
Các phương trình cho 3 và 4 đúng với $h_3 = h_4 = c$ với mọi $c$ trong $[0, 1]$. Nghiệm nhỏ nhất có $c = 0$, và điều này đúng: từ $\{3, 4\}$ xích không bao giờ rời lớp đóng của nó. Với $h_3 = 0$, hai phương trình đầu cho $h_1 = \frac12 h_2$ và $\frac23 h_2 = \frac13 h_1 + \frac13$. Vậy $h_2 = \frac23$ và $h_1 = \frac13$, như trong @fig:classes. Xích bắt đầu tại 1 kết thúc trong $\{3, 4\}$ với xác suất $\frac23$.
:::

::: example ex:markov-hh (Chờ hai lần ngửa)
Tung một đồng xu cân đối cho đến khi có hai lần ngửa liên tiếp. Trung bình việc này mất bao nhiêu lần tung? Cho trạng thái là độ dài của chuỗi ngửa hiện tại, chặn ở 2: trạng thái 0 sau một lần sấp hoặc lúc bắt đầu, 1 sau một lần ngửa, và 2 sau hai lần ngửa liên tiếp. Từ 0 và từ 1, một lần ngửa đi lên một trạng thái và một lần sấp đi về 0. Cho $A = \{2\}$. Theo @eq:markov-time-eq,
$$ k_0 = 1 + \tfrac12 k_1 + \tfrac12 k_0 , \qquad k_1 = 1 + \tfrac12 k_0 . $$
Phương trình đầu cho $k_0 = 2 + k_1$, và cùng với phương trình thứ hai, $k_0 = 3 + \frac12 k_0$. Vậy $k_0 = 6$ lần tung. Đây là nghiệm hữu hạn, và nghiệm nhỏ nhất trong $[0, \infty]$ không lớn hơn nó, nên nó bằng $6$. Với mẫu ngửa rồi sấp, cùng phương pháp cho 4 lần tung, trong @exr:markov-patterns.
:::

## Bài toán phá sản của con bạc

Lấy con bạc của Mục 1: cô ấy có $i$ đơn vị, thắng mỗi ván với xác suất $p$ và thua với xác suất $q = 1 - p$, và dừng tại 0 hoặc tại $N$. Cho $r_i$ là xác suất phá sản, tức xác suất chạm $\{0\}$ từ $i$, và cho $k_i$ là độ dài trung bình của cuộc chơi, tức thời gian chạm trung bình của $\{0, N\}$.

::: proposition prop:gamblers-ruin (Bài toán phá sản của con bạc)
Cho $\rho = q / p$. Với $0 \le i \le N$,
$$ r_i = \begin{cases} \dfrac{\rho^i - \rho^N}{1 - \rho^N} , & p \ne \frac12 , \\[2ex] 1 - \dfrac{i}{N} , & p = \frac12 , \end{cases} \qquad k_i = \begin{cases} \dfrac{i}{q - p} - \dfrac{N}{q - p} \cdot \dfrac{1 - \rho^i}{1 - \rho^N} , & p \ne \frac12 , \\[2ex] i (N - i) , & p = \frac12 . \end{cases} $$
:::

::: proof
Theo @thm:first-step-analysis, $r_0 = 1$, $r_N = 0$, và $r_i = p \, r_{i+1} + q \, r_{i-1}$ với $0 < i < N$. Đây là [[linear-recurrence|hệ thức truy hồi tuyến tính]] $p \, r_{i+1} - r_i + q \, r_{i-1} = 0$ cấp 2 (@def:linear-recurrence). Đa thức đặc trưng $p x^2 - x + q = (x - 1)(p x - q)$ của nó có các nghiệm 1 và $\rho$. Với $p \ne \frac12$ các nghiệm phân biệt, và theo @thm:distinct-roots-solution, $r_i = a + b \rho^i$. Các điều kiện $a + b = 1$ và $a + b \rho^N = 0$ cho $b = \frac{1}{1 - \rho^N}$ và $a = -\frac{\rho^N}{1 - \rho^N}$. Với $p = \frac12$ nghiệm 1 là nghiệm kép, và theo @thm:repeated-roots-solution, $r_i = a + b i$, nên $a = 1$ và $b = -\frac1N$. Trong cả hai trường hợp, hai giá trị biên xác định $a$ và $b$, nên hệ thức truy hồi với các giá trị $r_0 = 1$ và $r_N = 0$ chỉ có một nghiệm. Các xác suất chạm là một nghiệm, nên chúng là nghiệm này.

Với $k_i$, @eq:markov-time-eq với $A = \{0, N\}$ cho $k_0 = k_N = 0$ và $k_i = 1 + p \, k_{i+1} + q \, k_{i-1}$ với $0 < i < N$. Hệ thức truy hồi này không thuần nhất (@thm:inhomogeneous-solution). Với $p \ne \frac12$, dãy $\frac{i}{q - p}$ là một nghiệm: $p \frac{i + 1}{q - p} + q \frac{i - 1}{q - p} + 1 = \frac{i - (q - p)}{q - p} + 1 = \frac{i}{q - p}$. Với $p = \frac12$, dãy $-i^2$ là một nghiệm: $-\frac12 (i + 1)^2 - \frac12 (i - 1)^2 + 1 = -i^2$. Cộng nghiệm tổng quát của hệ thức truy hồi thuần nhất từ phần đầu và khớp các giá trị tại 0 và $N$; điều này cho các công thức. Chúng hữu hạn và không âm. Các trung bình thật $k_i$ là nghiệm nhỏ nhất, nên chúng hữu hạn, và khi đó chúng là một nghiệm hữu hạn của hệ thức truy hồi với cùng các giá trị biên. Nghiệm đó là duy nhất, nên các $k_i$ được cho bởi các công thức.
:::

Cuộc chơi kết thúc với xác suất 1, vì $k_i < \infty$. Vậy xác suất để con bạc đạt đến $N$ là $1 - r_i$. Trong một cuộc chơi công bằng từ $i = 5$ với $N = 10$, cô ấy phá sản với xác suất $\frac12$, và cuộc chơi kéo dài trung bình $5 \cdot 5 = 25$ ván. @fig:gamblers-ruin cho thấy một độ lệch nhỏ thay đổi điều này như thế nào. Với $p = 0.45$, gần với một cuộc chơi công bằng, xác suất phá sản từ 5 tăng lên $0.7317$. Mỗi ván làm con bạc mất trung bình $q - p = 0.1$ đơn vị, và qua khoảng 23 ván, các khoản này cộng dồn lại.

::: figure fig:gamblers-ruin {fig=p1-gamblers-ruin width=1}
Bài toán phá sản của con bạc với mục tiêu $N = 10$, với các xác suất thắng $p = \frac12$, $0.45$ và $0.4$. (a) Xác suất phá sản $r_i$ theo điểm xuất phát $i$. Từ $i = 5$ nó bằng $0.5$, $0.7317$ và $0.8836$. (b) Độ dài trung bình $k_i$ của cuộc chơi. Từ $i = 5$ nó bằng 25, 23.2 và 19.2 ván. Các điểm là các công thức của @prop:gamblers-ruin.
:::

Phép kiểm thử `TestRuin` của gói Go chơi trò chơi $10^5$ lần từ $i = 5$ với $N = 10$. Với $p = \frac12$, tỉ lệ phá sản là $0.4991$ và độ dài trung bình là $24.88$. Với $p = 0.45$, tỉ lệ là $0.7310$, so với giá trị đúng $0.7317$, và độ dài trung bình là $23.16$, so với $23.17$.

Bây giờ cho sòng bạc giàu vô hạn: cho $N \to \infty$ với $i$ cố định. Bước ngẫu nhiên trên $\{0, 1, 2, \dots\}$ dừng tại 0 đạt đến 0 trước $N$ trên các biến cố tăng theo $N$, và hợp của chúng là biến cố nó đạt đến 0, vì bước ngẫu nhiên cần ít nhất $N - i$ bước để đạt đến $N$. Theo tính liên tục của xác suất, xác suất phá sản là giới hạn của $r_i$:
$$ \lim_{N \to \infty} r_i = \begin{cases} 1 , & p \le \frac12 , \\ \rho^i = \left(\frac{q}{p}\right)^i , & p > \frac12 . \end{cases} $$
Với $p < \frac12$, $\rho > 1$, và $\frac{\rho^i - \rho^N}{1 - \rho^N} \to 1$. Một con bạc trong một cuộc chơi công bằng với một đối thủ giàu vô hạn phá sản với xác suất 1, mặc dù cuộc chơi công bằng ở mỗi bước. Với $p = 0.6$ và $i = 5$, cô ấy sống sót mãi mãi với xác suất $1 - (2/3)^5 \approx 0.868$.

::: pitfall pit:markov-hit-not-unique
Riêng các phương trình bước đầu không xác định được các xác suất chạm. Trong @ex:markov-hitting, mỗi hằng số $h_3 = h_4 = c$ là nghiệm của các phương trình cho lớp đóng $\{3, 4\}$. Một trường hợp khác là bước ngẫu nhiên trên $\{0, 1, 2, \dots\}$ với $p > \frac12$: hằng số $h_i = 1$ là nghiệm của @eq:markov-hit-eq với $A = \{0\}$, và $h_i = \rho^i$ cũng vậy. Câu trả lời đúng là nghiệm không âm nhỏ nhất, $\rho^i$. Hãy luôn kiểm tra xem bài toán cần nghiệm nào.
:::

::: check chk:markov-hitting
1. Trong bài toán phá sản của con bạc với $p = \frac12$ và $N = 4$, hãy tìm $r_1$ và $k_2$ từ các phương trình bước đầu, không dùng công thức.
2. Tung một đồng xu cân đối cho đến khi có ba lần ngửa liên tiếp. Hãy viết các phương trình bước đầu cho số lần tung trung bình.
3. Trong xích thời tiết, hãy tìm số ngày trung bình từ một ngày nhiều mây đến ngày nắng đầu tiên.
:::
