---
title: Các câu đố và mô hình của chúng
source: content/P1-probability/02-conditional-probability/06-cp-puzzles.md
source_hash: "4cafbbc3"
translator: agent
reviewed_by: ""
---

Một số câu đố xác suất gây ra những cuộc tranh luận dài, và người ở cả hai phía đều chắc chắn mình đúng. Trong phần lớn các trường hợp, hai phía dùng hai mô hình khác nhau, và thường không nói ra điều đó. Mỗi mô hình cho một câu trả lời rõ ràng, và cuộc tranh luận kết thúc khi mô hình được viết ra. Mục này xét ba câu đố như vậy. Lần nào phương pháp cũng như nhau: liệt kê các kết cục, gán cho mỗi kết cục xác suất của nó theo câu chuyện, gọi tên biến cố mà ta biết được, rồi lấy điều kiện theo biến cố đó.

## Ba cánh cửa {#sec:cp-three-doors}

Một trò chơi truyền hình có ba cánh cửa đóng. Sau một cửa là một chiếc xe hơi, sau hai cửa còn lại là hai con dê. Bạn chọn cửa 1. Người dẫn chương trình, người biết xe ở đâu, mở một trong hai cửa còn lại và cho thấy một con dê, chẳng hạn cửa 3. Rồi người dẫn chương trình hỏi: bạn có muốn đổi sang cửa 2 không? Câu đố này được nêu trong một lá thư gửi một tạp chí thống kê năm 1975 [@selvin1975]. Khi một tạp chí phổ thông đăng nó năm 1990, hàng nghìn độc giả đã viết thư nói rằng đổi cửa không giúp được gì, vì chỉ còn hai cửa và mỗi cửa có xác suất $1/2$.

Câu trả lời phụ thuộc vào luật chơi của người dẫn chương trình, nên ta viết luật đó ra. Xe nằm sau mỗi cửa với xác suất $1/3$. Người dẫn chương trình luôn mở một cửa không phải cửa của bạn và có dê phía sau. Khi cả hai cửa còn lại đều có dê (xe nằm sau cửa 1), người dẫn chương trình chọn một trong hai cửa đó bằng cách tung một đồng xu cân đối. Một kết cục là một cặp: cửa $C$ có xe và cửa $O$ mà người dẫn chương trình mở. @fig:cp-monty-hall-tree vẽ cây của mô hình.

::: figure fig:cp-monty-hall-tree {fig=p1-monty-hall-tree width=0.9}
Ba cánh cửa dưới dạng một cây, khi bạn chọn cửa 1. Tầng thứ nhất là cửa có xe, tầng thứ hai là cửa mà người dẫn chương trình mở. Các lá ứng với “mở 3” (tô màu nhấn) có xác suất $1/6$ (xe ở 1) và $1/3$ (xe ở 2). Biết rằng người dẫn chương trình mở cửa 3, xe nằm sau cửa 2 với xác suất $2/3$.
:::

::: example ex:cp-monty-hall (Tính toán cho ba cánh cửa)
Các kết cục với $O = 3$ là $(C, O) = (1, 3)$, với xác suất $\frac{1}{3} \cdot \frac{1}{2} = \frac{1}{6}$, và $(2, 3)$, với xác suất $\frac{1}{3} \cdot 1 = \frac{1}{3}$, vì người dẫn chương trình buộc phải mở cửa 3 khi xe nằm sau cửa 2. Kết cục $(3, 3)$ không thể xảy ra. Vậy $\mathbb{P}(O = 3) = 1/6 + 1/3 = 1/2$ và
$$\mathbb{P}(C = 2 \mid O = 3) = \frac{1/3}{1/2} = \frac{2}{3}, \qquad \mathbb{P}(C = 1 \mid O = 3) = \frac{1/6}{1/2} = \frac{1}{3}.$$
Đổi cửa thắng với xác suất $2/3$. Một cách nhìn ngắn hơn cho cùng đáp số: lựa chọn ban đầu của bạn đúng với xác suất $1/3$, và hành động của người dẫn chương trình không thay đổi được điều đó, vì người dẫn chương trình luôn mở được một cửa có dê. Đổi cửa thắng khi và chỉ khi lựa chọn ban đầu của bạn sai.
:::

Bây giờ hãy đổi luật chơi. Giả sử người dẫn chương trình không biết xe ở đâu và mở ngẫu nhiên cửa 2 hoặc cửa 3, mỗi cửa với xác suất $1/2$. Lần này người dẫn chương trình có thể mở trúng cửa có xe. Giả sử người dẫn chương trình mở cửa 3 và sau đó là một con dê. Các kết cục $(1, 3)$ và $(2, 3)$ bây giờ mỗi kết cục có xác suất $\frac{1}{3} \cdot \frac{1}{2} = \frac{1}{6}$, còn $(3, 3)$ có xác suất $1/6$ nhưng cho thấy chiếc xe, nên biến cố “sau cửa 3 là một con dê” loại bỏ nó. Với điều ta đã thấy, mỗi cửa 1 và 2 có xe phía sau với xác suất $1/2$. Cùng một cảnh trên sân khấu cho một đáp số khác, vì luật chơi tạo ra cảnh đó khác. Những độc giả đã viết thư nghĩ đến mô hình thứ hai này.

## Hai đứa trẻ {#sec:cp-two-children}

Một gia đình có hai con. Viết B cho con trai và G cho con gái. Ta mô hình hóa hai đứa trẻ bằng bốn thứ tự $\mathrm{BB}, \mathrm{BG}, \mathrm{GB}, \mathrm{GG}$ (con lớn viết trước), mỗi thứ tự có xác suất $1/4$. Mô hình này gần với số liệu thực tế, và nó bỏ qua trường hợp sinh đôi.

