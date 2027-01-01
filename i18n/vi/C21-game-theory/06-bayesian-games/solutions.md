---
title: "Lời giải"
source: content/C21-game-theory/06-bayesian-games/solutions.md
source_hash: "a7b091c8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bayg-opening
1. Giá đặt $v/2 = 0.3$, với lợi ích kỳ vọng $(0.6 - 0.3) \cdot 0.6 = 0.18$.
2. Cô trả giá trị kia $v_2$ khi $v_2 < v$, nên trung bình là $\int_0^v t \, dt = v^2/2$.
3. Không. Bây giờ giá đặt $b \le \frac12$ thắng với xác suất $(2b)^2$, và $(v - b) \cdot 4b^2$ đạt cực đại tại $b = 2v/3$.
:::

::: answer chk:bayg-games
1. Có. Khi đối đầu với $T$, kiểu $x$ vẫn thích $L$ hơn và kiểu $y$ thích $R$ hơn, nên $r = \frac34 > \frac13$, và $T$ vẫn là phản ứng tốt nhất của người chơi $1$.
2. Dạng tác nhân có ba người chơi: người chơi $1$ và hai kiểu của người chơi $2$. Trong dạng tiên nghiệm, người chơi $1$ có $2$ chiến lược thuần và người chơi $2$ có $2^2 = 4$.
3. $\bar q_2 = \frac12(\frac{11}{6} + \frac56) = \frac43$, nên hãng $1$ nhận $\frac43 (4 - \frac43 - \frac43) = \frac{16}{9}$.
:::

::: answer chk:bayg-knowledge
1. $K_1(\{1, \dots, 6\}) = \{1, \dots, 6\}$, $K_2(\{7, 8\}) = \{7, 8\}$ và $K_1(\{7, 8\}) = \varnothing$.
2. Có: $\mathcal{M}(8) = \{7, 8, 9\}$ nằm trong biến cố đó. Biến cố $\{7, 8\}$ không là tri thức chung tại $8$, vì $\mathcal{M}(8) \not\subseteq \{7, 8\}$; thật vậy, người chơi $1$ không biết nó.
3. Cả hai hậu nghiệm đều bằng $0$ trên $\mathcal{M}(7) = \{7, 8, 9\}$, nên chúng là tri thức chung và bằng nhau, như định lý nói: $\mathbb{P}(E \mid \{7, 8, 9\}) = 0$.
:::

::: answer chk:bayg-second-price
1. Người đấu giá $2$, với giá đặt $0.7$, thắng và trả $0.5$.
2. Cô thắng với xác suất $v$ và trả trung bình $v^2/2$, nên cô nhận $v \cdot v - v^2/2 = v^2/2$.
3. Khi đối đầu với $c \in (0.6, 0.8)$, cô thắng và trả nhiều hơn giá trị của mình, và khi đối đầu với $c = 0.8$, cô hòa và bị lỗ tính theo kỳ vọng; giá đặt $0.6$ nhận $0$ trong các trường hợp này. Với mọi $c$ khác, hai giá đặt cho cùng một lợi ích.
:::

::: answer chk:bayg-first-price
1. $\beta(0.9) = \frac23 \cdot 0.9 = 0.6$.
2. $G(\frac12) = F(\frac12) = \frac12(\frac12 + \frac14) = \frac38$.
3. Giá đặt $v$ cho lợi ích $0$, trong khi một giá đặt $\beta(w)$ với $0 < w < v$ thắng với xác suất $G(w) > 0$ và cho một lợi ích dương. Vậy giá đặt tốt nhất không phải là $v$; trong công thức, $\beta(v)$ là trung bình của $Y_i$ ở dưới $v$.
:::

