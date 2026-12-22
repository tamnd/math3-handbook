---
title: Lời giải
source: content/P4-stochastic-processes/11-brownian-paths/solutions.md
source_hash: "3ac42375"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bpth-opening
1. Đó là phân phối của $\lvert Z \rvert$ với $Z \sim N(0, 1)$, vì $M(1) = \lvert B_1 - B_0 \rvert$.
2. Với $c = T$, số gia lớn nhất trên $h$ trong $[0, T]$ có phân phối của $\sqrt T \, M(h/T)$.
3. Nó chạy trên một tập thời điểm lớn hơn.
:::

::: answer chk:bpth-blumenthal
1. Biến cố $\{B_1 > 0\}$ có xác suất $\frac12$, nên theo @thm:bpth-blumenthal nó không thuộc $\mathcal{F}_{0+}$. Với các quỹ đạo liên tục, biến cố thứ hai thuộc $\mathcal{F}_{0+}$, vì quỹ đạo tính đến bất kỳ $\delta > 0$ nào cũng quyết định nó. Biến cố tương ứng cho $-B$ rời với nó và có cùng xác suất. Vậy xác suất không vượt quá $\frac12$, và theo định lý nó bằng $0$.
2. Các giá trị giữa những không điểm dần về $0$ khi $t \downarrow 0$. Nhiều không điểm gần $0$ và một quỹ đạo nhỏ hoàn toàn khớp với nhau.
3. Trên biến cố này, với một quỹ đạo liên tục ta có $B_1 = 0$, nên xác suất bằng $0$. Tương lai của $B$ sau thời điểm $1$, nhìn từ $B_1$, không chứa chính $B_1$. Vậy $\mathcal{F}_{1+}$ không độc lập với chính nó, và chẳng hạn $\{B_1 > 0\} \in \mathcal{F}_{1+}$ có xác suất $\frac12$.
:::

::: answer chk:bpth-modulus
1. Ta có $g(10^{-6}) = \sqrt{2 \cdot 10^{-6} \cdot 13.816} \approx 0.00526$, lớn khoảng $5.3$ lần so với $10^{-3}$.
2. Với một quỹ đạo như vậy, $M(h) / \sqrt h = (M(h)/g(h)) \sqrt{2 \log(1/h)} \to \infty$, nên $\lvert B_t - B_s \rvert \le C \lvert t - s \rvert^{1/2}$ sai với mọi $C$.
3. Bước 3 dùng tính độc lập. Bước 1 cộng các xác suất và chỉ cần phân phối của từng số gia. Bước 2 dùng tính liên tục để đi từ lưới sang mọi thời điểm, và Bước 4 dùng Bước 2.
:::

::: answer chk:bpth-lil
1. Ta có $\psi(10^6) \approx 2292$, còn độ lệch chuẩn là $1000$.
2. Nó chặn dưới $B_{q^{n-1}}$, nhờ cận trên cho $-B$.
3. Giới hạn thứ nhất bằng $0$, vì $\psi(t) / \sqrt{t \log t} \to 0$. Giới hạn thứ hai bằng $\infty$, vì $\psi(t) / \sqrt t \to \infty$.
:::

::: answer chk:bpth-nowhere
1. Đúng, hầu chắc chắn. Giá trị lớn nhất không đạt được tại $0$ hay $1$, theo phần đầu của chứng minh @prop:bpth-local-maxima. Nếu nó đạt được tại hai điểm trong $s < t$, hãy chọn các số hữu tỉ $a < s < b < c < t < d$ trong $[0, 1]$. Khi đó $M_{a,b} = M_{c,d}$, điều này hầu chắc chắn không xảy ra.
2. Cho $X \sim N(0, \sigma^2)$ và $Y$ độc lập. Khi đó $\mathbb{P}(X + Y = x)$ là trung bình của $\mathbb{P}(X = x - y)$ theo phân phối của $Y$, và mỗi xác suất này đều bằng $0$.
3. Giá trị nhỏ nhất của $B$ đạt được đúng một lần, theo câu trả lời thứ nhất áp dụng cho $-B$. Giá trị nhỏ nhất của $\lvert B \rvert$ là $0$, và theo @cor:bpth-zeros-near-zero nó đạt được tại vô hạn thời điểm.
:::

::: answer chk:bpth-increase
1. Không: ngay trước một cực tiểu địa phương ngặt, các giá trị lớn hơn. Với $f(t) = (t - 1)^3$, thời điểm $1$ là một điểm tăng, vì $f$ tăng.
2. Cũng bằng $1$, vì $-S$ có phân phối của $S$.
3. Nếu $S_1 > 0$, cả $k = 0$ và $k = 1$ đều là điểm tăng. Nếu $S_1 < 0$, không có điểm nào. Mỗi trường hợp có xác suất $\frac12$, nên trung bình bằng $1$.
:::

