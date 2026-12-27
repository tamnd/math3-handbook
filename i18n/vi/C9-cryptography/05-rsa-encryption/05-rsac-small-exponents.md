---
title: "Số mũ bí mật nhỏ"
source: content/C9-cryptography/05-rsa-encryption/05-rsac-small-exponents.md
source_hash: "8039ef54"
translator: agent
reviewed_by: ""
---

Theo @prop:zn-power-cost, phép giải mã tốn khoảng $2 \log_2 d$ phép nhân theo môđun $N$. Vậy một số $d$ nhỏ làm phép giải mã chạy nhanh, và người thiết kế có thể chọn $d$ trước rồi tính $e$ từ $d$. Wiener chỉ ra rằng điều này là chết người khi $d$ nhỏ hơn khoảng $N^{1/4}$: khóa công khai đủ để tìm ra $d$ [@wiener1990]. Công cụ ở đây là lý thuyết liên phân số của Chương 7 của T1. Trong mục này, $\varphi(N) = (p - 1)(q - 1)$, và $d$ là một nghịch đảo của $e$ theo môđun $\varphi(N)$, như trong bài báo của Wiener. Vì $\lambda_C(N)$ chia hết $\varphi(N)$, một số $d$ như vậy cũng giải mã được.

## Tiêu chuẩn Legendre cho số hữu tỉ

Phân số $e/N$ là số hữu tỉ, và T1 chỉ chứng minh tiêu chuẩn Legendre cho các số vô tỉ (@thm:cfr-legendre-criterion). Vì vậy trước hết ta chứng minh trường hợp hữu tỉ. Các phân số hội tụ là các phân số hội tụ của @def:cfr-convergent, cho khai triển của @def:cfr-partial-quotient.

::: lemma lem:rsac-legendre-rational (Tiêu chuẩn Legendre, trường hợp hữu tỉ)
Cho $x$ là một số hữu tỉ, và cho $a$ và $b$ là các số nguyên với $b \ge 1$ và $\gcd(a, b) = 1$. Nếu $|x - a/b| < 1/(2b^2)$ thì $a/b$ là một phân số hội tụ của $x$.
:::

::: proof
Nếu $x = a/b$ thì $a/b$ là phân số hội tụ cuối cùng của $x$. Trong trường hợp ngược lại, viết $x - a/b = \varepsilon \theta / b^2$ với $\varepsilon = \pm 1$ và $0 < \theta < 1/2$. Theo @prop:cfr-rational-finite, $a/b$ có hai khai triển $[a_0; a_1, \ldots, a_n]$ thành liên phân số đơn, và độ dài của hai khai triển này chênh nhau 1. Chọn khai triển có $(-1)^n = \varepsilon$. Gọi $p_i/q_i$ là các phân số hội tụ của khai triển này, như trong @thm:cfr-recurrence. Theo @prop:cfr-determinant, $p_n/q_n$ là phân số tối giản với $q_n \ge 1$, nên $p_n = a$ và $q_n = b$. Ngoài ra, $q_{n-1} \le q_n$: với $n = 0$, bất đẳng thức này là $0 \le 1$, và với $n \ge 1$, bất đẳng thức suy ra từ $q_n = a_n q_{n-1} + q_{n-2}$ với $a_n \ge 1$.

Đặt $\omega = 1/\theta - q_{n-1}/q_n$. Khi đó $\omega > 2 - 1 = 1$. Vì $x$ là số hữu tỉ, $\theta$ và $\omega$ cũng là số hữu tỉ. Theo @thm:cfr-recurrence với $t = \omega$ và theo @prop:cfr-determinant, ta có
$$ [a_0; a_1, \ldots, a_n, \omega] - \frac{p_n}{q_n} = \frac{\omega p_n + p_{n-1}}{\omega q_n + q_{n-1}} - \frac{p_n}{q_n} = \frac{p_{n-1} q_n - p_n q_{n-1}}{q_n(\omega q_n + q_{n-1})} = \frac{(-1)^n}{q_n(\omega q_n + q_{n-1})} . $$
Cách chọn $\omega$ cho $q_n(\omega q_n + q_{n-1}) = q_n^2/\theta$, nên vế phải bằng $\varepsilon\theta/b^2$, và $x = [a_0; a_1, \ldots, a_n, \omega]$.