::: answer chk:bayg-purification
1. $c_1 = \frac{6}{17}$, $c_2 = \frac{10}{17}$, $p = \frac{11}{17}$ và $q = \frac{7}{17}$.
2. $H$, vì $0.9 > c_1 = \frac{780}{1601} \approx 0.487$.
3. Khi đó $\varphi \circ \psi$ không tăng, nên $p - \varphi(\psi(p))$ tăng ngặt và có nhiều nhất một không điểm. Nếu cả hai hàm đều không giảm, hàm hợp sẽ không giảm và có thể gặp đường chéo nhiều lần, như các phản ứng tốt nhất của một trò chơi phối hợp.
:::

::: answer chk:bayg-global-games
1. $(I, I)$, vì $0.7^2 = 0.49 > 0.09 = 0.3^2$.
2. Người chơi kia đầu tư khi $x_j > \frac12$, và khi biết $x$, $x_j$ có phân phối $N(0.6, 0.02)$. Vậy xác suất là $1 - \Phi\bigl(\frac{0.5 - 0.6}{0.1\sqrt2}\bigr) = \Phi(1/\sqrt2) \approx 0.760$.
3. Các chiến lược trong $S^m$ không nhất thiết là các chiến lược ngưỡng, nên phần lợi thêm khi đối đầu với chúng không được cho bởi $h$. Phần 4 của bổ đề chặn phần lợi thêm khi đối đầu với mọi chiến lược đầu tư ở trên $k$ bằng phần lợi thêm khi đối đầu với ngưỡng $k$.
:::

::: answer chk:bayg-signaling
1. Kiểu $1$ nhận $1 - 0 = 1$, và kiểu $2$ nhận $2 - \frac34 = \frac54$.
2. Không. Kiểu $1$ sẽ nhận $\frac32 - \frac34 = \frac34$, nhưng tại $e = 0$, cô nhận ít nhất $1$.
3. $w = 1 + \frac14 = \frac54$, theo @eq:bayg-spence-wage.
:::

::: answer chk:bayg-next
1. Kết quả về sự tồn tại, @prop:bayg-existence. Chương này đã tìm bằng tay các cân bằng với vô hạn kiểu trong các cuộc đấu giá của @sec:bayg-second-price và @sec:bayg-first-price, trong trò chơi với các cú sốc của @sec:bayg-purification và trong trò chơi toàn cục của @sec:bayg-global-games.
2. Tiên nghiệm chung.
:::

## Bài tập

::: solution exr:bayg-two-types-exercise
Mỗi kiểu của người chơi $2$ có một hành động trội ngặt, nên theo @prop:bayg-interim, mọi kiểu có xác suất dương đều chơi hành động đó: $t_1$ chơi $L$ và $t_2$ chơi $R$. Cho $0 < p < 1$. Khi đó người chơi $2$ chơi $L$ với xác suất toàn phần $p$, và người chơi $1$ nhận $2p$ từ $T$ và $1 - p$ từ $B$. Vậy các cân bằng là ($T$; $L$, $R$) khi $p > \frac13$, ($B$; $L$, $R$) khi $p < \frac13$, và ($\alpha T + (1 - \alpha) B$; $L$, $R$) với mọi $\alpha \in [0, 1]$ khi $p = \frac13$. Nếu $p = 0$, kiểu $t_1$ có xác suất $0$ và có thể chơi bất cứ gì, và người chơi $1$ chơi $B$. Nếu $p = 1$, kiểu $t_2$ có thể chơi bất cứ gì, và người chơi $1$ chơi $T$.
:::

::: solution exr:bayg-knowledge-six
Chuỗi $1, 2, 3, 4, 5, 6$ đi luân phiên qua các ô $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$, $\{4, 5\}$, $\{5, 6\}$, nên phân hoạch thô chung chỉ có một lớp là $\Omega$. Tiếp theo, $K_1(E) = E$ và $K_2(E) = \{1, 2, 3\}$, nên $K(E) = \{1, 2, 3\}$. Khi đó $K_1(\{1, 2, 3\}) = \{1, 2\}$ và $K_2(\{1, 2, 3\}) = \{1, 2, 3\}$, nên $K^2(E) = \{1, 2\}$. Khi đó $K_1(\{1, 2\}) = \{1, 2\}$ và $K_2(\{1, 2\}) = \{1\}$, nên $K^3(E) = \{1\}$. Cuối cùng $K_1(\{1\}) = \varnothing$, nên $K^4(E) = \varnothing$. Tại trạng thái $1$, ba mức đúng: cả hai đều biết $E$, cả hai đều biết rằng cả hai đều biết nó, và cả hai đều biết điều đó. Mức thứ tư sai, và $E$ không là tri thức chung tại $1$, vì $\mathcal{M}(1) = \Omega \not\subseteq E$.
:::

