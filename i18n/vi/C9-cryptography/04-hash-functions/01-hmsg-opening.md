---
title: "Ai đã viết điều này?"
source: content/C9-cryptography/04-hash-functions/01-hmsg-opening.md
source_hash: "c4751854"
translator: agent
reviewed_by: ""
---

Một bên nhận nhận được một thông điệp và đặt ra hai câu hỏi. Thông điệp có đến từ người có chung khóa với tôi không? Có ai đã thay đổi thông điệp trên đường đi không? Phép mã hóa không trả lời hai câu hỏi này. Trong chế độ bộ đếm, một kẻ tấn công thay đổi một bit của bản mã thì thay đổi đúng bit đó của thông điệp, và bên nhận không thấy sự thay đổi này (@prop:symc-malleable, @ex:symc-flip). Nhiều thông điệp hoàn toàn không cần giữ bí mật, chẳng hạn một bảng giá công khai hay bản cập nhật của một chương trình, nhưng chúng vẫn cần được bảo vệ trước những thay đổi.

Câu trả lời là một thẻ xác thực ngắn. Bên gửi tính thẻ từ thông điệp và khóa chung, và bên nhận kiểm tra thẻ bằng cùng khóa đó.

::: definition def:hmsg-mac (Mã xác thực thông điệp)
Một **mã xác thực thông điệp**, hay MAC, gồm ba thuật toán hiệu quả $(\mathrm{Gen}, \mathrm{Mac}, \mathrm{Vrfy})$ và một tập $\mathcal{M}$ các thông điệp, là những xâu bit.

- Thuật toán $\mathrm{Gen}$ nhận $1^\lambda$ và trả về một khóa $k$.
- Thuật toán $\mathrm{Mac}$ nhận một khóa $k$ và một thông điệp $m \in \mathcal{M}$, và trả về một thẻ $t = \mathrm{Mac}_k(m)$. Thuật toán này có thể dùng những lựa chọn ngẫu nhiên của riêng nó.
- Thuật toán $\mathrm{Vrfy}$ nhận một khóa $k$, một thông điệp $m$ và một thẻ $t$, và trả về một bit, mà không thực hiện lựa chọn ngẫu nhiên nào. Giá trị 1 nghĩa là chấp nhận và giá trị 0 nghĩa là từ chối.

Tính đúng: $\mathrm{Vrfy}_k(m, \mathrm{Mac}_k(m)) = 1$ với mọi khóa $k$ mà $\mathrm{Gen}$ có thể trả về và mọi $m \in \mathcal{M}$.
:::

Phần lớn các mã xác thực trong chương này tính thẻ mà không thực hiện lựa chọn ngẫu nhiên nào. Khi đó $\mathrm{Vrfy}_k(m, t)$ tính lại $\mathrm{Mac}_k(m)$ và trả về 1 nếu giá trị này bằng $t$. Ta gọi đây là phép kiểm tra thông thường.

Kẻ tấn công được phép làm gì? Kẻ tấn công thấy trên đường truyền các thông điệp cùng với thẻ của chúng. Thường thì kẻ tấn công có thể chọn một số thông điệp trong đó: kẻ tấn công gửi một bức thư cho một người có máy chủ gắn thẻ vào thư, hoặc yêu cầu một ngân hàng chuyển một khoản tiền cho chính mình. Vì vậy ta cho kẻ tấn công chọn tất cả các thông điệp. Mục tiêu của kẻ tấn công là một thẻ hợp lệ cho một thông điệp mà bên gửi chưa bao giờ gắn thẻ. Ta không đòi hỏi thông điệp này có ích cho kẻ tấn công, vì lược đồ không thể biết những thông điệp nào có ích trong một ứng dụng.

::: definition def:hmsg-unforgeable (Tính không thể giả mạo dưới thông điệp được chọn)
Trò chơi giả mạo cho một mã xác thực $(\mathrm{Gen}, \mathrm{Mac}, \mathrm{Vrfy})$ diễn ra như sau.

1. Người thách đấu $\mathcal{C}$ lấy $k \leftarrow \mathrm{Gen}(1^\lambda)$.
2. Kẻ tấn công $\mathcal{A}$ nhận $1^\lambda$. Kẻ tấn công gửi các thông điệp $m \in \mathcal{M}$, lần lượt từng thông điệp một, và nhận $\mathrm{Mac}_k(m)$ cho mỗi thông điệp. Gọi $Q$ là tập các thông điệp mà kẻ tấn công đã gửi.
3. Kẻ tấn công $\mathcal{A}$ trả về một cặp $(m^*, t^*)$. Kẻ tấn công thắng nếu $\mathrm{Vrfy}_k(m^*, t^*) = 1$ và $m^* \notin Q$.

