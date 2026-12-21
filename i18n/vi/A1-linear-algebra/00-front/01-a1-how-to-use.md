---
title: Cách dùng cuốn sách này
source: content/A1-linear-algebra/00-front/01-a1-how-to-use.md
source_hash: "3ede7872"
translator: agent
reviewed_by: ""
---

Khoảng hai nghìn năm trước, một cuốn sách bài toán của Trung Quốc, *Nine Chapters on the Mathematical Art*, hỏi mỗi bó của ba loại lúa cho bao nhiêu thóc. Sách cho biết ba vụ gặt, tức là ba phương trình tuyến tính ba ẩn, và giải chúng trên một bàn tính. Đáp số là $9\frac14$, $4\frac14$ và $2\frac34$ đấu, và phương pháp của bàn tính chính là phép khử mà ta vẫn dùng ngày nay. Trên máy tính, cùng phương pháp đó giải một hệ 1000 ẩn với khoảng 670 triệu phép tính, và một hệ có số ẩn gấp đôi tốn khoảng gấp tám lần. Bảy bit có thể mang bốn bit của một thông điệp sao cho người nhận tìm ra và sửa được bất kỳ một bit sai nào. Các từ mã là nghiệm của ba phương trình bảy ẩn trên trường có hai phần tử 0 và 1. Giả sử mỗi năm 10% dân số của một thành phố chuyển ra vùng ngoại ô của nó, và 20% dân số ngoại ô chuyển vào thành phố. Khi đó tỉ lệ dân của thành phố và của ngoại ô tiến tới $\frac23$ và $\frac13$, từ mọi trạng thái ban đầu. Một bức ảnh xám cỡ 128 nhân 128 điểm ảnh là một ma trận gồm 16384 số. Xấp xỉ tốt nhất của nó có hạng 20 chỉ lưu 5140 số, và sai số của nó, đo bằng độ giãn lớn nhất của một ma trận, bằng $0.013$ lần của bức ảnh. Một bảng số liệu nổi tiếng ghi bốn số đo của mỗi bông trong 150 bông hoa diên vĩ. Một hướng trong không gian của bốn số đo giải thích 92.5% độ phân tán của bảng. Cuốn sách này giải thích từng sự kiện đó. Sách giải các hệ tuyến tính và nghiên cứu các không gian và các ánh xạ mà chúng dẫn tới. Sau đó sách tìm các hướng mà một ma trận không làm quay, câu trả lời tốt nhất cho một hệ vô nghiệm, và các hướng chính của một bảng dữ liệu. Cột mốc của sách là phân tích giá trị kỳ dị (@thm:svd). Mọi ma trận thực $A$ cỡ $m \times n$ là một tích $A = U\Sigma V^{\mathsf T}$, trong đó $U$ và $V$ là các ma trận trực giao. Ma trận $\Sigma$ bằng không trừ các số $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$ trên đường chéo của nó, với $r$ là hạng của $A$. Vậy mọi ma trận đều quay không gian, kéo giãn nó dọc theo các trục vuông góc, rồi quay nó lần nữa, trong đó một phép quay có thể kèm một phép phản xạ. $k$ số hạng đầu của phân tích cho ma trận hạng $k$ gần nhất, theo định lý Eckart và Young (@thm:eckart-young), và đó là lý do bức ảnh ở trên chỉ cần 5140 số. @fig:a1-chapter-graph cho thấy năm phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:a1-chapter-graph {fig=a1-front-chapter-graph width=0.95}
Mười bốn chương của cuốn sách này trong năm phần, với tên rút gọn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Mỗi Phần III, IV và V dùng mọi phần đứng trước nó.
:::

## Vì sao nên đọc

S23 Vectơ và số phức đã vẽ vectơ trong mặt phẳng và trong không gian, và đo độ dài và góc bằng tích vô hướng. S14 Hàm số bậc nhất đã giải hai phương trình tuyến tính hai ẩn, và S24 Tiền giải tích đã vẽ một đường thẳng khớp với dữ liệu bằng mắt. Cuốn sách này bắt đầu từ các kỹ năng đó và đưa chúng tới một số ẩn bất kỳ. Một hệ 3 phương trình và một hệ 3000 phương trình được giải bằng cùng các bước, và cùng một vài ý tưởng cho biết khi nào có nghiệm và có bao nhiêu nghiệm. Sau đó sách chuyển từ hệ phương trình sang ánh xạ. Một ma trận là một ánh xạ biến đường thẳng thành đường thẳng. Các câu hỏi về ánh xạ là các câu hỏi về ma trận: nó biến những vectơ nào thành không, nó đạt tới những vectơ nào, nó thay đổi diện tích ra sao, và nó không làm quay những hướng nào.

