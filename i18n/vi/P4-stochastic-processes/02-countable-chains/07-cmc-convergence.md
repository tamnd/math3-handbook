---
title: Hội tụ về trạng thái cân bằng
source: content/P4-stochastic-processes/02-countable-chains/07-cmc-convergence.md
source_hash: "f041ddce"
translator: agent
reviewed_by: ""
---

Định lý ergodic nói về các trung bình dọc theo một quỹ đạo. Định lý hội tụ nói về phân phối của $X_n$ tại một thời điểm lớn. P1 đã chứng minh định lý này cho các xích hữu hạn bằng ghép cặp (@thm:markov-convergence). Cùng phép ghép cặp đó dùng được trên một tập đếm được. Điểm mới là cặp được ghép phải gặp nhau, và trên một tập vô hạn điều này cần tính hồi quy dương.

## Xích tích

::: lemma lem:cmc-product-chain (Xích tích) {lean="none: chứng minh cần sự kiện tập các thời điểm trở về của một trạng thái không tuần hoàn chứa mọi thời điểm đủ lớn, một lập luận số học dài mà Lean chưa có"}
Cho $P$ tối giản và không tuần hoàn trên $S$, và đặt
$$ \tilde P\big((x, y), (x', y')\big) = P(x, x') \, P(y, y') $$
trên $S \times S$. Khi đó $\tilde P$ tối giản và không tuần hoàn. Nếu $\pi$ là một phân phối dừng của $P$ thì $\pi \otimes \pi$, với $(\pi \otimes \pi)(x, y) = \pi(x) \pi(y)$, là một phân phối dừng của $\tilde P$.
:::

