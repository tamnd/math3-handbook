---
title: "Lời giải"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/solutions.md
source_hash: "0b2520ad"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:alll-opening

1. Có. Chúng không có chung biến nào, và $x_1 = 1$, $x_2 = x_3 = 0$, $x_5 = 1$, $x_6 = x_7 = 0$ làm cả hai sai. Mệnh đề tuyển $C_1$ cần $x_3 = 0$ để sai, còn $C_2$ cần $x_3 = 1$.
:::

::: answer chk:alll-resampling

1. Bản ghi là $C_1, C_2, C_5, C_5, C_4$. Gốc là $C_4$. Bước $4$ lấy mẫu lại $C_5$, một láng giềng của $C_4$, nên nó là một con của gốc. Bước $3$ lấy mẫu lại $C_5$, mệnh đề tuyển này ở gần cả hai đỉnh, nên nó đi xuống dưới đỉnh sâu hơn. Các bước $2$ và $1$ không ở gần $C_4$ hay $C_5$. Vậy $\tau(5)$ là đường đi $C_4, C_5, C_5$, với cận $8^{-3} = 1/512$.
:::

::: answer chk:alll-incompressible

1. Có $2^0 + 2^1 + \dots + 2^6 = 127$ xâu gồm nhiều nhất $6$ bit. Vì $E$ là đơn ánh, nhiều nhất $127$ trong $1024$ đầu vào có mã như vậy, và $127/1024 < 128/1024 = 1/8$.
:::

::: answer chk:alll-entropy

1. Với $110$, mệnh đề tuyển $C_5$ đúng. Các mệnh đề tuyển $C_4$ và $C_6$ vẫn đúng, vì $x_7 = 0$ và $x_{11} = 0$. Vậy lần gọi 3 viết $0$ ngay, và không có lần gọi 4. Bản ghi là $1\,101\,0\,0\,000\,1\,0\,000$, gồm $14$ bit.
:::

::: answer chk:alll-beyond

1. Với một cạnh, các tập độc lập là $\emptyset$, $\{1\}$ và $\{2\}$, nên $q_\emptyset = 1 - p_1 - p_2$. Khi không có cạnh, $\{1, 2\}$ cũng là tập độc lập, và $q_\emptyset = 1 - p_1 - p_2 + p_1 p_2 = (1 - p_1)(1 - p_2)$.
:::

::: answer chk:alll-prs

1. Công thức thứ nhất là cực biên: mệnh đề tuyển thứ nhất chỉ sai khi $x_2 = 0$, còn mệnh đề tuyển thứ hai chỉ sai khi $x_2 = 1$. Công thức thứ hai thì không: $x_1 = x_2 = x_3 = 0$ làm cả hai mệnh đề tuyển sai.
:::

::: answer chk:alll-sink-free

1. Nó không bao giờ dừng. Đường đi có $3$ đỉnh và $2$ cạnh. Một đỉnh không phải đỉnh hút cần một cạnh đi ra, và mỗi cạnh đi ra từ một đỉnh, nên mọi định hướng đều có một đỉnh hút.
:::

::: answer chk:alll-known

1. Với $p = 2^{-k}$, @eq:lll-symmetric đòi hỏi $k \ge \log_2(D + 1) + \log_2 e$, còn điều kiện mới đòi hỏi $k \ge 2\log_2(D + 1) + 2 + \log_2 e$. Như vậy là thêm $\log_2(D + 1) + 2$ biến, khoảng gấp đôi khi $D$ lớn.
:::

## Bài tập

