---
title: "Lời giải"
source: content/P5-information-theory/06-universal-coding/solutions.md
source_hash: "c16af22f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lziv-opening
1. Các xác suất là $\frac12$, $\frac14$, $\frac12$ và $\frac58$, và tích là $\frac5{128}$. Tích này bằng tích cho 0010 và 1000, vì cả ba văn bản đều có ba số 0 và một số 1.
2. Số đếm là $k = 0$, và số đếm này tốn 10 bit. Chỉ có một từ không có số 1 nào, nên phần thứ hai có $\lceil \log 1 \rceil = 0$ bit. Tổng là 10 bit.
3. Bên đọc phải tính được cùng các xác suất đó, mà bên đọc chỉ biết các bit đứng trước bit hiện tại.
:::

::: answer chk:lziv-redundancy
1. Phân phối này cho $q^* = \frac1{3 \cdot 2} = \frac16$. Đồng xu tốt nhất là $\theta = \frac12$ và cho $\frac14$. Độ hối tiếc là $\log \frac64 = 0.585$.
2. Chính phân phối đều. Độ hối tiếc của nó bằng 0 với mỗi từ. Với bất kỳ phân phối nào khác, một từ nào đó có xác suất nhỏ hơn $2^{-n}$, nên độ hối tiếc của phân phối đó là dương.
3. Với mỗi từ và mỗi phân phối $p$ trong $\mathcal{P}$, ta có $q(x^n) \ge \frac1M p(x^n)$. Vậy $\log \frac{p(x^n)}{q(x^n)} \le \log M$.
:::

::: answer chk:lziv-kt
1. Ước lượng Krichevsky-Trofimov cho $\frac{1/2}6 = \frac1{12}$. Quy tắc cộng 1 cho $\frac17$.
2. Ta có $\kappa(2, 2) = \frac{(\frac12 \cdot \frac32)^2}{4!} = \frac3{128}$. Có sáu văn bản như vậy, và tổng cộng các văn bản này nhận $\frac{18}{128} = \frac9{64}$.
3. Một nửa số bit là 1. Vậy khi không có ngữ cảnh, chi phí là $1000$ bit cộng với độ hối tiếc khoảng 5.3 bit, tổng cộng khoảng 1005 bit. Với $k = 1$, bit đầu tiên tốn 1 bit. Sau một số 0 luôn là một số 1, 500 lần, và sau một số 1 luôn là một số 0, 499 lần. Theo @eq:lziv-kt-zeros, mỗi danh sách trong hai danh sách này tốn khoảng $\frac12 \log (500 \pi) = 5.3$ bit. Tổng là khoảng 12 bit.
:::

::: answer chk:lziv-price
1. Với $n = 1$, số đếm $K$ chính là bit đó, nên độ dư thừa là $\log 2 - h(\theta) = 1 - h(\theta)$. Độ dư thừa này lớn nhất với $\theta = 0$ và $\theta = 1$, và ở đó nó bằng 1 bit.
2. Nếu độ dư thừa nhỏ hơn một số $r$ với mọi đồng xu, thì trung bình cũng nhỏ hơn $r$.
3. Phân phối $q$ ít nhất bằng một nửa của mỗi phân phối trong hai phân phối đó. Vậy $q$ phải trả thêm nhiều nhất 1 bit tại $\theta = 0.3$, và nhiều nhất $\frac12 \log n + 2$ bit tại mỗi đồng xu khác.
:::

::: answer chk:lziv-parsing
1. Các cụm là $0 \mid 01 \mid 011 \mid 1 \mid 010$, và các cặp là $(0, 0), (1, 1), (2, 1), (0, 1), (2, 0)$.
2. Con trỏ có $\lceil \log 200 \rceil = 8$ bit và chữ cái có $\lceil \log 26 \rceil = 5$ bit, tổng cộng 13 bit.
3. Một cụm mới dài hơn một cụm nào đó đứng trước nó đúng một chữ cái. Vậy cụm số $j$ có nhiều nhất $j$ chữ cái, và điều này cũng đúng với một cụm cuối cùng là cụm cũ. Từ đó $n \le 1 + 2 + \cdots + c = \frac{c (c + 1)}2 < \frac{(c + 1)^2}2$.
:::

