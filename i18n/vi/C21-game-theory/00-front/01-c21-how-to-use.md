---
title: "Cách dùng cuốn sách này"
source: content/C21-game-theory/00-front/01-c21-how-to-use.md
source_hash: "fd90ef96"
translator: agent
reviewed_by: ""
---

Hai người cùng lúc mỗi người đưa ra một đồng xu. Nếu hai mặt trùng nhau, người thứ nhất thắng của người thứ hai một đồng, và nếu hai mặt khác nhau, người thứ hai thắng của người thứ nhất một đồng. Không cặp lựa chọn nào là ổn định: sau mỗi ván, một trong hai người ước rằng mình đã đưa ra mặt kia. Nhưng nếu mỗi người tung đồng xu của mình, thì không người nào làm tốt hơn được bằng cách đổi kế hoạch của riêng mình, và trung bình mỗi người thắng 0. Bây giờ hãy xét hai người buôn. Người thứ nhất có một đơn vị của một hàng hóa và người thứ hai có một đơn vị của một hàng hóa khác. Người thứ nhất có độ thỏa dụng $x^{1/3} y^{2/3}$ với $x$ đơn vị hàng hóa thứ nhất và $y$ đơn vị hàng hóa thứ hai, và người thứ hai có độ thỏa dụng $x^{2/3} y^{1/3}$. Với các giá $(1, 1)$, người thứ nhất muốn giữ $1/3$ hàng hóa của mình và mua $2/3$ hàng hóa kia, còn người thứ hai muốn đúng phần còn lại của mỗi hàng hóa. Vậy với các giá này, mỗi người mua được thứ mình muốn nhất, và không còn gì thừa. Có phải trò chơi nào cũng có một lựa chọn ổn định, và nền kinh tế nào cũng có các giá như vậy không? Làm sao tìm ra chúng? Cuốn sách này trả lời các câu hỏi đó. @fig:c21-chapter-graph cho thấy mười hai chương của cuốn sách trong ba phần và cách chúng phụ thuộc vào nhau.