::: solution exr:bayg-second-price-three
Ở đây $G(t) = t^2$. Giá trị $v$ thắng với xác suất $v^2$ và trả trung bình $\int_0^v t \cdot 2t \, dt = \frac23 v^3$ theo @eq:bayg-second-price-payment, nên cô nhận $v^3 - \frac23 v^3 = \frac13 v^3$. Doanh thu là $3 \int_0^1 \frac23 v^3 \, dv = \frac12$, bằng $(n - 1)/(n + 1)$ với $n = 3$.
:::

::: solution exr:bayg-first-price-four
Theo @ex:bayg-first-price-uniform, $\beta(v) = \frac34 v$, nên giá trị $0.6$ đặt $0.45$. Giá trị $v$ thắng với xác suất $v^3$, nên cô trả trung bình $\frac34 v \cdot v^3 = \frac34 v^4$. Doanh thu là $4 \int_0^1 \frac34 v^4 \, dv = \frac35$. Trong đấu giá giá thứ hai, cô trả trung bình $\int_0^v t \cdot 3t^2 \, dt = \frac34 v^4$, như nhau, như phần 3 của @thm:bayg-first-price nói.
:::

::: solution exr:bayg-purified-symmetric
Với $\theta_1$ phân phối đều trên $[-1, 1]$, $\mathbb{P}(\theta_1 > x) = \operatorname{cl}((1 - x)/2)$. Như trong chứng minh của @prop:bayg-purified-pennies, trong mọi cân bằng $p = \varphi(q)$ và $q = \psi(p)$ với
$$ \varphi(q) = \operatorname{cl}\Bigl(\frac12 - \frac{1 - 2q}{\varepsilon}\Bigr), \qquad \psi(p) = \operatorname{cl}\Bigl(\frac12 - \frac{2p - 1}{\varepsilon}\Bigr) , $$
và các chiến lược là các chiến lược ngưỡng, sai khác các kiểu có xác suất $0$. Một lần nữa $\varphi$ không giảm và $\psi$ không tăng, nên có nhiều nhất một nghiệm. Và $p = q = \frac12$ là một nghiệm: $\varphi(\frac12) = \psi(\frac12) = \frac12$. Các ngưỡng bằng $0$ với cả hai người chơi.
:::

::: solution exr:bayg-muddy-children
Một trạng thái là $\omega \in \{0, 1\}^3$, với $\omega_i = 1$ khi đứa trẻ $i$ có bùn. Đứa trẻ $i$ thấy những đứa khác, nên ô của em tại $\omega$ là $\{\omega, \omega^i\}$, trong đó $\omega^i$ khác $\omega$ chỉ ở tọa độ $i$. Cho $|\omega|$ là số đứa trẻ có bùn. Câu nói của người cha loại bỏ trạng thái $000$.

