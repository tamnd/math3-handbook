---
title: "Bạn đã sẵn sàng chưa?"
source: content/F10-topos-theory/00-front/02-f10-are-you-ready.md
source_hash: "fcedca98"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ F6 Lý thuyết phạm trù và F2 Logic, và từ F3 Lý thuyết tập hợp và G1 Tôpô mà hai cuốn này cần. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:f10-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1, 2, 3, 5, 6 và 10 cần cho Chương 1, Câu 15 cho Chương 2, và Câu 4 và 9 cho Chương 3. Câu 7 cần cho Chương 4, Câu 8 cho Chương 5, và Câu 11 và 12 cho Chương 6. Câu 13 và 14 cần cho Chương 9.

## Phạm trù, hàm tử và bó

1. Cho $\mathcal{C}$ là phạm trù có hai vật $V$ và $E$ mà các mũi tên duy nhất ngoài các mũi tên đồng nhất là $s, t \colon V \to E$. Vì sao một tiền bó $P$ trên $\mathcal{C}$ cũng chính là một đồ thị có hướng? Hãy vẽ đồ thị của các tiền bó biểu diễn được của $V$ và của $E$. Bổ đề Yoneda nói gì về các ánh xạ từ đồ thị thứ hai đến $P$?
2. Cho $P$ là đồ thị có các đỉnh $a$ và $b$ và một cạnh $e$ từ $a$ đến $b$. Hãy liệt kê các vật và các mũi tên của phạm trù các phần tử của $P$. Phạm trù này có vật cuối không, và câu trả lời nói gì về $P$?
3. Cho $f \colon \{1, 2, 3, 4\} \to \{0, 1\}$ đưa mỗi số tới số dư của nó khi chia cho 2. Hãy tìm kéo lùi của $f$ theo phép nhúng của $\{0\}$. Kéo lùi của $f$ theo $f$ có bao nhiêu phần tử? Vì sao một phạm trù có mọi tích và mọi bộ cân bằng thì có mọi giới hạn?
4. Đối giới hạn của dãy $\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z} \to \cdots$ các tập hợp, trong đó mỗi ánh xạ là $n \mapsto 2n$, là gì? Khi nào một phần tử của bản sao thứ nhất và một phần tử của bản sao thứ ba trở thành bằng nhau? Những giới hạn nào giao hoán với các đối giới hạn loại này?
5. Cho $A$ là một tập hợp. Liên hợp phải của hàm tử $X \mapsto X \times A$ trên phạm trù các tập hợp là gì, và đối đơn vị là gì? Vì sao $X \mapsto X \times A$ bảo toàn các đối tích? Hãy chỉ ra bằng một ví dụ rằng $X \mapsto X^A$ thì không.
6. Cho $f \colon \{1, 2, 3\} \to \{a, b, c\}$ với $f(1) = a$ và $f(2) = f(3) = b$. Ánh xạ $B \mapsto f^{-1}(B)$ trên các tập con có một liên hợp trái và một liên hợp phải. Hãy tính cả hai tại tập $\{1, 2\}$.
7. Một vật con của một vật $X$ trong một phạm trù là gì? Một tập có 3 phần tử có bao nhiêu vật con? Định lý hàm tử liên hợp đặc biệt đòi hỏi một tập đối tách. Hãy tìm một tập đối tách chỉ có một phần tử trong phạm trù các tập hợp.
8. Cho $T(X)$ là tập các từ hữu hạn với các chữ cái trong $X$. Hãy mô tả đơn vị và phép nhân làm cho $T$ thành một đơn tử. Một đại số trên đơn tử này là gì?
9. Với một tập mở $U$ của đường thẳng thực, cho $P(U)$ là tập các hàm hằng $U \to \mathbb{R}$. Vì sao $P$ không phải là một bó? Các lát cắt trên $U$ của bó liên kết với $P$ là gì? Thớ của nó tại 0 là gì?

## Logic

10. Cho $a$, $b$, $x$ là các phần tử của một đại số Boole. Hãy chỉ ra rằng $a \wedge x \le b$ đúng khi và chỉ khi $x \le \neg a \vee b$. Một đại số Boole có 16 phần tử có bao nhiêu nguyên tử, và có bao nhiêu siêu lọc?
11. Những công thức nào trong các công thức $A \to \neg\neg A$, $\neg\neg A \to A$ và $A \vee \neg A$ có một suy diễn không dùng quy tắc suy luận cổ điển? Hãy viết ra một suy diễn cho mỗi công thức như vậy.
12. Hãy suy ra $\forall x \, \exists y \, R(x, y)$ từ $\exists y \, \forall x \, R(x, y)$. Hãy đưa ra một cấu trúc cho thấy chiều ngược lại sai. Quy tắc cho “có một” cần một điều kiện trên biến của nó ở chỗ nào?

## Tập hợp và không gian

13. Cho $A$ là một tập vô hạn. Tập các tập con hữu hạn của $A$ có cỡ bao nhiêu? Tập các hàm từ các tập con hữu hạn của $A$ đến $\{0, 1\}$ có cỡ bao nhiêu? Tập mọi hàm từ $\mathbb{N}$ đến $\mathbb{R}$ có cỡ bao nhiêu?
14. Giả thuyết continuum nói gì? Một bản số giới hạn mạnh là gì, và vì sao $\beth_\omega$ là một bản số như vậy?
15. Cho $U = (0, 1) \cup (1, 2)$ trong đường thẳng thực. Hãy tìm phần trong $V$ của phần bù của $U$, rồi tìm phần trong của phần bù của $V$. Hợp của vô hạn tập mở có mở không, và giao thì sao?