Gọi $\omega = [b_0; b_1, \ldots, b_m]$ là khai triển của $\omega$. Vì $\omega > 1$, ta có $b_0 \ge 1$. Khai triển kết thúc bằng $b_m \ge 2$ nếu $m \ge 1$, và nếu $m = 0$ thì $b_0 = \omega > 1$ là một số nguyên, nên $b_0 \ge 2$. Theo hệ thức đệ quy của @def:cfr-continued-fraction và quy nạp theo $n$, ta có $x = [a_0; a_1, \ldots, a_n, b_0, \ldots, b_m]$. Đây là một liên phân số đơn có số hạng cuối ít nhất là 2, nên theo tính duy nhất trong @prop:cfr-rational-finite, liên phân số này là khai triển của $x$. Phân số hội tụ thứ $n$ của khai triển là $p_n/q_n = a/b$.
:::

## Định lý Wiener

::: theorem thm:rsac-wiener (Wiener)
Cho $N = pq$ với các số nguyên tố $q < p < 2q$. Cho $1 < e < \varphi(N)$ và $d \ge 1$ thỏa mãn $ed = 1 + k\varphi(N)$ với một số nguyên $k$. Nếu $d < N^{1/4}/3$ thì $\gcd(k, d) = 1$ và $k/d$ là một phân số hội tụ của $e/N$.
:::

::: proof
Vì $e > 1$ nên $ed > 1$, do đó $k \ge 1$. Vì $ed - k\varphi(N) = 1$ nên $\gcd(k, d) = 1$. Vì $e < \varphi(N)$ nên $k\varphi(N) = ed - 1 < \varphi(N) d$, do đó $k < d$.