Sau giải tích, đại số tuyến tính được dùng ở nhiều nơi hơn mọi phần khác của toán học. Một máy tìm kiếm xếp hạng các trang web bằng một vectơ riêng. Một chương trình đồ họa di chuyển một mô hình bằng một tích các ma trận. Một nhà thống kê khớp một đường thẳng bằng bình phương tối thiểu, và một kỹ sư giải các phương trình của một mạng điện trở bằng phép khử. Một bức ảnh, một bản ghi âm hay một bảng dữ liệu là một ma trận, và phân tích giá trị kỳ dị tìm ra các phần chính của nó. Các cuốn sách toán về sau luôn dùng đại số tuyến tính, từ giải tích nhiều biến tới nhóm, đồ thị và phương trình vi phân. Cuốn sách này đưa ra lý thuyết với chứng minh đầy đủ, để bạn biết vì sao mỗi phương pháp đúng, và đưa ra các phương pháp dưới dạng chương trình, để bạn dùng chúng cho các bài toán lớn.

Học xong cuốn sách, bạn có thể:

- giải một hệ tuyến tính bằng biến đổi hàng, bằng tay hoặc bằng chương trình, và từ dạng bậc thang rút gọn nói được hệ vô nghiệm, có một nghiệm hay có vô số nghiệm;
- tính toán với ma trận như các ánh xạ, với tích là phép hợp, nghịch đảo, phân tích LU và phép đổi cơ sở;
- chứng minh một tập là không gian con, tìm một cơ sở và số chiều của bốn không gian con cơ bản của một ma trận, và dùng định lý hạng và số khuyết;
- tính một định thức bằng phép khử và bằng phần bù đại số, và đọc nó như một thể tích có dấu và như hệ số mà một ánh xạ nhân vào các thể tích;
- tìm trị riêng và vectơ riêng, quyết định một ma trận có chéo hóa được không, và dùng câu trả lời cho lũy thừa của ma trận, hệ thức truy hồi, xích Markov và hệ phương trình vi phân;
- chiếu lên một không gian con, biến một cơ sở thành cơ sở trực chuẩn bằng quá trình Gram-Schmidt và bằng phép phản xạ Householder, và giải một bài toán bình phương tối thiểu bằng hệ phương trình chuẩn và bằng phân tích QR;
- phát biểu và dùng định lý phổ cho ma trận đối xứng thực, và kiểm tra một ma trận có xác định dương không;
- tính và đọc phân tích giá trị kỳ dị, cùng giả nghịch đảo, số điều kiện và xấp xỉ tốt nhất có hạng thấp hơn;
- tìm các thành phần chính của một bảng dữ liệu, và nói được mỗi thành phần giải thích bao nhiêu phần độ phân tán của bảng;
- đọc phát biểu Lean của một định lý trong sách, và kiểm tra rằng nó nói đúng điều mà phần văn bản nói.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất đại học đã học xong toán phổ thông. Sách cũng dành cho sinh viên khoa học, kỹ thuật, kinh tế và tin học, và cho các lập trình viên dùng đại số tuyến tính trong công việc và muốn biết chương trình của mình tính gì. Một sinh viên khoa học hay kỹ thuật có thể theo mọi chương, bỏ qua các chứng minh dài ở lần đọc đầu, và dùng các chương trình Go cùng các bài tập có đánh dấu (Tính toán). Nhiều cuốn sách về sau bắt đầu từ cuốn này. A2 Đại số tuyến tính nâng cao cần toàn bộ cuốn sách. N2 Giải tích nhiều biến bắt đầu từ cuốn này và từ N1 Giải tích, còn A3 Nhóm và F4 Toán học hình thức bắt đầu từ cuốn này và từ F1 Chứng minh. D2 Tổ hợp và D3 Lý thuyết đồ thị bắt đầu từ cuốn này và từ D1 Toán rời rạc. Cả sáu cuốn sách đó đều đã được viết.

