---
title: Hồi quy và tạm thời
source: content/P1-probability/12-markov/05-markov-recurrence.md
source_hash: "46f8745a"
translator: agent
reviewed_by: ""
---

Một xích bắt đầu tại $i$ có thể chắc chắn quay lại $i$, hoặc có thể có một khả năng dương rời đi mãi mãi. Mục này tách hai trường hợp bằng một phép thử trên các số $P^n(i, i)$. Sau đó nó trả lời một câu hỏi của George Pólya: một bước ngẫu nhiên trên lưới có quay lại điểm xuất phát không?

## Các lần quay lại một trạng thái

Với một trạng thái $i$, thời điểm quay lại là
$$ T_i = \min\{n \ge 1 : X_n = i\} , $$
với $T_i = \infty$ nếu xích không bao giờ quay lại. Lưu ý $n \ge 1$: thời điểm 0 không được tính, khác với thời điểm chạm của Mục 4. Cho $f_i = \mathbb{P}_i(T_i < \infty)$ là xác suất quay lại.

::: definition def:recurrent-state (Trạng thái hồi quy và trạng thái tạm thời)
Một trạng thái $i$ là **hồi quy** nếu $f_i = 1$, tức là xích bắt đầu tại $i$ quay lại $i$ với xác suất 1. Nó là **tạm thời** nếu $f_i < 1$.
:::

Một trạng thái hồi quy được thăm lại lặp đi lặp lại. Một trạng thái tạm thời chỉ được thăm hữu hạn lần.

::: proposition prop:markov-returns-geometric (Số lần quay lại)
Cho $R_i$ là số thời điểm $n \ge 1$ với $X_n = i$. Khi đó $\mathbb{P}_i(R_i \ge k) = f_i^k$ với mọi $k \ge 0$. Vậy nếu $i$ hồi quy thì $R_i = \infty$ với xác suất 1. Nếu $i$ tạm thời thì $R_i$ hữu hạn với xác suất 1, và $\mathbb{P}_i(R_i = k) = f_i^k (1 - f_i)$: số lần quay lại có phân phối hình học với kỳ vọng $\frac{f_i}{1 - f_i}$.
:::

::: proof
Quy nạp theo $k$; trường hợp $k = 0$ là hiển nhiên. Cho $A_m$ là biến cố lần quay lại thứ $k$ về $i$ xảy ra tại thời điểm $m$. Nó chỉ phụ thuộc vào $X_0, \dots, X_m$, và $A_m \subset \{X_m = i\}$. Biết $A_m$ với $\mathbb{P}_i(A_m) > 0$, xích sau $m$ là xích bắt đầu tại $i$, theo @prop:markov-restart. Vậy nó quay lại thêm một lần với xác suất $f_i$, và
$$ \mathbb{P}_i(R_i \ge k + 1) = \sum_m \mathbb{P}_i(A_m) \, f_i = \mathbb{P}_i(R_i \ge k) \, f_i = f_i^{k+1} . $$
Biến cố $\{R_i = \infty\}$ là giao của các biến cố $\{R_i \ge k\}$, giảm theo $k$. Theo tính liên tục của xác suất, $\mathbb{P}_i(R_i = \infty) = \lim f_i^k$, bằng 1 khi $f_i = 1$ và bằng 0 khi $f_i < 1$. Phân phối và kỳ vọng của $R_i$ khi $f_i < 1$ suy ra từ $\mathbb{P}_i(R_i = k) = f_i^k - f_i^{k+1}$ và công thức đuôi (@prop:tail-formula): $\mathbb{E}_i[R_i] = \sum_{k \ge 1} f_i^k = \frac{f_i}{1 - f_i}$.
:::

Xác suất quay lại $f_i$ khó tính trực tiếp. Các số $P^n(i, i)$ dễ tính hơn, và định lý tiếp theo nối hai đại lượng này.

::: theorem thm:recurrence-criterion (Tiêu chuẩn hồi quy)
Một trạng thái $i$ là hồi quy khi và chỉ khi
$$ \sum_{n=0}^{\infty} P^n(i, i) = \infty . $$
Nếu $i$ tạm thời thì tổng bằng $\frac{1}{1 - f_i}$.
:::