Lợi thế của $\mathcal{A}$ là $\Pr[\mathcal{A} \text{ thắng}]$. Mã xác thực có **tính không thể giả mạo dưới thông điệp được chọn**, và ta nói mã xác thực không thể giả mạo theo nghĩa tồn tại, nếu lợi thế này không đáng kể với mọi $\mathcal{A}$ hiệu quả.

Trong dạng mạnh, $Q$ là tập các cặp $(m, t)$ gồm các truy vấn và câu trả lời của chúng, và $\mathcal{A}$ thắng nếu $\mathrm{Vrfy}_k(m^*, t^*) = 1$ và $(m^*, t^*) \notin Q$. Một mã xác thực là không thể giả mạo theo nghĩa mạnh nếu mọi kẻ tấn công hiệu quả đều có lợi thế không đáng kể trong trò chơi này.
:::

Đây là một trò chơi trong đó kẻ tấn công phải tìm ra một xâu, nên lợi thế là xác suất thắng, như trong @def:secd-advantage. Trong dạng mạnh, một thẻ mới cho một thông điệp cũ cũng là một lần thắng. Với các mã xác thực dùng phép kiểm tra thông thường, hai dạng này là như nhau. Một mã xác thực như vậy có đúng một thẻ hợp lệ cho mỗi thông điệp, đó là $\mathrm{Mac}_k(m)$. Nếu $m^* \in Q$ thì thẻ hợp lệ duy nhất của $m^*$ là câu trả lời mà $\mathcal{A}$ đã nhận, và $(m^*, t^*) \in Q$. Vậy một lần thắng trong trò chơi mạnh là một lần thắng trong trò chơi thường. Với một mã xác thực có lựa chọn ngẫu nhiên, có thể xảy ra trường hợp mã xác thực không thể giả mạo nhưng không phải là không thể giả mạo theo nghĩa mạnh (@exr:hmsg-strong). Mục 4.8 cần đến dạng mạnh.

::: pitfall pit:hmsg-replay (Một thẻ hợp lệ trên một thông điệp cũ)
Trò chơi không tính $(m^*, t^*) \in Q$ là một lần thắng. Vì vậy một mã xác thực không thể giả mạo không ngăn được kẻ tấn công gửi lại một thông điệp cũ cùng với thẻ cũ của nó. Nếu dòng `PAY 100 EUR TO BOB` cùng với thẻ của dòng này đến ngân hàng hai lần thì ngân hàng trả tiền hai lần. Một mã xác thực không phát hiện được một lần phát lại như vậy. Bên gửi phải đặt một bộ đếm hoặc một thời điểm vào mỗi thông điệp, và bên nhận phải từ chối một giá trị đếm mà bên nhận đã thấy. Các lược đồ của Mục 4.8 làm điều này bằng số dùng một lần của chúng.
:::

## Một mã xác thực từ một hàm giả ngẫu nhiên

