---
title: Cách dùng cuốn sách này
source: content/G26-convex-geometry/00-front/01-g26-how-to-use.md
source_hash: "0c64f0ae"
translator: agent
reviewed_by: ""
---

Lấy một hình vuông cạnh 1 và thêm vào nó mọi điểm cách nó nhiều nhất $r$. Tập mới gồm hình vuông, bốn hình chữ nhật có bề rộng $r$ dọc theo các cạnh, và bốn phần tư hình tròn ở các góc. Diện tích của nó là
$$ 1 + 4r + \pi r^2 . $$
Làm như vậy với một hình lập phương cạnh 1 trong không gian. Có một tấm phẳng trên mỗi mặt trong 6 mặt, một phần tư hình trụ ở mỗi cạnh trong 12 cạnh, và một phần tám hình cầu ở mỗi góc trong 8 góc. Thể tích là
$$ 1 + 6r + 3\pi r^2 + \frac{4\pi}{3} r^3 . $$
Trong cả hai trường hợp, kết quả là một đa thức theo $r$. Hệ số đầu tiên của nó là diện tích hoặc thể tích, hệ số thứ hai là chu vi hoặc diện tích mặt, và hệ số cuối cùng thuộc về hình tròn hoặc hình cầu.

Bây giờ hãy chia mỗi hệ số cho hệ số nhị thức ở vị trí của nó. Hình vuông cho các số $1, 2, \pi$, và hình lập phương cho $1, 2, \pi, \frac{4\pi}{3}$. Hãy nhìn ba số đứng cạnh nhau trong một dãy như vậy. Bình phương của số ở giữa ít nhất bằng tích của hai số kia:
$$ 2^2 \ge 1 \cdot \pi , \qquad \pi^2 \ge 2 \cdot \frac{4\pi}{3} . $$
Bất đẳng thức thứ hai nói rằng $9.87 \ge 8.38$. Đây không phải là sự tình cờ. Lấy một vật thể lồi $K$ bất kỳ có điểm trong ở trong không gian, và gọi $c_0, c_1, c_2, c_3$ là bốn số của nó. Khi đó $c_1^2 \ge c_0 c_2$ và $c_2^2 \ge c_1 c_3$.

Điều này dùng để làm gì? Ở đây $c_0$ là thể tích $V$, $c_1$ là một phần ba diện tích mặt $S$, và $c_3 = \frac{4\pi}{3}$. Hai bất đẳng thức cho
$$ c_1^4 \ge c_0^2 c_2^2 \ge c_0^2 c_1 c_3 , \qquad \text{nên} \qquad S^3 \ge 36 \pi V^2 . $$
Với hình cầu, hai vế bằng nhau. Vậy trong mọi vật thể lồi có thể tích cho trước, hình cầu có diện tích mặt nhỏ nhất. Ta có điều đó chỉ trong một dòng, từ hai bất đẳng thức giữa các hệ số.

Bất đẳng thức $c_j^2 \ge c_{j-1} c_{j+1}$ là một trường hợp của bất đẳng thức Alexandrov-Fenchel. Dạng tổng quát có $n$ vật thể khác nhau trong $\mathbb{R}^n$, chứ không chỉ có $K$ và một hình cầu. Đó là cột mốc của cuốn sách. @fig:g26-chapter-graph cho thấy con đường dẫn tới nó và những gì theo sau.

