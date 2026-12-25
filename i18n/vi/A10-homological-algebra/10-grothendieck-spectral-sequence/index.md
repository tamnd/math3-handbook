---
title: "Dãy phổ Grothendieck"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/index.md
source_hash: "3a42e1f8"
translator: agent
reviewed_by: ""
---

Nhiều bài toán được giải qua hai bước. Để tìm các phần tử mà một nhóm cố định, trước hết ta có thể lấy các phần tử mà một nhóm con chuẩn tắc cố định, rồi cho nhóm thương tác động lên chúng (@fig:grss-opening). Để tìm các lát cắt toàn cục của một bó trên $X$, trước hết ta có thể đẩy nó tới theo một ánh xạ $X \to Y$, rồi lấy các lát cắt toàn cục trên $Y$. Trong mỗi trường hợp, một hàm tử khớp trái là hợp thành của hai hàm tử khác. Các hàm tử dẫn xuất của hai bước nói gì về các hàm tử dẫn xuất của hợp thành?

::: figure fig:grss-opening {fig=a10-grss-opening width=0.95}
Các hàm trên sáu điểm mà $S_3$ tác động lên một cách tự do và bắc cầu. Trái: một hàm bất kỳ có sáu giá trị. Giữa: nhóm con $C_3$ quay mỗi tam giác, nên một hàm bất biến có một giá trị trên mỗi tam giác. Phải: nhóm thương $C_2$ đổi chỗ hai tam giác, và một hàm bất biến là hằng.
:::

Câu trả lời là một dãy phổ. Trang thứ hai của nó có các hàm tử dẫn xuất của bước thứ hai, áp dụng vào các hàm tử dẫn xuất của bước thứ nhất, và giới hạn của nó có các hàm tử dẫn xuất của hợp thành. Grothendieck tìm ra nó năm 1957, và nó là công cụ chính của tập sách này cho việc tính toán với các hàm tử dẫn xuất. Dưới những tên gọi khác nhau, nó đã được biết từ trước cho các nhóm và cho các ánh xạ giữa các không gian. Chương này chứng minh định lý một lần, rồi đọc ra các trường hợp của nó. Đó là đối đồng điều của nhóm tính từ một nhóm con chuẩn tắc, công thức Hopf cho đồng điều bậc hai của một nhóm, dãy phổ của Leray cho một ánh xạ liên tục, và phép so sánh đối đồng điều Čech với đối đồng điều của bó.

## Mục tiêu

Sau chương này, bạn có thể:

- giải một phức bằng một phức kép gồm các vật nội xạ, và viết ra hai dãy phổ thuộc về nó;
- phát biểu và chứng minh định lý về các hàm tử dẫn xuất của một hợp thành, và dùng các cạnh cùng năm số hạng của nó;
- tính đối đồng điều của một nhóm từ một nhóm con chuẩn tắc và nhóm thương, và mô tả vi phân đầu tiên của một mở rộng;
- suy ra công thức Hopf, và tìm $H_2(G, \mathbb{Z})$ từ một phép trình bày của $G$;
- tính đối đồng điều của một bó từ một phủ mở hoặc từ một ánh xạ liên tục.

## Kiến thức cần có

Bạn cần bổ đề móng ngựa và giải thức nội xạ của một phức từ Chương 3, các vật acyclic và đối đồng điều của bó từ Chương 4, đối đồng điều của nhóm từ Chương 6, và vốn từ của Chương 8. Từ Chương 9 bạn cần hai dãy phổ của một phức kép. Mục cuối dùng các mở rộng Galois và nhóm Brauer, như Chương 6 đã làm.
