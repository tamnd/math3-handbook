---
title: "Cách dùng cuốn sách này"
source: content/F10-topos-theory/00-front/01-f10-how-to-use.md
source_hash: "b9de32c3"
translator: agent
reviewed_by: ""
---

Hãy lấy bản đồ của một nước và câu “ở đây trời đang mưa”. Câu này không có một giá trị chân lý duy nhất. Nó đúng trên một phần của bản đồ, và ta quy ước rằng phần này là mở: nếu trời mưa ở một nơi, thì trời mưa ở mọi nơi gần đó. Bây giờ hãy lấy câu “ở đây trời không mưa”. Ta nói câu này đúng tại một nơi nếu không có mưa trong một vùng nào đó quanh nơi ấy. Trên đường ranh của cơn mưa, không câu nào trong hai câu đúng. Vậy trên bản đồ này, câu “trời mưa hoặc trời không mưa” không đúng ở mọi nơi.

Các giá trị chân lý của bản đồ là các tập mở của nó. “Và” là giao, “hoặc” là hợp, còn “không” là tập mở lớn nhất nằm ở bên ngoài. Phần lớn các quy tắc logic vẫn giữ được. Một quy tắc hỏng: từ “không phải không $A$” ta không thể trở về $A$. Nếu mưa phủ một vùng trừ một đường mảnh, thì câu “không đúng là trời không mưa” cũng đúng trên đường ấy.

Bây giờ hãy để mọi thứ phụ thuộc vào nơi chốn, chứ không chỉ thời tiết. Một con số trở thành một hàm liên tục trên bản đồ. Một tập hợp trở thành một bó, tức là một họ các tập hợp biến thiên theo nơi chốn. Các bó tạo thành một phạm trù trong đó ta lấy được tích, tập con, tập các hàm và tập các tập con, như với các tập hợp. Một phạm trù loại này được gọi là một topos. Các giá trị chân lý có thể là các tập mở của một không gian, các giai đoạn của một danh sách đang dài ra, hay các phần của một mũi tên trong một đồ thị.

Sự tự do này có hai ứng dụng lớn, và chúng là cột mốc của cuốn sách. Ứng dụng thứ nhất là định lý Cohen về giả thuyết continuum: có một tập các số thực lớn hơn $\mathbb{N}$ và nhỏ hơn $\mathbb{R}$ hay không? Trong một topos thích hợp có một tập như vậy. Ứng dụng thứ hai biến một danh sách tiên đề thành một topos. Với mỗi lý thuyết thuộc một loại rộng nhất định, có một topos chứa mô hình tổng quát nhất của lý thuyết đó, và mỗi mô hình khác là một ảnh của nó. @fig:f10-chapter-graph cho thấy mười hai chương và con đường tới hai định lý này.

