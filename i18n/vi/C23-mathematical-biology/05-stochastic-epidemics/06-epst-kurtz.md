---
title: Từ xích đến phương trình vi phân
source: content/C23-mathematical-biology/05-stochastic-epidemics/06-epst-kurtz.md
source_hash: "b3bf010e"
translator: agent
reviewed_by: ""
---

Chương 4 mô tả một dịch bệnh bằng phương trình vi phân @eq:sirm-sir. Xích Markov ở cuối @sec:epst-sellke mô tả nó bằng các bước nhảy ngẫu nhiên. Phương trình là giới hạn của xích theo nghĩa nào, và hai mô tả cách nhau bao xa trong một thị trấn có $n$ người?

@fig:epst-kurtz cho thấy bốn lần chạy của xích với $\lambda = 2$ và phân phối mũ có trung bình 1, bên cạnh nghiệm của phương trình. Lần chạy với $n = 10\,000$ ở gần nghiệm. Trong hai trong ba lần chạy với $n = 100$, sự lây nhiễm biến mất ngay lập tức, và lần thứ ba bùng lên muộn. Mục này chứng minh rằng hình ảnh thứ nhất là quy luật khi $n$ lớn, nếu dịch bệnh bắt đầu từ một tỉ phần dương những người đang nhiễm.

::: figure fig:epst-kurtz {fig=c23-epst-kurtz width=0.8}
Tỉ phần $I(t)/n$ trong các lần chạy của xích SIR Markov với $\lambda = 2$ và tốc độ loại khỏi quá trình lây bằng 1, bên cạnh nghiệm $i(t)$ của @eq:sirm-sir với $\beta = 2$, $\gamma = 1$, $s(0) = 1$ và $i(0) = 0.01$. Một lần chạy có $n = 10\,000$ và $I(0) = 100$. Ba lần chạy có $n = 100$ và $I(0) = 1$: trong hai lần sự lây nhiễm biến mất trước $t = 2$, và một lần bùng lên muộn và có đỉnh tại $0.17$. Các lần chạy đến từ hạt giống cố định 20270105 của chương trình vẽ hình.
:::

## Các xích phụ thuộc mật độ

Trong xích SIR, trạng thái là cặp số đếm $(S, I)$. Một sự lây nhiễm dịch chuyển nó một bước $(-1, 1)$ với tốc độ $\lambda S I/n = n \cdot \lambda (S/n)(I/n)$. Một sự loại khỏi quá trình lây dịch chuyển nó một bước $(0, -1)$ với tốc độ $I = n \cdot (I/n)$. Vậy mỗi tốc độ bằng $n$ nhân với một hàm của các tỉ phần. Ta nghiên cứu các xích có dạng này.

::: definition def:epst-density-dependent (Xích phụ thuộc mật độ) {lean="none: một định nghĩa của một mô hình, không có phát biểu nào để kiểm tra"}
Cho $d \ge 1$, và cho $L \subset \mathbb{Z}^d \setminus \{0\}$ là một tập hữu hạn các bước nhảy. Với mỗi $n \ge 1$, cho $E_n \subset \mathbb{Z}^d$, và viết $E_n/n$ cho tập các điểm $X/n$ với $X \in E_n$. Với $\ell \in L$, cho $\beta^{(n)}_\ell \ge 0$ là các hàm trên $E_n/n$, với $\beta^{(n)}_\ell(X/n) = 0$ mỗi khi $X + \ell \notin E_n$. **Xích Markov phụ thuộc mật độ** $X_n$ là xích tối tiểu trên $E_n$ (@def:ctq-minimal-chain) với các tốc độ
$$ q(X, X + \ell) = n \, \beta^{(n)}_\ell(X/n) , \qquad \ell \in L . $$
Ta viết $x_n(t) = X_n(t)/n$, và
$$ b^{(n)}(x) = \sum_{\ell \in L} \ell \, \beta^{(n)}_\ell(x) , \qquad c_L = \max_{\ell \in L} |\ell|^2 . $$
:::

