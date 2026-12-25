---
title: "Đếm các không điểm nằm ngoài đường tới hạn"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/04-anrh-density.md
source_hash: "a7c2afb0"
translator: agent
reviewed_by: ""
---

Với $\frac12 \le \sigma \le 1$ và $T > 0$, gọi $N(\sigma, T)$ là số các không điểm với $\beta_\rho \ge \sigma$ và $0 < \gamma_\rho \le T$, được đếm kể cả cấp. Giả thuyết Riemann nói rằng số này bằng 0 với mọi $\sigma > \frac12$. Ta có thể chứng minh được gì? Một cận cho $N(\sigma, T)$ nhỏ hơn $T$ nhiều được gọi là một [[zero-density-estimate|**ước lượng mật độ không điểm**]].

## Bổ đề Littlewood

Trong công thức sau, mỗi không điểm được tính với khoảng cách từ nó tới cạnh trái của một hình chữ nhật.

Cho $f$ chỉnh hình trên một tập mở chứa hình chữ nhật $a \le \sigma \le b$, $T_1 \le t \le T_2$, và giả sử $f$ không có không điểm trên cạnh $\sigma = b$ và trên hai cạnh nằm ngang. Ta chọn $\log f$ liên tục trên cạnh $\sigma = b$. Với mỗi độ cao $t$ không có không điểm, ta thác triển nó dọc theo đoạn nằm ngang từ $b + it$ sang trái. Cách này xác định $\log f = \log |f| + i \arg f$ trên hình chữ nhật, trừ các nhát cắt ở bên trái các không điểm (@fig:anrh-littlewood).

::: figure fig:anrh-littlewood {fig=t3-anrh-littlewood width=0.8}
Hình chữ nhật của bổ đề Littlewood với ba không điểm. Lôgarit được thác triển từ phải sang trái. Tại mỗi không điểm có một nhát cắt (nét đứt) với độ dài $\beta - a$.
:::