::: solution exr:alll-one-neighbour
@thm:lll-ksat với $d = 1$ đòi hỏi $e(1 + 1) \le 2^3$, và $2e \approx 5.44$. Chứng minh trực tiếp: một mệnh đề tuyển không có chung biến với mệnh đề tuyển nào khác có thể được làm cho đúng trên các biến của riêng nó. Hai mệnh đề tuyển có chung biến dùng $v \ge 3$ biến. Mỗi mệnh đề tuyển sai tại $2^{v-3}$ trong $2^v$ phép gán của các biến này, nên nhiều nhất $2 \cdot 2^{v-3} < 2^v$ phép gán là xấu. Hãy chọn một phép gán tốt cho mỗi cặp; các cặp không có chung biến nào.
:::

::: solution exr:alll-dependency
Các cạnh là $C_1C_2$ ($x_3$), $C_1C_4$ ($x_1$), $C_1C_5$ ($x_2$), $C_2C_3$ ($x_5$), $C_3C_4$ ($x_7$) và $C_3C_5$ ($x_6$). Bậc lớn nhất là $d = 3$, và $e(d + 1) \approx 10.87 > 8$, nên @thm:lll-ksat không áp dụng được. Một cặp có thể cùng sai khi biến chung của nó có cùng dấu trong cả hai mệnh đề tuyển: $C_1C_4$ với $x_1 = 0$, và $C_2C_3$ với $x_5 = 0$. Bốn cặp còn lại có dấu ngược nhau. Vậy thể hiện này không cực biên.
:::

::: solution exr:alll-mean-length
Có $2^j$ xâu độ dài $j$. Nếu một từ mã dài hơn một xâu nào đó không phải là từ mã, thì đặt xâu đó vào chỗ của nó vẫn giữ $E$ là đơn ánh và làm tổng giảm. Vậy tổng nhỏ nhất khi $E$ dùng mọi xâu có độ dài từ $0$ đến $N - 1$, gồm $2^N - 1$ xâu, và một xâu độ dài $N$. Do đó tổng các độ dài ít nhất là $\sum_{j=0}^{N-1} j\,2^j + N = (N - 2)2^N + 2 + N$. Hãy chia cho $2^N$.
:::

::: solution exr:alll-sink-independent
Các biến cố phụ thuộc vào các cạnh tại $u$ và tại $v$. Hai tập cạnh này rời nhau, vì $uv$ không phải là một cạnh. Các tập rời nhau gồm các đồng xu độc lập cho các biến cố độc lập, và xác suất là $2^{-d(u) - d(v)}$.
:::

::: solution exr:alll-cycle-orientations
Trong $C_n$, mỗi đỉnh cần một trong hai cạnh của nó đi ra. Có $n$ cạnh và $n$ đỉnh, nên mỗi đỉnh có đúng một cạnh đi ra, và mọi cạnh đều đi vòng quanh theo cùng một chiều. Có $2$ chiều. Trong $K_{1,3}$, ba lá cần cạnh duy nhất của chúng đi ra, nên tâm là một đỉnh hút.
:::

::: solution exr:alll-lean
Bổ đề `Fintype.card_fun` biến vế trái thành $|\mathrm{Bool}|^{|\mathrm{Fin}\,n|}$, còn `Fintype.card_bool` và `Fintype.card_fin` cho $2$ và $n$. Một lệnh `simp` đơn giản cũng chứng minh được nó. Chúng tôi đã kiểm tra chứng minh này với Mathlib ở commit của [@mathlib2026].

```lean
import Mathlib

theorem card_bit_strings (n : ℕ) : Fintype.card (Fin n → Bool) = 2 ^ n := by
  rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin]
```
:::

::: solution exr:alll-own-list
Bây giờ $\Gamma[C_5] = (C_4, C_6)$. Lần gọi 3 rút $100$, nên $C_5$ vẫn sai, nhưng $C_4$ và $C_6$ đúng. Vậy lần gọi 3 viết $0$ rồi trả về, và Solve đi tiếp tới $C_6$, $C_7$ và $C_8$, các mệnh đề tuyển này đều đúng. Nó trả về `1111000110000100`, tại đó $C_5$ sai. Chứng minh bị hỏng ở câu “vì $C$ nằm trong $\Gamma[C]$, mệnh đề tuyển $C$ đúng khi trả về”.
:::

