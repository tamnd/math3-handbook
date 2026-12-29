---
title: "Cách dùng cuốn sách này"
source: content/D9-boolean-functions/00-front/01-d9-how-to-use.md
source_hash: "39eacd86"
translator: agent
reviewed_by: ""
---

Một câu lạc bộ bỏ phiếu có hoặc không về một câu hỏi mà hai bên ngang nhau, nên hãy coi mỗi lá phiếu là một lần tung đồng xu cân đối. Một chiếc máy đọc các phiếu. Nó đọc đúng mỗi phiếu với xác suất $\frac34$, và các lỗi của nó ở những phiếu khác nhau là độc lập. Kết quả của máy trùng với kết quả của câu lạc bộ với xác suất bao nhiêu?

Câu trả lời phụ thuộc vào quy tắc bỏ phiếu. Bảng dưới đây có năm quy tắc. Trong mỗi quy tắc, “có” và “không” có cơ hội như nhau. Cột cuối là xác suất để một phiếu cho trước quyết định kết quả khi các phiếu khác là ngẫu nhiên. Với hàm độc tài, đó là phiếu của nhà độc tài.

| Quy tắc | Cùng kết quả | Một phiếu quyết định |
| --- | --- | --- |
| Một thành viên quyết định (nhà độc tài) | 0.7500 | 1 |
| Đa số của 3 phiếu | 0.7031 | 0.5 |
| Đa số của 9 phiếu | 0.6776 | 0.2734 |
| Ba ủy ban, mỗi ủy ban 3 người, rồi lấy đa số của ba kết quả | 0.6607 | 0.25 |
| Số phiếu “không” trong 9 phiếu là số chẵn | 0.5010 | 1 |

Nhà độc tài là quy tắc an toàn nhất trước các lỗi, nhưng nó trao mọi quyền lực cho một thành viên. Quy tắc cuối cùng hầu như không hơn gì một đồng xu. Với đa số của một số lớn các phiếu, xác suất tiến tới $\frac23$. Một quy tắc của một câu lạc bộ lớn có thể cho hai bên cơ hội như nhau, cho mỗi thành viên ít quyền lực, mà vẫn đạt xác suất $0.7$ không? Câu trả lời là không: có một mức nhỏ cố định, và mỗi quy tắc cho mọi thành viên ít quyền lực hơn mức này đều nằm dưới $0.7$. Đây là một trường hợp của cột mốc của cuốn sách này, định lý nói rằng hàm đa số là ổn định nhất. Mossel, O'Donnell và Oleszkiewicz công bố chứng minh vào năm 2010.

Chứng minh dùng các phần của các Chương 1, 2, 4, 6, 9 và 10. Nó viết một quy tắc bỏ phiếu thành một đa thức của các phiếu. Nó đo quyền lực của mỗi phiếu và tác động của các lỗi ngẫu nhiên. Cuối cùng nó thay các phiếu bằng các biến ngẫu nhiên Gauss. @fig:d9-chapter-graph cho thấy mười chương và cách chúng phụ thuộc vào nhau.

::: figure fig:d9-chapter-graph {fig=d9-front-chapter-graph width=0.95}
Mười chương của cuốn sách này, với tên ngắn. Các khung của cùng một phần có chung một màu, và khung viền dày đánh dấu Chương 10, chương có cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng một chương mà từ đó có một đường đi theo các mũi tên tới nó, và hình không vẽ mũi tên cho cách dùng như vậy. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Một hàm Boole nhận $n$ bit và cho một bit. Một quy tắc bỏ phiếu là một hàm như vậy, và một mạch số hay một câu hỏi cho một cơ sở dữ liệu cũng thế. Một tính chất của đồ thị cũng là một hàm như vậy, vì một đồ thị là một danh sách các bit, mỗi cặp đỉnh một bit. Có $2^{2^n}$ hàm như thế, nên một bảng giá trị sớm không còn nói gì với ta nữa.

Ý tưởng của cuốn sách này là viết hai giá trị thành $1$ và $-1$, rồi khai triển hàm theo các tích của những biến của nó. Chẳng hạn, đa số của ba phiếu là

