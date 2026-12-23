---
title: "Ghi chú"
source: content/G9-differential-topology/05-tubular-neighbourhoods/notes.md
source_hash: "4b3a7d7e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1936 Whitney xây dựng lý thuyết các đa tạp trong $\mathbb{R}^N$ và dùng một lân cận của một đa tạp con cùng với một phép chiếu lên đa tạp con đó [@whitney1936, Phần IV]. Thom biến ống của một đa tạp con thành một công cụ: trong bài báo năm 1954 của ông, các ánh xạ vào một mặt cầu và các đa tạp con cùng với một khung được suy ra từ nhau [@thom1954]. Chương 8 kể câu chuyện này. Định lý mở rộng đẳng luân cũng bắt nguồn từ Thom. Cerf nói điều đó trong phần mở đầu của bài báo dài của ông về các không gian gồm các phép nhúng, trong đó ông chứng minh một định lý tổng quát hơn [@cerf1961]. Palais và Cerf tìm ra định lý đĩa một cách độc lập với nhau, và bài báo ngắn của Palais có bốn trang [@palais1960].

Định lý của Ehresmann về các phép ngập nằm trong bài giảng của ông về các liên thông trên phân thớ tại Séminaire Bourbaki [@ehresmann1951]. Phát biểu của ông đòi hỏi đa tạp nguồn compact, hoặc các thớ compact và liên thông, còn điều mà chứng minh cần là một ánh xạ riêng. Tầm với là của Federer [@federer1959]. Ông đưa ra khái niệm này cho các tập đóng, không chỉ cho các đa tạp con, và tìm ra công thức trong phần 4 của @thm:tubn-reach. Kết quả của @exr:tubn-tischler là của Tischler [@tischler1970].

## Đi tiếp từ đây

Chương 6 dùng phương pháp của @thm:tubn-ehresmann cho một hàm trên một đa tạp compact. Giữa hai giá trị tới hạn không có gì xảy ra, vì ở đó hàm là một phép ngập riêng. Chương 7 dựng các đa tạp từ các quai. Chương đó dán dọc theo một phần của một biên, nên cần @prop:tubn-corners, và theo @prop:tubn-isotopic-gluing, chỉ có lớp đẳng luân của ánh xạ dán là có ảnh hưởng. Chương 9 đẩy một đa tạp con ra khỏi một đa tạp con khác. Chuyển động này trước hết là một phép đẳng luân của một đĩa, và @thm:tubn-isotopy-extension mở rộng nó ra cả đa tạp. Trong Chương 10, các ánh xạ dán của hai đĩa cho những đa tạp đồng phôi với một mặt cầu nhưng không vi phôi với mặt cầu đó.

Một nút là một đường tròn trong $S^3$, xét sai khác một phép đẳng luân của không gian bao quanh, và @cor:tubn-complements làm cho phần bù của nút trở thành một bất biến. G18 nghiên cứu các nút theo cách này. Ở đó, việc dán một xuyến đặc vào phần ngoài của một nút bắt đầu từ @ex:tubn-solid-tori.

Mathlib [@mathlib2026] có các phép nhúng trơn, các phân hoạch đơn vị, tính duy nhất của nghiệm của một phương trình phụ thuộc thời gian, và các phân thớ. Nhưng Mathlib không có ống, không có vành cổ, không có phép đẳng luân và không có tầm với.

## Sách khác

Hirsch [@hirsch1976, Chương 4 và 8] trình bày các ống, các vành cổ và các phép đẳng luân, và ông làm việc với các ánh xạ thuộc lớp $C^r$. Kosinski [@kosinski1993, Chương 3 và 6] đi thẳng từ các phép đẳng luân đến tổng liên thông và các quai. Ông nối hai đa tạp dọc theo một đĩa thủng thay cho một mặt cầu, nên không cần vành cổ. Lee [@lee2013, Chương 6 và 9] có các ống trong $\mathbb{R}^n$, các dòng phụ thuộc thời gian và định lý vành cổ, với đầy đủ chi tiết. Milnor [@milnor1965] di chuyển một điểm đến một điểm khác bằng một phép đẳng luân, và với bậc thì bổ đề này là đủ.