::: proof
Cố định $x$, $x'$, $y$ và $y'$. Tập $\{n \ge 1 : P^n(x', x') > 0\}$ đóng đối với phép cộng, và ước chung lớn nhất của nó là $1$. Theo @lem:markov-aperiodic-power, tập này chứa mọi $n \ge n_0$, với một $n_0$ nào đó. Chọn $r$ với $P^r(x, x') > 0$. Khi đó $P^{r+n}(x, x') \ge P^r(x, x') P^n(x', x') > 0$ với $n \ge n_0$. Vậy $P^m(x, x') > 0$ với mọi $m$ đủ lớn, và tương tự $P^m(y, y') > 0$ với mọi $m$ đủ lớn. Vì $\tilde P^m((x, y), (x', y')) = P^m(x, x') P^m(y, y')$, đại lượng này dương với mọi $m$ đủ lớn. Vậy $\tilde P$ tối giản, và các thời điểm quay lại một trạng thái của nó bao gồm mọi $m$ đủ lớn, nên nó không tuần hoàn. Cuối cùng
$$ \sum_{x, y} \pi(x) \pi(y) P(x, x') P(y, y') = \pi(x') \pi(y') . $$
:::

Dưới $\tilde P$, hai tọa độ là hai xích độc lập với ma trận $P$. Bổ đề không còn đúng nếu thiếu tính không tuần hoàn. Xét bước ngẫu nhiên bước $\pm 1$ trên một chu trình có độ dài chẵn. Hai bản sao xuất phát ở một khoảng cách lẻ luôn ở một khoảng cách lẻ, và không bao giờ gặp nhau.

## Định lý hội tụ

::: theorem thm:cmc-convergence (Hội tụ về trạng thái cân bằng) {lean="none: định lý hội tụ cần lý thuyết hồi quy và phép ghép cặp cho xích, mà Mathlib không có"}
Cho $P$ tối giản, không tuần hoàn và hồi quy dương, với phân phối dừng $\pi$. Khi đó với mỗi phân phối ban đầu $\mu$,
$$ d_{TV}(\mu P^n, \pi) \to 0 \quad \text{khi } n \to \infty . $$ {#eq:cmc-convergence}
Nói riêng, $P^n(x, y) \to \pi(y)$ với mọi $x, y \in S$.
:::

::: proof
Cho $(X_n, Y_n)$ là xích với ma trận $\tilde P$ của @lem:cmc-product-chain và phân phối ban đầu $\mu \otimes \pi$. Khi đó $X$ là một xích với ma trận $P$ xuất phát từ $\mu$. Tương tự, $Y$ là một xích với ma trận $P$ xuất phát từ $\pi$, nên $Y_n$ có phân phối $\pi$ với mỗi $n$. Theo bổ đề, $\tilde P$ tối giản và có một phân phối dừng, nên nó hồi quy dương theo @thm:cmc-positive-recurrence. Cho $T$ là thời điểm $n$ đầu tiên với $X_n = Y_n$. Thời điểm này không vượt quá thời điểm chạm trạng thái $(b, b)$ với một $b$ cố định, và thời điểm chạm đó hữu hạn hầu chắc chắn theo @prop:cmc-recurrent-closed. Vậy $T < \infty$ hầu chắc chắn.

Đặt $Z_n = X_n$ với $n < T$ và $Z_n = Y_n$ với $n \ge T$. Theo tính Markov mạnh của cặp tại $T$ (@thm:mkv-strong-markov), khi biết $\mathcal{F}_T$, các quá trình $(X_{T+k})_{k \ge 0}$ và $(Y_{T+k})_{k \ge 0}$ là các xích với ma trận $P$ xuất phát từ cùng một trạng thái $X_T = Y_T$. Vậy việc chuyển từ $X$ sang $Y$ tại thời điểm $T$ không làm thay đổi phân phối, và $Z$ là một xích với ma trận $P$ xuất phát từ $\mu$. Nói riêng, $Z_n$ có phân phối $\mu P^n$. Vì $Z_n = Y_n$ trên $\{T \le n\}$, bất đẳng thức ghép cặp (@lem:coupling-inequality) cho
$$ d_{TV}(\mu P^n, \pi) \le \mathbb{P}(Z_n \ne Y_n) \le \mathbb{P}(T > n) \to 0 . $$
Với $\mu = \delta_x$, ta có $|P^n(x, y) - \pi(y)| \le d_{TV}(\delta_x P^n, \pi)$.
:::

Đây là chứng minh của P1 với thêm một bước: trên một tập hữu hạn, cặp gặp nhau vì xích tích hữu hạn, còn ở đây cặp gặp nhau vì xích tích hồi quy dương. Kiểu ghép cặp này thường được ghi công cho Doeblin [@doeblin1938]. @fig:cmc-coupling chạy phép ghép cặp này cho bước ngẫu nhiên phản xạ. Định lý không cho tốc độ hội tụ. Trên một tập hữu hạn, P1 đã tìm được tốc độ $C \alpha^n$. Trên một tập đếm được, tốc độ phụ thuộc vào đuôi của $T$, và Chương 4 của cuốn sách này nghiên cứu nó.

::: figure fig:cmc-coupling {fig=p4-cmc-coupling width=1.0}
Phép ghép cặp của chứng minh cho bước ngẫu nhiên phản xạ với $p = 0.4$, từ hạt giống numpy $4$. Bản sao $X$ xuất phát tại $0$ và bản sao $Y$ tại $8$. Chúng di chuyển độc lập cho đến khi gặp nhau lần đầu, tại thời điểm $T = 33$ ở trạng thái $1$. Sau $T$, quỹ đạo $Z$ đi theo $Y$, mà ở đây di chuyển cùng với $X$.
:::

Với một xích không hồi quy dương, trường hợp tạm thời trong chứng minh của @thm:cmc-positive-recurrence cho $P^n(x, y) \to 0$. Cùng giới hạn đó đúng cho các xích hồi quy không. Ta không chứng minh điều này ở đây, và dẫn bạn đến [@norris1997, Theorem 1.8.5]. Chứng minh của @thm:cmc-convergence không chuyển sang được, vì tích của hai xích hồi quy không có thể là tạm thời (@exr:cmc-product-walks). @prop:cmc-null-fraction cho khẳng định yếu hơn rằng các trung bình của $P^k(x, y)$ theo $k < n$ tiến đến $0$.

::: example ex:cmc-rain-forecast (Thời tiết hôm nay còn ảnh hưởng bao xa?)
Với xích mưa, P1 đã tìm được $P^n$ dưới dạng đóng cho mỗi xích hai trạng thái. Với $\lambda = 1 - a - b \approx 0.3748$,
$$ P^n(x, 1) = \pi(1) + \lambda^n \big(\mathbf{1}_{\{x = 1\}} - \pi(1)\big) . $$
Vậy xác suất mưa ba ngày sau một ngày mưa là $P^3(1, 1) \approx 0.2424$, và ba ngày sau một ngày khô là $P^3(0, 1) \approx 0.1898$. Sau bảy ngày, hai xác suất này là $0.2011$ và $0.2001$, và hiệu của chúng là $\lambda^7 \approx 0.00104$. Một tuần sau, thời tiết hôm nay hầu như không cho biết gì thêm ngoài tỉ lệ dài hạn $\pi(1) \approx 0.2003$. Ở đây $d_{TV}(\delta_x P^n, \pi) = |P^n(x, 1) - \pi(1)|$, và đại lượng này giảm như $\lambda^n$.
:::

## Các xích tuần hoàn

Một xích tuần hoàn không hội tụ, nhưng nó hội tụ dọc theo các bội của chu kỳ của nó. P1 đã chứng tỏ rằng mọi trạng thái của một xích tối giản đều có cùng chu kỳ (@prop:markov-period-class).

::: proposition prop:cmc-cyclic (Các lớp tuần hoàn) {lean="none: chứng minh dựa vào sự hội tụ về trạng thái cân bằng của xích Markov, mà Lean chưa có"}
Cho $P$ tối giản với chu kỳ $d$. Khi đó $S$ là hợp rời của các tập $C_0, \ldots, C_{d-1}$ sao cho $P(y, z) > 0$ chỉ khi $y \in C_r$ và $z \in C_{r+1}$ với một $r$ nào đó, với quy ước $C_d = C_0$. Nếu $P$ hồi quy dương với phân phối dừng $\pi$ thì $\pi(C_r) = 1/d$ với mỗi $r$, và với $y \in C_r$ và $z \in C_s$,
$$ P^{nd + j}(y, z) \to d \, \pi(z) \quad \text{khi } n \to \infty , $$ {#eq:cmc-cyclic}
trong đó $j \in \{0, \ldots, d - 1\}$ và $j \equiv s - r$ theo môđun $d$. Với các số dư khác của thời điểm theo môđun $d$, ta có $P^n(y, z) = 0$.
:::

::: proof
Cố định một trạng thái $x$, và cho $C_r$ là tập các trạng thái $y$ với $P^n(x, y) > 0$ với một $n \equiv r$ theo môđun $d$ nào đó. Do tính tối giản, mỗi $y$ nằm trong một $C_r$ nào đó. Giả sử $P^n(x, y) > 0$ và $P^{n'}(x, y) > 0$, và chọn $m$ với $P^m(y, x) > 0$. Khi đó $n + m$ và $n' + m$ là các thời điểm quay lại $x$, nên $d$ chia hết cả hai, và $n \equiv n'$ theo môđun $d$. Vậy các tập $C_r$ rời nhau. Nếu $y \in C_r$ và $P(y, z) > 0$ thì $z \in C_{r+1}$. Vậy một đường đi độ dài $\ell$ xuất phát từ $C_r$ kết thúc trong $C_{r + \ell}$, và điều này chứng minh khẳng định cuối.

Trên $C_r$, ma trận $P^d$ là một ma trận chuyển, vì $P^d(y, \cdot)$ tập trung trên $C_r$ với $y \in C_r$. Nó tối giản trên $C_r$, vì một đường đi của $P$ từ $y \in C_r$ đến $z \in C_r$ có độ dài chia hết cho $d$. Các thời điểm quay lại $y$ của nó là các thời điểm quay lại của $P$ chia cho $d$, và ước chung lớn nhất của chúng là $1$. Vậy $P^d$ không tuần hoàn trên $C_r$. Với $z \in C_{r+1}$, chỉ các trạng thái của $C_r$ dẫn đến $z$ trong một bước, nên lấy tổng $\pi(z) = \sum_y \pi(y) P(y, z)$ theo $z \in C_{r+1}$ cho $\pi(C_{r+1}) = \pi(C_r)$. Vậy $\pi(C_r) = 1/d$. Tương tự, đẳng thức $\pi P^d = \pi$ thu hẹp được về $C_r$, và $d \, \pi$ là một phân phối dừng của $P^d$ trên $C_r$. Theo @thm:cmc-positive-recurrence và @thm:cmc-convergence, $P^{nd}(w, z) \to d \, \pi(z)$ với $w, z \in C_s$. Với $y \in C_r$,
$$ P^{nd + j}(y, z) = \sum_{w \in C_s} P^j(y, w) \, P^{nd}(w, z) \to d \, \pi(z) , $$
theo định lý hội tụ bị trội, vì $\sum_{w \in C_s} P^j(y, w) = 1$.
:::

Ta gọi các tập $C_r$ là các lớp tuần hoàn của xích. @fig:cmc-cyclic cho thấy một xích có chu kỳ $3$ trên $\{0, \ldots, 5\}$, với $C_0 = \{0, 1\}$, $C_1 = \{2, 3\}$ và $C_2 = \{4, 5\}$. Các bước chuyển của nó là $P(0, 2) = P(0, 3) = \frac12$, $P(1, 2) = 1$, $P(2, 4) = \frac13$, $P(2, 5) = \frac23$, $P(3, 4) = 1$, $P(4, 0) = P(4, 1) = \frac12$ và $P(5, 0) = 1$. Phân phối dừng của nó là $\pi = \frac{1}{42}(10, 4, 9, 5, 8, 6)$, nên mỗi lớp có khối lượng $\frac{14}{42} = \frac13$. Các giá trị $P^{3n}(0, 0)$ tiến đến $3 \pi(0) = \frac57$, và các trung bình tiến đến $\pi(0) = \frac{5}{21}$, như @eq:cmc-cesaro khẳng định.

::: figure fig:cmc-cyclic {fig=p4-cmc-cyclic width=1.0 panels=2}
Một xích có chu kỳ $3$. (a) Đồ thị của xích: mỗi bước chuyển đi từ $C_r$ sang $C_{r+1}$, với $C_3 = C_0$. (b) Các giá trị $P^n(0, 0)$ với $n \le 36$ (các chấm) bằng $0$ trừ khi $3$ chia hết $n$, và trên các bội của $3$ chúng tiến đến $3 \pi(0) = \frac57$ (nét đứt). Các trung bình chạy của chúng (đường cong) tiến đến $\pi(0) = \frac{5}{21}$ (nét chấm).
:::

::: check chk:cmc-convergence
1. Với xích mưa, số $n$ nhỏ nhất với $|P^n(0, 1) - \pi(1)| < 10^{-3}$ là bao nhiêu?
2. Chứng minh của @thm:cmc-convergence dùng tính không tuần hoàn ở đâu, và dùng tính hồi quy dương ở đâu?
3. Với xích của @fig:cmc-cyclic, hãy tìm giới hạn của $P^{3n+1}(0, 4)$ và của $P^{3n+2}(0, 4)$.
:::