$$ \tfrac12 x_1 + \tfrac12 x_2 + \tfrac12 x_3 - \tfrac12 x_1 x_2 x_3 . $$

Đây là một khai triển Fourier có hữu hạn số hạng. Các hệ số của nó cho thấy ngay mỗi phiếu có giá trị bao nhiêu và các lỗi làm hại kết quả đến mức nào. Chúng cũng cho thấy có thể học được hàm từ các ví dụ ngẫu nhiên hay không. Sau đó cũng công cụ nhỏ này chứng minh các định lý của những lĩnh vực trông rất xa nhau. Các ví dụ là định lý Arrow về các cuộc bầu cử, một phép thử tìm ra lỗi trong một bảng bằng ba câu hỏi, và các ngưỡng sắc của đồ thị ngẫu nhiên.

Khi học xong cuốn sách, bạn có thể:

- viết khai triển Fourier của một hàm trên các bit, và đọc từ đó giá trị trung bình, phương sai và các độ ảnh hưởng của hàm;
- tính các độ ảnh hưởng, và dùng bất đẳng thức Poincaré cùng bất đẳng thức đẳng chu theo cạnh;
- so sánh độ nhạy, độ nhạy theo khối, chứng chỉ, cây quyết định và bậc, và chứng minh định lý Huang;
- tính độ ổn định với nhiễu, và chứng minh định lý Arrow;
- thử bằng ba câu hỏi xem một hàm có gần một hàm chẵn lẻ không;
- học một hàm từ các ví dụ ngẫu nhiên khi trọng lượng Fourier của nó nằm ở các bậc thấp, và tìm các hệ số lớn của nó bằng các câu hỏi;
- chứng minh bất đẳng thức siêu co, và dùng nó cho các chuẩn, các đuôi và các tập nhỏ;
- chứng minh rằng một hàm cân bằng của $n$ bit có một bit với độ ảnh hưởng ít nhất là $c \ln n / n$, và đưa ra một ví dụ trong đó không bit nào có độ ảnh hưởng lớn hơn nhiều;
- xấp xỉ một hàm có tổng độ ảnh hưởng nhỏ bằng một hàm của ít bit;
- chứng minh rằng một tính chất tăng có đủ đối xứng thì có ngưỡng sắc, nếu xác suất tới hạn của nó không quá nhỏ;
- thay các bit ngẫu nhiên bằng các biến Gauss trong một đa thức bậc thấp;
- chứng minh rằng hàm đa số là ổn định nhất, và dùng điều đó cho các cuộc bầu cử và cho việc xấp xỉ các lát cắt cực đại.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất hoặc năm thứ hai cao học đã học xong D4 Phương pháp xác suất. Sinh viên khoa học máy tính và sinh viên xác suất đều dùng được. Người lớn học ở nhà cũng dùng được sách, vì mỗi bài tập đều có lời giải. D24 Độ phức tạp mạch và chứng minh và D25 Chứng minh kiểm tra được theo xác suất bắt đầu từ cuốn sách này.

Bạn cần những phần sau của các cuốn sách trước.

- Từ D4: đồ thị ngẫu nhiên và các ngưỡng của chúng ở Chương 4, bất đẳng thức Harris ở Mục 8.2, và xác suất tới hạn cùng định lý Park-Pham ở Chương 12. Chương 8 của cuốn sách này dùng tất cả những phần đó.
- Từ P1: kỳ vọng, phương sai và các bất đẳng thức Markov, Chebyshev và Jensen ở Chương 4. Chương 7 có các biến độc lập và bất đẳng thức Cauchy-Schwarz, Chương 8 có kỳ vọng có điều kiện, và Mục 10.3 có các cận Chernoff và Hoeffding.
- Từ P3: định lý giới hạn trung tâm ở Mục 6.7, các vectơ Gauss và phương pháp thay thế ở Chương 7, và kỳ vọng có điều kiện ở Chương 9. Sự hội tụ yếu nằm ở Chương 5, và các hàm đặc trưng nằm ở Chương 6. Mục 4.3 và các Chương 9 và 10 của cuốn sách này cần chúng, còn các chương khác hầu như không cần.
- Từ N6: định lý hội tụ bị trội ở Mục 6.4, định lý Fubini ở Mục 7.4, và các không gian $L^p$ cùng các bất đẳng thức Hölder và Minkowski ở Chương 8.
- Từ A1: vết là tổng của các trị riêng ở Mục 8.6, các cơ sở trực chuẩn ở Mục 10.2, và các ma trận đối xứng ở Chương 12. Từ D3: các trị riêng của đồ thị và tính đan xen ở Mục 10.5. Chương 3 của cuốn sách này cần các ma trận.

