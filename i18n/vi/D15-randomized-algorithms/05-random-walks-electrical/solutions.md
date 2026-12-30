---
title: "Lời giải"
source: content/D15-randomized-algorithms/05-random-walks-electrical/solutions.md
source_hash: "7b26b98d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rwg-opening

1. Hai đường đi từ $0$ tới $1$ có điện trở $1$ và $3$ mắc song song, nên $R(0, 1) = \frac{3}{4}$. Dự đoán $2mR = 2 \cdot 4 \cdot \frac{3}{4} = 6$ là đúng: $H(0, 1) = H(1, 0) = 3$.
:::

::: answer chk:rwg-walks

1. $C_4$ có $m = 4$, nên $H(0, 1) + H(1, 0) \le 8$, và $H(0, 1) \le 7$ vì $H(1, 0) \ge 1$. Giá trị chính xác là $H(0, 1) = 1 \cdot 3 = 3$.
:::

::: answer chk:rwg-cover

1. Hành trình khép kín là $u, a, u, b, u, c, u$. Nó có $6 = 2(n - 1)$ bước và đi qua mỗi cạnh hai lần.
:::

::: answer chk:rwg-electrical

1. Các đỉnh kề của $3$ là $1$, $2$ và $4$, với các điện thế $5$, $4$ và $0$, và $\varphi(3) = 3$. Các dòng điện đi ra khỏi $3$ có tổng $(3 - 5) + (3 - 4) + (3 - 0) = 0$.
:::

::: answer chk:rwg-commute

1. Mạng có $m = 7$ và $R(0, 4) = \frac{8}{7}$, nên $C(0, 4) = 2 \cdot 7 \cdot \frac{8}{7} = 16$.

:::

::: answer chk:rwg-sat

1. Với $k = 3$, thừa số $(k - 1)^{k-3}$ là $1$, nên $1/q = 31 \cdot (\frac{4}{3})^{10} = \frac{32\,505\,856}{59\,049} \approx 550.5$.
:::

::: answer chk:rwg-aldous-broder

1. Đỉnh $1$ được vào lần đầu từ $0$, rồi $3$ từ $0$, rồi $2$ từ $3$. Cây có các cạnh $01$, $03$ và $32$.

:::

::: answer chk:rwg-wilson

1. Lần thăm $0$ cuối cùng là tại thời điểm $4$, và đỉnh tiếp theo là $3$. Lần thăm $3$ cuối cùng là tại thời điểm $5$, và đỉnh tiếp theo là $4$, điểm cuối. Vậy đường xóa vòng là $0, 3, 4$.

:::

## Bài tập

::: solution exr:rwg-star-stationary
Tâm có bậc $s$, mỗi lá có bậc $1$, và $2m = 2s$. Vậy $\pi(\text{tâm}) = \frac{1}{2}$ và $\pi(\text{lá}) = \frac{1}{2s}$. Trên cạnh từ tâm tới một lá $a$, $\pi(\text{tâm})P(\text{tâm}, a) = \frac{1}{2} \cdot \frac{1}{s}$ và $\pi(a)P(a, \text{tâm}) = \frac{1}{2s} \cdot 1$, hai số này bằng nhau.
:::

::: solution exr:rwg-star-return
Theo @prop:rwg-stationary, thời gian quay lại trung bình của tâm là $1/\pi(\text{tâm}) = 2$. Quả vậy, mọi bước ngẫu nhiên từ tâm trở lại sau đúng $2$ bước. Đặt $h = H(\text{tâm}, b)$. Từ tâm, bước ngẫu nhiên đi tới $b$ với xác suất $\frac{1}{s}$, và nếu không thì tới một lá khác, từ đó nó trở lại sau một bước. Vậy $h = 1 + (1 - \frac{1}{s})(1 + h)$, và ta được $h = 2s - 1$. Từ một lá $a \ne b$, bước đầu tiên đi tới tâm, nên $H(a, b) = 1 + h = 2s$. Các phép thử kiểm tra các giá trị này với $s \le 9$.
:::