::: answer chk:lziv-optimal
1. Với $k = 0$, mọi cụm có cùng trạng thái rỗng, và cả bảy cụm đều mới. Hai cụm có độ dài 1, bốn cụm có độ dài 2, và một cụm có độ dài 3. Tổng là $2 \log 2 + 4 \log 4 + 0 = 10$.
2. Ở bước đầu tiên. Tần suất của mỗi từ gồm $k + 1$ chữ cái phải dần tới xác suất của từ đó.
3. Mô hình với $Q(0) = 1$. Mệnh đề nói rằng $c \log c \le n \eta_0(n)$. Vế trái xấp xỉ $\sqrt{2n} \log \sqrt{2n}$, nhỏ hơn rất nhiều so với $n \eta_0(n)$ khi $n$ lớn.
:::

::: answer chk:lziv-recurrence
1. Theo bổ đề Kac, thời gian này là $\frac1{0.01} = 100$.
2. Ta có $E(1) = 1$, $E(2) = 0100$, $E(3) = 0101$ và $E(4) = 01100$.
3. Ta có $R = 1$. Bên đọc chép lại chữ cái đứng trước đó một vị trí. Sau lần chép đầu tiên, đó là chữ cái mà bên đọc vừa viết ở bước trước, nên bên đọc có thể tiếp tục.
:::

## Bài tập

::: solution exr:lziv-cut
Các cụm là $0 \mid 00 \mid 1 \mid 10 \mid 100 \mid 1$, và cụm cuối cùng là cụm cũ. Các cặp là
$$ (0, 0), (1, 0), (0, 1), (3, 0), (4, 0), (3, \cdot) . $$
Các con trỏ có 0, 1, 2, 2, 3 và 3 bit. Từ mã là 0, 10, 001, 110, 1000, 011, bỏ đi các dấu phẩy. Từ mã có $11 + 5 = 16$ bit.
:::

::: solution exr:lziv-decode
1. Các cụm là $a$, $ab$, $b$, $aba$, $abab$, $b$, nên văn bản là $aabbabaababb$.
2. Cụm đầu tiên là chữ cái 1. Con trỏ tiếp theo có một bit, là 1, và chữ cái là 0. Ta được 10. Sau đó đến con trỏ 01 và chữ cái 1, nên ta được 11. Sau đó đến con trỏ 00 và chữ cái 0, nên ta được 0. Lúc này có 6 chữ cái. Con trỏ 011 chỉ tới 11, và chữ cái 1 cho 111. Văn bản là 110110111, và có 9 bit.
:::

::: solution exr:lziv-by-hand
Với 001, các xác suất là $\frac12$, $\frac34$ và $\frac{1/2}3 = \frac16$. Với 010, các xác suất là $\frac12$, $\frac14$ và $\frac{3/2}3 = \frac12$. Với 100, các xác suất là $\frac12$, $\frac14$ và $\frac12$. Mỗi tích đều bằng $\frac1{16}$.

Đồng xu tốt nhất có xác suất $\frac13$ cho số 1. Độ hối tiếc là $4 - 3 h(\frac13) = 4 - 2.755 = 1.245$. Cận trên là $\frac12 \log 3 + 1 = 1.792$.
:::

::: solution exr:lziv-zeros
Ta có $\kappa(n, 0)^2 = \prod_{i=1}^n \frac{(2i - 1)^2}{(2i)^2}$.

Với cận dưới, ta dùng $(2i - 1)^2 = 4i(i - 1) + 1 \ge 4 i (i - 1)$ với $i \ge 2$. Các thừa số này ít nhất bằng $\frac{i - 1}i$, và tích của chúng ít nhất bằng $\frac1n$. Thừa số ứng với $i = 1$ là $\frac14$.

Với cận trên, ta dùng $(2i)^2 \ge (2i - 1)(2i + 1)$. Mỗi thừa số không vượt quá $\frac{2i - 1}{2i + 1}$, và tích của các số này là $\frac1{2n + 1}$.

Đồng xu tốt nhất cho văn bản này gán cho văn bản xác suất 1, nên độ hối tiếc là $-\log \kappa(n, 0)$. Số này nằm giữa $\frac12 \log (2n + 1)$ và $\frac12 \log (4n) = \frac12 \log n + 1$.
:::