Bạn không cần lý thuyết độ phức tạp, lý thuyết nhóm hay lý thuyết độ đo trên các không gian tổng quát. Một số mục có nhắc tới chúng, nhưng không chứng minh nào cần chúng. Nếu một chứng minh dùng thêm một sự kiện từ một cuốn sách trước, văn bản nêu chỗ của nó. Hãy làm bài kiểm tra @sec:d9-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi với các số nhỏ, chẳng hạn chín người bỏ phiếu hay một bảng có một ô sai. Bạn kiểm tra được các dữ kiện bằng tay hoặc bằng vài dòng chương trình. Chương giải thích câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Các mục. Một khái niệm tổng quát được gặp lần đầu trên một hàm mà bạn đã biết. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời.
4. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
5. Các chương trình. Chúng được viết bằng ngôn ngữ Go, trong thư mục `examples/D9` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số trong văn bản. Phần lớn chương trình nhận bảng giá trị của một hàm và tính bằng các phân số chính xác.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có các đặc trưng của nhóm hữu hạn, các độ đo Gauss và định lý giới hạn trung tâm. Vào tháng 12 năm 2026 chúng tôi không tìm thấy ở đó độ ảnh hưởng, toán tử nhiễu hay tính siêu co, nên phần lớn các định lý của cuốn sách này vẫn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. F1 dạy cách đọc Lean, từ Mục 1.6 trở đi.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Từ 15 đến 20 bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) đánh dấu một bài toán dài hơn, đi từng bước tới một định lý nằm ngoài văn bản. Mỗi bài tập đều có lời giải.

## Ba loại phát biểu

Môn học này còn trẻ, và một số định lý của nó có chứng minh dài. Vì vậy cuốn sách xếp các phát biểu của nó thành ba loại.

- Phần lớn các định lý có chứng minh đầy đủ ở đây, hoặc trong một cuốn sách trước mà văn bản nêu tên.
- Một số định lý được phát biểu mà không chứng minh. Văn bản nói rằng chúng “chỉ được phát biểu”, và nêu nguồn. Không chứng minh nào của cuốn sách này lặng lẽ dựa vào một định lý như vậy. Nếu một phát biểu cần đến nó, giả thiết ấy nằm trong phát biểu, viết bằng lời. Với một giả thuyết còn mở cũng vậy, chẳng hạn giả thuyết trò chơi duy nhất ở Mục 10.7.
- Một số câu hỏi còn mở. Từ “mở” luôn đi kèm một ngày tháng, vì lĩnh vực này tiến nhanh. Một kết quả mới chỉ có dưới dạng bản thảo được gọi là một tuyên bố. Văn bản cho ngày tháng của nó, và không chứng minh nào dùng nó.

## Cách đọc

Hãy thử mỗi định lý trên các hàm nhỏ. Một vài hàm trong số đó trở lại trong nhiều chương.

- Hàm độc tài $x_1$, hàm chẵn lẻ $x_1 x_2 \cdots x_n$, và các hàm AND và OR.
- Đa số của 3, 5, 7 và 9 bit.
- Hàm bộ lạc: có nhiều nhóm người bỏ phiếu, và kết quả là “đúng” nếu trong một nhóm mọi người đều nói “đúng”.
- Tích trong modulo 2, hàm có mọi hệ số Fourier cùng một độ lớn.
- Hàm địa chỉ, trong đó một vài bit nêu vị trí của bit làm kết quả.
- Tính chất liên thông của một đồ thị ngẫu nhiên, hay tính chất có một tam giác.