Từ $q < p < 2q$ ta có $q < \sqrt N$ và $q^2 > N/2$, nên $p = N/q < \sqrt{2N}$ và $p + q - 1 < (\sqrt 2 + 1)\sqrt N < 3\sqrt N$. Ta có $N - \varphi(N) = p + q - 1$, nên
$$ kN - ed = k(N - \varphi(N)) - 1 = k(p + q - 1) - 1 . $$ {#eq:rsac-wiener-gap}
Số này ít nhất là $2k - 1 > 0$ và nhỏ hơn $3k\sqrt N$. Chia cho $Nd$ và dùng $k < d$, ta được
$$ 0 < \frac{k}{d} - \frac{e}{N} < \frac{3k}{d\sqrt N} < \frac{3}{\sqrt N} . $$
Giả thiết $d < N^{1/4}/3$ cho $9d^2 < \sqrt N$, nên $3/\sqrt N < 1/(3d^2) < 1/(2d^2)$. Theo @lem:rsac-legendre-rational với $a = k$ và $b = d$, phân số $k/d$ là một phân số hội tụ của $e/N$.
:::

Kẻ tấn công không biết $k$ và $d$, nhưng có thể kiểm tra từng phân số hội tụ. Nếu $k/d$ là phân số đúng thì $\varphi(N) = (ed - 1)/k$, và $p$ và $q$ là các nghiệm của
$$ X^2 - (N - \varphi(N) + 1)X + N = 0 , $$ {#eq:rsac-wiener-quadratic}
vì $p + q = N - \varphi(N) + 1$ và $pq = N$.

::: algorithm alg:rsac-wiener (Tấn công Wiener)
1. đầu vào: một khóa công khai $(N, e)$ với $N = pq$
2. tính các thương riêng của $e/N$ bằng @alg:cfr-expand, và các phân số hội tụ $k_i/d_i$ bằng @thm:cfr-recurrence
3. với $i = 0, 1, 2, \ldots$:
4. $\quad$ nếu $k_i = 0$ hoặc $k_i \nmid e d_i - 1$: chuyển sang $i$ tiếp theo
5. $\quad$ đặt $\varphi' := (e d_i - 1)/k_i$, $s := N - \varphi' + 1$ và $D := s^2 - 4N$
6. $\quad$ nếu $D < 0$ hoặc $D$ không phải là số chính phương: chuyển sang $i$ tiếp theo
7. $\quad$ đặt $r := \sqrt D$, $P := (s + r)/2$ và $Q := (s - r)/2$
8. $\quad$ nếu $P$ và $Q$ là các số nguyên với $1 < Q$ và $PQ = N$: trả về $d_i$, $P$ và $Q$
9. trả về “thất bại”
:::

Một kết quả trả về luôn đúng. Nếu $PQ = N$ với $1 < Q \le P$ thì $\{P, Q\} = \{p, q\}$, nên $\varphi' = N - (P + Q) + 1 = \varphi(N)$ và $e d_i \equiv 1 \pmod{\varphi(N)}$. Dưới các giả thiết của @thm:rsac-wiener, cuộc tấn công chắc chắn trả về kết quả, muộn nhất là tại phân số hội tụ $k/d$. Số phân số hội tụ là nhỏ: ta có $q_n = a_n q_{n-1} + q_{n-2} \ge 2q_{n-2}$, nên $q_n \ge 2^{(n-1)/2}$, và mọi mẫu số đều không vượt quá $N$. Vậy có nhiều nhất là $2\log_2 N + 2$ phân số hội tụ, và mỗi lần kiểm tra tốn vài phép nhân và một phép khai căn bậc hai nguyên. Cuộc tấn công chạy trong thời gian đa thức theo $\log N$.

Gộp lại, @thm:rsac-wiener và @alg:rsac-wiener là **tấn công Wiener**: việc khôi phục một số mũ bí mật nhỏ từ các phân số hội tụ của $e/N$.

::: example ex:rsac-wiener (Tấn công Wiener trên môđun mẫu)
Lấy $N = 1032247 = 1019 \cdot 1013$, nên $q < p < 2q$ và $N^{1/4}/3 \approx 10.62$. Người giữ khóa chọn $d = 7$, từ đó $e = 588695$ và $k = 4$. Khóa công khai là $(1032247, 588695)$. Khai triển của $e/N$ bắt đầu bằng $[0; 1, 1, 3, 17, 1, 6, \ldots]$ và có 15 thương riêng. Các phân số hội tụ bắt đầu bằng $0/1$, $1/1$, $1/2$, $4/7$, $69/121$.

- Phân số $0/1$ bị bỏ qua, vì $k_0 = 0$.
- Phân số $1/1$ cho $\varphi' = 588694$, $s = 443554$ và $D = 196736021928$, không phải là số chính phương.
- Phân số $1/2$ cho $\varphi' = 1177389$, $s = -145141$ và $D = 21061780893$, không phải là số chính phương. (Ngoài ra, $\varphi' > N$, điều mà không giá trị $\varphi(N)$ nào thỏa mãn được.)
- Phân số $4/7$ cho $\varphi' = (7 \cdot 588695 - 1)/4 = 1030216$, $s = 2032$ và $D = 2032^2 - 4N = 36$. Vậy $r = 6$, $P = 1019$ và $Q = 1013$.

Cuộc tấn công trả về $d = 7$ và các nhân tử. Đúng như chứng minh dự đoán, ta có $kN - ed = 4 \cdot 2031 - 1 = 8123$, và $|e/N - 4/7| = 8123/7225729 \approx 0.00112$, nhỏ hơn nhiều so với $1/(2 \cdot 7^2) \approx 0.0102$. @fig:rsac-convergents cho thấy khoảng cách của các phân số hội tụ đầu tiên.
:::

::: figure fig:rsac-convergents {fig=c9-rsac-convergents width=0.9}
Tám phân số hội tụ đầu tiên $p_i/q_i$ của $e/N = 588695/1032247$, trên một thang lôgarit. Các chấm cho khoảng cách $|e/N - p_i/q_i|$, và đường $1/(2q_i^2)$ là cận của tiêu chuẩn Legendre. Khoảng cách giảm nhanh, và tại $i = 3$ phân số hội tụ là $4/7 = k/d$, nơi phép kiểm tra của @alg:rsac-wiener thành công.
:::

Cận của @thm:rsac-wiener là điều kiện đủ, không phải điều kiện cần. Với $d = 13$, lớn hơn $10.62$, cùng môđun đó cho $e = 396237$ và $k = 5$. Các phân số hội tụ của $e/N$ là $0/1$, $1/2$, $1/3$, $2/5$, $3/8$, $5/13$, và phép kiểm tra tại $5/13$ lại cho $s = 2032$ và các nhân tử. Với $d = 27$, môđun cho $e = 763123$ và $k = 20$. Lúc này $|e/N - 20/27| \approx 0.00146$, lớn hơn $1/(2 \cdot 27^2) \approx 0.00069$. Các mẫu số của các phân số hội tụ là $1, 1, 3, 4, 23, 280, \ldots$, và 27 không nằm trong số đó, nên cuộc tấn công thất bại. Một lần chạy chương trình đã kiểm tra ba trường hợp này.

Về sau, Boneh và Durfee nâng cận lên $d < N^{0.292}$ bằng các phương pháp dàn, như bài tổng quan của Boneh tường thuật [@boneh1999]. Bài học không phải là một cận an toàn hơn, mà là một số $d$ có kích thước đầy đủ. Với các khóa RSA, tiêu chuẩn chữ ký FIPS 186-5 của tháng 2 năm 2023 đòi hỏi $2^{n/2} < d < \lambda_C(N)$, trong đó $n$ là độ dài bit của $N$. Trong trường hợp hiếm gặp mà nghịch đảo của $e$ nhỏ hơn $2^{n/2}$, tiêu chuẩn đòi hỏi các số nguyên tố mới [@fips1865]. Trên trang của NIST, truy cập ngày 25 tháng 12 năm 2026, tiêu chuẩn này là phiên bản cuối cùng.

## Nghiệm nhỏ theo môđun N

Một số $e$ nhỏ dẫn đến một cuộc tấn công khác. Trong @sec:rsac-textbook, lập phương $m^3$ nhỏ hơn tích của ba môđun, nên lập phương đó lộ ra như một số nguyên. Coppersmith tìm ra một công cụ tổng quát hơn nhiều [@coppersmith1997]. Ta phát biểu công cụ này theo dạng trong bài tổng quan của Boneh [@boneh1999]. Bậc của đa thức được ký hiệu là $\delta$, để $d$ giữ nguyên nghĩa của nó.

::: proposition prop:rsac-coppersmith (Coppersmith)
Cho $N$ là một số nguyên và cho $f \in \mathbb{Z}[x]$ là một đa thức monic (có hệ số cao nhất bằng 1) bậc $\delta$. Cho $\epsilon \ge 0$ và đặt $X = N^{1/\delta - \epsilon}$. Có một thuật toán nhận $N$ và $f$, rồi tìm mọi số nguyên $x_0$ thỏa mãn $|x_0| < X$ và $f(x_0) \equiv 0 \pmod N$. Thời gian chạy của thuật toán này chủ yếu là thời gian của một lần chạy thuật toán rút gọn dàn LLL trên một dàn có số chiều $O(w)$, với $w = \min(1/\epsilon, \log_2 N)$.
:::

Thuật toán không cần nhân tử nào của $N$. Chứng minh của mệnh đề dựng một dàn từ các đa thức $N^{m - v} x^u f(x)^v$ và tìm một vectơ ngắn, vectơ này cho một đa thức có nghiệm $x_0$ trên các số nguyên. Coppersmith đưa ra chứng minh trong bài báo của ông [@coppersmith1997], và Mục 4.1 của bài tổng quan của Boneh phác họa chứng minh ở một dạng đơn giản hơn do Howgrave-Graham đưa ra [@boneh1999]. Ở đây ta chỉ dùng mệnh đề. Với $\epsilon = 0$, số chiều là $O(\log N)$, nên thời gian là đa thức theo $\log N$ và $\delta$.

Ứng dụng cho RSA với $e = 3$ là trực tiếp. Giả sử kẻ tấn công biết toàn bộ một thông điệp trừ một phần $x_0$: ta có $m = m_0 + x_0$ với $m_0$ đã biết và $|x_0| < N^{1/3}$. Khi đó $f(x) = (m_0 + x)^3 - c$, với các hệ số rút gọn theo môđun $N$, là một đa thức monic bậc 3, và $f(x_0) \equiv 0 \pmod N$. Mệnh đề tìm ra $x_0$. Vậy với $e = 3$, một thông điệp có dạng cố định đã biết không được bảo vệ nếu các bit chưa biết của thông điệp tạo thành một khối ngắn hơn một phần ba độ dài của thông điệp (@exr:rsac-partial-message). Tấn công của Håstad trên các thông điệp có liên hệ với nhau, đã nhắc đến trong @sec:rsac-textbook, là một ứng dụng khác. Cả hai cuộc tấn công đều cần một thông điệp có cấu trúc mà kẻ tấn công biết. Một phần đệm ngẫu nhiên, như trong @sec:rsac-padding, xóa bỏ cấu trúc đó.

::: pitfall pit:rsac-small-d (Cận không phải là một ranh giới an toàn)
Ta dễ đọc @thm:rsac-wiener thành “một số $d$ lớn hơn $N^{1/4}/3$ là an toàn”. Trường hợp $d = 13$ ở trên cho thấy cuộc tấn công có thể thành công ở trên cận, và các phương pháp dàn còn đi xa hơn, tới $N^{0.292}$ [@boneh1999]. Hãy lấy $d$ là nghịch đảo của một số $e$ cố định, để $d$ có kích thước đầy đủ, và dùng dạng phần dư Trung Hoa của @ex:rsac-crt-form để tăng tốc độ.
:::

::: check chk:rsac-small-exponents
1. Với $N = 1032247$, những số nào trong các số $d = 9$, $d = 10$ và $d = 11$ thỏa mãn giả thiết $d < N^{1/4}/3$ của @thm:rsac-wiener?
2. Trong @ex:rsac-wiener, phân số hội tụ $1/2$ cho $\varphi' = 1177389$. Vì sao phép kiểm tra có thể loại phân số này trước khi khai căn bậc hai?
3. Với $e = 3$ và $N$ có 2048 bit, @prop:rsac-coppersmith tìm được khoảng bao nhiêu bit chưa biết của một thông điệp?
:::
