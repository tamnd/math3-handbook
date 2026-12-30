---
title: "Thí nghiệm có đối chứng ngẫu nhiên hóa"
source: content/S22-statistics/01-studies-experiments/05-sty-experiments.md
source_hash: "15f3d28a"
translator: agent
reviewed_by: ""
---

Đầu những năm 1950, bại liệt là một trong những bệnh đáng sợ nhất ở Hoa Kỳ. Nó tấn công trẻ nhỏ nặng nề nhất, và khiến nhiều em bị liệt. Năm 1954, một loại vắc xin do Jonas Salk bào chế được thử nghiệm trên hơn một triệu trẻ em [@meier1972]. Bại liệt là bệnh hiếm, khoảng 50 ca trên 100 000 người trong một năm bình thường của thập niên 1950, và tỉ lệ mắc thay đổi nhiều theo từng nơi và từng năm [@meier1972]. Vì vậy một sự giảm tỉ lệ sau khi tiêm vắc xin sẽ không chứng minh được gì. Cuộc thử nghiệm cần một nhóm đối chứng, và cách chọn nhóm này quyết định câu trả lời có đáng tin hay không.

## Thí nghiệm

::: definition def:sty-rce (Thí nghiệm có đối chứng ngẫu nhiên hóa)
Một **thí nghiệm** là một nghiên cứu trong đó các nhà nghiên cứu quyết định ai nhận can thiệp. Nó là một **thí nghiệm có đối chứng ngẫu nhiên hóa** khi một cách chọn ngẫu nhiên xếp các đối tượng vào nhóm can thiệp và nhóm đối chứng. Một ví dụ là lấy một mẫu ngẫu nhiên đơn giản của các đối tượng làm nhóm can thiệp.
:::

::: definition def:sty-placebo (Giả dược và mù đôi)
Một **giả dược** là một can thiệp giả trông giống can thiệp thật nhưng không có thành phần có tác dụng, chẳng hạn một mũi tiêm nước muối. Một thí nghiệm là **mù đôi** khi cả các đối tượng lẫn những người đo kết quả đều không biết ai thuộc nhóm nào.
:::

@fig:sty-design cho thấy kế hoạch. Cần giả dược vì con người phản ứng với ý nghĩ được can thiệp: bệnh nhân thường thấy khỏe hơn sau khi uống bất kỳ viên thuốc nào. Với giả dược, cả hai nhóm đều nhận “một can thiệp”, và chỉ phần có tác dụng là khác nhau. Cần các bác sĩ cũng bị “mù” vì nhiều chẩn đoán đòi hỏi sự phán đoán. Một bác sĩ biết rằng một em bé đã được tiêm vắc xin có thể vô tình gọi một ca đáng ngờ là một bệnh khác chứ không phải bại liệt [@meier1972].

::: figure fig:sty-design {fig=s22-sty-design width=1}
Kế hoạch của một thí nghiệm có đối chứng ngẫu nhiên hóa. Chỉ có sự ngẫu nhiên quyết định người tình nguyện nào thuộc nhóm nào.
:::

## Cuộc thử nghiệm vắc xin bại liệt năm 1954

Thực ra cuộc thử nghiệm có hai thiết kế, được dùng ở những vùng khác nhau [@meier1972]. Ở một số vùng, vắc xin được tiêm cho mọi trẻ em lớp 2, còn trẻ em lớp 1 và lớp 3 là nhóm đối chứng. Đây được gọi là đối chứng quan sát. Ở các vùng còn lại, những trẻ em được cha mẹ đồng ý được chia ngẫu nhiên thành một nhóm vắc xin và một nhóm giả dược, và cuộc thử nghiệm là mù đôi. @fig:sty-salk cho thấy tỉ lệ mắc bại liệt, tính bằng số ca trên 100 000 trẻ em.

::: figure fig:sty-salk {fig=s22-sty-salk width=1}
Số ca bại liệt trên 100 000 trẻ em trong cuộc thử nghiệm năm 1954 [@meier1972]. (a) Các vùng ngẫu nhiên hóa mù đôi. (b) Các vùng có đối chứng quan sát.
:::

Ở các vùng ngẫu nhiên hóa, 57 trong 200 745 trẻ được tiêm vắc xin mắc bại liệt và 142 trong 201 229 trẻ được tiêm giả dược mắc bại liệt. Các tỉ lệ là
$$ \frac{57}{200745} \cdot 100000 \approx 28 \quad\text{và}\quad \frac{142}{201229} \cdot 100000 \approx 71 . $$
Vắc xin làm tỉ lệ giảm xuống dưới một nửa. Chương 10 cho thấy một chênh lệch cỡ này giữa hai nhóm 200 000 em là quá lớn để có thể do ngẫu nhiên.

Bây giờ hãy xem những trẻ em không được cha mẹ đồng ý. Ở các vùng ngẫu nhiên hóa, các em có tỉ lệ thấp hơn những trẻ trong nhóm giả dược, là các em được cha mẹ đồng ý: 46 so với 71. Các gia đình tình nguyện thường có học vấn cao hơn và khá giả hơn [@meier1972]. Trẻ em của những gia đình như thế dễ mắc bại liệt hơn. Freedman và các đồng tác giả giải thích điều này bằng vệ sinh: trẻ em trong những ngôi nhà kém sạch sẽ thường gặp virus sớm, khi kháng thể từ mẹ vẫn còn bảo vệ các em [@freedman2007, Chapter 1]. Vậy sự đồng ý là một biến gây nhiễu.