Một số chữ cái nhận nghĩa mới ở đây. Trong @sec:epst-sellke, $L$ là phân phối của thời gian lây nhiễm. Từ đây trở đi $L$ là một tập các bước nhảy, và trong phần 2 của @thm:epst-kurtz cùng chứng minh của nó, $L$ cũng chỉ một hằng số Lipschitz. $b^{(n)}$ và giới hạn $b$ của nó là các hàm, còn trong chứng minh của @thm:epst-threshold thì $b$ là một số nhỏ hơn $z$. $E_n$ là một tập các trạng thái, $Q$ là một ma trận Q, $F$ là một tập hữu hạn các trạng thái, và $D$ là một tập các điểm. $\Delta_n(t)$ là một khoảng cách tại thời điểm $t$, không phải cận trên đúng $\Delta_n$ của @sec:epst-final-size-clt.

Các tốc độ chỉ được định nghĩa trên các trạng thái của xích. Điều kiện về $E_n$ nói điều gì xảy ra tại biên của nó: không bước nhảy nào dẫn ra ngoài $E_n$. Các tốc độ có thể phụ thuộc vào $n$. Với xích SIR, $d = 2$, $L = \{(-1, 1), (0, -1)\}$, và
$$ E_n = \{ (S, I) \in \mathbb{Z}^2 : S, I \ge 0, \ S + I \le n + m \} , \qquad \beta_{(-1, 1)}(s, i) = \lambda s i , \quad \beta_{(0, -1)}(s, i) = i . $$
Tại $S = 0$ không có sự lây nhiễm nào xảy ra, và tại $I = 0$ không có gì xảy ra. Độ trôi là $b(s, i) = (-\lambda s i, \lambda s i - i)$, vế phải của @eq:sirm-sir với $\beta = \lambda$ và $\gamma = 1$.

Vì sao $x_n$ lại đi theo phương trình $x' = b(x)$? Trong một thời gian ngắn $h$, xích thực hiện bước nhảy $\ell$ với một xác suất khoảng $n \beta_\ell h$, và bước nhảy này dịch chuyển $x_n$ một đoạn $\ell/n$. Vậy thay đổi trung bình của $x_n$ vào khoảng $b^{(n)}(x_n) h$. Phương sai của thay đổi vào khoảng $\sum_\ell n \beta_\ell |\ell|^2 h/n^2$, có cỡ $h/n$. Vậy nhiễu biến mất khi $n \to \infty$. Bổ đề tiếp theo làm cho điều này chính xác.

## Martingale của một xích

::: lemma lem:epst-chain-martingale (Martingale của một xích trên một tập hữu hạn) {lean="none: Mathlib không có các xích Markov thời gian liên tục"}
Cho $X$ là một xích tối tiểu trên một tập hữu hạn $F$ với ma trận Q là $Q$, xuất phát từ một điểm $x_0 \in F$, và cho $(\mathcal{F}_t)$ là bộ lọc của $X$. Cho $f : F \to \mathbb{R}^d$, và đặt
$$ g(x) = \sum_{y \ne x} Q(x, y) (f(y) - f(x)) , \qquad a(x) = \sum_{y \ne x} Q(x, y) |f(y) - f(x)|^2 . $$
Khi đó $M_t = f(X_t) - f(X_0) - \int_0^t g(X_s) \, ds$ là một martingale, và với $t \ge 0$
$$ E |M_t|^2 \le t \max_F a , \qquad E \sup_{s \le t} |M_s|^2 \le 4 t \max_F a . $$
:::

::: proof
Gọi $r = \max |f(y) - f(x)|$ trên $x, y \in F$, gọi $q$ là tổng tốc độ lớn nhất $-Q(x, x)$, và đặt $G = \max_F |g|$. Theo @prop:ctq-nonexplosion, xích không bùng nổ. Vậy trên mỗi khoảng $[0, t]$ nó thực hiện hữu hạn bước nhảy, và các quỹ đạo của nó là các hàm bậc thang liên tục phải với giá trị trong $F$. Theo @thm:mkv-matrix-exponential, $P_x(X_t = y) = e^{tQ}(x, y)$.

