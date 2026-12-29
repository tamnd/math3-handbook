---
title: "Bước ngẫu nhiên giải các công thức"
source: content/D15-randomized-algorithms/05-random-walks-electrical/06-rwg-sat.md
source_hash: "4b2a8b3f"
translator: agent
reviewed_by: ""
---

Một công thức ở [[cnf-sat|dạng chuẩn hội]] trên các biến $x_1, \dots, x_n$ là một danh sách các mệnh đề tuyển. Mỗi mệnh đề tuyển là một phép “hoặc” của các literal trên các biến khác nhau, và một literal là một biến hoặc phủ định của biến đó. Một công thức $k$-CNF có nhiều nhất $k$ literal trong mỗi mệnh đề tuyển, và $k$-SAT hỏi một công thức như vậy có phép gán thỏa mãn hay không. D12 chứng minh rằng 3-SAT là NP-đầy đủ. Ở đây, một bước ngẫu nhiên trên các phép gán giải 2-SAT trong thời gian đa thức và giải 3-SAT nhanh hơn việc tìm trong tất cả $2^n$ phép gán.

Bước ngẫu nhiên là như nhau cho cả hai bài toán. Nó bắt đầu ở một phép gán $a$, và nó lặp lại một nước đi:

1. Nếu $a$ thỏa mãn công thức, dừng và trả về $a$.
2. Chọn một mệnh đề tuyển sai theo $a$. Quy tắc chọn là tùy ý, và quy tắc có thể nhìn vào quá khứ.
3. Chọn ngẫu nhiên đều một literal của mệnh đề tuyển này, và lật giá trị của biến của nó.

Cố định một phép gán thỏa mãn $a^*$. Mệnh đề tuyển được chọn ở bước 2 là sai theo $a$ và đúng theo $a^*$. Vậy một trong các literal của nó nằm trên một biến mà $a$ và $a^*$ khác nhau, và một lần lật biến này đưa $a$ lại gần $a^*$ thêm một bước.

::: proposition prop:rwg-two-sat (Bước ngẫu nhiên cho 2-SAT) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cho $F$ là một công thức 2-CNF thỏa được trên $n$ biến. Với mọi điểm bắt đầu và mọi quy tắc ở bước 2, số nước đi trung bình của bước ngẫu nhiên cho tới khi nó dừng là nhiều nhất $n^2$.
:::

::: proof
Gọi $a_t$ là phép gán sau $t$ nước đi, gọi $\tau$ là số nước đi cho tới khi bước ngẫu nhiên dừng, và gọi $X_t$ là số biến mà trên đó $a_t$ trùng với $a^*$. Mỗi nước đi thay đổi $X$ một lượng $+1$ hoặc $-1$. Nếu $X_t = n$ thì $a_t = a^*$ thỏa mãn $F$, nên $\tau \le t$. Gọi $\mathcal{F}_t$ là thông tin của $t$ nước đi đầu tiên. Khi đó $\tau$ là một [[stopping-time|thời điểm dừng]].

Trên biến cố $\tau > t$, mệnh đề tuyển được chọn có một hoặc hai literal, và ít nhất một literal nằm trên một biến mà $a_t$ và $a^*$ khác nhau. Một literal được chọn đều là một literal như vậy với xác suất ít nhất $\frac{1}{2}$. Vậy $p_t = \mathbb{P}(X_{t+1} = X_t + 1 \mid \mathcal{F}_t) \ge \frac{1}{2}$ trên $\{\tau > t\}$, và $p_t = 1$ khi $X_t = 0$.

Đặt $h(k) = n^2 - k^2$ và $Z_t = h(X_{t \wedge \tau}) + t \wedge \tau$. Ta chứng tỏ rằng $Z$ là một martingale trên. Trên $\{\tau \le t\}$, ta có $Z_{t+1} = Z_t$. Trên $\{\tau > t\}$, với $X_t = k$ và $\xi = X_{t+1} - k$,
$$ \mathbb{E}[h(X_{t+1}) \mid \mathcal{F}_t] = n^2 - \mathbb{E}[(k + \xi)^2 \mid \mathcal{F}_t] = n^2 - k^2 - 1 - 2k(2p_t - 1) \le h(k) - 1 , $$
vì $\xi^2 = 1$, $\mathbb{E}[\xi \mid \mathcal{F}_t] = 2p_t - 1 \ge 0$ và $k \ge 0$. Cộng thêm $1$ của thời gian, ta được $\mathbb{E}[Z_{t+1} \mid \mathcal{F}_t] \le Z_t$.