::: solution exr:rwg-cube
Đặt bộ pin giữa $u = 000$ và $v = 111$. Do đối xứng, ba đỉnh ở khoảng cách $1$ tới $u$ có cùng một điện thế, và ba đỉnh ở khoảng cách $2$ cũng vậy. Hãy nhập các đỉnh có cùng điện thế làm một. Trong mạng đã nhập, các điện thế cũ vẫn thỏa mãn định luật Ohm và định luật nút, vì giữa các đỉnh được nhập không có dòng điện. Vậy theo @lem:rwg-current, chúng là các điện thế của mạng này, và $R(u, v)$ không thay đổi. Mạng này là ba nhóm mắc nối tiếp: $3$ cạnh mắc song song, $6$ cạnh mắc song song và $3$ cạnh mắc song song. Như vậy $R(u, v) = \frac{1}{3} + \frac{1}{6} + \frac{1}{3} = \frac{5}{6}$. Hình lập phương có $m = 12$, nên $C(u, v) = 2 \cdot 12 \cdot \frac{5}{6} = 20$.
:::

::: solution exr:rwg-path-commute
Đánh số các đỉnh là $0, \dots, N - 1$. Theo @ex:rwg-path với $n = N - 1$, $H(0, N - 1) = (N - 1)^2$, và theo phép đối xứng $k \mapsto N - 1 - k$, ta cũng có $H(N - 1, 0) = (N - 1)^2$. Vậy $C = 2(N - 1)^2$. Theo quy tắc mắc nối tiếp, $R(0, N - 1) = N - 1$, và $m = N - 1$, nên @thm:rwg-commute-time cho $C = 2(N - 1)(N - 1)$, cùng một số.
:::

::: solution exr:rwg-cycle-hitting
Đặt $h(j) = j(n - j)$ với $0 \le j \le n$, trong đó $j = n$ lại là đỉnh $0$. Khi đó $h(0) = h(n) = 0$, và với $1 \le j \le n - 1$,
$$ 1 + \tfrac{1}{2}\bigl((j - 1)(n - j + 1) + (j + 1)(n - j - 1)\bigr) = 1 + \tfrac{1}{2}\bigl(2j(n - j) - 2\bigr) = h(j) . $$
Vậy $h(j)$ là nghiệm của các phương trình bước đầu của $H(j, 0)$, và theo @lem:rwg-maximum nó là nghiệm duy nhất. Phép phản xạ $x \mapsto j - x$ theo môđun $n$ là một tự đẳng cấu của $C_n$ đổi chỗ $0$ và $j$, nên $H(0, j) = H(j, 0) = j(n - j)$. Với $n = 5$, các giá trị với $j = 1, 2, 3, 4$ là $4$, $6$, $6$ và $4$.
:::

::: solution exr:rwg-k4-trees
Theo công thức Cayley (@thm:cayley-formula), $K_4$ có $4^2 = 16$ cây khung. Mỗi cây có $3$ cạnh, và $6$ cạnh có vai trò như nhau, nên mỗi cạnh nằm trong $16 \cdot 3/6 = 8$ cây. Tỷ lệ là $\frac{1}{2}$, và $R = \frac{2}{4} = \frac{1}{2}$ theo @ex:rwg-complete-resistance.
:::

::: solution exr:rwg-triangle
Dừng bước ngẫu nhiên từ $u$ ở lần đầu nó thăm $v$ rồi cho nó bắt đầu lại ở đó. Khi đó $\tau_w \le \tau_v + \tau_w \circ \theta_{\tau_v}$, trong đó $\theta_{\tau_v}$ cho bước ngẫu nhiên bắt đầu lại tại thời điểm $\tau_v$. Theo tính Markov mạnh (@thm:mkv-strong-markov), $H(u, w) \le H(u, v) + H(v, w)$. Tương tự, $H(w, u) \le H(w, v) + H(v, u)$. Cộng hai bất đẳng thức: $C(u, w) \le C(u, v) + C(v, w)$. Chia cho $2m$ và dùng @thm:rwg-commute-time.
:::

::: solution exr:rwg-foster
Cố định $x$. Bước ngẫu nhiên từ $x$ đi một bước tới một đỉnh kề $y$ được chọn đều rồi cần trung bình $H(y, x)$ bước. Theo @prop:rwg-stationary, thời gian quay lại trung bình là $2m/d(x)$. Vậy
$$ \frac{2m}{d(x)} = 1 + \frac{1}{d(x)}\sum_{y \sim x}H(y, x) , \qquad \text{tức là} \qquad \sum_{y \sim x}H(y, x) = 2m - d(x) . $$
Lấy tổng theo $x$. Vế trái trở thành tổng của $H(y, x)$ trên mọi cặp có thứ tự các đỉnh kề nhau, và mỗi cạnh $uv$ cho $H(u, v) + H(v, u) = C(u, v)$. Vế phải trở thành $2mn - 2m$. Vậy $\sum_{uv \in E}C(u, v) = 2m(n - 1)$, và @thm:rwg-commute-time cho $\sum_{uv \in E}R(u, v) = n - 1$. Trên $C_4$, mỗi cạnh có $R = \frac{3}{4}$, và $4 \cdot \frac{3}{4} = 3$.
:::

