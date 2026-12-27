---
title: "Một chữ ký chứng minh điều gì"
source: content/C9-cryptography/08-digital-signatures/01-dsig-opening.md
source_hash: "648a009d"
translator: agent
reviewed_by: ""
---

Một mã xác thực thông điệp cho phép bên nhận kiểm tra rằng một văn bản đến từ người giữ một khóa chung. Một người lạ không có khóa chung nào. Năm 1976, Diffie và Hellman đề xuất một lược đồ với hai khóa: người ký giữ một khóa, và mọi người đều đọc được khóa kia. Bất kỳ ai có khóa công khai đều kiểm tra được một chữ ký, và nếu không có khóa bí mật thì không ai tạo được một chữ ký mới. Mục này làm cho câu cuối cùng trở nên chính xác.

::: definition def:dsig-scheme (Lược đồ chữ ký)
Cho $\mathcal{M}$ là một tập các thông điệp, chẳng hạn $\{0,1\}^*$ hoặc $\{0,1\}^{\ell(\lambda)}$. Một lược đồ **chữ ký số** cho $\mathcal{M}$ là một bộ ba thuật toán hiệu quả $(\mathrm{Gen}, \mathrm{Sign}, \mathrm{Vrfy})$.

1. Thuật toán $\mathrm{Gen}$ nhận $1^\lambda$ và trả về một cặp khóa $(pk, sk)$, là khóa công khai và khóa bí mật. Thuật toán này có thể dùng các lựa chọn ngẫu nhiên.
2. Thuật toán $\mathrm{Sign}$ nhận $sk$ và một thông điệp $m \in \mathcal{M}$, và trả về một chữ ký $\sigma$. Ta viết $\sigma \leftarrow \mathrm{Sign}_{sk}(m)$. Thuật toán này có thể dùng các lựa chọn ngẫu nhiên.
3. Thuật toán $\mathrm{Vrfy}$ nhận $pk$, một thông điệp $m$ và một chữ ký $\sigma$, và trả về 1 (hợp lệ) hoặc 0 (không hợp lệ). Thuật toán này không dùng lựa chọn ngẫu nhiên nào. Ta viết $\mathrm{Vrfy}_{pk}(m, \sigma)$.

Lược đồ là đúng nếu $\mathrm{Vrfy}_{pk}(m, \mathrm{Sign}_{sk}(m)) = 1$ với mọi cặp $(pk, sk)$ mà $\mathrm{Gen}$ có thể trả về và mọi $m \in \mathcal{M}$.
:::

Một chữ ký phải chống lại điều gì? Kẻ tấn công biết khóa công khai. Kẻ tấn công cũng có thể thấy các chữ ký trên những thông điệp do mình chọn: một máy chủ ký những gì các máy khách của nó gửi đến, và một công chứng viên ký các giấy tờ mà mọi người mang đến. Kẻ tấn công thắng nếu tạo ra được một chữ ký hợp lệ bất kỳ trên một thông điệp bất kỳ mà người ký chưa ký. Thông điệp không cần có nghĩa, vì một văn bản không có nghĩa hôm nay có thể có nghĩa vào ngày mai. Goldwasser, Micali và Rivest đưa ra định nghĩa này năm 1988 [@goldwassermicalirivest1988].

::: definition def:dsig-unforgeable (Tính không thể giả mạo của chữ ký)
Cho $\Pi = (\mathrm{Gen}, \mathrm{Sign}, \mathrm{Vrfy})$ là một lược đồ chữ ký và $\mathcal{A}$ là một kẻ tấn công. Trò chơi $\mathsf{Forge}_{\mathcal{A}, \Pi}(\lambda)$ diễn ra như sau.

1. Người thách đấu lấy $(pk, sk) \leftarrow \mathrm{Gen}(1^\lambda)$ và đưa $1^\lambda$ và $pk$ cho $\mathcal{A}$.
2. Kẻ tấn công $\mathcal{A}$ có thể gửi những thông điệp $m$ do mình chọn đến một máy tiên tri ký và nhận $\mathrm{Sign}_{sk}(m)$. Kẻ tấn công chọn mỗi thông điệp sau khi đã thấy các câu trả lời trước. Gọi $Q$ là tập các thông điệp mà $\mathcal{A}$ hỏi.
3. Kẻ tấn công $\mathcal{A}$ trả về một cặp $(m^*, \sigma^*)$.

