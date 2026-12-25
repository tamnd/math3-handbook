---
title: Ghép cặp hai bản sao
source: content/P4-stochastic-processes/04-mixing-first-look/03-mixt-coupling.md
source_hash: "ffa6571c"
translator: agent
reviewed_by: ""
---

Một phép [[coupling|ghép cặp]] hai phân phối đặt chúng lên cùng một không gian xác suất (@def:coupling). Ở đây ta ghép cặp toàn bộ các quỹ đạo. Một phép ghép cặp của xích xuất phát từ $x$ và từ $y$ là một cặp quá trình $(X_t, Y_t)$ trên cùng một không gian xác suất. Cả hai đều là các xích với ma trận $P$, trong đó $(X_t)$ xuất phát từ $x$ và $(Y_t)$ xuất phát từ $y$. Hai quá trình có thể phụ thuộc vào nhau theo bất kỳ cách nào. Cho
$$ T_{x, y} = \min \{ t \ge 0 : X_s = Y_s \text{ với mọi } s \ge t \} $$
là thời điểm kể từ đó chúng trùng nhau, với $T_{x, y} = \infty$ nếu không có thời điểm như vậy.

::: theorem thm:mixt-coupling-bound (Cận ghép cặp) {lean="none: thư viện này có bất đẳng thức ghép cặp cho hai phân phối, nhưng chưa có ghép cặp của xích"}
Giả sử với mỗi cặp trạng thái $x, y$ đều có một phép ghép cặp của xích xuất phát từ $x$ và từ $y$. Khi đó
$$ d(t) \le \bar d(t) \le \max_{x, y \in S} \mathbb{P}(T_{x, y} > t) . $$
:::

::: proof
Cặp $(X_t, Y_t)$ là một phép ghép cặp của các phân phối $P^t(x, \cdot)$ và $P^t(y, \cdot)$. Bất đẳng thức ghép cặp của P1 (@lem:coupling-inequality) cho $d_{TV}(P^t(x, \cdot), P^t(y, \cdot)) \le \mathbb{P}(X_t \ne Y_t)$. Nếu $X_t \ne Y_t$ thì $T_{x, y} > t$. Lấy cực đại theo $x$ và $y$, rồi dùng $d(t) \le \bar d(t)$.
:::

Một phép ghép cặp thường được dựng từng bước: một quy tắc di chuyển cặp, và mỗi thành phần của cặp, khi xét riêng, di chuyển theo $P$. Quy tắc có thể cho hai bước đi di chuyển cùng nhau một khi chúng đã gặp nhau. Khi đó $T_{x, y}$ là thời điểm đầu tiên với $X_t = Y_t$. Định lý biến việc phân tích một ma trận thành việc thiết kế một quy tắc, và một quy tắc tốt làm hai bản sao gặp nhau nhanh.

## Chu trình

::: proposition prop:mixt-cycle (Bước đi lười trên chu trình) {lean="none: cận dưới và cận trên cho chu trình cần thời gian ghép cặp của hai bước đi, mà Lean chưa có"}
Cho $n \ge 3$. Bước đi lười trên $\mathbb{Z}_n$ có $d(t) \le \frac{n^2}{4t}$ với mỗi $t \ge 1$, và do đó $t_{\mathrm{mix}}(\frac14) \le n^2$. Với $n \ge 5$ ta còn có $t_{\mathrm{mix}}(\frac14) > \frac{n^2}{64}$.
:::

::: proof
Hướng chứng minh: trong phép ghép cặp, ở mỗi bước có đúng một bước đi di chuyển (@fig:mixt-cycle-coupling), nên hiệu của chúng là một bước ngẫu nhiên đơn giản. Với cận dưới, ta chứng tỏ rằng bước đi chưa thể đi xa.

*Cận trên.* Giả sử hai bước đi đang ở hai trạng thái khác nhau. Một đồng xu cân đối chọn bước đi sẽ di chuyển, và một đồng xu cân đối thứ hai chọn hướng của nó. Bước đi kia đứng yên. Mỗi bước đi di chuyển với xác suất $\frac12$, và khi đó đi theo mỗi hướng với xác suất $\frac12$, nên mỗi bước đi là một bước đi lười. Sau lần gặp nhau đầu tiên, chúng di chuyển cùng nhau.