::: solution exr:rwg-cycle-cover
Các đỉnh đã thăm luôn tạo thành một cung, vì mỗi đỉnh mới nằm cạnh cung đó. Cho cung có $k$ đỉnh, $1 \le k \le n - 1$, với bước ngẫu nhiên ở một đầu. Đánh số cung cùng với hai đỉnh kề bên ngoài của nó là $0, 1, \dots, k + 1$, với bước ngẫu nhiên ở $1$; với $k = n - 1$, hai đỉnh kề bên ngoài là cùng một đỉnh. Cho tới khi thấy một đỉnh mới, bước ngẫu nhiên di chuyển trên đường đi này. Thời gian trung bình để chạm $\{0, k + 1\}$ từ $a$ là $a(k + 1 - a)$: hàm này bằng $0$ ở cả hai đầu và thỏa mãn các phương trình bước đầu, như trong @exr:rwg-cycle-hitting, và @lem:rwg-maximum cho tính duy nhất. Vậy đỉnh mới tiếp theo xuất hiện sau trung bình $k$ bước, và khi đó bước ngẫu nhiên đứng ở một đầu của một cung có $k + 1$ đỉnh. Theo tính Markov mạnh, thời gian phủ là $\sum_{k=1}^{n-1}k = n(n - 1)/2$.
:::

::: solution exr:rwg-asymmetric
Trên đường đi $0, \dots, 8$, ta có $H(0, 8) = H(8, 0) = 64$ theo @ex:rwg-path. Trong $\operatorname{Lol}(6, 3)$, @eq:rwg-lollipop cho $H(0, 8) = 5 + 3 \cdot 6 \cdot 5 + 9 = 104$. Với $H(8, 0)$, trước hết bước ngẫu nhiên đi từ $8$ tới chỗ nối $5$, mất $3^2 = 9$ bước theo @ex:rwg-path. Đặt $h_5 = H(5, 0)$ và gọi $h_c$ là thời gian tới $0$ từ một trong các đỉnh $1, \dots, 4$. Thời gian từ $6$ tới $5$ là $9 - 4 = 5$. Phân tích bước đầu cho
$$ h_c = 1 + \tfrac{3}{5}h_c + \tfrac{1}{5}h_5 , \qquad h_5 = 1 + \tfrac{4}{6}h_c + \tfrac{1}{6}(5 + h_5) . $$
Vậy $h_c = \frac{5}{2} + \frac{h_5}{2}$, rồi $h_5 = \frac{7}{2} + \frac{h_5}{2}$, và $h_5 = 7$. Như vậy $H(8, 0) = 9 + 7 = 16$. $10$ cạnh thêm vào làm tăng $H(0, 8)$ từ $64$ lên $104$, và chúng làm giảm $H(8, 0)$ từ $64$ xuống $16$. Thời gian khứ hồi giảm từ $128$ xuống $120 = 2 \cdot 18 \cdot \frac{10}{3}$. Các phép thử kiểm tra mọi giá trị này.
:::

::: solution exr:rwg-two-sat-stop
Bước ngẫu nhiên chỉ dừng tại một phép gán thỏa mãn công thức, nên nó không bao giờ dừng trên một công thức không có nghiệm. Thuật toán chạy bước ngẫu nhiên trong nhiều nhất $r$ khối, mỗi khối $2n^2$ nước đi. Nó trả về phép gán nếu bước ngẫu nhiên dừng, và nói “không thỏa được” sau khối cuối cùng. Trên một công thức không có nghiệm, nó luôn đúng. Bây giờ cho công thức thỏa được. @prop:rwg-two-sat đúng với mọi điểm bắt đầu và mọi quy tắc, và một quy tắc có thể phụ thuộc vào quá khứ. Vậy, khi biết $j$ khối đầu tiên, bước ngẫu nhiên dừng trong khối tiếp theo với xác suất ít nhất $\frac{1}{2}$, theo bất đẳng thức Markov $\mathbb{P}(\tau > 2n^2) \le n^2/(2n^2)$. Vậy cả $r$ khối đều thất bại với xác suất nhiều nhất $2^{-r}$.
:::

