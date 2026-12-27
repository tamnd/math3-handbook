---
title: "Mã xác thực từ đa thức"
source: content/C9-cryptography/04-hash-functions/02-hmsg-carter-wegman.md
source_hash: "16a5c1b2"
translator: agent
reviewed_by: ""
---

Một mã xác thực chỉ được dùng cho một thông điệp có thể an toàn hoàn hảo, giống như đệm dùng một lần đối với tính bí mật. Năm 1981, Wegman và Carter đã xây dựng những mã xác thực như vậy từ các họ phổ quát trong bài báo năm 1979 của họ, và ý tưởng của họ có mặt trong hai mã xác thực được dùng rộng rãi ngày nay, Poly1305 và GHASH của GCM. Ý tưởng là đọc thông điệp như một đa thức và tính giá trị của đa thức này tại một điểm bí mật.

Cho $F$ là một [[finite-field|trường hữu hạn]]. Một thông điệp là một danh sách $m = (m_1, \ldots, m_s)$ gồm các khối trong $F$. Ta thêm một khối chứa độ dài $s$, đọc như một phần tử của $F$, và ta cần $s < \lvert F \rvert$ để các độ dài khác nhau cho các phần tử khác nhau. Ta gọi
$$ P_m(x) = m_1 x^{s+1} + m_2 x^{s} + \cdots + m_s x^2 + s\,x $$ {#eq:hmsg-message-polynomial}
là đa thức của thông điệp $m$. Đa thức này có bậc không vượt quá $s + 1$, là số khối kể cả khối độ dài, và có hệ số tự do bằng không. Quy tắc Horner tính $P_m(k)$ bằng $s + 1$ phép nhân: bắt đầu với $a = m_1$, thay $a$ bằng $a k + m_{i}$ với $i = 2, \ldots, s$, rồi bằng $a k + s$, và cuối cùng nhân với $k$.

Hai thông điệp khác nhau cho hai đa thức khác nhau. Nếu độ dài của chúng khác nhau thì các hệ số của $x$ khác nhau. Nếu độ dài bằng nhau thì có một khối khác nhau, và khi đó hệ số của cùng lũy thừa tương ứng cũng khác nhau. Vậy $P_m - P_{m'}$ là một đa thức khác không có hệ số tự do bằng không, và với mọi $\delta \in F$, đa thức $P_m - P_{m'} - \delta$ cũng khác không: với $\delta \ne 0$, hệ số tự do của đa thức này là $-\delta$, và với $\delta = 0$, đa thức này là $P_m - P_{m'}$.

::: definition def:hmsg-polynomial-code (Mã xác thực đa thức)
Cho $F$ là một trường hữu hạn và $l \ge 2$ là một số nguyên. **Mã xác thực đa thức** trên các thông điệp có không quá $l - 1$ khối dùng khóa là một cặp $(k, r) \in F \times F$ được lấy theo phân phối đều. Thẻ của $m$ là
$$ \mathrm{Mac}((k, r), m) = P_m(k) + r , $$ {#eq:hmsg-polynomial-code}
và $\mathrm{Vrfy}$ tính lại thẻ rồi so sánh. Phần tử $r$ là phần tử đệm và $k$ là điểm.
:::

Vậy $l$ là một cận trên của số khối kể cả khối độ dài, và của bậc của $P_m$. Kẻ tấn công của định lý sau thấy một thông điệp cùng với thẻ của thông điệp này (kẻ tấn công có thể tự chọn thông điệp đó), rồi gửi một cặp $(m^*, t^*)$. Kẻ tấn công thắng nếu $(m^*, t^*) \ne (m, t)$ và $t^*$ là thẻ của $m^*$. Thời gian chạy của kẻ tấn công không bị giới hạn.

::: theorem thm:hmsg-carter-wegman (Carter và Wegman)
Với mã xác thực đa thức trên $F$ cho các thông điệp có không quá $l - 1$ khối, mọi kẻ tấn công thấy một thẻ đều thắng với xác suất không vượt quá $l / \lvert F \rvert$.
:::

::: proof
Giả sử $m^* = m$. Mã xác thực là tất định, nên thẻ hợp lệ duy nhất của $m$ là $t$, và kẻ tấn công thua với $t^* \ne t$. Giả sử $m^* \ne m$. Thẻ $t = P_m(k) + r$ có phân phối đều trên $F$ và độc lập với $k$, vì $r$ có phân phối đều và độc lập với $k$. Vậy $k$ vẫn có phân phối đều trên $F$ khi kẻ tấn công đã thấy $t$, và $m^*$, $t^*$ chỉ phụ thuộc vào $t$ và vào các lựa chọn ngẫu nhiên của kẻ tấn công. Kẻ tấn công thắng đúng khi $P_{m^*}(k) + r = t^*$. Trừ đi $P_m(k) + r = t$, ta được
$$ P_{m^*}(k) - P_m(k) - (t^* - t) = 0 . $$
Vế trái là một đa thức khác không theo $k$ có bậc không vượt quá $l$, như ta đã thấy ở trên. Theo @prop:idom-roots, đa thức này có không quá $l$ nghiệm trong $F$. Với mỗi $t$ cố định và mỗi lựa chọn cố định của kẻ tấn công, điểm phân phối đều $k$ rơi vào một trong các nghiệm đó với xác suất không vượt quá $l / \lvert F \rvert$. Lấy trung bình theo $t$ và theo các lựa chọn này, cận vẫn giữ nguyên.
:::

Cận không phụ thuộc vào thời gian chạy của kẻ tấn công. Với $\lvert F \rvert = 2^{128}$ và các thông điệp có đến 1023 khối, tức là $l = 1024$ khi kể cả khối độ dài, một sự giả mạo thành công với xác suất không vượt quá $2^{10} / 2^{128} = 2^{-118}$. Một gigabyte gồm các khối 16 byte cho $l \approx 2^{26}$, và cận vẫn là $2^{-102}$.

Chứng minh cũng cho biết mã xác thực là gì khi xem như một họ hàm. Cố định phần tử đệm. Với hai thông điệp khác nhau, các giá trị $P_m(k)$ và $P_{m'}(k)$ trùng nhau tại không quá $l$ điểm $k$, nên một $k$ phân phối đều làm cho hai giá trị bằng nhau với xác suất không vượt quá $l / \lvert F \rvert$. Carter và Wegman gọi một họ hàm là phổ quát khi xác suất này không vượt quá một chia cho số giá trị, ở đây là $1 / \lvert F \rvert$ [@carter1979]. Nếu cận là một số $\varepsilon$ lớn hơn $1 / \lvert F \rvert$ thì họ hàm là $\varepsilon$-gần như phổ quát, và ở đây $\varepsilon = l / \lvert F \rvert$. D12 dùng các họ phổ quát cho bảng băm, nơi không ai tấn công hàm. Ở đây phần tử đệm che giấu giá trị, và kẻ tấn công không thấy gì về $k$.

::: example ex:hmsg-poly-code (Một mã xác thực đa thức trên một trường có 1019 phần tử)
Lấy $F = \mathbb{F}_{1019}$, điểm $k = 345$, phần tử đệm $r = 712$ và thông điệp $m = (3, 141)$. Khối độ dài của thông điệp là 2, nên $P_m(x) = 3x^3 + 141x^2 + 2x$ và $l = 3$ là đủ. Quy tắc Horner cho $a = 3$, rồi $3 \cdot 345 + 141 = 1176 \equiv 157$, rồi $157 \cdot 345 + 2 = 54167 \equiv 160$, và cuối cùng $160 \cdot 345 = 55200 \equiv 174$. Thẻ là $174 + 712 = 886$. Theo cùng cách đó, $m' = (500, 27)$ nhận thẻ $993$.

Kẻ tấn công chỉ thấy $(m, 886)$ thì không biết gì về $k$. Kẻ tấn công phải đoán $P_{m^*}(k)$ cho thông điệp mới của mình, và @thm:hmsg-carter-wegman chặn xác suất thành công của kẻ tấn công bởi $3/1019$.
:::

Khóa $(k, r)$ dùng cho một thông điệp. Với nhiều thông điệp, phần tử đệm phải thay đổi còn điểm có thể giữ nguyên. Mã xác thực của Wegman và Carter [@wegman1981] lấy phần tử đệm từ một hàm giả ngẫu nhiên $F_{k'}$ và một số dùng một lần $n$ không bao giờ lặp lại: thẻ của $m$ là $(n, P_m(k) + F_{k'}(n))$. Nếu các phần tử đệm thật sự ngẫu nhiên thì mỗi thẻ sẽ là một lần dùng mã xác thực của @def:hmsg-polynomial-code với cùng một điểm, và chứng minh ở trên sẽ chặn xác suất thành công của mỗi lần thử giả mạo bởi khoảng $l / \lvert F \rvert$. Với một hàm giả ngẫu nhiên, lợi thế đối với $F$ được cộng thêm vào cận này [@bonehshoup2023, Chương 7]. Poly1305 làm việc trong trường của số nguyên tố $2^{130} - 5$, với các khối 16 byte và một phần tử đệm lấy từ một hệ mã [@rfc8439]. GHASH làm việc trong trường có $2^{128}$ phần tử [@dworkin2007]. Mục 4.8 sẽ trở lại với cả hai.

Mọi thứ dựa trên một điều kiện: không số dùng một lần nào được lặp lại. Nếu hai thông điệp khác nhau nhận các thẻ với cùng một phần tử đệm thì hiệu của hai thẻ loại bỏ phần tử đệm.

::: proposition prop:hmsg-nonce-reuse (Một số dùng một lần lặp lại làm lộ điểm)
Cho $m \ne m'$ là các thông điệp có không quá $l - 1$ khối, với các thẻ $t = P_m(k) + r$ và $t' = P_{m'}(k) + r$ dưới cùng một khóa $(k, r)$. Khi đó $k$ là một nghiệm của đa thức khác không
$$ D(x) = P_m(x) - P_{m'}(x) - (t - t') $$ {#eq:hmsg-nonce-difference}
có bậc không vượt quá $l$. Một kẻ tấn công biết $m$, $m'$, $t$ và $t'$ có thể giả mạo một thẻ cho một thông điệp mới bất kỳ với xác suất ít nhất là $1/l$.
:::

Chứng minh là @exr:hmsg-nonce-reuse. Một thuật toán ngẫu nhiên tìm các nghiệm của $D$ trong thời gian kỳ vọng đa thức theo $l$ và $\log \lvert F \rvert$ [@rabin1980fields]. Trong một trường nhỏ, kẻ tấn công thử mọi điểm.

::: example ex:hmsg-nonce-reuse (Điểm sau một số dùng một lần lặp lại)
Trong @ex:hmsg-poly-code, hai thẻ đã dùng cùng một phần tử đệm. Kẻ tấn công lập $D(x) = P_m(x) - P_{m'}(x) - (886 - 993)$. Theo modulo 1019, đa thức này là
$$ D(x) = 522 x^3 + 114 x^2 + 107 , $$
vì $3 - 500 \equiv 522$, $141 - 27 = 114$ và $993 - 886 = 107$. Các số hạng bậc nhất triệt tiêu vì cả hai thông điệp đều có hai khối. Thử cả 1019 điểm cho ba nghiệm $345$, $490$ và $664$, nhiều đúng bằng số mà bậc cho phép, và @fig:hmsg-polynomials cho thấy các nghiệm này. Mỗi nghiệm cho một phần tử đệm, $r = t - P_m(x)$, cụ thể là $712$, $1016$ và $433$. Kẻ tấn công chọn một trong ba cặp và dùng cặp đó để gắn thẻ cho một thông điệp bất kỳ; kẻ tấn công đúng với xác suất $1/3$. Một thông điệp thứ ba với cùng phần tử đệm thường chỉ còn để lại một ứng viên.
:::

::: figure fig:hmsg-polynomials {fig=c9-hmsg-polynomials width=0.95}
Hai đa thức của thông điệp trên trường có 1019 phần tử: $P_m(x)$ với $m = (3, 141)$ là các chấm nhỏ màu xanh lam, và $P_{m'}(x) + \delta$ với $m' = (500, 27)$ và $\delta = 912$ là các chấm lớn hơn màu cam, tại cả 1019 điểm $x$. Cả hai đa thức đều có bậc 3. Hai đa thức trùng nhau tại ba điểm được khoanh tròn $x = 345, 490, 664$, và không trùng nhau tại bất kỳ điểm nào khác.
:::

Tấn công không cần một trường yếu. Tấn công diễn ra y như vậy trong trường có $2^{128}$ phần tử, nơi hai thông điệp một khối cho phương trình $c x^2 = \delta$ với $c \ne 0$. Phép bình phương là một song ánh của trường này, nên phương trình có đúng một nghiệm, và kẻ tấn công có được điểm. Đó là lý do các tiêu chuẩn của GCM và ChaCha20-Poly1305 cấm dùng lần thứ hai một số dùng một lần dưới cùng một khóa [@dworkin2007; @rfc8439].

::: pitfall pit:hmsg-one-time (Một mã xác thực cho một thông điệp)
@thm:hmsg-carter-wegman nói về một thẻ. Theo @prop:hmsg-nonce-reuse, hai thẻ với cùng một phần tử đệm làm lộ điểm, ngay cả khi cả hai thông điệp đều trung thực và kẻ tấn công không chọn thông điệp nào trong hai thông điệp đó.
:::

::: check chk:hmsg-carter-wegman
1. Hãy tính thẻ của $m = (1, 1)$ trong @ex:hmsg-poly-code, với $k = 345$ và $r = 712$.
2. Vì sao mã xác thực đa thức cần khối độ dài? Hãy bỏ khối này đi, và đưa ra hai thông điệp có độ dài khác nhau với cùng một đa thức, do đó có cùng một thẻ.
3. Một trường có $2^{64}$ phần tử và các thông điệp có không quá $2^{20}$ khối. Hãy tìm một cận trên cho xác suất của một lần giả mạo.
:::
