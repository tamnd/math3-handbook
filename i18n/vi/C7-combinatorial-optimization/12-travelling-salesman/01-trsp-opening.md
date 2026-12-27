---
title: "Ba mươi tám kilômét"
source: content/C7-combinatorial-optimization/12-travelling-salesman/01-trsp-opening.md
source_hash: "4f3b1d98"
translator: agent
reviewed_by: ""
---

Hãy lấy bản đồ của @fig:trsp-opening và vẽ một chuyến đi vòng qua cả tám thị trấn trước khi đọc tiếp. Một chuyến đi vòng ghé mỗi thị trấn, và nó kết thúc ở nơi nó bắt đầu. Chuyến của bạn dài bao nhiêu?

Bảng chữ cái cho chuyến đi A, B, C, D, E, F, G, H, A dài 56 km. Phần lớn mọi người tìm được một chuyến gần 40 km sau một phút. Ta cần khoảng cách giữa mọi cặp thị trấn. Đây là các khoảng cách ấy, mỗi số là độ dài của một đường đi ngắn nhất trên các con đường.

| | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 5 | 6 | 11 | 9 | 11 | 15 | 5 |
| B | | 5 | 8 | 4 | 10 | 12 | 4 |
| C | | | 5 | 9 | 5 | 9 | 9 |
| D | | | | 4 | 10 | 4 | 8 |
| E | | | | | 14 | 8 | 4 |
| F | | | | | | 6 | 14 |
| G | | | | | | | 12 |

Có $7!/2 = 2520$ chuyến đi vòng qua tám thị trấn, nếu ta không phân biệt chiều đi và điểm xuất phát. Máy tính có thể thử hết, và chuyến ngắn nhất dài 38 km. Có ba chuyến dài như vậy: ABCFGDEH, ABHEDGFC và ACFGDEBH.

## Một con số làm chứng minh

Giả sử bạn đã tìm được bằng tay một trong ba chuyến này. Làm sao thuyết phục một người bạn rằng không chuyến nào ngắn hơn, mà không cần danh sách 2520 chuyến? Bạn cần một con số và một lý do: *mỗi chuyến đi vòng dài ít nhất 38 km, bởi vì ...*

Đây là một lý do đầu tiên. Trong @ex:gopt-relaxations ta đã thấy rằng mỗi chuyến dài ít nhất 35 km, vì một chuyến bỏ đi một chặng của nó vẫn nối các thị trấn với nhau. Một lý do tốt hơn dùng các hình tròn. Vẽ quanh mỗi thị trấn một hình tròn, với bán kính 3 ở A và ở F, và với bán kính 2 ở sáu thị trấn còn lại. Khoảng cách giữa hai thị trấn không bao giờ nhỏ hơn tổng hai bán kính của chúng. Ví dụ, $AB = 5 = 3 + 2$, $EH = 4 = 2 + 2$ và $FG = 6 > 3 + 2$. Vậy khi đi từ một thị trấn đến thị trấn tiếp theo, chuyến đi ra khỏi một hình tròn và vào một hình tròn khác, và việc này tốn ít nhất tổng hai bán kính. Trên cả chuyến đi, ta ra khỏi mỗi hình tròn một lần và vào nó một lần. Bán kính của nó được tính hai lần:
$$ \text{độ dài} \ \ge \ 2 \cdot (3 + 3 + 2 + 2 + 2 + 2 + 2 + 2) = 36 . $$

Ta cần thêm hai kilômét nữa. Hãy xét các thị trấn C và F cùng nhau. Các đường đi ra khỏi cặp này còn thừa chỗ. Con đường CD dài 5, mà các hình tròn của C và D chỉ dùng 4. Con đường FG dài 6, và các hình tròn dùng 5. Với đường đi AC cũng vậy: 6 so với 5. Vì thế ta đặt một vành có bề rộng 1, một cái hào, quanh hai hình tròn của C và F. Chuyến đi phải vào tập $\{C, F\}$ và phải ra khỏi nó, nên nó vượt qua hào ít nhất hai lần. Việc này cho $36 + 2 = 38$.