Bạn cần S24 Tiền giải tích, và qua nó là các cuốn sách phổ thông trước nó. Sách dùng một số cuốn nhiều nhất. Từ S23, sách dùng vectơ trong mặt phẳng và trong không gian, với tổng, độ dài, góc và tích vô hướng của chúng, và số phức với môđun của nó. Từ S14 và S15, sách dùng phương trình bậc nhất và phương trình bậc hai, và từ S16 và S19 là định lý Pythagoras, định lý côsin và các giá trị của sin và côsin. Từ S17, sách dùng hàm số, phép hợp và hàm ngược của chúng, và từ S20 là tổng với ký hiệu $\sum$ và quy nạp. Chương 14 dùng giá trị trung bình và độ lệch chuẩn của S22. Hãy làm bài kiểm tra @sec:a1-are-you-ready trước. Bài mất khoảng 40 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu sai cho bạn biết cần đọc gì trước khi bắt đầu.

Cuốn sách viết chứng minh đầy đủ ngay từ chương đầu. Cuốn sách đi cùng nó là F1 Chứng minh, cuốn dạy ngôn ngữ của tập hợp và hàm số và các dạng chứng minh thường gặp. Bạn có thể đọc F1 trước, hoặc đọc các chương của nó song song với cuốn sách này khi một chương ở đây cần đến chúng. Bảng dưới đây cho thấy cuốn sách này dùng F1 ở đâu.

| F1 Chứng minh | Cuốn sách này dùng gì | Các chương của cuốn sách này |
| --- | --- | --- |
| Chương 4 | tập hợp, và ký hiệu $\{\, x \mid \dots \,\}$ | 1 và 4 |
| Chương 5 | hàm số, phép hợp và hàm ngược của chúng | 1, 3 và 4 |
| Mục 2.5 | chứng minh một đối tượng là duy nhất | 4 |
| Mục 3.4 | chứng minh bằng phản chứng | 5 |
| Chương 7 | chứng minh bằng quy nạp | 3, 5, 7, 8, 10 và 12 |