Ta chứng minh bằng quy nạp theo $r \ge 1$: khi bắt đầu vòng $r$, các trạng thái còn lại là các trạng thái có $|\omega| \ge r$. Điều này đúng với $r = 1$. Ở vòng $r$, tại một trạng thái còn lại $\omega$, một đứa trẻ $i$ có $\omega_i = 1$ biết về trán của mình khi và chỉ khi $\omega^i$ không còn lại, tức là $|\omega| - 1 < r$, vậy khi và chỉ khi $|\omega| = r$. Một đứa trẻ có $\omega_i = 0$ không bao giờ biết, vì $\omega^i$ có $|\omega| + 1 \ge r$ đứa trẻ có bùn và còn lại. Vậy tại các trạng thái có $|\omega| > r$, mọi đứa trẻ đều trả lời "không", và tại các trạng thái có $|\omega| = r$, những đứa trẻ có bùn trả lời "có". Nếu trạng thái thật có $|\omega| = k > r$, các câu trả lời công khai đều là "không", và chúng loại bỏ các trạng thái có $|\omega| = r$, điều này chứng minh bước quy nạp. Do đó, tại trạng thái thật có $|\omega| = k$, các vòng $1, \dots, k - 1$ chỉ mang lại "không", và ở vòng $k$ những đứa trẻ có bùn trả lời "có".

Nếu người cha không nói, trạng thái $000$ vẫn còn. Khi đó ở vòng $1$, tại mọi trạng thái, ô của mỗi đứa trẻ có hai trạng thái, mỗi trạng thái ứng với một giá trị của tọa độ của chính em, nên tại mọi trạng thái mọi đứa trẻ đều trả lời "không". Những câu trả lời như vậy không loại bỏ gì, và điều tương tự xảy ra ở mọi vòng: không ai bao giờ biết. Khi $k \ge 2$, người cha không nói cho các đứa trẻ điều gì mà mỗi em chưa thấy, nhưng ông biến nó thành tri thức chung.
:::

::: solution exr:bayg-no-common-prior
(a) Mỗi phân hoạch chỉ có một ô là $\Omega$, nên phân hoạch thô chung là $\Omega$, và các hậu nghiệm $\frac13$ và $\frac23$ là hằng số, do đó là tri thức chung. Cho người chơi $1$ nhận $1$ từ người chơi $2$ nếu $\omega = b$ và trả $1$ nếu $\omega = a$. Người chơi $1$ kỳ vọng $\frac23 - \frac13 = \frac13$, và người chơi $2$ cũng kỳ vọng $\frac23 - \frac13 = \frac13$. Cả hai đều chấp nhận, và điều này là tri thức chung. Giả thiết không thỏa mãn là tiên nghiệm chung: hai người chơi dùng các phân phối khác nhau trên $\Omega$.

(b) Viết $p_{jk} = p(x_j, y_k)$. Các niềm tin của người chơi $1$ cho $p_{11} = p_{12}$ và $p_{21} = p_{22}$. Kiểu $y_1$ cho $p_{11} = p_{21}$, và kiểu $y_2$ cho $p_{12} / (p_{12} + p_{22}) = \frac13$, nên $p_{22} = 2 p_{12}$. Khi đó $p_{12} = p_{11} = p_{21} = p_{22} = 2 p_{12}$, nên $p_{12} = 0$ và cả bốn số đều bằng không, điều này không thể xảy ra.
:::

::: solution exr:bayg-all-pay
Cho người đấu giá kia đặt $v_2^2/2$. Một giá đặt $b = w^2/2$ với $w \in [0, 1]$ thắng với xác suất $w$, vì các trường hợp hòa có xác suất $0$, và giá đặt được trả trong mọi trường hợp. Vậy giá trị $v$ nhận $v w - w^2/2$, đạt cực đại tại $w = v$. Một giá đặt $b > \frac12$ chắc chắn thắng và cho $v - b < v - \frac12$, là lợi ích của $w = 1$. Vậy $v^2/2$ là một giá đặt tốt nhất. Giá trị $v$ trả $v^2/2 = \int_0^v t \, dt$, cùng khoản trả trung bình như trong hai cuộc đấu giá kia, và doanh thu là $2 \int_0^1 \frac{v^2}{2} \, dv = \frac13$.
:::