Ta dùng phần 2(a) của định lý dừng tùy chọn (@thm:mart-optional-stopping), ở dạng cho martingale trên, với thời điểm dừng $\tau$. Nó cần hai điều kiện. Thứ nhất, các bước của $Z$ bị chặn: $|h(k \pm 1) - h(k)| \le 2n - 1$, nên $|Z_{t+1} - Z_t| \le 2n$. Thứ hai, $\mathbb{E}\tau < \infty$. Quả vậy, từ mọi trạng thái tại một thời điểm $t < \tau$, $n$ nước đi tiếp theo đều đi lên với xác suất ít nhất $2^{-n}$, và khi đó $X$ đạt tới $n$. Vậy $\mathbb{P}(\tau > t + n \mid \mathcal{F}_t) \le 1 - 2^{-n}$, và $\mathbb{P}(\tau > jn) \le (1 - 2^{-n})^j$ bằng quy nạp theo $j$. Do đó $\mathbb{E}\tau = \sum_{t \ge 0}\mathbb{P}(\tau > t) \le n\sum_{j \ge 0}(1 - 2^{-n})^j = n2^n$. Định lý dừng tùy chọn cho $\mathbb{E}Z_\tau \le Z_0$, tức là $\mathbb{E}[h(X_\tau)] + \mathbb{E}\tau \le h(X_0)$. Vì $h \ge 0$ trên $\{0, \dots, n\}$, ta được $\mathbb{E}\tau \le n^2 - X_0^2 \le n^2$.
:::

Chứng minh so sánh bước ngẫu nhiên này với bước ngẫu nhiên trên $\{0, \dots, n\}$ trong @fig:rwg-sat, mà thời gian chạm tới $n$ của nó là $n^2 - k^2$ theo @ex:rwg-path.

::: figure fig:rwg-sat {fig=d15-rwg-sat width=0.85}
Số $X$ các biến mà trên đó bước ngẫu nhiên trùng với một nghiệm cố định, với $n = 5$. Từ $1, \dots, 4$, nó đi lên với xác suất ít nhất $\frac{1}{2}$. Dưới mỗi trạng thái $k$ là cận $n^2 - k^2$ của thời gian trung bình.
:::

::: example ex:rwg-two-sat-run (Một lần chạy)
Chúng tôi cài sẵn một phép gán ngẫu nhiên của $n = 30$ biến và rút $120$ mệnh đề tuyển có hai literal mà nó thỏa mãn, bằng bộ sinh `rand.NewPCG(2026, 11)` của Go. Trong $2000$ lần chạy từ phép gán có mọi biến sai, số nước đi trung bình là $106.79$ và số lớn nhất là $597$, cả hai đều dưới $n^2 = 900$.
:::

Vậy bước ngẫu nhiên cho một thuật toán có sai số một phía cho 2-SAT: chạy nó $2n^2$ nước đi, và nói “không thỏa được” nếu nó không tìm được nghiệm. Theo bất đẳng thức Markov, một công thức thỏa được bị bác bỏ nhầm với xác suất nhiều nhất $\frac{1}{2}$. @exr:rwg-two-sat-stop lặp lại lần chạy để làm cho sai số nhỏ. Papadimitriou đã nghiên cứu bước ngẫu nhiên này [@papadimitriou1991].

Với 3-SAT, bước ngẫu nhiên này chậm. Một literal được chọn đều của một mệnh đề tuyển sai có ba literal sửa được một biến sai với xác suất ít nhất $\frac{1}{3}$, và có thể không hơn, nên khoảng cách tới $a^*$ có thể trôi lên. Schöning tìm ra cách chữa [@schoning1999]: bắt đầu nhiều lần, từ các phép gán ngẫu nhiên, và mỗi lần chỉ đi trong một thời gian ngắn. Đây là **thuật toán Schöning** cho một công thức $k$-CNF $F$ trên $n$ biến. Một lượt gồm:

1. Rút ngẫu nhiên đều một phép gán $a$ của $n$ biến.
2. Thực hiện nhiều nhất $3n$ nước đi của bước ngẫu nhiên từ $a$. Nếu nó dừng, trả về phép gán của nó.

Thuật toán chạy $N$ lượt độc lập. Nó báo “không thỏa được” nếu không lượt nào tìm được nghiệm.