Kẻ tấn công $\mathcal{A}$ thắng nếu $\mathrm{Vrfy}_{pk}(m^*, \sigma^*) = 1$ và $m^* \notin Q$. Lợi thế của $\mathcal{A}$ là $\mathrm{Adv}_{\Pi}(\mathcal{A}) = \Pr[\mathcal{A} \text{ thắng}]$. Lược đồ là không thể giả mạo dưới thông điệp được chọn nếu mọi kẻ tấn công hiệu quả đều có lợi thế không đáng kể.
:::

Trò chơi không có bit bí mật nào, nên lợi thế là xác suất thắng, chứ không phải khoảng cách từ xác suất này đến $1/2$. Trong dạng mạnh của định nghĩa, kẻ tấn công cũng thắng với một chữ ký mới $\sigma^*$ trên một thông điệp cũ, miễn là cặp $(m^*, \sigma^*)$ không phải là một trong các câu trả lời. Chương 4 đưa ra hai định nghĩa như vậy cho các mã xác thực thông điệp (@def:hmsg-unforgeable).

## Một chữ ký không phải là một mã xác thực công khai

Một mã xác thực thông điệp (@def:hmsg-mac) dùng cùng một khóa $k$ để tính thẻ và để kiểm tra thẻ. Ai kiểm tra được một thẻ thì cũng tạo được một thẻ. Vì vậy một thẻ thuyết phục được người giữ khóa và không thuyết phục được ai khác. Nếu Bob đưa một văn bản có thẻ cho một thẩm phán, thì thẩm phán không thể biết Alice hay Bob đã viết văn bản đó. Một chữ ký được kiểm tra bằng $pk$, và $pk$ không cho khả năng ký. Vì vậy Bob có thể đưa một văn bản đã ký cho bất kỳ ai, và về sau Alice không thể chối bỏ văn bản này, trừ khi khóa bí mật của Alice đã bị đánh cắp. Tính chất này được gọi là tính không thể chối bỏ. Cái giá phải trả là tốc độ và độ dài: việc tính một chữ ký tốn kém hơn nhiều so với việc tính một thẻ.

Còn một khác biệt thứ hai. Chương 4 dựng các mã xác thực cho một thông điệp, và các mã xác thực này chống lại được mọi kẻ tấn công, kể cả kẻ tấn công không bị giới hạn thời gian. Không lược đồ chữ ký nào làm được điều này. Một kẻ tấn công không bị giới hạn thời gian thử mọi xâu $\sigma$ có một độ dài cho trước cho đến khi $\mathrm{Vrfy}_{pk}(m^*, \sigma) = 1$, và phép kiểm tra là công khai. Vì vậy mọi lược đồ chữ ký đều cần một cận cho thời gian của kẻ tấn công và một giả thiết về độ khó. Mục 8.2 chỉ ra rằng một hàm một chiều là đủ.

## Chữ ký RSA sách giáo khoa

Đề xuất đầu tiên cho chữ ký là RSA dùng theo chiều ngược lại. Khóa công khai là $(N, e)$ và khóa bí mật là $(N, d)$ với $ed \equiv 1 \pmod{\lambda_C(N)}$. Chữ ký trên $m \in \mathbb{Z}/N$ là $\sigma = m^d \bmod N$, và phép kiểm tra hỏi xem $\sigma^e \equiv m \pmod N$ có đúng không. Theo @lem:rsac-carmichael, lược đồ là đúng: ta có $\sigma^e = m^{de} \equiv m \pmod N$ với mọi $m$. Ta gọi lược đồ này là RSA sách giáo khoa. Các chữ ký của lược đồ này dễ bị giả mạo.

::: proposition prop:dsig-textbook-rsa (Chữ ký RSA sách giáo khoa có thể bị giả mạo)
Lược đồ RSA sách giáo khoa không có tính không thể giả mạo dưới thông điệp được chọn.

1. Không cần truy vấn nào, một kẻ tấn công chọn một $\sigma \in \mathbb{Z}/N$ bất kỳ và trả về cặp hợp lệ $(\sigma^e \bmod N, \sigma)$.
2. Nếu $\sigma_1$ và $\sigma_2$ là các chữ ký hợp lệ trên $m_1$ và $m_2$, thì $\sigma_1 \sigma_2 \bmod N$ là một chữ ký hợp lệ trên $m_1 m_2 \bmod N$. Vì vậy một kẻ tấn công muốn có một chữ ký trên $m$ thì hỏi các chữ ký trên $m_1$ và $m_2$ với $m_1 m_2 \equiv m$ và $m_1, m_2 \ne m$, và thắng với xác suất 1.
:::