::: solution exr:lziv-round
1. Hàm lôgarit là hàm lõm, nên theo @thm:jensen
$$ D(p \,\Vert\, q) \le \log \Big( \frac{t^2}\theta + \frac{(1 - t)^2}{1 - \theta} \Big) = \log \Big( 1 + \frac{(t - \theta)^2}{\theta (1 - \theta)} \Big) , $$
và $\log(1 + z) \le z \log e$.

2. Đặt $t = \frac kn$. Mã theo đồng xu $\theta_j$ phải trả nhiều hơn đồng xu tốt nhất $n D(p \,\Vert\, q)$ bit. Với mỗi $t$ trong $[0, 1]$ có một $\theta_j$ sao cho $\lvert t - \theta_j \rvert \le \frac1{2M} \le \frac1{2 \sqrt n}$. Vậy chi phí của việc làm tròn không vượt quá $n \log e \cdot \frac1{4n} \cdot \frac1{\theta_j (1 - \theta_j)}$.

Với $n = 1000$ ta có $M = 32$, và số $j$ tốn 5 bit. Giá trị gần 0.1 nhất là $\theta_4 = \frac{3.5}{32} = 0.109$. Việc làm tròn tốn $1000 \cdot D = 0.67$ bit, và cận trên là 3.70. Vậy chi phí thêm là 5.67 bit. Với một $t$ cố định giữa 0 và 1, toàn bộ cái giá là $\log M = \frac12 \log n$ cộng với một số bị chặn.

3. Giá trị gần nhất là $\theta_1 = \frac1{2M}$. Văn bản tốn $n \log \frac1{1 - 1/(2M)}$ bit, tức là khoảng $\frac{\sqrt n}2 \log e$. Với $n = 1000$, số này là 22.7 bit. Lưới giá trị quá thưa ở gần hai đầu. Một lưới dày hơn ở đó, ví dụ $\theta_j = \sin^2 \frac{\pi (j - 1/2)}{2M}$, khắc phục được điều này.
:::

::: solution exr:lziv-letters
1. Cho nguồn có các xác suất $p_1, \ldots, p_m$. Câu hỏi số $i$ được đặt ra khi chữ cái không phải là một trong $1, \ldots, i - 1$, và theo nguồn, câu trả lời là “có” với xác suất $r_i = \frac{p_i}{p_i + \cdots + p_m}$. (Nếu mẫu số bằng 0 và nguồn cho văn bản một xác suất dương, thì câu hỏi này không bao giờ được đặt ra.) Xác suất của một chữ cái là tích các xác suất của các câu trả lời cho chữ cái đó. Vậy chi phí của văn bản theo nguồn là tổng theo $i$ của các chi phí của những câu trả lời cho câu hỏi số $i$, tính theo đồng xu $r_i$.

Giả sử câu hỏi số $i$ được đặt ra $n_i \le n$ lần. Nếu $n_i \ge 1$, thì theo @thm:lziv-kt, ước lượng của câu hỏi này phải trả nhiều hơn đồng xu $r_i$ không quá $\frac12 \log n_i + 1$ bit. Nếu $n_i = 0$, thì không có chi phí. Có $m - 1$ câu hỏi, nên tổng không vượt quá $(m - 1)(\frac12 \log n + 1)$.

2. Với một văn bản gồm $n$ chữ cái, các mẫu số là $\frac m2, 1 + \frac m2, \ldots, n - 1 + \frac m2$, dù các chữ cái theo thứ tự nào. Các tử số của chữ cái $a$ là $\frac12, \frac32, \ldots, n_a - \frac12$ theo thứ tự này, trong đó $n_a$ là số đếm của chữ cái này trong văn bản. Vậy tích chỉ phụ thuộc vào các số đếm.
:::

::: solution exr:lziv-rule-one
1. Đồng xu tốt nhất gán cho văn bản xác suất 1. Ước lượng Krichevsky-Trofimov có độ hối tiếc $-\log \kappa(n, 0)$, tức là khoảng $\frac12 \log (\pi n)$. Quy tắc kia cho $\frac1{n + 1}$, nên độ hối tiếc của quy tắc đó là $\log (n + 1)$, gần gấp đôi.