::: solution exr:bayg-first-price-reserve
Hàm $\beta$ có $\beta(r) = r$ và $\beta'(v) = (v^2 - r^2)/(2v^2) > 0$ với $v > r$, nên nó tăng từ $r$ đến $(1 + r^2)/2$. Cho người đấu giá kia theo chiến lược này, và cho $v \ge r$. Một giá đặt $\beta(w)$ với $w \in [r, 1]$ thắng người đấu giá kia khi và chỉ khi giá trị của người đó nhỏ hơn $w$: nếu giá trị đó nhỏ hơn $r$ thì người đó không đặt giá, và nếu nó nằm trong $[r, w)$ thì người đó đặt thấp hơn. Vậy giá đặt thắng với xác suất $w$ và cho
$$ \bigl(v - \beta(w)\bigr) w = v w - \frac{w^2 + r^2}{2} , $$
một hàm lõm của $w$ đạt cực đại tại $w = v$, tại đó nó bằng $(v^2 - r^2)/2 \ge 0$. Các giá đặt trên $\beta(1)$ tệ hơn $\beta(1)$, và các giá đặt dưới $r$ hoặc việc không đặt giá cho $0$. Vậy $\beta(v)$ là tốt nhất với $v \ge r$. Với $v < r$, mọi giá đặt được chấp nhận đều ít nhất bằng $r > v$, nên một lần thắng gây ra một khoản lỗ, và không đặt giá là tốt nhất.

Khoản trả trung bình của một người đấu giá là $\int_r^1 \beta(v) \, v \, dv = \int_r^1 \frac{v^2 + r^2}{2} \, dv = \frac12 \bigl(\frac{1 - r^3}{3} + r^2 (1 - r)\bigr)$. Hai lần số này là $\frac13 + r^2 - \frac43 r^3$. Đạo hàm $2r - 4r^2$ của nó chỉ bằng không trong $(0, 1)$ tại $r = \frac12$, tại đó đạo hàm cấp hai $2 - 8r$ âm. Vậy $r = \frac12$ là tốt nhất, với doanh thu $\frac13 + \frac14 - \frac16 = \frac{5}{12} > \frac13$.
:::

::: solution exr:bayg-cournot-linear
Theo phần 1 của @prop:sgam-cournot với $b = 1$, kiểu $c$ của hãng $2$ đáp lại $q_1$ bằng $q_2(c) = (a - c - q_1)/2$, nên $\bar q_2 = (a - \bar c - q_1)/2$. Hãng $1$ làm cực đại $q_1 (a - c_1 - q_1 - \bar q_2)$, nên $q_1 = (a - c_1 - \bar q_2)/2$. Thay vào, $4 q_1 = 2a - 2c_1 - a + \bar c + q_1$, nên $q_1 = (a - 2c_1 + \bar c)/3$, và khi đó
$$ q_2(c) = \frac{a - c}{2} - \frac{a - 2c_1 + \bar c}{6} = \frac{2a + 2c_1 - 3c - \bar c}{6} . $$
Với thông tin đầy đủ và chi phí $c$ của hãng $2$, cùng phép tính với $\bar c$ được thay bởi $c$ cho $q_1 = (a - 2c_1 + c)/3$, tuyến tính theo $c$; trung bình của nó theo $c_L$ và $c_H$ là $(a - 2c_1 + \bar c)/3$. Với $a = 6$, $c_1 = 2$, $c_L = 1$, $c_H = 3$ và $\bar c = 2$, ta được $q_1 = \frac43$, $q_2(1) = \frac{11}{6}$ và $q_2(3) = \frac56$.
:::