1\. Trung bình của một bước. Vì các hàng của $Q$ có tổng 0, $(Q f)(y) = g(y)$. Theo @prop:mkv-forward-backward, đạo hàm của $u \mapsto E_x f(X_u) = (e^{uQ} f)(x)$ là $(e^{uQ} Q f)(x) = E_x g(X_u)$. Lấy tích phân trên $[0, h]$ và dùng định lý Fubini:
$$ E_x \Big[ f(X_h) - f(x) - \int_0^h g(X_u) \, du \Big] = 0 . $$

2\. Một martingale. Ta có $|M_t| \le r + t G$, nên $M_t$ khả tích. Cho $s, h \ge 0$. Theo @lem:ctq-markov, với điều kiện $\mathcal{F}_s$ và $X_s = x$, quá trình $(X_{s+u})_{u \ge 0}$ là một xích tối tiểu với ma trận Q là $Q$, xuất phát từ $x$. Vậy theo bước 1, $E[M_{s+h} - M_s \mid \mathcal{F}_s] = 0$.

3\. Bình phương của một bước. Cố định $x \in F$ và đặt $w(y) = |f(y) - f(x)|^2$. Khi đó $w(x) = 0$ và $(Q w)(x) = a(x)$. Gọi $\|Q\|$ là tổng hàng lớn nhất của $|Q(y, z)|$. Chuỗi hàm mũ cho $|e^{hQ} w(x) - h (Q w)(x)| \le C h^2$ với $0 \le h \le 1$, với $C = r^2 \|Q\|^2 e^{\|Q\|}$. Vậy $|E_x |f(X_h) - f(x)|^2 - h a(x)| \le C h^2$. Ngoài ra $|\int_0^h g(X_u) \, du| \le h G$, và theo @eq:ctq-continuity
$$ E_x |f(X_h) - f(x)| \le r \, P_x(X_h \ne x) \le r \big( 1 - e^{-q h} \big) \le r q h . $$
Viết $M_h = (f(X_h) - f(x)) - \int_0^h g(X_u) \, du$ và khai triển bình phương. Khi đó $E_x |M_h|^2 \le h a(x) + C' h^2$, với $C' = C + 2 r q G + G^2$.

4\. Tổng trên một lưới. Cố định $t > 0$ và $N \ge t$, và đặt $h = t/N$ và $t_k = k h$. Với $j < k$, các số gia $M_{t_{j+1}} - M_{t_j}$ và $M_{t_{k+1}} - M_{t_k}$ trực giao, theo bước 2 và bằng cách lấy điều kiện theo $\mathcal{F}_{t_k}$. Vậy $E |M_t|^2$ là tổng của các số hạng $E |M_{t_{k+1}} - M_{t_k}|^2$. Theo bước 3 và @lem:ctq-markov, mỗi số hạng nhiều nhất bằng $h \max_F a + C' h^2$. Do đó $E |M_t|^2 \le t \max_F a + C' t^2/N$ với mọi $N$, và điều này cho cận thứ nhất.

5\. Bất đẳng thức Doob. Mỗi tọa độ $M^{(j)}$ là một martingale với các quỹ đạo liên tục phải. Theo @prop:ctm-doob với $p = 2$, $E \sup_{s \le t} |M^{(j)}_s|^2 \le 4 E |M^{(j)}_t|^2$. Cộng theo $j$. Cận trên đúng của một tổng nhiều nhất bằng tổng các cận trên đúng, và điều này cho cận thứ hai.
:::

## Định lý Kurtz

::: theorem thm:epst-kurtz (Định lý Kurtz) {lean="none: chứng minh dùng các xích Markov thời gian liên tục và các martingale, các điều này chưa có dạng Lean trong bộ sách này"}
Cho $X_n$ là các xích phụ thuộc mật độ, cho $t_1 > 0$, và cho $x : [0, t_1] \to \mathbb{R}^d$ là nghiệm của $x' = b(x)$ với $x(0) = x_0$. Đặt $\Delta_n(t) = |x_n(t) - x(t)|$.

