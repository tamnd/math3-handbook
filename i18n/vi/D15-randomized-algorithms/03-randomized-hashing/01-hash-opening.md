---
title: "Một từ điển không có đầu vào xấu"
source: content/D15-randomized-algorithms/03-randomized-hashing/01-hash-opening.md
source_hash: "587aa9a4"
translator: agent
reviewed_by: ""
---

Một [[dictionary-structure|từ điển]] giữ một tập $S$ các khóa lấy từ một tập vũ trụ $U$, mỗi khóa kèm một giá trị, và cho phép chèn, xóa và tra cứu. Một [[hash-table|bảng băm]] làm việc này bằng một mảng gồm $m$ ô và một [[hash-function|hàm băm]] $h \colon U \to \{0, \dots, m - 1\}$. Khóa $x$ và giá trị của nó đi vào ô $h(x)$. Với nối chuỗi, mỗi ô chứa một danh sách các cặp có khóa được $h$ gửi vào đó (D12, Chương 4). Một phép tra cứu $x$ tính $h(x)$ và đọc danh sách đó, nên chi phí của nó vào khoảng độ dài của danh sách.

Vậy một hàm băm tốt rải các khóa của $S$ ra khắp các ô. Ta viết $u = |U|$ và $n = |S|$, và [[load-factor|hệ số tải]] là $\alpha = n/m$. Không hàm cố định nào rải tốt mọi tập.

::: example ex:hash-months (Mười hai tháng trong mười ba ô)
Cho mỗi chữ cái ứng với vị trí của nó trong bảng chữ cái, từ $\mathtt{a} = 1$ đến $\mathtt{z} = 26$. Quy tắc $h$ gửi tên tiếng Anh của một tháng tới tổng các chữ cái của nó theo môđun $13$. Chẳng hạn, $\mathtt{january}$ cho $10 + 1 + 14 + 21 + 1 + 18 + 25 = 90$, và $90 = 6 \cdot 13 + 12$, nên $h(\mathtt{january}) = 12$. Mười hai tổng, từ tháng Một đến tháng Mười hai, là
$$ 90,\ 96,\ 43,\ 56,\ 39,\ 50,\ 68,\ 89,\ 103,\ 78,\ 94,\ 55 , $$
và các số dư của chúng theo môđun $13$ là $12, 5, 4, 4, 0, 11, 3, 11, 12, 0, 3, 3$. @fig:hash-months cho thấy bảng này. Chỉ $6$ trong $13$ ô được dùng. Ô $3$ chứa tháng Bảy, tháng Mười một và tháng Mười hai, và bốn ô khác chứa mỗi ô hai tên. Số cặp tên ở cùng một ô là $3 + 1 + 1 + 1 + 1 = 7$.

Hãy so sánh điều này với một hàm được chọn đều trong tất cả các hàm từ mười hai tên tới $13$ ô. Khi đó hai tên cố định rơi vào cùng một ô với xác suất $\frac{1}{13}$. Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation), số cặp như vậy kỳ vọng là $\binom{12}{2}/13 = 66/13 \approx 5.08$.
:::

Quy tắc của @ex:hash-months kém hơn một chút so với một hàm ngẫu nhiên trên các tháng. Mối nguy thật sự là một đối thủ biết quy tắc có thể chọn các khóa. Các từ có cùng các chữ cái nhưng khác thứ tự có cùng tổng chữ cái, nên $\mathtt{may}$ và $\mathtt{yam}$ ở chung một ô. Cách này dùng được với mọi quy tắc cố định $h \colon U \to \{0, \dots, m - 1\}$ nếu $u > (n - 1)m$. Nếu mỗi ô nhận nhiều nhất $n - 1$ khóa của $U$ thì $U$ có nhiều nhất $(n - 1)m$ khóa. Vậy có một ô nhận ít nhất $n$ khóa, và đối thủ lưu $n$ khóa này. Khi đó một danh sách chứa toàn bộ $S$, và một phép tra cứu tốn khoảng $n$ bước thay vì $1 + \alpha$.

Cách chữa là chọn $h$ một cách ngẫu nhiên từ một họ $\mathcal{H}$ các hàm, sau khi tập $S$ đã cố định, và giấu lựa chọn này với người chọn $S$. Khi đó chi phí của mỗi thao tác là một biến ngẫu nhiên, và ta chặn kỳ vọng của nó, hoặc xác suất để nó lớn, với mọi tập $S$ cố định. Theo nghĩa này, một hàm băm ngẫu nhiên không có đầu vào xấu.

Việc này cần bao nhiêu tính ngẫu nhiên? Một hàm $U \to \{0, \dots, m - 1\}$ ngẫu nhiên đều cần $u\log_2 m$ bit ngẫu nhiên, và bảng phải lưu chúng để tính lại $h(x)$ ở mỗi phép tra cứu. Với $u = 2^{32}$ và $m = 2^{20}$, đó là $20 \cdot 2^{32}$ bit. Chương này trả lời câu hỏi theo bốn cách.

1. Hai số ngẫu nhiên theo môđun một số nguyên tố $p$ cho một họ xử sự như các hàm ngẫu nhiên trên các cặp khóa, và đó là tất cả những gì phép nối chuỗi cần (@sec:hash-families).
2. Hai tầng của các hàm như vậy cho một bảng gồm $O(n)$ ô với thời gian tra cứu $O(1)$ trong trường hợp xấu nhất, được dựng trong thời gian kỳ vọng $O(n)$ (@sec:hash-fks).
3. Hai hàm ngẫu nhiên hoàn toàn cho phép băm chim cu, trong đó mỗi khóa ở một trong hai ô, và các khóa chuyển giữa chúng khi chèn (@sec:hash-cuckoo-graph và @sec:hash-cuckoo).
4. Nếu một phép tra cứu được phép trả lời nhầm “có”, một bộ lọc Bloom không lưu khóa nào, mà chỉ lưu một mảng bit ngắn (@sec:hash-bloom và @sec:hash-bloom-best).

Trong phần thứ ba và phần thứ tư, ta giả sử các hàm là ngẫu nhiên hoàn toàn: các giá trị $h(x)$, với mọi khóa $x$ và mọi hàm $h$ đang dùng, độc lập và phân phối đều trên các ô. @sec:hash-known nói những gì đã biết khi có ít tính ngẫu nhiên hơn.

::: pitfall pit:hash-hidden (Lựa chọn đến sau các khóa)
Các cận của chương này đúng cho mỗi tập $S$ được cố định trước khi rút $h$. Một đối thủ nhìn thấy $h$, hoặc suy ra thông tin về nó từ thời gian chạy của các phép tra cứu, lại có thể chọn các khóa xung đột với nhau.
:::

::: check chk:hash-opening

1. Với quy tắc của @ex:hash-months, $h(\mathtt{may})$ và $h(\mathtt{yam})$ là gì?
2. Một hàm ngẫu nhiên đều từ $U$ tới $\{0, \dots, m - 1\}$ cần bao nhiêu bit với $u = 2^{16}$ và $m = 2^{8}$?
3. Vì sao mỗi hàm cố định $h \colon U \to \{0, \dots, m - 1\}$ có một ô với ít nhất $n$ khóa khi $u > (n - 1)m$?
:::
