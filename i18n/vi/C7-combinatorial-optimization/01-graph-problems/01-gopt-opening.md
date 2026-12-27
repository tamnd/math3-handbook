---
title: "Tám thị trấn, năm câu hỏi"
source: content/C7-combinatorial-optimization/01-graph-problems/01-gopt-opening.md
source_hash: "8a01fa29"
translator: agent
reviewed_by: ""
---

## Các câu hỏi

Hãy lấy bản đồ của @fig:gopt-opening. Mười hai con đường của nó có các độ dài sau, tính bằng kilômét.

| đường | km | đường | km | đường | km |
| --- | --- | --- | --- | --- | --- |
| BE | 4 | EH | 4 | CF | 5 |
| BH | 4 | AB | 5 | AH | 5 |
| DE | 4 | BC | 5 | AC | 6 |
| DG | 4 | CD | 5 | FG | 6 |

Đây là năm câu hỏi của một người lập kế hoạch. Hãy thử ba câu đầu bằng bút chì trước khi đọc tiếp.

1. *Đường đi.* Đường đi ngắn nhất từ A đến G là đường nào?
2. *Mạng đường.* Các con đường cần một lớp mặt mới, và mỗi kilômét tốn một đơn vị chi phí. Tập các con đường nào nối tất cả các thị trấn với chi phí nhỏ nhất?
3. *Ghép cặp.* Các thị trấn chia thành bốn cặp, và trường học của hai thị trấn trong một cặp sang thăm nhau. Cách ghép cặp nào có tổng khoảng cách nhỏ nhất?
4. *Lộ trình.* Một chiếc xe tải nhỏ xuất phát từ một thị trấn, ghé mỗi thị trấn khác đúng một lần rồi về nhà. Lộ trình nào ngắn nhất?
5. *Chia nhóm.* Các thị trấn chia thành hai nhóm, và một công ty thứ hai chăm sóc các con đường nối hai nhóm. Tổng độ dài của các con đường này có thể lớn đến đâu?

Câu hỏi 3 và 4 dùng khoảng cách giữa hai thị trấn bất kỳ, kể cả khi không có con đường nào nối thẳng chúng. Khoảng cách là độ dài của một đường đi ngắn nhất theo các con đường (@def:gra-shortest-weight). Chẳng hạn, giữa B và C có một con đường 5 km, còn B và G có khoảng cách 12, đi qua B, E, D và G.

| | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 5 | 6 | 11 | 9 | 11 | 15 | 5 |
| B | | 5 | 8 | 4 | 10 | 12 | 4 |
| C | | | 5 | 9 | 5 | 9 | 9 |
| D | | | | 4 | 10 | 4 | 8 |
| E | | | | | 14 | 8 | 4 |
| F | | | | | | 6 | 14 |
| G | | | | | | | 12 |

## Các câu trả lời

@fig:gopt-five-answers cho mỗi câu hỏi một câu trả lời tốt nhất. Chương trình của Mục 1.9 tìm ra chúng bằng tìm kiếm vét cạn. Ba câu đầu có chứng minh gói gọn trong vài dòng.

::: figure fig:gopt-five-answers {fig=c7-gopt-five-answers width=0.95}
Năm câu trả lời trên bản đồ. Một đường đi ngắn nhất từ A đến G dài 15 km. Một mạng đường rẻ nhất dài 31 km. Một cách ghép cặp tốt nhất có tổng 18 km. Một lộ trình ngắn nhất dài 38 km. Cách chia nhóm tốt nhất có các thị trấn C, E, G và H ở một phía, vẽ bằng hình vuông, và các con đường nối hai phía dài tổng cộng 48 km.
:::

*Đường đi.* Đường đi A, C, D, G dài $6 + 5 + 4 = 15$ km. Để vào G, một đường đi phải dùng con đường DG hoặc con đường FG. Trong trường hợp thứ nhất, nó còn chứa một đường đi từ A đến D, và trong trường hợp thứ hai là một đường đi từ A đến F. Theo bảng, cả hai đều dài ít nhất 11 km, nên tổng ít nhất bằng $\min(11 + 4, 11 + 6) = 15$.