Cho $k \in \{1, \ldots, n - 1\}$ là khoảng cách từ $x$ đến $y$ tính theo chiều dương. Hiệu $D_t$ của hai bước đi thay đổi $+1$ hoặc $-1$ ở mỗi bước, mỗi khả năng với xác suất $\frac12$, và chúng gặp nhau khi hiệu này chạm $0$ hoặc $n$. Vậy $T_{x, y}$ là độ dài của ván chơi công bằng trong bài toán phá sản của con bạc, xuất phát từ $k$ với hai đầu mút $0$ và $n$. Trung bình của nó là $k(n - k) \le \frac{n^2}{4}$ (@prop:gamblers-ruin). Bất đẳng thức Markov cho $\mathbb{P}(T_{x, y} > t) \le \frac{n^2}{4t}$, và @thm:mixt-coupling-bound áp dụng được. Với $t = n^2$, cận này bằng $\frac14$.

*Cận dưới.* Viết $X_t = S_t \bmod n$ với $S_t$ là một bước đi lười trên $\mathbb{Z}$ xuất phát từ $0$. Các bước của nó có trung bình $0$ và phương sai $\frac12$, nên $\operatorname{Var}(S_t) = \frac t2$. Cho $A$ là tập các trạng thái $y \bmod n$ với $|y| < \frac n4$. Kiểm tra các trường hợp $n = 4m + r$ với $r = 0, 1, 2, 3$ cho thấy $A$ có nhiều nhất $\frac{n + 1}{2}$ phần tử. Nếu $X_t \notin A$ thì $|S_t| \ge \frac n4$, và theo bất đẳng thức Chebyshev
$$ \mathbb{P}_0(X_t \notin A) \le \frac{t/2}{(n/4)^2} = \frac{8t}{n^2} . $$
Vậy với $t \le \frac{n^2}{64}$ ta được
$$ d(t) \ge P^t(0, A) - \pi(A) \ge 1 - \frac{8t}{n^2} - \frac{n + 1}{2n} \ge \frac38 - \frac{1}{2n} . $$
Số này lớn hơn $\frac14$ khi $n \ge 5$.
:::

Vậy thời gian trộn của chu trình có bậc $n^2$. Lý do thấy được ở cả hai nửa của chứng minh: một bước ngẫu nhiên cần khoảng $r^2$ bước để đi được khoảng cách $r$. Với $n = 20$, mệnh đề cho $6.25 < t_{\mathrm{mix}}(\frac14) \le 400$, còn giá trị thật là 38. Với $n = 10, 20, 40, 80$, chương trình tìm được 10, 38, 152 và 608, nên tỉ số với $n^2$ gần $0.095$. Các hằng số của chứng minh còn kém, nhưng bậc thì đúng.

::: figure fig:mixt-cycle-coupling {fig=p4-mixt-cycle-coupling width=1.0 panels=2}
Phép ghép cặp của chứng minh với $n = 20$, mô phỏng từ các trạng thái $0$ và $10$. Ở (a), mỗi lần chỉ một bước đi di chuyển, và sau 116 bước chúng gặp nhau rồi tiếp tục đi cùng nhau. Ở (b), hiệu $D_t$ là một bước ngẫu nhiên đơn giản dừng lại tại $0$ hoặc $20$. Thời gian trung bình của nó là $10 \cdot 10 = 100$.
:::

## Siêu lập phương

Bước đi lười trên siêu lập phương $\{0, 1\}^n$ đứng yên với xác suất $\frac12$, và nếu không thì lật một tọa độ, được chọn đều trong $n$ tọa độ. Có một cách nói tốt hơn cho cùng điều đó:

> Chọn đều một tọa độ, và thay giá trị của nó bằng một bit ngẫu nhiên cân đối.

Bit mới khác bit cũ với xác suất $\frac12$, nên mỗi đỉnh kề được tới với xác suất $\frac{1}{2n}$. Phân phối dừng là phân phối đều trên $2^n$ trạng thái.

