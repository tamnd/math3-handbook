---
title: "Lời giải"
source: content/N16-ergodic-theory/08-entropy/solutions.md
source_hash: "e32d76af"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kse-opening
1. Tất cả $6^n$ từ có cùng xác suất, nên ta cần $\log_2 6 = 2.585$ bit trên mỗi ký hiệu.
2. Đó là từ $00 \dots 0$, với xác suất $0.9^n$. Từ này không điển hình: một từ điển hình có khoảng $\frac{n}{10}$ chữ số một.
:::

::: answer chk:kse-partitions
1. Các ô của $\xi$ có các độ đo $\frac12, \frac14, \frac14$, nên $H(\xi) = 1.5$ bit. Các ô của $\eta$ có các độ đo $\frac12, \frac12$, nên $H(\eta) = 1$ bit. Phân hoạch mịn chung có các độ đo $\frac5{16}, \frac3{16}, \frac3{16}, \frac1{16}, \frac14$, nên $H(\xi \vee \eta) = \frac5{16} \log_2 \frac{16}5 + \frac38 \log_2 \frac{16}3 + \frac14 + \frac12 = 2.1800$ bit. Số này nhỏ hơn $2.5$, nên hai phân hoạch không độc lập.
2. Theo quy tắc dây chuyền ta có $H(\xi \vee \eta) = H(\eta) + H(\xi \mid \eta)$. Với các entropy hữu hạn, dấu bằng xảy ra khi và chỉ khi $H(\eta) = 0$, tức là khi $\eta$ chỉ có một ô, sai khác các tập không.
3. Cắt $[0, 1)$ thành các khoảng có độ dài $p_n = \frac{c}{n (\log n)^2}$ với $n \ge 2$, trong đó $c$ được chọn sao cho tổng là $1$. Ở đây $-\log p_n = \log n + 2 \log \log n - \log c$. Số này không nhỏ hơn $\frac12 \log n$ với $n$ lớn, nên $-p_n \log p_n \ge \frac{c}{2 n \log n}$, và tổng phân kỳ.
:::

::: answer chk:kse-entropy
1. Entropy này bằng $0$. Mọi phân hoạch mịn chung $\xi_0^{n-1}$ là $\xi$, và $\frac1n H(\xi) \to 0$.
2. Số $a_1 = 1$ cho cận $1$, số $a_2 = 1.4$ cho $\frac{a_2}{2} = 0.7$, và $b_1 = a_2 - a_1 = 0.4$ là cận tốt nhất, tất cả tính theo bit.
3. Đó là $H(\xi)$, vì $H(\xi_0^{n-1}) = n H(\xi)$.
:::

::: answer chk:kse-generators
1. Phép dịch thứ nhất có $\log_2 4 = 2$ bit. Phép dịch thứ hai có $\frac12 \cdot 1 + 4 \cdot \frac18 \cdot 3 = 2$ bit.
2. Không. Một phân hoạch sinh có hai ô cho một entropy không quá $\log 2$.
3. Phân phối dừng là $\pi = (\frac13, \frac23)$. Hàng thứ nhất có entropy $0$ và hàng thứ hai có entropy $1$ bit. Vậy entropy là $\frac23$ bit, hay $0.4621$.
:::

::: answer chk:kse-rules
1. Với bình phương ta được $2 \cdot 0.9624 = 1.9248$, với ánh xạ ngược ta được $0.9624$, và tích với một phép quay cũng cho $0.9624$.
2. Trị riêng có giá trị tuyệt đối lớn nhất là $\frac{1 + \sqrt 5}{2}$, nên entropy là $0.4812$. Bình phương của ma trận này là ma trận của ánh xạ con mèo, nên ánh xạ con mèo có entropy gấp đôi số này.
3. Không có hướng nào mà $A$ kéo giãn với tốc độ mũ. Hiệu của hai điểm của cùng một ô chỉ tăng tuyến tính. Vậy độ đo của một ô của $\xi_0^{n-1}$ không nhỏ theo hàm mũ.
:::

::: answer chk:kse-smb
1. Với tỉ lệ $s$ các chữ số một, biểu thức này là $-s \log 0.1 - (1 - s) \log 0.9$. Luật mạnh số lớn cho $s \to 0.1$.
2. Các hệ của hai đồng xu là các thành phần ergodic. Giới hạn là $\log 2$ với xác suất $\frac12$ và là $0.3251$ với xác suất $\frac12$. Entropy của $\mu$ là trung bình của hai số này, $0.5091$.
:::

