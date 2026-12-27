---
title: Cách dùng cuốn sách này
source: content/T1-elementary-number-theory/00-front/01-t1-how-to-use.md
source_hash: "f43c746e"
translator: agent
reviewed_by: ""
---

Số nguyên tố 13 bằng $2^2 + 3^2$, còn số nguyên tố 7 không là tổng của hai bình phương. Phương trình đồng dư $x^2 \equiv 2 \pmod{7}$ có các nghiệm $x \equiv 3$ và $x \equiv 4$, còn $x^2 \equiv 3 \pmod{7}$ không có nghiệm nào. Phương trình $x^2 - 61y^2 = 1$ có một nghiệm nguyên dương, và nghiệm nhỏ nhất có $x = 1766319049$. Một máy tính quyết định trong một phần nhỏ của một giây rằng một số có 600 chữ số là số nguyên tố, nhưng không có phương pháp nào đã biết tìm được các thừa số của một tích của hai số nguyên tố như vậy. Cuốn sách này giải thích từng sự kiện đó. Định lý trung tâm của sách là luật thuận nghịch bậc hai, và sách chứng minh nó theo hai cách. @fig:t1-chapter-graph cho thấy sáu phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:t1-chapter-graph {fig=t1-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong sáu phần, với tiêu đề ngắn. Mọi phần đều dùng Phần I, nên Phần I được vẽ như một dải nằm dưới các phần khác. Phần VI dùng mọi phần khác, nên nó được vẽ như một dải nằm trên chúng. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Phần II được Phần III và V dùng, và Phần III được Phần IV và V dùng.
:::

## Vì sao nên đọc

F1 Chứng minh dạy tính chia hết, số nguyên tố, đồng dư, các định lý Fermat và Euler, định lý phần dư Trung Hoa và RSA. Cuốn sách này đặt ra các câu hỏi tiếp theo. Những số nguyên tố nào là tổng của hai bình phương? Khi nào $x^2 \equiv a \pmod{p}$ có nghiệm, và làm sao tìm được nghiệm đó? Những phương trình nào có nghiệm nguyên, và làm sao chứng minh rằng một phương trình không có nghiệm nào? Có bao nhiêu số nguyên tố không vượt quá $x$? Một máy tính kiểm tra tính nguyên tố của một số có hàng trăm chữ số như thế nào? Các câu trả lời chỉ dùng các số nguyên, nhưng chúng nằm trong số những kết quả sâu sắc nhất và lâu đời nhất của toán học. Cuốn sách chỉ cần F1, nên một học sinh giỏi năm cuối trung học phổ thông có thể đọc được. Chương cuối của sách tập hợp các phương pháp của lý thuyết số mà các bài toán olympic dùng đến.

Học xong cuốn sách, bạn có thể:

- tính toán trong $\mathbb{Z}/n\mathbb{Z}$: giải phương trình đồng dư bậc nhất và phương trình đồng dư đa thức, nâng một nghiệm modulo $p$ thành một nghiệm modulo $p^k$, và tách một bài toán modulo $n$ thành các bài toán modulo lũy thừa của số nguyên tố;
- tính cấp của một phần tử khả nghịch modulo $n$, tìm căn nguyên thủy, và nói được những môđun nào có căn nguyên thủy;
- quyết định $x^2 \equiv a \pmod{p}$ có nghiệm hay không bằng ký hiệu Legendre, ký hiệu Jacobi và luật thuận nghịch bậc hai, và tìm nghiệm đó;
- chứng minh luật thuận nghịch bậc hai theo hai cách: bằng bổ đề Gauss cùng một phép đếm điểm nguyên, và bằng tổng Gauss;
- làm việc với hàm nhân tính, tích chập Dirichlet và công thức nghịch đảo Möbius, và ước lượng tổng của các hàm số học;
- nói được những số nào là tổng của hai bình phương và theo bao nhiêu cách, và chứng minh rằng mọi số nguyên dương là tổng của bốn bình phương;
- tính liên phân số và các phân số hội tụ của nó, và dùng chúng cho xấp xỉ tốt nhất và cho phương trình Pell;
- giải phương trình Diophantus bằng phân tích thành nhân tử, bằng đồng dư và bằng phương pháp xuống thang vô hạn;
- chứng minh các cận Chebyshev cho số các số nguyên tố không vượt quá $x$, và định đề Bertrand;
- kiểm tra tính nguyên tố của một số nguyên có hàng trăm chữ số, phân tích các số nhỏ ra thừa số, và giải thích vì sao RSA hoạt động và điều gì có thể phá được nó;
- dùng cấp, bổ đề nâng lũy thừa, bước nhảy Vi-ét và định lý Zsigmondy cho các bài toán olympic.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong F1 Chứng minh. Sách cũng dành cho các học sinh trung học giỏi chuẩn bị cho các kỳ thi olympic toán, và cho người lớn muốn học phần lý thuyết số mà mật mã học và phần còn lại của toán học dùng đến. Đây là cuốn sách đầu tiên của kệ sách lý thuyết số. T2 Lý thuyết số đại số, T3 Lý thuyết số giải tích và T4 Đường cong elliptic bắt đầu từ nó.

Bạn cần F1, nhất là Chương 8 và 9: tính chia hết, thuật toán Euclid và đẳng thức Bézout, số nguyên tố và tính duy nhất của phân tích ra thừa số nguyên tố, đồng dư, các định lý Fermat và Euler, định lý phần dư Trung Hoa và RSA. Từ F1 bạn cũng cần các chứng minh bằng phản chứng của Chương 3, các quan hệ tương đương của Chương 6, quy nạp và hệ số nhị thức từ Chương 7, và nguyên lý chuồng bồ câu của Chương 10. Từ chương trình phổ thông bạn cần phương trình bậc hai và hệ thức Vi-ét (S15), và các căn của đơn vị trong mặt phẳng phức (S23, Chương 10). Nhiều người đọc cũng đã đọc D1 Toán rời rạc, N1 Giải tích và A3 Nhóm. Cuốn sách này không cần đến chúng, nhưng có nói chỗ nào chúng gặp nhau. Hãy làm bài kiểm tra @sec:t1-are-you-ready trước. Bài này mất khoảng 40 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một bảng hay một phép tính nhỏ mà bạn làm được bằng tay, rồi đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Nhiều mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/T1` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng tính lũy thừa và nghịch đảo modulo $n$, căn nguyên thủy, căn bậc hai modulo $p$, ký hiệu Legendre và ký hiệu Jacobi, các hàm số học, liên phân số, nghiệm của phương trình Pell, và chúng kiểm tra tính nguyên tố của các số và phân tích chúng ra thừa số.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Nhiều định lý của sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh, trong thư viện Lean của bộ sách. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Lý thuyết số là một môn học thực nghiệm. Trước khi đọc một định lý, hãy tính toán: liệt kê các bình phương modulo 13, cấp của các phần tử khả nghịch modulo 11, liên phân số của $\sqrt{7}$. Phần lớn các định lý của cuốn sách này đã được tìm ra từ những bảng như vậy, và một bảng thường cho thấy ý tưởng của một chứng minh. Một máy tính có ích cho các bảng lớn, và các chương trình Go của cuốn sách lập được phần lớn các bảng đó. Hãy làm các bảng nhỏ bằng tay trước.

## Ký hiệu

Cuốn sách viết $\mathbb{Z}/n\mathbb{Z}$ cho các số nguyên modulo $n$, và $(\mathbb{Z}/n\mathbb{Z})^\times$ cho các phần tử khả nghịch của nó, tức là các lớp có nghịch đảo. F1 viết $\mathbb{Z}_n$ cho cùng tập đó, và A3 viết $U(n)$ cho các phần tử khả nghịch. Các cuốn sách lý thuyết số về sau dùng $\mathbb{Z}_p$ cho một đối tượng khác, các số nguyên $p$-adic, nên cuốn sách này không dùng $\mathbb{Z}_n$. Cấp của $a$ modulo $n$ là $\operatorname{ord}_n(a)$. Ký hiệu Legendre $\left(\frac{a}{p}\right)$ bằng $1$ khi $a$ là một bình phương khác không modulo $p$, bằng $-1$ khi nó không là bình phương, và bằng $0$ khi $p$ chia hết $a$. Số mũ của số nguyên tố $p$ trong $n$ là $v_p(n)$. Chương 5 dùng $\tau(n)$ cho số các ước của $n$, $\sigma(n)$ cho tổng của chúng, và $\mu(n)$ cho hàm Möbius; một số sách viết $d(n)$ thay cho $\tau(n)$. Chương 10 dùng $\pi(x)$ cho số các số nguyên tố không vượt quá $x$, và $\log x$ cho lôgarit tự nhiên. Một tham chiếu như “F1, Mục 9.5” chỉ đến một mục của F1.

## Sáu phần

Phần I, Chương 1 và 2, nghiên cứu các số nguyên modulo $n$: phương trình đồng dư bậc nhất và phương trình đồng dư đa thức, các phần tử khả nghịch, định lý phần dư Trung Hoa nhìn như một ánh xạ, và phép nâng lên lũy thừa của số nguyên tố. Sau đó phần này nghiên cứu cấp của các phần tử khả nghịch và căn nguyên thủy. Phần II, Chương 3 và 4, hỏi những số nào là bình phương modulo một số nguyên tố. Phần này định nghĩa ký hiệu Legendre và chứng minh luật thuận nghịch bậc hai, cột mốc của cuốn sách, theo hai cách. Phần III, Chương 5 và 6, nghiên cứu các hàm như số các ước và tổng các ước của $n$, cùng tích chập Dirichlet và công thức nghịch đảo Möbius. Sau đó phần này quyết định những số nào là tổng của hai và của bốn bình phương. Phần IV, Chương 7 đến 9, xấp xỉ các số thực bằng phân số nhờ liên phân số, dùng liên phân số để giải phương trình Pell, và giải các phương trình Diophantus khác bằng phân tích thành nhân tử, đồng dư và phương pháp xuống thang. Phần V, Chương 10 và 11, đếm số nguyên tố bằng các cận Chebyshev và định đề Bertrand, nhìn sơ qua số nguyên tố trong cấp số cộng, và kiểm tra tính nguyên tố của các số và phân tích chúng ra thừa số. Phần VI, Chương 12, tập hợp các phương pháp của cuốn sách mà các bài toán olympic dùng đến.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách về sau.

- Lộ trình lõi, cho một học kỳ: Chương 1 đến 5, Mục 6.1 đến 6.3, Mục 7.1 đến 7.4, và Chương 8.
- Lộ trình olympic: Chương 1 đến 3, Mục 4.1, Mục 6.1 đến 6.3, Chương 9 và Chương 12.
- Lộ trình tính toán và mật mã: Chương 1 và 2, Mục 3.1, 3.2 và 3.4, Mục 4.6 và Chương 11, với các chương trình Go.
- Lộ trình tới T2 Lý thuyết số đại số và T4 Đường cong elliptic: Chương 1 đến 4 và Chương 6 đến 9.
- Lộ trình tới T3 Lý thuyết số giải tích: Chương 1 và 2, Chương 5 và Chương 10.
