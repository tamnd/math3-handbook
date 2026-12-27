---
title: "Tính ngẫu nhiên đủ tốt"
source: content/C9-cryptography/02-pseudorandomness/01-owfn-opening.md
source_hash: "790a3a6a"
translator: agent
reviewed_by: ""
---

Đệm dùng một lần cần một khóa dài bằng thông điệp. Một khóa ngẫu nhiên ngắn có thay được một khóa dài không? Ý tưởng này đã cũ: đưa khóa ngắn vào một chương trình tạo ra nhiều bit, và dùng các bit đó làm dãy đệm. Câu hỏi là những chương trình nào đủ tốt.

Thanh ghi dịch là chương trình rẻ nhất thuộc loại này. Lấy thanh ghi của $x^4 + x + 1$ trong @def:ffld-lfsr. Các bit đi ra khỏi nó thỏa mãn $z_{k+4} = z_k + z_{k+1}$ modulo 2. Từ trạng thái đầu $0001$, nó cho
$$ 000100110101111\ 000100110101111 \ldots $$
Một chu kỳ có 15 bit. Chu kỳ đó chứa 8 số 1 và 7 số 0, và mỗi xâu khác không gồm 4 bit xuất hiện đúng một lần trong đó. Bộ sinh RANDU (@alg:randu) cũng qua được các phép đếm đơn giản. Từ hạt giống 1, trong 100000 số đầu tiên có 49673 số nhỏ hơn $1/2$, và mỗi khoảng trong mười khoảng bằng nhau nhận từ 9790 đến 10136 số.

Kẻ tấn công không đếm. Nó biết thiết kế của thanh ghi, nhưng không biết các ô trích, tức là các ô đi vào tổng. Nó viết $z_{k+4} = c_0 z_k + c_1 z_{k+1} + c_2 z_{k+2} + c_3 z_{k+3}$ với bốn bit chưa biết $c_i$. Tám bit đầu ra cho bốn phương trình, như @fig:owfn-lfsr cho thấy.

::: figure fig:owfn-lfsr {fig=c9-owfn-lfsr width=1.0}
(a) Một thanh ghi dịch có độ dài 4. Hai ô đầu được cộng modulo 2, và tổng đi vào ở bên phải. (b) Tám bit đầu tiên $00010011$ cho một phương trình ở mỗi hàng. Các ẩn là $c_0, \ldots, c_3$, và bit tô màu là vế phải.
:::

::: example ex:owfn-register (Một thanh ghi có độ dài 4 từ 8 bit)
Các bit $00010011$ cho các phương trình $c_3 = 0$, $c_2 = 0$, $c_1 = 1$ và $c_0 + c_3 = 1$. Vậy $c = (1, 1, 0, 0)$, và kẻ tấn công biết các ô trích. Nó dự đoán $z_8 = z_4 + z_5 = 0$, $z_9 = z_5 + z_6 = 1$, $z_{10} = z_6 + z_7 = 0$, và cứ thế tiếp tục mà không sai lần nào.
:::

