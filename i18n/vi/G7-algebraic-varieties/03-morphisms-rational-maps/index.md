---
title: "Cấu xạ và ánh xạ hữu tỉ"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/index.md
source_hash: "380e1630"
translator: agent
reviewed_by: ""
---

Hãy gắn một bóng đèn nhỏ vào đầu bên trái của một chiếc vòng tròn, và cho bức tường thẳng là đường thẳng đứng đi qua tâm (@fig:mrat-opening). Mọi điểm khác của chiếc vòng có một cái bóng trên tường, và mọi điểm của bức tường là bóng của một điểm. Vậy đường tròn và đường thẳng có gần như cùng các điểm. Các công thức theo cả hai chiều chỉ dùng phép cộng, phép nhân và phép chia. Phải chăng đường tròn là một đường thẳng cải trang? Và bóng của bóng đèn là gì?

::: figure fig:mrat-opening {fig=g7-mrat-opening width=0.62}
Đường tròn $x^2 + y^2 = 1$ và năm đường thẳng đi qua $P = (-1, 0)$. Đường thẳng có hệ số góc $t$ cắt bức tường $x = 0$ ở độ cao $t$, và nó gặp đường tròn tại thêm một điểm. Với $t = \tfrac12$ đó là $(\tfrac35, \tfrac45)$. Đường thẳng đứng tại $P$ gặp đường tròn chỉ tại $P$.
:::

Để trả lời những câu hỏi như vậy ta cần các ánh xạ giữa các đa tạp. Chương 1 có các ánh xạ đa thức giữa các đa tạp afin. Ở đây chúng là không đủ, vì cái bóng được cho bởi một phân thức. Một phân thức có các không điểm ở mẫu, và trên một đa tạp xạ ảnh một đa thức khác hằng hoàn toàn không phải là một hàm.

Chương này định nghĩa hai loại ánh xạ. Một cấu xạ có giá trị tại mọi điểm, nhưng công thức của nó có thể thay đổi từ nơi này sang nơi khác. Một ánh xạ hữu tỉ được cho bởi một công thức trên một tập mở trù mật, và nó có thể không có giá trị tại một số điểm. Các đa tạp xạ ảnh nổi bật trong cả hai trường hợp. Ảnh của một đa tạp xạ ảnh qua một cấu xạ luôn đóng, và một hàm không có cực điểm trên một đa tạp xạ ảnh bất khả quy là hằng. Các ánh xạ hữu tỉ dẫn trở lại đại số: nếu không phân biệt các ánh xạ hữu tỉ có nghịch đảo hữu tỉ thì một đa tạp cũng như trường các hàm hữu tỉ của nó. Vậy câu hỏi “đường cong này có phải là một đường thẳng cải trang không?” trở thành một câu hỏi về các trường, và với một số đường bậc ba câu trả lời là không.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một thương của các đa thức là chính quy ở đâu, và tìm các công thức khác cho cùng hàm đó;
- chứng tỏ rằng một ánh xạ giữa các đa tạp tựa xạ ảnh là một cấu xạ, và tính nghịch đảo của nó;
- dùng phép nhúng Segre cho các tích của các đa tạp xạ ảnh, và dùng phép nhúng Veronese để biến các siêu mặt thành các thiết diện siêu phẳng;
- chứng minh rằng ảnh của một đa tạp xạ ảnh là đóng, và dùng điều này cho các hàm và cho các hệ phương trình;
- tìm miền xác định của một ánh xạ hữu tỉ, và chuyển các ánh xạ hữu tỉ trội thành các mở rộng của trường hàm, và ngược lại;
- chứng tỏ rằng một mặt bậc hai là hữu tỉ, còn $y^2 = x^3 - x$ thì không.

## Kiến thức cần có

Từ tập này bạn cần Chương 1 (vành tọa độ, ánh xạ đa thức và các kéo lùi của chúng, tích, tập mở chính) và Chương 2 (tọa độ thuần nhất, các mảnh afin chuẩn, Nullstellensatz xạ ảnh, mặt bậc hai). Từ A4 bạn cần tính phân tích duy nhất trong một [[multivariate-polynomial-ring|vành đa thức nhiều biến]] (Chương 5) và [[field-of-fractions|trường các thương]] của một miền nguyên (Chương 3). Từ A5 bạn cần [[transcendence-degree|bậc siêu việt]] và các [[purely-transcendental-extension|mở rộng siêu việt thuần túy]] cùng định lý Lüroth (Chương 11), và [[resultant|kết thức]] (Chương 2). Từ A7 bạn cần địa phương hóa của một vành (Chương 2). Từ A1 bạn cần hạng của một ma trận.