::: answer chk:kse-interval-maps
1. Các ký hiệu độc lập với các xác suất $\frac14$ và $\frac34$, nên entropy là $H(\frac14, \frac34) = 0.5623$. Hệ số góc là $4$ trên một tập có độ đo $\frac14$ và là $\frac43$ trên một tập có độ đo $\frac34$, nên $\int \log T' \, dm = \frac14 \log 4 + \frac34 \log \frac43$. Hai cách cho cùng một số.
2. Đó là ô $[\frac1\beta, 1)$. Ảnh của ô này là $[0, \beta - 1)$, và $\beta - 1 = 0.618$.
:::

::: answer chk:kse-returns
1. Mỗi từ có độ dài $10$ có độ đo $2^{-10}$. Định lý Kac cho trung bình $1024$ trên mỗi tập trụ, nên trung bình là $1024$.
2. Các cụm là $1$, $11$, $111$, $1111$. Với độ dài $N$ có khoảng $\sqrt{2N}$ cụm. Vậy ước lượng vào khoảng $\frac{\sqrt{2N} \log \sqrt{2N}}{N}$ và dần tới $0$, đúng bằng entropy của một dãy hằng.
3. Ta có $\frac{\log 10^4}{\log 27} = 2.79$, nên câu trả lời là với $n \ge 3$. Có $19683$ từ gồm ba ký hiệu, và dãy chỉ có $10^4$ vị trí.
:::

::: answer chk:kse-variational
1. Ở đây $\lambda = k$ và $r = l$ là hằng, nên $P_{ij} = \pi_i = \frac1k$. Độ đo Parry là độ đo Bernoulli của $k$ ký hiệu với các xác suất bằng nhau, và entropy của nó là $\log k$.
2. Mỗi độ đo bất biến có entropy $0$. Điều này phù hợp với @ex:kse-rotation.
3. Ta dùng nó cho giới hạn $\mu_{n_l}(C) \to \mu(C)$. Hội tụ yếu chỉ cho giới hạn này với các tập có biên là một tập có độ đo không.
:::

## Lời giải

::: solution exr:kse-dyadic
Ta có $H = \frac12 \cdot 1 + \frac14 \cdot 2 + 2 \cdot \frac18 \cdot 3 = 1.75$ bit. Trước hết hãy hỏi về ô có độ đo $\frac12$, rồi về ô có độ đo $\frac14$, rồi về một trong hai ô cuối. Số câu hỏi là $1, 2, 3, 3$ với các xác suất $\frac12, \frac14, \frac18, \frac18$. Trung bình là $1.75$. Không chiến lược nào làm tốt hơn, nhưng bài tập không yêu cầu chứng minh điều đó.
:::

::: solution exr:kse-permutation
Mỗi phân hoạch của $X$ có không quá $\lvert X \rvert$ ô. Vậy $H(\xi_0^{n-1}) \le \log \lvert X \rvert$ với mỗi $n$, và $\frac1n H(\xi_0^{n-1}) \to 0$.
:::

::: solution exr:kse-die
Theo @cor:kse-bernoulli entropy là $\log 6 = 1.7918$, hay $2.585$ bit. Một lần tung một đồng xu cân đối mang $1$ bit. Vậy $1000$ lần gieo mang lượng thông tin của khoảng $2585$ lần tung.
:::

::: solution exr:kse-largest
Theo phần 1 của @thm:kse-entropy-rules đó là các phân hoạch có $k$ ô với độ đo $\frac1k$, và entropy là $\log k$. Trong trường hợp thứ hai, cho các ô còn lại có các độ đo $\frac s2$ và $\frac{1 - s}{2}$. Gọi $\eta$ là phân hoạch thành ô có độ đo $\frac12$ và phần bù của nó. Theo quy tắc dây chuyền entropy là $H(\eta) + H(\xi \mid \eta) = \log 2 + \frac12 H(s, 1 - s)$. Số này lớn nhất với $s = \frac12$. Vậy các độ đo là $\frac12, \frac14, \frac14$, và entropy là $1.5$ bit.
:::

::: solution exr:kse-refines
Mọi số hạng của @eq:kse-conditional-sum kể cả dấu, tức $-\mu(A \cap B) \log \frac{\mu(A \cap B)}{\mu(B)}$, không nhỏ hơn $0$. Tổng bằng $0$ khi và chỉ khi mỗi số hạng bằng $0$. Vậy với mọi $A$ và $B$ có $\mu(B) > 0$, hoặc $\mu(A \cap B) = 0$, hoặc $\mu(A \cap B) = \mu(B)$. Tổng của $\mu(A \cap B)$ theo $A$ là $\mu(B)$. Vậy với mỗi $B$ như vậy có đúng một $A$ với $B \subseteq A$, sai khác một tập có độ đo không. Điều này nói rằng mỗi $A$ là một hợp của các ô $B$, sai khác các tập không.
:::