Chứng minh là @exr:dsig-textbook-rsa. Cả hai phần đều dựa trên đẳng thức $(\sigma_1 \sigma_2)^e = \sigma_1^e \sigma_2^e$. Cách giả mạo thứ nhất cho một thông điệp mà kẻ tấn công không chọn. Cách thứ hai cho bất kỳ thông điệp nào mà kẻ tấn công muốn. Định nghĩa tính cả hai là những lần thắng.

::: example ex:dsig-rsa-forgery (Một chữ ký giả mạo với khóa mẫu)
Lấy khóa mẫu của Chương 5 (@ex:rsac-running-key): $N = 1032247$, $e = 3$ và $d = 171703$. Kẻ tấn công muốn có một chữ ký trên $m = 2024$, nhưng không được hỏi chữ ký này. Kẻ tấn công hỏi $m_1 = 2$ và $m_2 = 1012$, và nhận được $\sigma_1 = 2^{d} \bmod N = 147521$ và $\sigma_2 = 1012^{d} \bmod N = 1012999$. Kẻ tấn công trả về
$$ \sigma^* = 147521 \cdot 1012999 \bmod 1032247 = 227289 . $$
Phép kiểm tra thành công: $227289^3 \bmod 1032247 = 2024$. Chữ ký này đúng bằng $2024^d \bmod N$, là chữ ký mà người ký sẽ đưa ra. Với cách giả mạo thứ nhất, kẻ tấn công chọn $\sigma = 1000$ và nhận được cặp hợp lệ $(784904, 1000)$, vì $1000^3 \bmod N = 784904$.
:::

## Băm rồi ký

Lược đồ RSA sách giáo khoa ký các số nhỏ hơn $N$. Các lược đồ khác ký các xâu có một độ dài cố định $\ell$. Cắt một thông điệp dài thành các khối và ký từng khối thì không an toàn: kẻ tấn công đổi thứ tự các khối hoặc bỏ đi một số khối. Lời giải là băm thông điệp trước. Khóa của hàm băm trở thành một phần của khóa công khai, theo dạng có khóa của @def:hmsg-collision-resistant.

::: theorem thm:dsig-hash-and-sign (Băm rồi ký)
Cho $\Pi = (\mathrm{Gen}, \mathrm{Sign}, \mathrm{Vrfy})$ là một lược đồ chữ ký cho các thông điệp $\ell(\lambda)$ bit, và cho $(\mathrm{Gen}_H, H)$ là một hàm băm với giá trị $\ell(\lambda)$ bit. Đặt $\Pi'$ là lược đồ sau cho các thông điệp trong $\{0,1\}^*$:

1. thuật toán $\mathrm{Gen}'(1^\lambda)$ lấy $(pk, sk) \leftarrow \mathrm{Gen}(1^\lambda)$ và $s \leftarrow \mathrm{Gen}_H(1^\lambda)$, và trả về $pk' = (pk, s)$ và $sk' = (sk, s)$;
2. thuật toán ký là $\mathrm{Sign}'_{sk'}(m) = \mathrm{Sign}_{sk}(H^s(m))$;
3. thuật toán kiểm tra là $\mathrm{Vrfy}'_{pk'}(m, \sigma) = \mathrm{Vrfy}_{pk}(H^s(m), \sigma)$.

