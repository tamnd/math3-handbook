---
title: "Phần đệm và tiên tri ngẫu nhiên"
source: content/C9-cryptography/05-rsa-encryption/06-rsac-padding.md
source_hash: "c11a7723"
translator: agent
reviewed_by: ""
---

RSA sách giáo khoa thất bại vì hai lý do: hệ mã hóa này không thực hiện lựa chọn ngẫu nhiên nào, và nó bảo toàn tích (@sec:rsac-textbook). Một hệ mã hóa an toàn phải che giấu cả hai tính chất này. Mục này đưa ra hai cách làm điều đó, và cả hai cách đều dùng các hàm băm trong mô hình tiên tri ngẫu nhiên của @def:hmsg-random-oracle. Cách thứ nhất ngắn: mã hóa một điểm phân phối đều $x$ và lấy $H(x)$ làm khóa. Ta chứng minh rằng cách này cho một cơ chế có độ an toàn CCA, với một phép quy dẫn chặt về bài toán RSA. Cách thứ hai, OAEP, cho một thông điệp và các bit ngẫu nhiên đi qua hai vòng hàm băm trước phép lũy thừa. Cách này có trong các tiêu chuẩn, nhưng chứng minh của nó dài hơn và kém chặt hơn nhiều, nên ta phát biểu kết quả mà không chứng minh.

## Một khóa từ một điểm ngẫu nhiên

Cho $H$ là một tiên tri ngẫu nhiên với đầu ra $\ell$ bit. Các đầu vào của $H$ là các xâu, và ta viết mỗi $x \in \{0, \ldots, N - 1\}$ thành một xâu có độ dài cố định, là số bit của $N$. Ta gọi bộ ba sau đây là cơ chế RSA.

- Thuật toán $\mathrm{Gen}$ chạy $\mathrm{GenRSA}(1^\lambda)$ và trả về $pk = (N, e)$ và $sk = (N, d)$.
- Thuật toán $\mathrm{Encaps}(pk)$ chọn một phần tử khả nghịch phân phối đều $x$, như trong @sec:rsac-assumption, rồi trả về $c = x^e \bmod N$ và khóa $k = H(x)$.
- Thuật toán $\mathrm{Decaps}(sk, c)$ trả về $\bot$ nếu $c$ không phải là một số nguyên trong $\{0, \ldots, N - 1\}$, và trả về $H(c^d \bmod N)$ trong trường hợp ngược lại.

Theo @lem:rsac-carmichael, $(x^e)^d \equiv x \pmod N$, nên cơ chế là đúng. Mỗi $c$ trong khoảng này đều nhận một khóa, kể cả một $c$ mà không bên gửi nào tạo ra. Đây không phải là một lỗi: khóa của một $c$ như vậy là giá trị băm của một điểm mà kẻ tấn công có thể không biết, và khóa này không cho biết gì về khóa của các điểm khác.

::: example ex:rsac-rsa-kem (Khóa mẫu dùng làm cơ chế)
Với khóa mẫu $N = 1032247$, $e = 3$ và $d = 171703$, giả sử bên gửi chọn $x = 2024$. Bản đóng gói là $c^* = 2024^3 \bmod N = 461920$, như trong @eq:rsac-running-ciphertext, và khóa là $H(2024)$. Cuộc tấn công của phần 3 trong @ex:rsac-textbook gửi $c' = 2^3 c^* \bmod N = 598619$, khác $c^*$, nên truy vấn này được phép. Câu trả lời là $H(598619^{171703} \bmod N) = H(4048)$, giá trị băm của $2 \cdot 2024$. Trong RSA sách giáo khoa, câu trả lời $4048$ cho ngay thông điệp. Ở đây câu trả lời là một xâu $\ell$ bit phân phối đều, độc lập với $H(2024)$, và không cho biết gì về khóa của $c^*$.
:::

Ví dụ này cho thấy ý tưởng của chứng minh. Các tích vẫn được bảo toàn trên các điểm, nhưng hàm băm che giấu các điểm. Kẻ tấn công chỉ biết được điều gì đó về $H(2024)$ nếu kẻ tấn công hỏi $H$ tại $2024$, và khi đó kẻ tấn công đã biết căn bậc $e$ của $c^*$.