::: solution exr:kse-metric
Công thức này đối xứng. Theo @exr:kse-refines ta có $d(\xi, \eta) = 0$ khi và chỉ khi mỗi phân hoạch làm mịn phân hoạch kia, tức là khi và chỉ khi chúng bằng nhau sai khác các tập không. Với bất đẳng thức tam giác, hãy dùng @eq:kse-triangle với σ-đại số $\sigma(\zeta)$: ta có $H(\xi \mid \zeta) \le H(\eta \mid \zeta) + H(\xi \mid \eta)$. Đổi chỗ $\xi$ và $\zeta$, ta được $H(\zeta \mid \xi) \le H(\eta \mid \xi) + H(\zeta \mid \eta)$. Tổng là $d(\xi, \zeta) \le d(\xi, \eta) + d(\eta, \zeta)$.

Phần 3 của @prop:kse-rate cho $h_\mu(T, \xi) - h_\mu(T, \eta) \le H(\xi \mid \eta) \le d(\xi, \eta)$, và cho điều tương tự khi đổi chỗ $\xi$ và $\eta$.
:::

::: solution exr:kse-small-generator
Theo @thm:kse-kolmogorov-sinai và phần 1 của @prop:kse-rate ta có $h_\mu(T) = h_\mu(T, \xi) \le H(\xi) \le \log k$.

Giả sử $h_\mu(T) = \log k$. Số $h_\mu(T, \xi)$ là cận dưới đúng của các số $\frac1n H(\xi_0^{n-1})$. Vậy $H(\xi_0^{n-1}) \ge n \log k = \log k^n$ với mỗi $n$. Phân hoạch $\xi_0^{n-1}$ có không quá $k^n$ ô, nên theo phần 1 của @thm:kse-entropy-rules nó có $k^n$ ô với độ đo $k^{-n}$. Ngược lại, nếu mọi ô có độ đo $k^{-n}$, thì $H(\xi_0^{n-1}) = n \log k$ và $h_\mu(T, \xi) = \log k$.
:::

::: solution exr:kse-diagonal
Với một số nguyên $k \ge 2$, cho $S x = kx$ trên đường tròn, và gọi $\xi$ là phân hoạch thành $k$ khoảng $[\frac ik, \frac{i+1}k)$. Các ô của $\xi_0^{n-1}$ là $k^n$ khoảng có độ dài $k^{-n}$. Vậy $\xi$ là một phân hoạch sinh, và $h_m(S) = \lim \frac1n \log k^n = \log k$. Ánh xạ $T$ là tích của các ánh xạ với $k = 2$ và $k = 3$, và $m$ trên $\mathbb{T}^2$ là độ đo tích. Theo phần 3 của @prop:kse-rules ta có $h_m(T) = \log 2 + \log 3 = \log 6 = 1.7918$.
:::

::: solution exr:kse-markov-zero
Entropy là $\sum_i \pi_i H(P_{i1}, P_{i2})$ với $\pi_i > 0$. Nó bằng $0$ khi và chỉ khi cả hai hàng có entropy $0$, tức là khi mỗi hàng là $(1, 0)$ hoặc $(0, 1)$. Các hàng $(1, 0), (1, 0)$ có phân phối dừng $(1, 0)$, và phân phối này không dương; với các hàng $(0, 1), (0, 1)$ cũng vậy. Còn lại hai ma trận. Các hàng $(0, 1), (1, 0)$ có $\pi = (\frac12, \frac12)$. Hệ gồm hai dãy $0101\dots$ và $1010\dots$, và phép dịch đổi chỗ chúng. Các hàng $(1, 0), (0, 1)$ cho phép mỗi $\pi$ dương. Hệ gồm hai dãy hằng, và nó không ergodic.
:::