Ba thói quen sẽ có ích. Thứ nhất, hãy tính khai triển của một hàm mới trên hai hoặc ba bit trước khi đọc một định lý về nó. Thứ hai, hãy xem một hàm có thể nhận những giá trị nào. Một định lý cho các hàm có giá trị $1$ và $-1$ có thể sai với các hàm thực, và mỗi phát biểu đều nói nó nói về loại hàm nào. Thứ ba, hãy để ý các hằng số. Nhiều định lý có một hằng số $C$ không phụ thuộc vào $n$. Khi thay $n = 1000$ vào một cận như vậy, bạn thấy được nó nói lên bao nhiêu.

## Ký hiệu

Hình lập phương $\{-1, 1\}^n$ luôn có xác suất đều, trừ khi văn bản nói khác. Giá trị $-1$ là “đúng” và ứng với bit 1, còn giá trị $1$ là “sai” và ứng với bit 0. Lúc đầu điều này trông lạ, nhưng nhờ đó tích của các dấu là tổng của các bit modulo 2. Một hàm Boole có giá trị trong $\{-1, 1\}$, hoặc trong $\{0, 1\}$ nếu văn bản nói như vậy.

Với các điểm $x$ và $y$ của hình lập phương, $xy$ là điểm có các tọa độ $x_i y_i$. Điểm $x^{\oplus i}$ là $x$ với dấu của $x_i$ được đổi. Đặc trưng của một tập $S$ là $\chi_S(x) = \prod_{i \in S} x_i$, và hệ số Fourier là $\hat f(S) = \mathbb{E}[f \chi_S]$. Tích trong là $\langle f, g \rangle = \mathbb{E}[fg]$, và chuẩn là $\|f\|_p = \mathbb{E}[|f|^p]^{1/p}$. Cả hai dùng trung bình chứ không dùng tổng. Số $W^k[f]$ là tổng các bình phương $\hat f(S)^2$ trên các tập $S$ có $k$ phần tử.

$\operatorname{Inf}_i[f]$ là độ ảnh hưởng của bit $i$, và $\mathbf{I}[f]$ là tổng của mọi độ ảnh hưởng. Chữ $\rho$ là hệ số tương quan của hai đầu vào, và $T_\rho$ là toán tử nhiễu. Nếu mỗi bit bị đổi với xác suất $\delta$, thì $\rho = 1 - 2\delta$. Trong ví dụ về các phiếu, $\delta = \frac14$ và $\rho = \frac12$. Độ đo lệch trên hình lập phương là $\mu_p$, và độ đo Gauss chuẩn tắc trên $\mathbb{R}^n$ là $\gamma_n$.

Lôgarit $\ln$ là lôgarit tự nhiên, còn $\log_2$ ghi rõ cơ số. $O(\cdot)$ trong một phát biểu che một hằng số không phụ thuộc vào thứ gì khác, trừ khi phát biểu nói khác. Một số sách viết $f\colon \{0, 1\}^n \to \{0, 1\}$ và dùng $(-1)^{x \cdot y}$ cho các đặc trưng. Mục 1.2 có bảng chuyển đổi. Một chỉ dẫn như “D4, Mục 8.2” trỏ tới một mục của D4.

## Bốn phần

Phần I, các Chương 1 đến 3, có ngôn ngữ và những định lý đầu tiên. Chương 1 xây dựng khai triển Fourier. Chương 2 đo xem mỗi bit quyết định bao nhiêu, và tìm các tập có biên nhỏ nhất trong hình lập phương. Chương 3 so sánh nhiều số đo của một hàm. Nó kết thúc bằng định lý mà Huang chứng minh vào năm 2019, sau khi câu hỏi đã mở khoảng ba mươi năm.

