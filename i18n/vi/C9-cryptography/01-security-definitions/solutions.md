---
title: "Lời giải"
source: content/C9-cryptography/01-security-definitions/solutions.md
source_hash: "9129f14a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:secd-opening
1. Nó có $26^5 = 11881376$ khóa. Kẻ tấn công giải 5 hệ mã dịch chuyển, mỗi hệ có 26 khóa, nên nó thử 130 chữ cái.
2. Các số lần xuất hiện là 3, 2 và 1, cả sau phép thay thế. Vậy $I = (3 \cdot 2 + 2 \cdot 1 + 0)/(6 \cdot 5) = 8/30 = 0.267$.
3. Có, với một tập $\mathcal{K}$ gồm một phần tử. Ai đọc chương trình thì biết $\mathrm{Dec}$ và khóa duy nhất, và giải mã được mọi thông điệp của mọi khách hàng. Không khẳng định an toàn nào tuân theo nguyên lý Kerckhoffs đúng cho nó.
:::

::: answer chk:secd-perfect
1. Lấy $m = \texttt{AA}$, $m' = \texttt{AB}$ và $c = \texttt{XX}$. Các xác suất là $1/26$ và 0.
2. Không. Nó có 255 khóa và 256 thông điệp, trái với phần 1 của @thm:secd-shannon. Kẻ tấn công thấy $c$ biết rằng $m \ne c$.
3. Nó cần ít nhất 7 khóa, theo @thm:secd-shannon. Đệm dùng một lần trên $\mathbb{Z}/7$ có 7.
:::

