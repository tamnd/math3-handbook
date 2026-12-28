---
title: "Phần đệm và tiên tri ngẫu nhiên"
source: content/C9-cryptography/05-rsa-encryption/06-rsac-padding.md
source_hash: ac66e6fe
translator: agent
reviewed_by: ""
---

RSA sách giáo khoa thất bại vì hai lý do: hệ mã hóa này không thực hiện lựa chọn ngẫu nhiên nào, và nó bảo toàn tích (@sec:rsac-textbook). Một hệ mã hóa an toàn phải che giấu cả hai tính chất này. Mục này đưa ra hai cách làm điều đó, và cả hai cách đều dùng các hàm băm trong mô hình tiên tri ngẫu nhiên của @def:hmsg-random-oracle. Cách thứ nhất ngắn: mã hóa một điểm phân phối đều $x$ và lấy $H(x)$ làm khóa. Ta chứng minh rằng cách này cho một cơ chế có độ an toàn CCA, với một phép quy dẫn chặt về bài toán RSA. Cách thứ hai, OAEP, cho một thông điệp và các bit ngẫu nhiên đi qua hai vòng hàm băm trước phép lũy thừa. Cách này có trong các tiêu chuẩn, nhưng chứng minh của nó dài hơn và kém chặt hơn nhiều, nên ta phát biểu kết quả mà không chứng minh. Mục này kết thúc bằng một phần đệm cũ hơn, không có chứng minh nào như vậy, và cuộc tấn công của Bleichenbacher lên phần đệm đó. Cuộc tấn công này cho thấy một chứng minh an toàn trước tấn công chọn bản mã bảo vệ ta khỏi điều gì.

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

## Cuộc tấn công của Bleichenbacher

