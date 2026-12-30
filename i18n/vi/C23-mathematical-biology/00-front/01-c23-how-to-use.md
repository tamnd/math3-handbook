---
title: Cách dùng cuốn sách này
source: content/C23-mathematical-biology/00-front/01-c23-how-to-use.md
source_hash: "5d7c167d"
translator: agent
reviewed_by: ""
---

Trong một thị trấn lớn, mỗi người bệnh tiếp xúc và lây cho trung bình hai người khác, chừng nào mọi người khác vẫn còn có thể mắc bệnh. Một người đã khỏi bệnh thì không thể mắc lại. Một người bệnh đến thị trấn. Bao nhiêu người sẽ mắc bệnh? Một phương trình vi phân cho một câu trả lời. Phần $z$ của thị trấn mắc bệnh là nghiệm dương của $z = 1 - e^{-2z}$, khoảng 79.7 phần trăm. Một phép đếm có tính đến ngẫu nhiên cho một câu trả lời khác. Số người mà người bệnh đầu tiên lây cho là ngẫu nhiên. Giả sử mỗi ca bệnh kéo dài một tuần. Khi đó số này có phân phối Poisson với trung bình 2, và bệnh tắt sau một vài ca với xác suất $q = e^{-2(1 - q)}$, khoảng 20.3 phần trăm. Hai con số có tổng bằng 1. Đây có phải là một quy luật của tự nhiên không? Bây giờ, hãy cho độ dài của một ca bệnh là ngẫu nhiên, với phân phối mũ và cùng trung bình. Con số thứ nhất giữ nguyên, còn xác suất $q$ trở thành $1/2$. Vì sao một câu trả lời thay đổi còn câu kia thì không? Và các con số trở thành gì nếu mọi người gặp nhau dọc theo các cạnh của một mạng, hoặc nếu bệnh phải đi từ thị trấn này sang thị trấn khác? Cuốn sách này trả lời các câu hỏi đó. @fig:c23-chapter-graph cho thấy mười hai chương của nó trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:c23-chapter-graph {fig=c23-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách, với tên ngắn, trong các khung của bốn phần. Lộ trình ngắn nhất đến cột mốc nằm trong các Chương 9 và 12 được tô màu. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương mà từ đó có một đường đi theo các mũi tên đến nó. Bảng các lộ trình đọc dưới đây ghi rõ các mục, vì một chương thường chỉ dùng một vài mục của một chương trước. Các Chương 7 và 8 không dùng chương nào khác, và không chương nào khác dùng chúng.
:::

## Vì sao nên đọc

Một mô hình trong cuốn sách này bắt đầu từ một quy tắc cho một cá thể. Một con vật sinh con với một tốc độ nào đó, một người lây bệnh cho một người bên cạnh, một gen được sao chép, một tế bào di chuyển về phía một tín hiệu hóa học. Từ một quy tắc như vậy, bạn viết ra một xích Markov, một phương trình vi phân hoặc một phương trình đạo hàm riêng. Rồi bạn hỏi mô hình làm gì sau một thời gian dài. Quần thể có bị tuyệt chủng không? Nó có ổn định ở một điểm cân bằng hay trên một chu trình không? Nó có tạo thành hoa văn không, và nó có lan rộng không?

Các câu trả lời là các định lý, và cuốn sách chứng minh chúng. Các công cụ đến từ những cuốn sách trước cuốn này: mặt phẳng pha và hàm Lyapunov, định lý Perron-Frobenius, các quá trình phân nhánh và lý thuyết đổi mới, nhân nhiệt và nguyên lý cực đại. Cột mốc của cuốn sách là định lý của Kolmogorov, Petrovsky và Piskunov về phương trình $u_t = Du_{xx} + ru(1 - u)$. Phương trình này mô tả một quần thể tăng với tốc độ $r$ và lan ra bằng khuếch tán. Nó có một sóng với dạng không đổi và tốc độ $c$, đi từ trạng thái 1 đến trạng thái 0, khi và chỉ khi $c \ge 2\sqrt{rD}$. Sau đó, định lý Aronson-Weinberger nói rằng một quần thể xuất phát trong một miền bị chặn lan ra với tốc độ $2\sqrt{rD}$.

Khi đọc xong cuốn sách, bạn có thể:

- tìm các điểm cân bằng của một mô hình cho một loài, nói điểm nào trong số đó hút, và chỉ ra mức khai thác làm quần thể sụp đổ;
- quyết định kết quả của một cuộc cạnh tranh giữa hai loài, và chứng minh tính ổn định toàn cục bằng một hàm Lyapunov hoặc một hàm Dulac;
- tính tốc độ tăng trưởng, phân bố tuổi ổn định và giá trị sinh sản của một quần thể có cấu trúc;
- tính số sinh sản cơ bản $R_0$ bằng ma trận thế hệ kế tiếp, và nói nó quyết định điều gì và không quyết định điều gì;
- tính quy mô cuối cùng của một dịch bệnh, trong giới hạn và với phân phối chính xác của nó trong một thị trấn nhỏ;
- suy ra một phương trình vi phân từ một xích Markov, và chứng minh giới hạn;
- giải thích vì sao một người bệnh thường không gây ra dịch bệnh nào, và vì sao một mạng làm thay đổi ngưỡng;
- theo dõi một gen dưới tác động của chọn lọc, phiêu bạt di truyền và đột biến;
- giải thích một xung, một ngưỡng và một nhịp bằng mặt phẳng pha của FitzHugh và Nagumo;
- tính kích thước tới hạn của một môi trường sống;
- quyết định xem khuếch tán có làm một trạng thái đồng đều mất ổn định không, và tính bước sóng của hoa văn;
- chứng minh rằng các tế bào hút nhau sụp đổ trong thời gian hữu hạn nếu khối lượng của chúng lớn hơn một số tới hạn;
- chứng minh một quần thể có sóng lan dạng bậc với những tốc độ nào, và nó lan ra với tốc độ nào.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên sau đại học đã học xong N9 Phương trình đạo hàm riêng, N10 Hệ động lực và P4 Quá trình ngẫu nhiên. Nó cũng dành cho người lớn tự học. Nó không đòi hỏi kiến thức sinh học, và mỗi chương giải thích các từ sinh học mà nó dùng. C36 Toán học của sự tiến hóa bắt đầu từ cuốn sách này.

N4 Phương trình vi phân thường đứng sau N9 và N10, và bạn cần nó trong cả bốn phần. Các chỗ được dùng nhiều nhất là Mục 1.5 về đường pha, các Mục 3.2 và 3.4 về sự tồn tại và sự bùng nổ, và Mục 4.1 về bất đẳng thức Grönwall. Bạn cũng cần các Chương 9 đến 12 về tuyến tính hóa, hàm Lyapunov, mặt phẳng pha và định lý Poincaré-Bendixson. Phần IV dùng các bài toán trị riêng của Chương 8 của N4.

Bạn chỉ cần N10 cho một vài mục. Mục 1.6 của cuốn sách này dùng rẽ nhánh nhân đôi chu kỳ trong Mục 5.5 của N10. Mục 8.4 dùng rẽ nhánh Hopf trong Mục 5.4. Mục 8.7 dùng các rẽ nhánh toàn cục trong Mục 5.7 và số quay trong Mục 6.2.

Bạn cần P4 cho Phần II và cho Chương 7. Từ P4 bạn cần các xích thời gian liên tục trong các Mục 6.2 đến 6.4 và các quá trình phân nhánh trong Chương 8. Mục 1.8 cũng dùng các xích này. Các Mục 3.6 và 4.4 dùng định lý đổi mới trong Mục 7.4 của P4. Mục 5.5 dùng cầu Brown như một giới hạn trong Mục 13.5, và Mục 12.4 cần chuyển động Brown.

Bạn cần N9 cho Phần IV. Phương trình nhiệt nằm trong Chương 5 của N9: công thức nghiệm trong Mục 5.2, nguyên lý Duhamel trong Mục 5.3, và các nguyên lý cực đại trong các Mục 5.5 và 5.6. Mục 3.6 của cuốn sách này bắt đầu từ quần thể có tuổi trong Mục 2.6 của N9.

Một số định lý đến từ các cuốn sách đứng sau các cuốn này. Từ A2 bạn cần định lý Perron-Frobenius trong Mục 13.6, cho các Chương 3 và 4. Từ N3 bạn cần các ánh xạ co trong Mục 8.1, các tập compact các hàm trong Mục 10.3 và định lý hàm ẩn trong Mục 11.7. Từ N6 bạn cần bất đẳng thức Young cho tích chập trong Mục 8.6, và từ N7 bạn cần phép tách các tập lồi trong Mục 4.6. Từ N8 bạn cần các không gian Sobolev trong Mục 8.7. Từ P1 và P3 bạn cần luật mạnh số lớn và định lý giới hạn trung tâm. Văn bản nhắc lại mỗi định lý này ở chỗ dùng đến nó.

Bạn không cần tất cả những điều này ngay từ đầu. Các Chương 1 và 2 chủ yếu dùng N4. Hãy làm bài kiểm tra @sec:c23-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án ghi tên mục của một cuốn sách trước dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình, và một câu hỏi mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mục đầu tiên của một chương là một quan sát với các con số: một cuộc điều tra dân số, một loài bọ, một thị trấn có dịch bệnh, một loài vật lan ra khắp một đất nước. Nó nói các con số đến từ đâu, hoặc nói rằng chúng được bịa ra. Các mục khác dựng mô hình, phát biểu các định lý với chứng minh đầy đủ, và đưa ra các ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó.
5. Chương trình. Mỗi chương có một chương trình nhỏ viết bằng ngôn ngữ Go, và các con số trong các ví dụ đến từ nó. Các chương trình nằm trong thư mục `examples/C23` của mã nguồn cuốn sách, với các phép thử kiểm tra các con số.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và Mathlib là thư viện của nó. Một khung có tên “Trong Lean” cho tên trong Lean của phát biểu ở phía trên nó, và bạn có thể bỏ qua khung này. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt với bảng các ký hiệu.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, và nhiều bài lấy từ các bài báo. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một định lý mà cuốn sách đưa ra không kèm chứng minh thì có chữ “chỉ phát biểu” bên cạnh, cùng với nguồn của nó. Ở chỗ đó, văn bản nói rằng định lý không được chứng minh ở đây, và không định lý nào có chứng minh đầy đủ dựa vào nó. Khi văn bản nói rằng một câu hỏi còn mở, nó ghi ngày của lời khẳng định này. Nó đối xử như vậy với một tuyên bố trong một bản thảo chưa được bình duyệt, kèm theo ngày.

## Mô hình và dữ liệu

Một mô hình không phải là một quy luật của tự nhiên. Mỗi mô hình bỏ qua một số điều, và văn bản liệt kê chúng. Nó nói “mô hình dự đoán”, và không nói rằng một quần thể buộc phải làm như vậy. Một đường cong đi sát một số dữ liệu không chứng minh mô hình đứng sau nó. Mục 1.1 cho thấy điều này với các cuộc điều tra dân số của Hoa Kỳ. Một đường cong đi qua ba số đếm thì gần với số đếm thứ tư, và về sau nó lệch rất xa.

Các con số về người thật, động vật thật và tế bào thật đến từ một nguồn mà văn bản ghi tên. Khi một con số được bịa ra cho một ví dụ, văn bản nói rõ như vậy. Các chương về bệnh mô tả toán học, và chúng không đưa ra lời khuyên y tế nào.

## Cách đọc

Các chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy tự tìm ý tưởng trong vài phút. Sau khi đọc xong, hãy gấp sách lại và viết lại chứng minh bằng lời của bạn.

Với mỗi định lý, hãy hỏi nó đúng với những điểm xuất phát nào. Một định lý về một quần thể thường cần một điểm xuất phát dương ở mọi thành phần. Tiếp theo, hãy hỏi điều gì xảy ra ở ranh giới giữa hai trường hợp, chẳng hạn tại $R_0 = 1$. Hãy hỏi thêm định lý nói về một quỹ đạo của một quá trình ngẫu nhiên, về trung bình của nó, hay về một giới hạn cho các quần thể lớn. Ba điều này có thể nói những chuyện khác nhau.

Hãy tính toán trước khi đọc một định lý tổng quát. Các ví dụ sau trở lại trong nhiều chương.

- Phương trình logistic $x' = rx(1 - x)$. Nó là mô hình đầu tiên của Chương 1, và Chương 12 cho nó lan ra trong không gian.
- Một dòng các cá thể phân đôi với tốc độ $\lambda$ và chết với tốc độ $\mu$. Cỡ trung bình của nó tăng khi $\lambda > \mu$, và dòng vẫn có thể bị tuyệt chủng.
- Hai loài cạnh tranh với $x' = x(1 - x - ay)$ và $y' = \rho y(1 - y - bx)$. Bốn trường hợp của $a$ và $b$ cho ba loại kết quả.
- Mô hình SIR với $R_0 = 2$, thị trấn ở đầu trang này.
- Ma trận với các hàng $(1, 2)$ và $(1, 0)$. Trị riêng lớn nhất của nó là 2, và mỗi điểm xuất phát dương quên phân bố tuổi của mình.
- Một dải đất có bề rộng $L$ với vùng ngoài không sống được. Một quần thể với tốc độ tăng trưởng $r$ và hằng số khuếch tán $D$ chỉ sống được ở đó nếu $L > \pi\sqrt{D/r}$.
- Một sóng có dạng $u(t, x) = U(x - ct)$. Hãy thay nó vào một phương trình đạo hàm riêng, và chỉ còn lại một phương trình vi phân thường cho $U$.

Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong các ví dụ này. Hãy chạy chương trình của chương sau khi bạn đã tự tính bằng tay một trường hợp nhỏ.

## Ký hiệu

$N$ là một cỡ quần thể, $K$ là sức chứa của môi trường và $r$ là một tốc độ tăng trưởng. $S$, $I$ và $R$ là những người nhạy cảm, đang lây nhiễm và đã loại khỏi quá trình lây, tính bằng số người hoặc bằng tỉ lệ, và văn bản nói rõ cách nào. $R_0$ là số sinh sản cơ bản. Với một ma trận vuông $A$, số $\rho(A)$ là bán kính phổ của nó, và $s(A)$ là phần thực lớn nhất của các trị riêng của nó. $\Phi_t$ là nhân nhiệt $\Phi_t(x) = (4\pi Dt)^{-n/2}e^{-\lvert x \rvert^2/(4Dt)}$. N9 viết $K_t$ cho trường hợp $D = 1$. Một sóng lan dạng bậc với tốc độ $c$ được viết là $U(\xi)$ với $\xi = x - ct$.

Một số chữ cái có nghĩa khác nhau trong các chương khác nhau. Chữ $\lambda$ là hệ số tăng trưởng qua mỗi bước trong Chương 3, tốc độ lây nhiễm trong Chương 5, và một trị riêng trong các Chương 8 đến 10. Trong Chương 3, $w$ là phân bố ổn định và $v$ là giá trị sinh sản. Trong Chương 8, $v$ là một điện áp và $w$ là sự hồi phục của tế bào. Trong Chương 7, $s$ là một hệ số chọn lọc. Trong Chương 11, $c$ là một nồng độ và $M$ là một khối lượng. Bảng các ký hiệu ở cuối mỗi chương cho biết nghĩa ở chương đó.

Từ “độ thích nghi” chỉ một con số trong một mô hình. Nó không phải là lời phán xét về một con vật hay một con người.

## Bốn phần

Phần I, các Chương 1 đến 3, nói về các quần thể không có không gian. Chương 1 có một con số cho một loài: tăng trưởng, khai thác, các đợt bùng phát, các mùa, các thế hệ, các độ trễ và sự ngẫu nhiên. Chương 2 có nhiều loài cạnh tranh nhau hoặc ăn thịt nhau. Chương 3 chia một quần thể theo tuổi hoặc giai đoạn, rồi tìm tốc độ tăng trưởng của nó, phân bố ổn định của nó và giá trị của mỗi lớp cho tương lai.

Phần II, các Chương 4 đến 6, nói về các dịch bệnh. Chương 4 là mô hình SIR với ngưỡng và quy mô cuối cùng của nó. Chương 5 thay phương trình bằng một quá trình ngẫu nhiên và chứng minh khi nào hai cách cho cùng kết quả. Chương 6 đặt mọi người lên các đỉnh của một mạng.

Phần III, các Chương 7 và 8, có hai chủ đề đứng độc lập. Chương 7 theo dõi tần số của một gen dưới tác động của chọn lọc, đột biến và ngẫu nhiên. Chương 8 giải thích một tế bào thần kinh phát xung thế nào, bằng một hệ bốn phương trình rồi bằng một hệ hai phương trình.

Phần IV, các Chương 9 đến 12, thêm không gian vào. Chương 9 xây dựng lý thuyết các phương trình phản ứng-khuếch tán và tìm môi trường sống nhỏ nhất mà một quần thể có thể sống trong đó. Chương 10 cho thấy khuếch tán có thể tạo ra một hoa văn thế nào. Chương 11 nói về các tế bào di chuyển về phía một tín hiệu do chính chúng tạo ra. Chương 12 nói về các sóng lan, và nó chứng minh cột mốc.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng. Mục đầu tiên của một chương là một trường hợp nhỏ, và không mục nào khác dùng nó. Các lộ trình bỏ qua mục đó, nhưng hãy đọc nó khi bạn đến một chương mới.

| Lộ trình | Các mục |
| --- | --- |
| Lộ trình ngắn nhất đến cột mốc | 9.3 đến 9.5, 12.2 và 12.3 |
| Một khóa học một học kỳ | 1.2 đến 1.4, 1.6, 1.8, 2.2, 2.3, 2.5 đến 2.7, 3.2 đến 3.5, 4.2, 4.5, 4.6, 4.8, 5.2, 5.4, 5.6, 7.2, 7.3, 7.5, 7.6, 9.3 đến 9.5, 10.2, 10.3, 12.2 và 12.3 |
| Phương trình vi phân và ma trận, không có xác suất và không có phương trình đạo hàm riêng | 1.2 đến 1.7, 2.2 đến 2.8, 3.2 đến 3.5, 3.7, 4.2, 4.5 đến 4.7, 7.2 đến 7.4, 8.2 đến 8.7, 10.2, 10.3, 12.2 và 12.6 đến 12.8 |
| Dịch bệnh | 3.2 đến 3.4, 4.2 đến 4.8, 5.2 đến 5.7, 6.2 đến 6.8 và 12.8 |
| Sinh thái học | 1.2 đến 1.8, 2.2 đến 2.8, 3.2 đến 3.8 và 9.2 đến 9.7 |
| Gen | 7.2 đến 7.8, 9.3 đến 9.5 và 12.2 đến 12.5 |
| Nơron | 8.2 đến 8.8 |
| Hoa văn và chuyển động trong không gian | 9.2 đến 9.7, 10.2 đến 10.7, 11.2 đến 11.8 và 12.2 đến 12.7 |