::: solution exr:alll-general-c
Một lần gọi bên trong một lần gọi viết $1 + b = k - c + 1$ bit, và một lần trả về viết $1$ bit. Bước 3 trở thành $|\operatorname{code}(r)| \le n + m + (t - 1)(k - c + 2)$. Với $N = n + tk$, vế phải bằng $N - (c - 2)t + m - (k - c + 2) < N - ((c - 2)t - m)$. @lem:alll-incompressible cho cận cần tìm. Đặt $t_0 = \lceil m/(c - 2) \rceil$. Khi đó $\mathbb{E}\,T \le (t_0 - 1) + \sum_{t \ge t_0} 2^{m - (c-2)t}$. Số hạng thứ nhất nhỏ hơn $m/(c - 2)$. Tổng bắt đầu bằng một số hạng không vượt quá $1$ và có công bội $2^{-(c-2)} \le \frac{1}{2}$, nên nó không vượt quá $2$.
:::

::: solution exr:alll-hypergraph
Cho $\Gamma[e]$ là danh sách các cạnh giao với $e$, kể cả chính $e$, nên $|\Gamma[e]| \le 2^{k-4}$ và $b = k - 4$. Một cạnh đơn sắc có $2$ cách tô màu, chứ không phải $1$. Vậy phép dựng lại ở bước 2 cần thêm một bit cho mỗi lần gọi: màu của cạnh trước lần rút. Hãy thêm bit đó vào bản ghi khi lần gọi bắt đầu. Khi đó một lần gọi bên trong một lần gọi viết $1 + b + 1 = k - 2$ bit, và lần trả về của nó viết $1$ bit, nên nó tốn $k - 1$ bit cho $k$ bit ngẫu nhiên. Bước 3 trở thành
$$
\begin{aligned} |\operatorname{code}(r)| &\le n + m + (t - 1)(k - 3) + t + (t - 1) \\ &= N - (t - m) - (k - 2) < N - (t - m), \end{aligned}
$$
với $N = n + tk$. Khi đó bước 4 cho $\mathbb{P}(T \ge t) < 2^{m - t}$ và $\mathbb{E}\,T < m + 1$. Vậy $T$ hữu hạn với xác suất $1$, và cách tô màu cuối cùng không có cạnh nào đơn sắc.
:::

::: solution exr:alll-shearer-c4
Các tập độc lập là $\emptyset$, bốn đỉnh, $\{1, 3\}$ và $\{2, 4\}$. Vậy $q_\emptyset = 1 - 4p + 2p^2$, $q_i = p - p^2 = p(1 - p)$ và $q_{13} = q_{24} = p^2$. Hai số cuối ít nhất bằng $0$ với $p \le 1$. Các nghiệm của $2p^2 - 4p + 1$ là $1 \pm 1/\sqrt{2}$, nên trên $[0, 1]$ ta có $q_\emptyset \ge 0$ khi và chỉ khi $p \le 1 - 1/\sqrt{2}$. Tại $p = 1/10$, phần 1 cho $4 \cdot \frac{9}{100}/\frac{62}{100} = \frac{18}{31}$. Phần 2, với $d = 2$ và $p_c = \frac{1}{4}$, cho $4 \cdot \frac{1}{10}/\frac{3}{20} = \frac{8}{3}$.
:::

::: solution exr:alll-not-extremal
Viết trạng thái là $X_1X_2$. Từ $00$ và $01$, thuật toán dừng. Từ $10$, chỉ $A_1$ xảy ra, thuật toán rút lại $X_1$, và nó dừng tại $00$ với xác suất $1$. Từ $11$, cả hai biến cố xảy ra, và thuật toán bắt đầu lại. Vậy $P = \mathbb{P}(\text{đầu ra } 00)$ thỏa mãn $P = \frac{1}{4} + \frac{1}{4} + \frac{1}{4}P$, và $P = \frac{2}{3}$. Chương trình `TestPRSLaw` nhận được cùng phân phối đó. Các biến cố $A_1$ và $A_2$ có chung $X_1$ và cùng xảy ra tại $11$.
:::

