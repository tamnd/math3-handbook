---
title: "Những hệ mã đã thất bại"
source: content/C9-cryptography/01-security-definitions/01-secd-opening.md
source_hash: "96d6de17"
translator: agent
reviewed_by: ""
---

## Những hệ mã đã thất bại {#sec:secd-opening}

Một thông điệp viết TLLA TL HA AOL NHAL. Bạn biết rằng nó là tiếng Anh và mỗi chữ cái đã được đẩy tới trong bảng chữ cái cùng một số bước. Hãy thử bằng tay 26 cách đẩy có thể, và một cách cho MEET ME AT THE GATE. Đây là hệ mã dịch chuyển. Khóa của nó là số bước, ở đây là 7, và một kẻ tấn công thử mọi khóa sẽ thắng.

::: definition def:secd-cipher (Hệ mã đối xứng)
Cho $\mathcal{K}$, $\mathcal{M}$ và $\mathcal{Y}$ là các tập hữu hạn, gồm các khóa, các thông điệp và các bản mã. Một **hệ mã đối xứng** $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ gồm ba thuật toán.

- $\mathrm{Gen}$ chọn ngẫu nhiên một khóa $k \in \mathcal{K}$ theo một phân phối cố định cho mỗi khóa một xác suất dương.
- $\mathrm{Enc}$ nhận một khóa $k$ và một thông điệp $m$ rồi trả về một bản mã $\mathrm{Enc}(k, m) \in \mathcal{Y}$. Nó có thể dùng các lựa chọn ngẫu nhiên của riêng nó.
- $\mathrm{Dec}$ nhận một khóa và một bản mã rồi trả về một thông điệp, không có lựa chọn ngẫu nhiên nào.

Hệ mã phải đúng: $\mathrm{Dec}(k, \mathrm{Enc}(k, m)) = m$ với mỗi $k$, mỗi $m$ và mỗi kết quả của các lựa chọn của $\mathrm{Enc}$.
:::

Từ đối xứng nói rằng hai bên giữ cùng một khóa. Cho đến Chương 5, mọi hệ mã đều đối xứng, và ta nói gọn là hệ mã. Ta viết $k \leftarrow \mathrm{Gen}$ cho một khóa do $\mathrm{Gen}$ chọn, và $x \leftarrow S$ cho một lựa chọn đều từ một tập hữu hạn $S$.

Hãy viết các chữ cái từ A đến Z thành các số từ 0 đến 25. Hệ mã dịch chuyển có $\mathcal{K} = \mathbb{Z}/26$ và cộng $k$ vào mỗi chữ cái. Hệ mã thay thế lấy một hoán vị $\pi$ của 26 chữ cái làm khóa và thay mỗi chữ cái $x$ bằng $\pi(x)$. Nó có $26! = 403291461126605635584000000$ khóa, và $\log_2 26! = 88.38$. Thử hết các khóa mất 12.8 năm với tốc độ $10^{18}$ khóa mỗi giây.

::: example ex:secd-substitution (Phá một hệ mã thay thế bằng cách đếm chữ cái)
Văn bản ở hình (a) trong @fig:secd-letters kể về một thương gia ở Lisbon, và có 541 chữ cái. Bản mã của nó bắt đầu bằng `QDTKEIQFZOFSOLWGFVKGZTZGIOLWKG`. Kẻ tấn công chỉ thấy bản mã. Chữ T xuất hiện 60 lần, Q 54 lần, G 45 lần, I 44 lần. Trong tiếng Anh, chữ e hay gặp nhất, nên T có lẽ thay cho e. Tiếp theo hãy đếm các nhóm ba chữ cái. Nhóm ZIT xuất hiện 12 lần, và không nhóm nào khác xuất hiện quá 7 lần. Từ hay gặp nhất của tiếng Anh là the, nó kết thúc bằng e, và ZIT kết thúc bằng T. Vậy Z thay cho t và I thay cho h.

Phần còn lại là một trò chơi ô chữ. Đoạn đầu giờ đọc là `??e??h??t`, và ngay sau đó `tet?h?????the?` gợi ra các từ to his brother. Đoán được cả từ thì có thêm chữ cái, và cứ thế tìm ra khóa. Cuộc tấn công không hề thử một khóa nào.
:::