::: figure fig:f10-chapter-graph {fig=f10-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của năm phần. Chương 9 và 10, được tô nền, chứa cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ một mũi tên khi không có đường đi nào khác theo các mũi tên nối hai chương ấy. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Một topos có ba bộ mặt. Nó là một thế giới các tập hợp, trong đó ta suy luận được với các phần tử và các hàm, nhưng với một logic của riêng nó. Nó là một không gian, cho bởi các bó của nó, ngay cả khi nó không có điểm nào. Và nó là một lý thuyết, sai khác một phép đổi ngôn ngữ. Cuốn sách chứng minh rằng cả ba bộ mặt mô tả cùng một đối tượng. Khi đó bạn có thể lấy một câu hỏi khó ở phía này và trả lời nó ở phía khác.

Đây là ba ví dụ. Trong các bó trên một đường thẳng, các số thực của topos là các hàm liên tục trên đường thẳng ấy. Vậy một chứng minh về các số thực mà không dùng luật bài trung và không dùng tiên đề chọn cũng đồng thời là một chứng minh về các hàm liên tục, và Chương 6 chỉ ra cách làm. Ví dụ thứ hai là một không gian không có điểm. Chương 7 tìm ra các bó trên một “không gian” có nhiều phần mở mà không có một điểm nào, và Chương 9 dùng một không gian như vậy cho định lý Cohen. Ví dụ thứ ba là một thế giới trong đó mỗi hàm từ $\mathbb{N}$ đến $\mathbb{N}$ tính được bằng một chương trình. Chương 11 dựng nó, và trong đó “có một” nghĩa là “một chương trình tìm ra nó”.

Khi học xong cuốn sách, bạn có thể:

- tính các giá trị chân lý của một phạm trù các tiền bó, và tính giá trị của một phép kéo theo hay một phép phủ định tại một giai đoạn;
- quyết định một họ mũi tên có phủ hay không, kiểm tra điều kiện bó trên một site (một phạm trù có một khái niệm phủ), và tính bó hóa trong hai bước;
- nhận ra một phạm trù các bó bằng các tiên đề Giraud, và tìm lại một site từ nó;
- phân loại các vật con trong một topos sơ cấp, và dựng các vật tập lũy thừa, các vật lũy thừa, các vật thương và các topos lát cắt;
- dịch một câu sang ngôn ngữ nội tại của một topos, rồi dịch ngược lại thành một phát biểu về các phủ;
- nói những bước nào của một chứng minh với các tập hợp vẫn đúng trong mỗi topos, và những bước nào cần luật bài trung hay tiên đề chọn;
- tìm các điểm của một topos, và đưa ra một topos không có điểm;
- đi lại giữa các tôpô Grothendieck, các toán tử bao đóng và các topos con;
- chứng minh rằng giả thuyết continuum có thể sai trong một phạm trù thỏa mãn các tiên đề dành cho phạm trù các tập hợp;
- viết ra một lý thuyết hình học, dựng topos phân loại của nó, và đọc một định lý về lý thuyết đó từ topos;
- giải thích vì sao mỗi hàm trên các số tự nhiên của topos hữu hiệu đều tính được;
- tìm các khái niệm của cuốn sách này trong thư viện Mathlib của Lean, và nói những gì chưa có ở đó.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong F2 Logic và F6 Lý thuyết phạm trù. Người lớn tự học ở nhà cũng dùng được sách, vì mỗi bài tập có lời giải hoặc gợi ý. Cuốn sách dự kiến F23 Nền tảng đơn trị bắt đầu từ cuốn này.

Bạn cần những phần sau của các cuốn sách trước.

- Từ F6: Chương 1, 2, 4, 5 và 6 về phạm trù, hàm tử, bổ đề Yoneda, giới hạn và phép liên hợp, và phép tương đương ở Chương 3. Bạn cũng cần Chương 7 về vật con và định lý hàm tử liên hợp đặc biệt, Chương 8 về đơn tử, và các phạm trù đóng Descartes ở Chương 10. Chương 12 về các bó trên một không gian là nguồn của các ví dụ đầu tiên. Công thức cho các mở rộng Kan ở Chương 11 được dùng ở ba chỗ, và văn bản nhắc lại nó ở đó.
- Từ F2: suy diễn tự nhiên ở Chương 3 và 6, đại số Boole và siêu lọc ở Mục 2.3 đến 2.5, và ngôn ngữ, cấu trúc và chân lý ở Chương 5.
- Từ các cuốn sách mà hai cuốn này cần: Chương 6 đến 9 của F3 về bản số, bổ đề Zorn và giả thuyết continuum. Chương 1 đến 4 của G1 cho không gian tôpô và không gian liên thông. Bạn cũng cần tác động nhóm ở A3, vành và các iđêan của chúng ở A4, và các số thực dưới dạng nhát cắt ở N1.

Bạn không cần hình học đại số, lý thuyết tính toán được hay phương pháp forcing. Khi một ví dụ đến từ một trong các môn này, văn bản giải thích nó từ đầu hoặc nêu tên cuốn sách có nó. Hãy làm bài kiểm tra @sec:f10-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một trường hợp nhỏ và cụ thể: một tập lớn dần theo thời gian, một đồ thị, một hàm trên một đường thẳng, hay một mẩu thông tin hữu hạn. Trường hợp ấy trở lại khi đã có định lý giải thích nó.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi khái niệm mới được chỉ ra ngay trên cùng vài ví dụ. Sau đó là các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Các Chương 1 đến 11 có các chương trình viết bằng ngôn ngữ Go. Chúng liệt kê các sàng và các tôpô, bó hóa các tiền bó nhỏ, tính giá trị của các công thức theo từng giai đoạn và chạy các biểu thức với hai tổ hợp tử. Chúng nằm trong thư mục `examples/F10` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có site, bó, bó hóa và bộ phân loại vật con. Vào cuối năm 2026, nó chưa có định lý Giraud, chưa có cấu xạ hình học và chưa có topos phân loại. Chương 12 đọc những gì đã có ở đó. Mỗi chương khác có nhiều nhất một bài tập trong Lean, và bạn có thể bỏ qua bài đó. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, và phần lớn dẫn bạn đi qua một chứng minh. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một số định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần cả một cuốn sách riêng. Định lý Barr ở Mục 10.8 và tính liên tục của mọi hàm trên các số thực của topos hữu hiệu ở Mục 11.9 là các ví dụ. Văn bản đánh dấu từng định lý như vậy và nói nơi tìm chứng minh của nó, và không chứng minh nào của cuốn sách này dùng chúng.

Ở đây, một kết quả mới chỉ có dưới dạng bản thảo được gọi là một tuyên bố. Văn bản cho ngày tháng và đường liên kết của nó, và nói rằng chưa có người phản biện nào kiểm tra nó. Không định lý nào của cuốn sách này là một tuyên bố như vậy, và không chứng minh nào dùng một tuyên bố như vậy.

## Cách đọc

Hãy cầm bút chì, và tính mỗi khái niệm mới cho các đồ thị có hướng trước khi đọc định lý đầu tiên về nó. Các đồ thị đủ nhỏ để vẽ được, mà đã có năm giá trị chân lý cho một cạnh.

Ba thói quen sẽ có ích.

Thứ nhất, hãy hỏi một phát biểu được nói tại giai đoạn nào. “Có một $x$” có thể đúng tại một giai đoạn vì một $x$ tồn tại ở đó, hoặc vì trên mỗi mảnh của một phủ có một $x$. Điều thứ hai yếu hơn, và sự khác nhau giữa hai điều là chủ đề của Chương 3.

Thứ hai, hãy hỏi một chứng minh dùng những quy tắc logic nào. Một chứng minh bằng phản chứng cho thấy một điều không sai. Trong một topos, như vậy là yếu hơn đúng. Văn bản nói rõ khi nó dùng luật bài trung hay tiên đề chọn.

Thứ ba, hãy đọc một định nghĩa bằng các mũi tên hai lần. Lần thứ nhất, hãy đọc nó trong phạm trù các tập hợp, nơi nó nói một điều mà bạn đã biết. Lần thứ hai, hãy đọc nó tại một giai đoạn của một tiền bó.

Năm họ ví dụ trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Các tập biến thiên theo một xích các giai đoạn, chẳng hạn các ngày trong một tuần.
- Các đồ thị có hướng, nơi một cạnh và một đỉnh là hai giai đoạn.
- Các tập với tác động của một nhóm.
- Các bó trên một không gian, nơi các giai đoạn là các tập mở.
- Từ Chương 8 trở đi, các bó ứng với “không không” trên một tập sắp thứ tự bộ phận, nơi một phát biểu đúng nếu nó đúng trên một phần trù mật.

## Ký hiệu

$\mathcal{C}$ và $\mathcal{D}$ là các phạm trù nhỏ, và $c$, $d$, $e$ là các vật của chúng, còn được gọi là các giai đoạn. $\mathsf{PSh}(\mathcal{C})$ là phạm trù các tiền bó tập hợp trên $\mathcal{C}$. Hạn chế của một phần tử $x \in P(c)$ theo một mũi tên $f \colon d \to c$ là $x \cdot f$. F6 viết $P(f)(x)$ cho nó. Các sàng là $S$ và $R$, một tôpô Grothendieck là $J$, và $\mathsf{Sh}(\mathcal{C}, J)$ là phạm trù các bó trên một site. $\mathsf{Sh}(X)$ là phạm trù các bó trên một không gian $X$.

$\mathcal{E}$ và $\mathcal{F}$ là các topos. Vật các giá trị chân lý là $\Omega$, với $\top \colon 1 \to \Omega$ cho “đúng”. $PX$ là vật tập lũy thừa của $X$, và $B^A$ là vật lũy thừa. Một cấu xạ hình học $f$ có ảnh ngược $f^*$ và ảnh trực tiếp $f_*$, với $f^* \dashv f_*$. Các ánh xạ $\exists_f$ và $\forall_f$ giữa các vật con là liên hợp trái và liên hợp phải của ảnh ngược. $U \Vdash \varphi(a)$ nói rằng $\varphi$ đúng với $a$ tại giai đoạn $U$.

Từ Chương 5 trở đi, từ “topos” không kèm tính từ nào nghĩa là một topos sơ cấp. Một phạm trù các bó trên một site nhỏ là một “topos Grothendieck”, và văn bản viết cả hai từ. Một tham chiếu như “F6, Mục 4.3” chỉ tới một mục của F6.

## Năm phần

Phần I, Chương 1 đến 3, nói về các tập biến thiên. Chương 1 tìm các giá trị chân lý, các tập con và các hàm của một phạm trù các tiền bó. Chương 2 nói một phủ là gì trong một phạm trù không có điểm. Chương 3 chứng minh rằng mỗi tiền bó có một bó liên kết, và tìm các giá trị chân lý của một phạm trù các bó.

Phần II, Chương 4 đến 6, nói một topos là gì. Chương 4 có các tiên đề Giraud, nhận ra các phạm trù bó. Chương 5 có các tiên đề ngắn hơn nhiều của Lawvere và Tierney. Chương 6 cho mỗi topos một ngôn ngữ trong đó ta suy luận được như với các tập hợp.

Phần III, Chương 7 và 8, nói về các ánh xạ giữa các topos. Chương 7 định nghĩa cấu xạ hình học và điểm, và chứng minh định lý Deligne rằng nhiều topos có đủ điểm. Chương 8 tìm các phần của một topos, mỗi phần ứng với một toán tử trên các giá trị chân lý của nó với ba quy tắc đơn giản.

Phần IV, Chương 9 và 10, có cột mốc. Chương 9 dựng một topos trong đó giả thuyết continuum sai và một topos trong đó nó đúng. Chương 10 dựng topos phân loại của một lý thuyết hình học.

Phần V, Chương 11 và 12, nói về tính toán. Chương 11 dựng một topos từ các chương trình. Chương 12 đọc các định nghĩa của cuốn sách trong Mathlib, và nói môn học này đi về đâu.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các kết quả chính trong các mục của nó dùng đến, và chương trình của @fig:f10-chapter-graph kiểm tra điều này theo từng mục. Một số ví dụ, nhận xét và kết quả phụ nhắc tới một mục nằm ngoài lộ trình. Bạn có thể bỏ qua chúng.

- Lộ trình ngắn nhất tới cột mốc: Mục 1.1 đến 1.7, 1.9, 2.1 đến 2.7, 3.1 đến 3.8 và 4.1 đến 4.4. Tiếp theo là Chương 5 và Mục 6.1 đến 6.6, 6.9, 7.1 đến 7.5, 8.1 đến 8.6 và 8.8. Cuối cùng là Chương 9 và Mục 10.1 đến 10.6.
- Chỉ tính độc lập của giả thuyết continuum: cùng lộ trình ấy, bỏ Chương 10, và chỉ lấy Mục 7.2 của Chương 7.
- Logic và tính toán: Mục 1.1 đến 1.7, 1.9, 2.1 đến 2.6, 3.1 đến 3.8 và 4.1 đến 4.3. Tiếp theo là Chương 5 và 6, Mục 7.2, 8.1 đến 8.6 và 8.8, và Chương 11.
- Hình học: Chương 1 đến 4, Mục 5.1 đến 5.8, và Chương 7.
- Lộ trình tới F23 Nền tảng đơn trị: Chương 1 đến 8, rồi Mục 12.8.
- Lộ trình tới các tập cô đặc: Chương 1 đến 4, Mục 5.1 đến 5.6 và 7.1 đến 7.8, và Chương 12.
- Một khóa học một học kỳ: Mục 1.1 đến 1.7, 1.9, 2.1 đến 2.7, 3.1 đến 3.8 và 4.1 đến 4.3. Tiếp theo là Chương 5 và Mục 6.1 đến 6.6 và 7.2. Khóa học kết thúc bằng Mục 6.9, 8.1 đến 8.6 và 8.8 cùng Chương 9, hoặc bằng Mục 7.3 đến 7.5 và 10.1 đến 10.6.
