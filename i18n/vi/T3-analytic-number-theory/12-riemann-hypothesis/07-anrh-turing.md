---
title: "Kiểm tra các không điểm tới một độ cao"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/07-anrh-turing.md
source_hash: "8307f72d"
translator: agent
reviewed_by: ""
---

Một chương trình tìm được 649 lần đổi dấu của $Z(t)$ tới độ cao 1 000. Làm thế nào để chứng minh rằng không còn không điểm nào khác? Theo @thm:anxf-riemann-von-mangoldt, ta phải biết số nguyên $N(T) = 1 + \frac{\vartheta(T)}{\pi} + S(T)$. Trong Mục 7.9, ta đã theo dõi acgumen của $\zeta$ dọc theo một đường. Turing tìm ra một phương pháp chỉ cần các dấu của $Z(t)$, vì trung bình của $S(t)$ nhỏ [@turing1953].

## Các điểm Gram

Hàm $\vartheta$ tăng với $t \ge 7$. Với $n \ge -1$, [[gram-point|**điểm Gram**]] $g_n$ là số $t \ge 7$ với $\vartheta(t) = \pi n$. Khi đó $\zeta(\tfrac12 + i g_n) = (-1)^n Z(g_n)$. Năm 1903, Gram nhận thấy rằng số này thường dương [@gram1903]. Nếu nó dương tại $g_n$ và $g_{n+1}$, thì có một không điểm nằm giữa hai điểm đó. Quy tắc $(-1)^n Z(g_n) > 0$ được gọi là *luật Gram*, nhưng nó sai lần đầu tiên tại $n = 126$.

| $n$ | 0 | 1 | 125 | 126 | 127 | 128 |
| --- | --- | --- | --- | --- | --- | --- |
| $g_n$ | 17.8456 | 23.1703 | 280.8024 | 282.4547 | 284.1045 | 285.7517 |
| $Z(g_n)$ | 2.3402 | $-1.4574$ | $-7.0032$ | $-0.0276$ | $-1.4283$ | 1.9804 |

Tại $g_{126}$, dấu đáng lẽ phải dương, nhưng không điểm đã lệch qua phía bên kia điểm Gram một chút (@fig:anrh-gram).

::: figure fig:anrh-gram {fig=t3-anrh-gram width=0.95}
Hàm $Z(t)$ với các không điểm của nó (vòng tròn) và các điểm Gram (đường thẳng đứng nét đứt). Không có không điểm nào giữa $g_{125}$ và $g_{126}$, và có hai không điểm giữa $g_{126}$ và $g_{127}$.
:::

## Tích phân của S(t)

