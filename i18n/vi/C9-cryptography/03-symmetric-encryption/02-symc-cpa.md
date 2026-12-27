---
title: "Nhiều thông điệp dưới một khóa"
source: content/C9-cryptography/03-symmetric-encryption/02-symc-cpa.md
source_hash: "e70be68d"
translator: agent
reviewed_by: ""
---

Vào tháng 5 năm 1942, Hải quân Hoa Kỳ đọc được một phần của một bộ mã Nhật Bản. Một địa điểm gọi là AF là mục tiêu tiếp theo, và các nhà phân tích nghĩ rằng đó là Midway. Họ bảo Midway báo cáo bằng văn bản không mã hóa rằng đảo đang thiếu nước. Ít lâu sau, một thông điệp của Nhật nói rằng AF có ít nước [@katzlindell2020, Chương 3]. Các nhà phân tích không phá thêm được phần nào của bộ mã. Họ đã khiến đối phương mã hóa một văn bản do chính họ chọn.

Trò chơi một thông điệp của Chương 1 không có chỗ cho điều này. Kẻ tấn công trong trò chơi đó thấy một bản mã và không gì khác. Bây giờ ta cho kẻ tấn công đặt lấy bản mã, tức là gửi những thông điệp do kẻ tấn công chọn và nhận về bản mã của từng thông điệp.

::: definition def:symc-cpa (Độ an toàn trước tấn công chọn bản rõ)
Cho một hệ mã, với các thông điệp có một hoặc nhiều độ dài. Trò chơi chọn bản rõ diễn ra như sau.

1. Người thách đấu $\mathcal{C}$ chọn $k \leftarrow \mathrm{Gen}(1^\lambda)$ và $b \leftarrow \{0, 1\}$.
2. Kẻ tấn công $\mathcal{A}$ nhận $1^\lambda$. Kẻ tấn công có thể gửi các thông điệp $m$, lần lượt từng cái một, và nhận $\mathrm{Enc}(k, m)$ cho mỗi thông điệp. Thuật toán $\mathrm{Enc}$ thực hiện những lựa chọn ngẫu nhiên mới ở mỗi lần.
3. Vào một thời điểm, $\mathcal{A}$ gửi một cặp thông điệp $m_0, m_1$ có cùng độ dài, và nhận bản mã thách đấu $c = \mathrm{Enc}(k, m_b)$. Trước và sau thời điểm đó, kẻ tấn công có thể tiếp tục với bước 2.
4. Kẻ tấn công $\mathcal{A}$ gửi một bit $b'$, và thắng nếu $b' = b$.