Cuốn sách không cần giải tích, trừ ở hai chỗ. Mục 9.4 và 9.5 dùng đạo hàm của $e^{at}$, $\cos t$ và $\sin t$, quy tắc đạo hàm của tích, và sự kiện một hàm có đạo hàm bằng không trên một khoảng thì là hàm hằng. Một số ví dụ trong Mục 6.1, 10.1, 10.2 và 11.5 lấy đạo hàm và tích phân của đa thức, và của $\sin$ và $\cos$. N1 Giải tích dạy các sự kiện này, và các mục đó nói rõ chúng dùng sự kiện nào.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một ví dụ cụ thể, thường trong hai hay ba chiều, mà bạn tính được bằng tay. Sau đó mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và các ví dụ có lời giải. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi phương pháp được viết thành các bước đánh số, và phần lớn còn được viết thành một chương trình bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/A1` của mã nguồn cuốn sách, trong môđun `github.com/tamnd/math3-handbook/examples`. Các gói là `mat`, `rref`, `lu`, `codes`, `graphics`, `det`, `eigen`, `markov`, `graph`, `ode`, `qr`, `lsq`, `chol`, `jacobi`, `svd` và `pca`, theo thứ tự mà các chương dùng chúng lần đầu. Mỗi gói có các phép thử kiểm tra chương trình với những đáp số bạn tìm được bằng tay. Các chương trình chỉ dùng thư viện chuẩn của Go và các gói khác của cùng môđun, nên bạn không cần gì khác để chạy chúng.
6. Các khung có tên “Trong Lean”. Phần lớn các định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh, trong thư viện Lean của bộ sách. Khung này cho biết tên của định lý trong Lean và phát biểu của nó theo cách Lean đọc. Bạn có thể bỏ qua các khung này. F1, Chương 12 dạy cách đọc chúng.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau và trong phần mềm, và các sách khác.
9. Một bản tóm tắt, với một bảng các ký hiệu của chương.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và nhiều bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Các bài có đánh dấu (Tính toán) yêu cầu bạn chạy một chương trình của chương, sửa nó, và giải thích điều bạn thấy. Các bài có đánh dấu (Lean) yêu cầu bạn hoàn thành một chứng minh trong Lean. Thư viện Lean của bộ sách phát biểu các bài này, bỏ trống phần chứng minh, và có lời giải của chúng. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.
11. “Cùng trao đổi”: các câu hỏi để thảo luận với một người bạn hay một nhóm, một ý tưởng để giải thích cho người chưa đọc chương, và một dự án nhỏ để trình bày cho người khác.

## Cách đọc

Hãy tính trước khi đọc phát biểu tổng quát. Phần lớn các ý tưởng của cuốn sách có thể thấy trong mặt phẳng: hai đường thẳng cắt nhau, hai mũi tên và hình bình hành của tổng của chúng, đường tròn đơn vị và hình elip mà một ma trận biến nó thành. Hãy vẽ hình, làm ví dụ của mục bằng bút chì, và chỉ sau đó mới đọc định lý. Một ma trận cỡ 2 hay 3 cho thấy phần lớn những gì một ma trận cỡ 1000 làm, và bạn kiểm tra được nó bằng tay.

Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn. Nhiều chứng minh trong cuốn sách này ngắn một khi bạn thấy cần dùng định lý nào ở trước. Một số chứng minh dài, như chứng minh rằng dạng bậc thang rút gọn là duy nhất và chứng minh định lý phổ. Ở lần đọc đầu, bạn có thể ghi lại định lý đó nói gì, dùng nó, và quay lại chứng minh của nó sau.

Sau đó hãy chạy chương trình Go của mục trên ví dụ của sách, và trên một ví dụ của riêng bạn. Một máy tính làm trong một giây việc mà bạn làm bằng tay mất cả ngày, nhưng nó làm việc với một số chữ số cố định. Mục 2.7, 11.6 và 13.4 cho thấy một phép tính có thể mất bao nhiêu chữ số và vì sao. Khi một chương trình và phép tính tay của bạn không khớp nhau, hãy tìm ra lý do: lý do đó thường là điều có ích nhất bạn học được trong ngày.

Đại số tuyến tính rất hợp để học cùng người khác. Hãy giải thích một chứng minh cho một người bạn, và bạn sẽ tìm ra bước mà mình chưa hiểu. Hãy so đáp án của một bài tập, và bạn sẽ thấy hai cơ sở khác nhau của cùng một không gian con đều đúng. Các câu hỏi của “Cùng trao đổi” ở cuối mỗi chương được viết cho việc này.

## Ký hiệu

Vectơ được in đậm, $\mathbf{v}$, và số được in thường, $c$. Một vectơ của $\mathbb{R}^n$ là một cột gồm $n$ số thực. Trong văn bản, nó thường được viết thành một hàng, như $(1, 2, 3)$, cho gọn. $\mathbf{u} \cdot \mathbf{v}$ là tích vô hướng và $\lVert \mathbf{v} \rVert$ là độ dài. Từ Chương 10 trở đi, $\langle \mathbf{u}, \mathbf{v} \rangle$ là một tích trong, có thể là tích vô hướng hoặc một tích trong khác. Một ma trận được ký hiệu bằng một chữ in hoa, và $a_{ij}$ là phần tử của nó ở hàng $i$ và cột $j$. $A^{\mathsf T}$ là ma trận chuyển vị, $A^{-1}$ là ma trận nghịch đảo, và $I$ là ma trận đơn vị. $\mathbb{R}^{m \times n}$ là không gian các ma trận thực có $m$ hàng và $n$ cột, $\mathcal{P}_n$ là không gian các đa thức bậc không quá $n$, và $\mathbb{F}_2$ là trường có hai phần tử. $C(A)$ và $N(A)$ là không gian cột và không gian null của $A$, $C(A^{\mathsf T})$ và $N(A^{\mathsf T})$ là không gian hàng và không gian null trái của nó, và $\operatorname{rank} A$ là hạng của nó. $\dim V$ là số chiều của $V$, và $[\mathbf{x}]_{\mathcal{B}}$ là vectơ tọa độ của $\mathbf{x}$ trong một cơ sở $\mathcal{B}$. Với một ánh xạ tuyến tính $T$, $\ker T$ là nhân, $\operatorname{im} T$ là ảnh, và $[T]_{\mathcal{C}\mathcal{B}}$ là ma trận của $T$ trong cơ sở $\mathcal{B}$ của miền xác định và cơ sở $\mathcal{C}$ của không gian đích. $\det A$ là định thức, $p_A(\lambda) = \det(\lambda I - A)$ là đa thức đặc trưng, $\operatorname{tr} A$ là vết, và $E_\lambda$ là không gian riêng ứng với trị riêng $\lambda$. $W^{\perp}$ là phần bù trực giao của một không gian con $W$, và $\hat{\mathbf{x}}$ là một nghiệm bình phương tối thiểu. Trong phân tích giá trị kỳ dị, $\sigma_1 \ge \sigma_2 \ge \dots$ là các giá trị kỳ dị. $\lVert A \rVert$ là chuẩn phổ của một ma trận, tức giá trị kỳ dị lớn nhất của nó, $\lVert A \rVert_F$ là chuẩn Frobenius, $\kappa(A)$ là số điều kiện và $A^{+}$ là giả nghịch đảo. Bản tóm tắt của mỗi chương liệt kê các ký hiệu của chương, cùng mục mà mỗi ký hiệu xuất hiện lần đầu.

Một tham chiếu như “Mục 5.6” chỉ đến một mục của cuốn sách này, còn “S23, Mục 3.3” chỉ đến một mục của S23. Mã giả đánh số các hàng và cột của một ma trận từ 1, như phần văn bản. Các chương trình Go đánh số chúng từ 0, như Go làm, và thư viện Lean cũng đánh số các phần tử của một vectơ từ 0. A2 Đại số tuyến tính nâng cao viết vectơ bằng chữ thường, như phần lớn các cuốn sách về sau, và nói rõ điều đó ở phần đầu.

## Năm phần

Phần I, Chương 1 đến 3, đưa ra các đối tượng của cuốn sách. Chương 1 nói về vectơ trong mặt phẳng, trong không gian và với $n$ thành phần, cùng tổ hợp tuyến tính, tích vô hướng, đường thẳng và mặt phẳng, và tích có hướng. Chương 2 giải các hệ tuyến tính bằng phép khử và biến đổi hàng, và đọc tập mọi nghiệm từ dạng bậc thang rút gọn. Chương 3 xem ma trận như các ánh xạ, với tích, nghịch đảo, chuyển vị và phân tích LU, và đếm các đường đi trong một đồ thị bằng lũy thừa của một ma trận. Phần II, Chương 4 đến 6, đưa ra cấu trúc nằm sau các phép tính. Chương 4 định nghĩa không gian vectơ và không gian con, trên các số thực và trên các trường khác, với mã Hamming làm ví dụ. Chương 5 chứng minh rằng mọi cơ sở của một không gian có cùng số vectơ, và tìm cơ sở của bốn không gian con cơ bản của một ma trận. Chương 6 nói về ánh xạ tuyến tính, định lý hạng và số khuyết, ma trận của một ánh xạ và phép đổi cơ sở. Phần III, Chương 7 đến 9, đưa ra định thức và trị riêng. Chương 7 xây dựng định thức từ ba quy tắc và đọc nó như một thể tích. Chương 8 tìm trị riêng và vectơ riêng, và chéo hóa một ma trận khi có thể. Chương 9 dùng chúng cho xích Markov, việc xếp hạng các trang web, ma trận Laplace của một đồ thị và hệ phương trình vi phân. Phần IV, Chương 10 và 11, thêm độ dài và góc. Chương 10 nói về tích trong, cơ sở trực chuẩn, phép chiếu và phân tích QR, và Chương 11 giải các hệ vô nghiệm theo cách tốt nhất, bằng bình phương tối thiểu. Phần V, Chương 12 đến 14, là đỉnh của cuốn sách. Chương 12 chứng minh định lý phổ cho ma trận đối xứng và nói về dạng toàn phương và ma trận xác định dương. Chương 13 đưa ra phân tích giá trị kỳ dị, cột mốc của sách, và Chương 14 dùng nó để tìm các thành phần chính của dữ liệu.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách sau. Mọi cuốn sách được nêu tên ở đây đều đã được viết.

- Phần lõi, cho mọi bạn đọc: Chương 1 đến 8 và 10.
- Một khóa học một học kỳ: Chương 1 đến 8, 10 và 11.
- Lộ trình tới A2 Đại số tuyến tính nâng cao, và qua nó tới các cuốn sách đại số còn lại: cả mười bốn chương. A3 Nhóm cũng bắt đầu từ cuốn sách này, và cần Chương 2, 3, 7 và 10.
- Lộ trình tới N2 Giải tích nhiều biến: Chương 1 đến 8 và 10 đến 12, rồi Mục 13.1 đến 13.4 cho chuẩn của một ma trận.
- Lộ trình tới D2 Tổ hợp và D3 Lý thuyết đồ thị: Chương 1 đến 5, 7, 8, 10 và 12, cùng Mục 9.3 về ma trận Laplace của một đồ thị.
- Lộ trình tới F4 Toán học hình thức: Chương 1 đến 6. Chương 9 của F4 xây dựng không gian vectơ, cơ sở và ánh xạ tuyến tính trong Lean.
- Lộ trình cho dữ liệu và tính toán: Chương 1 đến 5, 7, 8 và 10 đến 14. Lộ trình này bỏ qua Chương 6 và 9, mà bạn có thể đọc sau. Qua A2 và N2, nó dẫn tới C1 Giải tích số, C3 Đại số tuyến tính số và P2 Thống kê.