::: answer chk:secd-games
1. $p_0 = p_1 = 1$, $\Pr[b' = b] = 1/2$ và lợi thế là 0.
2. Theo @eq:secd-two-forms, $\Pr[b' = b] = 1/2 + (0.3 - 0.7)/2 = 0.3$, và lợi thế là $0.2$. Nó đổi chỗ hai câu trả lời 0 và 1 của mình.
3. Nó gửi $m_0 = \texttt{AA}$ và $m_1 = \texttt{AB}$, và trả lời 0 nếu hai chữ cái của $c$ bằng nhau. Phép dịch giữ các chữ cái bằng nhau vẫn bằng nhau và các chữ cái khác nhau vẫn khác nhau, nên nó luôn thắng.
:::

::: answer chk:secd-distinguish
1. $\Delta(X, Y) = \frac12(3 \cdot \frac1{12} + \frac14) = \frac14$. Một bộ phân biệt tốt nhất chỉ trả về 1 trên giá trị 4.
2. Khoảng cách đúng là $0.256150$. Chặn từ lập luận lai là một chặn trên, và không nhất thiết phải đạt được.
3. Một bộ phân biệt cho một bản sao với lợi thế $2^{-20}/2^{10} = 2^{-30}$, và nó còn lấy thêm $2^{10} - 1$ mẫu.
:::

::: answer chk:secd-efficient
1. Nó không hiệu quả, vì $\log_2 \lambda$ vượt mỗi số mũ cố định. Cũng vì lý do đó, nghịch đảo nhỏ hơn $\lambda^{-c}$ ngay khi $\log_2 \lambda \ge c$, nên nó không đáng kể.
2. Không. Với $c = 6$, chặn $\lambda^{-6}$ sai tại mọi lũy thừa của 2 lớn hơn 1, nên không có $\lambda_0$ nào.
3. Mỗi bước viết một ký tự, nên các thuật toán hiệu quả $\mathrm{Enc}$ và $\mathcal{A}$ chỉ đọc và viết được các xâu có độ dài đa thức.
:::

::: answer chk:secd-reductions
1. Mọi kẻ tấn công có thời gian $t$ có lợi thế không quá $100 \cdot 2^{-60}$ trong $\mathsf{G}$, nhỏ hơn $2^{-53}$.
2. $\mathcal{B}$ tự chọn $m$, nên nó biết $m$. Trò chơi $\mathsf{G}'$ chỉ giấu $\mathcal{B}$ bit $b$ và khóa. Với $\mathcal{A}$, điều quan trọng là nó thấy một bản mã có đúng phân phối.
3. Không, nó đi sai chiều. Nó cho một cuộc tấn công khi phân tích ra thừa số là dễ. Một chứng minh an toàn phải chỉ ra rằng ai phá được sơ đồ thì phân tích được ra thừa số.
:::

::: answer chk:secd-game-hopping
1. Nó cho $q(q-1)/2^{65}$, khoảng $1/2$. Chặn này ít có ích, vì khi đó hai trò chơi có thể khác nhau tới một nửa.
2. Hiệu không quá $2^{-80} + 0 + 2^{-80} + 2^{-79} = 2^{-78}$.
3. Nó lớn gấp 100 lần. Khi bình phương $\delta$, $\log(1/\delta)$ tăng gấp đôi, và số lần chạy cũng vậy.
:::

::: answer chk:secd-link-d12
1. Với đệm dùng một lần, mỗi cặp $(m, c)$ có một khóa. Câu trả lời là có với mỗi $m_0$ trong cả hai thế giới, nên nó không cho biết gì. Lập luận cần nhiều thông điệp hơn khóa.
2. Tính NP-khó vẫn cho phép có một thuật toán phá hệ mã với gần như mọi khóa và chỉ thất bại với vài khóa. Khi đó một người dùng có khóa ngẫu nhiên không an toàn.
3. Nó là chứng chỉ cho câu trả lời có. Phép kiểm tra tính $\mathrm{Dec}(k, c)$ và so sánh nó với $m$.
:::

## Bài tập

::: solution exr:secd-shift
Phép dịch đưa E tới L là 7, và lùi lại 7 bước cho MEETMEATTHEGATEATNOON, tức là MEET ME AT THE GATE AT NOON. Phép dịch đưa E tới A là 22, và lùi lại 22 bước cho một văn bản bắt đầu bằng XPPEXP, không phải tiếng Anh. Vậy khóa là 7, chữ H.
:::

::: solution exr:secd-two-time
1. $c_1 c_2^{-1} = m_1 k (m_2 k)^{-1} = m_1 k k^{-1} m_2^{-1} = m_1 m_2^{-1}$.
2. $k = m_1 \oplus c_1 = 00111 \oplus 01101 = 01010$, và $m_2 = c_2 \oplus k = 11100 \oplus 01010 = 10110$. Để thử lại, $c_1 \oplus c_2 = 10001 = m_1 \oplus m_2$.
3. Định lý nói về một thông điệp dưới một khóa. Hai thông điệp gộp lại là một thông điệp của $G \times G$. Tập đó có $\lvert G \rvert^2$ phần tử mà chỉ có $\lvert G \rvert$ khóa, nên với $\lvert G \rvert > 1$, @thm:secd-shannon loại trừ độ mật hoàn hảo.
:::

::: solution exr:secd-negligible-six
Các hàm 1, 3 và 4 là không đáng kể. Với một hàm $2^{-g(\lambda)}$, điều kiện @eq:secd-negligible là $g(\lambda) \ge c \log_2 \lambda$ với mọi $\lambda$ đủ lớn.

1. Ở đây $g = \lambda/100$, vượt mỗi bội của $\log_2 \lambda$.
2. Nó sai với $c = 101$.
3. Ở đây $g = \sqrt\lambda - 50 \log_2 \lambda$, và $\sqrt\lambda$ vượt $(50 + c) \log_2 \lambda$ với mỗi $c$.
4. Ở đây $g = (\log_2 \lambda)^2$, và $\log_2 \lambda \ge c$ với $\lambda \ge 2^c$.
5. Đây là $\lambda^{-10}$, sai với $c = 11$.
6. Nó sai với $c = 4$ tại mọi $\lambda > 1$ lẻ. Các $\lambda$ chẵn không giúp gì, vì điều kiện nói về mọi $\lambda$ đủ lớn.
:::

::: solution exr:secd-two-forms
Theo công thức xác suất toàn phần và $\Pr[b = 0] = \Pr[b = 1] = \frac12$,
$$ \Pr[b' = b] = \tfrac12 \Pr[b' = 0 \mid b = 0] + \tfrac12 \Pr[b' = 1 \mid b = 1] = \tfrac12 (1 - p_0) + \tfrac12 p_1 . $$
Trừ đi $\frac12$ và lấy giá trị tuyệt đối. Bit cân đối cho hai trọng số $\frac12$. Nếu $\Pr[b = 1] = 0.9$, kẻ tấn công luôn trả lời 1 có $p_0 = p_1 = 1$ và đúng với xác suất $0.9$, dù nó không biết được gì.
:::

::: solution exr:secd-tv-map
Cho $\mathcal{D}$ là một bộ phân biệt tốt nhất giữa $f(X)$ và $f(Y)$, tồn tại theo @prop:secd-tv-optimal. Thuật toán $\mathcal{D}'(x) = \mathcal{D}(f(x))$ là một bộ phân biệt giữa $X$ và $Y$, vì các lựa chọn ngẫu nhiên của $f$ độc lập với đầu vào. Lợi thế của nó là lợi thế của $\mathcal{D}$. Vậy $\Delta(f(X), f(Y)) = \mathrm{Adv}(\mathcal{D}) = \mathrm{Adv}(\mathcal{D}') \le \Delta(X, Y)$.

Nếu $f$ là đơn ánh và không có lựa chọn ngẫu nhiên, có một ánh xạ $g$ từ $T$ đến $S$ sao cho $g(f(x)) = x$ với mọi $x$. Bất đẳng thức cho $g$ cho $\Delta(X, Y) \le \Delta(f(X), f(Y))$, nên đẳng thức xảy ra. Với ví dụ, cho $X = 0$ và $Y = 1$ luôn luôn, và cho $f$ là hàm hằng.
:::

::: solution exr:secd-negligible-rules
1. Cho trước $c$. Chọn $\lambda_0 \ge 2$ sao cho $\nu$ và $\nu'$ không quá $\lambda^{-(c+1)}$ từ $\lambda_0$ trở đi. Khi đó $\nu(\lambda) + \nu'(\lambda) \le 2\lambda^{-(c+1)} \le \lambda^{-c}$, vì $\lambda \ge 2$. Với $\mu \le \nu$, $\lambda_0$ của $\nu$ dùng được.
2. Có các số nguyên dương $C$ và $d$ với $p(\lambda) \le C\lambda^d$ với mọi $\lambda \ge 1$: lấy $d$ ít nhất bằng bậc và $C$ ít nhất bằng tổng các giá trị tuyệt đối của các hệ số. Chọn $\lambda_0 \ge C$ sao cho $\nu(\lambda) \le \lambda^{-(c + d + 1)}$ từ $\lambda_0$ trở đi. Khi đó $p(\lambda)\nu(\lambda) \le C\lambda^{-c-1} \le \lambda^{-c}$.
3. Tổng có không quá $p(\lambda)$ số hạng, và mỗi số hạng không quá $\nu(\lambda)$. Vậy nó không quá $p(\lambda)\nu(\lambda)$. Quy tắc 2 và phần thứ hai của quy tắc 1 kết thúc chứng minh, với $\lambda_0$ của quy tắc 2.
:::

::: solution exr:secd-five-messages
1. Lấy $m = 0$, $m' = 1$ và $c = 4$. Thông điệp 0 cần khóa 4, khóa này không có, nên xác suất của nó là 0. Thông điệp 1 cần khóa 3, nên xác suất của nó là $1/4$.
2. Bản mã của $m$ phân phối đều trên bốn phần tử khác $m + 4$. Với $m \ne m'$, hai phân phối chỉ khác nhau tại $m + 4$ và $m' + 4$, mỗi chỗ $1/4$. Vậy khoảng cách của chúng là $\frac12(\frac14 + \frac14) = \frac14$. Với $m = m'$, nó bằng 0. Theo @prop:secd-tv-optimal, hiệu tốt nhất giữa hai thế giới là $1/4$, và theo @prop:secd-two-forms, lợi thế tốt nhất là $1/8$. Một kẻ tấn công chọn ngẫu nhiên $m_0$ và $m_1$ có trung bình của các giá trị như vậy, nên nó không làm tốt hơn.
:::

::: solution exr:secd-difference
Chia $A$ và $B$ theo $F$. Vì $\Pr[A \setminus F] = \Pr[B \setminus F]$,
$$ \Pr[A] - \Pr[B] = \Pr[A \cap F] - \Pr[B \cap F] . $$
Cả hai số hạng ở vế phải nằm giữa 0 và $\Pr[F]$, nên hiệu của chúng nằm giữa $-\Pr[F]$ và $\Pr[F]$. Với ví dụ, tung một đồng xu cân đối, cho $A = F$ là biến cố ra mặt ngửa, và cho $B$ rỗng. Khi đó $A \setminus F$ và $B \setminus F$ rỗng, và $\lvert \Pr[A] - \Pr[B] \rvert = \frac12 = \Pr[F]$.
:::

::: solution exr:secd-vigenere-game
1. Với $n \le t$, hệ mã cộng $n$ chữ cái đầu của khóa vào thông điệp. Các chữ cái này phân phối đều trên nhóm $(\mathbb{Z}/26)^n$. Vậy trên thông điệp, nó là đệm dùng một lần của nhóm này, và @thm:secd-one-time-pad cho dạng 3 của @prop:secd-perfect-forms. Các chữ cái khác của khóa không được dùng.
2. Các chữ cái thứ 1 và thứ $t + 1$ của thông điệp dịch theo cùng một chữ cái của khóa. Kẻ tấn công gửi $m_0 = \texttt{A} \cdots \texttt{AA}$ và $m_1 = \texttt{A} \cdots \texttt{AB}$, cả hai gồm $t + 1$ chữ cái. Nó trả lời 0 nếu chữ cái đầu và chữ cái cuối của $c$ bằng nhau, và 1 nếu không. Nó luôn đúng.
:::

::: solution exr:secd-runs
1. $128 \log 2/(2 \cdot 0.0001) = 443614.2$, nên cần 443615 lần chạy. $40 \log 2/(2 \cdot 0.0025) = 5545.2$, nên cần 5546 lần chạy.
2. Cả $n$ lần chạy thất bại với xác suất $(1 - \varepsilon)^n \le e^{-\varepsilon n}$, và số này không quá $\delta$ với $n \ge \log(1/\delta)/\varepsilon$. Với các số đã cho, $40 \log 2/0.1 = 277.3$, nên 278 lần chạy là đủ thay cho 1387.
3. Trong phép tìm kiếm, một lần thành công là xong việc, và phép thử cho thấy điều đó. Trong phép bỏ phiếu, không thể kiểm tra một câu trả lời riêng lẻ nào. Số câu trả lời đúng trội hơn khoảng $2\varepsilon n$, và nó phải lớn hơn dao động ngẫu nhiên, có cỡ $\sqrt n$. Điều này cần $n$ có cỡ $1/\varepsilon^2$.
:::

::: solution exr:secd-shannon-second
Cho $N = \lvert \mathcal{K} \rvert = \lvert \mathcal{M} \rvert = \lvert \mathcal{Y} \rvert$. Sau @thm:secd-shannon ta đã thấy rằng $\mathrm{Enc}$ không dùng lựa chọn ngẫu nhiên nào khi $\lvert \mathcal{M} \rvert = \lvert \mathcal{Y} \rvert$.

Cho khóa phân phối đều và cho mỗi cặp $(m, c)$ có đúng một khóa. Khi đó $\Pr[\mathrm{Enc}(K, m) = c] = 1/N$ với mọi $m$ và $c$, và dạng 3 của @prop:secd-perfect-forms đúng.

Giờ cho hệ mã có độ mật hoàn hảo. Với một khóa cố định, ánh xạ $m \mapsto \mathrm{Enc}(k, m)$ là đơn ánh theo tính đúng của hệ mã, và do đó nó là một song ánh từ $\mathcal{M}$ đến $\mathcal{Y}$. Cố định $c \in \mathcal{Y}$. Dưới bất kỳ khóa nào cũng có một thông điệp đi tới $c$, và theo @def:secd-cipher, mỗi khóa có một xác suất dương. Vậy $\Pr[\mathrm{Enc}(K, m) = c] > 0$ với một $m$ nào đó, và theo dạng 3 với mọi $m$. Với mỗi $m$, chọn một khóa $k_m$ có $\mathrm{Enc}(k_m, m) = c$. Theo chứng minh của phần 1, các khóa $k_m$ khác nhau. Có $N$ khóa như vậy, nên mọi khóa đều là một $k_m$ nào đó. Nếu một khóa $k$ đưa $m$ tới $c$ và $k = k_{m'}$, thì $m = \mathrm{Dec}(k, c) = m'$. Vậy $k_m$ là khóa duy nhất cho cặp $(m, c)$. Do đó $\Pr[K = k_m] = \Pr[\mathrm{Enc}(K, m) = c]$, và theo dạng 3, số này như nhau với mọi $m$. Cả $N$ khóa có cùng xác suất, nên khóa phân phối đều.
:::

::: solution exr:secd-indist-equivalence
1. Cho $\mathcal{D}$ là một bộ phân biệt hiệu quả, và viết $a_X(\lambda) = \Pr[\mathcal{D}(1^\lambda, X_\lambda) = 1]$, và tương tự với $a_Y$, $a_Z$. Tính phản xạ: $\lvert a_X - a_X \rvert = 0$. Tính đối xứng: $\lvert a_X - a_Y \rvert = \lvert a_Y - a_X \rvert$. Tính bắc cầu: chính $\mathcal{D}$ đó, với cùng thời gian, là một bộ phân biệt cho cả ba cặp, và $\lvert a_X - a_Z \rvert \le \lvert a_X - a_Y \rvert + \lvert a_Y - a_Z \rvert$. Cả hai số hạng không đáng kể theo giả thiết, và quy tắc 1 của @prop:secd-negligible-rules áp dụng được.
2. Cho $\mathcal{D}$ là một bộ phân biệt hiệu quả cho các ảnh. Cho $\mathcal{D}'(1^\lambda, z) = \mathcal{D}(1^\lambda, f(1^\lambda, z))$. Thời gian của nó không quá tổng hai đa thức của $f$ và $\mathcal{D}$, nên nó hiệu quả. Lợi thế của nó giữa $X$ và $Y$ là lợi thế của $\mathcal{D}$ giữa các ảnh, và nó không đáng kể. Các ảnh là các xâu có độ dài đa thức, vì $f$ không có thời gian để viết nhiều hơn.
3. Với mỗi $\lambda$, @prop:secd-tv-optimal chặn lợi thế của mọi $\mathcal{D}$ bởi $\Delta(X_\lambda, Y_\lambda)$. Quy tắc 1 của @prop:secd-negligible-rules áp dụng được.

Với một chuỗi gồm $\lambda$ bước, bất đẳng thức tam giác cho một tổng gồm $\lambda$ hàm. Mỗi hàm không đáng kể, nhưng các $\lambda_0$ của chúng có thể lớn dần từ bước này sang bước khác, như trong @pit:secd-common-bound. Ta cần một chặn chung, chẳng hạn từ một bộ phân biệt lấy một bước ngẫu nhiên.
:::

::: solution exr:secd-approximate-secrecy
Với một bản mã $c$, cho $S(c) = \{\mathrm{Dec}(k', c) : k' \in \mathcal{K}\}$. Nó có không quá $\lvert \mathcal{K} \rvert$ phần tử. Cố định một thông điệp $u$ và cho $C = \mathrm{Enc}(K, u)$. Với một thông điệp $m$, cho $\mathcal{D}_m$ trả về 1 nếu $m \in S(c)$. Trên $\mathrm{Enc}(K, m)$, nó luôn trả về 1, theo tính đúng của hệ mã. Vậy giả thiết cho $\Pr[m \in S(C)] \ge 1 - \varepsilon$. Tổng theo mọi $m$ là
$$ (1 - \varepsilon) \lvert \mathcal{M} \rvert \le \sum_{m \in \mathcal{M}} \Pr[m \in S(C)] = \mathbb{E}\bigl[\lvert S(C) \cap \mathcal{M} \rvert\bigr] \le \lvert \mathcal{K} \rvert . $$
Với $\lvert \mathcal{K} \rvert = 2^{128}$ và $\lvert \mathcal{M} \rvert = 2^{256}$, điều này cho $\varepsilon \ge 1 - 2^{-128}$. Vậy với một cặp thông điệp nào đó, một kẻ tấn công không giới hạn thời gian gần như luôn đúng. Cho phép một sai số nhỏ không cứu được các khóa ngắn. Chỉ có giới hạn thời gian mới làm được.
:::

::: solution exr:secd-one-not-two
1. Cho $u \ne v$ là các thông điệp. $\mathcal{A}$ gửi các cặp $(u, u)$ và $(u, v)$. Với $b = 0$, hai bản mã bằng nhau, vì $\mathrm{Enc}$ không dùng lựa chọn ngẫu nhiên nào. Với $b = 1$, chúng khác nhau theo tính đúng của hệ mã. Vậy $\mathcal{A}$ luôn đúng.
2. Với một thông điệp: cho $\mathcal{A}$ tấn công hệ mã mới. $\mathcal{B}$ tấn công hệ mã cũ. Nó chuyển tiếp $m_0$ và $m_1$, nhận $c$, chọn $j \leftarrow \{0, 1\}$ và $r \leftarrow \{0, 1\}^\kappa$, đưa $(c, j, r)$ cho $\mathcal{A}$ và trả về câu trả lời nhận được. Trong hệ mã mới, $r_0$ phân phối đều và độc lập với $k$, và $r_1 = r_0 \oplus k$ cũng vậy. Vậy $r_j$ phân phối đều và độc lập với $k$, $m_b$, $j$ và $c$, và $\mathcal{A}$ thấy đúng phân phối. Do đó $\mathrm{Adv}(\mathcal{B}) = \mathrm{Adv}(\mathcal{A})$, với độ hao hụt 1. Với hai thông điệp: $\mathcal{A}$ lại gửi $(u, u)$ và $(u, v)$. Với xác suất $\frac12$, hai bit $j$ khác nhau. Khi đó nó tính $k = r_0 \oplus r_1$ và giải mã bản mã thứ hai, nên nó đúng. Nếu không, nó trả lời bằng một đồng xu cân đối. Nó đúng với xác suất $\frac12 + \frac12 \cdot \frac12 = \frac34$, và lợi thế của nó là $\frac14$.
3. Các biến lai là các bản mã của $(m_0, m_0')$, $(m_1, m_0')$ và $(m_1, m_1')$. Với bước thứ nhất, $\mathcal{B}$ nhận một bản mã của $m_0$ hoặc $m_1$ dưới một khóa ẩn $k$. Sau đó nó phải đưa cho $\mathcal{A}$ một bản mã của $m_0'$ dưới cùng $k$. Nó không làm ra được bản mã này, và trò chơi một thông điệp không cung cấp nó. Cả hai bước thất bại vì lý do này.
:::

::: hint exr:secd-unicity
1. Một khóa sai cho một từ phân phối đều, từ này có nghĩa với xác suất $2^{rn}/26^n$. Kỳ vọng là tuyến tính, nên không cần tính độc lập của các khóa.
2. Bỏ $-1$ và lấy lôgarit cơ số 2: chặn là $2^{\log_2 26! - n(\log_2 26 - r)}$, và $-1$ làm cho bất đẳng thức là ngặt. Với $\log_2 26! = 88.38$ và $\log_2 26 = 4.700$, bạn được $n_0 = 88.38/3.200 = 27.6$, vậy 28 chữ cái.
3. $n_0 = 168.5$, vậy 169 chữ cái. Văn bản của chương này có 541.
4. Đệm dùng một lần có $26^n$ khóa, nên $\log_2 26^n - n(\log_2 26 - r) = rn$ tăng theo $n$. Với $r > 0$, không độ dài nào là đủ. Về điểm yếu, hãy để ý rằng hai khóa chỉ khác nhau ở các chữ cái không có trong văn bản giải mã bản mã thành cùng một từ. Trong 28 chữ cái, nhiều chữ cái vắng mặt. Vậy ước lượng nên đếm các văn bản chứ không đếm các khóa.
:::

::: solution exr:secd-semantic-sampler
1. Bộ mô phỏng $\mathcal{A}'(1^\lambda, h)$ chọn một khóa mới $k'$ và trả về $\mathcal{A}(1^\lambda, \mathrm{Enc}(k', 0^{\ell(\lambda)}), h)$. Cho trước một bộ lấy mẫu, $\mathcal{B}$ lấy $(m, h, y)$, gửi $m_0 = 0^{\ell(\lambda)}$ và $m_1 = m$, chạy $\mathcal{A}$ trên $c$ và $h$, và trả lời 1 nếu đầu ra là $y$. Như trong chứng minh của @thm:secd-semantic, $p_1$ và $p_0$ là các xác suất thành công của $\mathcal{A}$ và của $\mathcal{A}'$, và hiệu của chúng là $2\,\mathrm{Adv}(\mathcal{B})$. Chứng minh không hề dùng việc $y$ là một hàm của $m$.
2. Cho $\mathcal{A}$ là một kẻ tấn công hiệu quả trong trò chơi một thông điệp. Bộ lấy mẫu chạy phần đầu của nó, phần này cho $m_0$, $m_1$ và trạng thái $\sigma$ của $\mathcal{A}$. Nó chọn $b \leftarrow \{0, 1\}$ và trả về $m = m_b$, $h = (m_0, m_1, \sigma)$ và $y = b$. Cho thuật toán có gợi ý là phần thứ hai của $\mathcal{A}$. Nó thành công với xác suất $\Pr[b' = b]$. Mọi $\mathcal{A}'$ chỉ thấy $h$, độc lập với $b$, nên nó thành công với xác suất không quá $\frac12$. Định nghĩa chỉ chặn một hiệu, nên hãy xét cả thuật toán trả về $1 - b'$. Nó thành công với xác suất $1 - \Pr[b' = b]$. Giả thiết cho $\Pr[b' = b] \le \frac12 + \nu(\lambda)$ và $1 - \Pr[b' = b] \le \frac12 + \nu'(\lambda)$ với $\nu$ và $\nu'$ không đáng kể. Vậy $\mathrm{Adv}(\mathcal{A}) \le \nu + \nu'$.
3. Với một thông điệp $m$, cho $g(m) = \Pr[\mathcal{A}(1^\lambda, \mathrm{Enc}(k, m)) = f(m)] - \Pr[\mathcal{A}(1^\lambda, \mathrm{Enc}(k', 0^{\ell(\lambda)})) = f(m)]$. Vì $m$ độc lập với các khóa, @eq:secd-semantic là $\lvert \mathbb{E}[g(m)] \rvert$ theo phân phối của $m$. Một trung bình có giá trị tuyệt đối ít nhất $\varepsilon$ cần một giá trị có $\lvert g(m) \rvert \ge \varepsilon$. Lấy $m$ này và $y = f(m)$. Khi đó một kẻ tấn công có $m$ và $y$ làm lời khuyên cho $\lambda$ này có lợi thế ít nhất $\varepsilon/2$ trong trò chơi một thông điệp.
:::

::: solution exr:secd-compute
Mọi xâu có $j$ số 1 có cùng xác suất dưới cả hai phân phối. Vậy hiệu của hai phân phối có một dấu trên chúng, và có thể lấy tổng trong @eq:secd-tv theo $j$. Chương trình in ra các khoảng cách sau.

| Số bit | Khoảng cách |
| --- | --- |
| 10 | 0.256150 |
| 100 | 0.685472 |
| 200 | 0.845593 |

Khoảng cách lớn hơn $1/2$ từ 45 bit trở lên.
:::

::: solution exr:secd-lean
```lean
example {G : Type*} [Group G] (m c : G) : ∃! k : G, m * k = c := by
  exact (Group.mulLeft_bijective m).existsUnique c
```
Một song ánh nhận mỗi giá trị đúng một lần, và `Function.Bijective.existsUnique` phát biểu điều này. Cùng chứng minh đó đúng cho phép đệm trên mọi nhóm, hữu hạn hay không. Chỉ khóa phân phối đều mới cần một nhóm hữu hạn.
:::