::: lemma lem:anrh-littlewood (Bổ đề Littlewood)
Gọi $\nu(\sigma)$ là số các không điểm của $f$ trong hình chữ nhật có phần thực lớn hơn $\sigma$, được đếm kể cả cấp. Khi đó ta có
$$ \begin{aligned} 2\pi \int_a^b \nu(\sigma) \, d\sigma = & \int_{T_1}^{T_2} \log |f(a + it)| \, dt - \int_{T_1}^{T_2} \log |f(b + it)| \, dt \\ & + \int_a^b \arg f(\sigma + iT_2) \, d\sigma - \int_a^b \arg f(\sigma + iT_1) \, d\sigma , \end{aligned} $$ {#eq:anrh-littlewood}
$$ \int_{T_1}^{T_2} \arg f(a + it) \, dt - \int_{T_1}^{T_2} \arg f(b + it) \, dt = \int_a^b \log |f(\sigma + iT_2)| \, d\sigma - \int_a^b \log |f(\sigma + iT_1)| \, d\sigma . $$ {#eq:anrh-littlewood-real}
Không điểm được phép nằm trên cạnh trái.
:::

::: proof
Vế trái của @eq:anrh-littlewood là $2\pi \sum (\beta - a)$ lấy theo các không điểm $\beta + i\gamma$. Ta chứng minh rằng
$$ \int_a^b \log f(\sigma + iT_2) \, d\sigma - \int_a^b \log f(\sigma + iT_1) \, d\sigma = i \int_{T_1}^{T_2} \big( \log f(b + it) - \log f(a + it) \big) \, dt + 2\pi i \sum (\beta - a) . $$ {#eq:anrh-littlewood-complex}
Hai phần của bổ đề là phần ảo và phần thực của đẳng thức này.

Viết $f(s) = g(s) \prod (s - \rho)$ lấy theo các không điểm trong hình chữ nhật, trong đó $g$ không có không điểm nào ở đó. Lôgarit của một tích là tổng các lôgarit, sai khác một hằng số, và một hằng số triệt tiêu ở cả hai vế. Vì vậy chỉ cần chứng minh công thức cho $g$ và cho một thừa số $s - \rho$. Với $g$, đó là định lý Cauchy cho hình chữ nhật.

Với $s - \rho$, trong đó $\rho = \beta + i\gamma$, phép thác triển từ bên phải cho lôgarit chính, với một nhát cắt trên $\sigma \le \beta$, $t = \gamma$. Ta cộng các đẳng thức mà định lý Cauchy cho với hai phần của hình chữ nhật nằm dưới và nằm trên độ cao $\gamma$. Điểm kỳ dị tại $\rho$ khả tích và không gây trở ngại. Chỉ còn lại đoạn thẳng ở độ cao $\gamma$. Ở đó, hiệu của lôgarit phía trên nhát cắt và lôgarit phía dưới là $2\pi i$ với $a \le \sigma < \beta$, và là $0$ với $\sigma > \beta$. Điều này cho $2\pi i (\beta - a)$.
:::

## Định lý Carlson

Ý tưởng đầu tiên là áp dụng bổ đề cho $\zeta$. Điều này cho $O_\sigma(T)$ không điểm với $\sigma > \frac12$ (@exr:anrh-few-zeros). Để giảm được một lũy thừa của $T$, ta nhân $\zeta$ với một tổng riêng của $\frac1\zeta$:
$$ P(s) = \sum_{n \le X} \frac{\mu(n)}{n^s} , \qquad f(s) = \zeta(s) P(s) - 1 . $$ {#eq:anrh-mollifier}
Ở nơi $\zeta$ có một không điểm, ta có $f = -1$. Ta chứng minh rằng $f$ nhỏ theo nghĩa trung bình.

::: theorem thm:anrh-density (Carlson)
Tồn tại một hằng số tuyệt đối $C$ sao cho với $\frac12 \le \sigma \le 1$ và $T \ge 2$, ta có
$$ N(\sigma, T) \le C \, T^{4\sigma(1 - \sigma)} (\log T)^6 . $$ {#eq:anrh-density}
:::

::: proof
Đặt $e(\sigma) = 4\sigma(1 - \sigma) = 1 - (2\sigma - 1)^2 \ge 0$. Mọi hằng số đều là hằng số tuyệt đối.

*Bước 1: các khối.* Chỉ cần chứng minh rằng chỉ có $O(T^{e(\sigma)} \log^5 T)$ không điểm với $T < \gamma_\rho \le 2T$ khi $T$ lớn, vì có $O(\log T)$ khối $\frac T2, \frac T4, \dots$ ở phía dưới. Nếu $\sigma < \frac12 + \frac{2}{\log T}$, thì $T^{e(\sigma)} \ge T e^{-16/\log T}$, và cận $O(T \log T)$ cho mọi không điểm là đủ. Vậy ta giả sử $\sigma \ge \frac12 + \frac{2}{\log T}$, và đặt $\sigma_0 = \sigma - \frac{1}{\log T}$ và $X = T^{2\sigma_0 - 1}$. Khi đó $e^2 \le X \le T$, và $T^{e(\sigma_0)} \le e^4 \, T^{e(\sigma)}$ vì $|e'| \le 4$.

*Bước 2: bổ đề.* Đặt $h = 1 - f^2 = \zeta P \, (2 - \zeta P)$. Mỗi không điểm của $\zeta$ là một không điểm của $h$ với cấp ít nhất bằng cấp cũ. Ta dùng @eq:anrh-littlewood cho $h$ với $a = \sigma_0$ và $b = 3$, và với các độ cao $T_1 \in [T - 1, T]$ và $T_2 \in [2T, 2T + 1]$ mà tại đó $h$ không có không điểm. Một không điểm với $\beta_\rho \ge \sigma$ đóng góp ít nhất $\frac{2\pi}{\log T}$ vào vế trái. Vậy số không điểm trong khối không vượt quá $\frac{\log T}{2\pi}$ lần vế phải.

*Bước 3: cạnh trái của hình chữ nhật.* Ta có $\log|h| \le \log(1 + |f|^2) \le |f|^2$. Theo @lem:anzf-approximation, $\zeta(s) = \sum_{n \le 2T} n^{-s} + O(T^{-\sigma_0})$ trên cạnh này. Ta nhân với $P(s)$. Tích của hai tổng là $\sum c_n n^{-s}$ lấy theo $n \le 2TX$, với $c_n = \sum \mu(d)$ lấy theo các ước $d \le X$ của $n$ có $\frac nd \le 2T$. Vậy $c_1 = 1$, $c_n = 0$ với $1 < n \le X$, và $|c_n| \le \tau(n)$. Do đó $f = \sum_{X < n \le 2TX} c_n n^{-s} + O(T^{-\sigma_0} |P|)$. Bây giờ @thm:anls-mean-value cho
$$ \int_{T_1}^{T_2} |f(\sigma_0 + it)|^2 \, dt = O\Big( \sum_{X < n \le 2TX} \frac{\tau(n)^2}{n^{2\sigma_0}} (T + n) + T^{-2\sigma_0} \sum_{n \le X} \frac{T + n}{n^{2\sigma_0}} \Big) . $$
Ở đây $2\sigma_0 > 1$, và $\sum_{n \le y} \frac{\tau(n)^2}{n} \le \big( \sum_{n \le y} \frac1n \big)^4$, vì $\tau(n)^2$ không vượt quá số $d_4(n)$ các cách viết $n$ thành một tích có thứ tự của bốn thừa số. Vậy tổng thứ nhất là
$$ O\big( ( T X^{1 - 2\sigma_0} + (TX)^{2 - 2\sigma_0} ) \log^4 T \big) = O\big( T^{e(\sigma_0)} \log^4 T \big) . $$ {#eq:anrh-density-balance}
Cách chọn $X$ làm cho cả hai số hạng bằng $T^{e(\sigma_0)}$. Tổng thứ hai đóng góp $O(\log T)$.

*Bước 4: cạnh phải.* Trên $\sigma = 3$, ta có $f = \sum_{n > X} c'_n n^{-s}$ với $|c'_n| \le \tau(n)$. Vậy $|f|^2 \le (\zeta(3)^2 - 1)^2 < 0.21$ và $f = O(X^{-2} \log X)$. Do đó $-\log |h| \le 2 |f|^2$, và cạnh này đóng góp $O(T X^{-4} \log^2 X) = O(T X^{1 - 2\sigma_0} \log^2 T)$.

*Bước 5: các cạnh nằm ngang.* Trên $\sigma = 3$, phần thực của $h$ lớn hơn $0.7$, và ta bắt đầu với $|\arg h| < \frac\pi2$ ở đó. Như trong @prop:anxf-s-bound, $\arg h(\sigma + iT_j)$ là $O(m + 1)$, trong đó $m$ là số các không điểm của $\operatorname{Re} h(\sigma + iT_j)$ trên $[\frac12, 3]$. Phần thực này thác triển thành hàm chỉnh hình $\frac12 ( h(z + iT_j) + \overline{h(\bar z + iT_j)} )$, và hàm này là $O(T^A)$ với $|z - 3| \le \frac{11}{4}$. Các không điểm đang xét cách điểm $3$ không quá $\frac52$. Vậy công thức Jensen cho $m = O(\log T)$.

Do đó vế phải của bổ đề là $O(T^{e(\sigma)} \log^4 T)$, và theo Bước 2, khối có $O(T^{e(\sigma)} \log^5 T)$ không điểm.
:::

Vậy với một $\sigma > \frac12$ cố định, hầu hết các không điểm nằm ở bên trái $\sigma$.

## Các số mũ tốt hơn

Ta viết một ước lượng mật độ dưới dạng $N(\sigma, T) = O_\varepsilon(T^{A(\sigma)(1 - \sigma) + \varepsilon})$. Định lý Carlson cho $A = 4\sigma$. Các cận của Ingham, của Huxley, và của Guth và Maynard được phát biểu mà không chứng minh. Bốn cột ở giữa cho số mũ $A(\sigma)(1 - \sigma)$.

| Năm | $A(\sigma)$ | $\sigma = 0.6$ | $0.7$ | $0.8$ | $0.9$ | Nguồn |
| --- | --- | --- | --- | --- | --- | --- |
| 1921 | $4\sigma$ | 0.960 | 0.840 | 0.640 | 0.360 | Carlson [@carlson1921] |
| 1940 | $\frac{3}{2 - \sigma}$ | 0.857 | 0.692 | 0.500 | 0.273 | Ingham [@ingham1940] |
| 1972 | $\frac{3}{3\sigma - 1}$ | 1.500 | 0.818 | 0.429 | 0.176 | Huxley [@huxley1972] |
| 2026 | $\frac{15}{3 + 5\sigma}$ | 1.000 | 0.692 | 0.429 | 0.200 | Guth và Maynard [@guthmaynard2026] |
|  | $2$ | 0.800 | 0.600 | 0.400 | 0.200 | chưa được chứng minh với mọi $\sigma$ |

Trong số này, cận của Ingham tốt nhất khi $\sigma \le \frac{7}{10}$, cận mới tốt nhất khi $\frac{7}{10} \le \sigma \le \frac45$, và cận của Huxley tốt nhất từ đó trở đi (@fig:anrh-density).

::: figure fig:anrh-density {fig=t3-anrh-density width=0.95}
Các số mũ của $T$. Từ trên xuống dưới tại $\sigma = \frac34$: Carlson (nét đứt ngắn), Ingham và Huxley (nét đứt dài, hai đường gặp nhau ở đó), Guth và Maynard (nét liền), giả thuyết mật độ (nét chấm).
:::

Đối với các số nguyên tố, giá trị lớn nhất của $A(\sigma)$ là điều quan trọng. Với Ingham và Huxley, giá trị đó là $\frac{12}{5}$, tại $\sigma = \frac34$. Với cận của Guth và Maynard, giá trị đó là $\frac{30}{13}$, tại $\sigma = \frac{7}{10}$.

::: definition def:anrh-density-hypothesis (Giả thuyết mật độ)
[[density-hypothesis|**Giả thuyết mật độ**]] nói rằng: với mọi $\varepsilon > 0$, với $\frac12 \le \sigma \le 1$ và $T \ge 2$, ta có
$$ N(\sigma, T) = O_\varepsilon\big( T^{2(1 - \sigma) + \varepsilon} \big) . $$ {#eq:anrh-density-hypothesis}
:::

Giả thuyết Riemann kéo theo giả thuyết này, vì khi đó $N(\sigma, T) = 0$ với $\sigma > \frac12$. Với $\sigma \ge \frac56$, giả thuyết mật độ đã được chứng minh, vì ở đó $A(\sigma)$ của Huxley không vượt quá 2.

::: check chk:anrh-density
1. Với $f(s) = s - \rho$, trong đó $\rho = 0.8 + 5i$, $a = \frac12$ và $b = 2$, hãy tìm vế trái của @eq:anrh-littlewood với các độ cao từ 0 tới 10.
2. Trong Bước 3 của chứng minh, cận trở thành gì khi $X = 1$?
3. Hãy tìm $\sigma$ thỏa mãn $\frac{3}{2 - \sigma} = \frac{15}{3 + 5\sigma}$.
:::