::: solution exr:bayg-global-cost
Phần lợi thêm của đầu tư tại $x$ khi đối đầu với một chiến lược $s_j$ là $x - c \, \mathbb{P}(s_j(x_j) = N \mid x)$, và khi đối đầu với ngưỡng $k$, nó là $h_c(x, k) = x - c \, \Phi((k - x)/(\sigma\sqrt2))$. Chứng minh của @lem:bayg-global-gain vẫn đúng khi thay $\Phi$ bằng $c\Phi$. Vậy $h_c$ tăng theo $x$ và giảm theo $k$, và không điểm $b_c(k)$ nằm trong $(0, c)$ và tăng theo $k$. Các cận của phần 4 đúng, và $h_c(k, k) = k - c/2$, nên $k = c/2$ là điểm bất động duy nhất của $b_c$. Phần lợi thêm nằm giữa $x - c$ và $x$, nên vòng đầu tiên loại bỏ $N$ ở trên $c$ và $I$ ở dưới $0$. Với $\bar k_1 = c$ và $\underline k_1 = 0$, chứng minh của @thm:bayg-global-games cho thấy hai dãy hội tụ về $c/2$ và rằng đúng các chiến lược chơi $I$ ở trên $c/2$ và chơi $N$ ở dưới ngưỡng đó sống sót. Tại $(I, I)$, một sự lệch tốn $\theta$, và tại $(N, N)$, nó tốn $c - \theta$; vậy $(I, I)$ trội về rủi ro khi $\theta^2 > (c - \theta)^2$, tức là $\theta > c/2$.
:::

::: solution exr:bayg-global-compute
Chương trình tìm được các số đếm $14$, $20$, $66$, $123$ và $571$ với $\sigma = 1$, $0.5$, $0.1$, $0.05$ và $0.01$. Các độ dốc $b'(\frac12) = a/(1 + a)$ xấp xỉ $0.2200$, $0.3607$, $0.7383$, $0.8494$ và $0.9658$, và các ước lượng $\ln(2 \cdot 10^{-9}) / \ln b'(\frac12)$ xấp xỉ $13.2$, $19.6$, $66.0$, $122.8$ và $575.0$. Ước lượng giả sử rằng khoảng cách tới $\frac12$ co lại theo thừa số $b'(\frac12)$ ở mỗi bước ngay từ đầu; ở xa $\frac12$, ánh xạ $b$ có các độ dốc khác, điều này giải thích các chênh lệch nhỏ. Số đếm tăng xấp xỉ như $1/\sigma$, vì $-\ln b'(\frac12) \approx 1/a = 2\sigma\sqrt\pi$ khi $\sigma$ nhỏ.
:::

::: solution exr:bayg-second-price-other
Người đấu giá $1$ thắng với giá $0$ và nhận $v_1$, mức lớn nhất mà một giá đặt bất kỳ có thể cho cô. Người đấu giá $j \ge 2$ có giá trị $v_j$ thua với mọi giá đặt dưới $1$ và nhận $0$. Một giá đặt trên $1$ thắng với giá $1$ và cho $v_j - 1 \le 0$, và giá đặt $1$ hòa và cho nhiều nhất $0$. Vậy không người đấu giá nào được lợi khi thay đổi, và người bán nhận giá $0$. Với một giá trị $v_j > 0$, giá đặt $0$ bị trội yếu so với giá đặt $v_j$ (@prop:bayg-second-price): nó không bao giờ tốt hơn, và nó tệ hơn khi giá đặt khác cao nhất nằm trong $(0, v_j)$. Vậy chiến lược "luôn đặt $0$" bị trội yếu so với việc đặt giá bằng giá trị. Chiến lược của người đấu giá $1$ cũng bị trội yếu, với các giá trị $v_1 < 1$.
:::

::: solution exr:bayg-dialogue
Cho $\Pi_1^t$ và $\Pi_2^t$ là các phân hoạch sau $t$ lần công bố. Mỗi lần công bố làm mịn phân hoạch của người nghe hoặc giữ nguyên nó, nên tổng số ô không giảm, và nó tăng ở mỗi lần thay đổi. Tổng đó nhiều nhất bằng $2|\Omega|$, nên chỉ có hữu hạn lần thay đổi, và sau lần cuối cùng các phân hoạch cố định, là $\Pi_1^*$ và $\Pi_2^*$. Cho $q_1$ và $q_2$ là các hậu nghiệm tính với các phân hoạch này.