::: figure fig:c21-chapter-graph {fig=c21-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên rút gọn, trong các khung ứng với ba phần. Lộ trình ngắn nhất đến cột mốc nằm trong các Chương 3 và 12, được tô nền. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương có một đường đi theo các mũi tên dẫn tới nó. Bảng các lộ trình đọc dưới đây nêu tên các mục, vì một chương thường chỉ dùng vài mục của một chương trước. Hình chỉ vẽ những mũi tên không suy ra được từ một đường đi khác gồm các mũi tên.
:::

## Vì sao nên đọc

Một trò chơi trong cuốn sách này có các người chơi, các chiến lược cho mỗi người chơi, và cho mỗi người chơi một lợi ích phụ thuộc vào chiến lược của tất cả. Một lời giải của một trò chơi là một quy tắc chọn ra một số kết cục. Mỗi chương đặt ba câu hỏi về một lời giải. Nó là gì? Nó có tồn tại không? Làm sao tìm ra nó? Các câu trả lời dùng toán học của các cuốn sách trước. Quy hoạch tuyến tính và sự tách các tập lồi trả lời các câu hỏi đó cho các trò chơi mà trong đó một người chơi được đúng cái người kia mất. Các định lý điểm bất động trả lời câu hỏi thứ hai cho mọi trò chơi hữu hạn, còn các thuật toán và các lớp bài toán cho biết câu hỏi thứ ba khó đến mức nào.

Cột mốc của cuốn sách là định lý Arrow-Debreu. Định lý nói về một nền kinh tế trao đổi, trong đó mỗi người buôn có một ưu tiên liên tục, lồi và đơn điệu, và có một lượng dương của mỗi hàng hóa. Một nền kinh tế như vậy có một cân bằng Walras: các giá và một cách chia các hàng hóa. Với các giá này, mỗi người buôn nhận được một giỏ hàng tốt nhất mà người đó trả được tiền, và các người buôn cùng nhau dùng đúng các hàng hóa mà họ có. Chứng minh dùng định lý điểm bất động Kakutani, và Chương 3 chứng minh định lý này từ bổ đề Sperner, một mệnh đề về các màu trên một lưới. Cũng chương đó chứng minh định lý Nash: mọi trò chơi hữu hạn đều có một cân bằng trong các chiến lược hỗn hợp.

Khi học xong cuốn sách, bạn có thể:

- tìm các cân bằng của một trò chơi nhỏ bằng sự trội, bằng các giá của chiến lược và bằng các sơ đồ phản ứng tốt nhất, và chứng minh rằng thứ tự loại bỏ các chiến lược bị trội ngặt không ảnh hưởng đến kết quả;
- giải một trò chơi tổng bằng không bằng quy hoạch tuyến tính, chứng minh định lý minimax bằng sự tách và định lý Sion theo con đường của Komiya, và cho một trò chơi không có giá trị;
- chứng minh bổ đề Sperner và các định lý Brouwer và Kakutani, và từ đó suy ra định lý Nash và sự tồn tại cân bằng của các trò chơi lõm;
- chạy thuật toán Lemke-Howson bằng tay, chứng minh rằng một trò chơi hai ma trận không suy biến có một số lẻ cân bằng, định nghĩa lớp PPAD, và nói chính xác những gì đã biết về độ phức tạp của cân bằng Nash;
- giải một cây trò chơi bằng quy nạp lùi, chuyển đổi giữa chiến lược hỗn hợp và chiến lược hành vi khi có nhớ hoàn hảo, và chứng minh định lý Rubinstein về mặc cả;
- mô hình hóa thông tin không đầy đủ bằng các kiểu và một tiên nghiệm chung, chứng minh định lý đồng thuận của Aumann, và tính cân bằng của một cuộc đấu giá giá thứ nhất;
- chứng minh các định lý dân gian (folk theorem) của Friedman và của Fudenberg và Maskin, và định lý cav u của Aumann và Maschler;
- chứng minh bằng đối ngẫu tuyến tính rằng các cân bằng tương quan tồn tại, chứng minh rằng thuật toán Hedge có độ hối tiếc cỡ $\sqrt{T \log m}$, và chứng minh định lý tiếp cận Blackwell;
- tính lõi, giá trị Shapley và hạch nhân của một trò chơi liên minh, chứng minh định lý Bondareva-Shapley và định lý mặc cả Nash, và chứng minh rằng một chiếc bánh có một cách chia không ghen tị;
- chứng minh các định lý của May, của Arrow, và của Gibbard và Satterthwaite;
- chứng minh rằng một chiến lược ổn định tiến hóa là một điểm cân bằng ổn định tiệm cận của phương trình nhân bản;
- chứng minh rằng một cân bằng Walras tồn tại, bằng bổ đề Gale-Nikaido-Debreu, và chứng minh hai định lý phúc lợi.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên cao học đã học xong C4 Tối ưu hóa và P3 Lý thuyết xác suất. Nó cũng dành cho những người lớn tự học. Bạn không cần kinh tế học: Chương 12 định nghĩa mỗi từ kinh tế học mà nó dùng. Thiết kế cơ chế, ngành xây dựng các cuộc đấu giá, các thị trường ghép cặp và các quy tắc bầu cử có tính đến động cơ của người tham gia, bắt đầu từ cuốn sách này. Ngành đó có một cuốn riêng, C34, hiện chưa được viết.

Từ C4 bạn cần Chương 1 về tập lồi. Mục 1.1 cho đơn hình $\Delta_m$, và Mục 1.4 cho phép chiếu lên một tập lồi đóng. Mục 1.5 cho định lý tách và các siêu phẳng tựa, Mục 1.6 cho bổ đề Farkas, Mục 1.7 cho các điểm cực biên, và Mục 1.2 cho định lý Carathéodory. Từ C4 bạn cũng cần các hàm tựa lồi ở Mục 2.7 và định lý Karush-Kuhn-Tucker với điều kiện Slater ở Mục 3.6. Mục 4.3 cho bất đẳng thức minimax và định lý von Neumann dưới dạng một điểm yên ngựa. Trên hết bạn cần Mục 5.6 và 5.7: đối ngẫu của quy hoạch tuyến tính với điều kiện bù, trò chơi ma trận, và định lý minimax chứng minh bằng đối ngẫu.

Từ P3 bạn cần định lý chọn Helly ở Mục 5.4 cho Mục 2.6, và kỳ vọng có điều kiện ở Chương 9 cho Chương 6. Mục 7.8 và 8.7 dùng martingale, với định lý dừng tùy chọn ở Mục 10.5 và các định lý hội tụ của Chương 11. Mục 8.6 dùng bất đẳng thức Azuma ở Mục 10.8.

Một số sự kiện đến từ các cuốn sách làm nền tảng cho hai cuốn đó. Từ P1 bạn cần quy tắc Bayes ở Mục 2.2, bất đẳng thức Hoeffding ở Mục 10.3, luật mạnh số lớn ở Mục 10.4, và xích Markov ở Chương 12. Từ N2 bạn cần định lý Bolzano-Weierstrass ở Mục 2.3 và định lý giá trị cực trị ở Mục 2.5. Từ N3 bạn cần tích của các tập compact ở Mục 4.6, điểm gần nhất ở Mục 5.4, và nguyên lý ánh xạ co ở Mục 8.1. N3 cũng phát biểu định lý Brouwer cho hình cầu ở Mục 8.7, và Chương 3 của cuốn sách này chứng minh nó. Từ N1 bạn cần sự tồn tại và duy nhất nghiệm của một phương trình vi phân, cho Chương 11. Từ D1 bạn cần các cặp ghép ổn định và thuật toán Gale-Shapley ở Mục 12.5, cho Mục 9.7. Văn bản nhắc lại mỗi sự kiện này ở chỗ dùng đến nó.

Bạn không cần tất cả những điều này ngay từ đầu. Chương 1 chỉ dùng trò chơi ma trận và quy hoạch tuyến tính của C4. Lộ trình ngắn nhất đến cột mốc dùng C4 và tính compact của N2 và N3, và không dùng xác suất. Hãy làm bài kiểm tra @sec:c21-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án nêu tên mục của một cuốn sách trước dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình, và một câu hỏi mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Mục đầu tiên của một chương là một trò chơi nhỏ với các con số. Các mục khác cho các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ. Một ví dụ thiếu một trong các giả thiết cho thấy vì sao định lý cần giả thiết đó. Một chứng minh dài bắt đầu bằng kế hoạch của nó trong bốn dòng.
5. Chương trình. Mỗi chương có một chương trình nhỏ viết bằng ngôn ngữ Go, và các con số trong các bảng đến từ nó. Các chương trình tính với phân số chính xác khi các số là hữu tỉ. Chúng nằm trong thư mục `examples/C21` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và Mathlib là thư viện của nó. Mỗi chương có một bài tập trong Lean. Bạn có thể bỏ qua các bài tập này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt với một bảng các ký hiệu.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, và nhiều bài lấy từ các bài báo. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một định lý mà cuốn sách đưa ra không kèm chứng minh có cụm từ “chỉ phát biểu” bên cạnh, cùng nguồn của nó. Ở chỗ đó văn bản nói rằng định lý không được chứng minh ở đây, và không định lý nào có chứng minh đầy đủ lại dựa vào nó. Khi văn bản nói rằng một câu hỏi còn mở, nó cho biết ngày của khẳng định đó. Với một tuyên bố trong một bản thảo, nó cũng làm như vậy và ghi ngày. Một khẳng định về một thuật toán nêu rõ mô hình của nó: đầu vào là gì, một bước tốn bao nhiêu, và cái gì được coi là một câu trả lời.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy tự tìm ý tưởng trong vài phút. Sau khi đọc xong, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Với mỗi lời giải của một trò chơi, hãy hỏi các người chơi có thông tin gì và họ tin gì về nhau. Với mỗi định lý tồn tại, hãy hỏi nó cần giả thiết nào: các tập chiến lược hữu hạn, các tập compact và lồi, các lợi ích liên tục, hay các lợi ích lõm theo chiến lược của chính người chơi. Khi gặp một giả thiết như vậy, hãy bỏ nó đi và tìm một trò chơi không có lời giải.

Lợi ích là độ thỏa dụng, không phải tiền. Văn bản chỉ cộng lợi ích của những người chơi khác nhau ở chỗ mà một mục nói rõ vì sao.

Hãy tính toán trước khi đọc một định lý tổng quát. Các ví dụ sau trở lại trong nhiều chương.

- Thế lưỡng nan của người tù, với các lợi ích $(3, 3)$, $(0, 5)$, $(5, 0)$ và $(1, 1)$.
- Trò khớp đồng xu, trò chơi với các đồng xu ở đầu trang này.
- Trận chiến giới tính, với hai cân bằng thuần và một cân bằng hỗn hợp.
- Trò chơi con gà (chicken), với các lợi ích $(6, 6)$, $(2, 7)$, $(7, 2)$ và $(0, 0)$.
- Kéo, búa, bao.
- Cạnh tranh Cournot giữa các hãng chọn sản lượng, với một hàm cầu tuyến tính.
- Trò chơi diều hâu-bồ câu, với giá trị $V = 2$ của phần thưởng và chi phí $C = 4$ của một cuộc đánh nhau.
- Một cuộc đấu giá kín với hai người đặt giá có giá trị phân phối đều trên $[0, 1]$.
- Ba chủ nợ trong Talmud, với các khoản đòi 100, 200 và 300.
- Ba cử tri mà các đa số của họ tạo thành một chu trình, như trong nghịch lý Condorcet.
- Hai người buôn ở đầu trang này, trong hộp Edgeworth.

Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong các ví dụ này. Hãy chạy chương trình của chương sau khi bạn đã làm một trường hợp nhỏ bằng tay.

## Ký hiệu

Các người chơi là $N = \{1, \dots, n\}$, và $i$ và $j$ là các người chơi. Người chơi $i$ có một tập hữu hạn $S_i$ các chiến lược thuần, $s_i$ là một trong số đó, và $S = S_1 \times \dots \times S_n$ là tập các bộ chiến lược. Ta viết $s_{-i}$ và $S_{-i}$ cho các chiến lược của những người chơi khác. Lợi ích của người chơi $i$ là $u_i$. $\Delta(X)$ là tập các vectơ xác suất trên một tập hữu hạn $X$, và $\Delta_m$ là đơn hình của $\mathbb{R}^m$, như trong C4. Một chiến lược hỗn hợp là $\sigma_i \in \Delta(S_i)$, và $\mathrm{BR}_i$ là ánh xạ phản ứng tốt nhất của người chơi $i$. Một ánh xạ đa trị từ $X$ vào $Y$ được viết là $F \colon X \rightrightarrows Y$. $\mathbf 1$ là một vectơ gồm các số một.

Trong một trò chơi hai người, $A$ và $B$ là các ma trận lợi ích cỡ $m \times n$ của người chơi hàng và của người chơi cột. Người chơi hàng có các chiến lược hỗn hợp $x \in \Delta_m$ và người chơi cột có $y \in \Delta_n$, với các lợi ích $x^{\mathsf T} A y$ và $x^{\mathsf T} B y$. C4 dùng các chữ khác cho một trò chơi ma trận: $P$ cho ma trận, $y$ cho người chơi hàng và $x$ cho người chơi cột. Mục 2.2 nói điều này một lần, và mỗi chỗ dùng một định lý của C4 đều nói nó dùng những chữ nào. Giá trị của một trò chơi tổng bằng không là $v$, hoặc $v(A)$ với trò chơi ma trận $A$.

Một số chữ đổi nghĩa giữa các chương, và mỗi chương nói nó dùng nghĩa nào. $n$ cũng là một số chiều trong các Chương 4 và 12. $v$ là một lợi ích minmax trong Chương 7 và một trò chơi liên minh trong Chương 9. $A$ là tập các phương án trong Chương 10. $L$ là số các hàng hóa trong Chương 12. $P$ là một đa diện lồi trong Chương 4, và lớp bài toán P được viết bằng chữ đứng. $\delta$ luôn là một hệ số chiết khấu trong $(0, 1)$.

Từ “cân bằng” không kèm từ nào khác có nghĩa là một cân bằng Nash. Một điểm mà tại đó một phương trình vi phân đứng yên là một “điểm cân bằng”. Các trò chơi là hữu hạn, trừ khi một mục nói khác. Một bộ chiến lược hỗn hợp là một tích của các chiến lược hỗn hợp. Một xác suất trên $S$ là một chiến lược tương quan. Mục 1.3 dùng một xác suất trên $S_{-i}$ làm một niềm tin của người chơi $i$ về những người khác. Mỗi người chơi cực đại hóa lợi ích của mình, và trong một trò chơi tổng bằng không người chơi hàng cực đại hóa $x^{\mathsf T} A y$. Chỉ Chương 8 có các tổn thất, mà người học cực tiểu hóa, và văn bản nói điều đó ở mỗi định lý.

## Ba phần

Phần I, Chương 1 đến 4, nói về các trò chơi dạng chiến lược và các cân bằng của chúng. Chương 1 định nghĩa trò chơi dạng chiến lược, sự trội và cân bằng Nash, và giải các trò chơi nhỏ. Chương 2 nói về các trò chơi tổng bằng không: định lý minimax chứng minh bằng sự tách, định lý Sion, các trò chơi trên hình vuông, và các trò chơi ngẫu nhiên. Chương 3 chứng minh bổ đề Sperner và các định lý Brouwer, Nash và Kakutani. Chương 4 tính các cân bằng của trò chơi hai ma trận bằng thuật toán Lemke-Howson, và giải thích lớp PPAD.

Phần II, Chương 5 đến 8, thêm thời gian và thông tin. Chương 5 nói về cây trò chơi, quy nạp lùi, tập thông tin và mặc cả. Chương 6 cho các người chơi những kiểu riêng, cùng với tri thức, sự đồng thuận và đấu giá. Chương 7 lặp lại một trò chơi và chứng minh các định lý dân gian. Chương 8 nói về các cân bằng tương quan, và về các thuật toán học cách chơi với độ hối tiếc nhỏ.

Phần III, Chương 9 đến 12, nói về các nhóm, các lá phiếu và các thị trường. Chương 9 nghiên cứu các liên minh: lõi, giá trị Shapley, hạch nhân, mặc cả, ghép cặp và việc chia một chiếc bánh. Chương 10 chứng minh các định lý của Arrow và của Gibbard và Satterthwaite về bầu cử. Chương 11 nghiên cứu các quần thể bằng phương trình nhân bản. Chương 12 xây dựng một nền kinh tế trao đổi từ các ưu tiên và chứng minh cột mốc.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng, với bốn ngoại lệ mà đoạn tiếp theo nêu tên. Mục đầu tiên của một chương là một trường hợp nhỏ, và không mục nào khác dùng nó. Các lộ trình bỏ mục này ra, nhưng hãy đọc nó khi bạn đến một chương mới.

| Lộ trình | Các mục |
| --- | --- |
| Lộ trình ngắn nhất đến cột mốc | 3.2, 3.3, 3.5, 3.6 và 12.2 đến 12.5 |
| Sự tồn tại của cân bằng Nash | 1.2 đến 1.4 và 3.2 đến 3.4 |
| Trò chơi tổng bằng không và học | 1.2 đến 1.4, 2.2 đến 2.8, 8.2, 8.4 và 8.5 |
| Lý thuyết trò chơi thuật toán | 1.2 đến 1.6, 2.2, 2.3, 3.2, 3.3, 3.8, 4.2 đến 4.9 và 8.2 đến 8.6 |
| Kinh tế học | 1.2 đến 1.9, 2.2, 2.3, 3.2 đến 3.7, 5.2 đến 5.9, 6.2 đến 6.9, 7.2 đến 7.9 và 12.2 đến 12.9 |
| Lựa chọn xã hội và phân chia công bằng | 1.2 đến 1.4, 3.2, 9.2 đến 9.8 và 10.2 đến 10.9 |
| Sinh học | 1.2 đến 1.9 và 11.2 đến 11.9 |
| Một khóa học một học kỳ | 1.2 đến 1.9, 2.2 đến 2.5, 2.8, 3.2 đến 3.7, 3.9, 5.2 đến 5.4, 5.6, 6.2 đến 6.5, 9.2, 9.4, 9.6, 10.2 và 10.4 |

Bốn mục dùng một mục trước cho một điều nhỏ, và một lộ trình có thể bỏ qua mục trước đó. Mục 3.5 chỉ lấy từ Mục 1.3 tên của ánh xạ phản ứng tốt nhất, nên lộ trình đến cột mốc không cần Chương 1. Mục 6.2 chỉ dùng Mục 3.4 cho sự tồn tại cân bằng của các trò chơi Bayes. Mục 7.8 chỉ dùng Mục 2.7 cho một mệnh đề về giá trị của một trò chơi ma trận, nên lộ trình kinh tế học có thể coi mệnh đề này là đã cho. Mục 9.4 chỉ dùng Mục 9.3 cho một nhận xét về các trò chơi lồi, nên khóa học một học kỳ có thể bỏ qua mục đó. Mọi lộ trình trừ lộ trình đầu tiên đều bắt đầu với Mục 1.2 đến 1.4, vì các từ của những mục này trở lại ở khắp nơi.