Một con số đo xem số lần xuất hiện của các chữ cái chênh lệch đến đâu. Cho một văn bản $s$ có $n \ge 2$ chữ cái, trong đó chữ cái $j$ xuất hiện $n_j$ lần. **Chỉ số trùng hợp** của nó là xác suất để hai vị trí khác nhau của $s$, chọn ngẫu nhiên, có cùng một chữ cái:
$$ I(s) = \sum_{j=0}^{25} \frac{n_j (n_j - 1)}{n(n - 1)} . $$ {#eq:secd-coincidence}
Một phép thay thế hoán vị các số $n_j$, nên nó không làm đổi $I$. Với $n$ chữ cái độc lập có phân phối $(p_j)$, mỗi cặp vị trí trùng nhau với xác suất $\sum_j p_j^2$, nên tổng này là trung bình của $I$. Tần suất các chữ cái của tiếng Anh [@lewand2000] cho $\sum_j p_j^2 = 0.0655$. Các chữ cái phân phối đều cho $1/26 = 0.0385$. Văn bản của ví dụ có $I = 0.0644$, và bản mã của nó cũng vậy.

Hệ mã Vigenère cố che giấu các số lần này. Khóa của nó là một từ gồm $t$ chữ cái. Nó cộng các chữ cái của khóa vào các chữ cái của thông điệp theo modulo 26, và bắt đầu lại khóa khi dùng hết. Với khóa PRIME, chỉ số của văn bản của ta giảm xuống $0.0441$. Nhưng các chữ cái ở các vị trí $i, i + 5, i + 10, \ldots$ đều được dịch bởi cùng một chữ cái của khóa, nên mỗi cột như vậy là một hệ mã dịch chuyển và giữ chỉ số của tiếng Anh.

::: algorithm alg:secd-coincidence (Chu kỳ của một văn bản Vigenère)
1. đầu vào: một bản mã $s$, một chu kỳ lớn nhất $D$, không quá nửa độ dài của $s$, và một ngưỡng $\beta$ giữa $0.0385$ và $0.0655$
2. với $d = 1, 2, \ldots, D$:
3. $\quad$ cắt $s$ thành $d$ cột, trong đó cột $i$ chứa các chữ cái ở các vị trí $i, i + d, i + 2d, \ldots$
4. $\quad$ tính chỉ số trùng hợp @eq:secd-coincidence của mỗi cột, và trung bình $\mu_d$ của $d$ số đó
5. $\quad$ nếu $\mu_d \ge \beta$, trả về $d$
6. trả về không có chu kỳ
:::

Trong @fig:secd-vigenere, các chu kỳ 5, 10 và 15 nổi hẳn lên, với $\mu_5 = 0.0664$. Mọi trung bình khác đều dưới $0.048$. Với $\beta = 0.055$, thuật toán trả về 5. Khi đó mỗi cột là một hệ mã dịch chuyển chỉ có 26 khóa, và bước dịch cho số lần xuất hiện khớp với tiếng Anh nhất cho một chữ cái của khóa. Với văn bản của ta, năm cột ghép thành PRIME. Đây là một phương pháp heuristic: nó cần các cột đủ dài để các số đếm ổn định.

::: figure fig:secd-vigenere {fig=c9-secd-vigenere width=0.86}
Chỉ số trùng hợp trung bình của các cột theo chu kỳ đoán $d$, cho văn bản gồm 541 chữ cái dưới hệ mã Vigenère với khóa PRIME. Các đường đứt nét là các giá trị của tiếng Anh và của các chữ cái phân phối đều. Các bội của chu kỳ đúng 5 chạm tới đường trên.
:::

Gói `games` tính chỉ số như sau. Các hàm `MeanCoincidence` và `Period` thực hiện thuật toán.

```go file=examples/C9/games/games.go region=coincidence
// Coincidence returns the index of coincidence of s: the probability
// that two different places of s hold the same letter.
func Coincidence(s string) float64 {
    pairs := 0
    for _, n := range Counts(s) {
        pairs += n * (n - 1)
    }
    return float64(pairs) / float64(len(s)*(len(s)-1))
}
```

Mỗi cuộc tấn công này đều dùng cách hệ mã hoạt động, và chỉ có khóa là chưa biết. Thương gia có thể giữ bí mật cả phương pháp không? Một phương pháp được lắp vào máy móc và dạy cho các thư ký. Nó sẽ lộ, và không ai thay được nó nhanh như thay một khóa. Năm 1883, Kerckhoffs đòi hỏi rằng một hệ thống phải vẫn an toàn khi nó rơi vào tay kẻ địch [@kerckhoffs1883].

::: definition def:secd-kerckhoffs (Nguyên lý Kerckhoffs)
Một khẳng định về sự an toàn tuân theo **nguyên lý Kerckhoffs** khi nó đúng trước mỗi kẻ tấn công thuộc lớp đã nêu mà biết ba thuật toán và phân phối của khóa. Kẻ tấn công không biết khóa đã được chọn, cũng không biết các lựa chọn ngẫu nhiên của $\mathrm{Gen}$ và $\mathrm{Enc}$.
:::

Mọi định nghĩa của cuốn sách này đều theo nguyên lý đó. Nó cũng có lợi cho bên phòng thủ: một phương pháp công khai thì ai cũng kiểm tra được. Các chương trình của cuốn sách này chỉ để học. Chương trình thật thì gọi một thư viện đã được kiểm tra, chẳng hạn các gói `crypto` của Go.

::: pitfall pit:secd-key-count (Nhiều khóa mà không an toàn)
Một tập khóa nhỏ làm cho hệ mã yếu, nhưng một tập khóa lớn không làm cho nó mạnh. Số khóa chỉ chặn một kiểu tấn công, và chính kẻ tấn công chọn kiểu tấn công.
:::

::: check chk:secd-opening
1. Hệ mã Vigenère với khóa gồm 5 chữ cái có bao nhiêu khóa, và thay vào đó kẻ tấn công của @alg:secd-coincidence giải bao nhiêu hệ mã dịch chuyển?
2. Từ BANANA được mã hóa bằng một hệ mã thay thế. Chỉ số trùng hợp của bản mã là bao nhiêu?
3. Một công ty bán một phương pháp bí mật không có khóa. Nó có phải là một hệ mã theo nghĩa của @def:secd-cipher không, và điều gì xảy ra khi một khách hàng đọc chương trình?
:::