::: solution exr:kse-affine
Cho $\zeta$ là một phân hoạch hữu hạn. Vì $\phi$ lõm, ta có $\phi(\lambda(C)) \ge a \, \phi(\mu(C)) + (1 - a) \, \phi(\nu(C))$ với mỗi ô $C$. Vậy $H_\lambda(\zeta) \ge a H_\mu(\zeta) + (1 - a) H_\nu(\zeta)$. Ở phía kia, ta có $\lambda(C) \ge a\mu(C)$ và $\lambda(C) \ge (1 - a)\nu(C)$, và $-\log$ giảm. Vậy
$$ \phi(\lambda(C)) \le -a \mu(C) \log\big( a \mu(C) \big) - (1 - a) \nu(C) \log\big( (1 - a) \nu(C) \big) . $$
Cộng theo $C$, ta được $H_\lambda(\zeta) \le a H_\mu(\zeta) + (1 - a) H_\nu(\zeta) + H(a, 1 - a)$, và số hạng cuối không quá $\log 2$. Dùng cả hai bất đẳng thức cho $\zeta = \xi_0^{n-1}$, chia cho $n$ và cho $n \to \infty$. Ta được
$$ h_\lambda(T, \xi) = a \, h_\mu(T, \xi) + (1 - a) \, h_\nu(T, \xi) . $$
Vậy $h_\lambda(T) \le a \, h_\mu(T) + (1 - a) \, h_\nu(T)$. Với bất đẳng thức còn lại, cho $s < h_\mu(T)$ và $t < h_\nu(T)$. Chọn các phân hoạch hữu hạn $\xi_1$ và $\xi_2$ với $h_\mu(T, \xi_1) > s$ và $h_\nu(T, \xi_2) > t$. Phân hoạch mịn chung $\xi = \xi_1 \vee \xi_2$ làm mịn cả hai, nên $h_\lambda(T) \ge h_\lambda(T, \xi) \ge a s + (1 - a) t$. Điều này đúng với mọi $s$ và $t$ như vậy.
:::

::: solution exr:kse-zero
Theo phần 2 của @prop:kse-rate ta có $h_\mu(T, \xi) = H(\xi \mid \xi_1^\infty)$. Theo phần 5 của @thm:kse-entropy-rules số này bằng $0$ khi và chỉ khi mỗi ô của $\xi$ thuộc $\xi_1^\infty$, sai khác một tập có độ đo không.

Giả sử $h_\mu(T) = 0$, và cho $B \in \mathcal{B}$. Lấy $\xi = \{ B, X \setminus B \}$. Khi đó $B$ thuộc $\xi_1^\infty$, sai khác một tập có độ đo không. Các tập $T^{-1}C$ tạo thành σ-đại số $T^{-1}\mathcal{B}$. Nó chứa mọi tập $T^{-j}B$ với $j \ge 1$, nên nó chứa $\xi_1^\infty$. Do đó $B = T^{-1}C$, sai khác một tập có độ đo không. Vậy một hệ mất thông tin tại một bước nào đó, chẳng hạn ánh xạ nhân đôi, có entropy dương.
:::

::: solution exr:kse-not-continuous
Cho $\mu$ là độ đo Bernoulli của $(\frac12, \frac12)$. Theo @thm:uqe-periodic-dense có các điểm tuần hoàn mà các độ đo $\mu_j$ của chúng hội tụ yếu tới $\mu$. Hệ của $\mu_j$ là một hoán vị vòng quanh của một tập hữu hạn, nên $h_{\mu_j}(\sigma) = 0$ theo @exr:kse-permutation. Nhưng $h_\mu(\sigma) = \log 2$.

Với bất đẳng thức, cho $\mu_j \to \mu$ là một dãy hội tụ bất kỳ, và gọi $\xi$ là phân hoạch theo $x_0$. Các ô của $\xi_0^{n-1}$ là các tập trụ, và các hàm chỉ thị của chúng liên tục. Vậy $\mu_j(C) \to \mu(C)$ với mỗi ô, và $H_{\mu_j}(\xi_0^{n-1}) \to H_\mu(\xi_0^{n-1})$ với $n$ cố định. Vì $\xi$ là một phân hoạch sinh, ta có $h_{\mu_j}(\sigma) \le \frac1n H_{\mu_j}(\xi_0^{n-1})$. Vậy $\limsup_j h_{\mu_j}(\sigma) \le \frac1n H_\mu(\xi_0^{n-1})$ với mỗi $n$, và vế phải dần tới $h_\mu(\sigma)$. Khi qua giới hạn, entropy có thể nhảy lên, nhưng không thể nhảy xuống.
:::