::: answer chk:bpth-zeros
1. Có. Theo @thm:bpth-lil, quỹ đạo nhận giá trị trên và dưới $1$ tại những thời điểm lớn tùy ý, và $\mathbb{P}(B_t = 1) = 0$ với mọi $t$.
2. Ta có $\frac1\pi \arctan 1 = \frac14$ và $\frac1\pi \arctan \sqrt 3 = \frac13$.
3. Có, nếu quỹ đạo cùng dấu tại hai đầu mút và chạm hoặc cắt $0$ ở giữa. Vậy mỗi số đếm không vượt quá số khoảng lưới có không điểm.
:::

::: answer chk:bpth-variation
1. Giới hạn bằng $\sqrt{2/\pi} \cdot 2 \approx 1.596$.
2. Tổng các bình phương không vượt quá số gia tuyệt đối lớn nhất nhân với tổng các số gia tuyệt đối. Thừa số thứ nhất dần về $0$ do tính liên tục. Nếu biến phân hữu hạn thì tổng các bình phương sẽ dần về $0$ chứ không phải về $t$.
3. Ta có $\mathbb{E}[L_n] = 0$, vì $\Delta_k$ có trung bình $0$ và độc lập với $B_{t_{k-1}}$. Còn $\mathbb{E}[R_n] = \mathbb{E}[L_n] + \sum_k \mathbb{E}[\Delta_k^2] = t$.
:::

## Bài tập

::: solution exr:bpth-time-change
1. Với $0 < s \le t$, hiệp phương sai là $st \min(\frac1s, \frac1t) = s = \min(s, t)$. Quỹ đạo của $W$ trên $[0, 1]$ chỉ phụ thuộc vào các giá trị $B_u$ với $u \ge 1$.
2. Cho $s \le t$. Hàm $t / (1 - t)$ tăng, nên hiệp phương sai là $(1 - s)(1 - t) \frac{s}{1 - s} = s (1 - t) = \min(s, t) - st$. Với $u = t/(1 - t)$ ta có $1 - t = 1/(1 + u)$, nên $X_t = B_u / (1 + u)$. Khi $t \uparrow 1$ thì $u \to \infty$, và $B_u / u \to 0$ hầu chắc chắn theo P3, @prop:brown-lln.
3. Với $s \le t$, hiệp phương sai là $e^{-(s + t)/2} e^s = e^{-(t - s)/2}$.
:::

::: solution exr:bpth-level-sets
1. Như trong chứng minh của @prop:bpth-zero-set, ánh xạ $(t, \omega) \mapsto B_t(\omega)$ đo được. Theo định lý Tonelli, kỳ vọng của độ đo là $\int_0^\infty \mathbb{P}(B_t = a) \, dt = 0$, vì hàm dưới dấu tích phân bằng $0$ khi $t > 0$.
2. Mật độ của $B_t$ không vượt quá $1/\sqrt{2 \pi t}$, nên $\mathbb{P}(\lvert B_t \rvert \le \varepsilon) \le 2\varepsilon / \sqrt{2 \pi t}$. Theo định lý Tonelli, kỳ vọng của độ đo không vượt quá $\frac{2 \varepsilon}{\sqrt{2\pi}} \int_0^1 t^{-1/2} \, dt = \frac{4 \varepsilon}{\sqrt{2\pi}}$.
:::

::: solution exr:bpth-absolute-increments
1. Các số gia có dạng $\sqrt{h_k} \, Z_k$ với các $Z_k \sim N(0, 1)$ độc lập. Ta có $\mathbb{E} \lvert Z_k \rvert = \sqrt{2/\pi}$ và $\operatorname{Var} \lvert Z_k \rvert = 1 - \frac2\pi$. Vậy tổng các trung bình là $\sqrt{2/\pi} \sum_k \sqrt{h_k}$ và tổng các phương sai là $(1 - \frac2\pi) \sum_k h_k = (1 - \frac2\pi) t$.
2. Theo bất đẳng thức Cauchy-Schwarz, $\sum_k \sqrt{h_k} \le \sqrt{n \sum_k h_k} = \sqrt{nt}$, và đẳng thức chỉ xảy ra khi các độ dài bằng nhau.
3. Trung bình là $\sqrt{2/\pi} \cdot 2^{10} \approx 817.0$, và độ lệch chuẩn là $\sqrt{1 - 2/\pi} \approx 0.603$.
:::

