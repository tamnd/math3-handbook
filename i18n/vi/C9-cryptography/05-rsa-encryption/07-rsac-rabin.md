---
title: "Bình phương thay cho lập phương"
source: content/C9-cryptography/05-rsa-encryption/07-rsac-rabin.md
source_hash: "6457fae5"
translator: agent
reviewed_by: ""
---

Không ai biết bài toán RSA có khó ít nhất bằng bài toán phân tích ra thừa số hay không. Năm 1979, Rabin chỉ ra rằng với số mũ $e = 2$, câu trả lời đã được biết: việc đảo ngược $x \mapsto x^2 \bmod N$ khó ít nhất bằng việc phân tích $N$ [@rabin1979]. Phép bình phương không phải là một hoán vị của tập các phần tử khả nghịch, nhưng mục này chỉ ra rằng chính bốn căn bậc hai làm cho chứng minh hoạt động. Sau đó mục này biến các bình phương thành hệ mã hóa đầu tiên có chứng minh về độ an toàn ngữ nghĩa [@goldwassermicali1984].

## Căn bậc hai và nhân tử

Cho $N = pq$ với các số nguyên tố lẻ phân biệt $p$ và $q$. Theo @prop:qres-mod-n-count, mỗi phần tử khả nghịch là bình phương theo môđun $N$ có đúng bốn căn bậc hai. Trong tọa độ của định lý phần dư Trung Hoa, bốn căn này là $(\pm r_p, \pm r_q)$, trong đó $r_p$ và $r_q$ là các căn theo môđun $p$ và theo môđun $q$. Vậy phép bình phương ánh xạ các phần tử khả nghịch theo kiểu bốn đối một, và một phần tư số phần tử khả nghịch là bình phương. @fig:rsac-rabin cho thấy điều này với $N = 21$.

::: figure fig:rsac-rabin {fig=c9-rsac-rabin width=0.8}
Ánh xạ $x \mapsto x^2$ trên 12 phần tử khả nghịch theo môđun $21 = 3 \cdot 7$. Mỗi bình phương trong ba bình phương $1$, $4$ và $16$ có bốn căn: số $1$ có các căn $1, 8, 13, 20$, rồi số $4$ có các căn $2, 5, 16, 19$, và số $16$ có các căn $4, 10, 11, 17$. Các căn của một bình phương đi thành từng cặp $\pm x$, và hai căn của cùng một bình phương không thuộc cùng một cặp cho các nhân tử của 21.
:::

Người giữ $p$ và $q$ tìm căn bậc hai nhanh khi $p \equiv q \equiv 3 \pmod 4$. Với một bình phương $y$, @prop:qres-root-3-mod-4 cho các căn $\pm y^{(p+1)/4}$ theo môđun $p$ và $\pm y^{(q+1)/4}$ theo môđun $q$, và @alg:zn-crt ghép các căn này lại. Khi không có các nhân tử, một căn thứ ba làm lộ các nhân tử, như trong @sec:rsac-assumption: nếu $z^2 \equiv x^2 \pmod N$ và $z \not\equiv \pm x$, thì $N$ chia hết $(z - x)(z + x)$ nhưng không chia hết thừa số nào trong hai thừa số, nên $\gcd(z - x, N)$ bằng $p$ hoặc $q$.

::: theorem thm:rsac-rabin (Tìm căn bậc hai khó ít nhất bằng phân tích ra thừa số)
Cho $N = pq$ với các số nguyên tố lẻ phân biệt. Cho $\mathcal{A}$ là một thuật toán, khi nhận $N$ và $y = x^2 \bmod N$ với $x$ là một phần tử khả nghịch phân phối đều, trả về một căn bậc hai của $y$ theo môđun $N$ với xác suất $\varepsilon$. Khi đó thuật toán $\mathcal{B}$ dưới đây trả về $p$ hoặc $q$ với xác suất ít nhất là $\varepsilon/2$, với một lần gọi $\mathcal{A}$ và ngoài ra một khối lượng công việc đa thức theo $\log N$.