::: solution exr:kse-skew
Bằng quy nạp ta có $T^j(x, y) = \big( x + j\alpha, \ y + jx + \tfrac{j(j-1)}{2}\alpha \big)$. Gọi $\xi$ là phân hoạch của $\mathbb{T}^2$ thành $N^2$ hình vuông. Điểm $T^j(x, y)$ nằm trên một cạnh của một hình vuông khi và chỉ khi $x + j\alpha$ hoặc $y + jx + \frac{j(j-1)}{2}\alpha$ là một bội của $\frac1N$. Trong hình vuông đơn vị, điều kiện thứ nhất cho không quá $N$ đoạn thẳng. Điều kiện thứ hai cho các đoạn của các đường thẳng có hệ số góc $-j$. Với $(x, y) \in [0, 1)^2$ số $y + jx$ nằm trong $[0, j + 1)$, nên có không quá $N(j + 1)$ đường thẳng như vậy. Với tất cả các $j < n$, tổng cộng có không quá
$$ L \le \sum_{j=0}^{n-1} N (j + 2) \le 2 N n^2 $$
đường thẳng. Tiếp theo, $L$ đường thẳng cắt mặt phẳng thành không quá $1 + L + \frac{L(L-1)}{2} \le 1 + L + L^2$ miền, vì số miền mà một đường thẳng mới thêm vào không quá số đường thẳng trước nó cộng một. Hình vuông đơn vị là lồi, nên giao của nó với một miền là liên thông. Trên giao này, không điểm $T^j(x, y)$ nào với $j < n$ đổi hình vuông của nó. Vậy $\xi_0^{n-1}$ có không quá $1 + L + L^2$ ô, sai khác các tập không, và
$$ \frac1n H(\xi_0^{n-1}) \le \frac1n \log(1 + 2Nn^2 + 4N^2n^4) \to 0 . $$
Với $N = 1, 2, 4, 8, \dots$, mỗi phân hoạch làm mịn phân hoạch trước nó, và cùng nhau chúng sinh ra các tập Borel. Theo phần 3 của @thm:kse-kolmogorov-sinai ta có $h_m(T) = 0$.
:::

::: solution exr:kse-typical
*Phần 1.* Theo @thm:kse-smb các hàm $-\frac1n \log \mu(\xi_0^{n-1}(x))$ hội tụ tới $h$ hầu khắp nơi, và do đó hội tụ theo độ đo. Với $n$ lớn, tập mà ở đó chúng lệch khỏi $h$ nhiều hơn $\varepsilon$ có độ đo nhỏ hơn $\varepsilon$. Hợp của các ô điển hình là phần bù của tập này. Gọi $M$ là số các ô điển hình. Mỗi ô có độ đo không nhỏ hơn $e^{-n(h + \varepsilon)}$, và cùng nhau chúng có độ đo không quá $1$. Vậy $M \le e^{n(h + \varepsilon)}$. Mỗi ô có độ đo không quá $e^{-n(h - \varepsilon)}$, và cùng nhau chúng có độ đo lớn hơn $1 - \varepsilon$. Vậy $M \ge (1 - \varepsilon) \, e^{n(h - \varepsilon)}$.

*Phần 2.* Lấy không quá $e^{n(h - 2\varepsilon)}$ ô. Các ô điển hình trong số đó cùng nhau có độ đo không quá $e^{n(h - 2\varepsilon)} e^{-n(h - \varepsilon)} = e^{-n\varepsilon}$. Các ô còn lại cùng nhau có độ đo nhỏ hơn $\varepsilon$, theo phần 1. Với $n$ lớn, tổng nhỏ hơn $2\varepsilon$.
:::

::: solution exr:kse-abramov
Gọi $\tau$ là thời gian quay lại $A$, và đặt $\tau_n(x) = \tau(x) + \tau(T_A x) + \dots + \tau(T_A^{n-1}x)$, thời điểm của lần quay lại thứ $n$. Hệ của $T_A$ và $\mu_A$ là ergodic (@exr:prc-induced-ergodic).

*Một phân hoạch biết được thời gian quay lại.* Cho $\alpha$ là một phân hoạch hữu hạn của $A$, và gọi $\beta$ là phân hoạch của $A$ thành các tập $B \cap \{ \tau = k \}$ với $B \in \alpha$ và $k \ge 1$. Ta chứng minh rằng $H_{\mu_A}(\beta) < \infty$. Đặt $p_k = \mu_A \{ \tau = k \}$. Vì $\log t \le t - 1$, ta có
$$ -\sum_k p_k \log p_k = \sum_k p_k \log \frac{2^{-k}}{p_k} + \sum_k p_k \, k \log 2 \le \sum_k (2^{-k} - p_k) + \log 2 \int \tau \, d\mu_A \le \frac{\log 2}{\mu(A)} $$
theo định lý Kac, trong đó các tổng chạy trên các $k$ với $p_k > 0$. Việc lấy phân hoạch mịn chung với $\alpha$ thêm không quá $\log \lvert \alpha \rvert$. Gọi $\bar\beta$ là phân hoạch của $X$ gồm các ô của $\beta$ và ô $X \setminus A$. Phân hoạch này cũng có entropy hữu hạn.

