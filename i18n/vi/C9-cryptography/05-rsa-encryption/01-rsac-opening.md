---
title: "Hai khóa"
source: content/C9-cryptography/05-rsa-encryption/01-rsac-opening.md
source_hash: "70bc4230"
translator: agent
reviewed_by: ""
---

Alice muốn gửi một bí mật cho Bob. Hai người chưa bao giờ gặp nhau, và mọi lời giữa họ đều đi qua một đường truyền mà ai cũng đọc được. Với các hệ mã của Chương 3, điều này không làm được: cả hai bên phải giữ khóa trước thông điệp đầu tiên, và đường truyền không mang khóa đi được. Bob có thể giải bài toán này nếu khóa của Bob có hai phần. Bob công bố phần thứ nhất, khóa công khai, cho mọi người. Bob giữ phần thứ hai, khóa bí mật. Mọi người đều mã hóa được bằng khóa công khai, và chỉ Bob giải mã được.

::: definition def:rsac-public-key-encryption (Mã hóa khóa công khai)
Một **hệ mã hóa khóa công khai** $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ gồm ba thuật toán hiệu quả.

- Thuật toán $\mathrm{Gen}$ nhận $1^\lambda$ và trả về một cặp $(pk, sk)$ gồm một khóa công khai và một khóa bí mật. Khóa công khai xác định một tập hữu hạn $\mathcal{M}_{pk}$ các thông điệp.
- Thuật toán $\mathrm{Enc}$ nhận $pk$ và một thông điệp $m \in \mathcal{M}_{pk}$, rồi trả về một bản mã $c = \mathrm{Enc}(pk, m)$. Thuật toán này có thể dùng các lựa chọn ngẫu nhiên của riêng nó.
- Thuật toán $\mathrm{Dec}$ nhận $sk$ và một từ $c$, rồi trả về một thông điệp hoặc ký hiệu $\bot$, mà không có lựa chọn ngẫu nhiên nào.

Hệ mã hóa là đúng nếu $\mathrm{Dec}(sk, \mathrm{Enc}(pk, m)) = m$ với mọi cặp $(pk, sk)$ mà $\mathrm{Gen}$ có thể trả về, mọi $m \in \mathcal{M}_{pk}$ và mọi lựa chọn ngẫu nhiên của $\mathrm{Enc}$.
:::

Hệ mã hóa này có cùng ba thuật toán như một hệ mã đối xứng. Điểm khác nằm ở chỗ ai biết điều gì. Phép mã hóa chỉ cần $pk$, và $pk$ là công khai. Vậy kẻ tấn công biết $pk$, và kẻ tấn công có thể mã hóa mọi thông điệp mà nó muốn. Ký hiệu $\bot$ là câu trả lời cho một từ không phải là bản mã đúng, như trong Chương 3.

