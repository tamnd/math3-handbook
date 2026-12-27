---
title: Cách dùng cuốn sách này
source: content/N5-complex-analysis/00-front/01-n5-how-to-use.md
source_hash: "581dd8cc"
translator: agent
reviewed_by: ""
---

Hàm thực $1/(1 + x^2)$ trơn trên cả đường thẳng, nhưng chuỗi Taylor của nó quanh 0 chỉ hội tụ khi $|x| < 1$. Không có gì trên đường thẳng thực giải thích được điều này. Trong mặt phẳng phức thì lý do rất rõ: hàm này có cực điểm tại $i$ và $-i$, cách 0 một khoảng bằng 1. Cuốn sách này nghiên cứu các hàm của một biến phức có đạo hàm. Điều kiện duy nhất đó cho ta nhiều hơn hẳn so với các hàm thực. Một hàm có một đạo hàm phức thì có đạo hàm mọi cấp và bằng tổng chuỗi Taylor của nó. Các giá trị của nó bên trong một đường tròn suy ra được từ các giá trị trên đường tròn. Tích phân dọc các đường cong đóng tính được từ một vài số tại các điểm cô lập, và chúng cho ta các tích phân thực và tổng của các chuỗi mà N1 Giải tích không tính được. @fig:n5-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:n5-chapter-graph {fig=n5-front-chapter-graph width=0.85}
Mười ba chương của cuốn sách này trong bốn phần. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Một mũi tên suy ra được từ một chuỗi hai mũi tên thì không được vẽ. Vì vậy mỗi phần cũng dùng mọi phần đứng trước nó.
:::

## Vì sao nên đọc

Giải tích phức là một công cụ cho phần còn lại của toán học và cho vật lý. Định lý thặng dư tính được các tích phân như $\int_0^\infty \frac{\sin x}{x} \, dx$ và các tổng như $\sum_{n \ge 1} 1/n^2$. Nguyên lý acgumen đếm các không điểm của một hàm bên trong một đường cong, và các kỹ sư dùng nó để quyết định một hệ thống có ổn định hay không. Các hàm điều hòa là phần thực của các hàm chỉnh hình, nên nhiệt độ dừng và các thế của mặt phẳng đến từ các hàm phức. Các ánh xạ bảo giác mang các bài toán này từ miền này sang miền khác. Hàm gamma và hàm zeta của lý thuyết số sống trong mặt phẳng phức, và các hàm eliptic tham số hóa các đường cong bậc ba cũng vậy.

Khi học xong cuốn sách, bạn có thể:

- tính toán với số phức, chuỗi lũy thừa, hàm mũ, lôgarit và lũy thừa phức, và chọn một nhánh của lôgarit trên một miền;
- tích phân dọc các đường cong, và chứng minh định lý Cauchy và công thức tích phân Cauchy cùng các hệ quả của chúng: định lý Liouville, định lý đồng nhất và nguyên lý môđun cực đại;
- khai triển một hàm thành chuỗi Laurent, phân loại các điểm kỳ dị cô lập của nó, và tính thặng dư;
- tính các tích phân thực và tổng của các chuỗi bằng định lý thặng dư, và đếm không điểm bằng nguyên lý acgumen và định lý Rouché;
- giải bài toán Dirichlet trong đĩa bằng tích phân Poisson, và chuyển nó sang các miền khác bằng ánh xạ bảo giác;
- làm việc với các phép biến đổi Möbius và bổ đề Schwarz, và chứng minh định lý ánh xạ Riemann, cột mốc của cuốn sách;
- xây dựng các hàm nguyên có các không điểm cho trước và các hàm phân hình có các cực điểm cho trước, và thác triển các hàm dọc các đường;
- chứng minh các sự kiện chính về hàm gamma, hàm zeta và hàm eliptic Weierstrass.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong N3 Giải tích thực và N2 Giải tích nhiều biến. Nó cũng dành cho những người lớn tự học và muốn có phần giải tích phức mà phần còn lại của toán học dùng đến. N8 Giải tích Fourier, G6 Mặt Riemann, T3 Lý thuyết số giải tích và T4 Đường cong eliptic bắt đầu từ cuốn sách này.