*Các từ trùng nhau.* Cho $x \in A$. Ta khẳng định rằng
$$ \bar\beta_0^{\tau_n(x) - 1}(x) \ \text{đối với } T \quad \text{là cùng một tập với} \quad \beta_0^{n-1}(x) \ \text{đối với } T_A . $$
Từ của $x$ đối với $T$, có độ dài $\tau_n(x)$, có các ô của $\beta$ tại các thời điểm $0, \tau_1(x), \dots, \tau_{n-1}(x)$ và có ô $X \setminus A$ tại mọi thời điểm khác. Nếu $y$ có cùng từ đối với $T$, thì $y$ thăm $A$ tại cùng các thời điểm, và tại các thời điểm này nó nằm trong cùng các ô của $\beta$. Vậy $y$ có cùng từ đối với $T_A$ có độ dài $n$. Ngược lại, cho $y$ có cùng từ đối với $T_A$ có độ dài $n$. Các ô của $\beta$ biết thời gian quay lại, nên $y$ quay lại tại cùng các thời điểm như $x$ cho đến thời điểm $\tau_n(x)$. Vậy hai từ đối với $T$ trùng nhau.

*Công thức cho một phân hoạch.* Áp dụng @thm:kse-smb cho $T_A$ và $\beta$, và cho $T$ và $\bar\beta$ dọc theo các độ dài $\tau_n(x) \to \infty$. Gọi $C_n$ là ô chung trong khẳng định trên. Với hầu mọi $x \in A$ ta có
$$ -\frac1n \log \mu_A(C_n) \to h_{\mu_A}(T_A, \beta) , \qquad -\frac{1}{\tau_n(x)} \log \mu(C_n) \to h_\mu(T, \bar\beta) . $$
Trên $A$ các độ đo $\mu$ và $\mu_A$ khác nhau một thừa số $\mu(A)$. Theo @thm:bkh-birkhoff cho $T_A$ và định lý Kac ta có $\frac{\tau_n(x)}{n} \to \frac{1}{\mu(A)}$. Vậy $h_{\mu_A}(T_A, \beta) = \frac{h_\mu(T, \bar\beta)}{\mu(A)}$.

*Mọi phân hoạch.* Không gian này là chuẩn, nên có các phân hoạch hữu hạn $\alpha_1, \alpha_2, \dots$ của $A$ sinh ra các tập Borel của $A$ sao cho $\alpha_{k+1}$ làm mịn $\alpha_k$. Gọi $\beta_k$ và $\bar\beta_k$ là các phân hoạch ứng với $\alpha_k$. Theo phần 3 của @thm:kse-kolmogorov-sinai ta có $h_{\mu_A}(T_A, \beta_k) \to h_{\mu_A}(T_A)$. Ta chứng minh rằng $h_\mu(T, \bar\beta_k) \to h_\mu(T)$. Gọi $\zeta_k$ là phân hoạch mịn chung của các $T^j \bar\beta_k$ với $\lvert j \rvert \le k$. Khi đó $\zeta_{k+1}$ làm mịn $\zeta_k$. Cùng nhau, các phân hoạch này sinh ra một σ-đại số chứa mọi tập $T^j E$, trong đó $E \subseteq A$ là một tập Borel và $j \in \mathbb{Z}$. Vì hệ là ergodic, các tập $T^j A$ với $j \ge 0$ phủ $X$, sai khác một tập có độ đo không. Vậy mỗi tập Borel $D$ là một hợp đếm được của các tập $D \cap T^j A = T^j(T^{-j}D \cap A)$, và các $\zeta_k$ sinh ra $\mathcal{B}$, sai khác các tập không. Như trong phần 2 của chứng minh của @thm:kse-kolmogorov-sinai, ta có $h_\mu(T, \zeta_k) = h_\mu(T, \bar\beta_k)$. Vậy giới hạn là $h_\mu(T)$, và công thức cho $\beta_k$ cho @eq:kse-abramov khi qua giới hạn.
:::

::: solution exr:kse-krieger
Viết $h = h_\mu(T, \eta)$, và gọi $l$ là số ô của $\eta$. Gọi $k$ ký hiệu là $0, 1, \dots, k - 1$. Ở đây $k \ge 2$, vì $\log k > h \ge 0$.

*Các lựa chọn.* Chọn $\delta < \frac14$ sao cho $H(2\delta, 1 - 2\delta) + 2\delta \log l < \varepsilon$. Chọn $m \ge 2$ và $\varepsilon' > 0$ với $h + \varepsilon' < (1 - \frac1m) \log k$. Độ dài $n$ được chọn cuối cùng, và nó lớn.