Thiết kế quan sát so sánh các trẻ được tiêm vắc xin, tất cả đều được đồng ý, với mọi trẻ em lớp 1 và lớp 3, có và không được đồng ý. Nhóm đối chứng là hỗn hợp của trẻ có tỉ lệ cao và trẻ có tỉ lệ thấp, nên tỉ lệ của nó, 54, là quá thấp. Thiết kế này làm vắc xin trông yếu hơn thực tế: 25 so với 54, trong khi thiết kế ngẫu nhiên hóa cho 28 so với 71. Các lớp cũng khác nhau về tuổi, và các bác sĩ biết những em nào học lớp 2.

## Vì sao sự ngẫu nhiên là công bằng

Vì sao các nhà nghiên cứu không tự chọn các nhóm sao cho chúng trông giống nhau? Họ có thể cân bằng những biến mà họ biết, chẳng hạn tuổi. Nhưng họ không thể cân bằng những gì họ không biết, và chính sự lựa chọn của họ có thể ưu ái một nhóm mà họ không nhận ra. Một cách chọn ngẫu nhiên cân bằng mọi biến cùng một lúc, cả biến đã biết lẫn biến chưa biết, xét trung bình. Mệnh đề sau làm điều này trở nên chính xác.

::: proposition prop:sty-balance (Phân nhóm ngẫu nhiên cân bằng mọi đặc điểm)
Có $2m$ đối tượng, và $k$ đối tượng trong số đó có một đặc điểm nào đó. Một mẫu ngẫu nhiên đơn giản gồm $m$ đối tượng tạo thành nhóm can thiệp, và $m$ đối tượng còn lại tạo thành nhóm đối chứng. Khi đó số kỳ vọng các đối tượng có đặc điểm đó trong nhóm can thiệp là $\frac{k}{2}$, và điều tương tự đúng với nhóm đối chứng.
:::

::: proof
Đánh số các đối tượng có đặc điểm đó từ 1 đến $k$. Đặt $X_i = 1$ nếu đối tượng $i$ thuộc nhóm can thiệp và $X_i = 0$ nếu không. Theo @prop:sty-srs-chance với $n = m$ và $N = 2m$, đối tượng $i$ thuộc nhóm can thiệp với xác suất $\frac{m}{2m} = \frac12$. Vậy giá trị kỳ vọng của $X_i$ là $1 \cdot \frac12 + 0 \cdot \frac12 = \frac12$. Số đối tượng có đặc điểm đó trong nhóm can thiệp là $X_1 + \cdots + X_k$. Theo tính tuyến tính của kỳ vọng, giá trị kỳ vọng của nó là $\frac12 + \cdots + \frac12 = \frac{k}{2}$. Nhóm đối chứng có các đối tượng còn lại mang đặc điểm đó, nên số kỳ vọng ở đó là $k - \frac{k}{2} = \frac{k}{2}$.
:::

Mệnh đề đúng với mọi đặc điểm cùng một lúc, kể cả một gen mà chưa ai phát hiện ra. Trong một thí nghiệm riêng lẻ, hai nhóm không bằng nhau hoàn toàn, nhưng với các nhóm lớn thì chênh lệch ngẫu nhiên là nhỏ, và Chương 10 đo chúng. Vậy nếu hai nhóm khác nhau về kết quả nhiều hơn hẳn mức mà sự ngẫu nhiên có thể giải thích, thì nguyên nhân duy nhất còn lại là can thiệp. Đây là lý do vì sao một thí nghiệm có đối chứng ngẫu nhiên hóa có thể chỉ ra quan hệ nhân quả, còn một nghiên cứu quan sát đơn lẻ thì không.

::: pitfall pit:sty-volunteers (Người tình nguyện không phải là nhóm đối chứng)
So sánh những người đã chọn một can thiệp với những người không chọn là một nghiên cứu quan sát, ngay cả khi các nhà nghiên cứu là người thực hiện can thiệp. Trong cuộc thử nghiệm vắc xin bại liệt, trẻ em không được cha mẹ đồng ý có tỉ lệ thấp hơn nhóm giả dược. Một nghiên cứu so sánh trẻ được tiêm vắc xin với các em này sẽ đánh giá thấp vắc xin. Hãy ngẫu nhiên hóa trong số những người tình nguyện, và chỉ so sánh những người tình nguyện.
:::

Thí nghiệm có những giới hạn của nó. Một số can thiệp không được phép thử trên người vì lý do đạo đức, và một số cần hàng chục năm mới phát huy tác dụng. Khi đó ta phải dùng các nghiên cứu quan sát, và đánh giá chúng qua sự cẩn thận của chúng đối với các biến gây nhiễu.

::: check chk:sty-experiments
1. Một trường học muốn kiểm tra xem một chương trình đọc mới có giúp ích không. Hãy mô tả một thí nghiệm có đối chứng ngẫu nhiên hóa với 60 học sinh. Cái gì đóng vai trò giả dược?
2. Trong @prop:sty-balance, lấy 100 đối tượng, trong đó 30 người trên 60 tuổi. Số kỳ vọng của 30 người này trong nhóm can thiệp là bao nhiêu?
3. Vì sao tỉ lệ mắc bại liệt ở trẻ em không được cha mẹ đồng ý lại thấp hơn ở nhóm giả dược?
:::