::: solution exr:alll-sink-compute
Các chương trình `TestSinkFreeCounts` và `TestNumbersSinkSim` trong `examples/D15/lll` làm việc này, với các số của @ex:alll-k4 và @ex:alll-cube. Với hạt giống của riêng bạn, các số đếm của bạn sẽ khác, nhưng trong hầu hết các lần chạy, các khoảng tin cậy $95\%$ cho số đỉnh hút được lấy mẫu lại trung bình sẽ chứa $1$ và $1116/481$.
:::

::: solution exr:alll-cube-exact
Theo nguyên lý bao hàm và loại trừ, $Z_0 = \sum_I (-1)^{|I|} N_I$, trong đó $N_I$ là số định hướng mà trong đó mọi đỉnh của $I$ đều là đỉnh hút. Nếu hai đỉnh của $I$ kề nhau, thì $N_I = 0$. Nếu $I$ là tập độc lập, thì các cạnh tại $I$ phân biệt và bị cố định, nên $N_I = 2^{m - \sum_{v \in I} d(v)}$. Hình lập phương có $1$, $8$, $16$, $8$ và $2$ tập độc lập với kích thước từ $0$ đến $4$. Vậy
$$
Z_0 = 4096 - 8 \cdot 512 + 16 \cdot 64 - 8 \cdot 8 + 2 = 962.
$$
Với một đỉnh hút duy nhất tại $v$, hãy lấy các tập chứa $v$: có $1$, $4$, $3$ và $1$ tập với kích thước từ $1$ đến $4$. Ta được $512 - 4 \cdot 64 + 3 \cdot 8 - 1 = 279$, và $Z_1 = 8 \cdot 279 = 2232$.
:::

::: solution exr:alll-tree-free
Mỗi thành phần liên thông được định hướng riêng. Một cây có $n$ đỉnh thì có $n - 1$ cạnh, còn $n$ đỉnh không là đỉnh hút cần $n$ cạnh đi ra, nên một cây không có định hướng nào không có đỉnh hút. Bây giờ cho một thành phần liên thông không phải là cây. Nó có một chu trình; hãy định hướng chu trình đó đi vòng quanh. Mỗi đỉnh $w$ không nằm trên chu trình có một láng giềng $p(w)$ gần chu trình hơn; hãy định hướng cạnh từ $w$ tới $p(w)$. Hai đỉnh không bao giờ chọn cùng một cạnh, vì $p(w)$ gần chu trình hơn $w$. Định hướng các cạnh còn lại tùy ý. Khi đó mọi đỉnh đều có một cạnh đi ra. Chương trình `TestNumbersSinkFreeExists` kiểm tra mệnh đề này trên mọi đồ thị có nhiều nhất $6$ đỉnh.
:::

::: solution exr:alll-hard-core

1. Các cạnh $12$ và $23$ có chung đỉnh $2$, và cả hai đều xấu khi mọi đỉnh đều bị chiếm.
2. Một cạnh xấu chứa $2$, nên thành phần liên thông bị chiếm chứa $2$, và các láng giềng của nó là $1$ và $3$. Vậy mỗi lượt rút lại cả ba đỉnh, và đây là lấy mẫu loại bỏ thông thường. Đầu ra phân phối đều trên $5$ trạng thái tốt. Cần một lượt với xác suất $\frac{3}{8}$, nên số lượt trung bình là $\frac{3/8}{5/8} = \frac{3}{5}$.
3. Từ $110$, lượt rút lại $1$ và $2$ trong khi $3$ để trống, và nó kết thúc tại $000$, $100$ hoặc $010$, mỗi trạng thái với xác suất $\frac{1}{3}$. Từ $011$, nó kết thúc tại $000$, $001$ hoặc $010$ theo cùng cách đó. Từ $111$, nó bắt đầu lại. Vậy $P(\emptyset) = \frac{1}{8} + \frac{1}{24} + \frac{1}{24} + \frac{1}{8}P(\emptyset)$, và $P(\emptyset) = \frac{5}{21}$. Chương trình `TestNumbersHardCore` tính cả hai phân phối.
:::