::: proposition prop:owfn-linear-fails (Các bộ sinh tuyến tính dự đoán được)
Cho $F$ là một trường, và cho $z_0, z_1, \ldots$ trong $F$ và $c = (c_0, \ldots, c_{n-1}) \in F^n$ thỏa mãn
$$ z_{k+n} = c_0 z_k + c_1 z_{k+1} + \cdots + c_{n-1} z_{k+n-1} \quad \text{với mọi } k \ge 0 . $$ {#eq:owfn-recurrence}

1. Cho $c' \in F^n$ thỏa mãn $n$ phương trình của @eq:owfn-recurrence với $k = 0, \ldots, n - 1$. Khi đó $c'$ thỏa mãn chúng với mọi $k$. Vậy $2n$ số hạng đầu tiên xác định mọi số hạng về sau.
2. Cho $F = \mathbb{F}_2$ và $t \ge 1$. Có một bộ phân biệt đọc $2n + t$ bit và phân biệt mỗi dãy thỏa mãn @eq:owfn-recurrence với các bit phân phối đều, với lợi thế ít nhất là $1 - 2^{-t}$, bất kể $c$ và trạng thái đầu là gì.
3. Có một bộ phân biệt đọc ba trạng thái liên tiếp của RANDU, và phân biệt chúng với ba phần tử độc lập phân phối đều của $\{0, \ldots, 2^{31} - 1\}$ với lợi thế $1 - 2^{-31}$.
:::

::: proof
1. Đặt $v_k = (z_k, \ldots, z_{k+n-1})$. Theo @eq:owfn-recurrence, có một ma trận $M$ với $v_{k+1} = M v_k$ với mọi $k$. Theo định lý Cayley-Hamilton (@thm:minp-cayley-hamilton), $M^n$ là một tổ hợp tuyến tính của $I, M, \ldots, M^{n-1}$. Vậy bằng quy nạp, mỗi $v_k = M^k v_0$ là một tổ hợp tuyến tính của $v_0, \ldots, v_{n-1}$. Đặt $d = c' - c$. Với $k < n$, cả $c$ và $c'$ đều cho giá trị $z_{k+n}$, nên $d \cdot v_k = 0$. Khi đó $d \cdot v_k = 0$ với mọi $k$, và $c'$ dự đoán đúng $z_{k+n}$ với mọi $k$.
2. Bộ phân biệt giải $n$ phương trình cho $2n$ bit đầu tiên bằng phép khử. Nếu hệ không có nghiệm, nó trả về 0. Trong trường hợp ngược lại, nó lấy một nghiệm, dùng nghiệm đó tính $t$ bit tiếp theo, và trả về 1 nếu tất cả các bit này trùng với các bit mà nó đọc. Trên một dãy thỏa mãn @eq:owfn-recurrence, nó luôn trả về 1, theo phần 1. Trên các bit phân phối đều, $t$ bit cuối độc lập với $2n$ bit đầu, và nhiều nhất một xâu gồm $t$ bit qua được phép kiểm tra. Vậy nó trả về 1 với xác suất không quá $2^{-t}$.
3. Hệ số nhân của RANDU là $a = 65539 = 2^{16} + 3$, và $a^2 = 2^{32} + 6 \cdot 2^{16} + 9 \equiv 6a - 9 \pmod{2^{31}}$. Vậy ba trạng thái liên tiếp thỏa mãn $x_{k+2} \equiv 6x_{k+1} - 9x_k \pmod{2^{31}}$. Bộ phân biệt trả về 1 nếu đẳng thức này đúng. Với các số độc lập phân phối đều, nó đúng với xác suất $2^{-31}$.
:::

Thanh ghi của @def:ffld-lfsr với đa thức phản hồi $f = x^n + c_{n-1}x^{n-1} + \cdots + c_0$ thỏa mãn @eq:owfn-recurrence. Trạng thái của nó sau $k$ bước là $x^k s$ modulo $f$, đầu ra là một hàm tuyến tính của trạng thái, và $x^n \equiv c_{n-1}x^{n-1} + \cdots + c_0$. Một chu kỳ dài không giúp gì cho nó. Một thanh ghi có 128 ô có thể có chu kỳ $2^{128} - 1$ (@prop:ffld-lfsr-period), nhưng 256 bit đầu ra của nó làm lộ mọi bit còn lại.

Vậy đòi hỏi một danh sách hữu hạn các phép kiểm tra là đòi hỏi sai. Ta đòi rằng không phép kiểm tra hiệu quả nào thành công.

::: definition def:owfn-prg (Bộ sinh giả ngẫu nhiên an toàn)
Cho $\ell$ là một đa thức với $\ell(\lambda) > \lambda$ với mọi $\lambda \ge 1$. Cho $G$ là một thuật toán tất định chạy trong thời gian đa thức, biến mỗi xâu $s$ gồm $\lambda$ bit, gọi là hạt giống, thành một xâu $G(s)$ gồm $\ell(\lambda)$ bit. Kẻ tấn công là một bộ phân biệt $\mathcal{D}$. Nó biết thuật toán $G$. Nó thấy $1^\lambda$ và một xâu $w$ gồm $\ell(\lambda)$ bit, và nó trả về một bit. Lợi thế của nó đối với $G$ là
$$ \mathrm{Adv}(\mathcal{D}) = \bigl\lvert \Pr[\mathcal{D}(1^\lambda, G(s)) = 1] - \Pr[\mathcal{D}(1^\lambda, u) = 1] \bigr\rvert , $$ {#eq:owfn-prg}
với $s \leftarrow \{0, 1\}^\lambda$ và $u \leftarrow \{0, 1\}^{\ell(\lambda)}$. $G$ là một **bộ sinh giả ngẫu nhiên an toàn** nếu $\mathrm{Adv}(\mathcal{D})$ không đáng kể với mỗi $\mathcal{D}$ hiệu quả. Hàm $\ell$ là độ giãn của nó.
:::

Theo ngôn ngữ của @def:secd-indistinguishable, đầu ra $G(s)$ và một xâu phân phối đều không phân biệt được về mặt tính toán. Bộ sinh số giả ngẫu nhiên của @def:pseudorandom-generator là một khái niệm khác. Nó gồm một bước và một đầu ra trên một tập hữu hạn các trạng thái, chất lượng của nó được đo bằng các phép kiểm tra cố định, và trong định nghĩa của nó không có kẻ tấn công nào. RANDU là một bộ sinh theo nghĩa đó, và nó không phải là một bộ sinh an toàn.

Hai phân phối trong @eq:owfn-prg cách xa nhau. $G$ có nhiều nhất là $2^\lambda$ giá trị trong số $2^{\ell(\lambda)}$ xâu. Với $B$ là tập các giá trị đó, @prop:secd-tv-optimal cho
$$ \Delta(G(s), u) \ge 1 - 2^{\lambda - \ell(\lambda)} \ge \tfrac12 . $$ {#eq:owfn-far}
Vậy một bộ sinh an toàn là một ví dụ cho mệnh đề đảo của quy tắc 3 trong @prop:secd-indist-equivalence: hai họ mà không bộ phân biệt hiệu quả nào tách được, ở khoảng cách ít nhất là $1/2$. Một bộ phân biệt không bị giới hạn thời gian thử mọi hạt giống và thắng.

Bộ sinh an toàn có tồn tại không? Không ai biết. Câu hỏi liệu $w = G(s)$ có một nghiệm $s$ hay không thuộc NP, với hạt giống làm chứng chỉ. Nếu $\mathrm{P} = \mathrm{NP}$, câu hỏi này được trả lời trong thời gian đa thức, và theo @eq:owfn-far, câu trả lời là một bộ phân biệt với lợi thế ít nhất là $1/2$. Vậy một chứng minh rằng một $G$ nào đó an toàn sẽ chứng minh $\mathrm{P} \ne \mathrm{NP}$. Ta cần một giả thiết, và mục tiếp theo đưa ra giả thiết yếu nhất mà vẫn dùng được.

::: check chk:owfn-opening
1. Một thanh ghi có độ dài 3 cho các bit $001011$. Hãy tìm các hệ số của nó và hai bit tiếp theo.
2. $G$ có độ giãn $\ell(\lambda) = \lambda + 10$. Ít nhất thì $G(s)$ cách phân phối đều bao xa?
3. Có người kiểm tra một bộ sinh bằng một trăm phép kiểm tra thống kê, và bộ sinh qua được tất cả. Phần nào của @def:owfn-prg vẫn còn bỏ ngỏ?
:::