1. Chọn $x \leftarrow \{1, \ldots, N - 1\}$. Nếu $g = \gcd(x, N) > 1$, trả về $g$.
2. Chạy $\mathcal{A}(N, x^2 \bmod N)$ và nhận $z$.
3. Nếu $z^2 \equiv x^2$ và $z \not\equiv \pm x \pmod N$, trả về $\gcd(z - x, N)$.
:::

::: proof
Gọi $u$ là xác suất để $x$ khả nghịch. Nếu $x$ không khả nghịch thì bước 1 trả về $p$ hoặc $q$. Nếu $x$ khả nghịch thì $x$ là một phần tử khả nghịch phân phối đều, và $y = x^2$ có phân phối như trong định lý, nên $\mathcal{A}$ trả về một căn $z$ của $y$ với xác suất $\varepsilon$. Cố định $y$. Bốn căn của $y$ có cùng khả năng là $x$, vì mọi phần tử khả nghịch có cùng xác suất và mỗi căn đều có bình phương là $y$. Đầu vào của $\mathcal{A}$ là $(N, y)$, nên $z$ độc lập với việc $x$ là căn nào. Nếu $z$ là một căn thì $x \equiv \pm z$ với hai trong bốn giá trị đồng khả năng của $x$. Vậy khi biết $y$ và biết $z$ là một căn, ta có $z \not\equiv \pm x$ với xác suất $1/2$, và theo lập luận trước định lý, bước 3 trả về một nhân tử. Tóm lại, $\mathcal{B}$ thành công với xác suất ít nhất là $(1 - u) + u\varepsilon/2 \ge \varepsilon/2$.
:::

Vậy nếu việc phân tích các số $N$ do một bộ sinh khóa tạo ra là khó, thì không có thuật toán hiệu quả nào tìm được căn bậc hai theo môđun $N$ với xác suất lớn hơn một đại lượng không đáng kể. Đây là một chứng minh thuộc loại mà RSA không có. **Hệ mật Rabin** dùng chứng minh này. Đó là hệ mã hóa với $pk = N$, $sk = (p, q)$ và $p \equiv q \equiv 3 \pmod 4$, mã hóa $m$ thành $c = m^2 \bmod N$. Hệ mật giải mã bằng bốn căn và một quy tắc chọn ra một căn, chẳng hạn một mẫu bit cố định trong mỗi thông điệp.