::: solution exr:rwg-max-hitting
Chương trình giải chính xác các thời gian chạm trên các đồ thị liên thông có $n \le 8$ đỉnh, sai khác một đẳng cấu; có $11\,117$ đồ thị như vậy với $n = 8$. Các giá trị lớn nhất với $n = 1, \dots, 8$ là $0$, $1$, $4$, $9$, $18$, $31$, $48$ và $73$. Với $n \ge 3$, chỉ có các đồ thị kẹo mút đạt các giá trị này, với đích là đầu xa của đường đi. Đó là đường đi và $\operatorname{Lol}(3, 1)$ với $n = 4$, $\operatorname{Lol}(4, 3)$ và $\operatorname{Lol}(5, 2)$ với $n = 7$, và một đồ thị với mỗi $n$ khác, chẳng hạn $\operatorname{Lol}(5, 3)$ với $n = 8$. Mỗi giá trị khớp với @eq:rwg-lollipop tại cỡ clique $\lfloor (2n + 1)/3\rfloor$.
:::

::: solution exr:rwg-aldous-broder-cycle
Cho bước ngẫu nhiên bắt đầu ở $0$, và giả sử bước đầu tiên của nó đi tới $1$; trường hợp đi tới $3$ là ảnh đối xứng gương. Tập đã thăm là một cung, và mỗi đỉnh mới được vào từ một đầu của cung đó. Bước ngẫu nhiên ở $1$ vào $2$ từ $1$ trước khi vào $3$ từ $0$ với xác suất $\frac{2}{3}$, theo bài toán phá sản của con bạc trên $3, 0, 1, 2$ từ vị trí $2$.

1. Sau $\{0, 1, 2\}$, bước ngẫu nhiên ở $2$ vào $3$ từ $2$ với xác suất $\frac{3}{4}$, theo bài toán phá sản của con bạc trên $3, 0, 1, 2, 3$ từ vị trí $3$. Khi đó $03$ bị bỏ đi. Nếu không, $3$ được vào từ $0$, và $23$ bị bỏ đi.
2. Sau $\{3, 0, 1\}$, bước ngẫu nhiên ở $3$ vào $2$ từ $3$ với xác suất $\frac{3}{4}$, và khi đó $12$ bị bỏ đi. Nếu không, $2$ được vào từ $1$, và $23$ bị bỏ đi.

Khi biết bước đầu tiên đi tới $1$, cạnh $03$ bị bỏ đi với xác suất $\frac{2}{3} \cdot \frac{3}{4} = \frac{1}{2}$, cạnh $12$ với xác suất $\frac{1}{3} \cdot \frac{3}{4} = \frac{1}{4}$, và $23$ với xác suất $\frac{2}{3} \cdot \frac{1}{4} + \frac{1}{3} \cdot \frac{1}{4} = \frac{1}{4}$. Khi biết bước đầu tiên đi tới $3$, cạnh $01$ bị bỏ đi với xác suất $\frac{1}{2}$, còn $12$ và $23$ mỗi cạnh với xác suất $\frac{1}{4}$. Lấy trung bình, mỗi cạnh trong bốn cạnh bị bỏ đi với xác suất $\frac{1}{4}$, và mỗi cây có xác suất $\frac{1}{4} = 1/\tau(C_4)$.
:::

::: solution exr:rwg-wilson-grid
Đánh số các đỉnh là $4i + j$ và dùng gốc $0$. Do đối xứng, $24$ cạnh chia thành bốn lớp. Ma trận Laplace cho các điện trở sau:

1. $\frac{157}{224}$ với $8$ cạnh ở một góc;
2. $\frac{75}{112}$ với $4$ cạnh, mỗi cạnh ở chính giữa một phía của lưới;
3. $\frac{127}{224}$ với $8$ cạnh từ biên vào bên trong;
4. $\frac{61}{112}$ với $4$ cạnh bên trong.

Trong $10^5$ lần chạy, tỷ lệ của mỗi cạnh khác $R$ của nó nhiều nhất $0.0020$; sai số chuẩn là khoảng $0.0016$. Tổng của các $R$ là $15 = n - 1$, như định lý Foster nói. Một góc chỉ có hai cạnh, nên một cây thường dùng cả hai, và $R$ của chúng là lớn nhất. Nhiều đường đi nối hai đầu của một cạnh bên trong, nên $R$ của nó là nhỏ nhất.
:::

