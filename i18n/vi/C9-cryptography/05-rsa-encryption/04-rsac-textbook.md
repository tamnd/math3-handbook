---
title: "RSA sách giáo khoa thất bại"
source: content/C9-cryptography/05-rsa-encryption/04-rsac-textbook.md
source_hash: "317bcc3c"
translator: agent
reviewed_by: ""
---

Dưới giả thiết RSA, ánh xạ $m \mapsto m^e \bmod N$ khó đảo ngược. Tuy vậy, nếu dùng trực tiếp ánh xạ này làm phép mã hóa thì vẫn không an toàn. Mục này tập hợp các lý do. Mỗi cuộc tấn công chạy được trên những số nhỏ dùng làm ví dụ chỉ trong vài dòng, và mỗi cuộc tấn công chỉ ra một tính chất mà một hệ mã hóa an toàn không được có.

RSA sách giáo khoa là hệ mã hóa của @ex:rsac-running-key: $pk = (N, e)$, $sk = (N, d)$, $\mathrm{Enc}(pk, m) = m^e \bmod N$ và $\mathrm{Dec}(sk, c) = c^d \bmod N$, với các thông điệp trong $\mathbb{Z}/N\mathbb{Z}$ và các khóa do $\mathrm{GenRSA}$ tạo ra. Hai tính chất của hệ mã hóa này là chết người. Hệ mã hóa không thực hiện lựa chọn ngẫu nhiên nào. Và hệ mã hóa bảo toàn tích: với mọi $m_1, m_2$, ta có
$$ \mathrm{Enc}(pk, m_1) \cdot \mathrm{Enc}(pk, m_2) = m_1^e m_2^e = (m_1 m_2)^e = \mathrm{Enc}(pk, m_1 m_2) \pmod N . $$ {#eq:rsac-multiplicative}

::: proposition prop:rsac-textbook-fails (RSA sách giáo khoa không an toàn)
Trong RSA sách giáo khoa:

1. Có một kẻ tấn công chỉ tính một bản mã và đạt lợi thế $\frac12$ trong trò chơi chọn bản rõ.
2. Có một kẻ tấn công không tính bản mã nào mà vẫn đạt lợi thế $\frac12$ trong cùng trò chơi đó: từ $c = m^e \bmod N$, kẻ tấn công này tìm được ký hiệu Jacobi $\bigl(\frac{m}{N}\bigr)$.
3. Một kẻ tấn công với một truy vấn giải mã có lợi thế $\frac12$ trong trò chơi chọn bản mã, với mọi cặp thông điệp khác $0$.
:::

::: proof
Phần 1 là @prop:rsac-deterministic.

Với phần 2, số mũ $e$ là số lẻ, vì $\gcd(e, \lambda_C(N)) = 1$ và $\lambda_C(N) = \operatorname{lcm}(p - 1, q - 1)$ là số chẵn. Theo các quy tắc của @prop:rcp-jacobi-rules, ta có
$$ \Bigl(\frac{c}{N}\Bigr) = \Bigl(\frac{m^e}{N}\Bigr) = \Bigl(\frac{m}{N}\Bigr)^e = \Bigl(\frac{m}{N}\Bigr) $$
với mọi phần tử khả nghịch $m$, vì $(\pm 1)^e = \pm 1$ khi $e$ lẻ. Kẻ tấn công gửi hai phần tử khả nghịch $m_0, m_1$ thỏa mãn $\bigl(\frac{m_0}{N}\bigr) = 1$ và $\bigl(\frac{m_1}{N}\bigr) = -1$. Các phần tử khả nghịch như vậy tồn tại: gọi $r$ là một phi thặng dư bậc hai theo môđun $p$, và theo @thm:zn-crt-map, gọi $m_1$ là phần tử khả nghịch thỏa mãn $m_1 \equiv r \pmod p$ và $m_1 \equiv 1 \pmod q$. Khi đó $\bigl(\frac{m_1}{N}\bigr) = \bigl(\frac{r}{p}\bigr)\bigl(\frac{1}{q}\bigr) = -1$, và $m_0 = 1$ thỏa mãn điều kiện. Trong trò chơi, kẻ tấn công tính $\bigl(\frac{c^*}{N}\bigr)$ bằng @alg:rcp-jacobi, thuật toán này không cần các nhân tử, rồi trả lời $b' = 0$ nếu ký hiệu bằng 1 và $b' = 1$ trong trường hợp ngược lại. Kẻ tấn công luôn đúng.

Với phần 3, kẻ tấn công gửi hai thông điệp khác nhau $m_0, m_1 \ne 0$ và nhận $c^*$. Kẻ tấn công yêu cầu giải mã $c' = -c^* \bmod N$. Truy vấn này được phép: ta có $c^* \ne 0$, vì $m_b \ne 0$ và $x \mapsto x^e$ là một hoán vị, nên $-c^* \ne c^*$ khi $N$ lẻ. Vì $e$ lẻ, ta có $c' = (-1)^e c^* = (-1)^e m_b^e = (-m_b)^e$, nên câu trả lời là $-m_b \bmod N$. Kẻ tấn công đổi dấu câu trả lời, đọc được $m_b$, và luôn đúng.
:::

Phần 2 chỉ ra rằng một hệ mã hóa có thể làm lộ thông tin mà lỗi không nằm ở việc thiếu lựa chọn ngẫu nhiên: bit $\bigl(\frac{m}{N}\bigr)$ lộ ra từ mọi bản mã. Phần 3 dùng @eq:rsac-multiplicative với thừa số $(-1)^e$. Mọi thừa số khác có dạng $r^e$ cũng dùng được, và khi đó câu trả lời là $r m_b$.

::: example ex:rsac-textbook (Ba cuộc tấn công trên khóa mẫu)
Với khóa mẫu, $c^* = 461920$ là bản mã của $2024$. Phần 1: ai đoán là $2024$ thì kiểm tra $2024^3 \bmod N = 461920$. Phần 2: cả $\bigl(\frac{2024}{N}\bigr)$ lẫn $\bigl(\frac{461920}{N}\bigr)$ đều bằng 1, trong khi $\bigl(\frac{3}{N}\bigr) = -1$, nên $c^*$ không phải là bản mã của 3, và không ai phải giải mã. Phần 3 với $r = 2$: truy vấn $c' = 461920 \cdot 2^3 \bmod N = 598619$ được giải mã thành $4048 = 2 \cdot 2024$.
:::

## Một thông điệp cho ba người dùng

Số mũ công khai nhỏ làm phép mã hóa chạy nhanh, và $e = 3$ từng là một lựa chọn phổ biến. Giả sử một bên gửi mã hóa cùng một thông điệp $m$ cho ba người dùng với $e = 3$ và các môđun $N_1, N_2, N_3$. Kẻ tấn công thấy $c_i = m^3 \bmod N_i$ và không có khóa bí mật nào.

::: proposition prop:rsac-broadcast (Một thông điệp, ba môđun)
Cho $N_1, N_2, N_3$ là các số đôi một nguyên tố cùng nhau, cho $0 \le m < \min_i N_i$, và đặt $c_i = m^3 \bmod N_i$. Khi đó có thể tính $m$ từ $(N_i, c_i)_{i = 1, 2, 3}$ trong thời gian đa thức theo $\log M$, trong đó $M = N_1 N_2 N_3$.
:::

::: proof
Theo định lý phần dư Trung Hoa (@thm:zn-crt-map, áp dụng hai lần), có đúng một số $X$ thỏa mãn $0 \le X < M$ và $X \equiv c_i \pmod{N_i}$ với $i = 1, 2, 3$, và @alg:zn-crt tính được số này. Số nguyên $m^3$ thỏa mãn cùng ba đồng dư thức đó, và $0 \le m^3 < N_1 N_2 N_3 = M$ vì $m < N_i$ với mọi $i$. Theo tính duy nhất, $X = m^3$ như hai số nguyên, chứ không chỉ theo môđun $M$. Vậy $m$ là căn bậc ba nguyên của $X$. Phép chia đôi trên khoảng $[0, N_1)$ tìm ra căn này bằng xấp xỉ $\log_2 N_1$ phép lập phương, mỗi phép lập phương là của một số nhỏ hơn $N_1$. Các bước của @alg:zn-crt là hai phép tính nghịch đảo và vài phép nhân các số nhỏ hơn $M$, nên tổng chi phí là đa thức theo $\log M$.
:::

Chứng minh không bao giờ dùng $p$, $q$ hay $d$, và không bao giờ phá bài toán RSA. Mỗi bản mã $c_i$ riêng lẻ giấu $m$ tốt như RSA có thể giấu. Gộp lại, ba bản mã xác định $m^3$ trong một khoảng mà ở đó phép rút gọn theo môđun $M$ không thay đổi gì. @exr:rsac-broadcast-general mở rộng chứng minh cho $e$ người dùng với số mũ $e$. Nếu hai môđun khác nhau nhưng không nguyên tố cùng nhau, thì ước chung lớn nhất của chúng là một số nguyên tố chung, và cả hai khóa đều bị phá, còn tệ hơn nữa. Các môđun bằng nhau là trường hợp môđun dùng chung ở dưới.

::: example ex:rsac-broadcast (Gửi 2024 cho ba người dùng)
Đặt $N_1 = 1032247 = 1013 \cdot 1019$, $N_2 = 1081519 = 1031 \cdot 1049$ và $N_3 = 1157551 = 1061 \cdot 1091$, tất cả với $e = 3$. Thông điệp 2024 cho
$$ c_1 = 461920, \qquad c_2 = 545170, \qquad c_3 = 1089562 . $$ {#eq:rsac-broadcast-cs}
@alg:zn-crt bắt đầu với $x = 461920$. Bước cho $N_2$ cho $v = (545170 - 461920) \cdot N_1^{-1} \bmod N_2 = 8032$ và $x = 461920 + 8032 \cdot 1032247 = 8291469824$. Bước cho $N_3$ cho $v = 0$, nên $X = 8291469824$, và $M = 1292283851377800343$. Căn bậc ba của $X$ đúng bằng $2024$. Ở đây hai môđun là đủ, vì $m^3 \approx 8.3 \cdot 10^{9}$ đã nhỏ hơn $N_1 N_2 \approx 1.1 \cdot 10^{12}$. Mệnh đề cần ba môđun vì $m$ có thể lớn tới $\min_i N_i$. @fig:rsac-broadcast cho thấy các kích thước.
:::

::: figure fig:rsac-broadcast {fig=c9-rsac-broadcast width=0.9}
Các kích thước trong @ex:rsac-broadcast trên thang $\log_{10}$: thông điệp $m = 2024$, ba môđun $N_i$ gần $10^6$, lập phương $m^3 = 8291469824$, và các tích $N_1 N_2$ và $M = N_1 N_2 N_3$. Lập phương nằm dưới $M$, nên số dư theo môđun $M$ mà định lý phần dư Trung Hoa cho chính là lập phương đó.
:::

## Thông điệp nhỏ và môđun dùng chung

Ba lỗi nữa suy ra từ cùng phép tính đại số đó.

- Thông điệp nhỏ. Nếu $m^e < N$ thì $c = m^e$ như một số nguyên, và căn bậc $e$ nguyên của $c$ là $m$. Với khóa mẫu và $e = 3$, điều này đúng với mọi $m \le 101$, vì $101^3 = 1030301 < N < 102^3$. Một khóa 128 bit cho một hệ mã đối xứng, gửi với $e = 3$ dưới một môđun 2048 bit, có $m^3 < 2^{384} < N$ và lộ ra chỉ sau một phép khai căn.
- Ít thông điệp. Nếu thông điệp là một phần tử của một tập nhỏ đã biết, chẳng hạn “có” và “không”, thì kẻ tấn công mã hóa từng ứng viên rồi so sánh. Đây là phần 1 của @prop:rsac-textbook-fails trong việc dùng hằng ngày.
- Môđun dùng chung. Nếu hai người dùng chung $N$ và một người biết số $d$ của chính mình, thì người đó tìm được các nhân tử theo @thm:rsac-factor-from-d. Và nếu một thông điệp được gửi cho cả hai người dưới các số mũ nguyên tố cùng nhau $e_1$ và $e_2$, thì bất kỳ ai cũng khôi phục được thông điệp mà không cần khóa bí mật nào (@exr:rsac-common-modulus).

Håstad mở rộng cuộc tấn công trên ba người dùng cho các thông điệp không bằng nhau nhưng có liên hệ với nhau, chẳng hạn $m$ với một phần đầu khác nhau cho mỗi người dùng [@hastad1988]. Khi đó các môđun xác định một phương trình đa thức theo $m$, và các phương pháp dàn tìm ra nghiệm nhỏ của phương trình này. @sec:rsac-small-exponents phát biểu công cụ đó.

Mọi lỗi này có cùng một cách chữa. Bên gửi thêm các bit ngẫu nhiên vào thông điệp trước phép lũy thừa, theo một cách mã hóa dữ liệu (encoding) do một tiêu chuẩn quy định [@rfc8017, Mục 7]. @sec:rsac-padding đưa ra một cách mã hóa dữ liệu như vậy, OAEP, và một cơ chế có chứng minh trong mô hình tiên tri ngẫu nhiên.

::: pitfall pit:rsac-small-e (Lỗi không nằm ở số mũ nhỏ)
Các cuộc tấn công của mục này dùng $e = 3$, nhưng lỗi nằm ở việc thiếu tính ngẫu nhiên. Với phần đệm OAEP của @sec:rsac-padding, RSA an toàn trước tấn công chọn bản mã trong mô hình tiên tri ngẫu nhiên với mọi $e$, kể cả $e = 3$, khi bài toán RSA khó [@fujisaki2004]. Số mũ $e = 65537 = 2^{16} + 1$ cũng phổ biến. Theo @prop:zn-power-cost, số mũ này tốn 17 phép nhân cho mỗi lần mã hóa, và cuộc tấn công thuần túy của @prop:rsac-broadcast sẽ cần 65537 người dùng.
:::

::: check chk:rsac-textbook
1. Dưới khóa mẫu, thông điệp nào có bản mã $343000$? Tìm thông điệp đó mà không dùng $d$.
2. Kẻ tấn công trong phần 3 của @prop:rsac-textbook-fails hỏi $c' = c^* \cdot 5^3 \bmod N$. Kẻ tấn công nhận lại được gì, và tìm $m_b$ bằng cách nào?
3. Trong @prop:rsac-broadcast, điều gì sai nếu $m \ge N_1$?
:::