Chương 2 đã định nghĩa các hàm giả ngẫu nhiên (@def:owfn-prf), và ta nhắc lại định nghĩa. Một hàm có khóa $F$ tính một giá trị $F_k(x) \in \{0, 1\}^{\ell}$ từ một khóa $k \in \{0, 1\}^\lambda$ và một đầu vào $x \in \{0, 1\}^n$ trong thời gian đa thức, trong đó $n = n(\lambda)$ và $\ell = \ell(\lambda)$ là các đa thức. Một bộ phân biệt $\mathcal{D}$ nhận $1^\lambda$ và gửi các đầu vào do mình chọn, lần lượt từng đầu vào một. Trong một thế giới, các câu trả lời là $F_k(x)$ với một khóa phân phối đều $k$. Trong thế giới kia, các câu trả lời là $R(x)$ với một hàm ngẫu nhiên phân phối đều $R \colon \{0, 1\}^n \to \{0, 1\}^{\ell}$. Bộ phân biệt $\mathcal{D}$ trả về một bit, và lợi thế của bộ phân biệt là
$$ \mathrm{Adv}^{\mathrm{prf}}_F(\mathcal{D}) = \bigl\lvert \Pr[\mathcal{D}^{F_k} = 1] - \Pr[\mathcal{D}^{R} = 1] \bigr\rvert . $$ {#eq:hmsg-prf}
Hàm $F$ là một hàm giả ngẫu nhiên nếu lợi thế này không đáng kể với mọi $\mathcal{D}$ hiệu quả. Không cần lấy một hàm ngẫu nhiên phân phối đều ngay từ đầu. Hãy lấy một giá trị phân phối đều mới cho mỗi đầu vào mới, và lặp lại giá trị cũ cho một đầu vào cũ: các câu trả lời có cùng phân phối.

Một hàm giả ngẫu nhiên là một mã xác thực: đặt $\mathrm{Mac}_k(m) = F_k(m)$ với $m \in \{0, 1\}^n$, với phép kiểm tra thông thường. Chứng minh độ an toàn của mã xác thực này là phép quy dẫn đầu tiên của chương, và chứng minh này ngắn.

::: theorem thm:hmsg-prf-mac (Một hàm giả ngẫu nhiên là một mã xác thực)
Cho $F$ là một hàm có khóa với đầu vào $n$ bit và giá trị $\ell$ bit, và đặt $\mathrm{Mac}_k = F_k$ trên $\mathcal{M} = \{0, 1\}^n$, với phép kiểm tra thông thường. Với mọi kẻ giả mạo $\mathcal{A}$ hỏi $q$ truy vấn trong thời gian $t$, có một bộ phân biệt $\mathcal{D}$ hỏi nhiều nhất là $q + 1$ truy vấn trong thời gian khoảng $t$, với
$$ \Pr[\mathcal{A} \text{ thắng}] \le \mathrm{Adv}^{\mathrm{prf}}_F(\mathcal{D}) + 2^{-\ell} . $$ {#eq:hmsg-prf-mac}
Vậy nếu $F$ là một hàm giả ngẫu nhiên và $2^{-\ell}$ không đáng kể thì mã xác thực là không thể giả mạo theo nghĩa mạnh.
:::

::: proof
Bộ phân biệt $\mathcal{D}$ chạy $\mathcal{A}$ và trả lời mỗi truy vấn $m$ của $\mathcal{A}$ bằng câu trả lời $O(m)$ của máy tiên tri $O$ của chính mình. Bộ phân biệt giữ tập $Q$ các truy vấn này. Khi $\mathcal{A}$ trả về $(m^*, t^*)$, bộ phân biệt $\mathcal{D}$ trả về 0 nếu $m^* \in Q$. Trong trường hợp ngược lại, bộ phân biệt hỏi $O(m^*)$ và trả về 1 nếu $O(m^*) = t^*$.

Nếu $O = F_k$ thì $\mathcal{A}$ thấy đúng trò chơi giả mạo, và $\mathcal{D}$ trả về 1 đúng khi $\mathcal{A}$ thắng. Vậy $\Pr[\mathcal{D}^{F_k} = 1] = \Pr[\mathcal{A} \text{ thắng}]$.

Nếu $O = R$ thì $\mathcal{D}$ chỉ trả về 1 khi $m^* \notin Q$ và $R(m^*) = t^*$. Hãy lấy các giá trị của $R$ vào lúc chúng được hỏi đến. Giá trị $R(m^*)$ được lấy sau khi $\mathcal{A}$ đã chọn $t^*$, và giá trị này có phân phối đều trên $\{0, 1\}^\ell$. Vậy $\Pr[\mathcal{D}^{R} = 1] \le 2^{-\ell}$. Hiệu của hai xác suất cho @eq:hmsg-prf-mac. Bộ phân biệt $\mathcal{D}$ hỏi $q$ truy vấn của $\mathcal{A}$ và thêm một truy vấn nữa, và bộ phân biệt chỉ thêm vào thời gian của $\mathcal{A}$ phần việc dành cho tập $Q$. Mã xác thực dùng phép kiểm tra thông thường, nên mã xác thực này là không thể giả mạo theo nghĩa mạnh khi mã xác thực là không thể giả mạo.
:::

Số hạng $2^{-\ell}$ là xác suất của một lần đoán, và không mã xác thực nào có thẻ $\ell$ bit tránh được số hạng này: với phép kiểm tra thông thường, một thẻ ngẫu nhiên là hợp lệ với xác suất $2^{-\ell}$. Với thẻ 32 bit, xác suất này là khoảng một phần bốn tỷ cho mỗi lần thử, và mỗi lần thử làm kẻ tấn công tốn một thông điệp gửi đến bên nhận. Mã xác thực Poly1305 của Mục 4.8 có thẻ 128 bit [@rfc8439, Mục 2.5].

Trong thực tế, $F$ là một hệ mã khối $E$ với khối $n$ bit, và $\mathcal{M}$ chỉ có một khối. Chương 3 so một hệ mã khối với một hoán vị phân phối đều $P$ (@def:symc-block-cipher), còn @thm:hmsg-prf-mac cần một hàm phân phối đều $R$. Bước chuyển giữa hai đối tượng này tốn ít, theo bổ đề chuyển đổi của Chương 2 (@lem:owfn-switching). Lý do ngắn gọn như sau. Giả sử $\mathcal{D}$ hỏi nhiều nhất là $q$ đầu vào khác nhau; một đầu vào lặp lại không cho bộ phân biệt điều gì, vì bộ phân biệt đã biết câu trả lời. Với $R$, máy tiên tri có thể lấy một khối phân phối đều và độc lập cho mỗi đầu vào mới. Với $P$, máy tiên tri làm như vậy, nhưng khi một khối lặp lại một câu trả lời trước đó, máy tiên tri lấy lại cho đến khi được một khối mới. Vậy hai máy tiên tri trùng nhau, trừ khi có một khối lặp lại trong các lần lấy đầu tiên. Đây là tình huống của @ex:secd-repeats với khối $n$ bit, và @eq:secd-repeats cho
$$ \bigl\lvert \Pr[\mathcal{D}^{P} = 1] - \Pr[\mathcal{D}^{R} = 1] \bigr\rvert \le \frac{q(q-1)}{2^{n+1}} . $$ {#eq:hmsg-switch}
Vậy với mã xác thực $\mathrm{Mac}_k = E_k$, cận @eq:hmsg-prf-mac đúng khi thay $\mathrm{Adv}^{\mathrm{prf}}_F(\mathcal{D})$ bằng lợi thế của $\mathcal{D}$ đối với $E$, cộng thêm số hạng $q(q+1)/2^{n+1}$ cho $q + 1$ truy vấn của bộ phân biệt. Với $n = 128$ và $q = 2^{32}$, số hạng này khoảng $2^{-65}$. Vậy @thm:hmsg-prf-mac cho một mã xác thực tốt cho các thông điệp một khối. Phần còn lại của chương nói về các thông điệp dài.

## Xích các khối là chưa đủ

Ý tưởng đầu tiên cho các thông điệp dài chép lại chế độ xích các khối mã (@def:symc-cbc). Cho $E$ là một hệ mã khối với khối $n$ bit, và cho $m = m_1 \| \cdots \| m_s$ là một thông điệp gồm $s$ khối. Đặt
$$ t_0 = 0^n, \qquad t_i = E_k(t_{i-1} \oplus m_i) \quad (i = 1, \ldots, s), \qquad \mathrm{Mac}_k(m) = t_s , $$ {#eq:hmsg-cbc-mac}
với phép kiểm tra thông thường. Có hai điểm khác với phép mã hóa: giá trị khởi đầu là khối cố định $0^n$, và chỉ khối cuối cùng là thẻ. Cả hai điểm đều cần thiết. Nếu một giá trị khởi đầu ngẫu nhiên được gửi cùng với thẻ, kẻ tấn công thay đổi $m_1$ và giá trị khởi đầu bởi cùng một khối, và thẻ vẫn hợp lệ. Nếu thẻ của một thông điệp hai khối $(m_1, m_2)$ là mọi khối $(t_1, t_2)$ của chuỗi, thì cặp $(t_2, t_1)$ là một thẻ hợp lệ của thông điệp $(m_2 \oplus t_1, m_1 \oplus t_2)$.

Với các thông điệp có cùng một số khối cố định $s$, mã xác thực này là không thể giả mạo khi $E$ là một hàm giả ngẫu nhiên [@katzlindell2020, Chương 4]. Chứng minh dài hơn chứng minh của @thm:hmsg-prf-mac, và ta không trình bày chứng minh này ở đây. Nếu độ dài có thể thay đổi, mã xác thực thất bại ngay lập tức.

::: proposition prop:hmsg-cbc-mac-fails (Một sự giả mạo khi độ dài thay đổi)
Giả sử mã xác thực @eq:hmsg-cbc-mac chấp nhận các thông điệp một khối và hai khối. Một kẻ tấn công hỏi thẻ $t_1$ của thông điệp một khối $m_1$ và thẻ $t_2$ của thông điệp một khối $m_2$. Khi đó thẻ của thông điệp hai khối $m_1 \| (m_2 \oplus t_1)$ là $t_2$. Vậy kẻ tấn công thắng trò chơi giả mạo với xác suất 1.
:::

::: proof
Chuỗi của thông điệp mới bắt đầu bằng $E_k(0^n \oplus m_1) = t_1$. Bước thứ hai là $E_k(t_1 \oplus m_2 \oplus t_1) = E_k(m_2) = t_2$. Thông điệp mới có hai khối, còn mỗi truy vấn có một khối, nên thông điệp này là mới.
:::

Kẻ tấn công không biết $k$ và không phá $E$. Kẻ tấn công dùng chuỗi: phép xor với $t_1$ triệt tiêu bước đầu tiên, và bước thứ hai lại bắt đầu từ không. @exr:hmsg-cbc-fails cho thấy một truy vấn là đủ, và theo cách này kẻ tấn công nối hai thông điệp có độ dài bất kỳ đã có thẻ.

::: example ex:hmsg-cbc-forgery (Một sự giả mạo với hai truy vấn)
Lấy các khối 8 bit, viết ở hệ thập lục phân, và hệ mã đồ chơi
$$ E_k(x) = 167 \cdot (x \oplus k) + 13 \bmod 256 $$
với khóa $k = \texttt{5a}$. Hệ mã này là một hoán vị của các byte, vì 167 là số lẻ, và hệ mã này không an toàn. Kẻ tấn công không biết $k$.

Truy vấn thứ nhất là $m_1 = \texttt{41}$. Khi đó $\texttt{41} \oplus \texttt{5a} = \texttt{1b} = 27$, và $167 \cdot 27 + 13 = 4522 \equiv 170 \pmod{256}$, nên $t_1 = \texttt{aa}$. Truy vấn thứ hai là $m_2 = \texttt{42}$. Khi đó $\texttt{42} \oplus \texttt{5a} = \texttt{18} = 24$ và $167 \cdot 24 + 13 = 4021 \equiv 181$, nên $t_2 = \texttt{b5}$.

Kẻ tấn công tính $m_2 \oplus t_1 = \texttt{42} \oplus \texttt{aa} = \texttt{e8}$ và gửi thông điệp $(\texttt{41}, \texttt{e8})$ cùng với thẻ $\texttt{b5}$. Bên nhận tính $E_k(\texttt{41}) = \texttt{aa}$, rồi $\texttt{aa} \oplus \texttt{e8} = \texttt{42}$ và $E_k(\texttt{42}) = \texttt{b5}$. Thẻ là hợp lệ (@fig:hmsg-cbc-forgery). Để so sánh, thông điệp trung thực $(\texttt{41}, \texttt{42})$ có thẻ $E_k(\texttt{aa} \oplus \texttt{42}) = E_k(\texttt{e8}) = \texttt{2b}$.
:::

::: figure fig:hmsg-cbc-forgery {fig=c9-hmsg-cbc-forgery width=0.95}
Sự giả mạo của @ex:hmsg-cbc-forgery. Ở trên: hai truy vấn, mỗi truy vấn là một lần gọi hệ mã đồ chơi $E_k$, cho các thẻ $\texttt{aa}$ và $\texttt{b5}$. Ở dưới: thông điệp giả mạo $(\texttt{41}, \texttt{e8})$. Bước đầu tiên của thông điệp này lặp lại truy vấn thứ nhất. Phép xor với $\texttt{e8}$ biến $\texttt{aa}$ thành $\texttt{42}$, nên bước thứ hai lặp lại truy vấn thứ hai và cho thẻ $\texttt{b5}$.
:::

Có hai cách sửa đã được biết. Cách thứ nhất đặt số khối vào khối đầu tiên của thông điệp. Cách thứ hai mã hóa lại thẻ $t_s$ bằng một khóa thứ hai. Cả hai cách đều cho các mã xác thực cho thông điệp có độ dài bất kỳ [@katzlindell2020, Chương 4]. Đặt độ dài vào khối cuối cùng thì không giúp được gì (@exr:hmsg-cbc-fails). Chương này đi theo những con đường khác. Mục 4.2 xây dựng các mã xác thực từ đa thức; các mã xác thực này có chứng minh ngắn và có một cận đúng với mọi kẻ tấn công. Các Mục 4.3 đến 4.5 xây dựng các mã xác thực từ hàm băm.

::: check chk:hmsg-opening
1. Một mã xác thực dùng phép kiểm tra thông thường. Một kẻ tấn công đã hỏi thẻ của $m$ và nhận $t$. Kẻ tấn công có thể thắng trò chơi mạnh bằng $(m, t')$ với một $t' \ne t$ nào đó không?
2. Trong @ex:hmsg-cbc-forgery, kẻ tấn công hỏi các thẻ theo thứ tự ngược lại, trước hết là thẻ của $\texttt{42}$, rồi đến thẻ của $\texttt{41}$. Kẻ tấn công gửi thông điệp giả mạo nào, và với thẻ nào?
3. Vì sao cận @eq:hmsg-prf-mac chứa số hạng $2^{-\ell}$, ngay cả với một hàm thật sự ngẫu nhiên?
:::