Hệ mã có **độ an toàn trước tấn công chọn bản rõ**, hay độ an toàn CPA, nếu với mọi kẻ tấn công hiệu quả, lợi thế $\lvert \Pr[b' = b] - \frac12 \rvert$ là không đáng kể.
:::

Kẻ tấn công thấy mọi bản mã đã đặt lấy và bản mã thách đấu. Kẻ tấn công không thấy $k$, $b$ hay các lựa chọn ngẫu nhiên của $\mathcal{C}$. Kẻ tấn công có thể tự gửi $m_0$ ở bước 2, và điều này phá cả một lớp hệ mã.

::: proposition prop:symc-deterministic (Một hệ mã không có lựa chọn ngẫu nhiên thì thất bại)
Giả sử $\mathrm{Enc}$ không thực hiện lựa chọn ngẫu nhiên nào, và hệ mã có hai thông điệp khác nhau có cùng độ dài. Khi đó một kẻ tấn công với một truy vấn ở bước 2 có lợi thế $\frac12$ trong trò chơi chọn bản rõ.
:::

Chứng minh là @exr:symc-deterministic. Kẻ tấn công đặt lấy bản mã của $m_0$ và so sánh. Vậy một mã dòng ở dạng của @def:symc-stream-cipher an toàn cho một thông điệp nhưng không có độ an toàn CPA. Ai gửi “có” hoặc “không” mỗi ngày bằng một hệ mã như vậy sẽ để lộ những ngày nào có cùng câu trả lời. Cùng một thông điệp phải có nhiều bản mã, và $\mathrm{Enc}$ phải chọn ngẫu nhiên một bản mã trong số đó, hoặc dùng một số dùng một lần mới ở mỗi lần.

## Nhiều hơn một cặp

Một kẻ tấn công thật không chờ một bản mã thách đấu duy nhất. Mỗi thông điệp mà kẻ tấn công thấy có thể là một trong hai thông điệp mà nó đang nghĩ tới. Trong trò chơi với $q$ cặp, kẻ tấn công gửi tối đa $q$ cặp $(m_0^i, m_1^i)$, mỗi cặp gồm hai thông điệp có cùng độ dài, và nhận $\mathrm{Enc}(k, m_b^i)$ cho mỗi cặp, với cùng một bit $b$. Trò chơi này không có bước 2, vì một cặp gồm hai thông điệp bằng nhau có cùng tác dụng.

::: proposition prop:symc-many (Một cặp là đủ)
Cho $\mathcal{A}$ là một kẻ tấn công trong trò chơi với nhiều nhất là $q \ge 1$ cặp. Khi đó có một kẻ tấn công $\mathcal{B}$ trong trò chơi chọn bản rõ gửi một cặp và nhiều nhất là $q - 1$ thông điệp, chạy $\mathcal{A}$ một lần, và có
$$ \mathrm{Adv}(\mathcal{B}) = \frac{\mathrm{Adv}(\mathcal{A})}{q} . $$ {#eq:symc-many}
Vậy một hệ mã có độ an toàn CPA cũng an toàn trong trò chơi mà số cặp bị chặn bởi một đa thức.
:::

@exr:symc-many yêu cầu chứng minh mệnh đề này. Biến lai $H_i$ trả lời $i$ cặp đầu tiên bằng thông điệp $m_1$ và các cặp còn lại bằng $m_0$, và $\mathcal{B}$ đặt bản mã thách đấu của mình vào một vị trí ngẫu nhiên. Trong trò chơi một thông điệp, một chứng minh như vậy thất bại. Ở đó $\mathcal{B}$ không tính được $q - 1$ bản mã kia, vì $\mathcal{B}$ không biết khóa. Ở đây $\mathcal{B}$ có thể đặt lấy các bản mã đó.

Một thông điệp dài cũng được bao hàm. Hãy cắt thông điệp thành $q$ phần và mã hóa từng phần. Hai thông điệp dài trở thành $q$ cặp.

## Mã hóa bằng một hàm giả ngẫu nhiên

Bây giờ ta dựng một hệ mã vượt qua được trò chơi này. Một hàm có khóa $F_k \colon \{0, 1\}^n \to \{0, 1\}^{\ell}$ là một hàm giả ngẫu nhiên nếu mọi bộ phân biệt hiệu quả $\mathcal{D}$ chỉ có lợi thế không đáng kể khi phân biệt hàm này với một hàm ngẫu nhiên phân phối đều $R$. Ở đây $\mathcal{D}$ có thể hỏi giá trị tại những điểm do nó chọn, và lợi thế của $\mathcal{D}$ là $\lvert \Pr[\mathcal{D}^{F_k} = 1] - \Pr[\mathcal{D}^{R} = 1] \rvert$. Hàm này cho một dãy đệm với mỗi đầu vào. Vậy hãy chọn đầu vào một cách ngẫu nhiên và gửi đầu vào đi kèm:
$$ \mathrm{Enc}(k, m) = \bigl(r,\; F_k(r) \oplus m\bigr) \ \text{ với } r \leftarrow \{0, 1\}^n, \qquad \mathrm{Dec}(k, (r, y)) = F_k(r) \oplus y . $$ {#eq:symc-prf-encryption}

::: theorem thm:symc-prf-encryption (Mã hóa bằng một hàm giả ngẫu nhiên)
Cho $F$ là một hàm giả ngẫu nhiên có độ dài đầu vào $n(\lambda)$ thỏa mãn $n(\lambda) \ge \lambda$. Khi đó hệ mã @eq:symc-prf-encryption có độ an toàn CPA.

Ở dạng chính xác: với mỗi kẻ tấn công $\mathcal{A}$ trong trò chơi với nhiều nhất là $q$ cặp, có một bộ phân biệt $\mathcal{D}$ đối với $F$ thỏa mãn
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}(\mathcal{D}) + \frac{q(q-1)}{2^{n+1}} . $$ {#eq:symc-prf-bound}
Bộ phân biệt $\mathcal{D}$ chạy $\mathcal{A}$ một lần, hỏi nhiều nhất là $q$ truy vấn, và chọn một bit và $q$ xâu $n$ bit.
:::

::: proof
Ta dùng ba trò chơi. Trong mỗi trò chơi, $W$ là biến cố $\mathcal{A}$ thắng.

Trò chơi 0 là trò chơi với $q$ cặp. Câu trả lời thứ $i$ là $(r_i, F_k(r_i) \oplus m_b^i)$.

Trò chơi 1 giống như vậy, nhưng một hàm phân phối đều $R$ thế chỗ của $F_k$. Bộ phân biệt $\mathcal{D}$ được truy cập một hàm, và hàm này là $F_k$ hoặc $R$. Bộ phân biệt tự chọn $b$ và các xâu $r_i$, lấy các dãy đệm từ hàm của mình và đóng vai người thách đấu với $\mathcal{A}$. Bộ phân biệt trả về 1 nếu $\mathcal{A}$ thắng. Với $F_k$, kẻ tấn công ở trong trò chơi 0, và với $R$, kẻ tấn công ở trong trò chơi 1. Vậy $\lvert \Pr_0[W] - \Pr_1[W] \rvert = \mathrm{Adv}(\mathcal{D})$.

Trò chơi 2 dùng một xâu phân phối đều mới $u_i$ làm dãy đệm cho mỗi $i$, kể cả khi $r_i$ đã xuất hiện trước đó. Cho $E$ là biến cố $r_i = r_j$ với một cặp $i \ne j$ nào đó. Ngoài $E$, các giá trị $R(r_i)$ là những xâu phân phối đều và độc lập, vì $R$ được hỏi tại những điểm khác nhau. Vậy trò chơi 1 và trò chơi 2, khi chạy trên cùng các lựa chọn ngẫu nhiên, trùng nhau ở ngoài $E$. Theo @lem:secd-difference và phép đếm của @eq:secd-repeats,
$$ \lvert \Pr\nolimits_1[W] - \Pr\nolimits_2[W] \rvert \le \Pr[E] \le \frac{q(q-1)}{2^{n+1}} . $$
Trong trò chơi 2, mỗi xâu $u_i \oplus m_b^i$ phân phối đều và độc lập với $b$ và với mọi thứ mà $\mathcal{A}$ đã thấy trước đó. Vậy $b'$ độc lập với $b$, và $\Pr_2[W] = \frac12$. Bất đẳng thức tam giác cho @eq:symc-prf-bound.

Với một kẻ tấn công hiệu quả $\mathcal{A}$, số $q$ không vượt quá một đa thức theo $\lambda$, và $n \ge \lambda$. Vậy cả hai số hạng đều không đáng kể. Một trò chơi chọn bản rõ với $q - 1$ thông điệp là một trò chơi với $q$ cặp, trong đó $q - 1$ cặp có hai thành phần bằng nhau, nên cận này cũng bao hàm trò chơi đó.
:::

Chứng minh này có dạng của phần lớn các chứng minh trong chương. Trước hết, hãy thay hàm có khóa bằng một hàm ngẫu nhiên. Sau đó, hãy chặn xác suất của biến cố xấu, tức là biến cố một đầu vào lặp lại. Ngoài biến cố này, chỉ còn lại các dãy đệm dùng một lần.

Số hạng thứ hai không phải là một điểm yếu của chứng minh. Khi $r_i = r_j$, kẻ tấn công có hai văn bản dưới cùng một dãy đệm, và @eq:symc-two-time áp dụng được.

::: example ex:symc-collision (Một tấn công tại cận ngày sinh)
Lấy $n = 16$ và một hàm phân phối đều $R$, để số hạng $\mathrm{Adv}(\mathcal{D})$ bằng 0. Kẻ tấn công gửi các cặp $(0, i)$ với $i = 1, \ldots, 300$, trong đó $i$ được viết thành một xâu $\ell \ge 9$ bit. Nếu hai câu trả lời có $r_i = r_j$, kẻ tấn công cộng phần thứ hai của chúng. Tổng bằng $0$ trong thế giới $b = 0$ và bằng $i \oplus j \ne 0$ trong thế giới $b = 1$, nên kẻ tấn công biết $b$. Nếu không có $r$ nào lặp lại, kẻ tấn công trả lời bằng một lần tung đồng xu.

Theo @prop:birthday, một lần lặp lại có xác suất $1 - \prod_{i=0}^{299} (1 - i/2^{16}) = 0.496$. Vậy lợi thế là $0.248$. Cận của định lý là $300 \cdot 299 / 2^{17} = 0.684$.
:::

Với $n = 128$, cùng số hạng đó khoảng $2^{-65}$ với $q = 2^{32}$ thông điệp và khoảng $2^{-33}$ với $q = 2^{48}$. Đó là lý do độ dài khối 128 bit là chuẩn ngày nay.

Cận này cũng cho thấy một bộ đếm có ích ở chỗ nào. Nếu các đầu vào $r_i$ là $1, 2, 3, \ldots$ thì không có đầu vào nào lặp lại, và số hạng thứ hai bằng 0. Với hệ mã này, một số dùng một lần là đủ, và số này không cần ngẫu nhiên. Với những hệ mã khác, số này phải ngẫu nhiên, như ta sẽ thấy ở @sec:symc-modes.

::: pitfall pit:symc-cpa-scope (Điều mà định nghĩa không nói)
Độ an toàn CPA nói về việc đọc. Định nghĩa không nói rằng kẻ tấn công không thể sửa một bản mã, và @eq:symc-prf-encryption cho phép sửa bất kỳ bit nào. Định nghĩa cũng không che giấu độ dài của một thông điệp, hay việc một thông điệp đã được gửi.
:::

::: check chk:symc-cpa
1. Trong hệ mã @eq:symc-prf-encryption, bên gửi chọn $r$ một lần, vào ngày đầu tiên, và dùng $r$ cho mọi thông điệp. @prop:symc-deterministic nói gì?
2. Vì sao định nghĩa đòi hỏi $m_0$ và $m_1$ có cùng độ dài?
3. Một khóa mã hóa $2^{40}$ thông điệp với $n = 128$. Hãy chặn số hạng thứ hai của @eq:symc-prf-bound bởi một lũy thừa của 2.
:::