Phần II, các Chương 4 và 5, dùng khai triển cùng với đại số và phần xác suất của P1 và P3. Chương 4 nghiên cứu các hàm dưới những lỗi ngẫu nhiên và chứng minh định lý Arrow, trước hết bằng một công thức cho xác suất của một kết quả hợp lý. Chương 5 thử xem một bảng có phải là một hàm chẵn lẻ không, và học các hàm từ các ví dụ và từ các câu hỏi.

Phần III, các Chương 6 đến 8, có công cụ sâu hơn. Chương 6 chứng minh bất đẳng thức siêu co: nhiễu làm một hàm phẳng hơn theo một nghĩa mạnh. Chương 7 rút ra từ đó hai định lý. Một hàm cân bằng có một bit với độ ảnh hưởng ít nhất là $c \ln n / n$. Một hàm có tổng độ ảnh hưởng nhỏ phụ thuộc vào ít bit, với một sai số nhỏ. Chương 8 áp dụng điều này cho đồ thị ngẫu nhiên và chứng minh rằng nhiều tính chất xuất hiện trong một khoảng ngắn của $p$.

Phần IV, các Chương 9 và 10, đi tới giới hạn. Chương 9 chỉ ra rằng một đa thức bậc thấp không có bit nào ảnh hưởng lớn thì không phân biệt được các bit ngẫu nhiên với các biến Gauss. Chương 10 giải câu hỏi về độ ổn định trong không gian Gauss, nơi một nửa không gian là tập tốt nhất, rồi mang câu trả lời về hình lập phương.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các chứng minh trong các mục của nó dùng đến, và chương trình của @fig:d9-chapter-graph kiểm tra điều này theo từng mục. Các lộ trình bỏ qua mục đầu tiên của mỗi chương, mục có câu hỏi mở đầu. Bạn cũng nên đọc mục đó: nó không cần gì trước, và nó nói vì sao có chương ấy.

- Lộ trình ngắn nhất tới cột mốc: Mục 1.2 đến 1.6, 2.2 đến 2.4, 2.8, 4.2 và 4.3. Tiếp theo là Mục 6.2, 6.3, 6.8, 9.2, 9.3, 9.5 đến 9.8 và 10.2 đến 10.5.
- Định lý Huang và các số đo của một hàm: Mục 1.2 đến 1.5, 2.2, 2.3 và 3.2 đến 3.8.
- Bầu cử: Mục 1.2 đến 1.6, 2.2 đến 2.5, 2.8 và 4.2 đến 4.6. Tiếp theo là Mục 6.2, 6.3, 6.7, 6.8, 9.2, 9.3, 9.5 đến 9.8 và 10.2 đến 10.6.
- Phép thử và việc học: Mục 1.2 đến 1.6, 2.2, 2.3, 2.5 và 3.2. Tiếp theo là Mục 4.2 đến 4.4, 4.7 và 5.2 đến 5.9.
- Độ ảnh hưởng và junta: Mục 1.2 đến 1.5, 2.2 đến 2.4, 2.6, 2.7, 3.2, 3.4 và 4.2. Tiếp theo là Mục 5.5, 6.2 đến 6.5, 7.2, 7.3 và 7.5 đến 7.7.
- Ngưỡng sắc: Mục 1.2 đến 1.5, 2.2 đến 2.4, 2.8 và 4.2. Tiếp theo là Mục 6.2, 6.3, 6.8, 7.2 và 8.2 đến 8.6.
- Độ nhạy với nhiễu: Mục 1.2 đến 1.6, 2.2, 2.3, 2.7, 4.2, 4.3 và 4.8. Tiếp theo là Mục 6.2 đến 6.5, 7.3 và 7.4.
- Lát cắt cực đại: lộ trình ngắn nhất tới cột mốc, rồi Mục 10.7.
- Một khóa học một học kỳ: Mục 1.2 đến 1.6, 2.2 đến 2.8, 3.2, 3.3 và 3.5 đến 3.8. Tiếp theo là Mục 4.2 đến 4.6, 5.2, 5.3, 5.5 và 5.6. Cuối cùng là Mục 6.2, 6.3, 6.7, 6.8, 7.2, 7.5, 7.6 và 8.2 đến 8.5.