::: example ex:rsac-rabin (Bốn căn của 944809)
Lấy $N = 1050589 = 1019 \cdot 1031$, với cả hai số nguyên tố đều $\equiv 3 \pmod 4$. Thông điệp $2024$ cho $c = 2024^2 \bmod N = 944809$. Người giữ khóa tính $c \bmod 1019 = 196$ và $196^{255} \bmod 1019 = 14$, rồi tính $c \bmod 1031 = 413$ và $413^{258} \bmod 1031 = 993$. Bốn cặp $(\pm 14, \pm 993)$ cho các căn
$$ 2024, \quad 354626, \quad 695963, \quad 1048565 . $$ {#eq:rsac-rabin-roots}
Ở đây $2024 = (1005, 993)$ và $354626 = (14, 993)$, và $\gcd(2024 - 354626, N) = 1031$. Ngoài ra, $\gcd(2024 - 695963, N) = 1019$. Hai căn $2024$ và $1048565 = -2024$ chỉ cho các ước tầm thường.
:::

Chứng minh của @thm:rsac-rabin cũng là một cuộc tấn công. Một máy tiên tri giải mã trả về một căn của mọi $c$ chính là thuật toán $\mathcal{A}$ với $\varepsilon = 1$. Trong trò chơi chọn bản mã, một kẻ tấn công bình phương số $x$ của chính mình, yêu cầu một căn, và nhận được một nhân tử với xác suất $1/2$ ở mỗi truy vấn. Vậy phép mã hóa Rabin thuần túy không an toàn trước tấn công chọn bản mã, và giống như RSA sách giáo khoa, phép mã hóa này là tất định. Chứng minh an toàn và cuộc tấn công là cùng một phép quy dẫn, đọc theo hai chiều.

## Hệ mật Goldwasser-Micali

Goldwasser và Micali dựng hệ mã hóa đầu tiên có chứng minh về độ an toàn ngữ nghĩa. Hệ mã hóa này mã hóa từng bit một. Gọi $J_N$ là tập các phần tử khả nghịch $y$ có ký hiệu Jacobi $(y/N) = 1$ (@def:rcp-jacobi), và gọi $QR_N$ là tập các phần tử khả nghịch là bình phương. Một bình phương có ký hiệu bằng 1, nên $QR_N \subseteq J_N$. Trong tọa độ $(y \bmod p, y \bmod q)$, tập $J_N$ chứa các phần tử khả nghịch có cặp ký hiệu Legendre là $(1, 1)$ hoặc $(-1, -1)$, và $QR_N$ gồm các phần tử thuộc loại thứ nhất. Vậy đúng một nửa của $J_N$ nằm trong $QR_N$.

::: definition def:rsac-goldwasser-micali (Hệ mật Goldwasser-Micali)
**Hệ mật Goldwasser-Micali** mã hóa các bit.

- Gen: lấy $N = pq$ từ một bộ sinh khóa cho các môđun RSA, và chọn $z$ phân phối đều trong $J_N \setminus QR_N$, bằng cách chọn các phần tử khả nghịch cho đến khi cả hai ký hiệu Legendre đều bằng $-1$. Trả về $pk = (N, z)$ và $sk = (p, q)$.
- Enc: với một bit $b$, chọn một phần tử khả nghịch phân phối đều $x$ và trả về $c = z^b x^2 \bmod N$.
- Dec: trả về $0$ nếu $c^{(p-1)/2} \equiv 1 \pmod p$, và trả về $1$ trong trường hợp ngược lại.
:::

Phép giải mã đúng theo tiêu chuẩn Euler (@thm:qres-euler-criterion): $x^2$ là một bình phương theo môđun $p$ còn $z$ thì không, nên $c$ là một bình phương theo môđun $p$ khi và chỉ khi $b = 0$.

Ký hiệu Jacobi không giúp được kẻ tấn công, vì mọi bản mã đều nằm trong $J_N$, và ký hiệu này dễ tính (@alg:rcp-jacobi). Câu hỏi là một phần tử của $J_N$ có phải là bình phương không. Trong **giả thiết thặng dư bậc hai**, người thách đấu lấy $N$ từ bộ sinh khóa và chọn một bit $\beta$. Người thách đấu đưa cho bộ phân biệt $\mathcal{D}$ cặp $(N, y)$, với $y$ phân phối đều trong $QR_N$ nếu $\beta = 0$ và phân phối đều trong $J_N \setminus QR_N$ nếu $\beta = 1$. Sau đó $\mathcal{D}$ trả về một bit $\beta'$, và $\mathrm{Adv}_{QR}(\mathcal{D}) = |\Pr[\beta' = \beta] - 1/2|$ như trong @def:secd-advantage. Giả thiết nói rằng lợi thế này là không đáng kể với mọi bộ phân biệt hiệu quả $\mathcal{D}$. Việc phân tích $N$ phá giả thiết này, nhờ tiêu chuẩn Euler theo môđun $p$.