::: solution exr:alll-acyclic

1. Các cạnh tại $e$ dùng nhiều nhất $2(\Delta - 1)$ màu, và $K - 2(\Delta - 1) = 4\Delta - 3$.
2. Việc xóa màu giữ một cách tô màu vẫn đúng và không chu trình. Một chu trình hai màu sau bước đó chứa $e$, vì cách tô màu trước đó không chu trình. Sau khi xóa màu, $e$ không có màu.
3. Khi đọc từ đầu, từ này cho tập các cạnh chưa tô và cạnh của mỗi bước. Các hành trình cho các cạnh bị xóa màu. Hãy đi ngược từ cuối. Ở một bước không có chu trình, màu của $e$ nằm trong cách tô màu. Ở một bước có một chu trình độ dài $2\ell$, hai cạnh được giữ lại có hai màu, và chu trình xen kẽ hai màu đó, nên các màu của nó được khôi phục. Trong cả hai trường hợp, các màu tại $e$ cho $s$.
4. Một hành trình cho một chu trình độ dài $2\ell$ có nhiều nhất $(\Delta - 1)^{2\ell - 2}$ lựa chọn, một thừa số $\Delta - 1$ cho mỗi cạnh trong $2\ell - 2$ cạnh bị xóa màu của nó. Vậy các hành trình có nhiều nhất $(\Delta - 1)^t$ lựa chọn. Số các từ là $\sum_{j \le t}\binom{t + j}{j} = \binom{2t+1}{t}$. Cách tô màu có nhiều nhất $(K + 1)^m$ giá trị. Hãy chia cho $(4\Delta - 3)^t$ lựa chọn của $s$. Cận này tiến tới $0$, nên thuật toán dừng, và tồn tại một cách tô màu cạnh không chu trình với $K$ màu.
:::

::: solution exr:alll-squares

1. Trước bước đó, từ đang có không chứa bình phương, nên một bình phương mới kết thúc tại ký hiệu mới. Xóa nửa sau $x$ để lại một tiền tố của từ cũ, và tiền tố này không chứa bình phương.
2. Hãy đi ngược từ cuối. Nếu bước $s$ xóa $h$ ký hiệu, thì từ thu được sau bước đó kết thúc bằng $x$, và các ký hiệu bị xóa là $h$ ký hiệu cuối cùng của từ đó. Ký hiệu đã rút là ký hiệu cuối cùng trước lần xóa.
3. Bản ghi có $M$ chữ $\mathsf{U}$ và $M - \ell$ chữ $\mathsf{D}$, nên có nhiều nhất $\binom{2M-\ell}{M}$ bản ghi. Mỗi lần $\ell$ tăng thêm một, từ $\ell - 1$ lên $\ell$, cận này được chia cho $\frac{2M - \ell + 1}{M - \ell + 1} \ge 2$, nên $\binom{2M-\ell}{M} \le \binom{2M}{M}2^{-\ell}$.
4. Số từ cuối cùng độ dài $\ell$ không vượt quá $4^\ell$. Số mã không vượt quá $\sum_{\ell < n}\binom{2M}{M}2^{-\ell}4^\ell < \binom{2M}{M}2^n$, trong khi có $4^M$ lần rút đồng khả năng. Vậy xác suất nhỏ hơn $2^n/\sqrt{3M + 1}$, và số này tiến tới $0$. Vậy có một lần chạy đạt độ dài $n$.
:::
