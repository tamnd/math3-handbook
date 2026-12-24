---
title: "Cách dùng cuốn sách này"
source: content/G9-differential-topology/00-front/01-g9-how-to-use.md
source_hash: "c5baeede"
translator: agent
reviewed_by: ""
---

Hãy vẽ hai đường cong đóng trong mặt phẳng sao cho ở mỗi điểm chung chúng cắt nhau theo một góc khác không, rồi đếm số điểm cắt. Số này luôn chẵn. Trên một mặt xuyến, nó không nhất thiết chẵn: một đường tròn quanh ống và một đường tròn quanh lỗ cắt nhau đúng một lần. Bạn có thể đẩy, kéo giãn và uốn cong cả hai đường tròn, và các điểm cắt mới xuất hiện rồi biến mất theo từng cặp. Vì vậy luôn còn lại một điểm cắt. Con số này gắn với mặt xuyến chứ không gắn với hình vẽ.

Bây giờ hãy đặt mặt xuyến đứng trên bàn như một bánh xe, và để nước dâng lên quanh nó. Phần nằm dưới nước lúc đầu là một đĩa, rồi là một hình vành khăn, rồi là một mặt xuyến có một lỗ thủng, và cuối cùng là cả mặt xuyến. Hình dạng của nó chỉ thay đổi bốn lần, khi nước đi qua bốn điểm mà tại đó mặt phẳng tiếp xúc nằm ngang. Như vậy một hàm trên một đa tạp cho bạn biết cách dựng đa tạp đó từ các mảnh đơn giản, mỗi mảnh ứng với một điểm tới hạn.

Cuốn sách này nối hai ý tưởng đó lại. Nó cắt một đa tạp thành các mảnh bằng một hàm, và đếm xem các mảnh gặp nhau thế nào. Khi các con số cho phép, hai mảnh triệt tiêu lẫn nhau và ta có thể bỏ cả hai. Cột mốc là một định lý của Smale vào khoảng năm 1960. Một đa tạp trơn đóng có số chiều từ 6 trở lên và có kiểu đồng luân của một mặt cầu thì đồng phôi với mặt cầu. @fig:g9-chapter-graph cho thấy mười một chương của cuốn sách và năm cách đọc chúng.