::: theorem thm:rsac-goldwasser-micali (Hệ mật Goldwasser-Micali có độ an toàn CPA)
Với mọi kẻ tấn công $\mathcal{A}$ chống lại hệ mật Goldwasser-Micali trong trò chơi chọn bản rõ với một bản mã thách đấu, có một bộ phân biệt $\mathcal{D}$ với thời gian chạy xấp xỉ thời gian chạy của $\mathcal{A}$ và
$$ \mathrm{Adv}_{QR}(\mathcal{D}) = \tfrac12 \mathrm{Adv}(\mathcal{A}) . $$ {#eq:rsac-gm-bound}
Vậy dưới giả thiết thặng dư bậc hai, hệ mật có độ an toàn CPA, và theo @prop:rsac-one-message, hệ mật vẫn có độ an toàn này với nhiều bản mã thách đấu.
:::

::: proof
Các thông điệp là các bit. Nếu $\mathcal{A}$ chọn $m_0 = m_1$ thì những gì $\mathcal{A}$ thấy không phụ thuộc vào bit $b$, và $\mathcal{A}$ thắng với xác suất đúng bằng $1/2$. Bộ phân biệt $\mathcal{D}$ nhận $(N, y)$. Bộ phân biệt đưa cho $\mathcal{A}$ khóa công khai $(N, y)$, nhận $m_0$ và $m_1$, chọn một bit $b$ và một phần tử khả nghịch $x$, rồi gửi $c = y^{m_b} x^2 \bmod N$. Khi $\mathcal{A}$ trả về $b'$, bộ phân biệt $\mathcal{D}$ trả về $\beta' = 1$ nếu $b' = b$ và $\beta' = 0$ trong trường hợp ngược lại.

Nếu $\beta = 1$ thì $y$ phân phối đều trong $J_N \setminus QR_N$, nên khóa và bản mã có các phân phối như trong trò chơi thật, và $\Pr[\beta' = 1 \mid \beta = 1] = \Pr[\mathcal{A} \text{ thắng}] = \tfrac12 \pm \mathrm{Adv}(\mathcal{A})$. Nếu $\beta = 0$ thì $y$ là một bình phương. Vì $x^2$ phân phối đều trong $QR_N$ và $QR_N$ là một nhóm, $c = y^{m_b} x^2$ phân phối đều trong $QR_N$ với mỗi giá trị của $b$. Vậy $c$ và khóa không cho biết điều gì về $b$, và $\Pr[\beta' = 1 \mid \beta = 0] = 1/2$. Theo @prop:secd-two-forms, ta có $\mathrm{Adv}_{QR}(\mathcal{D}) = \tfrac12 |\Pr[\beta' = 1 \mid \beta = 1] - \Pr[\beta' = 1 \mid \beta = 0]| = \tfrac12 \mathrm{Adv}(\mathcal{A})$.
:::

::: example ex:rsac-gm (Một bit dưới môđun mẫu)
Lấy $N = 1032247 = 1019 \cdot 1013$. Vì $1019 \equiv 3$ và $1013 \equiv 5 \pmod 8$, số 2 không phải là bình phương theo môđun cả hai số nguyên tố, nên $z = 2$ nằm trong $J_N \setminus QR_N$. Với $x = 1000$, bit $0$ trở thành $c = 1000000$ và bit $1$ trở thành $c = 2 \cdot 10^6 \bmod N = 967753$. Người giữ khóa tính $967753^{509} \bmod 1019 = 1018 = -1$ và giải mã bản mã này thành $1$.
:::

Cái giá của chứng minh là kích thước: mỗi bit tốn cả một phần tử theo môđun $N$, tức là hàng nghìn bit cho một bit. Hệ mật cũng có một cấu trúc đại số có ích: tích của hai bản mã là bản mã của tổng hai bit theo môđun 2 (@exr:rsac-gm-xor). Cùng một khuôn mẫu, một hệ mã hóa có độ an toàn dựa trên một bài toán quyết định, sẽ trở lại trong Chương 6 với một hệ mã hóa có kích thước dùng được trong thực tế.

::: pitfall pit:rsac-rabin-cca (Một chứng minh trước một kiểu tấn công không phải là chứng minh trước mọi kiểu tấn công)
@thm:rsac-rabin chỉ ra rằng việc khôi phục $m$ từ $c = m^2$ khó ít nhất bằng việc phân tích ra thừa số. Định lý không nói gì về một kẻ tấn công có máy tiên tri giải mã, và trong trò chơi đó, chính phép quy dẫn là cuộc tấn công. Một hệ mã hóa dựa trên bình phương cần một phần đệm có chứng minh cả trước tấn công chọn bản mã.
:::

::: check chk:rsac-rabin
1. Theo môđun $21$, những phần tử khả nghịch nào có bình phương bằng $4$, và cặp nào trong số đó cho nhân tử 3 qua một phép tính ước chung lớn nhất?
2. Trong @ex:rsac-rabin, vì sao $1048565$ là một căn của $944809$ mà không cần tính toán nào theo môđun $p$ và $q$?
3. Trong hệ mật Goldwasser-Micali với $N = 1032247$ và $z = 2$, bản mã $c = 1000000 \cdot 967753 \bmod N$ là bản mã của 0 hay của 1?
:::
