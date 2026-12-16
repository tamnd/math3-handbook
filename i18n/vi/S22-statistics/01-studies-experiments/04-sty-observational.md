---
title: "Nghiên cứu quan sát và yếu tố gây nhiễu"
source: content/S22-statistics/01-studies-experiments/04-sty-observational.md
source_hash: "3fafade4"
translator: agent
reviewed_by: ""
---

Một nghiên cứu theo dõi 1000 người lớn trong mười năm. Những người uống cà phê mỗi ngày mắc một bệnh tim nào đó thường xuyên hơn những người không uống. Cà phê có gây ra bệnh đó không? Nghiên cứu không thể trả lời. Nó không chọn ai uống cà phê; chính mọi người tự chọn. Và những người uống nhiều cà phê có thể khác những người khác ở những điểm khác, chẳng hạn ở mức độ hút thuốc.

## Quan sát và hành động

::: definition def:sty-observational (Nghiên cứu quan sát)
Một nghiên cứu so sánh một **nhóm can thiệp**, gồm các đối tượng nhận một can thiệp, với một **nhóm đối chứng**, gồm các đối tượng không nhận. Nghiên cứu là một **nghiên cứu quan sát** khi chính các đối tượng, hoặc một yếu tố nào đó không phải các nhà nghiên cứu, quyết định ai thuộc nhóm nào. Các nhà nghiên cứu chỉ quan sát.
:::

Ở đây “can thiệp” là bất kỳ điều kiện nào mà ta muốn biết tác động của nó, chẳng hạn một loại thuốc, một chế độ ăn hoặc một thói quen. Một số câu hỏi chỉ có thể nghiên cứu bằng quan sát: không ai được phép buộc người khác hút thuốc trong hai mươi năm. Các nghiên cứu quan sát cho thấy người hút thuốc chết vì ung thư phổi thường xuyên hơn nhiều so với người không hút thuốc [@freedman2007, Chapter 2]. Chúng có thể cho thấy một mối liên hệ mạnh. Nhưng tự một mối liên hệ không cho biết cái nào gây ra cái nào, hay liệu một yếu tố thứ ba có gây ra cả hai không.

## Yếu tố gây nhiễu

::: definition def:sty-confounding (Biến gây nhiễu)
Một **biến gây nhiễu** của một phép so sánh là một biến khác nhau giữa nhóm can thiệp và nhóm đối chứng, đồng thời có liên quan đến kết quả. Khi đó tác động của nó bị trộn lẫn với tác động của can thiệp.
:::

Mệnh đề sau cho thấy một biến gây nhiễu có thể tạo ra một sự khác biệt từ con số không như thế nào. Chia mỗi nhóm theo một biến có hai mức, chẳng hạn người hút thuốc và người không hút thuốc.

::: proposition prop:sty-rate-mix (Tỉ lệ của một nhóm là một trung bình có trọng số)
Trong một nhóm, một tỉ lệ $a$ các thành viên có mức 1 của một biến và tỉ lệ $1 - a$ có mức 2. Nếu tỉ lệ mắc một bệnh là $q_1$ trong các thành viên có mức 1 và $q_2$ trong các thành viên có mức 2, thì tỉ lệ trong cả nhóm là
$$ a\, q_1 + (1 - a)\, q_2 . $$
Nếu hai nhóm có cùng các tỉ lệ $q_1$ và $q_2$ trong từng mức, nhưng có các tỉ lệ $a$ và $b$ ở mức 1, thì tỉ lệ chung của chúng chênh nhau $(a - b)(q_1 - q_2)$.
:::

::: proof
Giả sử nhóm có $m$ thành viên. Nhóm có $am$ thành viên ở mức 1, và $q_1 am$ người trong số đó mắc bệnh. Nhóm có $(1 - a)m$ thành viên ở mức 2, và $q_2 (1 - a) m$ người trong số đó mắc bệnh. Vậy tỉ lệ của nhóm là $\frac{q_1 a m + q_2 (1 - a) m}{m} = a q_1 + (1 - a) q_2$. Với hai nhóm, hiệu của các tỉ lệ là
$$ \big(a q_1 + (1 - a) q_2\big) - \big(b q_1 + (1 - b) q_2\big) = (a - b) q_1 - (a - b) q_2 = (a - b)(q_1 - q_2) . $$
:::

