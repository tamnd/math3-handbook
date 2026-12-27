---
title: "Cam kết"
source: content/C9-cryptography/09-zero-knowledge/03-zkpf-commitments.md
source_hash: "cb85ec66"
translator: agent
reviewed_by: ""
---

Chứng minh cho đẳng cấu đồ thị hoạt động được vì một bản sao $H$ của $G_0$, khi xét riêng, không cho thấy điều gì. Phần lớn các mệnh đề không có một bản sao như vậy. Với các mệnh đề này, bên chứng minh cần một cách để cố định một câu trả lời ngay bây giờ và đưa ra câu trả lời đó sau, sao cho bên kiểm chứng không đọc được nó trước lúc đó, và bên chứng minh không đổi được nó sau đó. Trên giấy, đây là một chiếc hộp có khóa: Peggy đưa Victor chiếc hộp, và sau đó đưa chìa khóa. Chiếc hộp che giấu thông điệp cho đến lúc đó, và nó ràng buộc Peggy với thông điệp.

## Tính che giấu và tính ràng buộc

::: definition def:zkpf-commitment (Lược đồ cam kết)
Một **lược đồ cam kết** là một bộ ba thuật toán hiệu quả. Thuật toán $\mathrm{Setup}(1^\lambda)$ trả về một khóa công khai $pk$, và nó được chạy một cách trung thực một lần. Hàm $\mathrm{Com}_{pk}(m; r)$ là một hàm tất định của một thông điệp $m$ thuộc một tập hữu hạn $M_{pk}$ và một xâu ngẫu nhiên $r$ thuộc một tập hữu hạn $R_{pk}$. Để cam kết $m$, bên cam kết rút một $r \in R_{pk}$ có phân phối đều và gửi $c = \mathrm{Com}_{pk}(m; r)$. Để mở $c$, bên cam kết gửi $(m, r)$, và bên nhận chấp nhận nếu $c = \mathrm{Com}_{pk}(m; r)$. Hai trò chơi an toàn (@def:secd-game) nói lược đồ phải làm được gì.

1. Tính che giấu. Người thách đấu chạy $\mathrm{Setup}$ và đưa $pk$ cho $\mathcal{A}$. Kẻ tấn công nêu ra $m_0, m_1 \in M_{pk}$. Người thách đấu rút $b$ và một $r$ có phân phối đều, và gửi $\mathrm{Com}_{pk}(m_b; r)$. Kẻ tấn công trả về một bit $b'$, và lợi thế của nó là $\lvert \Pr[b' = b] - \frac12 \rvert$.
2. Tính ràng buộc. Người thách đấu chạy $\mathrm{Setup}$ và đưa $pk$ cho $\mathcal{A}$. Kẻ tấn công thắng nếu nó trả về $(m, r, m', r')$ với $m \ne m'$ và $\mathrm{Com}_{pk}(m; r) = \mathrm{Com}_{pk}(m'; r')$. Lợi thế của nó là xác suất để nó thắng.

Lược đồ có tính che giấu tính toán, hay tính ràng buộc tính toán, nếu mọi kẻ tấn công hiệu quả có lợi thế không đáng kể trong trò chơi tương ứng. Lược đồ có tính che giấu hoàn hảo nếu với mọi $pk$ mà $\mathrm{Setup}$ có thể trả về và mọi $m_0, m_1$, các cam kết $\mathrm{Com}_{pk}(m_0; r)$ và $\mathrm{Com}_{pk}(m_1; r)$ có cùng phân phối. Lược đồ có tính ràng buộc hoàn hảo nếu với mọi $pk$ mà $\mathrm{Setup}$ có thể trả về, không có hai giá trị mở $(m, r)$, $(m', r')$ nào của cùng một cam kết mà $m \ne m'$, và có tính ràng buộc thống kê nếu xác suất theo $pk$ để có các giá trị mở như vậy là không đáng kể.
:::

Bên nhận thấy $pk$, nên một kẻ tấn công trong trò chơi ràng buộc biết mọi thứ mà bên nhận biết. Khóa phải đến từ một bước thiết lập trung thực: ta sẽ thấy rằng người làm ra $pk$ có thể giữ một bí mật phá vỡ tính ràng buộc. @fig:zkpf-box cho thấy hai giai đoạn, và cho thấy, với một nhóm nhỏ, vì sao một lược đồ có cả hai tính chất.

::: figure fig:zkpf-box {fig=c9-zkpf-box width=0.95}
(a) Hai giai đoạn của một cam kết. (b) Cam kết Pedersen trong nhóm con cấp $q = 11$ của nhóm các phần tử khả nghịch modulo 23, với $g = 4$ và $h = g^3 = 18$. Trong 121 cặp $(m, r)$, 11 cặp được đánh dấu mở $c = g^5 h^7$. Mỗi cột chứa đúng một cặp trong số này, nên $c$ hợp với mọi thông điệp như nhau. Các cặp được đánh dấu là nghiệm của $m + 3r \equiv 4 \pmod{11}$, và hai cặp có nhãn cho lại $\log_g h = (5 - 6)/(3 - 7) = 3$ modulo 11.
:::

