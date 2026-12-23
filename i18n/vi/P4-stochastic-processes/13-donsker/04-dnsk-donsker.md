---
title: "Định lý Donsker"
source: content/P4-stochastic-processes/13-donsker/04-dnsk-donsker.md
source_hash: "6e5d2989"
translator: agent
reviewed_by: ""
---

Bây giờ cho $\xi_1, \xi_2, \ldots$ độc lập cùng phân phối với trung bình $0$ và phương sai $\sigma^2 \in (0, \infty)$, như trong @def:dnsk-rescaled-walk. Theo @prop:dnsk-fdd-tight, với $\widetilde{W}_n$ còn hai điều phải chứng minh: sự hội tụ tại hữu hạn thời điểm (@fig:dnsk-fdd cho thấy nó với hai thời điểm), và tính chặt.

## Hữu hạn thời điểm

::: lemma lem:dnsk-fdd (Sự hội tụ tại hữu hạn thời điểm) {lean="none: chứng minh cần định lý giới hạn trung tâm nhiều chiều với các số gia độc lập, mà Lean chưa có"}
1. Ta có $\max_{k \le n} \lvert \xi_k \rvert / (\sigma \sqrt n) \to 0$ theo xác suất.
2. Với $t_1, \ldots, t_m \in [0, 1]$ ta có $(\widetilde{W}_n(t_1), \ldots, \widetilde{W}_n(t_m)) \Rightarrow (B_{t_1}, \ldots, B_{t_m})$.
:::

::: proof
Chia các bước cho $\sigma$. Vậy ta có thể lấy $\sigma = 1$.

1. Với $\varepsilon > 0$, cận hợp cho
$$ \mathbb{P}\big(\max_{k \le n} \lvert \xi_k \rvert > \varepsilon \sqrt n\big) \le n \, \mathbb{P}(\lvert \xi_1 \rvert > \varepsilon \sqrt n) \le \frac{1}{\varepsilon^2} \, \mathbb{E}\big[\xi_1^2 ; \lvert \xi_1 \rvert > \varepsilon \sqrt n\big] , $$
và vế phải tiến tới $0$ theo định lý hội tụ bị trội, vì $\mathbb{E}[\xi_1^2] < \infty$.
2. Cho $0 = t_0 < t_1 < \cdots < t_m \le 1$. Xét trường hợp này là đủ, vì $\widetilde{W}_n(0) = 0$. Các số gia
$$ D_i = \frac{S_{\lfloor n t_i \rfloor} - S_{\lfloor n t_{i-1} \rfloor}}{\sqrt n} , \qquad i = 1, \ldots, m , $$
là các hàm của những khối bước rời nhau, nên chúng độc lập. Khối thứ $i$ có $k_i = \lfloor n t_i \rfloor - \lfloor n t_{i-1} \rfloor$ bước, và $k_i / n \to t_i - t_{i-1} > 0$. Theo định lý giới hạn trung tâm (@thm:chf-clt), tổng của khối chia cho $\sqrt{k_i}$ tiến tới $N(0, 1)$ theo phân phối. Nhân với $\sqrt{k_i / n}$. Theo bổ đề Slutsky (@thm:wconv-slutsky), $D_i \Rightarrow N(0, t_i - t_{i-1})$. Hàm đặc trưng của $(D_1, \ldots, D_m)$ là tích các hàm đặc trưng của các $D_i$. Nó hội tụ tới hàm đặc trưng của một vectơ gồm các biến chuẩn độc lập với các phương sai $t_i - t_{i-1}$. Vậy các vectơ hội tụ theo phân phối (@thm:chf-cramer-wold). Các tổng $D_1 + \cdots + D_i$ là một hàm liên tục của vectơ này, nên
$$ \frac{1}{\sqrt n} \big(S_{\lfloor n t_1 \rfloor}, \ldots, S_{\lfloor n t_m \rfloor}\big) \Rightarrow (B_{t_1}, \ldots, B_{t_m}) . $$
Thời điểm $t_i$ nằm trong khoảng $[\frac{k}{n}, \frac{k+1}{n}]$ với $k = \lfloor n t_i \rfloor$, và $\widetilde{W}_n$ tuyến tính ở đó. Vậy $\lvert \widetilde{W}_n(t_i) - S_{\lfloor n t_i \rfloor} / \sqrt n \rvert \le \max_{k \le n} \lvert \xi_k \rvert / \sqrt n$, và với $t_i = 1$ thì hiệu bằng $0$. Theo phần 1 và @lem:dnsk-close, các vectơ $(\widetilde{W}_n(t_i))_i$ có cùng giới hạn đó.
:::