*Mạng đường.* Một mạng đường rẻ nhất không có chu trình, vì có thể bỏ đi một con đường của một chu trình mà tất cả các thị trấn vẫn còn được nối với nhau. Một mạng liên thông trên tám thị trấn có ít nhất 7 con đường. Năm con đường 4 km chứa tam giác BEH, nên nhiều nhất bốn trong số chúng nằm trong mạng. Các con đường còn lại dài ít nhất 5 km. Vậy chi phí ít nhất bằng $4 \cdot 4 + 3 \cdot 5 = 31$. Các con đường BE, BH, DE, DG, AB, BC và CF có đúng chi phí này.

*Ghép cặp.* Không khoảng cách nào nhỏ hơn 4, và mọi khoảng cách từ A và từ F đều ít nhất bằng 5. Nếu A và F ở hai cặp khác nhau, thì tổng ít nhất bằng $5 + 5 + 4 + 4 = 18$. Nếu A và F ở cùng một cặp, thì tổng ít nhất bằng $11 + 3 \cdot 4 = 23$. Các cặp AB, CF, DG và EH có tổng 18, và AH, BE, CF và DG cũng vậy.

Với lộ trình và cách chia nhóm, ở đây ta không có chứng minh ngắn như thế. Lộ trình A, B, C, F, G, D, E, H dài 38 km. Chương trình cho biết nó là một trong ba lộ trình ngắn nhất trong tất cả 2520 lộ trình. Trong 57 km của toàn bộ các con đường, cách chia với C, E, G và H ở một phía có 48 km nối hai phía, và mỗi cách chia khác có nhiều nhất 47 km.

## Nhiều ứng viên

Mỗi câu hỏi có bao nhiêu ứng viên? Chương trình đếm được 18 đường đi từ A đến G không ghé thị trấn nào hai lần, và 814 tập các con đường nối tất cả các thị trấn. Với cách ghép cặp, A có thể đi với một trong 7 thị trấn. Thị trấn đầu tiên còn lại có 5 lựa chọn, thị trấn tiếp theo có 3, và hai thị trấn cuối cùng tạo thành một cặp. Vậy có $7 \cdot 5 \cdot 3 = 105$ cách ghép cặp. Với cách chia nhóm, A ở lại nhóm thứ nhất, và mỗi thị trấn khác có hai lựa chọn, nên có $2^7 = 128$ cách chia.

Một lộ trình xuất phát từ A ghé bảy thị trấn còn lại theo một trong $7! = 5040$ thứ tự. Một thứ tự và thứ tự ngược lại cho cùng một lộ trình, nên có $5040 / 2 = 2520$ lộ trình. Với $n \ge 3$ thị trấn, có $(n-1)!/2$ lộ trình. Với ba mươi thị trấn, số này là
$$
\frac{29!}{2} > 4.4 \cdot 10^{30} .
$$
Một máy tính thử $10^9$ lộ trình mỗi giây cần hơn $10^{14}$ năm cho ngần ấy lộ trình.

Vậy có hữu hạn ứng viên thì vẫn chưa phải là có phương pháp. Ba trong năm câu hỏi có thuật toán nhanh. Với đường đi có thuật toán Dijkstra (@alg:dijkstra), và với mạng đường có thuật toán Kruskal (@alg:kruskal). Với cách ghép cặp có một thuật toán của Edmonds, chủ đề của Chương 5. Với lộ trình và cách chia nhóm, chưa có thuật toán nhanh nào được biết. Cả hai bài toán đều [[np-hard|NP-khó]]. Với lộ trình, đó là @cor:ckl-tsp. Với cách chia nhóm, đó là một trong các kết quả của Karp [@karp1972; @garey1979], và không chứng minh nào trong chương này dùng nó.

::: pitfall pit:gopt-finite (Câu hỏi giống nhau, độ khó khác nhau)
Tìm cách chia nhóm lớn nhất là một bài toán khó. Với các độ dài không âm, tìm cách chia *nhỏ nhất* thành hai nhóm khác rỗng lại có thuật toán nhanh, và Chương 4 cho một thuật toán như vậy. Tìm đường đi ngắn nhất từ A đến G thì dễ, còn tìm đường đi dài nhất giữa hai thị trấn thì NP-khó.
:::

::: check chk:gopt-opening
1. Con đường DG bị đóng. Bây giờ chi phí của một mạng đường rẻ nhất là bao nhiêu?
2. Vì sao với bảy thị trấn thì không có cách ghép cặp nào?
3. Với năm thị trấn có bao nhiêu lộ trình? Hãy liệt kê các lộ trình của bốn thị trấn A, B, C và D.
:::