::: theorem thm:rwg-schoening (Thuật toán Schöning) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cho $k \ge 3$ và $n \ge k$, và cho $F$ là một công thức $k$-CNF thỏa được trên $n$ biến. Khi đó một lượt tìm được một phép gán thỏa mãn với xác suất ít nhất
$$ q = \frac{1}{(k - 1)^{k-3}(3n + 1)}\Bigl(\frac{k}{2(k - 1)}\Bigr)^n . $$ {#eq:rwg-schoening}
Vậy với $N = \lceil \ln(1/\delta)/q \rceil$ lượt, thuật toán sai với xác suất nhiều nhất $\delta$. Với $k$ cố định, nó mất thời gian $O(n^2|F|\,(2(k - 1)/k)^n\ln(1/\delta))$, trong đó $|F|$ là số mệnh đề tuyển.
:::

::: proof
Cố định một nghiệm $a^*$. Gọi $D_t$ là số biến mà phép gán sau $t$ nước đi khác với $a^*$. Phép gán đầu tiên là đều, nên $D_0$ có phân phối $\operatorname{Bin}(n, \frac{1}{2})$.

Ta ghép cặp bước ngẫu nhiên này với một bước ngẫu nhiên đơn giản hơn. Cho $U_1, U_2, \dots$ độc lập và phân phối đều trên $(0, 1)$, và độc lập với phép gán đầu tiên. Ở nước đi $t$, hãy liệt kê $s \le k$ literal của mệnh đề tuyển được chọn, trong đó các literal trên các biến mà $a$ và $a^*$ khác nhau đứng trước. Hãy lật literal thứ $j$ nếu $(j - 1)/s < U_t \le j/s$. Cách chọn này là đều, nên bước ngẫu nhiên có đúng phân phối của nó. Nếu $U_t \le 1/k$ thì $j = 1$, và nước đi làm $D$ giảm $1$. Đặt $Y_0 = D_0$, và đặt $Y_t = Y_{t-1} - 1$ nếu $U_t \le 1/k$ và $Y_t = Y_{t-1} + 1$ nếu không. Bằng quy nạp, $D_t \le Y_t$ chừng nào bước ngẫu nhiên còn chạy. Vậy nếu $Y$ đạt tới $0$ trong vòng $3n$ nước đi thì lượt đó thành công: hoặc nó đã dừng trước đó, hoặc $D$ đạt tới $0$ và $a = a^*$. Bước ngẫu nhiên $Y$ đi xuống với xác suất $\frac{1}{k}$ và đi lên với xác suất $\frac{k-1}{k}$, và nó độc lập với $Y_0$.

Gọi $P_j(s)$ là xác suất để $Y$ từ $j$ đạt tới $0$ trong vòng $s$ nước đi. Một bước ngẫu nhiên từ $j' > j$ phải đi qua $j$ trước, nên $P_j(s) \ge P_{j'}(s)$. Bây giờ cho $j' \ge 1$ là một bội của $k - 2$, đặt $i = j'/(k - 2)$ và $s' = ik$. Nếu trong $s'$ nước đi đầu tiên của $Y$ từ $j'$ có đúng $i$ nước đi lên và $i(k - 1) = j' + i$ nước đi xuống thì $Y_{s'} = 0$. Vậy $P_{j'}(s') \ge \binom{ik}{i}(\frac{k - 1}{k})^i(\frac{1}{k})^{i(k-1)}$. Phân phối $\operatorname{Bin}(ik, \frac{1}{k})$ lớn nhất tại trung bình $i$ của nó, và nó có $ik + 1$ giá trị. Vậy $\binom{ik}{i}k^{-i}(\frac{k-1}{k})^{i(k-1)} \ge \frac{1}{ik + 1}$. Hãy chia hai biểu thức:
$$ P_{j'}(s') \ge \frac{1}{s' + 1}\cdot(k - 1)^{i}\,(k - 1)^{-i(k-1)} = \frac{(k - 1)^{-j'}}{s' + 1} . $$
Với $1 \le j \le n$, lấy bội nhỏ nhất $j'$ của $k - 2$ với $j' \ge j$, nên $j' \le j + k - 3$. Khi đó $s' = j'k/(k - 2) \le 3n$. Với $k = 3$, đây là $s' = 3j$. Với $k \ge 4$, $(n + k - 3)k \le 3n(k - 2)$ đúng vì nó tương đương với $k(k - 3) \le 2n(k - 3)$. Vậy $P_j(3n) \ge P_{j'}(s') \ge (k - 1)^{-(k-3)-j}/(3n + 1)$, và điều này cũng đúng với $j = 0$, khi $P_0 = 1$. Lấy trung bình theo $D_0$, bằng định lý nhị thức:
$$ \sum_{j=0}^n \binom{n}{j}2^{-n}(k - 1)^{-j} = 2^{-n}\Bigl(1 + \frac{1}{k - 1}\Bigr)^n = \Bigl(\frac{k}{2(k - 1)}\Bigr)^n . $$
Điều này chứng minh @eq:rwg-schoening.

Các lượt là độc lập, nên cả $N$ lượt đều thất bại với xác suất nhiều nhất $(1 - q)^N \le e^{-qN} \le \delta$, vì $1 - q \le e^{-q}$ và $qN \ge \ln(1/\delta)$. Một lượt có $3n$ nước đi, và mỗi nước đi tìm một mệnh đề tuyển sai trong thời gian $O(|F|)$ với $k$ cố định. Ngoài ra $1/q = (k - 1)^{k-3}(3n + 1)(2(k - 1)/k)^n$, và thừa số $(k - 1)^{k-3}$ là một hằng số.
:::

Các cơ số $2(k - 1)/k$ là $\frac{4}{3}$, $\frac{3}{2}$ và $\frac{8}{5}$ với $k = 3$, $4$ và $5$, như trong [@schoning1999], với thừa số đa thức tốt hơn.

::: check chk:rwg-sat

1. Hãy tính $1/q$ từ @eq:rwg-schoening với $k = 3$ và $n = 10$.
:::