2. Gọi $a$ và $b$ là các số đếm. Ta có $\frac12 \cdot \frac32 \cdots (a - \frac12) = \frac{(2a)!}{4^a a!}$. Với giá trị của $q^*$ trong @eq:lziv-uniform-mixture,
$$ \frac{\kappa(a, b)}{q^*} = \frac{(2a)! \, (2b)!}{4^n a! \, b! \, n!} \cdot \frac{(n + 1)!}{a! \, b!} = (n + 1) \, \binom{2a}a 4^{-a} \, \binom{2b}b 4^{-b} . $$
Theo @thm:stirling, $\binom{2a}a 4^{-a} \sim \frac1{\sqrt{\pi a}}$ khi $a \to \infty$. Vậy thương này dần tới $\frac1{\pi \sqrt{t (1 - t)}}$. Quy tắc cộng 1 tốt hơn nếu thương nhỏ hơn 1, tức là nếu $t (1 - t) > \frac1{\pi^2}$. Các nghiệm của $t (1 - t) = \frac1{\pi^2}$ là 0.114 và 0.886. Vậy quy tắc cộng 1 thắng ở giữa hai nghiệm này. Văn bản của @sec:lziv-opening có $t = 0.1$, ở bên ngoài một chút, và ở đó ước lượng Krichevsky-Trofimov thắng 0.08 bit.
:::

::: solution exr:lziv-one-letter
1. Các cụm của văn bản gồm toàn số 0 có $1, 2, 3, \ldots$ chữ cái, và cụm cuối cùng có thể ngắn hơn và là cụm cũ. Vậy $c$ là số nhỏ nhất sao cho $1 + 2 + \cdots + c \ge n$. Điều kiện này có nghĩa là $c^2 + c \ge 2n$, nên $c \ge \frac{\sqrt{8n + 1} - 1}2$. Với bất kỳ văn bản nào, cụm số $j$ có nhiều nhất $j$ chữ cái, theo câu trả lời thứ ba cho @sec:lziv-parsing. Vậy $\frac{c (c + 1)}2 \ge n$ đúng với mỗi văn bản.

2. Vì $\sqrt{8n + 1} \le \sqrt{8n} + 1$, ta có $c < \sqrt{2n} + 1$. Khi bảng chữ cái có hai chữ cái, @eq:lziv-length cho một chi phí không vượt quá $\frac{\sqrt{2n} + 1}n \big( \log (\sqrt{2n} + 1) + 2 \big)$ cho mỗi chữ cái, và số này dần tới 0.
:::

