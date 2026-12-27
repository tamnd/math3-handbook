---
title: "Cách dùng cuốn sách này"
source: content/P5-information-theory/00-front/01-p5-how-to-use.md
source_hash: "33204f84"
translator: agent
reviewed_by: ""
---

Một đường truyền chở các bit, hết bit này đến bit khác, và với xác suất 0.1 nó đổi mỗi bit thành bit kia. Bạn muốn gửi một trang gồm 10,000 bit, và muốn cả trang đến nơi nguyên vẹn với xác suất ít nhất 0.99. Ý tưởng đầu tiên là lặp lại. Hãy gửi mỗi bit ba lần, và để bên nhận lấy giá trị chiếm đa số. Khi đó một bit bị sai với xác suất 0.028, nên vẫn còn khoảng 280 bit của trang bị sai. Với 23 bản sao của mỗi bit thì trang đủ an toàn, còn với 21 bản sao thì chưa. Cái giá phải trả là 230,000 lần dùng đường truyền.

Có vẻ như muốn sai số nhỏ hơn thì mỗi bit luôn tốn nhiều lần dùng hơn, và tốn mãi không thôi. Năm 1948 Claude Shannon chứng minh rằng điều đó sai. Đường truyền có một con số gọi là dung lượng, ở đây là 0.531 bit cho mỗi lần dùng. Với mỗi tốc độ nhỏ hơn dung lượng, có những mã với sai số nhỏ tùy ý, miễn là trang đủ dài. Với mọi tốc độ lớn hơn dung lượng, sai số không thể nhỏ. Với trang gồm 10,000 bit, có một mã dùng đường truyền 19,500 lần. Bên nhận của mã này nhận đúng cả trang với xác suất ít nhất 0.99.

Đây là định lý mã hóa kênh, cột mốc của cuốn sách. Chứng minh của định lý này có một điểm mới: nó không dựng ra một mã nào. Nó lấy một mã ngẫu nhiên và chỉ ra rằng tính trung bình thì mã đó tốt, vậy phải có một mã tốt. Cũng bài báo ấy trả lời một câu hỏi thứ hai. Một văn bản có thể ngắn lại đến mức nào nếu người đọc phải khôi phục được từng chữ cái? Lấy một từ ghi kết quả của 1000 lần tung một đồng xu cho ra số một với xác suất 0.1. Từ này cần trung bình khoảng 469 bit, chứ không phải 1000 bit.

Một đại lượng đứng sau cả hai câu trả lời, đó là entropy của một biến ngẫu nhiên. Entropy cho biết tính trung bình bạn cần khoảng bao nhiêu câu hỏi có hoặc không để tìm ra giá trị của biến. Hiệu của entropy trước và sau một quan sát cho biết quan sát ấy nói lên bao nhiêu. Cuốn sách chứng minh các khẳng định này. Sau đó cuốn sách đi tới nhiễu có phân phối chuẩn, tới các hình ảnh được phép mất đi một chút, và tới nhiều bên gửi trên cùng một đường truyền. @fig:p5-chapter-graph cho thấy con đường.

