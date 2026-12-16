---
title: Bài tập
source: content/S21-counting-and-probability/09-independent-events/exercises.md
source_hash: "f418dcfb"
translator: agent
reviewed_by: ""
---

::: exercise exr:idp-test-die {level=1}
Gieo một con xúc xắc. Kiểm tra tính độc lập của mỗi cặp biến cố: (a) “chẵn” và “nguyên tố”; (b) “lẻ” và “ít nhất là 3”; (c) “bội của 3” và “nhiều nhất là 4”.
:::

::: exercise exr:idp-cards {level=1}
Rút một lá bài từ một cỗ bài 52 lá. Kiểm tra tính độc lập của mỗi cặp: (a) “lá đầm” và “lá bích”; (b) “lá hình” và “lá cơ”; (c) “lá bích” và “màu đen”.
:::

::: exercise exr:idp-numbers {level=1}
Các biến cố $A$ và $B$ độc lập, với $P(A) = 0.4$ và $P(B) = 0.5$. Tìm $P(A \cap B)$, $P(A \cup B)$, $P(A^{c} \cap B)$ và $P(A \mid B)$.
:::

::: exercise exr:idp-check-table {level=1}
Trong một trường có 100 học sinh, 40 em chơi một nhạc cụ, 30 em chơi một môn thể thao, và 12 em làm cả hai. Hãy lập một bảng với bốn nhóm. “Nhạc cụ” và “thể thao” có độc lập với một học sinh được chọn ngẫu nhiên không? Tìm $P(\text{thể thao} \mid \text{nhạc cụ})$ và $P(\text{thể thao} \mid \text{không nhạc cụ})$.
:::

::: exercise exr:idp-three-coins {level=1}
Tung ba đồng xu cân đối. Tìm xác suất có (a) ba mặt ngửa, (b) ít nhất một mặt ngửa, (c) đúng hai mặt ngửa.
:::

::: exercise exr:idp-exclusive-or {level=1}
$P(A) = 0.4$ và $P(B) = 0.3$. Tìm $P(A \cup B)$ trong hai trường hợp: (a) $A$ và $B$ xung khắc; (b) $A$ và $B$ độc lập. Đáp số nào lớn hơn, và tại sao?
:::

::: exercise exr:idp-series {level=1}
Một dây 20 bóng đèn chỉ sáng khi mọi bóng đèn đều sáng. Mỗi bóng đèn sáng với xác suất 0.98, độc lập với các bóng khác. Tìm xác suất để dây đèn sáng. Làm lại với các bóng đèn sáng với xác suất 0.999.
:::

::: exercise exr:idp-de-mere {level=2}
(a) Tìm số lần gieo một con xúc xắc nhỏ nhất để có ít nhất một mặt 6 với xác suất lớn hơn $\frac{1}{2}$. (b) Tìm số lần gieo hai con xúc xắc nhỏ nhất để có ít nhất một lần ra hai mặt 6 với xác suất lớn hơn $\frac{1}{2}$.
:::

::: exercise exr:idp-complement-proof {level=2}
Cho $A$ và $B$ độc lập. Dùng $A^{c} \cap B^{c} = (A \cup B)^{c}$ và quy tắc của hợp để chứng minh rằng $P(A^{c} \cap B^{c}) = P(A^{c}) \cdot P(B^{c})$.
:::

::: exercise exr:idp-pairwise {level=2}
Rút ngẫu nhiên một tấm thẻ từ bốn tấm thẻ ghi các số 1, 2, 3 và 4. Cho $A = \{1, 2\}$, $B = \{1, 3\}$ và $C = \{1, 4\}$. Chứng tỏ rằng mỗi cặp biến cố này là độc lập, nhưng ba biến cố không độc lập toàn phần.
:::

::: exercise exr:idp-trivial {level=2}
Chứng tỏ rằng một biến cố $A$ độc lập với chính nó khi và chỉ khi $P(A) = 0$ hoặc $P(A) = 1$.
:::