::: figure fig:g26-chapter-graph {fig=g26-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tiêu đề ngắn, trong các khung của bốn phần. Các Chương 1 đến 7, được tô đậm, có những mục nằm trên lộ trình ngắn nhất tới cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng những chương mà từ đó có một chuỗi mũi tên dẫn tới nó. Hình chỉ vẽ những mũi tên không suy ra được từ một chuỗi các mũi tên khác. Thường chỉ cần một vài mục của chương trước. Chẳng hạn, Chương 7 chỉ dùng Mục 4.4 của Chương 4.
:::

## Vì sao nên đọc

Tập lồi rất dễ định nghĩa: cùng với hai điểm, nó chứa cả đoạn thẳng nối chúng. Chỉ một điều kiện này đã có những hệ quả mạnh. Cho bốn hình tròn trong mặt phẳng sao cho ba hình bất kỳ có một điểm chung. Khi đó cả bốn có một điểm chung. Bây giờ lấy hai mươi vectơ đơn vị cùng với hai mươi số dương. Chúng là các pháp tuyến và diện tích của các mặt tối đa của một đa diện lồi, ngay khi một tổng vectơ bằng 0 và các vectơ sinh ra cả không gian. Không có đa diện lồi nào khác có cùng danh sách, trừ các ảnh tịnh tiến của nó.

Phương pháp luôn như nhau. Ta thay một vật thể bằng một hàm trên mặt cầu, hàm tựa của nó. Hàm này cho giá trị lớn nhất của một hàm tuyến tính trên vật thể. Tổng của hai vật thể trở thành tổng của hai hàm. Khi đó thể tích có dáng điệu như một đa thức, và ta tính toán với các vật thể như tính toán với các số.

Một số câu trả lời trái với dự đoán đầu tiên. Một đồng xu có thể có cùng bề rộng theo mọi hướng mà không tròn. Một tứ diện đều và một hình lập phương có cùng thể tích không thể được cắt thành cùng các mảnh, nhưng hai đa giác bất kỳ có cùng diện tích thì có thể. Một vật thể trong $\mathbb{R}^{100}$ có thể rất khác một hình cầu, thế nhưng có một ellipsoid nằm trong nó mà khi phóng to 100 lần thì chứa nó.

Khi học xong cuốn sách, bạn có thể:

- tìm một điểm chung của nhiều tập lồi bằng cách mỗi lần chỉ xét một vài tập trong số đó;
- đi từ một vật thể tới hàm tựa của nó và ngược lại, và lấy giới hạn của các vật thể;
- chuyển một đa diện lồi từ một danh sách các điểm sang một danh sách các bất đẳng thức;
- đếm các mặt bằng các hệ thức Euler và Dehn-Sommerville, và cho biết một đa diện lồi có $n$ đỉnh có thể có bao nhiêu mặt;
- chặn dưới thể tích của tổng các vật thể, và cho biết khi nào cận đó đạt được;
- tính thể tích hỗn hợp của các hình hộp, đoạn thẳng và đa giác, và đọc ra diện tích mặt và bề rộng trung bình từ công thức Steiner;
- chứng minh rằng một dãy số là lõm loga, bằng cách viết nó qua các thể tích hỗn hợp;
- chứng minh bất đẳng thức đẳng chu theo hai cách, và tìm trường hợp dấu bằng xảy ra;
- tìm ellipsoid lớn nhất trong một vật thể, và kiểm tra nó bằng các điểm tiếp xúc;
- tìm tâm tốt nhất cho một vật thể cực, và chặn một tích thể tích từ phía trên và, với một số vật thể, từ phía dưới;
- dựng một đa diện lồi từ các pháp tuyến và diện tích của các mặt tối đa của nó;
- chứng minh rằng không tứ diện đều nào có thể được cắt thành những mảnh ghép lại thành một hình lập phương;
- tính một trung bình trên mọi vị trí của một vật thể từ một vài con số.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên cao học, và cho những người lớn tự học. Bạn biết đại số tuyến tính tới định lý phổ, các tập compact trong $\mathbb{R}^n$, và tích phân Lebesgue với định lý Fubini. Bạn đã gặp các từ “tập lồi” và “hàm lồi”. Bạn chưa từng cộng hai tập hay dùng một hàm tựa.

Bạn cần các phần sau đây của những cuốn trước.

- Từ A1 Đại số tuyến tính: Mục 5.7 và 6.3 về số chiều và hạng, và Mục 7.4, 7.5, 7.7 và 7.8 về định thức. Mục 11.2 có định thức Gram. Mục 12.2 đến 12.6 và 13.2 nói về ma trận đối xứng và giá trị kỳ dị.
- Từ N1 Giải tích: Mục 8.7 về hàm lồi một biến.
- Từ N2 Giải tích nhiều biến: Mục 1.5 về siêu phẳng, Mục 2.3 và 2.5 về tập compact, và Mục 7.7 về hàm lồi nhiều biến. Hãy đọc cả Mục 5.5, 6.2, 8.3, 8.5 và 9.2 đến 9.4 về đạo hàm và về cực trị có ràng buộc. Mục 11.5 có thể tích hình cầu, và Mục 13.5 và 15.5 tính diện tích và thể tích từ biên.
- Từ N3 Giải tích thực: Mục 8.6 về khoảng cách Hausdorff, và Mục 4.4, 10.1 và 10.3 về tính compact trong các không gian hàm. Mục 3.6 và 14.4 nói về mở rộng ánh xạ và về các tập hàm trù mật.
- Từ N6 Độ đo: Mục 3.4 và 3.7 về độ đo Lebesgue, Mục 6.2, 6.4 và 6.5 về giới hạn của tích phân, và Mục 7.3, 7.4 và 7.6 về tích phân theo lát cắt. Mục 8.2 có các bất đẳng thức Hölder và Jensen. Mục 9.3 và 9.5 nói về độ đo có dấu, và Mục 10.6 và 10.7 về đạo hàm hầu khắp nơi. Mục 11.1 đến 11.5 có phép đổi biến và độ đo trên mặt cầu. Mục 12.3, 12.4, 12.6 và 12.7 nói về độ đo dưới dạng phiếm hàm và về độ đo Haar. Mục 13.3 có độ đo Hausdorff.

Chương 1 và lộ trình về đa diện lồi dưới đây không cần lý thuyết độ đo. Danh sách đầy đủ các cuốn đi trước cuốn này còn có G1, F1, F3 và S24. Bạn không cần giải tích hàm, tối ưu hóa, hình học vi phân hay tôpô đại số. C4 Tối ưu hóa cũng chứng minh một số định lý của Chương 1 và 3, và cuốn sách này chứng minh lại chúng. Hãy làm bài kiểm tra @sec:g26-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mà chương trả lời, về một đa giác, một hình tròn hay một hình lập phương với các số nhỏ.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Chúng có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ giải sẵn. Bạn gặp mỗi định lý trước hết trong mặt phẳng, trên một trường hợp có thể vẽ được. Một chứng minh dài bắt đầu bằng kế hoạch của nó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Các chương trình. Chúng tính các con số trong văn bản, như các mặt tối đa của một đa diện lồi hay một thể tích hỗn hợp. Chúng được viết bằng ngôn ngữ Go, trong thư mục `examples/G26` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có bao lồi, các định lý Carathéodory, Radon và Helly, điểm cực biên và một kiểu cho các vật thể lồi. Chúng tôi không tìm thấy ở đó bất đẳng thức Brunn-Minkowski, cũng không tìm thấy thể tích hỗn hợp. Vì vậy phần lớn các định lý từ Chương 5 trở đi vẫn đang chờ một chứng minh trong Mathlib. Mỗi chương có một bài tập bằng Lean. Một khung có tên “Trong Lean” cho một phát biểu như Lean đọc nó, và bạn có thể bỏ qua khung ấy. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Cuốn sách phát biểu một số định lý mà không chứng minh, vì chứng minh của chúng cần những công cụ mà nó không có. Hai ví dụ là định lý Steinitz về đồ thị của các đa diện lồi trong không gian, và nghiệm trơn của bài toán Minkowski do Cheng và Yau tìm ra. Văn bản đánh dấu mỗi định lý như vậy bằng cụm từ “chỉ phát biểu”, nêu nguồn của nó, và nói rằng ở đây không có chứng minh. Không kết quả nào có chứng minh đầy đủ lại dựa vào một định lý chỉ được phát biểu.

Khi văn bản nói rằng một câu hỏi còn mở, nó cho biết ngày tháng. Một bản thảo mà chưa phản biện nào đọc được nêu tên cùng ngày của nó, và không chứng minh nào của cuốn sách dùng nó.

## Cách đọc

Hãy vẽ hình trước. Phần lớn các phát biểu của cuốn sách này đúng trong $\mathbb{R}^n$, và phần lớn các ý tưởng của chúng nhìn thấy được trong mặt phẳng. Với mỗi định lý, hãy đặt ra ba câu hỏi.

1. Nó nói gì với hai hình chữ nhật có các cạnh song song, và với một tam giác và một hình tròn? Với hai hình hộp, thể tích là một tích, nên bạn có thể kiểm tra từng bước bằng tay.
2. Nó được chứng minh trước cho các đa diện lồi, hay cho các vật thể trơn? Sau đó một giới hạn cho trường hợp tổng quát. Một bất đẳng thức còn đúng khi qua giới hạn. Một bất đẳng thức ngặt thì không, và trường hợp dấu bằng xảy ra cũng không.
3. Nó có cần điểm trong không? Trong cuốn sách này, một vật thể lồi là một tập lồi compact khác rỗng. Một đoạn thẳng trong không gian là một vật thể lồi có thể tích 0, và một số định lý sai với nó. Văn bản nói “có điểm trong” mỗi khi một định lý cần điều đó.

Một số vật thể trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Đoạn thẳng, tam giác, hình chữ nhật và đa giác đều.
- Hình tròn và hình cầu, nơi phần lớn các bất đẳng thức của Chương 5 đến 10 trở thành đẳng thức.
- Tam giác Reuleaux, có cùng bề rộng theo mọi hướng mà không phải là hình tròn.
- Hình lập phương $[0, 1]^n$ và vật thể cực đi cùng nó, đa diện chữ thập (cross-polytope).
- Đơn hình, vật thể ít đối xứng nhất trong nhiều bài toán.
- Đa diện hoán vị, có một đỉnh cho mỗi thứ tự của $n$ vật.
- Các đa diện cyclic, có số mặt lớn nhất với số đỉnh cho trước.

## Ký hiệu

Không gian là $\mathbb{R}^n$ với tích vô hướng $\langle x, y \rangle$ và chuẩn $|x|$. Các chữ $K$, $L$ và $M$ chỉ các vật thể lồi, và $\mathcal{K}^n$ là tập mọi vật thể lồi. $P$ và $Q$ là các đa diện lồi. Trong Chương 3 và 4, số $d$ là số chiều của một đa diện lồi.

$B$ là hình cầu đơn vị đóng tâm 0, và $S^{n-1}$ là mặt cầu đơn vị. Thể tích của $B$ là $\kappa_n$, và diện tích của mặt cầu là $\omega_n = n \kappa_n$. Thể tích của một vật thể là $\operatorname{vol}(K)$. Thể tích $k$ chiều của một tập trong một mặt phẳng $k$ chiều là $|A|_k$, luôn viết kèm chỉ số.

$\operatorname{conv} A$, $\operatorname{aff} A$, $\operatorname{lin} A$ và $\operatorname{pos} A$ là bao lồi, bao afin, bao tuyến tính và bao nón của một tập. $\operatorname{relint} K$ là phần trong tương đối, và $\operatorname{ext} K$ là tập các điểm cực biên.

Hàm tựa của $K$ là $h_K(u) = \max_{x \in K} \langle x, u \rangle$, và $F(K, u)$ là tập các điểm của $K$ mà tại đó giá trị lớn nhất đạt được. Tổng $K + L$ gồm mọi điểm $x + y$ với $x \in K$ và $y \in L$, và $\lambda K$ là một ảnh vị tự. $d_H$ là khoảng cách Hausdorff.

Thể tích hỗn hợp của $n$ vật thể là $V(K_1, \ldots, K_n)$, và $V(K[j], L[n - j])$ lặp lại $K$ $j$ lần và $L$ $n - j$ lần. $S_K$ là độ đo diện tích mặt trên mặt cầu, và $S(K)$ là diện tích mặt. $W_j(K)$ là các tích phân quermass, và $V_j(K)$ là các thể tích nội tại. $K|E$ là hình chiếu vuông góc của $K$ lên một không gian con $E$, và $u^\perp$ là siêu phẳng qua 0 có pháp tuyến $u$. $K^\circ$ là vật thể cực.

Một tham chiếu như “N6, Mục 7.4” chỉ đến một mục của N6.

## Bốn phần

Phần I, Chương 1 và 2, có các công cụ. Chương 1 chứng minh các định lý Carathéodory, Radon và Helly và sự tách các tập lồi, và nó viết một tập lồi compact thành bao lồi của các điểm cực biên của nó. Chương 2 thay một vật thể bằng hàm tựa của nó. Nó đo khoảng cách giữa hai vật thể, và chứng minh rằng một dãy vật thể bị chặn có một dãy con hội tụ.

Phần II, Chương 3 và 4, nói về đa diện lồi. Chương 3 đi từ các điểm tới các bất đẳng thức và ngược lại, và nghiên cứu điều gì xảy ra khi các mặt tối đa di chuyển. Chương 4 đếm các mặt. Các kết quả lớn nhất của nó là các hệ thức Euler và Dehn-Sommerville, và định lý chặn trên.

Phần III, Chương 5 đến 8, là trung tâm của cuốn sách. Chương 5 chứng minh bất đẳng thức Brunn-Minkowski cho thể tích của một tổng. Chương 6 tìm ra đa thức nằm sau nó, và gọi các hệ số của đa thức ấy là các thể tích hỗn hợp. Chương 7 chứng minh bất đẳng thức Alexandrov-Fenchel. Chương 8 trở lại với câu hỏi lâu đời nhất của môn học, thể tích lớn nhất với diện tích mặt cho trước, và trả lời nó hai lần.

Phần IV, Chương 9 đến 12, có bốn chủ đề dùng đến các phần trước. Chương 9 tìm ellipsoid lớn nhất trong một vật thể. Chương 10 nhân thể tích của một vật thể với thể tích của vật thể cực của nó. Chương 11 dựng một vật thể từ diện tích biên của nó theo mỗi hướng. Chương 12 tìm mọi cách đo độ lớn liên tục mà cộng lại được khi ta cắt một vật thể và không đổi khi vật thể di chuyển.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và chứng minh trong các mục của nó dùng đến, và chương trình của @fig:g26-chapter-graph kiểm tra điều này theo từng mục. Mọi mục đều có thể dùng các ký hiệu của Mục 1.2. Mục đầu tiên của mỗi chương là câu hỏi mở đầu của nó, và nó ngắn, nên hãy đọc cả mục đó.

- Cột mốc: Mục 1.2, 1.3, 1.6, 1.7, 2.2 đến 2.7 và 3.2 đến 3.7. Sau đó đọc Mục 4.2 đến 4.4, 5.2 đến 5.5, 6.2 đến 6.4, 6.7 và 7.2 đến 7.5.
- Các định lý Helly và Tverberg: Mục 1.2 đến 1.6 và 1.8.
- Đa diện lồi và các mặt của chúng: Mục 1.2, 1.3, 1.6, 1.7, 3.2 đến 3.5 và 4.2 đến 4.9.
- Bất đẳng thức đẳng chu: Mục 1.2, 1.3, 1.6, 1.7, 2.2 đến 2.7, 3.2 đến 3.4 và 3.6. Sau đó đọc Mục 5.2 đến 5.5, 6.2 đến 6.4, 6.6, 6.7 và 8.2 đến 8.5.
- Định lý John và tỉ số thể tích: Mục 1.2, 1.3, 1.6, 1.7, 2.2 đến 2.7, 3.2 đến 3.4 và 3.6. Sau đó đọc Mục 5.2 đến 5.5, 6.2 đến 6.4, 6.6, 6.7, 8.2 và 9.2 đến 9.6.
- Các vật thể cực: Mục 1.2, 1.3, 1.6, 1.7, 2.2 đến 2.7, 3.2 đến 3.4 và 3.6. Sau đó đọc Mục 5.2 đến 5.5, 6.2 đến 6.4, 6.6, 6.7, 8.2, 8.4, 9.2 và 10.2 đến 10.6.
- Bài toán Minkowski và các bóng: Mục 1.2, 1.3, 1.6, 1.7, 2.2 đến 2.7, 3.2 đến 3.4, 3.6 và 3.8. Sau đó đọc Mục 5.2 đến 5.5, 6.2 đến 6.4, 6.6 đến 6.8, 8.2 và 11.2 đến 11.7.
- Bài toán thứ ba của Hilbert: Mục 1.2, 1.3, 1.6, 1.7, 3.2 đến 3.4 và 12.3.
- Định lý Hadwiger: Mục 1.2, 1.3, 1.6, 1.7, 2.2 đến 2.7, 3.2 đến 3.4, 3.6 và 3.8. Sau đó đọc Mục 5.2 đến 5.5, 6.2 đến 6.4, 6.7, 11.6 và 12.2 đến 12.7.
- Một khóa học một học kỳ: Mục 1.2 đến 1.7, 2.2 đến 2.7, 3.2 đến 3.7 và 4.2 đến 4.4. Sau đó đọc Mục 5.2 đến 5.5, 6.2 đến 6.4, 6.6, 6.7, 7.2 đến 7.5, 8.2 và 8.3.