Với mọi kẻ tấn công $\mathcal{A}$ chống lại $\Pi'$, có các kẻ tấn công $\mathcal{B}_1$ chống lại $\Pi$ và $\mathcal{B}_2$ chống lại hàm băm, mỗi kẻ tấn công chạy trong thời gian xấp xỉ thời gian của $\mathcal{A}$, với
$$ \mathrm{Adv}_{\Pi'}(\mathcal{A}) \le \mathrm{Adv}_{\Pi}(\mathcal{B}_1) + \Pr[\mathcal{B}_2 \text{ tìm được một va chạm}] . $$ {#eq:dsig-hash-and-sign}
Vậy nếu $\Pi$ là không thể giả mạo dưới thông điệp được chọn và hàm băm có tính kháng va chạm, thì $\Pi'$ là không thể giả mạo dưới thông điệp được chọn.
:::

::: proof
Chạy trò chơi $\mathsf{Forge}_{\mathcal{A}, \Pi'}$. Gọi $m_1, \dots, m_q$ là các truy vấn của $\mathcal{A}$ và $(m^*, \sigma^*)$ là kết quả của $\mathcal{A}$. Gọi $W$ là biến cố $\mathcal{A}$ thắng, và $C$ là biến cố $H^s(m^*) = H^s(m_i)$ với một $i$ nào đó. Khi đó $\Pr[W] = \Pr[W \wedge C] + \Pr[W \wedge \neg C]$, và ta chặn trên hai số hạng này.

Kẻ tấn công $\mathcal{B}_2$ nhận một khóa $s$ từ trò chơi va chạm. Kẻ tấn công này tự lấy $(pk, sk) \leftarrow \mathrm{Gen}(1^\lambda)$, đưa $(pk, s)$ cho $\mathcal{A}$, và trả lời mỗi truy vấn $m_i$ bằng $\mathrm{Sign}_{sk}(H^s(m_i))$. Đây đúng là các khóa và các câu trả lời của trò chơi thật. Khi $\mathcal{A}$ dừng, $\mathcal{B}_2$ tìm một $i$ với $H^s(m_i) = H^s(m^*)$ và trả về $(m_i, m^*)$. Trên biến cố $W \wedge C$ ta có $m^* \notin Q$, nên $m^* \ne m_i$, và cặp này là một va chạm. Do đó $\Pr[W \wedge C] \le \Pr[\mathcal{B}_2 \text{ tìm được một va chạm}]$.

Kẻ tấn công $\mathcal{B}_1$ nhận $pk$ từ trò chơi $\mathsf{Forge}$ cho $\Pi$. Kẻ tấn công này tự lấy $s \leftarrow \mathrm{Gen}_H(1^\lambda)$ và đưa $(pk, s)$ cho $\mathcal{A}$. Với một truy vấn $m_i$, kẻ tấn công $\mathcal{B}_1$ hỏi máy tiên tri của chính mình một chữ ký trên $H^s(m_i)$ và chuyển câu trả lời cho $\mathcal{A}$. Một lần nữa $\mathcal{A}$ thấy trò chơi thật. Cuối cùng $\mathcal{B}_1$ trả về $(H^s(m^*), \sigma^*)$. Trên biến cố $W$, đẳng thức kiểm tra $\mathrm{Vrfy}_{pk}(H^s(m^*), \sigma^*) = 1$ đúng. Trên biến cố $\neg C$, xâu $H^s(m^*)$ khác mọi truy vấn $H^s(m_i)$ của $\mathcal{B}_1$. Vậy trên biến cố $W \wedge \neg C$, kẻ tấn công $\mathcal{B}_1$ thắng, và $\Pr[W \wedge \neg C] \le \mathrm{Adv}_{\Pi}(\mathcal{B}_1)$.

Mỗi kẻ tấn công $\mathcal{B}_1$ và $\mathcal{B}_2$ chạy $\mathcal{A}$ một lần, với thêm $q$ phép băm và, đối với $\mathcal{B}_2$, thêm $q$ chữ ký. Nếu cả hai số hạng ở vế phải của @eq:dsig-hash-and-sign đều không đáng kể, thì vế trái cũng không đáng kể.
:::

Định lý này không cứu được lược đồ RSA sách giáo khoa: ở trường hợp này chính $\Pi$ không an toàn, và cận không nói được điều gì. Tuy vậy chữ ký $H(m)^d \bmod N$ vẫn là ý tưởng đúng. Mục 8.3 chứng minh rằng chữ ký này an toàn khi $H$ là một tiên tri ngẫu nhiên có các giá trị phủ toàn bộ $\mathbb{Z}/N$. Tính kháng va chạm là quá yếu cho chứng minh đó, vì tấn công dựa trên phép nhân của @prop:dsig-textbook-rsa chỉ cần ba thông điệp có các giá trị băm thỏa mãn $H(m_1) H(m_2) \equiv H(m)$, và tính kháng va chạm không cấm những thông điệp như vậy.

::: check chk:dsig-opening
1. Trong trò chơi của @def:dsig-unforgeable, kẻ tấn công hỏi một chữ ký trên $m$ rồi trả về $(m, \sigma')$ với một chữ ký hợp lệ mới $\sigma'$. Kẻ tấn công có thắng trong dạng thường không? Trong dạng mạnh thì sao?
2. Với khóa mẫu, thông điệp nào có chữ ký là $2$?
3. Vì sao một mã xác thực thông điệp có thể an toàn trước mọi kẻ tấn công, trong khi một lược đồ chữ ký thì không?
:::