::: proposition prop:mixt-hypercube (Bước đi lười trên siêu lập phương) {lean="none: chứng minh cần một phép ghép cặp của bước đi trên siêu lập phương với thời gian của bài toán người sưu tầm phiếu, mà Lean chưa có"}
Với bước đi lười trên $\{0, 1\}^n$ và $t \ge 0$,
$$ d(t) \le n \Big( 1 - \frac1n \Big)^t \le n e^{-t/n} . $$
Vậy $t_{\mathrm{mix}}(\varepsilon) \le \lceil n \log n + n \log \frac1\varepsilon \rceil$.
:::

::: proof
Ghép cặp các bước đi xuất phát từ $x$ và từ $y$ bằng cùng các lựa chọn: ở mỗi bước, cả hai chọn cùng một tọa độ và đặt cùng một bit ngẫu nhiên vào đó. Mỗi bước đi là một bước đi lười. Một khi một tọa độ đã được chọn, hai bước đi trùng nhau ở tọa độ đó mãi mãi. Cho $\tau$ là thời điểm đầu tiên mà cả $n$ tọa độ đều đã được chọn. Khi đó $T_{x, y} \le \tau$. Xác suất để một tọa độ cho trước không được chọn trong $t$ bước là $(1 - \frac1n)^t$. Theo cận hợp (@thm:union-bound), $\mathbb{P}(\tau > t) \le n (1 - \frac1n)^t \le n e^{-t/n}$. Số này không vượt quá $\varepsilon$ khi $t \ge n \log n + n \log \frac1\varepsilon$.
:::

Thời điểm $\tau$ là thời gian của bài toán người sưu tầm phiếu trong D1, với các tọa độ đóng vai các phiếu (@fig:mixt-hypercube). Trung bình của nó là $n (1 + \frac12 + \cdots + \frac1n)$ (@prop:coupon-collector), khoảng $n \log n$. Với $n = 20$, cận là $t_{\mathrm{mix}}(\frac14) \le 88$, cho một xích có khoảng một triệu trạng thái. Giá trị thật là 39, tính từ số chữ số 1 của trạng thái. Khi xuất phát từ $0$, phân phối của $X_t$ chỉ phụ thuộc vào số này, nên chỉ cần xét một xích trên $\{0, \ldots, n\}$.

::: figure fig:mixt-hypercube {fig=p4-mixt-hypercube width=1.0}
Một bước đi lười mô phỏng trên $\{0, 1\}^8$ xuất phát từ trạng thái $0$. Các cột là các thời điểm. Ở mỗi bước, tọa độ có khung nhận một bit cân đối. Các tọa độ được tô màu đã được chọn ít nhất một lần. Tại thời điểm $\tau = 20$, tọa độ cuối cùng được chọn, và khi đó trạng thái là một danh sách gồm 8 bit cân đối.
:::

::: pitfall pit:mixt-coupling-upper (Ghép cặp chậm không chứng minh được xích trộn chậm)
Định lý cho một cận trên của $d(t)$. Nếu hai bản sao gặp nhau muộn thì có thể xích chậm, nhưng cũng có thể quy tắc kém. Lấy hai bản sao độc lập của bước đi trên $\{0, 1\}^{20}$ có điểm xuất phát với phân phối đều. Tại mỗi thời điểm, chúng trùng nhau với xác suất $2^{-20}$, nên theo cận hợp, xác suất để chúng đã gặp nhau trước thời điểm 500000 nhỏ hơn $\frac12$. Thế nhưng xích trộn trong 39 bước. Một cận dưới cần một biến cố mà xích chưa thể đạt tới, như tập $A$ trên chu trình.
:::

::: check chk:mixt-coupling
1. Với định lý, việc $X_t = Y_t$ xảy ra tại một thời điểm $t$ có đủ không, nếu các bước đi có thể lại tách nhau ra?
2. Trong phép ghép cặp trên siêu lập phương, các bước đi xuất phát từ $x$ và $y$ khác nhau ở $m$ tọa độ. Hãy cải thiện cận cho $\mathbb{P}(T_{x, y} > t)$.
3. Cần bao nhiêu bước để có $d(t) \le 0.01$ trên $\{0, 1\}^{100}$?
:::