Hiệu này bằng 0 khi $a = b$ hoặc khi $q_1 = q_2$. Vậy một biến có hai mức chỉ gây nhiễu phép so sánh nếu nó không bằng nhau ở hai nhóm và đồng thời làm thay đổi tỉ lệ. Đây là hai điều kiện của @def:sty-confounding.

::: example ex:sty-coffee (Cà phê và thuốc lá)
Các số trong ví dụ này là giả định. Trong 500 người uống cà phê, 60% hút thuốc; trong 500 người khác, 20% hút thuốc. Ở cả hai nhóm, 12% người hút thuốc và 4% người không hút thuốc mắc bệnh. Vậy trong mỗi mức, cà phê hoàn toàn không tạo ra khác biệt nào. Theo @prop:sty-rate-mix, tỉ lệ của các nhóm là
$$ 0.6 \cdot 12\% + 0.4 \cdot 4\% = 8.8\% \quad\text{và}\quad 0.2 \cdot 12\% + 0.8 \cdot 4\% = 5.6\% . $$
Tức là 44 người uống cà phê mắc bệnh và 28 người khác mắc bệnh. Chênh lệch là $(0.6 - 0.2)(12\% - 4\%) = 3.2$ điểm phần trăm, và nó chỉ đến từ việc hút thuốc. @fig:sty-confound cho thấy hai nhóm.
:::

::: figure fig:sty-confound {fig=s22-sty-confound width=1}
Tỉ lệ mắc bệnh tính theo phần trăm, với số liệu giả định. Chiều rộng của mỗi cột là phần của người hút thuốc hoặc không hút thuốc trong nhóm, và chiều cao của nó là tỉ lệ trong phần đó. Đường nét đứt là tỉ lệ của cả nhóm.
:::

Trong ví dụ này biến gây nhiễu đã biết, nên ta có thể so sánh người hút thuốc với người hút thuốc và người không hút thuốc với người không hút thuốc. Các nghiên cứu quan sát tốt làm điều này với mọi biến gây nhiễu mà họ nghĩ ra. Nhưng một nghiên cứu không bao giờ chắc chắn được rằng mình đã nghĩ đến tất cả. Một biến chưa biết vẫn có thể khác nhau giữa các nhóm.

::: pitfall pit:sty-association (Liên hệ không phải là nhân quả)
“Những người làm X thường Y hơn” không có nghĩa là “X gây ra Y”. Hãy đặt ba câu hỏi. Y có thể gây ra X không? Một biến thứ ba có thể gây ra cả hai không? Các nhóm có thể khác nhau ở cách thu thập dữ liệu không? Chương 6 quay lại vấn đề này với hệ số tương quan, và Chương 11 đưa ra một ví dụ trong đó phép so sánh trong từng mức và phép so sánh chung chỉ về hai hướng ngược nhau.
:::

::: example ex:sty-reverse (Chiều nào gây ra chiều nào?)
Một cuộc khảo sát thấy rằng những người ngủ ít báo cáo căng thẳng nhiều hơn. Căng thẳng có thể gây mất ngủ, mất ngủ có thể gây căng thẳng, và một biến thứ ba như làm việc nhiều giờ có thể gây ra cả hai. Chỉ một nghiên cứu cố ý thay đổi một biến mới có thể tách chúng ra.
:::

::: check chk:sty-observational
1. Trong @prop:sty-rate-mix, lấy $a = 0.5$, $b = 0.1$, $q_1 = 0.2$ và $q_2 = 0.05$. Tìm cả hai tỉ lệ chung và hiệu của chúng.
2. Một nghiên cứu thấy rằng trẻ em ăn sáng đạt điểm tốt hơn. Hãy nêu một biến gây nhiễu có thể có, và giải thích vì sao nó thỏa mãn cả hai điều kiện của @def:sty-confounding.
3. Một cuộc khảo sát 5000 người về chế độ ăn và sức khỏe của họ là một nghiên cứu quan sát hay một thí nghiệm? Vì sao?
:::
