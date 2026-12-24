---
title: "Cách dùng cuốn sách này"
source: content/N20-geometric-measure-theory/00-front/01-n20-how-to-use.md
source_hash: "bfa0a0b9"
translator: agent
reviewed_by: ""
---

Hãy lấy bốn đỉnh của một hình vuông có cạnh 2. Hai đường cong có thể nối chúng thành từng cặp. Hai đường chéo có tổng độ dài $4\sqrt2 = 5.66$, còn hai cạnh đối diện có tổng độ dài 4. Vậy hình chữ thập không phải là lời giải ngắn nhất. Trong mặt phẳng, hai đường cong ngắn nhất không bao giờ cắt nhau.

Bây giờ hãy đi từ mặt phẳng sang $\mathbb{R}^4$. Ta viết các điểm của nó thành các cặp $(x, y)$ với $x$ và $y$ trong $\mathbb{R}^2$. Các điểm có $|x| = |y| = 1$ tạo thành một mặt xuyến. Trong các siêu mặt có biên là mặt xuyến này, siêu mặt nào có thể tích nhỏ nhất? Một ứng viên là hình nón, hợp của mọi đoạn thẳng nối 0 với mặt xuyến. Nó có thể tích 18.61, và nó không trơn tại 0. Một ứng viên khác nằm cách xa 0, và thể tích của nó là 18.39. Hình nón lại thua, nhưng chỉ thua khoảng 1 phần trăm.

Trong $\mathbb{R}^8$, với $x$ và $y$ trong $\mathbb{R}^4$, hình nón thắng. Không siêu mặt nào có cùng biên lại có thể tích nhỏ hơn hình nón trên tích của hai mặt cầu này. Đây là một định lý của Bombieri, De Giorgi và Giusti năm 1969. Vậy một siêu mặt có diện tích nhỏ nhất trong $\mathbb{R}^8$ có thể có một điểm mà tại đó nó không trơn.