Sau lần thay đổi cuối cùng, người chơi $1$ nói thêm một lần nữa, và lần công bố của cô không làm mịn $\Pi_2^*$. Vậy $q_1$ nhận một giá trị trên mỗi ô của $\Pi_2^*$; theo định nghĩa, nó cũng nhận một giá trị trên mỗi ô của $\Pi_1^*$. Một hàm không đổi trên các ô của cả hai phân hoạch thì không đổi dọc theo mọi chuỗi, nên nó không đổi trên mỗi lớp của phân hoạch thô chung $\mathcal{M}^*$ của $\Pi_1^*$ và $\Pi_2^*$. Tương tự, $q_2$ không đổi trên mỗi lớp của $\mathcal{M}^*$. Vậy tại mọi trạng thái $\omega$, cả hai hậu nghiệm đều là tri thức chung trong mô hình $(\Omega, p, \Pi_1^*, \Pi_2^*)$, và @thm:bayg-aumann-agreement cho $q_1(\omega) = q_2(\omega) = \mathbb{P}(E \mid \mathcal{M}^*(\omega))$.
:::

::: solution exr:bayg-intuitive-pooling
Trong cân bằng gộp với $e_p \in [0, \frac12]$, kiểu $1$ nhận $\frac32 - e_p$ và kiểu $2$ nhận $\frac32 - e_p/2$. Lấy $e \in (\frac12 + e_p, 1 + e_p)$; nó nằm ngoài đường đi, vì $e > e_p$. Với mọi niềm tin, kiểu $1$ nhận nhiều nhất $2 - e < \frac32 - e_p$, nên $e$ bị trội bởi cân bằng đối với cô. Với niềm tin $\mu(e) = 1$, kiểu $2$ nhận $2 - e/2 > \frac32 - e_p/2$, nên $e$ không bị trội bởi cân bằng đối với cô, và cô được lợi từ nó khi người nhận đặt xác suất $1$ lên kiểu $2$. Vậy cân bằng không vượt qua phép thử.
:::

::: solution exr:bayg-email-game
Trong $G_b$, hành động $A$ cho mỗi người chơi $0$ dù người kia làm gì. Vậy câu hỏi tại mỗi kiểu là liệu $B$ có thể tốt hơn hay không, và $B$ chỉ cho $M$ khi đối đầu với $B$ trong $G_b$, và cho $-L$ khi đối đầu với $A$.

Kiểu $T_2 = 0$ của người chơi $2$ xuất hiện tại $(0, 0)$, với xác suất $1 - p$, và tại $(1, 0)$, với xác suất $p\varepsilon$. Vậy cô đặt xác suất $z_0 = (1 - p)/(1 - p + p\varepsilon) > \frac12$ lên $G_a$, nơi người chơi $1$ chơi $A$. Khi đó $A$ cho cô $z_0 M > 0$, và $B$ cho nhiều nhất $-z_0 L + (1 - z_0) M < 0$, vì $z_0 > \frac12$ và $L > M$. Vậy cô chơi $A$.

Bây giờ cho $t \ge 1$. Kiểu $T_1 = t$ của người chơi $1$ biết rằng trò chơi là $G_b$, và kiểu đó xuất hiện tại $(t, t - 1)$ và tại $(t, t)$, với các xác suất $p\varepsilon(1 - \varepsilon)^{2t - 2}$ và $p\varepsilon(1 - \varepsilon)^{2t - 1}$. Vậy cô đặt xác suất $z = 1/(2 - \varepsilon) > \frac12$ lên $T_2 = t - 1$. Nếu kiểu $t - 1$ của người chơi $2$ chơi $A$, thì $A$ cho người chơi $1$ lợi ích $0$, và $B$ cho nhiều nhất $-zL + (1 - z)M < 0$; vậy cô chơi $A$. Kiểu $T_2 = t$ của người chơi $2$ xuất hiện tại $(t, t)$ và $(t + 1, t)$, với các xác suất $p\varepsilon(1 - \varepsilon)^{2t - 1}$ và $p\varepsilon(1 - \varepsilon)^{2t}$, nên cô đặt cùng xác suất $z > \frac12$ lên $T_1 = t$. Nếu kiểu đó chơi $A$, thì tương tự cô chơi $A$.

