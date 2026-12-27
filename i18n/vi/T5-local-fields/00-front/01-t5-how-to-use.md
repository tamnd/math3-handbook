---
title: "Cách dùng cuốn sách này"
source: content/T5-local-fields/00-front/01-t5-how-to-use.md
source_hash: "2c535ed1"
translator: agent
reviewed_by: ""
---

Hãy tìm các số nguyên $x$, $y$, $z$, không đồng thời bằng 0, thỏa mãn $7x^2 + 31y^2 = 3z^2$. Không có số nào như vậy, và số dư modulo 3 cho thấy điều đó. Modulo 3, phương trình trở thành $x^2 + y^2 \equiv 0$. Vì một bình phương bằng 0 hoặc 1 modulo 3, cả $x$ và $y$ đều chia hết cho 3. Khi đó 9 là ước của vế trái, nên $z$ cũng chia hết cho 3. Ta có thể chia $x$, $y$ và $z$ cho 3 rồi bắt đầu lại, và việc này không bao giờ dừng.

Bây giờ ta đổi một con số và xét $7x^2 + 31y^2 = 19z^2$. Số dư modulo 3 không cho mâu thuẫn nào, và không môđun nào khác cho mâu thuẫn. Điều này có nghĩa là phương trình có nghiệm không? Nghiệm đầu tiên gồm các số dương là $x = 13$, $y = 6$, $z = 11$, vì $7 \cdot 169 + 31 \cdot 36 = 2299 = 19 \cdot 121$. Ta tìm thấy nó bằng cách thử lần lượt. Nhưng ta có thể biết là nó tồn tại trước khi tìm không?

Cuốn sách này chứng minh rằng ta có thể. Lấy một dạng toàn phương bất kỳ có hệ số hữu tỉ, với số biến tùy ý. Nếu dạng này có một nghiệm không tầm thường trong các số thực và trong trường $\mathbb{Q}_p$ với mỗi số nguyên tố $p$, thì nó có một nghiệm như vậy trong các số hữu tỉ. Đó là định lý Hasse-Minkowski, cột mốc của cuốn sách này. Với mỗi dạng chỉ có hữu hạn số nguyên tố cần xét, nên một phép tính ngắn trả lời được câu hỏi. @fig:t5-chapter-graph cho thấy mười hai chương của cuốn sách trong năm phần và cách chúng phụ thuộc vào nhau.