::: example ex:cp-two-children (Ba câu trả lời cho một câu hỏi)
1. Bạn biết rằng có ít nhất một con là con trai. Biến cố đó là $\{\mathrm{BB}, \mathrm{BG}, \mathrm{GB}\}$, và $\mathbb{P}(\mathrm{BB} \mid \text{ít nhất một con trai}) = (1/4)/(3/4) = 1/3$.
2. Bạn biết rằng con lớn là con trai. Biến cố đó là $\{\mathrm{BB}, \mathrm{BG}\}$, và đáp số là $(1/4)/(1/2) = 1/2$.
3. Bạn gặp một trong hai đứa trẻ, được chọn ngẫu nhiên, và đó là một bé trai. Bây giờ một kết cục là một thứ tự cùng với đứa trẻ bạn gặp, gồm tám kết cục, mỗi kết cục có xác suất $1/8$. Bạn gặp một bé trai trong bốn kết cục: cả hai kết cục của $\mathrm{BB}$, và mỗi kết cục một của $\mathrm{BG}$ và $\mathrm{GB}$. Hai trong bốn kết cục đó thuộc $\mathrm{BB}$, nên đáp số là $(2/8)/(4/8) = 1/2$.
:::

Câu chuyện thứ nhất và câu chuyện thứ ba có vẻ đều nói “gia đình có một con trai”, nhưng chúng là hai biến cố khác nhau trong hai mô hình khác nhau. Ở câu chuyện thứ nhất, ai đó đã kiểm tra cả hai đứa trẻ và báo một sự kiện về cả cặp. Ở câu chuyện thứ ba, bạn đã thấy một đứa trẻ. Cách bạn biết được một sự kiện là một phần của mô hình.

## Ngụy biện của công tố viên {#sec:cp-prosecutor}

Một vụ án xảy ra ở một thành phố có $1000001$ người trưởng thành, và một người trong số đó là thủ phạm. Một dấu vết ở hiện trường khớp với một nghi phạm. Một chuyên gia nói rằng một người không phải là nguồn của dấu vết sẽ khớp với nó với xác suất $1/100000$. Công tố viên nói với bồi thẩm đoàn: “Khả năng một người vô tội khớp là 1 trên 100000, nên khả năng nghi phạm vô tội là 1 trên 100000.” Đây là ngụy biện của công tố viên [@thompson1987]. Nó nhầm lẫn $\mathbb{P}(\text{khớp} \mid \text{vô tội})$ với $\mathbb{P}(\text{vô tội} \mid \text{khớp})$, chính là lỗi hay gặp đã nêu ở @sec:cp-conditioning.

::: example ex:cp-prosecutor (Hai xác suất có điều kiện)
Giả sử, như một mô hình, rằng nghi phạm được tìm ra bằng một cuộc rà soát toàn thành phố và không có chứng cứ nào khác. Khi đó, trước khi có kết quả khớp, mỗi người trong $1000001$ người trưởng thành là thủ phạm với cùng một xác suất. Thủ phạm khớp với dấu vết. Trong $1000000$ người vô tội, khoảng $1000000/100000 = 10$ người cũng khớp. Vậy khoảng 11 người khớp, và chỉ một trong số họ là thủ phạm. Công thức Bayes làm cho điều này chính xác: với $N = 1000000$ người vô tội và $q = 1/100000$,
$$\mathbb{P}(\text{có tội} \mid \text{khớp}) = \frac{1 \cdot \frac{1}{N+1}}{1 \cdot \frac{1}{N+1} + q \cdot \frac{N}{N+1}} = \frac{1}{1 + Nq} = \frac{1}{11}.$$
Vậy $\mathbb{P}(\text{vô tội} \mid \text{khớp}) = 10/11$, chứ không phải $1/100000$. @fig:cp-prosecutor đặt hai con số này cạnh nhau.
:::

::: figure fig:cp-prosecutor {fig=p1-prosecutor width=1}
Hai xác suất có điều kiện của dấu vết. (a) Trong một triệu người vô tội, chỉ khoảng 10 người khớp: $\mathbb{P}(\text{khớp} \mid \text{vô tội}) = 1/100000$. (b) Trong 11 người khớp, 10 người vô tội: $\mathbb{P}(\text{vô tội} \mid \text{khớp}) = 10/11$.
:::

Ở đây mô hình cũng quan trọng. Nếu nghi phạm được tìm ra nhờ chứng cứ khác, chẳng hạn một nhân chứng, thì xác suất tiên nghiệm không còn đều trên toàn thành phố, và đáp số thay đổi. Một kết quả khớp là chứng cứ mạnh, nhưng sức nặng của nó phụ thuộc vào số người khác có thể đã khớp. Tòa án cần cả hai con số, và cần biết mình đang nghe con số nào.

::: pitfall
Một câu đố không có mô hình thì không có đáp số. Trước khi tính, hãy viết ra các kết cục và xác suất của chúng, và nói rõ thông tin đã được thu thập như thế nào. Nếu hai người ra hai đáp số khác nhau, hãy so sánh mô hình của họ trước khi so sánh phép tính.
:::

::: check chk:cp-puzzles
1. Trong trò chơi ba cánh cửa với người dẫn chương trình biết xe ở đâu, bạn chọn cửa 2 và người dẫn chương trình mở cửa 1. Tìm xác suất để xe nằm sau cửa 3.
2. Một gia đình có hai con. Bạn biết rằng có ít nhất một con là con gái. Tìm xác suất để cả hai đều là con gái.
3. Trong @ex:cp-prosecutor, giả sử thành phố chỉ có $100001$ người trưởng thành. Tìm $\mathbb{P}(\text{có tội} \mid \text{khớp})$.
:::