Bằng quy nạp, các kiểu $T_2 = 0$, $T_1 = 1$, $T_2 = 1$, $T_1 = 2$, và cứ thế, đều chơi $A$; các sở thích là ngặt, nên điều này cũng đúng với các chiến lược hỗn hợp. Điều đáng ngạc nhiên là: sau nhiều thông điệp, mỗi người chơi biết rằng trò chơi là $G_b$, biết rằng người kia biết điều đó, và cứ thế đến một bậc cao, và $(B, B)$ sẽ cho cả hai $M$. Thế nhưng họ chơi $A$. Tri thức lẫn nhau ở các bậc cao không phải là tri thức chung, và một nghi ngờ nhỏ ở mỗi mức lan truyền dọc theo chuỗi [@rubinstein1989, Proposition 1].
:::

::: solution exr:bayg-lean-averaging
Chứng minh đi theo @lem:bayg-averaging. Với mỗi ô $j$, hoặc $p(C_j) > 0$, và khi đó giả thiết cho $p(E \cap C_j) = q \, p(C_j)$; hoặc $p(C_j) = 0$, và khi đó $0 \le p(E \cap C_j) \le p(C_j) = 0$, nên đẳng thức lại đúng. Lấy tổng theo các ô bằng `Finset.sum_fiberwise` cho $p(E) = q \, p(\Omega)$, và chia cho $p(\Omega) > 0$ kết thúc chứng minh. Lean 4 với Mathlib chấp nhận tệp này.
```lean
import Mathlib

open Finset

/-- If the event `E` has the conditional probability `q` in every cell of positive
weight, then it has the conditional probability `q` in the whole space. -/
theorem averaging {Ω ι : Type*} [Fintype Ω] [DecidableEq Ω] [Fintype ι] [DecidableEq ι]
    (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (cell : Ω → ι) (E : Finset Ω) (q : ℝ)
    (h : ∀ j, 0 < ∑ ω ∈ univ.filter (fun ω => cell ω = j), p ω →
      ∑ ω ∈ (univ.filter (fun ω => cell ω = j)).filter (· ∈ E), p ω
        = q * ∑ ω ∈ univ.filter (fun ω => cell ω = j), p ω)
    (hM : 0 < ∑ ω, p ω) :
    (∑ ω ∈ E, p ω) / (∑ ω, p ω) = q := by
  have key : ∀ j, ∑ ω ∈ (univ.filter (fun ω => cell ω = j)).filter (· ∈ E), p ω
      = q * ∑ ω ∈ univ.filter (fun ω => cell ω = j), p ω := by
    intro j
    rcases (sum_nonneg (fun ω _ => hp ω) :
        (0 : ℝ) ≤ ∑ ω ∈ univ.filter (fun ω => cell ω = j), p ω).lt_or_eq with hpos | hzero
    · exact h j hpos
    · rw [← hzero, mul_zero]
      apply le_antisymm
      · calc ∑ ω ∈ (univ.filter (fun ω => cell ω = j)).filter (· ∈ E), p ω
            ≤ ∑ ω ∈ univ.filter (fun ω => cell ω = j), p ω :=
              sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun ω _ _ => hp ω)
          _ = 0 := hzero.symm
      · exact sum_nonneg (fun ω _ => hp ω)
  have hE : ∑ ω ∈ E, p ω = q * ∑ ω, p ω := by
    rw [← sum_fiberwise E cell p, ← sum_fiberwise univ cell p, mul_sum]
    refine sum_congr rfl (fun j _ => ?_)
    rw [← key j]
    congr 1
    ext ω
    simp [and_comm]
  rw [hE]
  field_simp
```
:::
