---
title: "Ghi chú"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/notes.md
source_hash: "3f614f97"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bauer, Lumsdaine, Shulman và Warren đã nghĩ ra ý tưởng chung về các kiểu quy nạp bậc cao trong các cuộc thảo luận của họ tại hội nghị Oberwolfach năm 2011. Một số trường hợp đặc biệt đã xuất hiện trong các công trình trước đó. Sau đó, Brunerie và Licata làm phần lớn lý thuyết chung. Họ tìm ra các cách để đưa những kiểu này vào các trợ lý chứng minh và để làm lý thuyết đồng luân với chúng [@hottbook2013, Chapter 6, Notes]. Cũng phần ghi chú đó cho rằng việc mô tả các mặt cầu bậc cao bằng các không gian vòng và các phép treo chủ yếu là của Brunerie và Licata.

Phần ghi chú của cuốn sách HoTT đưa ra hai lý do vì sao quy tắc tính của một hàm tạo đường là một đường chứ không phải là một phán đoán. Trong một phạm trù mô hình, sự tương đương giữa các đồng luân dùng không gian đường và các đồng luân dùng hình trụ chỉ đúng nhờ một đồng luân. Ngoài ra, các trợ lý chứng minh năm 2013 không có sẵn các kiểu quy nạp bậc cao [@hottbook2013, Chapter 6, Notes]. Về sau, Lumsdaine và Shulman đưa ra ngữ nghĩa chung của các kiểu này trong các phạm trù mô hình [@lumsdaineshulman2020].

Shulman đưa ra chứng minh đầu tiên trong lý thuyết kiểu rằng các vòng của đường tròn là các số nguyên, và về sau Licata tìm ra chứng minh bằng phương pháp mã hóa và giải mã [@hottbook2013, Chapter 8, Notes]. Phần ghi chú đó không cho biết năm của chứng minh đầu tiên, nên ta không nêu năm nào. Chương 8 của cuốn sách này trình bày chứng minh bằng phương pháp mã hóa và giải mã.

Brunerie là người đầu tiên phát biểu bổ đề làm phẳng ở dạng tổng quát [@hottbook2013, Chapter 6, Notes]. Luận án của ông phát biểu hai trường hợp của bổ đề này trong Mục 1.9, cho đường tròn và cho một đối tích thớ, và dẫn tới cuốn sách kia cho phần chứng minh. Mệnh đề 1.8.8 của luận án chứng minh $S^m * S^n \simeq S^{m+n+1}$ với mọi $m$ và $n$. Trường hợp $S^1 * S^1 \simeq S^3$ được dùng cho phân thớ Hopf trong Mệnh đề 2.5.5 [@brunerie2016]. Coquand, Huber và Mörtberg đưa ra các quy tắc trong đó các hàm tạo đường cũng tính được theo phán đoán [@coquandhubermortberg2018].

## Đi tiếp từ đây

Chương 7 thêm các phép chặt cụt. Chúng cũng là các kiểu quy nạp bậc cao, và trong trường hợp đơn giản nhất có một hàm tạo đường giữa hai điểm bất kỳ. Chương 7 cũng chứng minh rằng các phép nối hai kiểu liên thông tới một bậc nào đó, và điều này cần các phép nối của @sec:hits-joins. Chương 9 dựng phân thớ Hopf trên $\Sigma A$ từ một họ có thớ $A$ tại cả hai cực. Không gian toàn phần của nó là $A * A$ theo bổ đề làm phẳng, và @cor:hits-join-circles cho $S^3$ với $A \equiv S^1$. Chương 10 chứng minh định lý Freudenthal về ánh xạ $\sigma$ của @sec:hits-suspensions.

Các đối tích thớ của chương này có các mẫu cổ điển. @def:spq-adjunction của cuốn G1 dán một không gian vào một không gian khác dọc theo một ánh xạ, và tổng nêm của @def:spq-wedge là một trường hợp của phép dán đó. @sec:htpy-cylinder của cuốn G5 dựng trụ ánh xạ, hình nón và phép treo của một không gian. @sec:cw-examples của cuốn G5 dán các ô, và mỗi bước là một đối tích thớ. @sec:indt-recursor của cuốn F7 cho hàm đệ quy nguyên thủy của một kiểu quy nạp chỉ có các hàm tạo điểm. Chương này thêm các hàm tạo đường vào lược đồ đó.

## Sách khác

[@hottbook2013, Chapter 6] trình bày các kiểu quy nạp bậc cao theo cùng phong cách không hình thức như chương này. Ở đó có đường tròn, đoạn, các phép treo, các đối tích thớ, các phép chặt cụt, các phép lấy thương và bổ đề làm phẳng. Chứng minh bổ đề làm phẳng ở đó dùng một bộ đối cân bằng, còn chương này dùng một đối tích thớ. [@rijke2025] xét chi tiết đường tròn và các đối tích thớ, và có nhiều bài tập. [@brunerie2016] có phép nối hai kiểu, bổ đề làm phẳng và phân thớ Hopf trong hai chương đầu.