::: theorem thm:rsac-rsa-kem (Cơ chế RSA có độ an toàn CCA)
Cho $H$ là một tiên tri ngẫu nhiên với đầu ra $\ell$ bit. Cho $\mathcal{A}$ là một kẻ tấn công chống lại cơ chế RSA trong trò chơi chọn bản mã của @def:rsac-kem, hỏi nhiều nhất là $q_H$ truy vấn đến $H$ và nhiều nhất là $q_D$ truy vấn mở gói. Khi đó có một thuật toán $\mathcal{B}$ cho bài toán RSA (@def:rsac-rsa-problem) với lợi thế
$$ \mathrm{Adv}_{RSA}(\mathcal{B}) \ge \mathrm{Adv}_{KEM}(\mathcal{A}) . $$ {#eq:rsac-rsa-kem-bound}
Thuật toán $\mathcal{B}$ chạy $\mathcal{A}$ một lần, tính nhiều nhất là $q_H$ lũy thừa $u^e \bmod N$, và giữ các bảng có nhiều nhất là $q_H + q_D$ ô. Vậy dưới giả thiết RSA, cơ chế có độ an toàn CCA trong mô hình tiên tri ngẫu nhiên.
:::

::: proof
Kế hoạch như sau: thay giá trị $H(x^*)$ bằng một xâu mới mà kẻ tấn công chỉ thấy nếu kẻ tấn công hỏi $H$ tại $x^*$. Khi đó khóa $k_0$ độc lập với mọi thứ mà kẻ tấn công thấy, và một phép quy dẫn quan sát các truy vấn sẽ tìm ra $x^*$.

Gọi $x^*$ là phần tử khả nghịch của thách đấu, $c^* = x^{*e} \bmod N$ và $k_0 = H(x^*)$. Ta đặt hai trò chơi trên cùng một không gian xác suất. Không gian này chứa khóa $(N, e, d)$, phần tử khả nghịch $x^*$, bit $\beta$ và các lựa chọn ngẫu nhiên của $\mathcal{A}$. Không gian này cũng chứa một khóa phân phối đều $k_1$, hai xâu $\ell$ bit phân phối đều $k^*$ và $h^*$, và một hàm ngẫu nhiên $H^\circ$ trên mọi xâu khác $x^*$, được chọn theo kiểu lười như trong @sec:hmsg-random-oracle. Trong cả hai trò chơi, $H$ trùng với $H^\circ$ ở ngoài $x^*$, và $k_0 = k^*$. Trong Trò chơi 0, $H(x^*) = k^*$, nên Trò chơi 0 là trò chơi của @def:rsac-kem. Trong Trò chơi 1, $H(x^*) = h^*$. Gọi $S_i$ là biến cố $\beta' = \beta$ trong Trò chơi $i$, và gọi $Q$ là biến cố $\mathcal{A}$ gửi $x^*$ đến $H$.

Bước 1: hai trò chơi chỉ khác nhau trên $Q$. Một truy vấn mở gói $c \ne c^*$ nằm trong khoảng nói trên nhận câu trả lời $H(c^d \bmod N)$. Nếu $c^d \equiv x^*$ thì theo @lem:rsac-carmichael ta có $c \equiv (c^d)^e \equiv x^{*e} \equiv c^*$, và điều này sai. Vậy trong cả hai trò chơi, các câu trả lời cho mọi truy vấn mở gói đều đến từ $H^\circ$. Câu trả lời duy nhất khác nhau là câu trả lời cho truy vấn $x^*$ đến $H$. Do đó hai lần chạy như nhau cho đến truy vấn đó, $Q$ là cùng một biến cố trong cả hai trò chơi, và $S_0 \setminus Q = S_1 \setminus Q$. Theo @lem:secd-difference,
$$ \lvert \Pr[S_0] - \Pr[S_1] \rvert \le \Pr[Q] . $$

Bước 2: trong Trò chơi 1, kẻ tấn công không có lợi thế. Bây giờ xâu $k^*$ chỉ được dùng làm $k_0$. Vậy $\mathcal{A}$ nhận $k^*$ nếu $\beta = 0$ và nhận $k_1$ nếu $\beta = 1$, và mỗi xâu này đều phân phối đều và không xuất hiện ở chỗ nào khác trong trò chơi. Với mỗi giá trị của $\beta$, góc nhìn của $\mathcal{A}$ có cùng một phân phối, nên $\beta'$ độc lập với $\beta$ và $\Pr[S_1] = 1/2$. Cùng với bước 1, ta có
$$ \mathrm{Adv}_{KEM}(\mathcal{A}) = \lvert \Pr[S_0] - \tfrac12 \rvert \le \Pr[Q] . $$

Bước 3: phép quy dẫn. Thuật toán $\mathcal{B}$ nhận $(N, e, y)$ với một phần tử khả nghịch phân phối đều $y$. Thuật toán này chạy $\mathcal{A}$ với $pk = (N, e)$, thách đấu $c^* = y$ và một xâu $\ell$ bit phân phối đều $k$. Thuật toán giữ một bảng $T$ từ các phần tử $z$ của $\mathbb{Z}/N\mathbb{Z}$ đến các xâu $\ell$ bit, và một bảng $T'$ cho các xâu không biểu diễn phần tử nào của $\{0, \ldots, N - 1\}$. Cả hai bảng ban đầu đều rỗng, và một ô chưa có trong bảng nhận một xâu phân phối đều mới khi ô đó được cần đến lần đầu tiên.

- Một truy vấn $u \in \mathbb{Z}/N\mathbb{Z}$ đến $H$: $\mathcal{B}$ tính $z = u^e \bmod N$. Nếu $z = y$, thuật toán ghi lại $u$. Thuật toán trả lời $T[z]$.
- Mọi truy vấn $u$ khác đến $H$: thuật toán trả lời $T'[u]$.
- Một truy vấn mở gói $c \ne y$: thuật toán trả lời $\bot$ nếu $c$ không nằm trong khoảng nói trên, và trả lời $T[c]$ trong trường hợp ngược lại.

Cuối cùng, $\mathcal{B}$ trả về số $u$ đã ghi lại, hoặc trả về $1$ nếu không có số nào.

Ta chỉ ra rằng $\mathcal{A}$ thấy đúng phân phối của Trò chơi 1. Trên $\mathbb{Z}/N\mathbb{Z}$, các câu trả lời là $\tilde H(u) = T[u^e \bmod N]$. Theo @lem:rsac-carmichael, $u \mapsto u^e$ là một song ánh của $\mathbb{Z}/N\mathbb{Z}$, nên các $u$ khác nhau dùng các ô khác nhau của $T$. Do đó $\tilde H$ và $T'$ gộp lại có phân phối của một tiên tri ngẫu nhiên. Một truy vấn mở gói nhận $T[c] = T[(c^d)^e] = \tilde H(c^d)$, đúng là câu trả lời của trò chơi. Không truy vấn mở gói nào là $y$, nên ô $T[y] = \tilde H(x^*)$ chỉ được chọn nếu $\mathcal{A}$ hỏi $H$ tại căn $x^*$ của $y$: ô này đóng vai $h^*$. Xâu $k$ phân phối đều và không được dùng ở chỗ nào khác, như $k_\beta$ trong Trò chơi 1. Cuối cùng, $y$ có phân phối của $c^*$: $x^*$ là một phần tử khả nghịch phân phối đều, và phép lũy thừa hoán vị các phần tử khả nghịch, nên $x^{*e}$ cũng là một phần tử khả nghịch phân phối đều.

Vậy $Q$ có cùng xác suất trong lần chạy của $\mathcal{B}$ và trong Trò chơi 1. Nếu $Q$ xảy ra thì $\mathcal{B}$ ghi lại $u = x^*$, và $u^e \equiv y$. Do đó $\mathrm{Adv}_{RSA}(\mathcal{B}) \ge \Pr[Q] \ge \mathrm{Adv}_{KEM}(\mathcal{A})$. Mỗi truy vấn đến $H$ tốn của $\mathcal{B}$ nhiều nhất là một phép lũy thừa, và mỗi truy vấn thêm nhiều nhất là một ô vào các bảng.
:::

Phép quy dẫn không cần $d$, cũng không cần sự trợ giúp nào để trả lời các truy vấn, vì phép lũy thừa là một hoán vị. Một ô $T[z]$ là giá trị băm của căn duy nhất của $z$, và không ai phải tính căn đó. Với một hàm cửa sập không phải là hoán vị, Boneh và Shoup cho phép quy dẫn thêm một máy tiên tri cho biết một điểm có phải là một ảnh hay không [@bonehshoup2023, Định lý 12.2]. Hãy ghép cơ chế RSA với một hệ mã an toàn trước tấn công chọn bản mã, như trong @thm:rsac-hybrid. Khi đó hệ mã hóa khóa công khai có
$$ \mathrm{Adv}(\mathcal{A}) \le 2\,\mathrm{Adv}_{RSA}(\mathcal{B}_1) + \mathrm{Adv}_{S}(\mathcal{B}_2) , $$
và đây là cận của Boneh và Shoup cho hệ mã hóa $\mathcal{E}_{RSA}$ của họ [@bonehshoup2023, Định lý 12.3].

::: pitfall pit:rsac-kem-raw-point (Khóa là giá trị băm, không phải là điểm)
Ta dễ lấy chính điểm $x$, hoặc một vài bit của $x$, làm khóa. Với $k = x$, kẻ tấn công tính $k_\beta^e \bmod N$ rồi so sánh với $c^*$, và kẻ tấn công thắng với xác suất gần bằng 1. Chứng minh cần cả ba sự kiện về máy tiên tri của @sec:hmsg-random-oracle, và một hàm cố định như $x \bmod 2^\ell$ không có sự kiện nào trong ba sự kiện đó: @exr:rsac-kem-plain-hash phá cơ chế đó bằng một truy vấn.
:::

## OAEP

Một cơ chế mang một khóa. Để đặt chính một thông điệp dưới RSA, bên gửi thêm các bit ngẫu nhiên và phần dư thừa, rồi che giấu cấu trúc bằng các hàm băm. Cho $f$ là một hoán vị cửa sập của các xâu $k$ bit, và cố định các độ dài $k_0$ và $k_1$ với $n = k - k_0 - k_1 > 0$. Cho $G : \{0,1\}^{k_0} \to \{0,1\}^{k - k_0}$ và $H : \{0,1\}^{k - k_0} \to \{0,1\}^{k_0}$ là các tiên tri ngẫu nhiên. Trong phần này, $H$ là máy tiên tri thứ hai này. Để mã hóa một thông điệp $m \in \{0,1\}^n$, chọn một xâu phân phối đều $r \in \{0,1\}^{k_0}$ và đặt
$$ s = (m \,\|\, 0^{k_1}) \oplus G(r) , \qquad t = r \oplus H(s) , \qquad c = f(s \,\|\, t) . $$ {#eq:rsac-oaep}
Để giải mã, tính $s \,\|\, t = f^{-1}(c)$, rồi $r = t \oplus H(s)$ và $M = s \oplus G(r)$. Nếu $k_1$ bit cuối của $M$ không phải tất cả đều bằng 0, trả về $\bot$. Trong trường hợp ngược lại, trả về $n$ bit đầu của $M$. Đây là **OAEP**, **phần đệm mã hóa bất đối xứng tối ưu** (optimal asymmetric encryption padding) của Bellare và Rogaway [@bellarerogaway1994]. Chữ “tối ưu” trong tên gọi nói rằng bản mã chỉ là một ảnh của $f$, không có gì thêm. @fig:rsac-oaep cho thấy hai vòng.

::: figure fig:rsac-oaep {fig=c9-rsac-oaep width=0.7}
Hai vòng của OAEP. Nhánh bên trái mang thông điệp cùng với $k_1$ số 0, nhánh bên phải mang các bit ngẫu nhiên $r$. Mặt nạ $G(r)$ biến phần bên trái thành $s$, rồi mặt nạ $H(s)$ biến $r$ thành $t$. Hoán vị $f$, chẳng hạn phép lũy thừa $x \mapsto x^e$ của RSA, tác động lên toàn bộ xâu $s \,\|\, t$. Hai vòng là một song ánh với mọi $G$ và $H$, và phép giải mã chạy hai vòng này từ dưới lên.
:::

Hai vòng này là các vòng của một mạng Feistel (@def:owfn-feistel) có hai nửa với độ dài khác nhau. Như trong @prop:owfn-feistel, hai vòng tạo thành một song ánh với mỗi cặp $G$ và $H$, và @exr:rsac-oaep-invert yêu cầu tìm ánh xạ ngược. Các bit $r$ làm cho phép mã hóa có tính ngẫu nhiên. Các số 0 cho phép bên nhận loại bỏ những xâu mà không ai mã hóa: nếu chưa ai hỏi $G(r)$, thì $M = s \oplus G(r)$ phân phối đều, và $k_1$ bit cuối của $M$ đều bằng 0 với xác suất $2^{-k_1}$.

Bellare và Rogaway chứng minh trong mô hình tiên tri ngẫu nhiên rằng hệ mã hóa không có các số 0 có độ an toàn ngữ nghĩa khi $f$ là một chiều [@bellarerogaway1994, Định lý 4.1]. Với hệ mã hóa có các số 0, hai ông chứng minh độ an toàn ngữ nghĩa và một tính chất mà hai ông gọi là tính nhận biết bản rõ (plaintext awareness) [@bellarerogaway1994, Định lý 6.1 và 6.2], và hai ông khẳng định hệ mã hóa có độ an toàn trước tấn công chọn bản mã. Năm 2001, Shoup tìm ra một lỗ hổng trong lập luận này [@shoup2001]. Giả sử một hoán vị cửa sập một chiều $f_0$ trên các xâu $k_0$ bit cho phép bất kỳ ai tính $f_0(t \oplus \delta)$ từ $f_0(t)$ và $\delta$. Shoup chỉ ra rằng khi đó hoán vị cửa sập một chiều $f(s \,\|\, t) = s \,\|\, f_0(t)$ làm cho OAEP không an toàn trong mô hình tiên tri ngẫu nhiên, và một hoán vị $f_0$ như vậy tồn tại tương đối với một máy tiên tri [@shoup2001, Định lý 1 và 2]. Vậy không chứng minh nào coi $f$ như một hộp đen có thể đúng với mọi $f$ một chiều. Ông đề xuất một biến thể, OAEP+, với một chứng minh đầy đủ [@shoup2001, Định lý 3], và phác thảo một chứng minh cho RSA-OAEP với $e = 3$, dùng phương pháp của Coppersmith trong @prop:rsac-coppersmith, khi $k_0 \le \log_2 N / e$ [@shoup2001, Mục 7.2].

Cùng năm đó, Fujisaki, Okamoto, Pointcheval và Stern sửa OAEP cho mọi số mũ. Họ chứng minh rằng OAEP an toàn trước tấn công chọn bản mã trong mô hình tiên tri ngẫu nhiên nếu $f$ là một chiều trên một phần miền (partial-domain one-way): khi biết $f(s \,\|\, t)$ và phần công khai, không ai tìm được $s$ [@fujisaki2004, Định lý 1]. Hàm $f$ của Shoup để lộ nguyên vẹn $s$, nên hàm này không một chiều trên một phần miền. Với RSA, tính một chiều trên một phần miền suy ra từ giả thiết RSA. Một thuật toán tìm $s$, hoặc tìm một danh sách ngắn chứa $s$, được chạy trên $c$ và trên $c\,\alpha^e$ với một $\alpha$ ngẫu nhiên. Hai căn khác nhau một thừa số đã biết $\alpha$. Khi đó một dàn hai chiều cho hai phần chưa biết có độ dài $k_0$ bit, miễn là $k > 2k_0$ [@fujisaki2004, Bổ đề 4]. Gộp lại, các bước này cho kết quả tiếp theo. Lợi thế theo định nghĩa của họ là $2\Pr[b' = b] - 1$, bằng $2\,\mathrm{Adv}(\mathcal{A})$ với một kẻ tấn công có $\Pr[b' = b] \ge 1/2$. Một kẻ tấn công có xác suất nhỏ hơn có thể đảo câu trả lời của mình.

::: proposition prop:rsac-oaep (RSA-OAEP, theo Fujisaki, Okamoto, Pointcheval và Stern)
Cho RSA-OAEP dùng một môđun $k$ bit với $k > 2k_0$, và cho $G$ và $H$ là các tiên tri ngẫu nhiên. Cho $\mathcal{A}$ là một kẻ tấn công trong trò chơi chọn bản mã của @def:rsac-pke-security với $\Pr[b' = b] \ge 1/2$. Giả sử kẻ tấn công chạy trong thời gian $t$, hỏi $q_D$ truy vấn giải mã, $q_G$ truy vấn đến $G$ và $q_H$ truy vấn đến $H$, và đặt $\varepsilon = 2\,\mathrm{Adv}(\mathcal{A})$. Khi đó có một thuật toán giải bài toán RSA với xác suất
$$ \varepsilon' \ge \frac{\varepsilon^2}{4} - \varepsilon \left( \frac{q_D q_G + q_D + q_G}{2^{k_0}} + \frac{q_D}{2^{k_1}} + \frac{32}{2^{k - 2k_0}} \right) $$ {#eq:rsac-oaep-bound}
trong thời gian $t' \le 2t + q_H (q_H + 2q_G) \cdot O(k^3)$.
:::

Đây là Định lý 2 của bản đăng trên tạp chí [@fujisaki2004, Định lý 2], và Định lý 3 của họ cải thiện các hằng số. Ta không chứng minh mệnh đề này. Boneh và Shoup phát biểu kết quả tổng quát cho một hàm một chiều trên một phần miền [@bonehshoup2023, Định lý 12.13], và Bài tập 12.24 của họ xét bước suy ra từ giả thiết RSA. Hãy so sánh cận này với @eq:rsac-rsa-kem-bound. Ở đó phép quy dẫn không mất gì. Ở đây lợi thế xuất hiện dưới dạng bình phương, và thời gian tăng theo $q_H^2$. Với một kẻ tấn công có $\varepsilon = 2^{-20}$, trong trường hợp tốt nhất cận chỉ cho $\varepsilon' \approx 2^{-42}$, nên với một môđun có kích thước cho trước, chứng minh này nói được ít hơn nhiều. Các tác giả cũng lưu ý rằng RSA không phải là một hoán vị của mọi xâu $k$ bit, vì $N < 2^k$, và họ bàn về các cách khắc phục điều này [@fujisaki2004, Nhận xét 2].

Trong thực tế, PKCS #1 quy định các chi tiết [@rfc8017, Mục 7.1.1]. Khối dữ liệu là $DB = \mathit{lHash} \,\|\, PS \,\|\, \texttt{01} \,\|\, M$, trong đó $\mathit{lHash}$ là giá trị băm của một nhãn, $PS$ là một dãy các byte 0, và $M$ là thông điệp. Một hạt giống ngẫu nhiên gồm $hLen$ byte tạo mặt nạ cho $DB$ thông qua một hàm sinh mặt nạ, rồi khối đã được che lại tạo mặt nạ cho hạt giống. Khối kết quả của cách mã hóa dữ liệu (encoded block) là $EM = \texttt{00} \,\|\, \mathit{maskedSeed} \,\|\, \mathit{maskedDB}$, và bản mã là $EM^e \bmod N$. Byte đầu tiên bằng 0 và khối có số byte bằng số byte của $N$, nên $EM < N$. Vậy $\mathit{maskedDB}$ đóng vai $s$, $\mathit{maskedSeed}$ đóng vai $t$, và các byte cố định đứng trước $M$ đóng vai $0^{k_1}$. Thứ tự của $s$ và $t$ ngược với thứ tự trong @eq:rsac-oaep, và các tác giả lưu ý rằng kết quả của họ đúng với cả hai thứ tự [@fujisaki2004, Mục 5].

::: check chk:rsac-padding
1. Trong @ex:rsac-rsa-kem, kẻ tấn công còn hỏi $H$ tại $4048$. Vì sao việc này không giúp kẻ tấn công quyết định $k_\beta$ có phải là $H(2024)$ hay không?
2. Trong chứng minh của @thm:rsac-rsa-kem, $\mathcal{B}$ trả lời một truy vấn mở gói $c$ mà không dùng $d$. Thuật toán này trả lời gì, và vì sao một truy vấn đến $H$ về sau, tại căn của $c$, nhận được cùng một xâu?
3. RSA-OAEP dùng $k = 2048$, $k_0 = 256$ và $k_1 = 256$. Một thông điệp có bao nhiêu bit? Số hạng $q_D/2^{k_1}$ của @eq:rsac-oaep-bound bằng bao nhiêu với $q_D = 2^{40}$?
:::