Bạn có thể kiểm tra chứng minh này bằng bảng trong vài phút. Với một cặp thị trấn, hãy cộng hai bán kính, và cộng thêm 1 nếu đúng một trong hai thị trấn là C hoặc F. Tổng phải nhiều nhất bằng khoảng cách.

::: example ex:trsp-check-disks (Bốn trong 28 cặp)
Với BC, ta có $2 + 2 + 1 = 5$, và khoảng cách là 5. Với AF, ta có $3 + 3 + 1 = 7 \le 11$. Với CF, hào không được tính, vì cả hai thị trấn đều ở bên trong: $3 + 2 = 5$, và khoảng cách là 5. Với EG, ta có $2 + 2 = 4 \le 8$. Tổng bằng khoảng cách với đúng 12 cặp, và đó là 12 con đường của bản đồ. Vậy một chuyến dài 38 km chỉ có thể dùng các con đường, và nó chỉ có thể vượt qua hào hai lần.
:::

Đây là loại chứng minh mà ta muốn: vài con số mà ai cũng cộng được. Các số này là các số của @ex:spst-map-relaxation, bây giờ ở dạng một bức tranh. Chúng đến từ đâu? Trong Mục 12.4, một bài toán quy hoạch tuyến tính tìm ra chúng.

## Một danh sách các chuyến đi dùng được đến đâu?

Với $n$ thị trấn có $(n-1)!/2$ chuyến đi vòng. Với 40 thị trấn, số này lớn hơn $10^{46}$. Một cái bảng làm tốt hơn danh sách rất nhiều. Với mỗi tập thị trấn và mỗi thị trấn cuối trong tập đó, nó lưu độ dài của một đường đi ngắn nhất từ thị trấn 1 qua tập này. Đây là thuật toán của Bellman, Held và Karp (@thm:dyp-held-karp), và nó cần khoảng $n^2 2^n$ bước. Với $n = 20$, đó là $4 \cdot 10^8$ bước, nhiều nhất là vài giây. Với $n = 40$, đó là $1.8 \cdot 10^{15}$ bước, và bảng có $2^{39}$ tập. Với $n = 100$, sẽ không bao giờ có máy tính nào làm xong.

Nhưng năm 2006, bốn tác giả thông báo một lộ trình ngắn nhất qua 85,900 nơi [@applegate2006]. Các nơi này là những điểm trên một con chip máy tính, và lộ trình có độ dài 142,382,641. Một bài báo sau đó đưa ra một chương trình và dữ liệu chứng nhận rằng không có lộ trình nào ngắn hơn [@applegate2009]. Một chứng minh như vậy có cùng dạng với các hình tròn và cái hào của ta, chỉ lớn hơn. Số $2^{85900}$ có hơn 25,000 chữ số, nên người ta không dùng bảng nào và cũng không dùng danh sách nào.

Hai điều này không mâu thuẫn với nhau. Bài toán là NP-khó (@cor:ckl-tsp), và đây là một phát biểu về mọi thể hiện và về các đầu vào dài. Nó không cấm một thể hiện lớn nào đó có một chứng minh ngắn. Và nó không cấm một thuật toán chạy nhanh trên mọi thể hiện và trả về một lộ trình chỉ hơi dài quá một chút. Ta bắt đầu với loại thứ hai.

::: check chk:trsp-opening
1. Tính độ dài của chuyến đi vòng A, H, E, B, D, G, F, C, A.
2. Trong chứng minh với các hình tròn, hãy thay mọi bán kính bằng 2. Bạn được cận nào khi không có hào?
3. Vì sao bán kính của A không thể là 4 khi mọi bán kính khác giữ nguyên?
4. Trên một bản đồ khác, một người bạn tìm được một chứng minh với các hình tròn và các hào cho cận 41, và bạn có một chuyến đi vòng dài 43 km. Mọi khoảng cách là số nguyên. Bạn biết gì về chuyến đi vòng ngắn nhất?
:::