Phiên bản 1.5 của PKCS #1, có trong tiêu chuẩn từ trước OAEP, dùng một phần đệm đơn giản hơn. RFC 8017 vẫn mô tả phần đệm này, “chỉ để tương thích với các ứng dụng đang có” [@rfc8017, Mục 7]. Trong phần này, $k$ là số byte của $N$, nên $256^{k-1} \le N < 256^k$. Một thông điệp $M$ dài nhiều nhất $k - 11$ byte trở thành khối $k$ byte
$$ EM = \texttt{00} \,\|\, \texttt{02} \,\|\, PS \,\|\, \texttt{00} \,\|\, M , $$ {#eq:rsac-pkcs1-block}
trong đó $PS$ gồm $k - 3 - |M|$ byte ngẫu nhiên, không byte nào bằng 0, và $|M|$ là số byte của $M$. Vậy $PS$ có ít nhất 8 byte. Ta đọc khối này thành một số $m < N$, và bản mã là $c = m^e \bmod N$ [@rfc8017, Mục 7.2.1]. Bên nhận tính $c^d \bmod N$ và kiểm tra khuôn dạng: hai byte $\texttt{00}$ và $\texttt{02}$, sau đó ít nhất 8 byte khác 0, rồi một byte $\texttt{00}$. Nếu phép kiểm tra thất bại, kết quả là một lỗi giải mã [@rfc8017, Mục 7.2.2].

Giả sử bất kỳ ai cũng có thể gửi một bản mã cho bên nhận và biết được phép kiểm tra có thành công hay không. Một *máy tiên tri hợp khuôn* (conforming oracle) chỉ là câu trả lời này: với mỗi $y$, máy cho biết $y^d \bmod N$ có phải là một khối có dạng @eq:rsac-pkcs1-block hay không, và khi đúng ta nói $y$ là *hợp khuôn*. Máy không cho thấy thông điệp. Trong trò chơi chọn bản mã của @def:rsac-pke-security, kẻ tấn công nhận được toàn bộ kết quả giải mã của $y$, nên kẻ tấn công tự tính được câu trả lời này. Năm 1998, Bleichenbacher chỉ ra rằng một bit này, được hỏi nhiều lần, cho toàn bộ $m$ [@bleichenbacher1998].

Cuộc tấn công bắt đầu từ một sự kiện. Đặt $B = 256^{k-2}$. Một khối bắt đầu bằng $\texttt{00}$ và $\texttt{02}$, xem như một số, không nhỏ hơn $2B$ và nhỏ hơn $3B$. Bây giờ cho $c = m^e \bmod N$ là bản mã mà kẻ tấn công muốn đọc, chọn một số $s$, và hỏi về $y = c\,s^e \bmod N$. Theo @lem:rsac-carmichael, $y^d \equiv (ms)^{ed} \equiv ms \pmod N$. Vậy nếu $y$ hợp khuôn thì
$$ 2B \le ms \bmod N < 3B . $$ {#eq:rsac-conforming}
Kẻ tấn công biết $s$ và $N$ nhưng không biết $m$. Vậy mỗi câu trả lời “có” là một thông tin về $m$: số $ms$ nằm trong cửa sổ từ $2B$ đến $3B - 1$, được dời đi một bội nào đó của $N$. Phần đệm không làm mất quy tắc nhân của RSA sách giáo khoa (@prop:rsac-textbook-fails), và phép kiểm tra khuôn dạng biến quy tắc này thành thông tin.

:::: lemma lem:rsac-bleichenbacher (Một bước thu hẹp)
Cho $m$, $a$ và $b$ là các số nguyên với $2B \le a \le m \le b < 3B$, và cho $s \ge 1$ thỏa mãn @eq:rsac-conforming. Khi đó có một số nguyên $r$ với
$$ \frac{as - 3B + 1}{N} \le r \le \frac{bs - 2B}{N} $$ {#eq:rsac-bleichenbacher-r}
sao cho
$$ \max\left( a, \left\lceil \frac{2B + rN}{s} \right\rceil \right) \le m \le \min\left( b, \left\lfloor \frac{3B - 1 + rN}{s} \right\rfloor \right) . $$ {#eq:rsac-bleichenbacher-interval}
::::

::: proof
Đặt $r = \lfloor ms/N \rfloor$, sao cho $ms - rN = ms \bmod N$. Theo @eq:rsac-conforming,
$$ 2B + rN \le ms \le 3B - 1 + rN . $$
Bất đẳng thức bên trái cho $rN \le ms - 2B \le bs - 2B$. Bất đẳng thức bên phải cho $rN \ge ms - 3B + 1 \ge as - 3B + 1$. Đây là @eq:rsac-bleichenbacher-r. Chia hai bất đẳng thức cho $s$. Vì $m$ là số nguyên, ta có thể làm tròn đầu dưới lên và đầu trên xuống, và $a \le m \le b$ cho @eq:rsac-bleichenbacher-interval.
:::

Cuộc tấn công giữ một tập $M_i$ gồm các đoạn phải chứa số chưa biết, và áp dụng bổ đề mỗi khi tìm được một bản mã hợp khuôn mới.

:::: algorithm alg:rsac-bleichenbacher (Cuộc tấn công của Bleichenbacher)
1. đầu vào: khóa công khai $(N, e)$, bản mã $c$ và một máy tiên tri hợp khuôn; đặt $B := 256^{k-2}$
2. bước 1: tìm một phần tử khả nghịch $s_0$ sao cho $c_0 := c\,s_0^e \bmod N$ hợp khuôn ($s_0 = 1$ nếu $c$ là một bản mã trung thực); đặt $M_0 := \{[2B, 3B - 1]\}$ và $i := 1$
3. bước 2: tìm $s_i$ tiếp theo sao cho $c_0\,s_i^e \bmod N$ hợp khuôn:
4. $\quad$ (2a) nếu $i = 1$: lấy $s_1 \ge N/(3B)$ nhỏ nhất như vậy
5. $\quad$ (2b) nếu $i > 1$ và $M_{i-1}$ có từ hai đoạn trở lên: lấy $s_i > s_{i-1}$ nhỏ nhất như vậy
6. $\quad$ (2c) nếu $i > 1$ và $M_{i-1}$ là một đoạn $[a, b]$: với $r = \lceil 2(bs_{i-1} - 2B)/N \rceil$, rồi $r + 1$, và cứ thế, thử mọi $s$ với $(2B + rN)/b \le s \le (3B - 1 + rN)/a$
7. bước 3: cho $M_i$ gồm các đoạn khác rỗng của @eq:rsac-bleichenbacher-interval với $s = s_i$, với mọi $[a, b]$ trong $M_{i-1}$ và mọi $r$ trong @eq:rsac-bleichenbacher-r
8. bước 4: nếu $M_i$ là một đoạn $[a, a]$: trả về $m := a\,s_0^{-1} \bmod N$; ngược lại đặt $i := i + 1$ và quay về bước 2
::::

Một kết quả được trả về thì luôn đúng. Đặt $m_0 = c_0^d \bmod N = m s_0 \bmod N$. Đây là một khối hợp khuôn, nên nằm trong đoạn của $M_0$. Mỗi $s_i$ thỏa mãn @eq:rsac-conforming với $m_0$ thay cho $m$. Vậy @lem:rsac-bleichenbacher cho thấy bằng quy nạp rằng $m_0$ nằm trong một đoạn của mỗi $M_i$. Khi chỉ còn một số, số đó là $m_0$. Bước 1 chỉ cần khi bản thân $c$ không hợp khuôn: một $s_0$ ngẫu nhiên làm mù $c$.

Bước 2a không bỏ sót gì. Với $2 \le s$, ta có $m_0 s \ge 4B$, nằm phía trên cửa sổ. Vậy $s$ chỉ có thể thỏa mãn @eq:rsac-conforming nếu $m_0 s \ge 2B + N$, và khi đó $s > N/(3B)$ vì $m_0 < 3B$. Bước 2c là phần chạy nhanh. Mỗi thừa số mà bước này thử đều thỏa mãn
$$ s \ge \frac{2B + rN}{b} \ge \frac{2B + 2(b s_{i-1} - 2B)}{b} = 2 s_{i-1} - \frac{2B}{b} \ge 2 s_{i-1} - 1 , $$
nên thừa số tăng khoảng gấp đôi. Một đoạn của $M_i$ nằm giữa $(2B + rN)/s_i$ và $(3B - 1 + rN)/s_i$, nên chứa nhiều nhất $\lfloor (B - 1)/s_i \rfloor + 1$ số nguyên. Khi $s_i$ tăng gấp đôi, cận này giảm khoảng một bit. Vậy sau khoảng $\log_2 B = 8(k - 2)$ bước thì chỉ còn một số.

Cần bao nhiêu truy vấn? Ta không chứng minh, mà chỉ dùng lập luận kinh nghiệm rằng $m_0 s \bmod N$ hành xử như một số phân phối đều theo môđun $N$. Khi đó một thừa số $s$ đưa số này vào cửa sổ với xác suất khoảng $B/N$, nằm giữa $2^{-16}$ và $2^{-8}$. Máy tiên tri đòi hỏi nhiều hơn hai byte đầu, nên máy trả lời “có” còn ít hơn nữa. Điều này làm tốn thêm truy vấn, nhưng không bao giờ cho kết quả sai, vì bổ đề chỉ dùng cửa sổ. Phần lớn truy vấn dành cho các lần tìm kiếm ở bước 2a và 2b. Bleichenbacher thấy rằng với một môđun 1024 bit, khoảng một triệu truy vấn là đủ [@bleichenbacher1998]. Ta không chứng minh điều này.

::: example ex:rsac-bleichenbacher (Cuộc tấn công lên một khóa nhỏ)
Gói `rsa` trong `examples/C9/rsa/` tạo một khóa có môđun 256 bit, nên $k = 32$, $B = 2^{240}$ và $N/B \approx 53164$. Số mũ là $e = 65537$. Thông điệp là bốn ký tự `2024`, nên $PS$ có 25 byte. Máy tiên tri là một hàm của chương trình: hàm này giải mã bằng $d$ và trả về một bit. Cuộc tấn công chỉ nhận được bit đó.

Ở đây $s_0 = 1$. Lần tìm kiếm ở bước 2a bắt đầu từ $\lceil N/(3B) \rceil = 17722$ và dừng ở $s_1 = 78768$, sau tổng cộng 61048 truy vấn. $M_1$ có hai đoạn, nên bước 2b chạy một lần và tìm được $s_2 = 216610$, sau 198890 truy vấn. Từ đó về sau $M_i$ là một đoạn, và bước 2c chia đôi đoạn này khoảng một lần mỗi bước. Tại $i = 222$ chỉ còn một số, sau 205503 truy vấn. Đó là khối cần tìm, và bốn byte cuối của khối là `2024`. Vậy 220 bước cuối tốn 6613 truy vấn, khoảng 30 truy vấn mỗi bước. Chương trình không phân tích $N$ và không tìm ra $d$. @fig:rsac-bleichenbacher cho thấy lần chạy này.
:::

::: figure fig:rsac-bleichenbacher {fig=c9-rsac-bleichenbacher width=0.95}
Lần chạy của @ex:rsac-bleichenbacher. Trục đứng là $\log_2$ của số các số nguyên trong $M_i$, theo số truy vấn. Bên trái: toàn bộ lần chạy. Tập không đổi trong khi cuộc tấn công đang tìm một thừa số, và hai lần tìm $s_1$ và $s_2$ tốn phần lớn truy vấn. Bên phải: các truy vấn cuối, từ $s_2$ đến hết. Ở đó bước 2c bỏ đi khoảng một bit mỗi bước, và đường đi xuống gần như thẳng từ 222 bit về 0.
:::

Cuộc tấn công không phá giả thiết RSA, cũng không phá phép lũy thừa. Cuộc tấn công dùng một thông tin mà khuôn dạng để lộ, qua một câu trả lời trông vô hại. Bài học thiết kế là bên nhận phải an toàn trước mọi bản mã mà bất kỳ ai có thể gửi, không chỉ trước các bản mã trung thực. Đó chính là điều mà trò chơi chọn bản mã đòi hỏi. Các truy vấn $c\,s^e$ của cuộc tấn công khác bản mã thách đấu $c$, nên trò chơi cho phép chúng, và trả lời mỗi truy vấn bằng nhiều hơn một bit. Vậy trong một hệ mã an toàn theo trò chơi này, một máy tiên tri hợp khuôn không giúp gì. Có ba cách đạt mục tiêu đó.

- Dùng một phần đệm có chứng minh an toàn trước tấn công chọn bản mã, chẳng hạn RSA-OAEP (@prop:rsac-oaep).
- Ở nơi bắt buộc phải giữ khuôn dạng cũ, hãy xóa bỏ máy tiên tri. Bên nhận không được để ai phân biệt các lý do thất bại, qua thông báo lỗi hay qua thời gian xử lý [@rfc8017, Mục 7.2.2]. *Từ chối trong thời gian hằng số* nghĩa là bên nhận thực hiện cùng các bước trong cùng một thời gian cho khối đúng và khối sai, và tiếp tục với một giá trị ngẫu nhiên thay cho khối sai. Khi đó người gửi một khối sai chỉ thấy đúng những gì mà người gửi một khối đúng mình không biết sẽ thấy. Làm đúng việc này là khó, và không chứng minh nào trong mục này bao quát nó.
- Không dùng phần đệm nào. Trong cơ chế của @thm:rsac-rsa-kem, mỗi $c$ trong khoảng đều nhận khóa $H(c^d \bmod N)$. Không có khuôn dạng nào để kiểm tra, nên không có gì để một máy tiên tri tiết lộ, và chứng minh bao quát mọi truy vấn.

::: check chk:rsac-padding
1. Trong @ex:rsac-rsa-kem, kẻ tấn công còn hỏi $H$ tại $4048$. Vì sao việc này không giúp kẻ tấn công quyết định $k_\beta$ có phải là $H(2024)$ hay không?
2. Trong chứng minh của @thm:rsac-rsa-kem, $\mathcal{B}$ trả lời một truy vấn mở gói $c$ mà không dùng $d$. Thuật toán này trả lời gì, và vì sao một truy vấn đến $H$ về sau, tại căn của $c$, nhận được cùng một xâu?
3. RSA-OAEP dùng $k = 2048$, $k_0 = 256$ và $k_1 = 256$. Một thông điệp có bao nhiêu bit? Số hạng $q_D/2^{k_1}$ của @eq:rsac-oaep-bound bằng bao nhiêu với $q_D = 2^{40}$?
:::