::: exercise exr:idp-exam {level=2}
Một bài kiểm tra có 10 câu hỏi, mỗi câu có 4 phương án trong đó có một phương án đúng. Một học sinh đoán ngẫu nhiên mọi câu trả lời. Tìm xác suất để (a) mọi câu trả lời đều sai, (b) mọi câu trả lời đều đúng, (c) ít nhất một câu trả lời đúng.
:::

::: exercise exr:idp-parallel {level=2}
Một cảm biến phát hiện đám cháy với xác suất 0.8, độc lập với các cảm biến khác. Cần bao nhiêu cảm biến mắc song song để phát hiện đám cháy với xác suất ít nhất 0.999?
:::

::: exercise exr:idp-dice-sum {level=2}
Gieo hai con xúc xắc, một con màu đỏ và một con màu xanh. Với những tổng $s$ nào thì biến cố “tổng bằng $s$” độc lập với biến cố “xúc xắc đỏ ra 6”? Chứng minh rằng danh sách của bạn là đầy đủ.
:::

::: exercise exr:idp-system {level=3}
Bốn bộ phận, mỗi bộ phận hoạt động với xác suất 0.9, một cách độc lập. So sánh hai hệ. Trong hệ 1, bộ phận 1 và 2 mắc nối tiếp, bộ phận 3 và 4 mắc nối tiếp, và hai chuỗi mắc song song. Trong hệ 2, bộ phận 1 và 2 mắc song song, bộ phận 3 và 4 mắc song song, và hai khối mắc nối tiếp. Hệ nào tin cậy hơn?
:::

::: exercise exr:idp-first-six {level=3}
Ana và Ben lần lượt gieo một con xúc xắc, và Ana gieo trước. Người đầu tiên gieo được mặt 6 thắng. Tìm xác suất để Ana thắng.
:::

::: exercise exr:idp-best-of-five {level=3}
Hai đội chơi một trận đấu tối đa năm ván, và đội đầu tiên thắng ba ván thắng trận. Đội A thắng mỗi ván với xác suất 0.6, độc lập với các ván khác. Tìm xác suất để đội A thắng trận.
:::

::: exercise exr:idp-mutual-n {level=4}
Cho $A_1, A_2, \ldots, A_n$ độc lập toàn phần. (a) Chứng minh rằng $A_1^{c}, A_2, \ldots, A_n$ độc lập toàn phần. (b) Suy ra rằng $A_1^{c}, A_2^{c}, \ldots, A_n^{c}$ độc lập toàn phần. (c) Suy ra rằng xác suất để ít nhất một trong các biến cố xảy ra là $1 - (1 - P(A_1)) (1 - P(A_2)) \cdots (1 - P(A_n))$.
:::

## Cùng trao đổi

1. Một chương trình xổ số cho biết những số nào đã lâu không xuất hiện. Một số người chơi chọn những số này vì chúng “đến lượt”. Những người khác chọn những số thường xuất hiện. Hãy giải thích mỗi nhóm tin vào điều gì, và tính độc lập nói gì.
2. Giới tính của các con trong một gia đình có độc lập không? Mưa vào một ngày có độc lập với mưa vào ngày hôm sau không? Bạn có thể tìm ra điều đó từ dữ liệu như thế nào?
3. Một máy bay có hai động cơ, và mỗi động cơ hỏng trong một chuyến bay với một xác suất nhỏ. Tại sao khả năng thực sự để cả hai cùng hỏng có thể lớn hơn tích rất nhiều? Hãy đưa ra ví dụ về một nguyên nhân chung.
4. Dự án. Tung một đồng xu 100 lần và ghi lại các kết quả. Đếm các mặt ngửa xuất hiện ngay sau một mặt ngửa, và các mặt ngửa xuất hiện ngay sau một mặt sấp. So sánh hai tỉ lệ. Làm tương tự với một danh sách 100 kết quả mà một bạn cùng lớp viết ra mà không dùng đồng xu. Bạn có thể biết danh sách nào đến từ đồng xu không?