::: figure fig:g9-chapter-graph {fig=g9-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này, với tên gọi ngắn, trong các dải cho bốn phần. Ở mỗi cột, một hàng có một ô vuông cho mỗi mục của chương, theo thứ tự từ trái sang phải. Một ô được tô là một mục của lộ trình đọc mà cột nêu tên, và một ô trống là một mục mà lộ trình bỏ qua. Không mục nào dùng một mục đứng sau nó, nên hãy đọc mọi lộ trình từ trên xuống dưới.
:::

## Vì sao nên đọc

G4 Đa tạp đã cho bạn các đối tượng của môn học này, và G5 Tôpô đại số đã cho bạn các nhóm để phân biệt các không gian. Cuốn sách này hỏi các nhóm đó cho ta biết được bao nhiêu. Nếu hai đa tạp có cùng đồng điều và cùng nhóm cơ bản, chúng có vi phôi với nhau không? Trong số chiều 2, câu trả lời là có đối với các mặt đóng. Trong số chiều cao, một dạng cẩn thận của câu hỏi có một câu trả lời tốt. Chứng minh thì dài, nhưng nó chỉ cần những công cụ mà bạn có thể thấy hoạt động trên các mặt.

Công cụ thứ nhất là vị trí tổng quát. Hai đường cong trong không gian hầu như không bao giờ gặp nhau, và hai đường cong trong mặt phẳng hầu như không bao giờ chạm nhau mà không cắt nhau. Định lý Sard biến các từ “hầu như không bao giờ” thành một chứng minh. Công cụ thứ hai là phép đếm các giao điểm, modulo 2 hoặc có dấu. Công cụ thứ ba là một hàm có các điểm tới hạn đơn giản, mà Marston Morse nghiên cứu từ năm 1925.

Câu trả lời cũng chứa một điều bất ngờ. Năm 1956 John Milnor tìm ra các đa tạp đồng phôi với mặt cầu 7 chiều mà không vi phôi với nó. Vì vậy từ “đồng phôi” trong cột mốc không thể đổi thành “vi phôi”. Chương cuối có một điều bất ngờ khác: có thể lộn mặt trong của một mặt cầu trong không gian ra ngoài mà không tạo nếp gãy, nếu cho phép mặt cầu đi xuyên qua chính nó.

Khi học xong cuốn sách, bạn có thể:

- quyết định một ánh xạ phải trơn đến mức nào để có định lý Sard, và nhúng mọi đa tạp vào một không gian Euclid;
- đẩy nhẹ một ánh xạ để nó hoành với một đa tạp con;
- tính các số giao, các số móc nối và các bậc, modulo 2 và có dấu;
- chứng minh định lý Poincaré và Hopf về các không điểm của trường vectơ trong mọi số chiều;
- mở rộng một phép đẳng luân (isotopy) ra cả đa tạp bao quanh, và dán các đa tạp sao cho kết quả không phụ thuộc vào các lựa chọn;
- đọc kiểu đồng luân của một đa tạp từ một hàm Morse;
- cắt một đa tạp thành các quai, trượt và khử các quai, và tính đồng điều từ chúng;
- quyết định trong số chiều thấp hai đa tạp có cobordant hay không, tức là có cùng nhau làm thành biên của một đa tạp compact hay không, và biến một lớp ánh xạ thành một đa tạp con có khung pháp;
- theo dõi từng bước trong chứng minh của định lý h-cobordism, và nói điều kiện số chiều ít nhất là 6 được dùng ở đâu;
- dựng các mặt cầu 7 chiều có cấu trúc trơn khác, và chứng minh rằng chúng khác nhau;
- chứng minh rằng có thể lộn mặt trong của một mặt cầu trong không gian ra ngoài.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên cao học đã học xong G4 Đa tạp và G5 Tôpô đại số. Sách cũng dành cho người lớn tự học, cùng bạn bè hay trong một nhóm học. Bốn cuốn sách sau bắt đầu trực tiếp từ cuốn này: G18 Tôpô chiều thấp, G28 Lý thuyết phẫu thuật, G29 Kỳ dị và G36 Lý thuyết Floer.

Bạn không cần các lớp đặc trưng, các nhóm đồng luân ngoài nhóm thứ nhất, hay độ cong của một đa tạp Riemann. Bạn cần các phần sau của hai cuốn sách.

- Từ G4: các Chương 1 đến 6 cho đa tạp, ánh xạ, phép nhúng, phân hoạch đơn vị, dòng và phân thớ vectơ. Hãy đọc cả các Mục 7.1 đến 7.4 cho mêtric và gradient, và Mục 12.7 cho các nhóm SU(2) và SO(3). Các Chương 8 đến 10 là cho dạng vi phân, định hướng, định lý Stokes, đối đồng điều de Rham và bậc.
- Từ G5: các Chương 1 đến 11 cho nhóm cơ bản, không gian phủ, phức CW, đồng điều, đối đồng điều, tích cup và đối ngẫu Poincaré. Hãy đọc cả các Mục 12.1 đến 12.4 về số Lefschetz, cho Chương 4.

Bạn có thể bỏ qua các mục Liên kết của cả hai cuốn, Chương 11 của G4 về các phân lá, và các Mục 8.7 và 8.8 của G4. Từ mục Liên kết 4.8 của G4, chỉ cần đọc mệnh đề về phép tam giác hóa. Bao đóng của cuốn sách này cũng chứa A1 đến A4, F1, F3, G1, N1 đến N3, và các tập phổ thông trừ S22. Hãy làm bài kiểm tra @sec:g9-are-you-ready trước. Bài mất khoảng một giờ. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi. Thường thì câu hỏi là về các đường cong trong mặt phẳng hay trên một mặt.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Một ý tưởng mới được thấy lần đầu trong số chiều 1 hoặc 2, nơi một hình vẽ đã là một chứng minh. Sau đó là các định nghĩa, các định lý và một trường hợp trong một số chiều không vẽ được hình. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Một mục gần cuối mỗi chương đưa ra các thuật toán với chương trình trong ngôn ngữ Go. Ví dụ là các số móc nối từ một hình vẽ, đồng điều của một phân tích quai và các điểm tới hạn của một hàm trên một mặt xuyến. Các chương trình nằm trong thư mục `examples/G9` của mã nguồn cuốn sách, cùng với các phép thử kiểm tra những con số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó cho đến nay có ít tôpô vi phân. Mỗi chương nối các định lý của nó với Mathlib khi chúng có ở đó, và nói định lý nào không có. Mỗi chương có một bài tập bằng Lean. F1, Chương 12 dạy cách đọc Lean.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và sách kinh điển. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng cần cả một cuốn sách về các công cụ khác. Định lý ký số, mà các Chương 8 và 10 dùng, là một định lý như vậy. Sự phân loại của Kervaire và Milnor trong Chương 10 là một định lý khác. Sách đánh dấu từng định lý đó và cho biết có thể tìm chứng minh ở đâu. Tên của mỗi định lý cho biết nó đúng trong những số chiều nào.

Năm chương kết thúc bằng một mục có tên bắt đầu bằng “Liên kết”. Mục này cho thấy chỗ chương đó gặp một cuốn sách về sau. Không mục nào khác dùng nó, và @fig:g9-chapter-graph không vẽ nó.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì, và vẽ bên cạnh nó trường hợp của một đường cong trong một mặt. Trong nhiều chứng minh ở đây có một đối tượng được dịch chuyển. Với mỗi chứng minh như vậy, hãy viết ra ba điều: cái gì di chuyển, họ chuyển động nào được dùng, và cái gì đứng yên. Một chứng minh bằng vị trí tổng quát thường sai nhất ở điều thứ ba.

Đừng quá tin vào một hình vẽ 2 chiều. Trong một mặt, hai đường cong cắt nhau hai lần với hai dấu trái ngược thường có thể kéo rời khỏi nhau. Cùng bước đó trong số chiều 4 có thể thất bại. Trong một đa tạp đơn liên có số chiều từ 6 trở lên, nó lại làm được khi cả hai đa tạp con có đối chiều ít nhất 3. Lý do là một cái đĩa: một đĩa ở vị trí tổng quát không tự cắt khi số chiều ít nhất là 5. Ở mỗi bước, hãy hỏi nó cần số chiều nào.

Ba từ nghe giống nhau trong lời nói hằng ngày, và cuốn sách này không bao giờ lẫn chúng. Hai ánh xạ đồng luân khi có thể biến dạng ánh xạ này thành ánh xạ kia qua các ánh xạ liên tục. Hai phép nhúng đẳng luân khi có một họ trơn các phép nhúng nối chúng. Hai đa tạp vi phôi khi có một ánh xạ trơn với nghịch đảo trơn nối chúng. Một đường tròn thắt nút trong không gian đồng luân với một đường tròn bình thường, nhưng không đẳng luân với nó, mặc dù cả hai đều vi phôi với $S^1$.

Một vài ví dụ trở lại trong nhiều chương. Hãy thử mỗi định nghĩa mới và mỗi định lý trên các ví dụ này.

- Mặt xuyến đứng trên bàn, với độ cao là hàm số. Nó có bốn điểm tới hạn.
- Mặt phẳng xạ ảnh, nơi một đường thẳng sau một phép đẩy nhẹ luôn cắt đường thẳng ban đầu tại một số lẻ điểm, nếu hai đường hoành với nhau.
- Mặt phẳng xạ ảnh phức $\mathbb{C}P^2$, nơi hai đường thẳng cắt nhau đúng một lần và luôn với dấu $+1$.
- Vòng móc Hopf (Hopf link), hai đường tròn trong $S^3$ với số móc nối $1$ hoặc $-1$, và ánh xạ Hopf $S^3 \to S^2$, có các thớ là những đường tròn như vậy.
- Các không gian thấu kính, là hai khối xuyến đặc được dán theo biên của chúng.
- Các phân thớ có thớ là mặt cầu $S^3$ trên $S^4$. Một số trong chúng là các mặt cầu 7 chiều với một cấu trúc trơn mới.
- Ma trận $E_8$, một dạng có hạng 8 với định thức 1, từ đó Chương 10 dựng một mặt cầu khác như vậy.

Hãy tính theo hai cách. Một số giao là một phép đếm các điểm, và nó thường cũng là một định thức hay một tích phân. Một đặc trưng Euler là một tổng theo các ô, theo các điểm tới hạn hay theo các không điểm của một trường vectơ. Hãy làm một trường hợp nhỏ bằng tay trước khi chạy chương trình của chương.

## Ký hiệu

$M$, $N$ và $P$ là các đa tạp trơn không có biên, có số chiều $m$, $n$ và $p$. $X$ là một đa tạp có thể có biên $\partial X$, và $\partial f$ là thu hẹp của một ánh xạ $f$ trên $\partial X$. $Z$ là một đa tạp con của đích của một ánh xạ. Nó được nhúng, và là một tập con đóng, trừ khi sách nói khác. Một đa tạp đóng là một đa tạp compact không có biên, như trong G5.

Dấu $f \pitchfork Z$ nói rằng $f$ hoành với $Z$, như trong G4. $I_2(f, Z)$ là số giao modulo 2, và $I(f, Z)$ là số giao có dấu. Với hai đa tạp con, sách cũng viết $S \cdot T$. $\deg_2$ và $\deg$ là hai loại bậc, $\operatorname{ind}_p(v)$ là chỉ số của không điểm $p$ của trường vectơ $v$, và $\operatorname{lk}(K, L)$ là một số móc nối. $\nu(Z)$ là phân thớ pháp của $Z$ trong đa tạp bao quanh nó.

Từ Chương 6 trở đi, $f$ thường là một hàm Morse. $\lambda$ luôn là một chỉ số, của một điểm tới hạn hay của một quai, và $c_\lambda$ là số các điểm tới hạn có chỉ số $\lambda$. $\xi$ là một trường vectơ kiểu gradient, và $M_a$ là tập các điểm có $f \leq a$. $D^k$ là đĩa đơn vị đóng của $\mathbb{R}^k$, có biên $S^{k-1}$. Một quai có chỉ số $\lambda$ là tích $D^\lambda \times D^{n-\lambda}$. Một cobordism được viết là $(W; V, V')$, và ở đó $n$ là số chiều của $W$.

$M \mathbin{\#} N$ là tổng liên thông, và $-M$ là $M$ với định hướng ngược lại. $\mathfrak{N}_n$ và $\Omega_n$ là các nhóm cobordism không có và có định hướng. $\sigma(M)$ là ký số của một đa tạp đóng định hướng có số chiều là một bội của 4. $\Theta_n$ là nhóm các mặt cầu đồng luân $n$ chiều. Trong Chương 11, $J^r(M, N)$ là không gian các jet cấp $r$, và $\mathcal{R}$ là một quan hệ vi phân.

Hai quy tắc quyết định mọi dấu. Với biên của một đa tạp định hướng, vectơ hướng ra ngoài đứng đầu, như trong G4. Với một nghịch ảnh $f^{-1}(Z)$, không gian pháp đứng đầu. Chương 4 in lại cả hai quy tắc cùng một bảng các dấu suy ra từ chúng. Các sách khác chọn những quy tắc khác, nên hãy so sánh các quy tắc trước khi bạn so sánh một dấu. Một tham chiếu như “G4, Mục 4.6” chỉ đến một mục của G4.

## Bốn phần

Phần I, các Chương 1 và 2, là về vị trí tổng quát. Chương 1 chứng minh định lý Sard cho các ánh xạ chỉ có hữu hạn đạo hàm, cho thấy số đạo hàm trong đó không thể giảm, và nhúng mọi đa tạp vào một không gian Euclid. Chương 2 dịch chuyển các ánh xạ cho đến khi chúng hoành, kể cả tại biên và kể cả khi một phần được giữ cố định.

Phần II, các Chương 3 và 4, đếm các giao điểm. Chương 3 đếm modulo 2. Nó cho thấy một siêu mặt đóng liên thông cắt không gian thành hai phần, và một đường thẳng có thể chia đôi cùng lúc hai tập bị chặn trong mặt phẳng. Chương 4 đếm có dấu. Nó chứng minh rằng bậc phân loại các ánh xạ đến một mặt cầu cùng số chiều, và các chỉ số của một trường vectơ có tổng bằng đặc trưng Euler.

Phần III, các Chương 5 đến 8, tháo rời các đa tạp. Chương 5 nghiên cứu lân cận của một đa tạp con, và làm cho phép dán và tổng liên thông trở nên chính xác. Chương 6 đọc kiểu đồng luân của một đa tạp từ một hàm. Chương 7 làm dày các ô của Chương 6, và tìm ra một phân loại thứ hai của các mặt đóng. Chương 8 gọi hai đa tạp là bằng nhau khi chúng cùng nhau làm biên của một đa tạp thứ ba, và từ quan hệ này dựng nên các nhóm.

Phần IV, các Chương 9 đến 11, là về các mặt cầu. Chương 9 chứng minh định lý h-cobordism và cột mốc. Chương 10 dựng các mặt cầu của Milnor và tập hợp các sự kiện đã biết về cấu trúc trơn. Chương 11 đi một con đường khác: nó cho thấy các phép dìm rất mềm dẻo, và một câu hỏi về đạo hàm của chúng quyết định những phép dìm nào có thể biến dạng thành nhau.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục cần cho các định nghĩa, định lý và chứng minh trong các mục của lộ trình đó. Chương trình của @fig:g9-chapter-graph kiểm tra điều này theo từng mục. Một ví dụ hay một nhận xét có thể dẫn đến một mục nằm ngoài lộ trình. Bạn có thể bỏ qua ví dụ hay nhận xét đó, hoặc đọc sau.

- Cột mốc: các Mục 1.1, 1.2, 1.6, 1.7, 2.1 đến 2.6, 3.1, 3.2, 4.1 đến 4.4 và 4.8. Sau đó là các Mục 5.1 đến 5.7, 6.1 đến 6.5, 7.1 đến 7.6 và 9.1 đến 9.7.
- Lộ trình đến các mặt cầu lạ: các mục của cột mốc, thêm các Mục 4.5 đến 4.7, 7.7, 7.8, 8.1, 8.2 và 8.6, mỗi mục ở đúng vị trí theo thứ tự của sách, và Chương 10.
- Lộ trình đến G18 Tôpô chiều thấp: các Mục 1.1, 1.2, 1.6 và 1.7, Chương 2, các Mục 3.1, 3.2, 4.1 đến 4.4, 4.6 và 4.8, và các Chương 5 đến 7.
- Lộ trình đến G28 Lý thuyết phẫu thuật: các Chương 1 và 2, các Mục 3.1 và 3.2, và các Chương 4 đến 10.
- Lộ trình đến G29 Kỳ dị: các Chương 1 và 2, các Mục 5.1 đến 5.5 và 5.8, và Chương 6.
- Lộ trình đến G36 Lý thuyết Floer: các Chương 1 và 2, các Mục 3.1, 3.2, 4.1 đến 4.8 và 5.1 đến 5.7, Chương 6, và các Mục 7.1 đến 7.6.
- Nguyên lý h: các Mục 1.1, 1.6, 1.7, 2.1 đến 2.4, 2.6 và 2.7, và Chương 11.
- Một khóa học một học kỳ: các Mục 1.1 đến 1.4, 1.6, 1.7, 2.1 đến 2.6, 3.1 đến 3.6 và 4.1 đến 4.8. Sau đó là các Mục 5.1 đến 5.7, 6.1 đến 6.7 và 7.1 đến 7.7.

Một lộ trình không có Mục 1.4 dùng định lý Sard cho các ánh xạ trơn, mà G4, Mục 4.4 chứng minh. Các Mục 1.3 đến 1.5 dành cho các ánh xạ có ít đạo hàm hơn.