::: solution exr:rwg-complete-cover
Trên $K_n$, mọi thời gian chạm là $H(u, v) = n - 1$, vì bước ngẫu nhiên chạm $v$ ở mỗi bước với xác suất $1/(n - 1)$. Vậy $h_{\max} = n - 1$, và phần 1 của @thm:rwg-matthews cho $t_{\mathrm{cov}}(u) \le (n - 1)H_{n-1}$. Đây đúng là thời gian phủ chính xác của @ex:rwg-complete. Cận dưới là $mR_{\max} = \binom{n}{2} \cdot \frac{2}{n} = n - 1$, nhỏ hơn theo thừa số $H_{n-1} \approx \ln n$. Nó chỉ thấy thời gian để tới một đỉnh, còn bước ngẫu nhiên phải tới tất cả các đỉnh.
:::

::: solution exr:rwg-schoening-upper
Gọi $f(j)$ là xác suất để $Y$ từ $j$ có lúc đạt tới $0$. Quá trình $M_t = (k - 1)^{-Y_t}$ là một martingale, vì
$$ \tfrac{1}{k}(k - 1)^{-y+1} + \tfrac{k-1}{k}(k - 1)^{-y-1} = (k - 1)^{-y}\Bigl(\tfrac{k-1}{k} + \tfrac{1}{k}\Bigr) = (k - 1)^{-y} . $$
Cho $0 < j < M$ và dừng $Y$ tại lần đầu tiên nó thăm $0$ hoặc $M$. Thời điểm này có trung bình hữu hạn theo @lem:markov-geometric-tail, và $M_t$ bị chặn trước thời điểm đó, nên @thm:mart-optional-stopping cho $a + (1 - a)(k - 1)^{-M} = (k - 1)^{-j}$, trong đó $a$ là xác suất đạt tới $0$ trước $M$. Cho $M \to \infty$: $a$ tăng tới $f(j)$, nên $f(j) = (k - 1)^{-j}$. Nói riêng, $P_j(3n) \le (k - 1)^{-j}$. Lấy trung bình theo $D_0$ như trong chứng minh, xác suất thành công của $Y$ trong vòng $3n$ bước là nhiều nhất $(k/(2(k - 1)))^n$. Vậy phép so sánh với $Y$ cho $1/q$ tốt nhất là cấp $(2(k - 1)/k)^n$, và chỉ thừa số đa thức có thể được cải thiện. Các phép thử tính $P_j(3n)$ chính xác và kiểm tra cả hai cận với $k = 3, 4, 5$ và $n \le 10$.
:::

::: solution exr:rwg-paths
Đặt $S = \sum_i 1/\ell_i$. Gửi luồng $(1/\ell_i)/S$ dọc theo đường đi $i$, từ $u$ tới $v$. Mỗi đỉnh trong của một đường đi chuyển tiếp những gì nó nhận được, và các luồng có tổng bằng $1$, nên đây là một luồng đơn vị. Vì các đường đi không có cạnh chung, năng lượng là
$$ \sum_{i=1}^k \ell_i\Bigl(\frac{1/\ell_i}{S}\Bigr)^2 = \frac{1}{S^2}\sum_{i=1}^k\frac{1}{\ell_i} = \frac{1}{S} . $$
Theo @prop:rwg-thomson, $R(u, v) \le 1/S$, và $S \ge k/\ell$ cho $1/S \le \ell/k$. Nếu đồ thị gồm đúng các đường đi này và chúng không có đỉnh trong nào chung thì các quy tắc mắc nối tiếp và mắc song song cho đúng $R(u, v) = 1/S$. Trên $C_4$ với hai góc đối diện, $k = 2$ và $\ell_1 = \ell_2 = 2$, nên cả hai cận là $1$, và $R = 1$. Với ba đường đi có $1$, $2$ và $3$ cạnh, $1/S = 1/(1 + \frac{1}{2} + \frac{1}{3}) = \frac{6}{11}$, đúng là điện trở, còn $\ell/k = 1$.
:::

::: solution exr:rwg-recurrence