::: example ex:rsac-running-key (Khóa mẫu)
F1 mô tả RSA như sau. Thuật toán $\mathrm{Gen}$ chọn hai số nguyên tố khác nhau $p$ và $q$, rồi đặt $N = pq$. Thuật toán này chọn $e$ thỏa mãn $\gcd(e, (p - 1)(q - 1)) = 1$ và tính $d$ thỏa mãn $ed \equiv 1 \pmod{(p - 1)(q - 1)}$. Khóa công khai là $pk = (N, e)$ và khóa bí mật là $sk = (N, d)$. Khi đó $\mathrm{Enc}(pk, m) = m^e \bmod N$ và $\mathrm{Dec}(sk, c) = c^d \bmod N$ với $m, c \in \mathbb{Z}/N\mathbb{Z}$. Trong chương này ta lấy $d$ theo môđun hàm Carmichael $\lambda_C(N)$, và @sec:rsac-assumption giải thích vì sao cách này đúng. Khóa mẫu của chương là
$$ p = 1019, \quad q = 1013, \quad N = 1032247, \quad e = 3, \quad d = 171703 . $$ {#eq:rsac-running-key}
Ở đây $p - 1 = 2 \cdot 509$ và $q - 1 = 2^2 \cdot 11 \cdot 23$, nên theo @prop:ord-carmichael-formula ta có $\lambda_C(N) = \operatorname{lcm}(1018, 1012) = 515108$, và $3 \cdot 171703 = 515109 = 1 + 515108$. Thông điệp $m = 2024$ có bản mã
$$ c = 2024^3 \bmod 1032247 = 461920 , $$ {#eq:rsac-running-ciphertext}
và ta có $461920^{171703} \bmod 1032247 = 2024$. Theo môđun $\varphi(N) = 1030216$, nghịch đảo của 3 là $686811$, và số mũ này giải mã theo cùng một cách.
:::

Hệ mã hóa trong ví dụ không có lựa chọn ngẫu nhiên nào. @sec:rsac-textbook chỉ ra rằng đây là một lỗi chết người, và tên gọi RSA dạng sách giáo khoa (textbook RSA) dùng để chỉ dạng này. @sec:rsac-padding bổ sung lựa chọn ngẫu nhiên. Trước hết ta cần một định nghĩa nhận ra được lỗi đó.

## Hai trò chơi

Độ an toàn là một trò chơi, như trong Chương 1. Kẻ tấn công $\mathcal{A}$ chọn hai thông điệp, nhận bản mã của một trong hai thông điệp đó, và đoán đó là thông điệp nào. Điểm mới là $\mathcal{A}$ nhận khóa công khai ngay từ đầu.

::: definition def:rsac-pke-security (Độ an toàn trước tấn công chọn bản rõ và chọn bản mã)
Cho $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ là một hệ mã hóa khóa công khai. Trò chơi chọn bản rõ diễn ra như sau.

1. Người thách đấu $\mathcal{C}$ chọn $(pk, sk) \leftarrow \mathrm{Gen}(1^\lambda)$ và $b \leftarrow \{0, 1\}$, rồi gửi $pk$ cho $\mathcal{A}$.
2. Kẻ tấn công $\mathcal{A}$ gửi hai thông điệp $m_0, m_1 \in \mathcal{M}_{pk}$ có cùng độ dài, và nhận bản mã thách đấu $c^* = \mathrm{Enc}(pk, m_b)$.
3. Kẻ tấn công $\mathcal{A}$ gửi một bit $b'$, và thắng nếu $b' = b$.

Trong trò chơi chọn bản mã, $\mathcal{A}$ còn có thể gửi một từ $c$ vào bất kỳ lúc nào, và nhận $\mathrm{Dec}(sk, c)$. Sau bước 2, truy vấn $c = c^*$ không được phép.

Hệ mã hóa an toàn trước tấn công chọn bản rõ, hay có độ an toàn CPA, nếu với mọi kẻ tấn công hiệu quả, lợi thế $\mathrm{Adv}(\mathcal{A}) = \lvert \Pr[b' = b] - \frac12 \rvert$ trong trò chơi thứ nhất là không đáng kể. Hệ mã hóa an toàn trước tấn công chọn bản mã, hay có độ an toàn CCA, nếu khẳng định đó cũng đúng trong trò chơi thứ hai.
:::

Hãy so sánh định nghĩa này với @def:symc-cpa. Ở đó $\mathcal{A}$ có thể đặt lấy các bản mã dưới khóa bị giấu. Ở đây khóa mã hóa không bị giấu, và $\mathcal{A}$ tự tính $\mathrm{Enc}(pk, m)$ cho mọi $m$ mà nó muốn. Vậy một máy tiên tri mã hóa không cho thêm điều gì mới, và trò chơi không có máy tiên tri này. Trò chơi chọn bản mã là trò chơi của @def:symc-cca với một khóa công khai. Các truy vấn giải mã mô hình hóa một bên nhận có trả lời các câu hỏi về bản mã.

::: proposition prop:rsac-deterministic (Một hệ mã hóa không có lựa chọn ngẫu nhiên thì thất bại)
Giả sử $\mathrm{Enc}$ không thực hiện lựa chọn ngẫu nhiên nào, và $\mathcal{M}_{pk}$ chứa hai thông điệp khác nhau $m_0 \ne m_1$ có cùng độ dài. Khi đó có một kẻ tấn công chỉ tính một bản mã và đạt lợi thế $\frac12$ trong trò chơi chọn bản rõ.
:::

::: proof
Kẻ tấn công $\mathcal{A}$ gửi $m_0, m_1$ và nhận $c^*$. Kẻ tấn công tính $c_0 = \mathrm{Enc}(pk, m_0)$ bằng khóa công khai, trả lời $b' = 0$ nếu $c^* = c_0$, và trả lời $b' = 1$ trong trường hợp ngược lại. Nếu $b = 0$ thì $c^* = c_0$, vì $\mathrm{Enc}$ không thực hiện lựa chọn ngẫu nhiên nào. Nếu $b = 1$ thì $c^* = \mathrm{Enc}(pk, m_1) \ne c_0$, vì theo tính đúng ta có $\mathrm{Dec}(sk, c^*) = m_1 \ne m_0 = \mathrm{Dec}(sk, c_0)$. Vậy $\mathcal{A}$ luôn đúng, và $\mathrm{Adv}(\mathcal{A}) = 1 - \frac12 = \frac12$.
:::

Chứng minh này là chứng minh của @prop:symc-deterministic, nhưng không có truy vấn. Vậy RSA sách giáo khoa không có độ an toàn CPA. Ai thấy $c^* = 461920$ và ngờ rằng thông điệp là 2024 có thể kiểm tra điều này bằng một phép lập phương theo môđun $N$.

## Một thông điệp là đủ

Một kẻ tấn công thật thấy nhiều bản mã. Trong trò chơi với $t$ cặp, $\mathcal{A}$ nhận $pk$ rồi gửi tối đa $t$ cặp $(m_0^i, m_1^i)$, mỗi cặp gồm hai thông điệp có cùng độ dài. Kẻ tấn công nhận $\mathrm{Enc}(pk, m_b^i)$ cho mỗi cặp, với cùng một bit $b$ cho mọi cặp, và các phép mã hóa dùng những lựa chọn ngẫu nhiên độc lập. Ở dạng chọn bản mã, kẻ tấn công còn có thể yêu cầu giải mã, nhưng không được yêu cầu giải mã một bản mã mà nó đã nhận làm câu trả lời cho một cặp. Với các hệ mã đối xứng, @prop:symc-many cần máy tiên tri mã hóa để quy trò chơi này về một cặp. Với một khóa công khai, không cần máy tiên tri nào.

::: proposition prop:rsac-one-message (Một thông điệp là đủ)
Cho $\mathcal{A}$ là một kẻ tấn công trong trò chơi với nhiều nhất là $t \ge 1$ cặp. Khi đó có một kẻ tấn công $\mathcal{B}$ trong trò chơi của @def:rsac-pke-security sao cho $\mathcal{B}$ chạy $\mathcal{A}$ một lần, tính nhiều nhất là $t - 1$ bản mã, và có
$$ \mathrm{Adv}(\mathcal{B}) = \frac{\mathrm{Adv}(\mathcal{A})}{t} . $$ {#eq:rsac-one-message}
Khẳng định này đúng với trò chơi chọn bản rõ, và cũng đúng với trò chơi chọn bản mã, trong đó $\mathcal{B}$ hỏi các truy vấn giải mã của $\mathcal{A}$. Vậy một hệ mã hóa có độ an toàn CPA vẫn an toàn khi số thông điệp bị chặn bởi một đa thức, và một hệ mã hóa có độ an toàn CCA cũng vậy trong trò chơi chọn bản mã.
:::

Chứng minh là @exr:rsac-one-message. Biến lai $H_i$ trả lời $i$ cặp đầu tiên bằng $m_1$ và các cặp còn lại bằng $m_0$. Kẻ tấn công $\mathcal{B}$ chọn ngẫu nhiên $i$, đặt bản mã thách đấu của chính mình vào vị trí $i$, và tính $t - 1$ bản mã còn lại bằng $pk$. Khi đó @thm:secd-hybrid và @prop:secd-two-forms cho @eq:rsac-one-message. Ở dạng chọn bản mã, các truy vấn của $\mathcal{A}$ là những truy vấn được phép của $\mathcal{B}$, vì $\mathcal{A}$ không bao giờ hỏi một bản mã mà nó đã nhận.

Một thông điệp dài được cắt thành nhiều phần, và từng phần được mã hóa. Theo @prop:rsac-one-message, một hệ mã hóa có độ an toàn CPA vẫn an toàn khi được dùng theo cách này. Tuy nhiên, các hệ mã hóa khóa công khai chạy chậm, và các hệ thống thực tế chỉ mã hóa một khóa ngắn theo cách này. @sec:rsac-hybrid bàn về điều đó.

::: pitfall pit:rsac-one-way (Khó đảo ngược không có nghĩa là an toàn)
Câu “không ai tìm được $m$ từ $m^e \bmod N$” là một khẳng định về tính một chiều. Khẳng định này vẫn cho phép $\mathcal{A}$ tìm bit cuối của $m$, hoặc kiểm tra một phỏng đoán, như ở trên. @def:rsac-pke-security đòi hỏi không có thông tin nào về $m$ lộ ra, ngoài độ dài của thông điệp.
:::

::: check chk:rsac-opening
1. Mã hóa $m = 10$ bằng khóa mẫu @eq:rsac-running-key, và giải mã kết quả.
2. Một hệ mã hóa chọn $r \leftarrow \{0, 1\}$ và gửi $\mathrm{Enc}(pk, m) = (r, m^e \bmod N)$. @prop:rsac-deterministic có còn áp dụng được không, và hệ mã hóa này có độ an toàn CPA không?
3. Trong trò chơi với $t = 4$ cặp, một kẻ tấn công có lợi thế $0.2$. @prop:rsac-one-message cho lợi thế bao nhiêu với một thông điệp?
:::