1. Cho $b$ được định nghĩa trên một tập mở $U$ chứa quỹ đạo $x([0, t_1])$, và liên tục Lipschitz trên mỗi tập con compact của $U$. Với mỗi tập compact $K \subset U$, cho tổng tốc độ $\sum_\ell \beta^{(n)}_\ell$ bị chặn trên $K \cap E_n/n$ bởi một hằng số $B_K$ không phụ thuộc vào $n$, và cho
$$ \Lambda^K_n = \sup \big\{ |b^{(n)}(x) - b(x)| : x \in K \cap E_n/n \big\} \to 0 . $$
Nếu $x_n(0) \to x_0$ theo xác suất, thì $\sup_{t \le t_1} \Delta_n(t) \to 0$ theo xác suất. Với một xác suất dần tới 1, xích không bùng nổ trước $t_1$.
2. Cho $b$ được định nghĩa trên một tập $D$ chứa quỹ đạo và mọi tập $E_n/n$, và cho $b$ có hằng số Lipschitz $L$ trên $D$. Trên $E_n/n$, cho $\sum_\ell \beta^{(n)}_\ell \le B$ và $|b^{(n)} - b| \le \Lambda_n$. Khi đó
$$ E \sup_{t \le t_1} \Delta_n(t)^2 \le 3 e^{2 L t_1} \Big( E \Delta_n(0)^2 + \frac{4 t_1 c_L B}{n} + t_1^2 \Lambda_n^2 \Big) . $$ {#eq:epst-kurtz-bound}
Nói riêng, nếu $\Lambda_n = O(n^{-1/2})$ và $\Delta_n(0) \le c_0 n^{-1/2}$ với một hằng số $c_0$, thì $E \sup_{t \le t_1} \Delta_n(t) = O(n^{-1/2})$.
:::

Chứng minh theo Darling và Norris [@darlingnorris2008, Section 4.1, pages 43 to 45], những người kết hợp bất đẳng thức $L^2$ của Doob với bổ đề Grönwall. Xích thỏa mãn $x_n(t) = x_n(0) + \int_0^t b^{(n)}(x_n(s)) \, ds + M_n(t)$, trong đó $M_n$ là một martingale có cỡ $n^{-1/2}$ theo @lem:epst-chain-martingale. Khi đó hiệu với nghiệm thỏa mãn một bất đẳng thức tích phân, và lập luận Grönwall chặn nó bằng cỡ của $M_n$. Bổ đề cần một tập hữu hạn, nên ta dừng xích khi nó rời một tập bị chặn $K$. Trong phần 1, $K$ là một ống quanh quỹ đạo, và trên một biến cố tốt xích không rời ống đó. Như trong @sec:epst-sellke, chữ $\tau$ có chỉ số là một thời điểm ngẫu nhiên; ở đây $\tau_K$ là thời điểm rời khỏi $K$.

::: proof
1\. Bất đẳng thức Grönwall. Cho $e \ge 0$ là một hàm bị chặn và đo được trên $[0, t_2]$, với $e(t) \le c + L \int_0^t e(s) \, ds$ với $t \le t_2$. Thế bất đẳng thức vào chính nó $N$ lần. Khi đó
$$ e(t) \le c \sum_{k < N} \frac{(L t)^k}{k!} + \sup e \cdot \frac{(L t)^N}{N!} , $$
và cho $N \to \infty$ ta được $e(t) \le c e^{L t}$. Ta chứng minh điều này ở đây vì @thm:dep-gronwall đòi hỏi một hàm liên tục, còn hàm $e$ của ta có các bước nhảy.

2\. Xích bị dừng. Ta lấy điều kiện theo $X_n(0)$, để xích xuất phát từ một điểm. Cho $K \subset \mathbb{R}^d$ bị chặn, và đặt $\tau_K = \inf\{ t : x_n(t) \notin K \}$. Vì $E_n \subset \mathbb{Z}^d$, chỉ có hữu hạn trạng thái $X \in E_n$ có $X/n \in K$. Gọi $F_n$ là tập gồm các trạng thái này và các trạng thái $X + \ell$ với $\ell \in L$. Nếu $x_n(0) \notin K$, thì $\tau_K = 0$, và đồng nhất thức dưới đây đúng với $M_n = 0$. Vậy ta giả sử $x_n(0) \in K$. Cho tới thời điểm $\tau_K$, xích di chuyển trong $F_n$ với các tốc độ bị chặn, nên nó không thể bùng nổ trước $\tau_K$. Cho $\tilde X_n$ thực hiện cùng các bước nhảy tại cùng các thời điểm như $X_n$ cho tới $\tau_K$, và ở lại tại $X_n(\tau_K)$ sau đó. Khi đó $\tilde X_n$ là một xích tối tiểu trên $F_n$, với các tốc độ của $X_n$ tại các trạng thái trong $nK$ và tốc độ 0 tại các trạng thái khác. Gọi $B$ là một cận của tổng tốc độ $\sum_\ell \beta^{(n)}_\ell$ trên $K \cap E_n/n$. Áp dụng @lem:epst-chain-martingale cho $\tilde X_n$ và hàm $f(X) = X$. Ở đây $g(X) = n b^{(n)}(X/n)$ với $X/n \in K$ và $g(X) = 0$ trong trường hợp ngược lại, và $a \le n c_L B$. Chia cho $n$. Với $t \ge 0$,
$$ x_n(t \wedge \tau_K) = x_n(0) + \int_0^{t \wedge \tau_K} b^{(n)}(x_n(s)) \, ds + M_n(t) , $$
trong đó $M_n$ là một martingale với $E \sup_{t \le t_1} |M_n(t)|^2 \le 4 t_1 c_L B/n$.

3\. Phép so sánh. Cho $b$ có hằng số Lipschitz $L$ tại mọi điểm $x_n(s)$ với $s < \tau_K$ và $x(s)$ với $s \le t_1$, và cho $|b^{(n)} - b| \le \Lambda$ trên $K \cap E_n/n$. Với $s < t_1 \wedge \tau_K$,
$$ |b^{(n)}(x_n(s)) - b(x(s))| \le \Lambda + L \Delta_n(s) . $$
Trừ $x(t) = x_0 + \int_0^t b(x(s)) \, ds$ khỏi đồng nhất thức của bước 2. Với $t \le t_1 \wedge \tau_K$, điều này cho
$$ \Delta_n(t) \le \Delta_n(0) + t_1 \Lambda + \sup_{s \le t_1} |M_n(s)| + L \int_0^t \Delta_n(s) \, ds . $$
Theo bước 1, áp dụng cho mỗi quỹ đạo trên $[0, t_1 \wedge \tau_K]$,
$$ \sup_{t \le t_1 \wedge \tau_K} \Delta_n(t) \le G_n = e^{L t_1} \Big( \Delta_n(0) + t_1 \Lambda + \sup_{s \le t_1} |M_n(s)| \Big) . $$

4\. Phần 1. Quỹ đạo là một tập con compact của $U$. Vậy có $\varepsilon_0 > 0$ sao cho ống $K$ gồm các điểm có khoảng cách nhiều nhất bằng $\varepsilon_0$ tới quỹ đạo là một tập con compact của $U$. Bước 3 đúng với $B = B_K$, $\Lambda = \Lambda^K_n$ và hằng số Lipschitz $L$ của $b$ trên $K$. Bây giờ $\Delta_n(0) \to 0$ theo xác suất, $\Lambda^K_n \to 0$, và $\sup_{s \le t_1} |M_n(s)| \to 0$ theo xác suất do bất đẳng thức Chebyshev. Vậy $G_n \to 0$ theo xác suất. Giả sử rằng $G_n < \varepsilon_0$ và $\tau_K \le t_1$. Điểm $x_n(\tau_K)$ không nằm trong $K$, nên nó có khoảng cách lớn hơn $\varepsilon_0$ tới $x(\tau_K)$. Khi đó $\Delta_n(\tau_K) > \varepsilon_0 > G_n$, điều mà bước 3 loại trừ. Vậy trên biến cố $G_n < \varepsilon_0$ ta có $\tau_K > t_1$: xích ở lại trong $K$ và không bùng nổ trước $t_1$, và $\sup_{t \le t_1} \Delta_n(t) \le G_n$. Điều này chứng minh phần 1.

5\. Phần 2. Cho $K$ là quả cầu bán kính $R$ tâm 0. Bước 3 đúng với các hằng số $B$, $\Lambda_n$ và $L$ của phần 2, với mọi $R$. Vì $(u + v + w)^2 \le 3(u^2 + v^2 + w^2)$,
$$ E \sup_{t \le t_1 \wedge \tau_K} \Delta_n(t)^2 \le 3 e^{2 L t_1} \Big( E \Delta_n(0)^2 + t_1^2 \Lambda_n^2 + \frac{4 t_1 c_L B}{n} \Big) . $$
Các tốc độ nhiều nhất bằng $n B$ trên toàn bộ $E_n$, nên theo @prop:ctq-nonexplosion xích không bùng nổ. Nó thực hiện hữu hạn bước nhảy trước $t_1$, nên quỹ đạo của nó bị chặn trên $[0, t_1]$, và $\tau_K > t_1$ với mọi $R$ đủ lớn. Khi $R \to \infty$, cận trên đúng ở vế trái tăng tới $\sup_{t \le t_1} \Delta_n(t)^2$. Định lý hội tụ đơn điệu cho @eq:epst-kurtz-bound. Khẳng định cuối cùng suy ra, vì $E \sup \Delta_n \le (E \sup \Delta_n^2)^{1/2}$.
:::

::: example ex:epst-sir-kurtz (Xích SIR)
Lấy xích SIR với $m \le n$, và đặt $D = \{ (s, i) : s, i \ge 0, \ s + i \le 2 \}$. Khi đó $E_n/n \subset D$. Trên $D$ ta có $s i \le 1$, nên tổng tốc độ $\lambda s i + i$ nhiều nhất bằng $B = \lambda + 2$. Các bước nhảy cho $c_L = 2$. Ma trận Jacobi của $b$ có các phần tử $-\lambda i$, $-\lambda s$, $\lambda i$ và $\lambda s - 1$. Trên $D$, căn bậc hai của tổng các bình phương của chúng nhiều nhất bằng $\sqrt{12 \lambda^2 + (2 \lambda + 1)^2} \le 4 \lambda + 1$. Vì $D$ lồi, $b$ có hằng số Lipschitz $L = 4 \lambda + 1$ trên $D$. Nghiệm của @eq:sirm-sir ở lại trong $D$, vì $s + i$ giảm. Các tốc độ không phụ thuộc vào $n$, nên $\Lambda_n = 0$. Nếu $m = i_0 n$, thì $\Delta_n(0) = 0$, và phần 2 cho
$$ E \sup_{t \le t_1} \Delta_n(t) \le \sqrt{3} \, e^{(4 \lambda + 1) t_1} \sqrt{\frac{8 t_1 (\lambda + 2)}{n}} . $$
Với $\lambda = 2$ và $t_1 = 15$, thừa số $e^{135}$ làm cho cận này vô dụng như một con số. Nó cho đúng tốc độ theo $n$, nhưng không cho độ lớn. Ta kiểm tra tốc độ này bằng hàm dưới đây với $\lambda = 2$, $i_0 = 0.01$. Qua 200 lần chạy, từ bộ sinh PCG với các hạt giống $(n, 3)$, trung bình của $\sup_{t \le 15} |I(t)/n - i(t)|$, lấy trên một lưới có bước $0.001$, là $0.0534$ với $n = 1000$ và $0.0159$ với $n = 10\,000$. Tỉ số $3.4$ gần với $\sqrt{10} = 3.2$. Với $n = 100$ trung bình là $0.1508$, nhưng số này nói lên ít điều về tốc độ. Ở đó xích bắt đầu với một người đang nhiễm, và trong khoảng một nửa số lần chạy sự lây nhiễm biến mất sớm. Với một lần chạy như vậy, cận trên đúng ở gần đỉnh $0.163$ của $i$.
:::

```go file=examples/C23/stochastic/chains.go region=sirchain
// SIRChain runs the Markov SIR chain from (n, m) up to the time tmax or to the end, with the
// rate lambda S I / n of an infection and the rate I of a recovery. It returns the jump states.
func SIRChain(n, m int, lambda, tmax float64, r *rand.Rand) []Point {
    t, s, i, path := 0.0, n, m, []Point{{0, n, m}}
    for i > 0 {
        up := lambda * float64(s) * float64(i) / float64(n)
        total := up + float64(i)
        t += r.ExpFloat64() / total
        if t > tmax {
            break
        }
        if r.Float64()*total < up {
            s, i = s-1, i+1
        } else {
            i--
        }
        path = append(path, Point{t, s, i})
    }
    return path
}
```

Britton và Pardoux [@brittonpardoux2018, Theorem 2.2.7, page 31] chứng minh luật số lớn cho các xích này với sự hội tụ hầu chắc chắn. Họ cũng cho số hạng tiếp theo [@brittonpardoux2018, Theorem 2.3.2, pages 34 and 35]. Cho các tốc độ $\beta_\ell$ không phụ thuộc vào $n$, cho $b$ khả vi liên tục, và cho $x_n(0) = \lfloor n x_0 \rfloor/n$. Khi đó quá trình $\sqrt n (x_n(t) - x(t))$ hội tụ theo phân phối tới quá trình Gauss $V$ là nghiệm của
$$ V(t) = \int_0^t \nabla b(x(s)) \, V(s) \, ds + \sum_{\ell \in L} \ell \int_0^t \sqrt{\beta_\ell(x(s))} \, dB_\ell(s) , $$
trong đó các $B_\ell$ là các chuyển động Brown chuẩn độc lập. Ta phát biểu kết quả này mà không chứng minh. Nó nói rằng các độ lệch của @fig:epst-kurtz có cỡ $n^{-1/2}$, như trong phép kiểm tra ở trên.

::: pitfall pit:epst-kurtz-one-case (Phương trình từ một ca bệnh)
Với $m = 1$ ta có $x_n(0) = (1, 1/n) \to (1, 0)$, và nghiệm xuất phát từ $(1, 0)$ ở lại tại $(1, 0)$. Phần 1 vẫn đúng, nhưng nó chỉ nói rằng không có gì xảy ra trên $[0, t_1]$ với một $t_1$ cố định. Britton và Pardoux ghi nhận cùng điều đó: "if the initial fraction of infected is zero, then the fraction of infected is zero for all" (nếu tỉ phần ban đầu những người đang nhiễm bằng số 0, thì tỉ phần những người đang nhiễm bằng số 0 với mọi) thời điểm [@brittonpardoux2018, page 31]. Một đợt bùng phát lớn từ một ca bệnh vẫn xảy ra, nhưng muộn hơn. Lúc đầu trung bình của $I$ tăng với tốc độ $\lambda - 1$, nên đợt bùng phát cần một thời gian khoảng $\ln n/(\lambda - 1)$ để đạt tới một tỉ phần của thị trấn. Thời gian này là ngẫu nhiên, như lần chạy với $n = 100$ trong @fig:epst-kurtz cho thấy.
:::

::: check chk:epst-kurtz
1. Hãy viết tập $L$, các tốc độ $\beta_\ell$ và độ trôi $b$ cho xích SIS với tốc độ lây nhiễm $\lambda I (n - I)/n$ và tốc độ hồi phục $I$.
2. Trong chứng minh @thm:epst-kurtz, vì sao xích bị dừng tại lúc rời khỏi $K$ trước khi dùng @lem:epst-chain-martingale?
3. Nếu $n$ tăng lên 100 lần, cận @eq:epst-kurtz-bound cho $E \sup_{t \le t_1} \Delta_n(t)$ giảm đi bao nhiêu lần, khi $\Delta_n(0) = 0$ và $\Lambda_n = 0$?
:::