::: figure fig:dnsk-fdd {fig=p4-dnsk-fdd width=1.0 panels=2}
Cặp $(\widetilde{W}_n(\frac12), \widetilde{W}_n(1))$ trong $500$ bước ngẫu nhiên mô phỏng với các bước $E - 1$, từ hạt giống numpy $8$, với $n = 4$ và $n = 400$. Các elip thuộc về $(B_{1/2}, B_1)$, cặp này nằm trong chúng với các xác suất $\frac12$ và $\frac{9}{10}$. Với $n = 4$ mọi điểm đều thỏa mãn $\widetilde{W}_n(\frac12) \ge -1$, và đám mây điểm có một góc.
:::

## Cực đại của một khối

Để có tính chặt, ta cần cực đại của $\lvert S_k \rvert$ trong một khối bước. Bất đẳng thức Kolmogorov (@thm:slaw-maximal) cho $\mathbb{P}(\max_{k \le n} \lvert S_k \rvert \ge L \sigma \sqrt n) \le L^{-2}$. Như thế là chưa đủ. Một khối có độ dài $\delta$ cần $L$ cỡ $\varepsilon / \sqrt\delta$, nên cận của nó cỡ $\delta / \varepsilon^2$, và tổng trên $\frac1\delta$ khối không tiến tới $0$. Bổ đề tiếp theo tốt hơn, vì nó dùng định lý giới hạn trung tâm ở cuối khối.

::: lemma lem:dnsk-maximal (Cực đại của một khối) {lean="none: bất đẳng thức cực đại cho bước ngẫu nhiên có một chứng minh dài mà Lean chưa có"}
Cho các bước có phương sai $1$.