::: solution exr:bpth-germ-past
Đặt $W_t = B_{s+t} - B_s$ và $D = \mathbf{1}_A - \mathbb{P}(A \mid \mathcal{F}_s)$. Cho $C \in \mathcal{F}_s$ và $C' \in \sigma(W)$. Biến cố $A \cap C$ thuộc $\mathcal{F}_{s+}$, và theo @prop:bpth-markov nó độc lập với $C'$. Vậy
$$ \mathbb{P}(A \cap C \cap C') = \mathbb{P}(A \cap C) \, \mathbb{P}(C') = \mathbb{E}\big[\mathbb{P}(A \mid \mathcal{F}_s) \mathbf{1}_C\big] \, \mathbb{P}(C') = \mathbb{E}\big[\mathbb{P}(A \mid \mathcal{F}_s) \mathbf{1}_C \mathbf{1}_{C'}\big] , $$
và $\mathbb{E}[D \, \mathbf{1}_{C \cap C'}] = 0$. Các biến cố $C \cap C'$ tạo thành một π-hệ chứa $\Omega$ và sinh ra $\sigma(B_t : t \ge 0)$. Các biến cố $G$ với $\mathbb{E}[D \, \mathbf{1}_G] = 0$ tạo thành một λ-hệ, nên chúng chứa toàn bộ $\sigma(B_t : t \ge 0)$. Biến $D$ đo được đối với σ-đại số này, nên $D = 0$ hầu chắc chắn. Đặt $A' = \{\mathbb{P}(A \mid \mathcal{F}_s) = 1\} \in \mathcal{F}_s$. Hầu chắc chắn $\mathbf{1}_A = \mathbb{P}(A \mid \mathcal{F}_s) = \mathbf{1}_{A'}$.

Biến cố của @ex:bpth-instant có xác suất $1$, theo @cor:bpth-zeros-near-zero áp dụng cho $W$. Vậy có thể lấy $A' = \Omega$.
:::

::: solution exr:bpth-sqrt-crossings
1. Theo @ex:bpth-sqrt áp dụng cho $B$ và cho $-B$, hầu chắc chắn giới hạn trên của $B_t / \sqrt t$ khi $t \downarrow 0$ là $\infty$ và giới hạn dưới là $-\infty$. Cố định một quỹ đạo liên tục như vậy. Trên $(0, \varepsilon)$, hàm $B_t / \sqrt t$ liên tục, không bị chặn trên và không bị chặn dưới. Theo định lý giá trị trung gian, nó nhận mọi giá trị thực $c$.
2. Nếu $\alpha \ge \frac12$ thì $B_t / t^\alpha = t^{1/2 - \alpha} B_t / \sqrt t$, và thừa số đầu không nhỏ hơn $1$ khi $t \le 1$. Vậy các giới hạn vẫn là $\pm \infty$, và câu trả lời như cũ. Nếu $\alpha < \frac12$ thì $B_t / t^\alpha \to 0$ hầu chắc chắn theo @cor:bpth-local-lil. Vậy hầu chắc chắn phương trình có nghiệm trong mọi $(0, \varepsilon)$ chỉ khi $c = 0$.
:::

::: solution exr:bpth-add-function
1. Giả sử $B + f$ đơn điệu trên một khoảng $I = [a, b]$, $a < b$. Trên $I$, quỹ đạo là $B = (B + f) - f$, tức là một hàm đơn điệu trừ đi hiệu của hai hàm tăng. Mỗi hàm này có đạo hàm tại hầu hết mọi thời điểm (N6, @thm:ldiff-monotone), nên quỹ đạo có đạo hàm tại một thời điểm nào đó. Theo P3, @thm:brown-nowhere-differentiable, điều này có xác suất $0$.
2. Một khoảng có độ dài dương chứa một khoảng có các đầu mút hữu tỉ, nên chỉ cần xét một $I = [a, b]$ cố định. Gọi $A$ là biến cố $B_u + f(u)$ tăng trên các $u \in I$ hữu tỉ, và gọi $A'$ là biến cố tương tự cho bản sao độc lập $B'$. Trên $A \cap A'$, hiệu $B - B'$ là hiệu của hai hàm tăng trên các thời điểm hữu tỉ của $I$. Vậy các tổng số gia tuyệt đối của nó trên các phân hoạch gồm thời điểm hữu tỉ bị chặn, và do tính liên tục, biến phân của nó trên $I$ hữu hạn. Nhưng $(B - B') / \sqrt 2$ là một chuyển động Brown, và hầu chắc chắn nó có biến phân vô hạn trên $I$. Vậy $0 = \mathbb{P}(A \cap A') = \mathbb{P}(A)^2$. Trường hợp giảm chính là trường hợp tăng cho $-B$ và $-f$.
:::

::: solution exr:bpth-exceptional-set
1. Gọi $L_s(\omega)$ là giới hạn trên tại $s$. Do tính liên tục, nó là giới hạn theo $n$ của các cận trên đúng trên các $h \in (0, \frac1n)$ hữu tỉ. Mỗi thương đo được theo $(s, \omega)$, theo chứng minh của @prop:bpth-zero-set, và do đó $L$ cũng vậy. Theo định lý Tonelli, kỳ vọng của độ đo của $E$ là $\int_0^\infty \mathbb{P}(L_s \ne 1) \, ds = 0$. Tại mỗi cực đại địa phương $s$ ta có $L_s \le 0$, nên $E$ chứa các thời điểm cực đại địa phương, và các thời điểm này hầu chắc chắn trù mật theo @prop:bpth-local-maxima.
2. Giới hạn trên bằng $1$ hầu chắc chắn. Đặt $R_u = B_s - B_{s - u}$ với $u \le s$ và $R_u = B_u$ với $u > s$. Hai phần khớp nhau tại $u = s$ sai khác $B_0 = 0$, nên $R$ liên tục. Với $u \le s < v$, hiệp phương sai là $s - (s - u) = u$, và với $u, v \le s$ nó là $\min(u, v)$, như trong chứng minh của @prop:bpth-local-maxima. Vậy $R$ là một chuyển động Brown, và @cor:bpth-local-lil áp dụng cho nó tại thời điểm $0$.
:::

::: solution exr:bpth-p-variation
Với $t$ là một bội của $2^{-m}$ và $n \ge m$, tổng đã chuẩn hóa có $2^n t$ số hạng độc lập dạng $2^{-n} \lvert Z \rvert^p$. Trung bình của nó là $t \, \mathbb{E} \lvert Z \rvert^p$, và phương sai là $2^{-n} t \operatorname{Var} \lvert Z \rvert^p$. Theo bất đẳng thức Chebyshev và bổ đề Borel-Cantelli thứ nhất, nó dần về trung bình của nó hầu chắc chắn, với mọi $t$ nhị phân cùng một lúc. Vì $V^p_n(t)$ tăng theo $t$, giới hạn với mọi $t$ suy ra như trong @prop:bpth-infinite-variation.

Vậy $V^p_n(1)$ hành xử như $2^{n(1 - p/2)} \, \mathbb{E} \lvert Z \rvert^p$. Hầu chắc chắn nó dần ra $\infty$ khi $p < 2$, về $1$ khi $p = 2$, và về $0$ khi $p > 2$.
:::

::: solution exr:bpth-tail
1. Đặt $W_0 = 0$ và $W_t = t B_{1/t}$ với $t > 0$. Đây là một chuyển động Brown, và hầu chắc chắn $W_t \to 0$ khi $t \downarrow 0$. Bỏ khỏi $\Omega$ biến cố không đáng kể mà tại đó điều này sai. Với $t > 0$, các biến $B_u$, $u \ge t$, và $W_v$, $0 < v \le \frac1t$, xác định lẫn nhau. Vậy $\mathcal{T}$ là σ-đại số mầm $\mathcal{F}_{0+}$ của $W$, và @thm:bpth-blumenthal áp dụng được.
2. Cho $c > 0$. Biến cố $\{B_n > c \sqrt n \text{ với vô hạn } n\}$ thuộc $\mathcal{T}$. Xác suất của nó không nhỏ hơn $\limsup_n \mathbb{P}(B_n > c \sqrt n) = \mathbb{P}(Z > c) > 0$, nên bằng $1$. Lấy $c = 1, 2, \ldots$ Lý luận tương tự cho $-B$ cho các giá trị âm tại những thời điểm lớn tùy ý, và giữa các lần đổi dấu có các không điểm.
3. Có: với mỗi $t$, các số $n < t$ không ảnh hưởng. Theo lý luận của phần 2 với $c = 0$, xác suất bằng $1$.
:::

::: solution exr:bpth-modulus-intervals
1. Đặt $l = b - a$. Quá trình $W_u = l^{-1/2} (B_{a + lu} - B_a)$ là một chuyển động Brown, và $\omega_{a,b}(h) = \sqrt l \, \omega^W(h/l)$, trong đó $\omega^W$ ứng với $W$ trên $[0, 1]$. Theo @thm:bpth-levy-modulus, $\omega^W(h/l) / g(h/l) \to 1$ hầu chắc chắn. Ngoài ra $\sqrt l \, g(h/l) / g(h) = \sqrt{\log(l/h) / \log(1/h)} \to 1$.
2. Hầu chắc chắn phần 1 đúng với mọi số hữu tỉ $0 \le a < b$. Cho $0 \le a < b$ là các số thực. Chọn các số hữu tỉ $a' < b'$ trong $[a, b]$, và các số hữu tỉ $a'' < b''$ với $0 \le a'' \le a$ và $b'' \ge b$. Khi đó $\omega_{a',b'} \le \omega_{a,b} \le \omega_{a'',b''}$, và cả hai cận chia cho $g$ đều dần về $1$.
3. Không. Với $h$ cố định, các số gia trên $[kh, (k+1)h]$, $k = 0, 1, \ldots$, độc lập và có cùng một phân phối chuẩn, nên hầu chắc chắn chúng không bị chặn. Hầu chắc chắn cận trên đúng là vô hạn với mọi $h = \frac1n$.
:::

::: solution exr:bpth-lil-plane
1. Với một vectơ đơn vị $v$, quá trình $\langle v, B \rangle$ là Gauss với hiệp phương sai $\min(s, t)$ và có quỹ đạo liên tục, nên nó là một chuyển động Brown. Với $v = (1, 0, \ldots, 0)$, @thm:bpth-lil cho cận dưới, vì $\lvert B_t \rvert \ge B^1_t$. Với cận trên, cho $0 < \eta < 1$. Mặt cầu đơn vị compact, nên có một tập hữu hạn $F$ các vectơ đơn vị sao cho với mỗi vectơ đơn vị $x$ có một $v \in F$ với $\lvert x - v \rvert \le \eta$. Khi đó $\langle v, x \rangle = 1 - \frac12 \lvert x - v \rvert^2 \ge 1 - \frac12 \eta^2$. Vậy $\lvert B_t \rvert \le (1 - \frac12 \eta^2)^{-1} \max_{v \in F} \langle v, B_t \rangle$. Hầu chắc chắn luật đúng với hữu hạn $v \in F$ này, nên giới hạn trên không vượt quá $(1 - \frac12 \eta^2)^{-1}$. Lấy $\eta = \frac1k$, $k = 2, 3, \ldots$
2. Hầu chắc chắn phần 1 đúng, và khẳng định đúng với mọi $v$ trong một tập con đếm được trù mật của các vectơ đơn vị. Cho $u$ là một vectơ đơn vị và $v$ thuộc tập này với $\lvert u - v \rvert \le \eta$. Khi đó $\lvert \langle u, B_t \rangle - \langle v, B_t \rangle \rvert \le \eta \lvert B_t \rvert$, nên hai giới hạn trên sai khác nhau không quá $\eta$. Cho $\eta \to 0$.
:::

::: solution exr:bpth-distinct-maxima
1. Theo chứng minh của @prop:bpth-local-maxima, hầu chắc chắn $M_{a,b} \ne M_{c,d}$ với mọi số hữu tỉ $a < b < c < d$. Cho $s < t$ là các cực đại địa phương. Chọn các số hữu tỉ $a < s < b < c < t < d$ sao cho $B \le B_s$ trên $[a, b]$ và $B \le B_t$ trên $[c, d]$. Khi đó $B_s = M_{a,b} \ne M_{c,d} = B_t$.
2. Với các số hữu tỉ $0 < a < b$ ta có $M_{a,b} = B_a + (M_{a,b} - B_a)$, là tổng của hai biến độc lập. Biến thứ nhất có phân phối chuẩn, nên $\mathbb{P}(M_{a,b} = 0) = 0$. Hầu chắc chắn điều này đúng với mọi số hữu tỉ $0 < a < b$, và mỗi cực đại địa phương là một $M_{a,b}$ như vậy. Với các cực tiểu, ta lấy $-B$.
3. Nếu quỹ đạo không nhỏ hơn $0$ trong một lân cận của một không điểm $t > 0$, thì $t$ là một cực tiểu địa phương với giá trị $0$. Nếu nó không vượt quá $0$ ở đó, thì $t$ là một cực đại địa phương với giá trị $0$. Cả hai đều mâu thuẫn với phần 2.
:::

::: solution exr:bpth-dvoretzky1961
1. Do tính đối xứng, $u_n$ là xác suất để giá trị lớn nhất của $S_0, \ldots, S_n$ bằng $0$. Theo P3, @thm:brown-walk-reflection, xác suất đó là $\mathbb{P}(S_n = 0) + \mathbb{P}(S_n = 1)$. Với $n = 2m$, giá trị này là $\binom{2m}{m} 4^{-m}$. Với $n = 2m - 1$, nó là $\binom{2m-1}{m} 2^{-(2m-1)} = \binom{2m}{m} 4^{-m}$, nên $u_{2m-1} = u_{2m}$. Theo P1, @lem:markov-central-binomial, $\frac{1}{2 \sqrt m} \le u_{2m} \le \frac{1}{\sqrt{2m + 1}}$. Cả hai trường hợp đều thỏa các cận, và $u_0 = 1$ cũng vậy.
2. Với $n = 1$, hiệu của hai vế là $\frac14 (f(1) - f(-1)) (g(1) - g(-1)) \ge 0$. Với $n > 1$, cố định dấu cuối cùng. Theo quy nạp, $\mathbb{E}[fg \mid x_n] \ge \mathbb{E}[f \mid x_n] \, \mathbb{E}[g \mid x_n]$. Hai thừa số là các hàm tăng của $x_n$, và trường hợp $n = 1$ hoàn tất bước quy nạp. Các biến cố $\{S_j \ge 0 \text{ với } j \le l\}$ và $\{S_l - S_j \ge 0 \text{ với } j \le l\}$ tăng theo các bước. Cả hai đều có xác suất $u_l$, biến cố thứ hai có được bằng cách đọc các bước theo chiều ngược lại. Giao của chúng là biến cố đang xét.
3. Gọi $K$ là số điểm tăng của $S_0, \ldots, S_{2n}$. Như trong @lem:bpth-one-on-average, $k$ là một điểm tăng với xác suất $u_k u_{2n-k}$. Vậy
$$ \mathbb{E}[K] \le \sum_{k=0}^{2n} \frac{1}{\sqrt{(k+1)(2n-k+1)}} \le \frac{2}{\sqrt{n+1}} \sum_{k=0}^{n} \frac{1}{\sqrt{k+1}} \le 4 . $$
Gọi $F$ là điểm tăng đầu tiên, và cho $k \le n$. Biến cố $\{F = k\}$ nói rằng $S_i \le S_k$ với $i \le k$, rằng không có $i < k$ nào là điểm tăng của $S_0, \ldots, S_k$, và rằng $S_j \ge S_k$ với $j \ge k$. Hai điều kiện đầu xác định một biến cố $D_k$ của $k$ bước đầu tiên, và điều kiện cuối có xác suất $u_{2n-k}$. Cho $0 \le m \le n$. Giả sử $D_k$ xảy ra, bước ngẫu nhiên nằm giữa $S_k$ và $S_{k+m}$ từ $k$ đến $k + m$, và sau đó nằm tại hoặc trên $S_{k+m}$. Khi đó $F = k$ và $k + m$ là một điểm tăng. Theo phần 2, điều này có xác suất ít nhất là
$$ \mathbb{P}(D_k) \, u_m^2 \, u_{2n-k-m} \ge \mathbb{P}(D_k) \, u_m^2 \, u_{2n-k} = \mathbb{P}(F = k) \, u_m^2 . $$
Lấy tổng theo $k \le n$ và $m \le n$. Ta được $\mathbb{E}[K] \ge p_n \sum_{m=0}^{n} u_m^2 \ge \frac{p_n}{2} \sum_{m=0}^{n} \frac{1}{m+1} \ge \frac{p_n}{2} \log n$. Vậy $p_n \le 8 / \log n$.
4. Gọi $H$ là biến cố có một $t \in (0, \frac13]$ sao cho $B_u \le B_t$ với $u \in [0, t]$ và $B_v \ge B_t$ với $v \in [t, 1]$. Ta chứng minh rằng $H$ nằm trong một biến cố không đáng kể. Cho $n \ge 2$ và $r = \sqrt{5/(12 n)}$, và đặt $S_m = B_{T_m}/r$. Theo phép co giãn, $T_m$ có phân phối của $r^2$ nhân với tổng của $m$ bản sao độc lập của thời điểm thoát khỏi $(-1, 1)$, có trung bình $1$ theo P3, @prop:brown-exit. Theo luật số lớn, $T_n \to \frac{5}{12}$ và $T_{2n} \to \frac56$ theo xác suất khi $n \to \infty$. Vậy $T_n > \frac13$ và $T_{2n} < 1$ với xác suất dần về $1$.

Giả sử hai bất đẳng thức này và $H$ cùng xảy ra, và đặt $x = B_t / r$. Gọi $m$ là chỉ số cuối cùng với $T_m \le t$, nên $m < n$. Khi đó $S_j \le x$ với $j \le m$ và $S_j \ge x$ với $m < j \le 2n$. Đặc biệt $S_m \le x \le S_{m+1} = S_m + 1$. Nếu $x < S_m + 1$ thì các số nguyên $S_j$, $j \le m$, không vượt quá $S_m$, và các số sau đó không nhỏ hơn $x \ge S_m$. Vậy $m$ là một điểm tăng của $S_0, \ldots, S_{2n}$. Nếu $x = S_m + 1$ thì $m + 1$ là một điểm tăng. Trong cả hai trường hợp đều có một điểm tăng tại một chỉ số không vượt quá $n$. Vậy $H$ nằm trong một biến cố có xác suất không vượt quá $p_n + \mathbb{P}(T_n \le \frac13) + \mathbb{P}(T_{2n} \ge 1)$, đại lượng này dần về $0$.

Với các số hữu tỉ $0 \le q < q'$, phép dịch và phép co giãn chuyển điều này sang $[q, q']$: hầu chắc chắn không có $t \in (q, q + \frac13 (q' - q)]$ nào thỏa $B_u \le B_t$ trên $[q, t]$ và $B_v \ge B_t$ trên $[t, q']$. Nếu $t$ là một điểm tăng của quỹ đạo với $\varepsilon$, hãy chọn số hữu tỉ $q' \in (t, t + \varepsilon)$, rồi chọn số hữu tỉ $q \in (t - \varepsilon, t)$ đủ gần $t$ để $t - q \le \frac13 (q' - q)$. Đây là một thời điểm $t$ như vậy. Có đếm được các cặp $(q, q')$, nên hầu chắc chắn quỹ đạo không có điểm tăng nào.
:::

::: solution exr:bpth-levy1948
1. Đặt $x_n = \lambda \sqrt{2 n \log 2}$ và $q_n = 2 \, \mathbb{P}(Z \ge x_n)$. Với $n$ lớn, $N_n$ là tổng của $\lvert J \rvert 2^n$ biến chỉ thị độc lập có trung bình $q_n$. Theo @lem:bpth-tails, $2^{-n \lambda^2} / (\sqrt{2\pi} \, x_n) \le q_n \le 2^{-n \lambda^2}$. Vậy $\frac1n \log_2 \mathbb{E}[N_n] \to 1 - \lambda^2 > 0$. Phương sai của $N_n$ không vượt quá $\mathbb{E}[N_n]$, và bất đẳng thức Chebyshev cho $\mathbb{P}(\lvert N_n - \mathbb{E} N_n \rvert > \frac12 \mathbb{E} N_n) \le 4 / \mathbb{E}[N_n]$. Các số này có tổng hữu hạn. Vậy hầu chắc chắn $\frac12 \mathbb{E} N_n \le N_n \le \frac32 \mathbb{E} N_n$ với mọi $n$ đủ lớn, và từ đó suy ra giới hạn.
2. Hầu chắc chắn $N_n \to \infty$ với mọi $J$ nhị phân và mọi $\lambda = 1 - \frac1i$, $i = 2, 3, \ldots$ Cố định một quỹ đạo liên tục như vậy mà @thm:bpth-levy-modulus cũng đúng, và một khoảng mở $I \subseteq [0, 1]$. Gọi $J_1 \subseteq I$ là một khoảng nhị phân đóng trên đó $g(t'' - t')$ tăng theo $t'' - t'$. Khi đã có $J_i$, tồn tại một bước $[a_i, b_i] \subseteq J_i$ ở mức ít nhất $i$ với $\lvert B_{b_i} - B_{a_i} \rvert \ge (1 - \frac{1}{i+1}) g(b_i - a_i)$. Do tính liên tục, có một khoảng nhị phân đóng $J_{i+1} \subseteq [a_i, b_i)$ với $\lvert B_{b_i} - B_s \rvert \ge (1 - \frac2{i+1}) g(b_i - a_i)$ với mọi $s \in J_{i+1}$. Lấy $t$ thuộc mọi $J_i$ và đặt $h_i = b_i - t$. Khi đó $0 < h_i \le b_i - a_i \to 0$, và $\lvert B_{t + h_i} - B_t \rvert \ge (1 - \frac{2}{i+1}) g(h_i)$. Vậy giới hạn trên tại $t$ không nhỏ hơn $1$, và theo @thm:bpth-levy-modulus nó không vượt quá $1$. Mỗi khoảng mở chứa một $t$ như vậy, nên các thời điểm này trù mật.
3. Ở đây $g(h) / \sqrt{2 h \log \log(1/h)} = \sqrt{\log(1/h) / \log \log (1/h)} \to \infty$. Vậy tại các thời điểm này, $\lvert B_{t+h} - B_t \rvert / \sqrt{2 h \log \log(1/h)}$ không bị chặn, và luật của @cor:bpth-local-lil không đúng ở đó. Tập các thời điểm này hầu chắc chắn là một tập có độ đo không, theo lý luận của @exr:bpth-exceptional-set cho cả hai giới hạn.
:::

::: solution exr:bpth-compute
1. Với năm quỹ đạo của @fig:bpth-modulus, từ các hạt giống numpy $1$ đến $5$, một số thương là:

| hạt giống | $k = 4$ | $k = 8$ | $k = 12$ | $k = 16$ | $k = 20$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $1.041$ | $1.166$ | $1.047$ | $1.064$ | $0.957$ |
| $2$ | $1.248$ | $1.048$ | $1.019$ | $0.981$ | $1.063$ |
| $3$ | $0.950$ | $1.144$ | $1.187$ | $0.994$ | $1.066$ |
| $4$ | $1.424$ | $1.138$ | $1.115$ | $1.010$ | $0.876$ |
| $5$ | $1.324$ | $1.021$ | $0.968$ | $1.016$ | $0.915$ |

2. Với $k = 20$, giá trị lớn nhất được lấy trên $2^{20}$ bước độc lập, và $g(h)/\sqrt h = \sqrt{40 \log 2} = 5.2655$. Xác suất cần tìm là $1 - (1 - \mathbb{P}(\lvert Z \rvert > 5.2655))^{2^{20}} = 0.136$. Trong bảng, hai trong năm quỹ đạo vượt quá $1$.
:::

::: solution exr:bpth-lean
Khẳng định thứ nhất chính là bổ đề của Mathlib. Khẳng định thứ hai là trường hợp $c = \frac19$, khi đó $c^{-1/2} = 3$.

```lean
import Mathlib.Probability.BrownianMotion.Basic
open MeasureTheory ProbabilityTheory
open scoped NNReal

variable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}

example (B : ℝ≥0 → Ω → ℝ) (hB : IsBrownianReal B P) (c : ℝ≥0) (hc : c ≠ 0) :
    IsBrownianReal (fun t ω ↦ (√c)⁻¹ * B (c * t) ω) P :=
  hB.smul hc

example (B : ℝ≥0 → Ω → ℝ) (hB : IsBrownianReal B P) :
    IsBrownianReal (fun t ω ↦ 3 * B (t / 9) ω) P := by
  have h := hB.smul (c := 1 / 9) (by norm_num)
  have h3 : √((1 / 9 : ℝ≥0) : ℝ) = 3⁻¹ := by
    rw [Real.sqrt_eq_iff_mul_self_eq] <;> norm_num
  convert h using 4 with t ω
  · rw [h3, inv_inv]
  · rw [one_div, div_eq_inv_mul]
```
:::

::: solution exr:bpth-median
1. Đặt $q_n = \mathbb{P}(\lvert Z_1 \rvert > m_n)$. Khi đó $(1 - q_n)^n = \frac12$, nên $q_n = 1 - 2^{-1/n}$ và $n q_n \to \log 2$.
2. Ta có $m_n \to \infty$, và theo @lem:bpth-tails, $q_n = \sqrt{2/\pi} \; m_n^{-1} e^{-m_n^2/2} (1 + o(1))$. Lấy lôgarit trong phần 1: $\frac12 m_n^2 + \log m_n = \log n + O(1)$. Vậy $m_n^2 \sim 2 \log n$ và $\log m_n = \frac12 \log \log n + O(1)$. Thế điều này vào để được $m_n^2 = 2 \log n - \log \log n + O(1)$. Chia cho $2 \log n$ rồi lấy căn bậc hai.
3. Với $n = 2^{20}$ ta có $\log n = 13.863$ và $\log \log n = 2.629$, nên công thức bỏ số hạng cuối cho $0.953$. Thương chính xác là $0.944$. Hiệu $0.009$ nhỏ hơn $1 / \log n = 0.072$.
:::

::: solution exr:bpth-sparse-lil
1. Cho $\varepsilon > 0$. Theo @lem:bpth-tails, $\mathbb{P}(B_{t_n} > (1 + \varepsilon) \sqrt{2 t_n \log n}) \le n^{-(1 + \varepsilon)^2}$ với $n$ lớn. Bổ đề Borel-Cantelli thứ nhất cho thấy giới hạn trên hầu chắc chắn không vượt quá $1$, và điều tương tự đúng cho $-B$. Với cận dưới, đặt $D_n = B_{t_n} - B_{t_{n-1}}$. Các biến này độc lập với các phương sai $t_n (1 - \theta_n)$, trong đó $\theta_n = t_{n-1}/t_n = 2^{-2^{n-1}} \to 0$. Theo @lem:bpth-tails, $\mathbb{P}(D_n \ge \sqrt{2 (1 - \theta_n) t_n \log n}) \ge c / (n \sqrt{\log n})$ với một hằng số $c > 0$ và $n$ lớn. Tổng này vô hạn, nên hầu chắc chắn biến cố xảy ra vô hạn lần. Theo cận cho $-B$, hầu chắc chắn $B_{t_{n-1}} \ge -2 \sqrt{2 t_{n-1} \log n} = -2 \sqrt{\theta_n} \sqrt{2 t_n \log n}$ với $n$ lớn. Cộng hai bất đẳng thức lại.
2. Ta có $\log \log t_n = n \log 2 + \log \log 2$, nên $\sqrt{\log n / \log \log t_n} \to 0$. Theo phần 1 áp dụng cho $B$ và $-B$, thương dần về $0$ hầu chắc chắn. Định lý nói về mọi thời điểm lớn. Quỹ đạo đến gần $\psi(t)$ tại những thời điểm ngẫu nhiên nằm giữa các $t_n$, và hầu chắc chắn dãy thưa này bỏ lỡ chúng kể từ một $n$ nào đó.
:::