*Các từ mã.* Một từ mã có độ dài $n$. Nó bắt đầu bằng dấu mốc gồm $m$ số $0$, rồi đến một số $1$. Sau đó là $n - m - 1$ vị trí, được đánh số từ $1$. Tại các vị trí $m, 2m, 3m, \dots$ và tại vị trí cuối cùng có số $1$. Các vị trí khác là tự do. Có không ít hơn $(1 - \frac1m)(n - m - 1) - 1$ vị trí tự do. Vậy có không ít hơn $k^{(1 - \frac1m)(n - m - 1) - 1}$ từ mã. Với $n$ lớn, số này lớn hơn $e^{n(h + \varepsilon')}$, do cách chọn $m$ và $\varepsilon'$: các vị trí tự do đủ bù cho dấu mốc.

Xét một dãy ký hiệu gồm các từ mã rời nhau, với ký hiệu $1$ tại mọi vị trí ngoài các từ mã. Khi đó $m$ số $0$ liên tiếp chỉ xuất hiện tại chỗ bắt đầu của một từ mã. Thật vậy, một khối như vậy không chứa vị trí nào ngoài các từ mã. Nó cũng không kéo dài từ một từ mã sang từ mã tiếp theo, vì một từ mã kết thúc bằng $1$. Trong phần sau dấu mốc, bất kỳ $m$ vị trí liên tiếp nào cũng chứa một số $1$. Vậy dấu mốc chỉ xuất hiện tại chỗ bắt đầu của một từ mã.

*Các tên.* Lấy $n$ đủ lớn để, theo @cor:kse-typical với $\min(\varepsilon', \delta^2)$ thay cho $\varepsilon$, có không quá $e^{n(h + \varepsilon')}$ ô điển hình của $\eta_0^{n-1}$, và hợp $G$ của chúng có $\mu(X \setminus G) < \delta^2$. Gán cho mỗi ô điển hình một từ mã riêng.

*Tháp.* Theo @thm:prc-rokhlin có một tập $B$ sao cho $B, TB, \dots, T^{n-1}B$ rời nhau và phủ một tập có độ đo lớn hơn $1 - \delta$. Các tập $T^iB \setminus G$ với $0 \le i < n$ rời nhau, nên tổng các độ đo của chúng nhỏ hơn $\delta^2$. Chọn một $i$ với $\mu(T^iB \setminus G) \le \frac{\delta^2}{n}$, và đặt $F = T^iB$. Các tập $F, TF, \dots, T^{n-1}F$ là ảnh của các tập ban đầu qua $T^i$. Vậy chúng rời nhau, và chúng phủ một tập có cùng độ đo.

*Phân hoạch.* Với $x \in F \cap G$ và $0 \le j < n$, gán cho điểm $T^jx$ ký hiệu thứ $j$ của từ mã của ô $\eta_0^{n-1}(x)$, đánh số từ $0$. Gán ký hiệu $1$ cho mọi điểm khác. Gọi $\xi$ là phân hoạch theo ký hiệu này. Nó có $k$ ô, trong đó một số ô có thể rỗng.

*Đọc $\eta$ từ $\xi$.* Các ký hiệu của $\xi$ dọc theo một quỹ đạo tạo thành một dãy các từ mã rời nhau với $1$ ở ngoài chúng. Cho $y = T^jx$ với $x \in F \cap G$ và $0 \le j < n$. Hãy nhìn các ký hiệu của $y$ tại các thời điểm từ $-n$ đến $n$. Chỗ bắt đầu cuối cùng của một dấu mốc tại một thời điểm trong $(-n, 0]$ là thời điểm $-j$. Từ đó ta đọc từ mã, tìm được ô $\eta_0^{n-1}(x)$, và do đó tìm được ô của $T^jx = y$ trong $\eta$. Gọi $\eta'$ là phân hoạch mà quy tắc này cho, với câu trả lời là ô đầu tiên của $\eta$ ở nơi quy tắc không dùng được. Phân hoạch này chỉ phụ thuộc vào các ký hiệu tại các thời điểm từ $-n$ đến $n$. Vậy phân hoạch mịn chung của các $T^{-j}\xi$ với $\lvert j \rvert \le n$ làm mịn $\eta'$. Câu trả lời đúng trên các tập $T^j(F \cap G)$ với $0 \le j < n$. Vậy nó chỉ có thể sai trên một tập $E$ có độ đo không quá $\delta + n \cdot \frac{\delta^2}{n} \le 2\delta$.

*Entropy có điều kiện.* Đặt $\gamma = \{ E, X \setminus E \}$. Theo @thm:kse-entropy-rules ta có
$$ H(\eta \mid \eta') \le H(\gamma) + H(\eta \mid \gamma \vee \eta') \le H(2\delta, 1 - 2\delta) + 2\delta \log l < \varepsilon . $$
Trong bước thứ hai, ở ngoài $E$ ta biết $\eta$ từ $\eta'$, và trên $E$ phần 1 của các quy tắc cho không quá $\log l$. Hàm $H(t, 1 - t)$ tăng với $t \le \frac12$. Với $N = n$, đây là khẳng định thứ nhất, vì phân hoạch mịn hơn cho entropy có điều kiện nhỏ hơn.

*Kết luận.* Gọi $\xi'$ là phân hoạch mịn chung của các $T^{-j}\xi$ với $\lvert j \rvert \le N$. Theo phần 3 của @prop:kse-rate và @eq:kse-same-rate ta có
$$ h_\mu(T, \eta) \le h_\mu(T, \xi') + H(\eta \mid \xi') < h_\mu(T, \xi) + \varepsilon . $$
Định lý Krieger nói nhiều hơn: với một dãy các bước như vậy và các hiệu chỉnh ngày càng nhỏ, ta được một phân hoạch có $k$ ô là phân hoạch sinh hai phía [@krieger1970].
:::

::: solution exr:kse-text
Ta lấy ba chương đầu của *Alice's Adventures in Wonderland*, có $N = 29718$ ký hiệu gồm $26$ chữ cái và dấu cách. Các hàm `BlockEntropy` và `ReturnRate` trong `examples/N16/entropy/entropy.go` cho các giá trị sau đây theo bit. Các thời gian quay lại dùng $14859$ vị trí đầu tiên làm điểm bắt đầu, và cột cuối là tỉ lệ các điểm bắt đầu không có lần quay lại nào.

| $n$ | $\frac1n \widehat{H}_n$ | $\widehat{H}_n - \widehat{H}_{n-1}$ | trung bình của $\frac1n \log_2 R_n$ | không quay lại |
| --- | --- | --- | --- | --- |
| $1$ | $4.0459$ | $4.0459$ | $3.5472$ | $0$ |
| $2$ | $3.6273$ | $3.2087$ | $3.2391$ | $0.002$ |
| $3$ | $3.2137$ | $2.3865$ | $2.8561$ | $0.026$ |
| $4$ | $2.8286$ | $1.6734$ | $2.4617$ | $0.113$ |
| $6$ | $2.2115$ | $0.7984$ | $1.8448$ | $0.415$ |
| $8$ | $1.7705$ | $0.3472$ | $1.4417$ | $0.681$ |

*Vì sao hai ước lượng khác nhau.* Theo định lý Kac và bất đẳng thức Jensen, trung bình của $\log R_n$ trên một tập trụ $C$ không quá $-\log \mu(C)$. Vậy các thời gian quay lại nhắm tới một số nhỏ hơn $\frac1n H(\xi_0^{n-1})$, và các điểm bắt đầu không có lần quay lại bị bỏ ra ngoài. Đó là các điểm bắt đầu có từ hiếm và thời gian quay lại dài, nên trung bình còn nhỏ hơn nữa.

*Trường hợp $n = 8$.* Ta không tin số nào trong hai số. Trong mọi trường hợp ta có $\widehat{H}_8 \le \log_2 29718 = 14.86$ bit, và $\widehat{H}_8 = 14.16$ bit gần với số này. Vậy $\frac18 \widehat{H}_8$ đo độ dài của văn bản. Các thời gian quay lại làm mất hai phần ba các điểm bắt đầu. Với văn bản này, chỉ các giá trị với $n \le 3$ có ý nghĩa. Đó là các giá trị của $\frac1n H(\xi_0^{n-1})$, nên chúng cao hơn entropy: các chữ cái phụ thuộc vào nhiều hơn hai chữ cái đứng trước chúng.
:::

::: solution exr:kse-lean
```lean
import Mathlib.Analysis.SpecialFunctions.Log.NegMulLog
import Mathlib.Analysis.Convex.Jensen

theorem entropy_le_log {k : ℕ} (hk : 0 < k) (p : Fin k → ℝ)
    (h0 : ∀ i, 0 ≤ p i) (h1 : ∑ i, p i = 1) :
    ∑ i, Real.negMulLog (p i) ≤ Real.log k := by
  have hk' : (0 : ℝ) < k := by exact_mod_cast hk
  have h := Real.concaveOn_negMulLog.le_map_sum (t := Finset.univ)
    (w := fun _ => (1 : ℝ) / k) (p := p) (fun _ _ => by positivity)
    (by simp [hk'.ne']) (fun i _ => h0 i)
  simp only [smul_eq_mul, ← Finset.mul_sum, h1, mul_one] at h
  have e : Real.negMulLog (1 / (k : ℝ)) = 1 / k * Real.log k := by
    simp [Real.negMulLog, Real.log_inv]
  rw [e] at h
  exact le_of_mul_le_mul_left h (by positivity)
```

Chứng minh này là bất đẳng thức Jensen cho hàm lõm `Real.negMulLog` với các trọng số $\frac1k$, như trong phần 1 của @thm:kse-entropy-rules. Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
