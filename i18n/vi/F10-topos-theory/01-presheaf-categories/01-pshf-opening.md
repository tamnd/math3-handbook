---
title: "Bây giờ, về sau, không bao giờ"
source: content/F10-topos-theory/01-presheaf-categories/01-pshf-opening.md
source_hash: "7add3ac4"
translator: agent
reviewed_by: ""
---

Một câu lạc bộ giữ một sổ tên. Hôm nay sổ có bốn tên: Ann, Bo, Cy và Dee. Ann và Bo là thành viên của câu lạc bộ, còn Cy và Dee thì không. Ngày mai có hai điều xảy ra. Cy vào câu lạc bộ, và câu lạc bộ phát hiện rằng Ann và Bo là hai tên của cùng một người. Vậy ngày mai sổ có ba mục: người có hai tên Ann và Bo, Cy, và Dee. @fig:pshf-opening, ở trang đầu tiên của chương này, cho thấy hai ngày ấy.

Hãy hỏi vào hôm nay: “Cy có phải là một thành viên không?” Trong thế giới của các tập hợp, câu trả lời là có hoặc không. Nhưng thế giới này thay đổi. Hôm nay Cy không phải là thành viên. Ngày mai thì Cy là thành viên. Vậy câu trả lời trung thực là “không phải bây giờ, nhưng ngày mai thì có”. Với Ann câu trả lời là “bây giờ”, và đã là thành viên thì vẫn là thành viên. Với Dee câu trả lời là “không bao giờ”, ít nhất là trong hai ngày này. Một câu hỏi mà ta hỏi vào hôm nay có ba câu trả lời: bây giờ, ngày mai, không bao giờ.

Hãy xem ta đã dùng những gì. Ta có hai tập hợp, một tập cho mỗi ngày. Ta có một ánh xạ từ tập của hôm nay vào tập của ngày mai. Ánh xạ này không đơn ánh, vì Ann và Bo đi tới cùng một mục. Ta còn có một phần của mỗi tập, đó là các thành viên, và ánh xạ đưa thành viên tới thành viên. Chỉ có vậy.

Câu trả lời cho Cy đến từ một câu hỏi cho mỗi ngày về sau. Vào ngày ấy, mục của Cy có phải là một thành viên không? Các ngày mà câu trả lời là có tạo thành một tập các ngày, và một ngày muộn hơn vẫn nằm trong tập ấy. Với hai ngày, có ba tập như thế: cả hai ngày, chỉ ngày mai, và không ngày nào. Đó là ba câu trả lời.

## Ba câu hỏi

Ví dụ nhỏ này chứa ba câu hỏi của cuốn sách này.

1. Một thế giới thay đổi có những giá trị chân lý nào? Ở đây có ba giá trị tại ngày thứ nhất và hai giá trị tại ngày thứ hai. Trong Mục 1.4 ta tìm chúng cho mỗi thế giới thuộc loại này.
2. Những chứng minh nào vẫn đúng trong một thế giới như thế? Hôm nay câu “Cy là thành viên hoặc Cy không phải là thành viên” không đúng theo nghĩa mạnh “bây giờ”. Bây giờ Cy không phải là thành viên, nhưng ta không thể nói “không bao giờ”. Vậy luật bài trung không đúng, và mỗi chứng minh dùng luật ấy cần được xem lại. Mục 1.7 tìm logic còn lại.
3. Khi nào hai mô tả cho cùng một thế giới? Một sổ tên trong hai ngày và một tập hợp với một ánh xạ vào một tập thứ hai là cùng một dữ liệu. Các chương sau hỏi câu hỏi này cho các thế giới trông không giống nhau.

## Các tập biến thiên

Sổ tên là một tập biến thiên. Các giai đoạn của nó là hai ngày, và mỗi ngày có tập hợp riêng của nó. Các lát cắt của một bó trên một không gian cũng biến thiên như vậy theo tập mở (F6, Mục 12.2). Trong mỗi trường hợp, có những giai đoạn muộn hơn hoặc nhỏ hơn các giai đoạn khác, và một phần tử tại một giai đoạn cho một phần tử tại giai đoạn tiếp theo.

F6 có một từ cho cấu trúc này: một [[presheaf|tiền bó]] trên một phạm trù nhỏ $\mathcal{C}$ (@def:yon-presheaf). Các vật của $\mathcal{C}$ là các giai đoạn, và một mũi tên $f \colon d \to c$ cho biết cách đi từ $c$ sang $d$. Mục 1.2 nhắc lại định nghĩa và cố định ngôn ngữ của các giai đoạn.

Phần lớn thế giới của các tập hợp vẫn còn trong các tiền bó trên $\mathcal{C}$. Mỗi tiền bó con có một ánh xạ vào một tiền bó cố định $\Omega$ phân loại nó, như mỗi tập con $A \subseteq X$ có ánh xạ $X \to \{0, 1\}$ của nó. Nhưng $\Omega$ không phải là $\{0, 1\}$. Với hai ngày, nó có ba phần tử tại ngày thứ nhất. Với các đồ thị, nó có năm giá trị cho một cạnh. Logic của các giá trị chân lý này không cổ điển, và chính điều này làm cho chủ đề có ích.

::: check chk:pshf-opening
1. Có một ngày thứ ba, và vào ngày ấy Dee vào câu lạc bộ. Hãy mở rộng hai tập hợp và ánh xạ cho ba ngày. Câu hỏi “tên này có phải là một thành viên không?”, hỏi vào ngày thứ nhất, có thể có những câu trả lời nào?
2. Vào ngày thứ hai ta hỏi “Ann có phải là cùng một người với Bo không?” Câu trả lời là gì, nếu hỏi vào ngày thứ nhất?
3. Vì sao trong mô hình này một thành viên của hôm nay phải là thành viên của ngày mai? Điều gì thay đổi nếu người ta có thể rời câu lạc bộ?
:::
