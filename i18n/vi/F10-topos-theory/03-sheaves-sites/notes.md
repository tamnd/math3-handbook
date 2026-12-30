---
title: "Ghi chú"
source: content/F10-topos-theory/03-sheaves-sites/notes.md
source_hash: "0ea3ee40"
translator: agent
reviewed_by: ""
---

## Lịch sử

Với một tiền bó trên một không gian, bó liên kết có trước, qua các mầm và không gian étalé. Cuốn sách năm 1958 của Roger Godement làm cho cách dựng này và đối đồng điều của bó trở thành một công cụ chuẩn [@godement1958]. F6 đi theo con đường này. Xêmina SGA 4 năm 1963 và 1964 cần các bó trên các site, và nói chung các site không có điểm. Ở đó Alexander Grothendieck và Jean-Louis Verdier dựng bó liên kết từ các họ tương thích trên các sàng phủ, trong hai bước. Cũng xêmina ấy chứng minh bổ đề so sánh và định nghĩa một topos Grothendieck là một phạm trù tương đương với phạm trù các bó trên một site [@artingrothendieckverdier1972].

## Đi tiếp từ đây

Chương 4 chứng minh định lý Giraud, định lý mô tả một topos Grothendieck bằng các tính chất của phạm trù, khi không có site nào được cho. Chương này đưa ra một số tính chất ấy: các đối giới hạn (@prop:shfs-limits-colimits), bộ phân loại vật con (@thm:shfs-classifier) và các toàn cấu (@thm:shfs-epi). Chương 8 đưa ra một cách dựng thứ hai của bó liên kết, từ một toán tử trên $\Omega$. Chương 10 dùng các $G$-tập liên tục của các hoán vị của các số nguyên dương cho topos Schanuel. Mục 12.3 trở lại các điều kiện về kích thước của phép dựng cộng, theo cách Mathlib phát biểu chúng. Tập G19 nghiên cứu các bó trên site étale của một lược đồ.

## Sách khác

[@maclanemoerdijk1992] dựng bó liên kết bằng phép dựng cộng và chứng minh rằng các bó trên một site tạo thành một topos Grothendieck. Đó là sách tốt nhất để đọc tiếp. [@johnstone2002] trình bày cùng nội dung ấy ở mức tổng quát hơn. [@kashiwaraschapira2006] nghiên cứu các bó trên site nhận giá trị trong các phạm trù khác với phạm trù các tập. Stacks project có phép dựng cộng và phép bó hóa trong chương về site và bó (Tag 00W1), với các chứng minh đầy đủ [@stacksproject2026]. Mathlib có phép dựng cộng, phép bó hóa và bổ đề so sánh trong thư mục `CategoryTheory/Sites` của nó [@mathlib2026].