Bạn cần toàn bộ N3: không gian mêtric, tập compact và tập liên thông, hội tụ đều và định lý Arzelà-Ascoli. Từ N2 bạn cần ma trận Jacobi (Chương 4), toán tử Laplace và hàm điều hòa (Chương 6), tích phân đường và số vòng quấn (Chương 12), và định lý Green (Chương 13). Từ N1 bạn cần chuỗi và chuỗi lũy thừa (Chương 4 và 15), tích phân suy rộng và hàm gamma (Chương 12), và các hàm sơ cấp (Chương 16). Bạn không cần biết trước số phức: Chương 1 xây dựng chúng từ các cặp số thực. Hãy làm bài kiểm tra @sec:n5-are-you-ready trước. Bài này mất khoảng 45 phút. Mỗi đáp án nêu tên mục của N1, N2 hoặc N3 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và F1 dạy cách đọc nó, bắt đầu từ Mục 1.6.
5. Thuật toán. Một số mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/N5` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Một số bài tập yêu cầu một phép tính bằng chương trình, và một số yêu cầu một chứng minh trong Lean. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy vẽ hình. Một hàm phức biến một miền của mặt phẳng này thành một miền của mặt phẳng khác, nên bạn không vẽ được đồ thị của nó. Thay vào đó, hãy vẽ ảnh của một lưới các đường thẳng, hoặc các đường cong trên đó phần thực hay phần ảo không đổi. Phần lớn các chương mở đầu bằng một hình như vậy. Một hình vuông nhỏ gần một điểm mà tại đó đạo hàm khác không biến thành một hình vuông nhỏ bị xoay và co giãn. Hãy luôn nhớ hình ảnh đó: nó là ý nghĩa của đạo hàm phức.

Hãy tính thặng dư và tích phân bằng tay cho đến khi các bước trở nên quen thuộc. Sau đó hãy kiểm tra đáp số bằng các chương trình Go của cuốn sách, các chương trình này tính tích phân chu tuyến bằng công thức hình thang và đếm không điểm dọc một đường cong.

## Ký hiệu

Một số phức là $z = x + iy$ với $x$ và $y$ thực, và $\bar z = x - iy$ là số phức liên hợp của nó. Môđun là $|z|$, tập các acgumen của nó là $\arg z$, và $\operatorname{Arg} z$ trong $(-\pi, \pi]$ là acgumen chính. Đĩa mở có tâm $a$ và bán kính $r$ là $D(a, r)$, và $\mathbb{D} = D(0, 1)$ là đĩa đơn vị. Mặt phẳng mở rộng là $\hat{\mathbb{C}} = \mathbb{C} \cup \{\infty\}$. Với một đường cong $\gamma$, tích phân của $f$ dọc $\gamma$ là $\int_\gamma f(z) \, dz$, và $n(\gamma, a)$ là chỉ số của $\gamma$ quanh điểm $a$. Thặng dư của $f$ tại $a$ là $\operatorname{Res}(f, a)$. Với một tập mở $U$, tập $H(U)$ gồm các hàm chỉnh hình trên $U$. Hàm eliptic Weierstrass của một dàn $\Lambda$ là $\wp$. Một tham chiếu như “N3, Định lý 10.3” chỉ đến một phát biểu được đánh số trong N3.

## Bốn phần

Phần I, Chương 1 đến 4, đặt nền móng. Phần này xây dựng số phức, định nghĩa đạo hàm phức, và chứng tỏ rằng chuỗi lũy thừa là chỉnh hình. Sau đó nó tích phân dọc các đường cong và chứng minh định lý Cauchy và công thức tích phân Cauchy. Mọi chương sau đều dùng Phần I. Phần II, Chương 5 đến 7, nghiên cứu các điểm kỳ dị cô lập. Phần này khai triển các hàm thành chuỗi Laurent, chứng minh định lý thặng dư, và dùng nó để tính các tích phân thực, tính tổng các chuỗi và đếm không điểm. Phần III, Chương 8 đến 10, nghiên cứu hình học của các ánh xạ chỉnh hình. Phần này giải bài toán Dirichlet trong đĩa, nghiên cứu các phép biến đổi Möbius và các ánh xạ bảo giác khác, và chứng minh định lý ánh xạ Riemann bằng các họ chuẩn tắc. Phần IV, Chương 11 đến 13, nghiên cứu các hàm trên toàn mặt phẳng: hàm nguyên dưới dạng tích vô hạn, thác triển giải tích, hàm gamma và hàm zeta, và các hàm eliptic.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Chương 1 đến 6 là phần lõi, và mọi lộ trình đều bắt đầu từ chúng. Các lộ trình dưới đây thêm các chương cho cuốn sách mà bạn đọc tiếp theo.

- Tới định lý ánh xạ Riemann: phần lõi, rồi Chương 7, 9 và 10. Mục 9.9 còn dùng Chương 8, và bạn có thể bỏ qua mục đó.
- Cho vật lý và kỹ thuật: phần lõi, rồi Chương 8 và 9.
- Tới T3 Lý thuyết số giải tích và T4 Đường cong eliptic: phần lõi, rồi Chương 11, 12 và 13. Chương 12 còn dùng Mục 8.6, và Chương 13 dùng Mục 9.1 và 9.2.
- Tới G6 Mặt Riemann: phần lõi, rồi Chương 7 đến 13.
- Một khóa học một học kỳ: Chương 1 đến 7, 9 và 10.