Điều này có xảy ra trong $\mathbb{R}^7$ không? Tập các điểm như vậy có thể lớn đến đâu trong $\mathbb{R}^{20}$? Cuốn sách này chứng minh câu trả lời. Biên của một tập có chu vi nhỏ nhất trong $\mathbb{R}^n$ trơn ngoài một tập đóng có số chiều không vượt quá $n - 8$. Với $n \le 7$, nó trơn ở mọi điểm. Định lý chính quy này là cột mốc của cuốn sách, và hình nón trong $\mathbb{R}^8$ cho thấy số 8 là đúng. @fig:n20-chapter-graph cho thấy mười hai chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:n20-chapter-graph {fig=n20-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Chương 12, được tô nền, chứa cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Điều này cũng đúng với các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ các mũi tên mà không dãy mũi tên nào khác cho được. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Để tìm một mặt có diện tích nhỏ nhất, trước hết ta cần một không gian các mặt trong đó một dãy ứng viên ngày càng tốt có giới hạn. Các mặt trơn không tạo thành một không gian như vậy. Một dãy mặt trơn có thể mọc ra các xúc tu mảnh, vỡ thành nhiều mảnh, hoặc gấp lại đến khi hai tờ nằm chồng lên nhau. Lý thuyết độ đo hình học mô tả một mặt bằng một độ đo hoặc bằng một phiếm hàm tuyến tính trên các dạng vi phân. Khi đó giới hạn tồn tại, và một câu hỏi mới xuất hiện: giới hạn có còn là một mặt không?

Câu trả lời có hai nửa, và đó là hai nửa của cuốn sách này. Nửa thứ nhất nghiên cứu các tập và các ánh xạ gần như không có tính trơn. Một ánh xạ Lipschitz có đạo hàm tại hầu hết mọi điểm. Một tập có độ dài hoặc diện tích hữu hạn tách thành hai phần: một phần có mặt phẳng tiếp xúc hầu khắp nơi, và phần kia gần như không nhìn thấy được từ phần lớn các hướng. Nửa thứ hai tìm các mặt có diện tích nhỏ nhất và chứng minh rằng chúng trơn ngoài một tập nhỏ.

Các công cụ này còn được dùng ở nhiều nơi khác. Công thức đối diện tích và các tập có chu vi hữu hạn được dùng để khử nhiễu cho ảnh. Lý thuyết về chu vi chứng minh bất đẳng thức đẳng chu cho mọi tập đo được. Các tập khả trường và mật độ của chúng dẫn tới việc nghiên cứu tích phân kỳ dị, độ đo điều hòa và các tập fractal. Lý thuyết min-max dùng varifold để tìm các mặt cực tiểu trong các không gian cong.

Khi học xong cuốn sách, bạn có thể:

- tính toán với độ đo Hausdorff, và so sánh một độ đo với nó bằng mật độ;
- dùng công thức diện tích và công thức đối diện tích cho các ánh xạ Lipschitz;
- quyết định một tập có độ dài hoặc diện tích hữu hạn có khả trường hay không, và tìm các mặt phẳng tiếp xúc của nó;
- chứng minh rằng một tập có chu vi hữu hạn có pháp tuyến tại hầu hết mọi điểm của biên;
- chứng minh bất đẳng thức đẳng chu trong $\mathbb{R}^n$, và nói khi nào nó là đẳng thức;
- giải bài toán Plateau bằng các dòng nguyên, và dùng một dạng định cỡ để chứng minh rằng một mặt có diện tích nhỏ nhất;
- chứng minh rằng một mặt là trơn từ một ước lượng cho khoảng cách của nó tới một mặt phẳng ở các tỉ lệ nhỏ;
- giải thích vì sao các tập có chu vi nhỏ nhất là trơn trong $\mathbb{R}^7$ và vì sao điều này sai trong $\mathbb{R}^8$.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên cao học năm thứ nhất hoặc thứ hai đã học xong N11 Phương trình eliptic và G4 Đa tạp. Người lớn tự học ở nhà cũng dùng được sách, vì mỗi bài tập có lời giải hoặc gợi ý. N33 Bài toán biên tự do, N34 Mặt cực tiểu và lý thuyết min-max, N46 Giải tích hình học tiệm cận, N52 Độ đo điều hòa và tính khả trường, và G44 Mặt cực tiểu và độ cong vô hướng bắt đầu từ cuốn sách này.

Bạn cần những phần sau của các cuốn sách trước.

- Từ N6: tích phân ở Chương 4 đến 7, định lý Radon-Nikodym ở Chương 9, và bổ đề Vitali cùng định lý Lebesgue ở Chương 10. Bạn cũng cần độ đo Radon ở Chương 12, và độ đo Hausdorff cùng số chiều Hausdorff ở Chương 13.
- Từ N11: đạo hàm yếu và miền Lipschitz ở Chương 1, và các bất đẳng thức Morrey và Poincaré cùng định lý compact ở Chương 2. Chương 11 và 12 của cuốn sách này còn dùng các ước lượng Schauder ở Chương 6 và các trị riêng của Chương 8. Chúng dùng định lý De Giorgi-Nash-Moser ở Chương 9, và phương trình mặt cực tiểu ở Chương 11.
- Từ G4: đa tạp con nhúng ở Chương 3, định lý Sard ở Mục 4.4, dạng vi phân ở Chương 8, và định lý Stokes ở Chương 9. Công thức đồng luân ở Mục 10.2 cũng được dùng.
- Từ A2: các lũy thừa ngoài của một không gian vectơ ở Chương 12.
- Từ N7: hội tụ yếu và yếu-sao ở Chương 7, và phân bố ở Chương 12.
- Từ N9: hàm điều hòa ở Chương 3, và định lý Rademacher ở Mục 9.7.
- Từ N3: định lý Arzelà-Ascoli ở Mục 10.3.

Bạn không cần hình học Riemann, phép tính biến phân hay tích phân kỳ dị. Một khóa học về đường cong và mặt như G3 giúp bạn hiểu các hình vẽ, nhưng không chứng minh nào dùng nó. Hãy làm bài kiểm tra @sec:n20-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình vẽ và một bài toán với các con số. Thường đó là một tập mà bạn vẽ được, như một hình tròn ghép từ các điểm ảnh, một đường cong Koch hoặc ba đoạn thẳng gặp nhau dưới các góc 120 độ.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Một phát biểu tổng quát được gặp lần đầu trên một tập cụ thể. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng chương trình viết bằng ngôn ngữ Go. Ví dụ là mật độ của một độ đo Cantor, chu vi của một bức ảnh, một mặt nhỏ nhất tìm bằng quy hoạch tuyến tính, và một đường cong có chi phí nhỏ nhất trong một góc phần tư mặt phẳng. Các chương trình nằm trong thư mục `examples/N20` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có độ đo Hausdorff, định lý phủ Besicovitch và định lý Rademacher. Nó không có tập khả trường, không có dòng và không có tập có chu vi hữu hạn, nên phần lớn định lý của cuốn sách này vẫn đang chờ một chứng minh hình thức. Mỗi chương có một bài tập trong Lean. F1, Chương 12 dạy cách đọc Lean.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần các công cụ khác hoặc cần cả một cuốn sách riêng. Định lý Besicovitch-Federer về phép chiếu và định lý Almgren về các mặt có đối chiều lớn hơn là hai trong số đó. Văn bản đánh dấu từng định lý như vậy và nói nơi tìm chứng minh của nó, và không chứng minh nào của cuốn sách này dùng chúng.

Lĩnh vực này tiến rất nhanh, và một số câu trả lời còn mới hơn cuốn sách này. Ở đây, một kết quả mới chỉ có dưới dạng bản thảo chưa được bình duyệt được gọi là một tuyên bố. Văn bản cho ngày tháng và đường liên kết của nó, và nói rằng chưa có người phản biện nào kiểm tra nó. Không định lý nào của cuốn sách này là một tuyên bố như vậy, và không chứng minh nào dùng một tuyên bố như vậy.

## Cách đọc

Hãy vẽ trước. Mỗi định lý của cuốn sách này nói về các tập, và phần lớn ý tưởng của nó thấy được ngay trong mặt phẳng. Hãy đặt ba câu hỏi cho mỗi định lý.

Thứ nhất, điều gì xảy ra ở tỉ lệ nhỏ? Hãy lấy một điểm của tập, phóng to một hình cầu nhỏ quanh nó thành hình cầu đơn vị, và cho bán kính tiến tới 0. Đó là phép phóng to, tiếng Anh là blow-up, và nó là công cụ chính của cuốn sách. Gần một điểm trơn, giới hạn là một mặt phẳng. Các định lý chính quy nói khi nào điều ngược lại đúng.

Thứ hai, tập có độ đo không nằm ở đâu? Nhiều phát biểu đúng “tại hầu hết mọi điểm”, theo độ đo Lebesgue hoặc theo một độ đo Hausdorff. Hãy tìm một ví dụ trong đó tập ngoại lệ khác rỗng, và tìm số chiều của nó.

Thứ ba, điều gì còn lại sau khi qua giới hạn? Trong các giới hạn mà sách này dùng, độ dài và diện tích có thể giảm đi, và chúng không bao giờ nhảy lên. Đó là tính nửa liên tục dưới. Nó cho sự tồn tại của một mặt có diện tích nhỏ nhất. Hãy tìm phần khối lượng biến mất, và nói nó đã đi đâu.

Một vài tập trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Tập Cantor bốn góc trong mặt phẳng. Nó có độ dài dương và hữu hạn, và nó không có tiếp tuyến nào.
- Đường cong Koch, có độ dài vô hạn và số chiều nằm giữa 1 và 2.
- Đồ thị của một hàm Lipschitz, có mặt phẳng tiếp xúc tại hầu hết mọi điểm.
- Hợp của các hình cầu bán kính $2^{-j}$ quanh các điểm của một dãy trù mật. Chu vi của nó hữu hạn, và biên tôpô của nó có thể có thể tích dương.
- Ba đoạn thẳng gặp nhau tại một điểm dưới các góc 120 độ.
- Hình nón $|x| = |y|$ trong $\mathbb{R}^4$ và trong $\mathbb{R}^8$.

## Ký hiệu

$\mathbb{R}^n$ là không gian, $m$ là số chiều của một tập trong nó, và $s$ là một số chiều không nhất thiết nguyên. $|E|$ là độ đo Lebesgue của tập $E$, và $\omega_n$ là thể tích của hình cầu đơn vị trong $\mathbb{R}^n$. $B(x, r)$ là hình cầu mở. “Trơn” nghĩa là thuộc lớp $C^\infty$. Một siêu mặt có số chiều $n - 1$.

$\mathcal{H}^s$ là độ đo Hausdorff. N6 định nghĩa nó mà không có hằng số ở trước. Cuốn sách này đặt hằng số $\omega_s 2^{-s}$ ở trước, với $\omega_s = \pi^{s/2}/\Gamma(s/2 + 1)$. Khi đó $\mathcal{H}^n$ là độ đo Lebesgue trên $\mathbb{R}^n$, và $\mathcal{H}^m$ của một mặt trơn có số chiều $m$ là diện tích của nó. Một phát biểu của N6 về các tập có độ đo không hoặc về số chiều thì không đổi. Một phát biểu có chứa một con số thì đổi theo hệ số này, và văn bản nói rõ điều đó.

$\mu \llcorner A$ là thu hẹp của một độ đo vào một tập, nên $(\mu \llcorner A)(B) = \mu(A \cap B)$. $\Theta^s(\mu, x)$ là mật độ của một độ đo tại một điểm. Nó so sánh $\mu(B(x, r))$ với $\omega_s r^s$ khi $r$ nhỏ. Một dấu sao ở trên hoặc ở dưới chữ $\Theta$ chỉ mật độ trên hoặc mật độ dưới.

$P(E; U)$ là chu vi của $E$ trong tập mở $U$, và $P(E)$ là chu vi trong $\mathbb{R}^n$. $\partial^* E$ là biên rút gọn, tức là phần của biên mà tại đó $E$ có pháp tuyến. Pháp tuyến $\nu_E$ hướng ra ngoài $E$. Một số sách lấy pháp tuyến trong, và khi đó các dấu thay đổi.

$T$ là một dòng, $\partial T$ là biên của nó, và $\mathbf{M}(T)$ là khối lượng của nó. $V$ là một varifold, và $\lVert V \rVert$ là độ đo trọng lượng của nó. Độ cong trung bình là tổng của các độ cong chính, chứ không phải trung bình cộng của chúng. Vì vậy mặt cầu bán kính $r$ trong $\mathbb{R}^3$ có độ cong trung bình $2/r$.

Một tham chiếu như “N6, Mục 13.3” chỉ tới một mục của N6.

## Bốn phần

Phần I, Chương 1 đến 3, nói về độ đo và ánh xạ. Chương 1 chứng minh rằng độ đo Hausdorff trùng với thể tích, và có định lý phủ Besicovitch. Chương 2 cho thấy một hàm Lipschitz có đạo hàm hầu khắp nơi. Chương 3 chứng minh hai công thức, cho diện tích của một ảnh và cho diện tích của các tập mức.

Phần II, Chương 4 và 5, nghiên cứu các tập có số chiều nguyên và số chiều phân số. Chương 4 tìm các tập có mặt phẳng tiếp xúc hầu khắp nơi. Chương 5 chứng minh định lý Marstrand: nếu một độ đo có mật độ $s$ chiều dương và hữu hạn trên một tập có độ đo dương thì $s$ là số nguyên.

Phần III, Chương 6 và 7, nói về chu vi. Chương 6 định nghĩa chu vi của một tập đo được bất kỳ và chứng minh định lý cấu trúc De Giorgi. Chương 7 chứng minh bất đẳng thức đẳng chu cùng trường hợp đẳng thức.

Phần IV, Chương 8 đến 12, nói về các mặt có diện tích nhỏ nhất. Chương 8 và 9 xây dựng lý thuyết về dòng và giải bài toán Plateau. Chương 10 có varifold và định lý Allard, tìm ra phần trơn của một mặt. Chương 11 chứng minh rằng các điểm kỳ dị của một tập cực tiểu hóa tạo thành một tập nhỏ. Chương 12 tính số chiều của tập đó và chứng minh cột mốc.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến, và chương trình của @fig:n20-chapter-graph kiểm tra điều này theo từng mục. Chương 5 nêu tên một số kết quả của các Chương 3 và 4 chỉ để so sánh hoặc trong một ví dụ, và một lộ trình có thể bỏ những chỗ ấy ra ngoài.

- Lộ trình ngắn nhất tới cột mốc, cũng là lộ trình tới N33 Bài toán biên tự do: Mục 1.2 đến 1.8, 2.2, 2.3, 2.5 đến 2.7, 3.2 đến 3.6 và 4.2 đến 4.5. Tiếp theo là Mục 6.2 đến 6.9, 10.2 đến 10.4, 10.6, 10.7, 11.2 đến 11.7 và 12.2 đến 12.5.
- Lộ trình tới N34 Mặt cực tiểu và lý thuyết min-max và tới G44 Mặt cực tiểu và độ cong vô hướng: cùng các mục đó, và Chương 8 và 9.
- Bất đẳng thức đẳng chu, cũng là lộ trình tới N46 Giải tích hình học tiệm cận: Mục 1.2 đến 1.8, 2.2, 2.3, 2.5 đến 2.7, 3.2 đến 3.7 và 4.2 đến 4.5, và Chương 6 và 7.
- Số chiều và phép chiếu, cũng là lộ trình tới N52 Độ đo điều hòa và tính khả trường: Chương 1 đến 5.
- Dòng và bài toán Plateau: Mục 1.2 đến 1.8, 2.2, 2.3, 2.5 đến 2.7, 3.2 đến 3.6, 4.2 đến 4.5 và 6.2 đến 6.4, và Chương 8 và 9.
- Một khóa học một học kỳ: Mục 1.1 đến 1.8, 2.1 đến 2.7, 3.1 đến 3.7 và 4.1 đến 4.5, Chương 6, và Mục 7.1 đến 7.5.