::: theorem thm:anrh-turing (Cận cho tích phân của acgumen)
Với $14 \le T_1 < T_2$, ta có
$$ \Big| \int_{T_1}^{T_2} S(t) \, dt \Big| \le 2 + \tfrac15 \log T_2 . $$ {#eq:anrh-turing}
:::

::: proof
*Bước 1: bổ đề Littlewood.* Với $T \ge 14$, đặt $J(T) = \int_{1/2}^\infty \log|\zeta(\sigma + iT)| \, d\sigma$. Trong @eq:anrh-littlewood-real, ta lấy $f = \zeta$, $a = \frac12$, và cho $b \to \infty$. Khi đó ta có
$$ \pi \int_{T_1}^{T_2} S(t) \, dt = J(T_2) - J(T_1) , $$ {#eq:anrh-turing-j}
trước hết khi không có không điểm nào ở độ cao $T_1$ hoặc $T_2$, và sau đó trong trường hợp tổng quát, vì cả hai vế đều liên tục. Vậy chỉ cần chứng minh rằng với mọi $T \ge 14$ không phải là độ cao của một không điểm, ta có
$$ - \tfrac12 \log T - 3.37 \le J(T) \le \tfrac18 \log T + 2.70 . $$ {#eq:anrh-turing-bounds}
Vì $\frac{3.37 + 2.70}{\pi} < 2$ và $\frac58 \cdot \frac1\pi < \frac15$, điều này chứng minh định lý.

*Bước 2: cận trên.* Trên $\sigma \ge 1$, tích phân không vượt quá $\int_1^\infty \log \zeta(\sigma) \, d\sigma < 1.798$. Với $\sigma = 1 - u$, trong đó $0 < u \le \frac12$, ta dùng @thm:anzf-zeta-em với $K = 0$ và số nguyên $N$ thỏa mãn $T \le N < T + 1$. Tổng không vượt quá $\frac{N^u}{u}$. Ba số hạng còn lại lần lượt không vượt quá $0.072 N^u$, $0.036 N^u$ và $0.057 N^u$. Vậy $|\zeta(s)| \le 1.085 \, \frac{N^u}{u}$, và ta có
$$ \int_{1/2}^1 \log|\zeta(\sigma + iT)| \, d\sigma \le \tfrac18 \log(T + 1) + \tfrac12 \log 1.085 + \tfrac12 (1 + \log 2) < \tfrac18 \log T + 0.897 . $$

*Bước 3: tịnh tiến đi 1.* Đặt $s = \sigma + iT$. Ta có
$$ -J(T) = \int_{1/2}^{3/2} \log \Big| \frac{\zeta(s + 1)}{\zeta(s)} \Big| \, d\sigma - \int_{3/2}^{5/2} \log|\zeta(s)| \, d\sigma - \int_{3/2}^\infty \log|\zeta(s)| \, d\sigma . $$
Tích Euler cho $-\log|\zeta(s)| \le \log \frac{\zeta(\sigma)}{\zeta(2\sigma)}$ với $\sigma > 1$. Vậy tổng của hai số hạng cuối nhỏ hơn $1.218$. Trong số hạng thứ nhất, ta đưa vào hàm $\xi$ của @eq:anzf-xi:
$$ \log \Big| \frac{\zeta(s + 1)}{\zeta(s)} \Big| = \log \Big| \frac{\xi(s + 1)}{\xi(s)} \Big| - \log \Big| \frac{s + 1}{s - 1} \Big| + \tfrac12 \log \pi - \log \Big| \frac{\Gamma(\frac{s + 1}{2})}{\Gamma(\frac s2)} \Big| . $$
Số hạng thứ hai âm. Theo @thm:anzf-product và @eq:anzf-b-sum, số hạng thứ nhất là $\sum_\rho \log \big| \frac{s + 1 - \rho}{s - \rho} \big|$.

*Bước 4: một không điểm.* Ta khẳng định rằng với mỗi $\rho$,
$$ \int_{1/2}^{3/2} \log \Big| \frac{s + 1 - \rho}{s - \rho} \Big| \, d\sigma \le 2 \operatorname{Re} \frac{1}{\frac32 + iT - \rho} . $$ {#eq:anrh-turing-zero}
Đặt $a = \beta_\rho - \frac12$, $c = 1 - a$, $q = (T - \gamma_\rho)^2$ và $f(v) = \frac{v}{v^2 + q}$. Lôgarit này là $\int_0^1 f(\sigma + w - \beta_\rho) \, dw$. Vậy vế trái là $\int_{-a}^{2 - a} k(v + a) f(v) \, dv$ với $k(w) = \min(w, 2 - w)$, và vế phải là $2 f(c)$. Với $v > 0$, ta có $f(v) \le f(c) \max(\frac vc, \frac cv)$.

Phần $v \ge c$ đóng góp không quá $f(c) \int_0^1 (1 - y)(1 + \frac yc) \, dy = f(c) \big( \frac12 + \frac{1}{6c} \big)$. Hàm $f$ lẻ. Vậy nếu $a \ge 0$, thì phần $|v| \le a$ là $\int_0^a 2v f(v) \, dv \le 2ac \, f(c)$. Phần từ $a$ tới $c$ không vượt quá $f(c) \int_a^c (v + a) \frac cv \, dv$. Hai cận này có tổng bằng $f(c) \big( c + ac \log \frac ca \big)$. Vì $c = 1 - a \le 1$, tổng này không vượt quá $f(c) (1 - a - a \log a) \le f(c)(1 + e^{-2})$. Với $c \ge \frac12$, tất cả cộng lại nhỏ hơn $1.97 f(c)$. Nếu $a = -b < 0$, thì phần tới $c = 1 + b$ không vượt quá $f(c) \int_b^c (v - b) \frac cv \, dv = f(c) \big( c - bc \log \frac cb \big) \le f(c)$, vì $\log \frac cb \ge \log 3 > 1$. Tất cả cộng lại không vượt quá $\frac53 f(c)$.

*Bước 5: tổng theo các không điểm.* Lấy phần thực của @eq:anzf-log-derivative tại $s_1 = \frac32 + iT$ và dùng @eq:anzf-b-sum, ta được
$$ \sum_\rho \operatorname{Re} \frac{1}{s_1 - \rho} = \operatorname{Re} \frac{\zeta'}{\zeta}(s_1) + \operatorname{Re} \frac{1}{s_1 - 1} - \tfrac12 \log \pi + \tfrac12 \operatorname{Re} \frac{\Gamma'}{\Gamma} \Big( \frac74 + \frac{iT}{2} \Big) . $$
Ở đây $\operatorname{Re} \frac{\zeta'}{\zeta}(s_1) \le -\frac{\zeta'}{\zeta}(\frac32) < 1.506$. Đạo hàm của @eq:anzf-stirling cho thấy $\frac{\Gamma'}{\Gamma}(z)$ sai khác với $\log z - \frac{1}{2z}$ không quá $\frac14 \int_0^\infty \frac{dr}{|r + z|^3} \le \frac{1}{4|z|^2}$ nếu $\operatorname{Re} z > 0$. Với $z = x + \frac{iT}{2}$, trong đó $x > 0$, điều này cho
$$ \log \frac T2 - \frac{2x + 1}{T^2} \le \operatorname{Re} \frac{\Gamma'}{\Gamma}(z) \le \log \frac T2 + \frac{2x^2 + 1}{T^2} . $$ {#eq:anrh-turing-digamma}
Cận trên với $x = \frac74$ cho một cận của tổng. Cận dưới với $x \le \frac54$, lấy tích phân trên một đoạn có độ dài $\frac12$, cho thấy số hạng cuối cùng trong Bước 3 không vượt quá $-\frac12 \log \frac T2 + \frac{2}{T^2}$. Kết hợp lại, ta có
$$ -J(T) \le 2 \cdot 1.506 + 1.218 + \tfrac12 \log \frac{T}{2\pi} + \frac{11}{T^2} < \tfrac12 \log T + 3.37 . $$
:::

Cận dưới trong @eq:anrh-turing-digamma với $x = \frac14$ cũng cho thấy rằng $\vartheta'(t) > 0$ với $t \ge 7$. Các hằng số của chính Turing, với $T_1 > 168\pi$, là $2.07$ và $0.128$. Lehman sửa lại chứng minh và thu được $1.7$ và $0.114$ [@lehman1970], còn Trudgian có $2.067$ và $0.059$ [@trudgian2011].

## Phương pháp Turing

::: corollary cor:anrh-turing-method (Cận trên cho số các không điểm)
Cho $14 \le x_0 < x_1 < \dots < x_m$, và giả sử $Z$ có dấu trái nhau tại hai điểm liền nhau bất kỳ $x_{j-1}, x_j$. Khi đó ta có
$$ N(x_0) \le \frac{1}{x_m - x_0} \Big( 2 + \tfrac15 \log x_m + \int_{x_0}^{x_m} \Big( 1 + \frac{\vartheta(t)}{\pi} \Big) \, dt - \sum_{j=1}^m (x_m - x_j) \Big) . $$ {#eq:anrh-turing-method}
:::

::: proof
Mỗi khoảng $(x_{j-1}, x_j)$ chứa một không điểm. Vậy $N(t) \ge N(x_0) + \#\{ j \ge 1 : x_j \le t \}$ trên $[x_0, x_m]$, và $\int_{x_0}^{x_m} N(t) \, dt \ge (x_m - x_0) N(x_0) + \sum_j (x_m - x_j)$. Mặt khác, $N(t) = 1 + \frac{\vartheta(t)}{\pi} + S(t)$. Bây giờ ta dùng @thm:anrh-turing.
:::

Nếu danh sách đã bỏ sót các không điểm ở dưới $x_0$, thì $S(t)$ sẽ tăng thêm một số nguyên trên một khoảng dài, và tích phân của nó sẽ quá lớn.

::: algorithm alg:anrh-turing (Chứng minh rằng một danh sách các không điểm là đầy đủ)
**Đầu vào:** một độ cao $T \ge 14$, và $K$ khoảng rời nhau trong $(0, T)$ với các lần đổi dấu của $Z$ đã được chứng minh.

1. Chọn $x_0 = T < x_1 < \dots < x_m$ sao cho các cận sai số chứng minh được rằng các dấu của $Z(x_j)$ đan nhau.
2. Tính vế phải $U$ của @eq:anrh-turing-method.
3. Nếu $U < K + 1$, trả về “đầy đủ”. Nếu không, thêm các điểm $x_j$ ở trên $x_m$ và quay lại bước 2. Nếu danh sách bỏ sót một không điểm, quá trình này không bao giờ kết thúc.

**Đầu ra:** “đầy đủ” chứng minh rằng $N(T) = K$, rằng mọi không điểm với $0 < \gamma_\rho \le T$ đều nằm trên đường tới hạn, và rằng chúng là các không điểm đơn.
:::

Đầu ra đúng vì $K \le N(T) \le U < K + 1$, và $K = N(T)$ chỉ để lại một không điểm cho mỗi khoảng. Platt và Trudgian dùng loại lập luận này với số học khoảng [@platttrudgian2021]. Kết quả năm 2021 của họ là: *cả $12\,363\,153\,437\,138$ không điểm thấp nhất, tới độ cao $3\,000\,175\,332\,800$, đều có phần thực $\frac12$.*

::: check chk:anrh-turing
1. Hãy tìm $N(g_n)$ nếu $S(g_n) = 0$.
2. Một chương trình tìm được 648 lần đổi dấu tới 1 000, và @eq:anrh-turing-method cho $U = 649.65$. Ta biết được gì?
3. Vì sao một khoảng $[x_0, x_m]$ dài hơn cho một cận tốt hơn?
:::