::: proof
Viết $u_n = P^n(i, i)$ và $g_m = \mathbb{P}_i(T_i = m)$ với $m \ge 1$, nên $u_0 = 1$ và $\sum_m g_m = f_i$. Với $n \ge 1$, tách biến cố $\{X_n = i\}$ theo thời điểm $m \le n$ của lần quay lại đầu tiên. Biết $T_i = m$, xích bắt đầu lại tại $i$ tại thời điểm $m$, theo @prop:markov-restart, nên nó ở $i$ tại thời điểm $n$ với xác suất $u_{n-m}$. Do đó
$$ u_n = \sum_{m=1}^{n} g_m \, u_{n-m} \qquad (n \ge 1) . $$ {#eq:markov-renewal}
Cho $U_N = \sum_{n=0}^{N} u_n$. Cộng @eq:markov-renewal theo $n = 1, \dots, N$ và gom các số hạng có cùng $m$:
$$ U_N - 1 = \sum_{m=1}^{N} g_m \, U_{N-m} . $$ {#eq:markov-renewal-sum}
Mỗi $U_{N-m}$ không vượt quá $U_N$, nên $U_N - 1 \le f_i U_N$.

Nếu $f_i < 1$, điều này cho $U_N \le \frac{1}{1 - f_i}$ với mọi $N$. Vậy chuỗi hội tụ, và $i$ tạm thời với tổng hữu hạn.

Nếu $f_i = 1$, giả sử chuỗi hội tụ, với tổng $U$. Cố định $M$, và chỉ giữ các số hạng $m \le M$ của @eq:markov-renewal-sum, với $N \ge M$: $U_N - 1 \ge \sum_{m=1}^{M} g_m U_{N-M}$. Cho $N \to \infty$: $U - 1 \ge \left(\sum_{m=1}^{M} g_m\right) U$. Cho $M \to \infty$: $U - 1 \ge f_i U = U$. Điều này sai, nên chuỗi phân kỳ.

Với tổng chính xác trong trường hợp tạm thời, cho $N \to \infty$ trong @eq:markov-renewal-sum. Vế phải tiến đến $f_i U$: nó không vượt quá $f_i U$, và không nhỏ hơn $\sum_{m \le M} g_m U_{N - M}$ với mỗi $M$ cố định. Vậy $U - 1 = f_i U$.
:::

Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation), $U_N$ là số lần thăm trung bình đến $i$ tại các thời điểm $0, 1, \dots, N$. Vậy tiêu chuẩn nói: $i$ hồi quy khi số lần thăm trung bình là vô hạn.

Tính hồi quy được chia sẻ trong một lớp, giống như chu kỳ.

::: proposition prop:markov-recurrence-class (Hồi quy là một tính chất của lớp)
Nếu $i \leftrightarrow j$ và $i$ hồi quy thì $j$ hồi quy. Một lớp không đóng là tạm thời. Một lớp đóng hữu hạn là hồi quy. Đặc biệt, mọi trạng thái của một xích hữu hạn tối giản đều hồi quy.
:::

::: proof
Lấy $a, b$ với $P^a(j, i) > 0$ và $P^b(i, j) > 0$. Theo @eq:markov-ck-lower, $P^{a+n+b}(j, j) \ge P^a(j, i) \, P^n(i, i) \, P^b(i, j)$. Cộng theo $n$: tổng của các $P^m(j, j)$ không nhỏ hơn hằng số dương $P^a(j, i) P^b(i, j)$ nhân với $\sum_n P^n(i, i) = \infty$.

Cho $C$ là một lớp không đóng: có $i \in C$ và $j \notin C$ với $P(i, j) > 0$. Khi đó $j$ không đến được $i$, vì nếu không thì $i \leftrightarrow j$. Xích từ $i$ đi đến $j$ ở bước đầu tiên với xác suất $P(i, j)$, và từ đó trở đi nó không bao giờ thăm $i$. Vậy $1 - f_i \ge P(i, j) > 0$.

Cho $C$ là một lớp đóng hữu hạn và $i \in C$. Xích từ $i$ ở lại trong $C$, nên $\sum_{j \in C} P^n(i, j) = 1$ với mọi $n$, và $\sum_{j \in C} \sum_n P^n(i, j) = \infty$. Một tổng hữu hạn các chuỗi là vô hạn chỉ khi có một chuỗi vô hạn, nên $\sum_n P^n(i, j) = \infty$ với một $j \in C$ nào đó. Lấy $a$ với $P^a(j, i) > 0$, tồn tại vì $C$ là một lớp. Theo @eq:markov-ck-lower, $P^{a+n}(j, j) \ge P^a(j, i) P^n(i, j)$, và cộng theo $n$ cho thấy $\sum_m P^m(j, j) = \infty$. Vậy $j$ hồi quy, và $i$ hồi quy theo phần đầu.
:::

Trong xích của @ex:markov-classes, các trạng thái 1 và 2 là tạm thời, và các trạng thái 3, 4 và 5 là hồi quy. Trong bài toán phá sản của con bạc, các trạng thái $1, \dots, N - 1$ là tạm thời. Một trạng thái tạm thời của một xích hữu hạn bị rời bỏ vĩnh viễn: xích chỉ ở hữu hạn bước trong các trạng thái tạm thời, và sau đó nó ở trong một lớp đóng.

## Định lý Pólya

Năm 1921 Pólya hỏi liệu bước ngẫu nhiên đơn giản trên lưới $\mathbb{Z}^d$ có quay lại điểm xuất phát không [@polya1921]. Trên $\mathbb{Z}^d$ bước ngẫu nhiên di chuyển đến một trong $2d$ điểm lân cận, mỗi điểm với xác suất $\frac{1}{2d}$. Câu trả lời phụ thuộc vào $d$.

::: theorem thm:polya-recurrence (Định lý Pólya)
Bước ngẫu nhiên đơn giản trên $\mathbb{Z}^d$ là hồi quy với $d = 1$ và $d = 2$, và tạm thời với $d = 3$.
:::

Bước ngẫu nhiên là tối giản, nên theo @prop:markov-recurrence-class chỉ cần nghiên cứu trạng thái 0. Bước ngẫu nhiên có chu kỳ 2, nên $P^n(0, 0) = 0$ với $n$ lẻ. Ta cần độ lớn của $P^{2n}(0, 0)$.

::: lemma lem:markov-central-binomial (Số hạng nhị thức trung tâm)
Với $n \ge 1$, cho $a_n = \binom{2n}{n} 4^{-n}$. Khi đó
$$ \frac{1}{2 \sqrt n} \le a_n \le \frac{1}{\sqrt{2n + 1}} . $$
:::

::: proof
Từ $\binom{2n}{n} = \binom{2n-2}{n-1} \frac{(2n)(2n-1)}{n^2}$ ta được $a_n = a_{n-1} \frac{2n - 1}{2n}$, và $a_1 = \frac12$. Vậy $a_n = \prod_{k=1}^{n} \frac{2k - 1}{2k}$. Với cận trên, $(2k - 1)^2 \le (2k - 1)(2k + 1)$ cho $\left(\frac{2k - 1}{2k}\right)^2 \le \frac{2k - 1}{2k + 1}$, và tích của các phân số này theo $k = 1, \dots, n$ rút gọn liên tiếp thành $\frac{1}{2n + 1}$. Với cận dưới, $(2k - 1)^2 \ge (2k - 2) \cdot 2k$ cho $\left(\frac{2k - 1}{2k}\right)^2 \ge \frac{k - 1}{k}$ với $k \ge 2$, và
$$ a_n^2 = \frac14 \prod_{k=2}^{n} \left(\frac{2k - 1}{2k}\right)^2 \ge \frac14 \prod_{k=2}^{n} \frac{k - 1}{k} = \frac{1}{4n} . $$
:::

Công thức Stirling (@thm:stirling) cho độ lớn chính xác: $a_n \sim \frac{1}{\sqrt{\pi n}}$. Các cận của bổ đề là đủ cho chứng minh.

::: proof
Chiều 1. Một bước ngẫu nhiên $2n$ bước quay lại 0 khi nó có $n$ bước lên và $n$ bước xuống. Vậy $P^{2n}(0, 0) = \binom{2n}{n} 2^{-2n} = a_n \ge \frac{1}{2 \sqrt n}$. Chuỗi $\sum \frac{1}{\sqrt n}$ phân kỳ (@prop:p-series), nên $\sum_n P^{2n}(0, 0) = \infty$ theo tiêu chuẩn so sánh (@thm:comparison-test), và 0 hồi quy theo @thm:recurrence-criterion.

Chiều 2. Xoay mặt phẳng một góc $45°$: với vị trí $(x, y)$ cho $u = x + y$ và $v = x - y$. Bốn bước $(1, 0)$, $(-1, 0)$, $(0, 1)$, $(0, -1)$ thay đổi $(u, v)$ một lượng $(1, 1)$, $(-1, -1)$, $(1, -1)$, $(-1, 1)$, mỗi lượng với xác suất $\frac14$. Vậy các bước của $u$ và của $v$ là $\pm 1$ với xác suất $\frac12$ mỗi giá trị, và chúng độc lập: mỗi cặp trong bốn cặp dấu có xác suất $\frac14 = \frac12 \cdot \frac12$. Do đó $u_n$ và $v_n$ là hai bước ngẫu nhiên đơn giản độc lập trên $\mathbb{Z}$. Bước ngẫu nhiên ở $(0, 0)$ đúng khi $u = v = 0$, nên
$$ P^{2n}(0, 0) = a_n^2 \ge \frac{1}{4n} . $$
Chuỗi điều hòa phân kỳ, nên 0 hồi quy.

Chiều 3, phác thảo. Một bước ngẫu nhiên $2n$ bước quay lại 0 khi nó có $i$ bước theo mỗi hướng của trục thứ nhất, $j$ theo mỗi hướng của trục thứ hai và $k$ theo mỗi hướng của trục thứ ba, với $i + j + k = n$. Đếm các bước ngẫu nhiên này bằng các hệ số đa thức:
$$ P^{2n}(0, 0) = \sum_{i + j + k = n} \frac{(2n)!}{(i! \, j! \, k!)^2} \, 6^{-2n} = a_n \sum_{i + j + k = n} \left( \frac{n!}{i! \, j! \, k!} 3^{-n} \right)^2 . $$
Các số $q_{ijk} = \frac{n!}{i! j! k!} 3^{-n}$ là các xác suất của một phân phối, phân phối của số quả bóng khi ném $n$ quả bóng vào 3 hộp, nên chúng có tổng bằng 1. Do đó tổng bình phương của chúng không vượt quá giá trị lớn nhất $Q_n$ của chúng. Theo công thức Stirling, giá trị lớn nhất ở gần $i = j = k = \frac{n}{3}$, và $Q_n \le \frac{c}{n}$ với một hằng số $c$. Vậy $P^{2n}(0, 0) \le a_n \frac{c}{n} \le \frac{c}{n^{3/2}}$, và chuỗi hội tụ theo @prop:p-series. Vậy 0 tạm thời.
:::

Phác thảo cho $d = 3$ bỏ qua một ước lượng, cận của $Q_n$; @exr:markov-polya-three hoàn thành nó. Các chiều $d \ge 4$ cũng tạm thời. Trong các chiều đó, ba tọa độ đầu của bước ngẫu nhiên, chỉ quan sát tại các bước làm chúng thay đổi, tạo thành bước ngẫu nhiên trên $\mathbb{Z}^3$. Bước ngẫu nhiên đầy đủ chỉ ở gốc tọa độ khi các tọa độ đó bằng 0, và chúng chỉ bằng 0 trong hữu hạn bước.

Shizuo Kakutani tóm tắt kết quả trong một câu: một người say rượu tìm được đường về nhà, nhưng một con chim say rượu có thể lạc mãi mãi. @fig:random-walk-1d cho thấy năm bước ngẫu nhiên trên đường thẳng. Một đường đi 1000 bước quay lại 0 trung bình khoảng 24 lần, nhưng số lần quay lại thay đổi rất nhiều từ đường đi này sang đường đi khác, và một trong năm đường đi không bao giờ quay lại.

::: figure fig:random-walk-1d {fig=p1-random-walk-1d width=1}
Năm đường đi của bước ngẫu nhiên đơn giản trên $\mathbb{Z}$, mỗi đường 1000 bước, với các đường cong nét đứt $\pm 2 \sqrt n$. Các đường đi quay lại 0 lần lượt 44, 0, 40, 28 và 4 lần. Số lần quay lại trung bình trong 1000 bước là $\sum_{m=1}^{500} a_m \approx 24.3$. Một đường đi không có lần quay lại nào có xác suất $\binom{1000}{500} 2^{-1000} \approx 0.0252$, và đường đi thứ hai là một đường đi như vậy.
:::

::: figure fig:random-walk-2d-3d {fig=p1-random-walk-2d-3d width=1}
Bước ngẫu nhiên đơn giản với 5000 bước (a) trong mặt phẳng và (b) trong không gian, từ chấm xuất phát. Bước ngẫu nhiên trong mặt phẳng quay lại điểm xuất phát 5 lần. Bước ngẫu nhiên trong không gian không bao giờ quay lại. Trong mặt phẳng số lần quay lại trung bình tăng như $\frac{1}{\pi} \ln n$, không bị chặn. Trong không gian nó tiến đến $\frac{f}{1 - f} \approx 0.516$, với xác suất quay lại $f \approx 0.3405$.
:::

Xác suất quay lại trong không gian là $f \approx 0.3405$. George Watson tính nó năm 1939 dưới dạng một tích phân, trong công trình của ông về các tổng trên lưới [@watson1939]. Theo @prop:markov-returns-geometric, số lần quay lại trung bình là $\frac{f}{1 - f} \approx 0.516$. Hàm `ReturnFraction` của gói Go chạy $10^4$ bước ngẫu nhiên, mỗi bước ngẫu nhiên $10^4$ bước, trong chiều $d$, và đếm các bước ngẫu nhiên quay lại. Nó tìm được $0.9919$ với $d = 1$, $0.7351$ với $d = 2$ và $0.3388$ với $d = 3$. Trong các chiều 1 và 2 tỉ lệ tiến đến 1 khi số bước tăng, nhưng chậm: trong mặt phẳng khả năng chưa quay lại tại thời điểm $n$ chỉ giảm như $\frac{\pi}{\ln n}$.

## Hồi quy dương và hồi quy không

Một trạng thái hồi quy thì quay lại, nhưng thời gian trung bình của lần quay lại có thể vô hạn.

::: definition def:positive-recurrent (Hồi quy dương và hồi quy không)
Một trạng thái hồi quy $i$ là **hồi quy dương** nếu $\mathbb{E}_i[T_i] < \infty$, và [hồi quy không]{.idx} nếu $\mathbb{E}_i[T_i] = \infty$.
:::

::: example ex:markov-walk-null (Bước ngẫu nhiên trên đường thẳng là hồi quy không)
Cho $(X_n)$ là bước ngẫu nhiên đơn giản trên $\mathbb{Z}$. Từ 0 bước đầu tiên đi đến $\pm 1$, và theo tính đối xứng $\mathbb{E}_0[T_0] = 1 + \mathbb{E}_1[H_{\{0\}}]$. Cố định $N \ge 2$. Trước khi bước ngẫu nhiên từ 1 chạm 0, nó phải chạm tập $\{0, N\}$, nên $H_{\{0\}} \ge H_{\{0, N\}}$. Thời điểm chạm của $\{0, N\}$ là độ dài của bài toán phá sản của con bạc công bằng, với kỳ vọng $1 \cdot (N - 1)$ theo @prop:gamblers-ruin. Vậy $\mathbb{E}_1[H_{\{0\}}] \ge N - 1$ với mọi $N$, và $\mathbb{E}_0[T_0] = \infty$. Bước ngẫu nhiên chắc chắn quay lại, nhưng thời gian chờ trung bình là vô hạn.
:::

Mục 6 chứng minh rằng trong một xích hữu hạn tối giản mọi trạng thái đều hồi quy dương, với $\mathbb{E}_i[T_i] = \frac{1}{\pi(i)}$ cho phân phối dừng $\pi$.

::: pitfall pit:markov-recurrent-mean
“Hồi quy” nghĩa là xích quay lại với xác suất 1. Nó không có nghĩa là xích quay lại sớm, hay thậm chí sau một thời gian trung bình hữu hạn. Bước ngẫu nhiên trên $\mathbb{Z}$ chắc chắn quay lại 0, nhưng $\mathbb{E}_0[T_0] = \infty$, và trong 1000 bước một đường đi không quay lại với xác suất $0.0252$. Một mô phỏng có độ dài hữu hạn không bao giờ chứng minh được tính hồi quy: nó chỉ có thể cho thấy các lần quay lại cho đến thời điểm nó dừng.
:::

::: check chk:markov-recurrence
1. Hãy dùng @lem:markov-central-binomial để chứng minh rằng $P^{2n}(0, 0) \le \frac{1}{\sqrt{2n + 1}}$ với bước ngẫu nhiên trên $\mathbb{Z}$, và tính $P^{4}(0, 0)$.
2. Những trạng thái nào của bài toán phá sản của con bạc với $N = 3$ là hồi quy?
3. Một trạng thái $i$ có $f_i = \frac34$. Số lần quay lại trung bình về $i$ là bao nhiêu? $\sum_n P^n(i, i)$ bằng bao nhiêu?
:::