1. Nếu $\lambda^2 \ge 2n$, thì $\mathbb{P}\big(\max_{k \le n} \lvert S_k \rvert \ge 2 \lambda\big) \le 2 \, \mathbb{P}(\lvert S_n \rvert \ge \lambda)$.
2. Ta có
$$ \lim_{L \to \infty} \limsup_{n \to \infty} L^2 \, \mathbb{P}\big(\max_{k \le n} \lvert S_k \rvert \ge L \sqrt n\big) = 0 . $$ {#eq:dnsk-maximal}
:::

::: proof
1. Gọi $A_k$ là biến cố rằng $k$ là chỉ số đầu tiên với $\lvert S_k \rvert \ge 2 \lambda$, với $1 \le k \le n$. Nếu $A_k$ xảy ra và $\lvert S_n - S_k \rvert \le \lambda$, thì $\lvert S_n \rvert \ge \lambda$. Biến cố $A_k$ phụ thuộc vào $k$ bước đầu, còn $S_n - S_k$ phụ thuộc vào các bước khác. Theo bất đẳng thức Chebyshev, $\mathbb{P}(\lvert S_n - S_k \rvert > \lambda) \le \frac{n - k}{\lambda^2} \le \frac12$. Vậy
$$ \mathbb{P}(\lvert S_n \rvert \ge \lambda) \ge \sum_{k=1}^n \mathbb{P}(A_k) \, \mathbb{P}(\lvert S_n - S_k \rvert \le \lambda) \ge \frac12 \sum_{k=1}^n \mathbb{P}(A_k) , $$
và tổng cuối cùng là xác suất ở vế trái của khẳng định.
2. Cho $L \ge \sqrt 8$ và dùng phần 1 với $\lambda = \frac12 L \sqrt n$. Cho $Z \sim N(0, 1)$. Theo định lý giới hạn trung tâm và bất đẳng thức Markov cho $Z^4$,
$$ \limsup_{n \to \infty} \mathbb{P}\big(\max_{k \le n} \lvert S_k \rvert \ge L \sqrt n\big) \le 2 \, \mathbb{P}\big(\lvert Z \rvert \ge \tfrac L2\big) \le \frac{2 \cdot 16 \cdot \mathbb{E}[Z^4]}{L^4} = \frac{96}{L^4} . $$
Vậy giới hạn trên trong khẳng định nhiều nhất là $96 / L^2$.
:::

Mỗi bước chỉ có mômen bậc hai, vậy mà ở giới hạn cực đại lại có đuôi của một biến chuẩn. Bản thân các bước không cần có mômen bậc bốn.

## Định lý

::: theorem thm:dnsk-donsker (Nguyên lý bất biến Donsker) {lean="none: chứng minh dựa vào tính chặt trong không gian hàm liên tục và sự hội tụ tại hữu hạn thời điểm, mà Lean chưa có"}
Cho $\xi_1, \xi_2, \ldots$ độc lập cùng phân phối với trung bình $0$ và phương sai $\sigma^2 \in (0, \infty)$, cho $\widetilde{W}_n$ là bước ngẫu nhiên co giãn, và cho $B$ là một chuyển động Brown. Khi đó
$$ \widetilde{W}_n \Rightarrow B \qquad \text{trên } C[0, 1] . $$
Đây là **nguyên lý bất biến Donsker**, còn được gọi là định lý giới hạn trung tâm phiếm hàm.
:::

::: proof
Cho $\sigma = 1$. Theo @lem:dnsk-fdd và @prop:dnsk-fdd-tight, chỉ cần chứng minh rằng các phân phối của $\widetilde{W}_n$ là chặt. Vì $\widetilde{W}_n(0) = 0$, theo @thm:dnsk-tightness chỉ cần chứng minh rằng chúng có môđun nhỏ đều.

Cho $\varepsilon > 0$, $0 < \delta \le 1$ và $n \ge \frac1\delta$, và đặt $m = \lceil n \delta \rceil$. Khi đó $n \delta \le m \le 2 n \delta$. Cắt $[0, 1]$ tại các thời điểm $\frac mn, \frac{2m}{n}, \ldots$ nhỏ hơn $1$. Các khối có độ dài $\frac mn \ge \delta$, có thể trừ khối cuối cùng, và có nhiều nhất $\frac1\delta + 1 \le \frac2\delta$ khối. Trên một khối, quỹ đạo tuyến tính giữa các thời điểm $\frac kn$. Vậy khoảng cách lớn nhất từ nó đến giá trị ở đầu khối đạt được tại một thời điểm như thế. Đặt $D_m = \max_{k \le m} \lvert S_k \rvert$. Khoảng cách đó ít nhất là $c$ với xác suất nhiều nhất $\mathbb{P}(D_m \ge c \sqrt n)$, và có dấu bằng với một khối đầy đủ. Theo @eq:dnsk-block-bound
$$ \mathbb{P}\big(\omega_{\widetilde{W}_n}(\delta) \ge \varepsilon\big) \le \frac2\delta \, \mathbb{P}\Big(D_m \ge \frac{\varepsilon \sqrt n}{3}\Big) \le \frac2\delta \, \mathbb{P}\big(D_m \ge L \sqrt m\big) , \qquad L = \frac{\varepsilon}{3 \sqrt{2 \delta}} , $$
vì $\sqrt n \ge \sqrt{m / (2 \delta)}$. Ở đây $\frac2\delta = \frac{36 L^2}{\varepsilon^2}$. Khi $n \to \infty$ thì cũng có $m \to \infty$, nên
$$ \limsup_{n \to \infty} \mathbb{P}\big(\omega_{\widetilde{W}_n}(\delta) \ge \varepsilon\big) \le \frac{36}{\varepsilon^2} \, \limsup_{m \to \infty} L^2 \, \mathbb{P}\big(D_m \ge L \sqrt m\big) . $$
Khi $\delta \to 0$ thì $L \to \infty$, và vế phải tiến tới $0$ theo phần 2 của @lem:dnsk-maximal.
:::

Điều này chứng minh @prop:brown-donsker. Trước đó @exr:bmc-chentsov1956 đã chứng minh nó dưới điều kiện mạnh hơn $\mathbb{E}[\xi_1^4] < \infty$, bằng các mômen của các số gia. Từ “bất biến” nói rằng giới hạn không đổi nếu ta thay đổi phân phối của các bước.

::: corollary cor:dnsk-functionals (Giới hạn của các phiếm hàm) {lean="none: chứng minh dựa vào nguyên lý bất biến Donsker, mà Lean chưa có"}
Cho $h : C[0, 1] \to \mathbb{R}$ là hàm Borel và liên tục tại $B$ hầu chắc chắn, tức là $\mathbb{P}(B \in D_h) = 0$. Khi đó $h(\widetilde{W}_n) \Rightarrow h(B)$, với mọi phân phối của các bước có trung bình $0$ và phương sai trong $(0, \infty)$.
:::

::: proof
Đây là định lý ánh xạ liên tục (@thm:wconv-mapping) kết hợp với @thm:dnsk-donsker.
:::

::: example ex:dnsk-integral (Diện tích dưới một bước ngẫu nhiên)
Phiếm hàm $x \mapsto \int_0^1 x(t) \, dt$ liên tục. Vậy $\int_0^1 \widetilde{W}_n(t) \, dt \Rightarrow \int_0^1 B_t \, dt$. Giới hạn này là giới hạn của các tổng của những biến có phân phối chuẩn đồng thời, nên nó có phân phối chuẩn. Trung bình của nó là $0$ và phương sai của nó là $\int_0^1 \int_0^1 \min(s, t) \, ds \, dt = \frac13$. Theo công thức hình thang, tích phân ở vế trái là
$$ \frac{1}{\sigma n^{3/2}} \Big( S_1 + S_2 + \cdots + S_{n-1} + \tfrac12 S_n \Big) , $$
nên $n^{-3/2} (S_1 + \cdots + S_n) \Rightarrow N(0, \frac{\sigma^2}{3})$, vì $S_n / n^{3/2} \to 0$ theo xác suất.
:::

::: pitfall pit:dnsk-one-time (Hội tụ tại mỗi thời điểm là chưa đủ)
Định lý giới hạn trung tâm cho $\widetilde{W}_n(t) \Rightarrow B_t$ với mỗi $t$. Phân phối giới hạn của cực đại không suy ra được từ điều này. Chứng minh cần môđun với mọi $n$ cùng một lúc, và môđun này đến từ @lem:dnsk-maximal. Phương sai phải hữu hạn: với các bước có $\mathbb{E}[\xi_1^2] = \infty$, bước lớn nhất không nhất thiết nhỏ so với $\sqrt n$.
:::

::: check chk:dnsk-donsker
1. Phần nào của chứng minh không còn đúng nếu ta dùng bất đẳng thức Kolmogorov thay cho @lem:dnsk-maximal?
2. Phân phối giới hạn của $\widetilde{W}_n(1) - 2 \widetilde{W}_n(\frac12)$ là gì?
3. Cho các $\xi_k$ độc lập cùng phân phối với trung bình $m$ và phương sai $1$. Đường gấp khúc qua các điểm $(S_k - km) / \sqrt n$ tại các thời điểm $\frac kn$ hội tụ theo phân phối tới quá trình nào?
:::