::: solution exr:lziv-period
1. Với mỗi độ dài, trong văn bản chỉ có hai từ khác nhau, một từ bắt đầu bằng 0 và một từ bắt đầu bằng 1. Gọi $c'$ là số cụm, không kể cụm cuối cùng nếu cụm đó là cụm cũ. Các cụm này đôi một khác nhau, nên tổng các độ dài của chúng ít nhất bằng tổng $1 + 1 + 2 + 2 + \cdots$ có $c'$ số hạng. Với $c' = 2j$, tổng này là $j (j + 1)$, và với $c' = 2j + 1$, tổng này là $(j + 1)^2$. Cả hai đều lớn hơn $\frac{c'^2}4$. Vậy $c' < 2 \sqrt n$ và $c < 2 \sqrt n + 1$. Theo @eq:lziv-length, chi phí cho mỗi chữ cái dần tới 0. Tốc độ entropy cũng bằng 0, vì $H(X^n) = 1$.

2. Số các số 1 là $\frac n2$ hoặc $\frac{n \pm 1}2$. Độ hối tiếc ít nhất bằng 0, nên chi phí ít nhất bằng $n \, h(\frac kn)$, và số này là $n (1 - o(1))$. Vậy chi phí là khoảng 1 bit cho mỗi chữ cái.
:::

::: solution exr:lziv-clock
1. Phân phối đều là phân phối dừng: người ấy đến mỗi giờ từ hai giờ bên cạnh với các xác suất $p$ và $1 - p$. Xích tối giản, nên với phân phối ban đầu này, xích là một nguồn ergodic (@prop:aepr-chains-ergodic). Theo @thm:lziv-kac, thời gian trung bình là 12 với mỗi giờ, dù $p$ là bao nhiêu. Người ấy không nhớ những gì xảy ra trước lúc xuất phát, nên trung bình từ một điểm xuất phát cố định cũng là 12.

2. Sau một số 0, chữ cái tiếp theo là 0 với xác suất 0.9. Nếu chữ cái tiếp theo là 1, xích chờ ở trạng thái 1, và $\mathbb{P}(R = r \mid X_1 = 0) = 0.1 \cdot 0.6^{r - 2} \cdot 0.4$ với $r \ge 2$. Kỳ vọng là $0.9 + 0.1 \cdot (1 + \frac1{0.4}) = 1.25$. Bổ đề Kac cho $\frac1{0.8} = 1.25$.
:::

::: solution exr:lziv-integers
1. Sau khi nhận được $d$, bên đọc biết rằng có $d - 1$ chữ số theo sau. Với $d = \lfloor \log k \rfloor + 1 \le 1 + \log k$ và @eq:lziv-integers áp dụng cho $d$, độ dài không vượt quá
$$ \log k + \log (1 + \log k) + 2 \log \big( 1 + \log (1 + \log k) \big) + 1 . $$

2. Theo @thm:srcd-mcmillan, $\sum_k 2^{-\ell(k)} \le 1$ với một mã giải mã được duy nhất. Nếu $\ell(k) \le \log k + c$, thì $2^{-\ell(k)} \ge 2^{-c} \cdot \frac1k$. Tổng của các số $\frac1k$ là vô hạn (@prop:harmonic-diverges).

3. Lần này $2^{-\ell(k)} \ge 2^{-c} \cdot \frac1{k \log k}$ với $k \ge 2$. Các số $\frac1{k \log k}$ giảm. Theo @prop:ser-condensation, tổng của chúng hữu hạn khi và chỉ khi tổng của $2^j \cdot \frac1{2^j j} = \frac1j$ theo $j \ge 1$ hữu hạn, mà tổng này thì vô hạn.
:::

::: solution exr:lziv-betting
1. Gọi $q_i(x_i)$ là phần của số tiền được đặt vào bit xuất hiện ở lượt $i$. Số tiền được nhân với $2 q_i(x_i)$. Sau $n$ bit, số tiền là $2^n \prod_i q_i(x_i)$. Các phần này có thể phụ thuộc vào các bit đứng trước, và trước mỗi bit chúng có tổng bằng 1. Vậy tích của chúng là một phân phối $q$ trên $\{0, 1\}^n$; để thấy điều này, ta lấy tổng theo bit cuối cùng trước. Lôgarit của số tiền là $n - \log \frac1{q(x^n)}$.

2. Chi phí của văn bản là 474.31 bit, nên lôgarit là 525.69. Tính ra, số tiền được nhân đôi 525.69 lần. Một người chơi biết xác suất 0.1 ngay từ đầu thì nhân đôi được 531.00 lần.
:::

::: solution exr:lziv-orders
1. Ta có $q(x^n) \ge 2^{-j-1} q_j(x^n)$. Hãy lấy lôgarit của nghịch đảo của hai vế.

2. Giả sử nguồn là nguồn dừng. Cho $k \ge 0$, và gọi $Q(\cdot \mid s)$ là phân phối có điều kiện của $X_{k+1}$ khi biết $X^k = s$. Theo phần 1 và @prop:lziv-contexts, chi phí theo $q$ không vượt quá
$$ \sum_{i=k+1}^n \log \frac1{Q(X_i \mid X_{i-k} \ldots X_{i-1})} + 2k + 1 + 2^k \Big( \frac12 \log n + 1 \Big) . $$
Nguồn là nguồn dừng, nên kỳ vọng của mỗi số hạng trong tổng là $H(X_{k+1} \mid X^k)$. Mã số học thêm nhiều nhất 2 bit. Hãy chia cho $n$. Giới hạn trên của chi phí trung bình cho mỗi chữ cái không vượt quá $H(X_{k+1} \mid X^k)$. Điều này đúng với mỗi $k$, và theo @thm:aepr-rate-exists, các số này giảm tới $\overline H$. Cận dưới $\overline H$ đúng với mỗi mã, như ta đã thấy sau @def:lziv-universal.

3. Sau các bit $x^i$, bit tiếp theo là 1 với xác suất
$$ \frac{\sum_j 2^{-j-1} q_j(x^i 1)}{\sum_j 2^{-j-1} q_j(x^i)} . $$
Đây là trung bình của các xác suất mà các ước lượng đưa ra, với các trọng số $2^{-j-1} q_j(x^i)$. Một bậc cho tới lúc này đã phỏng đoán tốt thì nhận một trọng số lớn. Thực chất, đây là một tổng hữu hạn: mọi bậc $j > i$ đã cho mỗi bit xác suất $\frac12$ và cũng cho bit tiếp theo xác suất đó, nên các bậc này gộp thành một số hạng với trọng số $2^{-i-1} \cdot 2^{-i}$.
:::

::: solution exr:lziv-return
1. Các khối gồm $n$ chữ cái tại các vị trí $1, 2, \ldots$ lập thành một nguồn dừng, và $R_n$ là thời gian cho tới khi khối đầu tiên quay lại. Theo @thm:lziv-kac, $\mathbb{E}(R_n \mid X^n = w) \le \frac1{p(w)}$. Bất đẳng thức Markov (@thm:markov-inequality) cho
$$ \mathbb{P}\Big( R_n > \frac{2^{n \varepsilon}}{p(w)} \,\Big|\, X^n = w \Big) \le 2^{-n \varepsilon} $$
với mỗi $w$. Hãy lấy trung bình theo $w$.

2. Biến cố này nói rằng $X_{r + i} = X_i$ với $i = 1, \ldots, n$. Hãy đi qua các chữ cái $X_{r+1}, X_{r+2}, \ldots, X_{r+n}$ theo thứ tự này. Khi đã biết mọi chữ cái đứng trước $X_{r+i}$, ta biết $X_i$, còn $X_{r+i}$ độc lập với các chữ cái đó. Vậy chữ cái này bằng $X_i$ với xác suất không vượt quá $\lambda$. Tích của $n$ thừa số như vậy không vượt quá $\lambda^n$. Vì $H > 0$, ít nhất hai chữ cái có xác suất dương, và $\lambda < 1$. Lập luận này dùng được với mọi $r \ge 1$.

3. *Phía trên.* Theo @thm:aepr-iid, $\frac1n \log \frac1{p(X^n)} \to H$ theo xác suất. Kết hợp với phần 1, xác suất để $\frac1n \log R_n > H + 2 \varepsilon$ dần tới 0.

*Phía dưới.* Cho $0 < 2 \varepsilon < H$, và gọi $G_n$ là biến cố $p(X^n) \le 2^{-n (H - \varepsilon)}$. Xác suất của biến cố này dần tới 1. Với $r \ge n$, khối tại vị trí $r + 1$ độc lập với $X^n$, nên
$$ \mathbb{P}\big( G_n, \ X_{r+1} \ldots X_{r+n} = X^n \big) = \sum_w p(w)^2 \le 2^{-n (H - \varepsilon)} , $$
trong đó tổng lấy theo các từ có $p(w) \le 2^{-n(H - \varepsilon)}$. Cộng các xác suất này theo các số $r$ từ $n$ đến $2^{n (H - 2 \varepsilon)}$, và dùng phần 2 với $r < n$. Vậy
$$ \mathbb{P}\big( G_n, \ R_n \le 2^{n (H - 2 \varepsilon)} \big) \le n \lambda^n + 2^{-n \varepsilon} \to 0 . $$
:::

::: solution exr:lziv-long
1. Tại chỗ bắt đầu của một từ $w$ trong danh sách, mọi từ ngắn hơn đã là các cụm ở phía trước, còn $w$ thì chưa. Vậy từ mới ngắn nhất bắt đầu ở đó là $w$. Có $2^j$ từ gồm $j$ bit, nên
$$ c = \sum_{j=1}^k 2^j = 2^{k+1} - 2 , \qquad n = \sum_{j=1}^k j \, 2^j = (k - 1) \, 2^{k+1} + 2 . $$

2. Ta có $\log c = k + 1 + \log (1 - 2^{-k})$. Với $0 \le z \le \frac12$, hàm lõm $\log (1 - z)$ ít nhất bằng $-2z$. Vậy $c \log c \ge c (k + 1) - c \, 2^{1 - k} > c (k + 1) - 4$. Khi đó
$$ c \log c - n > (k + 1) 2^{k+1} - 2 (k + 1) - 4 - (k - 1) 2^{k+1} - 2 = 2^{k+2} - 2k - 8 . $$
Với $k = 2$, số này là 4, và nó tăng theo $k$. Ví dụ, $k = 2$ cho $n = 10$, $c = 6$ và $c \log c = 15.5$. Vì $c (k + 1) \ge c \log c > n$ và $\frac{c (k + 1)}n \to 1$, ta cũng có $\frac{c \log c}n \to 1$.

3. Mô hình bậc 0 với các xác suất $\frac12, \frac12$ có chi phí $n$ trên mỗi văn bản. Vậy mọi số thay cho $\eta_0(n)$ phải ít nhất bằng
$$ \frac{c \log c - n}n > \frac{2^{k+2} - 2k - 8}{(k - 1) 2^{k+1} + 2} . $$
Ta nhân vế phải với $\log n$, trong đó $\log n$ bằng $k + 1 + \log(k - 1)$, sai khác một số hạng dần tới 0. Tích dần tới 2 khi $k \to \infty$. Vậy tích lớn hơn $2 - \varepsilon$ với vô số giá trị của $n$.
:::

::: solution exr:lziv-best-law
1. Theo @eq:lziv-best-coin, đồng xu tốt nhất gán cho từ $x^n$ có $k$ số 1 xác suất $2^{-n h(k/n)}$. Tổng của các số này theo tất cả các từ là $S_n$. Vậy $q(x^n) = \frac{2^{-n h(k/n)}}{S_n}$ là một phân phối, và độ hối tiếc của phân phối này là $\log S_n$ với mỗi từ. Bất kỳ phân phối nào khác có giá trị nhỏ hơn $q$ tại một từ nào đó, và tại từ ấy độ hối tiếc của phân phối đó lớn hơn $\log S_n$.

2. Viết $j! = s_j \sqrt{2 \pi j} \, (\frac je)^j$ với $j \ge 1$. Theo @thm:stirling, $s_j \to 1$. Với $1 \le k \le n - 1$, các lũy thừa triệt tiêu, và
$$ \binom nk 2^{-n h(k/n)} = \frac{s_n}{s_k s_{n-k}} \, \sqrt{\frac n{2 \pi k (n - k)}} = \frac{s_n}{s_k s_{n-k}} \cdot \frac1{\sqrt{2 \pi n}} \, f\Big( \frac kn \Big) , \qquad f(t) = \frac1{\sqrt{t (1 - t)}} . $$

Trước hết ta bỏ qua các số $s$. Hàm $f$ giảm trên $(0, \frac12]$ và tăng trên $[\frac12, 1)$. Vậy ta có thể so sánh tổng $\frac1n \sum_{k=1}^{n-1} f(\frac kn)$ với tích phân, trên từng đoạn một. Tổng này không vượt quá $\int_0^1 f$, và ít nhất bằng $\int_{1/n}^{1 - 1/n} f$ trừ đi số hạng $\frac1n \max(f)$ trên các đoạn kề với $\frac12$, và số hạng này dần tới 0. Vậy tổng dần tới $\int_0^1 f(t) \, dt = \pi$, một giá trị có trong chứng minh của @prop:lziv-kt-product. Do đó
$$ \frac1{\sqrt{2 \pi n}} \sum_{k=1}^{n-1} f\Big( \frac kn \Big) \sim \frac{\pi n}{\sqrt{2 \pi n}} = \sqrt{\frac{\pi n}2} . $$

Bây giờ cho $\varepsilon > 0$. Có một số $K$ sao cho $\frac{s_n}{s_k s_{n-k}}$ nằm giữa $1 - \varepsilon$ và $1 + \varepsilon$ với mọi $n$ và $k$ thỏa mãn $K \le k \le n - K$. Tổng $S_n$ có nhiều nhất $2K$ số hạng khác. Mỗi số hạng này là xác suất của một số đếm, nên không vượt quá 1. Khi bỏ các số $s$, các số hạng ấy cũng bị chặn. Vậy chúng làm tổng thay đổi một lượng bị chặn, còn $\sqrt{\pi n/2} \to \infty$. Từ đó $S_n \sim \sqrt{\pi n/2}$, và lấy lôgarit ta được khẳng định.

3. Ta có $S_2 = 1 + 2 \cdot \frac14 + 1 = \frac52$, nên giá trị nhỏ nhất có thể của độ hối tiếc lớn nhất là $\log \frac52 = 1.322$. Ước lượng Krichevsky-Trofimov có $\kappa(2, 0) = \frac38$ và $\kappa(1, 1) = \frac18$. Các độ hối tiếc của ước lượng này là $\log \frac83 = 1.415$ và $\log 8 - 2 = 1$, nên độ hối tiếc lớn nhất là 1.415.

Với $n = 1000$ ta được $\log S_n = 5.333$, còn $\frac12 \log (500 \pi) = 5.309$. Phân phối này tốt, nhưng các giá trị của nó cho các văn bản có độ dài $n$ và $n + 1$ không khớp với nhau, nên khi chưa biết $n$, ta không thể dùng phân phối này cho từng chữ cái một. Xie và Barron nghiên cứu chi tiết các phân phối như vậy [@xiebarron2000].
:::

::: solution exr:lziv-files
Chúng tôi đã dùng các hàm `Parse`, `CodeLength` và `Cost` trong `examples/P5/universal/`, và `Chain(1, 100000)` cho tệp thứ hai. Bảng cho số bit trên mỗi byte. Các cột từ 0 đến 3 là các ước lượng có ngữ cảnh gồm chừng ấy byte, với giá trị ban đầu $\frac12$.

| Tệp | Số byte | Số cụm | Lempel-Ziv | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| các số | 108894 | 20036 | 3.931 | 3.357 | 3.241 | 3.629 | 4.940 |
| xích | 100000 | 5622 | 1.099 | 0.735 | 0.591 | 0.609 | 0.638 |
| các tích | 144696 | 22317 | 3.321 | 3.525 | 2.833 | 2.768 | 3.396 |

Với giá trị ban đầu $\frac1{32}$, các ước lượng cho:

| Tệp | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| các số | 3.346 | 3.161 | 3.200 | 3.900 |
| xích | 0.722 | 0.569 | 0.571 | 0.575 |
| các tích | 3.517 | 2.756 | 2.402 | 2.441 |

Mỗi ước lượng phải học được rằng phần lớn trong 256 byte không xuất hiện. Với giá trị ban đầu $\frac12$, lúc bắt đầu mỗi ngữ cảnh, các byte không bao giờ xuất hiện có tổng các số đếm từ 121 đến 127, và các ngữ cảnh dài lặp lại cái giá này nhiều lần. Giá trị $\frac1{32}$ làm cho cái giá này nhỏ hơn. Với xích, bậc 1 là bậc đúng, và với $\frac1{32}$, ước lượng bậc 1 đạt tới tốc độ 0.569. Mã Lempel-Ziv trả 8 bit cho mỗi chữ cái mới và ở đây mất thêm nhiều hơn. Tất cả các số từ 1 đến 20000 xếp theo thứ tự có một mô tả ngắn, nhưng không mã nào trong bảng tìm ra mô tả đó, vì không mã nào biết đếm.
:::

::: solution exr:lziv-lean-order
Hai văn bản là hoán vị của nhau nếu ta có thể đi từ văn bản này tới văn bản kia bằng các phép đổi chỗ hai chữ cái kề nhau. Kiểu `List.Perm` có một trường hợp cho mỗi loại bước. Khi đổi chỗ hai bit khác nhau, cả hai tích chứa cùng ba thừa số, và `ring` so sánh chúng. Các số đếm $a$ và $b$ phải được để tự do trong phép quy nạp, vì chúng thay đổi khi một bit được đọc.

```lean
import Mathlib.Data.List.Perm.Basic
import Mathlib.Tactic

def kt : ℕ → ℕ → List Bool → ℚ
  | _, _, [] => 1
  | a, b, false :: x => (a + 1 / 2) / (a + b + 1) * kt (a + 1) b x
  | a, b, true :: x => (b + 1 / 2) / (a + b + 1) * kt a (b + 1) x

theorem kt_perm {x y : List Bool} (h : x.Perm y) (a b : ℕ) :
    kt a b x = kt a b y := by
  induction h generalizing a b with
  | nil => rfl
  | cons c _ ih => cases c <;> simp only [kt, ih]
  | swap c d x =>
    cases c <;> cases d <;> simp only [kt] <;> push_cast <;> ring
  | trans _ _ ih₁ ih₂ => rw [ih₁, ih₂]

example : kt 0 0 [false, false, true, false] = 5 / 128 := by norm_num [kt]
```
:::