::: figure fig:t5-chapter-graph {fig=t5-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của năm phần. Chương 12, có ô tô màu, chứa cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ những mũi tên không được cho bởi một đường đi khác theo các mũi tên. Trên $\mathbb{Q}_p$, chứng minh của cột mốc chỉ cần vài mục của các Chương 1, 2, 3 và 11, như các lộ trình đọc dưới đây cho thấy.
:::

## Vì sao nên đọc

Trường $\mathbb{Q}_p$ gom lại những gì các lũy thừa của một số nguyên tố $p$ cho biết về một phương trình. Trường này đầy đủ, nên các phương pháp của giải tích áp dụng được trong nó: phương pháp Newton, chuỗi lũy thừa, tập compact. Hình học của nó đơn giản hơn hình học của đường thẳng thực, vì một tổng không bao giờ lớn hơn số hạng lớn nhất của nó. Mỗi iđêan nguyên tố của một trường số trở thành một phần tử nguyên tố, và tính phân tích duy nhất lại đúng.

Trường địa phương là một trường thuộc loại này: $\mathbb{Q}_p$, một mở rộng hữu hạn của nó, hoặc một trường các chuỗi lũy thừa trên một trường hữu hạn. Các nhà lý thuyết số nghiên cứu một câu hỏi trước hết trong mọi trường địa phương, rồi hỏi các câu trả lời đó cùng nhau nói lên điều gì. Với các dạng toàn phương, chúng nói lên tất cả. Với các đường cong bậc 3 và bậc 4 thì không, và cuốn sách kết thúc bằng một phương trình cho thấy điều đó.

Khi học xong cuốn sách, bạn có thể:

- tìm mọi giá trị tuyệt đối của một trường, và xấp xỉ tại nhiều chỗ cùng một lúc;
- phân tích một đa thức trên $\mathbb{Q}_p$ bằng bổ đề Hensel và bằng đa giác Newton của nó;
- mô tả nhóm nhân của một trường địa phương, cùng lôgarit và các lũy thừa bậc $m$ trong nhóm đó;
- xác định một mở rộng là không phân nhánh, phân nhánh hiền hay phân nhánh hoang dã, và tìm các nhóm phân nhánh của nó;
- tính biệt thức của một trường số, mỗi lần tại một số nguyên tố;
- cộng và nhân các vectơ Witt, và cho biết chúng mô tả những vành nào;
- làm việc với trường $\mathbb{F}_q(t)$ và các chỗ của nó như với $\mathbb{Q}$ và các số nguyên tố;
- tính ký hiệu Hilbert, và xác định một dạng toàn phương trên $\mathbb{Q}$ có nghiệm hữu tỉ hay không;
- chứng minh định lý Hasse-Minkowski, và chỉ ra nguyên lý của nó dừng lại ở đâu.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất của chương trình sau đại học đã học xong T2 Lý thuyết số đại số và G1 Tôpô. Người lớn tự học ở nhà cũng dùng được sách, vì mỗi bài tập có lời giải hoặc gợi ý. T6 Lý thuyết trường các lớp và A21 Biểu diễn của các nhóm p-adic bắt đầu từ cuốn sách này.

Bạn cần những phần sau của các cuốn sách trước.

- Từ T2: trường $\mathbb{Q}_p$ và các chỗ của một trường số ở Chương 11, và cách một số nguyên tố phân tích trong một mở rộng, cùng iđêan sai phân và phần tử Frobenius, ở Chương 4. Chương 12 của cuốn sách này dùng định lý Dirichlet về số nguyên tố trong cấp số cộng, từ Mục 10.6 của T2.
- Từ G1: các không gian compact và compact địa phương ở Chương 5.
- Từ A7: bao đóng nguyên ở Chương 5, đầy đủ hóa ở Chương 8, và vành định giá rời rạc ở Chương 10.
- Từ A5: trường hữu hạn ở Chương 5, định lý cơ bản của lý thuyết Galois ở Chương 6, mở rộng cyclic ở Chương 8, và các nhóm Galois vô hạn ở Chương 12.
- Từ A2: dạng song tuyến tính và dạng toàn phương ở Chương 10. Từ A6: đại số quaternion ở Chương 13.
- Từ T1: ký hiệu Legendre và luật thuận nghịch bậc hai ở Chương 3 và 4, và tổng của các bình phương ở Chương 6.

Bạn không cần đối đồng điều, độ đo Haar hay lược đồ. Hãy làm bài kiểm tra @sec:t5-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi với các con số. Thường đó là một phép tính trong $\mathbb{Q}_2$, $\mathbb{Q}_3$ hoặc $\mathbb{Q}_5$ có một điều bất ngờ, và chương giải thích điều bất ngờ đó.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Một phát biểu tổng quát được gặp lần đầu qua các con số. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng chương trình viết bằng ngôn ngữ Go. Ví dụ là phép nâng một phân tích nhân tử, đa giác Newton, tổng của các vectơ Witt và cách xác định một dạng toàn phương có nghiệm hay không. Các chương trình nằm trong thư mục `examples/T5` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có phép thác triển giá trị tuyệt đối, bổ đề Krasner, iđêan sai phân và vành các vectơ Witt. Nó không có các nhóm phân nhánh tiếp sau nhóm quán tính, không có ký hiệu Hilbert và không có định lý Hasse-Minkowski, nên nhiều định lý của cuốn sách này vẫn đang chờ một chứng minh hình thức. Mỗi chương có một bài tập trong Lean. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần các công cụ khác hoặc cần cả một cuốn sách riêng. Định lý Hasse-Arf và định lý Ax-Kochen là hai trong số đó. Văn bản đánh dấu từng định lý như vậy và nói nơi tìm chứng minh của nó, và không chứng minh nào của cuốn sách này dùng chúng. Chương 2 và 12 kết thúc bằng một mục có tiêu đề bắt đầu bằng “Liên kết”. Mục đó cho thấy nơi chương gặp một cuốn sách mà bạn không cần ở đây: N6 Độ đo, và T4 Đường cong eliptic. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Hãy tính toán. Một phát biểu về mọi trường địa phương nói điều gì đó về $\mathbb{Q}_2$, và ở đó bạn có thể thử nó bằng bút chì. Hãy đặt ba câu hỏi cho mỗi định lý.

Thứ nhất, nó nói gì về $\mathbb{Q}_p$ với $p$ lẻ, và nói gì khi $p = 2$? Số nguyên tố 2 thường là trường hợp khó, và các ví dụ của cuốn sách này xét trường hợp đó trước tiên.

Thứ hai, nó có đúng cho cả $\mathbb{F}_q((t))$ không? Trường này có đặc số $p$, và phép cộng trong đó không có số nhớ. Nhiều chứng minh giống như trong trường hợp $\mathbb{Q}_p$. Khi một chứng minh khác đi, văn bản nói bước nào không còn đúng, và Chương 10 cho thấy điều gì xảy ra khi đó.

Thứ ba, độ chính xác là bao nhiêu? Máy tính chỉ lưu hữu hạn chữ số. Một định lý tốt cho biết cần bao nhiêu chữ số của dữ liệu đầu vào để xác định câu trả lời. Bổ đề Hensel và bổ đề Krasner thuộc loại này.

Một vài trường trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Bảy mở rộng bậc hai của $\mathbb{Q}_2$. Một trong số đó không phân nhánh, còn sáu mở rộng kia phân nhánh hoang dã.
- Các trường $\mathbb{Q}_p(\zeta)$ với $\zeta$ là một căn của đơn vị cấp $p$, $p^2$, $p^3$, v.v.
- Các trường phân rã của $x^3 - 2$ và $x^3 - 3$ trên $\mathbb{Q}_3$. Nhóm Galois của chúng không abel.
- Trường $\mathbb{F}_2((t))$ và vô số mở rộng bậc hai của nó.

## Ký hiệu

$K$ là trường cơ sở. Trong Chương 1 đến 3, nó có một giá trị tuyệt đối $|x|$. Từ Chương 4 trở đi, $K$ đầy đủ với một định giá rời rạc, trừ khi một mục nói khác, và $L$ là một mở rộng của $K$. Ta viết $v_K$ cho định giá của $K$ có tập giá trị gồm $\mathbb{Z}$ và $\infty$. Vành các số nguyên là $\mathcal{O}_K$, và iđêan tối đại của nó là $\mathfrak{m}_K$. T2 viết $\mathcal{O}_K$ cho vành các số nguyên của một trường số. Chương nào cần cả hai vành sẽ nói rõ ký hiệu này chỉ vành nào.

Một phần tử đơn trị hóa của $K$ là $\pi$, và một phần tử đơn trị hóa của $L$ là $\Pi$. Các trường thặng dư là $k$ và $\ell$, và $q$ là số phần tử của $k$ khi $k$ hữu hạn. Chỉ số phân nhánh là $e$ và bậc thặng dư là $f$. Nhóm các phần tử khả nghịch của $\mathcal{O}_K$ là $U_K$, và $U_K^{(n)}$ là nhóm các phần tử khả nghịch bằng 1 modulo $\pi^n$.

“Trường địa phương” chỉ một trường đầy đủ có định giá rời rạc và trường thặng dư hữu hạn. Nhiều sách tính cả $\mathbb{R}$ và $\mathbb{C}$ vào các trường địa phương. Cuốn sách này gọi chúng là các trường địa phương Archimedes, và nêu tên chúng khi một phát biểu cũng đúng cho chúng.

Với một mở rộng Galois có nhóm $G$, các nhóm phân nhánh là $G_i$ trong cách đánh số dưới và $G^v$ trong cách đánh số trên. Cách đánh số theo cuốn *Local Fields* của Serre: $G_0$ là nhóm quán tính. Iđêan sai phân là $\mathfrak{D}_{L/K}$ và biệt thức là $\mathfrak{d}_{L/K}$, như trong T2.

$\langle a_1, \ldots, a_n \rangle$ là dạng toàn phương $a_1x_1^2 + \cdots + a_nx_n^2$. Ký hiệu Hilbert là $(a, b)$, và $(a, b)_v$ là ký hiệu tại chỗ $v$ của $\mathbb{Q}$, trong đó $v$ là một số nguyên tố hoặc $\infty$. Bất biến Hasse là tích của các ký hiệu $(a_i, a_j)$ trên các cặp $i < j$. Một số sách lấy $i \le j$ và có thể được một dấu khác, nên hãy kiểm tra quy ước trước khi so sánh.

Một tham chiếu như “T2, Mục 11.4” chỉ tới một mục của T2.

## Năm phần

Phần I, Chương 1 đến 4, nghiên cứu một trường đầy đủ. Chương 1 tìm các giá trị tuyệt đối của một trường và chứng minh rằng các giá trị tuyệt đối không tương đương thì độc lập với nhau. Chương 2 lấy bổ sung đầy đủ của một trường và nói những trường nào là trường địa phương. Chương 3 nâng các nghiệm và các phân tích nhân tử từ trường thặng dư. Chương 4 mô tả các phần tử khả nghịch và liệt kê mọi trường địa phương.

Phần II, Chương 5 và 6, chuyển sang các mở rộng hữu hạn. Chương 5 thác triển giá trị tuyệt đối và đọc độ lớn của các nghiệm của một đa thức từ đa giác Newton của nó. Chương 6 tách một mở rộng thành một phần không phân nhánh, một phần phân nhánh hiền và một phần phân nhánh hoang dã.

Phần III, Chương 7 và 8, đo phần phân nhánh hoang dã. Chương 7 trình bày các nhóm phân nhánh và định lý Herbrand. Chương 8 tìm iđêan sai phân từ các nhóm này, và nhờ đó tìm biệt thức của một trường số.

Phần IV, Chương 9 và 10, so sánh đặc số 0 với đặc số $p$. Chương 9 dựng một vành đặc số 0 từ một trường đặc số $p$, bằng các công thức của Witt cho số nhớ. Chương 10 xây dựng số học của $\mathbb{F}_q(t)$.

Phần V, Chương 11 và 12, nói về các dạng toàn phương. Chương 11 phân loại chúng trên một trường địa phương bằng ký hiệu Hilbert. Chương 12 kết hợp mọi chỗ trong chứng minh của cột mốc. Sau đó chương cho thấy những số nào là tổng của ba bình phương, và đưa ra một phương trình bậc 4 mà với nó nguyên lý này không đúng.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến, và chương trình của @fig:t5-chapter-graph kiểm tra điều này theo từng mục.

- Lộ trình ngắn nhất tới cột mốc: Mục 1.1 đến 1.5, 2.1 đến 2.4, 2.6, 3.4, 11.1 đến 11.7 và 12.1 đến 12.6. Lộ trình này đọc Chương 11 chỉ cho trường hợp $\mathbb{Q}_p$, với chứng minh trực tiếp của Mục 11.5 thay cho Mục 7.8.
- Lộ trình tới T6 Lý thuyết trường các lớp: Chương 1 đến 8, và Mục 9.1 đến 9.4, 9.8, 10.1 đến 10.3 và 11.1 đến 11.8.
- Lộ trình tới T14 Lý thuyết Hodge p-adic: Chương 1 đến 9, và Mục 10.7 và 10.8. T14 còn cần T6 và T12.
- Lộ trình tới A21 Biểu diễn của các nhóm p-adic: Chương 1 đến 6.
- Trường hàm: Chương 1 đến 8 và Chương 10.
- Một khóa học một học kỳ gồm hai nửa. Nửa thứ nhất là Mục 1.1 đến 1.8, 2.1 đến 2.8, 3.1 đến 3.6, 4.1 đến 4.8 và 5.1 đến 5.7. Tiếp theo là Mục 6.1 đến 6.5, 11.1 đến 11.7 và 12.1 đến 12.4. Khóa học cũng đọc Chương 11 chỉ cho trường hợp $\mathbb{Q}_p$, và kết thúc bằng cột mốc.