1. Cho tới khi bước ngẫu nhiên trên $\mathbb{Z}^d$ tới được khoảng cách $N$, nó di chuyển như bước ngẫu nhiên trên $B_N$ cho tới $z$. Vậy $p_N$ là xác suất để bước ngẫu nhiên trên $B_N$ từ $0$ chạm $z$ trước khi nó quay lại $0$. Đây là số $p$ của @prop:rwg-green, bằng $1/(d(0)R_N)$, và $d(0) = 2d$.
2. Một điểm ở khoảng cách $k \ge 1$ có $3$ cạnh đi ra phía ngoài nếu nó nằm trên một trục và $2$ cạnh nếu không. Có $4$ điểm trên các trục và $4k - 4$ điểm khác, nên $\lvert\Pi_k\rvert = 12 + 2(4k - 4) = 8k + 4$, và $\lvert\Pi_0\rvert = 4$. Cho $i$ là dòng điện đơn vị từ $0$ tới $z$. Mỗi bước thay đổi khoảng cách đi $1$, nên $\Pi_k$ gồm mọi cạnh đi ra khỏi hình cầu bán kính $k$, và dòng điện qua nó có tổng bằng $1$, là tổng của các độ phân kỳ ở bên trong. Theo bất đẳng thức Cauchy-Schwarz, $1 \le (\sum_{\Pi_k}\lvert i(e)\rvert)^2 \le \lvert\Pi_k\rvert\sum_{\Pi_k}i(e)^2$. Các tập $\Pi_k$ rời nhau, nên @eq:rwg-energy cho
$$ R_N = \mathcal{E}(i) \ge \sum_{k=0}^{N-1}\frac{1}{8k + 4} \ge \frac{1}{8}\sum_{k=0}^{N-1}\frac{1}{k + 1} = \frac{H_N}{8} , $$
tiến tới $\infty$. Một lần quay lại $0$ xảy ra tại một thời điểm hữu hạn, nên bước ngẫu nhiên quay lại với xác suất $\lim_N(1 - p_N) = 1 - \lim_N 1/(4R_N) = 1$.
3. Gọi luồng này là $\theta$. Một điểm $(a, b, c)$ ở mức $n = a + b + c \ge 1$ nhận $2a/(n(n + 1)(n + 2))$ từ $(a - 1, b, c)$ và các lượng tương tự từ hai hướng kia, tổng cộng $2n/(n(n + 1)(n + 2)) = 2/((n + 1)(n + 2))$. Nó gửi đi $2(a + 1 + b + 1 + c + 1)/((n + 1)(n + 2)(n + 3))$, cùng một lượng. Gốc tọa độ gửi đi $3 \cdot \frac{2}{6} = 1$. Luồng từ mức $N - 1$ đi vào $z$. Vậy $\theta$ là một luồng đơn vị từ $0$ tới $z$. Giữa các mức $n$ và $n + 1$, luồng có tổng bằng $1$, và mỗi giá trị nhiều nhất là $2(n + 1)/((n + 1)(n + 2)(n + 3)) = 2/((n + 2)(n + 3))$. Vậy năng lượng ở đó nhiều nhất là $\max\theta \cdot \sum\theta = 2/((n + 2)(n + 3))$. Tổng này là một tổng lồng nhau:
$$ \mathcal{E}(\theta) \le \sum_{n=0}^{N-1}2\Bigl(\frac{1}{n + 2} - \frac{1}{n + 3}\Bigr) = 2\Bigl(\frac{1}{2} - \frac{1}{N + 2}\Bigr) = \frac{N}{N + 2} < 1 . $$
Theo @prop:rwg-thomson, $R_N < 1$, nên $p_N > \frac{1}{6}$ với mọi $N$. Như trong phần 2, bước ngẫu nhiên quay lại với xác suất $\lim_N(1 - p_N) \le \frac{5}{6}$.

Doyle và Snell trình bày các lập luận này với định luật nối tắt của Nash-Williams và một luồng trong góc phần tám [@doylesnell1984]. Các phép thử kiểm tra các số đếm $8k + 4$ với $k \le 30$, và kiểm tra định luật nút, các cận và tổng lồng nhau của phần 3 với $N \le 26$.
:::

::: solution exr:rwg-lean
Cả hai vế là các đa thức theo $n$ và $k$, nên `ring` chứng minh cả hai phát biểu. Chúng tôi đã kiểm tra chứng minh này với Mathlib ở commit của [@mathlib2026].

```lean
import Mathlib

theorem path_hitting_step (n k : ℚ) :
    n ^ 2 - k ^ 2 = 1 + ((n ^ 2 - (k - 1) ^ 2) + (n ^ 2 - (k + 1) ^ 2)) / 2 := by
  ring

theorem path_hitting_end (n : ℚ) :
    n ^ 2 - 0 ^ 2 = 1 + (n ^ 2 - 1 ^ 2) := by
  ring
```
:::