## Cam kết Pedersen

Cho $\mathrm{Gen}$ là một thuật toán sinh nhóm như ở @sec:dlgc-assumptions: trên đầu vào $1^\lambda$, thuật toán này trả về một nhóm cyclic $\mathbb{G}$ có cấp nguyên tố $q$ và một phần tử sinh $g$. Trong **cam kết Pedersen** [@pedersen1992], $\mathrm{Setup}$ chạy $\mathrm{Gen}$ và rút $h$ theo phân phối đều từ $\mathbb{G} \setminus \{1\}$, và
$$ \mathrm{Com}_{pk}(m; r) = g^m h^r , \qquad m, r \in \mathbb{Z}/q\mathbb{Z} . $$ {#eq:zkpf-pedersen}

::: theorem thm:zkpf-pedersen (Cam kết Pedersen che giấu hoàn hảo và ràng buộc dưới giả thiết lôgarit rời rạc)
Cam kết Pedersen có tính che giấu hoàn hảo. Giả sử một kẻ tấn công $\mathcal{A}$ thắng trò chơi ràng buộc với xác suất $\varepsilon$ trong thời gian $t$. Khi đó có một thuật toán cho bài toán lôgarit rời rạc trong các nhóm của $\mathrm{Gen}$ thành công với xác suất ít nhất là $\varepsilon$, trong thời gian $t$ cộng $O(1)$ phép toán trong $\mathbb{G}$ và trong $\mathbb{Z}/q\mathbb{Z}$. Vậy lược đồ có tính ràng buộc tính toán nếu bài toán lôgarit rời rạc khó đối với $\mathrm{Gen}$.
:::

::: proof
Tính che giấu. Cố định $pk = (\mathbb{G}, q, g, h)$ với $h \ne 1$. Vì $q$ nguyên tố nên $h$ sinh ra $\mathbb{G}$, do đó $r \mapsto h^r$ là một song ánh từ $\mathbb{Z}/q\mathbb{Z}$ lên $\mathbb{G}$, và với mỗi $m$ cố định, $r \mapsto g^m h^r$ cũng vậy. Vì thế với $r$ có phân phối đều, cam kết $g^m h^r$ có phân phối đều trên $\mathbb{G}$, dù $m$ là gì. Hai phân phối trong trò chơi che giấu bằng nhau.

Tính ràng buộc. Thuật toán $\mathcal{B}$ nhận $(\mathbb{G}, q, g, y)$ với $y = g^a$, trong đó $a$ có phân phối đều. Nếu $y = 1$, thuật toán trả về $0$, và đây là đáp số đúng. Trái lại, thuật toán đưa $pk = (\mathbb{G}, q, g, y)$ cho $\mathcal{A}$. Với điều kiện $y \ne 1$, phần tử $y$ có phân phối đều trên $\mathbb{G} \setminus \{1\}$, nên $\mathcal{A}$ thấy một khóa có phân phối của $\mathrm{Setup}$ và thắng với xác suất $\varepsilon$. Khi thắng, kẻ tấn công trả về $m \ne m'$ và $r, r'$ với $g^m y^r = g^{m'} y^{r'}$, tức là $g^{m - m'} = g^{a(r' - r)}$, nên
$$ m - m' \equiv a (r' - r) \pmod q . $$
Nếu $r = r'$ thì $m \equiv m'$, điều này sai. Vậy $r' - r$ khả nghịch modulo số nguyên tố $q$, và $\mathcal{B}$ trả về $a = (m - m')(r' - r)^{-1} \bmod q$. Thuật toán này thành công với xác suất $1/q + (1 - 1/q)\varepsilon \ge \varepsilon$.
:::

Chứng minh cho thấy nhiều hơn những gì định lý nói. Ai biết $a = \log_g h$ thì mở được mọi cam kết thành mọi thông điệp: từ một giá trị mở $(m, r)$ và một thông điệp mới $m'$, xâu $r' = r + (m - m') a^{-1}$ mở cùng chiếc hộp đó. Đây là lý do $\mathrm{Setup}$ phải trung thực. Các cam kết cũng nhân với nhau rất tiện: $\mathrm{Com}(m; r) \cdot \mathrm{Com}(m'; r') = \mathrm{Com}(m + m'; r + r')$. Mục 9.6 và Mục 9.7 dùng các tích kiểu này.

::: example ex:zkpf-pedersen (Một cam kết Pedersen modulo 2039)
Lấy nhóm mẫu: nhóm các bình phương modulo $P = 2039$, có cấp nguyên tố $q = 1019$, với $g = 4$. Đặt $h = 9$. Một phép tìm qua mọi số mũ cho $\log_4 9 = 515$, nhưng giả sử rằng bước thiết lập đã quên số này. Để cam kết $m = 5$ với $r = 77$, Peggy gửi
$$ c = 4^5 \cdot 9^{77} \equiv 1024 \cdot 1780 \equiv 1893 \pmod{2039} . $$
Sau đó Peggy gửi $(5, 77)$, và Victor tính cùng tích đó. Theo song ánh của chứng minh, với mỗi thông điệp khác có đúng một $r'$ mở 1893. Với bí mật 515, công thức trên tìm ra giá trị này: $r' = 540$ mở chiếc hộp thành $m' = 6$, và $r' = 1003$ mở nó thành $m' = 7$. Cả hai giá trị mở đều qua phép kiểm tra, và một chương trình xác nhận điều này.
:::

## Một cam kết từ một bộ sinh

Một cam kết cũng có thể dựa trên một giả thiết yếu hơn. Một [[pseudorandom-generator|bộ sinh giả ngẫu nhiên]] từ $n$ bit lên $3n$ bit là một ánh xạ tất định hiệu quả $G : \{0, 1\}^n \to \{0, 1\}^{3n}$. Bộ sinh này an toàn nếu mọi bộ phân biệt hiệu quả (@def:secd-distinguisher) có lợi thế không đáng kể khi phân biệt $G(s)$, trong đó hạt giống $s$ có phân phối đều, với một xâu $3n$ bit có phân phối đều (@def:owfn-prg). Lược đồ của Naor [@naor1991] cam kết một bit. Bước $\mathrm{Setup}$ của lược đồ này rút một $\rho \in \{0, 1\}^{3n}$ có phân phối đều, và
$$ \mathrm{Com}_\rho(0; s) = G(s) , \qquad \mathrm{Com}_\rho(1; s) = G(s) \oplus \rho , \qquad s \in \{0, 1\}^n . $$

::: proposition prop:zkpf-naor (Cam kết của Naor)
Cam kết của Naor có tính ràng buộc thống kê: xác suất theo $\rho$ để tồn tại một cam kết mở được thành cả hai bit không vượt quá $2^{-n}$. Nếu $G$ là một bộ sinh giả ngẫu nhiên an toàn, cam kết này có tính che giấu tính toán.
:::

Một cam kết mở được thành cả hai bit nghĩa là $G(s) = G(s') \oplus \rho$, tức là $\rho = G(s) \oplus G(s')$. Có nhiều nhất là $2^{2n}$ xâu như vậy trong $2^{3n}$ giá trị của $\rho$. Về tính che giấu, cả hai cam kết đều trông như một xâu có phân phối đều, vì $U \oplus \rho$ có phân phối đều khi $U$ có phân phối đều. Chứng minh đầy đủ, với phép quy dẫn về $G$, là @exr:zkpf-naor.

## Một phía được miễn phí

Lược đồ của Pedersen chỉ ràng buộc đối với các kẻ tấn công hiệu quả, và lược đồ của Naor chỉ che giấu đối với các kẻ tấn công hiệu quả. Đây không phải là tình cờ.

::: proposition prop:zkpf-not-both (Không cam kết nào vừa che giấu hoàn hảo vừa ràng buộc hoàn hảo)
Giả sử một lược đồ cam kết có ít nhất hai thông điệp với mỗi $pk$. Nếu lược đồ có tính che giấu hoàn hảo, thì với mỗi $pk$, mọi cam kết có giá trị mở thành mọi thông điệp, nên một kẻ tấn công có thời gian không giới hạn thắng trò chơi ràng buộc với xác suất 1. Nếu lược đồ có tính ràng buộc hoàn hảo, thì một kẻ tấn công có thời gian không giới hạn thắng trò chơi che giấu với xác suất 1.
:::

Chứng minh là @exr:zkpf-not-both. Vậy mỗi lược đồ chọn xem phía nào dựa trên một giả thiết. Một chứng minh xây trên một cam kết che giấu hoàn hảo có thể không tiết lộ tri thức hoàn hảo, nhưng nó chỉ đúng đắn đối với các bên chứng minh hiệu quả; một chứng minh như vậy được gọi là một lập luận. Một chứng minh xây trên một cam kết ràng buộc hoàn hảo thì đúng đắn đối với mọi bên chứng minh, nhưng tính không tiết lộ tri thức của nó chỉ là tính toán. Chứng minh của mục sau đi theo cách thứ hai, với cam kết $(g^r, g^m h^r)$ của @exr:zkpf-elgamal-commitment.

::: check chk:zkpf-commitments
1. Trong @ex:zkpf-pedersen, $r'$ nào mở 1893 thành $m' = 5$, và vì sao chỉ có đúng một giá trị như vậy?
2. Một bước thiết lập trả về $h = 1$ trong lược đồ Pedersen. Tính chất nào không còn đúng, và theo cách nào?
3. Vì sao lược đồ của Naor dùng $3n$ bit đầu ra? Phép đếm trong chứng minh tính ràng buộc gặp vấn đề gì với $2n$ bit?
:::