::: figure fig:p5-chapter-graph {fig=p5-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các Chương 1, 2, 4, 7, 8 và 9, được tô nền, dẫn tới cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ những mũi tên không thể thay bằng một đường đi khác theo các mũi tên. Thường thì chỉ cần vài mục của chương trước. Chẳng hạn, cột mốc cần ba mục của Chương 4.
:::

## Vì sao nên đọc

Điện thoại, đĩa và hình ảnh trên màn hình đều được làm ra với các mã, và mỗi kỹ sư thiết kế một mã đều so sánh mã đó với một cận trong cuốn sách này. Nếu mã đã gần với cận, thì không có lý do gì để tìm một mã tốt hơn nhiều. Nếu mã còn xa cận, thì có lý do. Một định lý loại này giúp tiết kiệm nhiều năm làm việc, vì nó cho biết điều gì không ai làm được.

Các ý tưởng ở đây còn có ích ở những nơi rất xa mọi đường truyền. Nhà thống kê dùng chúng để chứng minh rằng không phương pháp nào ước lượng tốt được một con số từ ít dữ liệu. Nhà tổ hợp đếm các tập độc lập của một đồ thị bằng entropy của một tập độc lập ngẫu nhiên. Năm 2023 Gowers, Green, Manners và Tao chứng minh một giả thuyết về tổng của các tập hợp, và công cụ chính là entropy của một tổng.

Khi học xong cuốn sách, bạn có thể:

- tính entropy của một phân phối, tách entropy bằng quy tắc dây chuyền, và nói một bit đo điều gì;
- chứng minh rằng việc xử lý dữ liệu không thể tạo ra thông tin, và dùng điều này để tìm một cận dưới cho một sai số;
- đếm các tập độc lập, các cặp ghép và các bản sao của một đồ thị bằng bất đẳng thức Shearer;
- nói những từ nào của một nguồn là điển hình, có bao nhiêu từ như vậy, và số lượng ấy ổn định nhanh đến mức nào;
- viết một mã Huffman và một bộ mã hóa số học dùng các số nguyên 32 bit, và chứng minh đầu ra dài bao nhiêu;
- nén một nguồn có phân phối chưa biết, và chứng minh rằng thuật toán Lempel-Ziv đạt tới tốc độ entropy;
- tính tay dung lượng của một kênh nếu kênh đó có tính đối xứng, và tính bằng thuật toán Blahut-Arimoto nếu không;
- chứng minh định lý mã hóa kênh và phần đảo của nó cho mỗi kênh rời rạc không nhớ;
- dựng một mã cực cho kênh xóa, và chứng minh rằng mã này đạt tới dung lượng;
- suy ra công thức $\frac12 \log(1 + P/N)$, và phân bổ một tổng công suất cố định cho các kênh song song;
- nói một hình ảnh cần bao nhiêu bit nếu chấp nhận một sai số cho trước;
- vẽ miền dung lượng cho hai bên gửi, và cho một bên gửi với một bên nhận mạnh và một bên nhận yếu.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong P1 Xác suất và N3 Giải tích thực. Sách cũng dành cho người lớn tự học. Hai cuốn sách về sau dùng trực tiếp cuốn này, một cuốn về tổ hợp cộng tính và một cuốn về lý thuyết mã hiện đại.

Bạn không cần lý thuyết độ đo, không cần phần đại số nào vượt quá một tổng hữu hạn, và không cần biết gì về mã. Các chữ cái của một nguồn lập thành một tập hữu hạn, nên một xác suất hầu như luôn là một tổng hữu hạn. Bạn cần những phần sau của các cuốn sách trước.

- Từ P1: Chương 1 đến 4 về xác suất, biến ngẫu nhiên và kỳ vọng, cùng các bất đẳng thức ở Mục 4.6 và 4.7. Bạn cũng cần Mục 7.1 đến 7.4 về phân phối đồng thời, Mục 8.1 và 8.3 về phân phối có điều kiện, và Chương 10 về các luật số lớn.
- Cũng từ P1: Mục 5.1 về phân phối nhị thức, và Mục 11.5 và 11.7 về định lý giới hạn trung tâm. Về xích Markov, bạn cần Mục 12.1 đến 12.3 và 12.6 đến 12.8. Mục 6.3 về phân phối chuẩn chỉ cần từ Chương 10 trở đi.
- Từ N3: Mục 4.2 và 4.5 về tập compact, và Mục 5.4 và 5.5 về hàm liên tục trên các tập đó.
- Từ N1: Mục 2.6 về các giới hạn cơ bản, Chương 4 về chuỗi, Chương 9 về định lý Taylor, và Mục 12.4 về tích phân suy rộng. Bạn cũng cần Mục 8.4, 8.6 và 8.7 về dấu của đạo hàm, quy tắc L'Hôpital và hàm lồi.
- Từ D1: Mục 2.4 về hệ số đa thức. Với Chương 3, bạn còn cần Chương 9 về đồ thị, và Mục 12.1 và 13.1 về cặp ghép và tập độc lập.

Những cuốn sách mà cuốn này dựa vào, trực tiếp hay gián tiếp, còn có F1 và các cuốn của bậc phổ thông. Hãy làm bài kiểm tra @sec:p5-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình vẽ và một câu hỏi mà chương trả lời, trên một ví dụ có con số.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Trong đó có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ tính với con số. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương có các chương trình viết bằng ngôn ngữ Go. Ví dụ là một bộ mã hóa số học, thuật toán Lempel-Ziv, thuật toán Blahut-Arimoto và một bộ giải mã cho các mã cực. Các chương trình nằm trong thư mục `examples/P5` của mã nguồn cuốn sách, cùng các phép thử kiểm tra những con số trong văn bản.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có hàm entropy nhị phân, độ phân kỳ của hai độ đo, và bất đẳng thức Kraft-McMillan. Chúng tôi không tìm thấy trong đó entropy của một biến ngẫu nhiên, thông tin tương hỗ, kênh hay dung lượng. Vì vậy phần lớn các định lý của cuốn sách này vẫn đang chờ một chứng minh trong Mathlib. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một số định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần những công cụ mà cuốn sách này không có. Hai định lý trong số đó là định lý Shannon-McMillan-Breiman cho mọi nguồn ergodic, và bất đẳng thức công suất entropy. Văn bản đánh dấu mỗi định lý như vậy bằng cụm từ “được phát biểu” và nêu tên nguồn. Không kết quả nào có chứng minh đầy đủ lại dựa vào một định lý như vậy. Có vài kết quả dựa vào một định lý như vậy, chẳng hạn tốc độ của một dải tần ở Chương 10. Mỗi kết quả này nêu tên định lý ấy ngay trong những từ đầu tiên.

Khi văn bản nói rằng một câu hỏi còn mở, văn bản ghi rõ điều đó đúng đến ngày nào. Năm 2026 có vài bản thảo công bố chứng minh cho những câu hỏi mà cuốn sách này gọi là còn mở. Bản thảo nào chưa qua phản biện thì được nêu tên cùng với ngày của nó, và không chứng minh nào của cuốn sách dùng đến nó.

Có ba mục cho thấy một chương liên hệ với một cuốn sách khác ở chỗ nào. Tiêu đề của mỗi mục nêu tên cuốn sách kia, và ba mục này nằm ở cuối Chương 3 và Chương 6. Không mục nào về sau dùng các mục này.

## Cách đọc

Một công thức có lôgarit có thể trông giống như luật của một trò chơi. Đừng đọc công thức như vậy. Hãy đặt ba câu hỏi.

1. Con số là bao nhiêu với một ví dụ nhỏ? Hãy lấy một phân phối trên ba chữ cái, hoặc một bảng có sáu ô, và tính. Sau đó đọc lại công thức.
2. Chứng minh dùng sự kiện nào trong ba sự kiện sau? Hầu như mọi bất đẳng thức của cuốn sách đều đến từ $\ln t \le t - 1$, từ quy tắc dây chuyền, hoặc từ tính lồi của $t \log t$.
3. Phát biểu nói về mỗi mã, về một mã tốt, hay về trung bình trên các mã ngẫu nhiên? Một phần đảo nói về mỗi mã. Một định lý mã hóa nói rằng có một mã tốt, và chứng minh của nó xét trung bình.

Một vài đối tượng trở lại trong nhiều chương. Hãy thử mỗi định nghĩa mới trên chúng.

- Đồng xu cho ra số một với xác suất 0.1. Entropy của nó là 0.469 bit cho mỗi lần tung.
- Kênh nhị phân đối xứng, chính là đường truyền ở trang đầu. Kênh này đảo mỗi bit với xác suất 0.1, và dung lượng của nó là 0.531.
- Kênh xóa. Kênh này không bao giờ nói dối, nhưng nó làm mất mỗi chữ cái với một xác suất cố định, và bên nhận thấy chữ cái nào đã mất. Phần lớn các câu hỏi đều dễ hơn với kênh này.
- Một bảng của hai biến, có hai hàng và ba cột, trong Chương 1. Mọi đại lượng của Chương 1 và 2 đều đọc được từ bảng này.
- Tập điển hình (typical set), một phần nhỏ của tập mọi từ nhưng chứa hầu như toàn bộ xác suất. Phần lớn các định lý mã hóa của cuốn sách là một phép đếm các từ điển hình.

## Ký hiệu

Mọi lôgarit đều có cơ số 2, và đơn vị là bit. Lôgarit tự nhiên là $\ln$. Ta quy ước $0 \log 0 = 0$, vì $t \log t$ dần tới 0 khi $t$ giảm về 0.

Các biến ngẫu nhiên là $X$, $Y$, $Z$ và $U$. Chúng nhận giá trị trong các tập hữu hạn, gọi là các bảng chữ cái, trừ khi văn bản nói khác. Mật độ xuất hiện trong Chương 10 và 11 và trong Mục 12.5 và 12.9. Entropy của $X$ là $H(X)$, và $h(p)$ với một số $p$ là entropy của một đồng xu cho ra số một với xác suất $p$. Trong Chương 10 và 11, chữ $h$ còn đứng trước một biến có mật độ, như trong $h(X)$. Hai nghĩa này không lẫn với nhau, vì đối số cho biết nghĩa nào đang được dùng. Thông tin tương hỗ của $X$ và $Y$ là $I(X; Y)$, và độ phân kỳ của hai phân phối là $D(p \,\Vert\, q)$.

Một kênh là một ma trận $W$, và $W(y \mid x)$ là xác suất của đầu ra $y$ khi đầu vào là $x$. Dung lượng là $C$, một tốc độ là $R$, một mã có $M$ từ mã độ dài $n$, và $m$ là một thông điệp. Một từ $x_1 x_2 \cdots x_n$ được viết là $x^n$. Lũy thừa của một số chỉ được viết ở những chỗ không thể hiểu nhầm là một từ.

Bốn khái niệm có một nghĩa đơn giản ở đây, và nghĩa ấy đủ cho mọi chứng minh. Một biến ngẫu nhiên là một quy tắc cho ứng mỗi kết quả với một chữ cái của một tập hữu hạn. Một quá trình là dừng nếu một cửa sổ gồm $k$ chữ cái có cùng phân phối ở mọi vị trí. Một quá trình dừng là ergodic nếu, với xác suất một, tỉ lệ các vị trí bắt đầu của một từ cho trước dần tới xác suất của từ này. Một mật độ là một hàm liên tục từng khúc, như trong P1. Một tham chiếu như “P1, Mục 4.7” chỉ tới một mục của P1.

## Bốn phần

Phần I, Chương 1 đến 3, nói về entropy. Chương 1 định nghĩa entropy bằng một trò chơi hỏi đáp, và chứng minh rằng không công thức nào khác có cùng những tính chất đơn giản ấy. Chương 2 so sánh hai phân phối và hai biến. Định lý chính của chương nói rằng không cách xử lý dữ liệu nào tạo ra được thông tin. Chương 3 xét nhiều biến cùng lúc, và đếm các tam giác, các tập độc lập và các cặp ghép của một đồ thị.

Phần II, Chương 4 đến 6, nói về các nguồn, tức là những gì phát ra các chữ cái. Trong Chương 4, luật số lớn cho thấy rằng một từ dài hầu như luôn có xác suất gần $2^{-nH}$. Chương 5 biến điều này thành các mã, từ cây Huffman đến mã hóa số học. Trong Chương 6, phân phối của nguồn chưa biết, và mã học phân phối ấy từ văn bản.

Phần III, Chương 7 đến 9, nói về các kênh, tức là những gì gây ra lỗi. Chương 7 định nghĩa dung lượng và tính dung lượng. Chương 8 chứng minh rằng không mã nào có thể nhanh hơn. Chương 9 chứng minh rằng có các mã tốt ở mỗi tốc độ nhỏ hơn dung lượng, và dựng một họ mã như vậy cho kênh xóa. Đến đó, lý thuyết cho các kênh có bảng chữ cái hữu hạn là trọn vẹn.

Phần IV, Chương 10 đến 12, rời khỏi thế giới hữu hạn và khỏi trường hợp một đường truyền riêng lẻ. Trong Chương 10, tín hiệu là một số thực có công suất bị chặn, và nhiễu có phân phối chuẩn. Trong Chương 11, bên nhận chấp nhận một bản sao gần đúng, nên cần ít bit hơn. Trong Chương 12, hai bên gửi dùng chung một kênh, hoặc một bên gửi nói với hai bên nhận. Chương cuối cùng kết thúc ở những câu hỏi còn mở.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và chứng minh trong các mục của nó dùng đến, và chương trình của @fig:p5-chapter-graph kiểm tra điều này theo từng mục. Một số mục còn phát biểu một kết quả nằm ngoài lộ trình, hoặc nêu tên một kết quả như vậy để so sánh. Ở những chỗ ấy, chỉ cần phát biểu là đủ. Mục đầu tiên của mỗi chương là câu hỏi mở đầu. Mục này ngắn, nên bạn hãy đọc cả mục này.

- Cột mốc: Mục 1.2 đến 1.5, 1.7, 2.2 đến 2.5, 4.2, 4.3 và 4.6. Tiếp theo là Mục 7.2 đến 7.4, 7.7, 8.2 đến 8.4, 9.2, 9.3 và 9.8.
- Nén dữ liệu: Mục 1.2 đến 1.5, 2.2, 4.2, 4.6 đến 4.8, 5.2 đến 5.8, 6.2, 6.3, 6.5 và 6.6.
- Đếm bằng entropy: Mục 1.2 đến 1.5 và 3.2 đến 3.8.
- Thống kê: Mục 1.2 đến 1.5, 2.2 đến 2.5, 2.7 đến 2.9, 7.2 đến 7.4, 7.8, 8.2 và 8.7.
- Kênh Gauss: Mục 1.2 đến 1.5, 2.2 đến 2.4, 7.2 đến 7.4, 8.3, 8.6, 9.4 và 10.2 đến 10.7.
- Lưu trữ có sai số: Mục 1.2 đến 1.5, 1.7, 2.2 đến 2.5, 4.2, 4.3, 7.2 đến 7.4 và 7.7. Tiếp theo là Mục 8.2 đến 8.4, 9.2, 9.3, 10.2, 10.3, 10.8, 11.2, 11.4 đến 11.6 và 11.9.
- Mạng: Mục 1.2 đến 1.5, 2.2 đến 2.5, 4.2, 4.3, 7.2 đến 7.5, 8.2, 8.3, 8.6, 9.2 và 9.4. Tiếp theo là Mục 10.2 đến 10.6 và 12.2 đến 12.9.
- Lộ trình tới lý thuyết mã hiện đại: Mục 1.2 đến 1.5, 1.7, 2.2 đến 2.5, 4.2, 4.3, 7.2 đến 7.5 và 7.7. Tiếp theo là Mục 8.2 đến 8.4, 8.6, 9.2 đến 9.7 và 10.2 đến 10.6.
- Lộ trình tới tổ hợp cộng tính: Mục 1.2 đến 1.5, 2.2, 2.3, 2.5, 3.2, 3.4, 3.8 và 3.9.
- Một khóa học một học kỳ: Mục 1.2 đến 1.5, 1.7, 2.2 đến 2.5, 2.7, 3.4, 4.2, 4.3, 4.6 và 4.7. Tiếp theo là Mục 5.2 đến 5.7, 6.2, 6.3, 7.2 đến 7.7, 8.2 đến 8.4, 9.2, 9.3, 9.8 và 10.2 đến 10.4.
