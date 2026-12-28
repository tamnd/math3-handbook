---
title: "Cách dùng cuốn sách này"
source: content/A15-finite-group-theory/00-front/01-a15-how-to-use.md
source_hash: "618f1a4e"
translator: agent
reviewed_by: ""
---

Hãy lấy một cỗ bài có bảy lá khác nhau. Cách tráo thứ nhất chuyển lá trên cùng xuống dưới cùng. Cách tráo thứ hai do bạn chọn, là một trong $7! = 5040$ cách sắp xếp lại. Bây giờ hãy dùng hai cách tráo ấy nhiều lần, theo thứ tự nào cũng được. Bạn có thể đưa cỗ bài về bao nhiêu thứ tự khác nhau?

Các thứ tự đạt được tạo thành một nhóm, nên số của chúng chia hết 5040. Số 5040 có 60 ước, và 30 ước trong đó là bội của 7. Một chương trình ngắn đi qua cả 5040 cách chọn cách tráo thứ hai và chỉ tìm thấy bảy đáp án: 7, 14, 21, 42, 168, 2520 và 5040. Trong các cách chọn đó, 4704 cách dẫn tới một nửa số thứ tự hoặc tới mọi thứ tự. Số 168 đến từ 294 cách chọn, còn bốn số đầu tiên gộp lại đến từ 42 cách còn lại.

Vì sao thiếu 84, 210 hay 840? Cách tráo thứ nhất chuyển mọi lá bài theo một chu trình, và 7 là số nguyên tố. Vì vậy nhóm không thể giữ nguyên một cách chia các lá bài thành những tập nhỏ hơn có cỡ bằng nhau, trừ cách chia thành từng lá một. Một nhóm có tính chất này được gọi là nguyên thủy, và có ít nhóm như thế. Chương 1 giải thích các số 7, 14, 21 và 42: chúng thuộc về các ánh xạ $x \mapsto ax + b$ modulo 7. Chương 8 dựng nhóm có 168 phần tử theo hai cách khác nhau, và Chương 10 hỏi cùng câu hỏi đó cho một cỗ bài có cỡ bất kỳ. Câu trả lời là cột mốc của cuốn sách này, định lý O'Nan-Scott. Định lý nói rằng mỗi nhóm nguyên thủy hữu hạn thuộc một trong năm kiểu. @fig:a15-chapter-graph cho thấy mười một chương và cách chúng phụ thuộc vào nhau.

::: figure fig:a15-chapter-graph {fig=a15-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này, với tên ngắn. Các khung của cùng một phần có chung một màu, và viền dày đánh dấu Chương 10, chương có cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng một chương mà từ đó có một đường đi theo các mũi tên tới nó, và hình không vẽ mũi tên riêng cho cách dùng ấy. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

A3 tách các nhóm hữu hạn thành những nhóm đơn, và A8 nghiên cứu một nhóm qua các đặc trưng của nó. Cuốn sách này dùng một phương pháp thứ ba. Nó xem xét các nhóm con có cấp là lũy thừa của một số nguyên tố, và các nhóm con chuẩn hóa chúng. Các nhóm con địa phương này thường nhỏ hơn cả nhóm rất nhiều, và ta thường mô tả được chúng trọn vẹn. Điều bất ngờ là chúng cho biết rất nhiều về cả nhóm.

Một ví dụ là định lý Burnside ở Chương 4. Giả sử một nhóm con Sylow $P \ne 1$ nằm trong tâm của chuẩn hóa tử của chính nó. Khi đó $G$ có một nhóm con chuẩn tắc chỉ giao với $P$ tại 1 và có nhóm thương là $P$, nên $G$ không phải là nhóm đơn, trừ khi nó có cấp nguyên tố. Chứng minh viết ra một đồng cấu từ $G$ đến $P$, mặc dù giả thiết không hề nhắc tới một đồng cấu nào. Với các định lý như vậy, một trang tính toán số học cho thấy $A_5$ là nhóm đơn không abel duy nhất có ít hơn 168 phần tử.

Người ta đã biết hết các nhóm đơn hữu hạn. Việc phân loại chúng cần khoảng một trăm tác giả và hơn mười nghìn trang. Không một cuốn sách nào chứng minh được nó, và cuốn sách này cũng không thử. Cuốn sách giải thích phát biểu, chứng minh những phần vừa sức với một giáo trình đầu tiên, và dựng các họ lớn nhất. Mỗi khi một kết quả dựa vào sự phân loại, cuốn sách đều nói rõ.

Khi học xong cuốn sách, bạn có thể:

- tìm các khối của một nhóm hoán vị, và xác định nó có nguyên thủy không, có 2-bắc cầu không, hay có phải là cả nhóm đối xứng không;
- dùng các hoán tử, nhóm con Frattini và các dạng trên $\mathbb{F}_p$ để mô tả một $p$-nhóm;
- tách một nhóm theo một nhóm con chuẩn tắc có cấp và chỉ số nguyên tố cùng nhau, và tìm các nhóm con Hall trong một nhóm giải được;
- tính một phép chuyển, và dùng nó để chứng minh rằng mọi nhóm có một cấp cho trước đều không đơn;
- đọc từ chuẩn hóa tử của một vài nhóm con xem những phần tử nào của một nhóm con Sylow liên hợp với nhau trong cả nhóm;
- mô tả các nhóm Frobenius, và chứng minh rằng hạt nhân của chúng lũy linh;
- tính nhóm con Fitting và nhóm con Fitting suy rộng, và dùng tính chất rằng nhóm con thứ hai chứa tâm hóa tử của nó;
- chứng minh rằng các nhóm $\mathrm{PSL}_n(q)$, $\mathrm{PSp}_{2m}(q)$ và $\mathrm{PSU}_n(q)$ là đơn, trừ vài ngoại lệ, và tính cấp của các nhóm cổ điển;
- tìm kiểu của một nhóm nguyên thủy hữu hạn, và giải thích chứng minh của định lý O'Nan-Scott;
- phát biểu chính xác định lý phân loại, nói nó đã được chứng minh thế nào, và dùng nó một cách cẩn thận.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong A8 Biểu diễn của nhóm hữu hạn. Người lớn học ở nhà cũng dùng được sách, vì mỗi bài tập có lời giải hoặc gợi ý. A24 Lý thuyết nhóm tiệm cận và A26 Biểu diễn của nhóm hữu hạn kiểu Lie bắt đầu từ cuốn sách này.

Bạn cần những phần sau của các cuốn sách trước.

- Từ A3: tác động và quỹ đạo ở Chương 4, các định lý Sylow ở Chương 5, và các hoán vị cùng tính đơn của $A_n$ ở Chương 6. Bạn cũng cần tích nửa trực tiếp và tích vòng hoa ở Chương 7, nhóm abel hữu hạn ở Chương 8, dãy hợp thành ở Chương 9, và nhóm giải được cùng nhóm lũy linh ở Chương 10. Chương 2 dùng các nhóm cấp $p^3$ ở Chương 12 của A3. Các Chương 2, 3 và 4 dùng nhóm tự do và phép trình bày của nhóm ở Chương 11 của A3.
- Từ A8: định lý Maschke ở Mục 2.2, các đặc trưng và tính trực giao của chúng ở Chương 3, hạt nhân ở Mục 4.3, đặc trưng cảm sinh và đặc trưng hoán vị ở Chương 5, và lớp kép ở Mục 6.1. Mục 7.5 có định lý Burnside về các cấp $p^a q^b$, và Mục 7.6 có định lý Frobenius. Chương 6 của cuốn sách này dùng các bảng đặc trưng ở Mục 4.2 và 4.5 của A8, còn Chương 8 dùng các lớp kép ở Mục 6.6 của A8. Chương 11 dùng kết quả đếm số căn bậc hai ở Mục 10.4 của A8 và nhắc lại các khối ở Mục 11.7 của A8.
- Từ A6: bổ đề Schur và các môđun nửa đơn ở Chương 10.
- Từ A4: đặc số và ánh xạ Frobenius ở Chương 3, và các trường hữu hạn ở Mục 6.4. Mục 5.7 của cuốn sách này dùng kết quả ở Mục 2.6 của A4 về một trường chứa một nghiệm của một đa thức cho trước.
- Từ A2: các dạng song tuyến tính, dạng toàn phương và dạng thay phiên ở Chương 10, và lũy thừa ngoài ở Chương 12. Mục 5.7 của cuốn sách này dùng các vectơ riêng chung ở Mục 4.6 của A2.

Bạn không cần lý thuyết Galois, đối đồng điều của nhóm, nhóm đại số hay hình học xạ ảnh. Một số mục có nhắc tới chúng, nhưng không chứng minh nào dùng chúng. Hãy làm bài kiểm tra @sec:a15-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi về một nhóm nhỏ, chẳng hạn nhóm đơn cấp 168 hay các phép đối xứng của một hình vuông. Bạn kiểm tra được các dữ kiện bằng tay hoặc bằng vài dòng chương trình. Chương giải thích câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Một khái niệm tổng quát được gặp lần đầu trên một nhóm mà bạn đã biết. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời.
5. Mục cuối về tính toán. Các thuật toán của mục này làm việc với các hoán vị hoặc các ma trận. Chúng được viết bằng ngôn ngữ Go, trong thư mục `examples/A15` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số trong văn bản.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có các tác động nguyên thủy, phép chuyển cùng định lý Burnside, nhóm con Frattini, và một chứng minh rằng $\mathrm{PSL}_2$ là đơn trên mỗi trường có ít nhất bốn phần tử. Nó không có nhóm con Hall, không có nhóm con Fitting và không có định lý O'Nan-Scott, nên nhiều định lý của cuốn sách này vẫn đang chờ một chứng minh hình thức ở đó. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Mười tám bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bài tập bốn sao (★★★★) là một dự án nhỏ với chương trình của chương. Mỗi bài tập có lời giải hoặc gợi ý.

## Ba loại phát biểu

Trong phần lớn các sách toán, mỗi định lý có chứng minh ngay trong sách hoặc trong một cuốn trước đó. Môn học này không cho phép như vậy, nên cuốn sách xếp các phát biểu của nó thành ba loại.

- Phần lớn các định lý có chứng minh đầy đủ ở đây.
- Một số định lý được phát biểu mà không chứng minh. Văn bản nói rằng chúng chỉ được phát biểu, và nêu nguồn. Định lý phân loại các nhóm đơn hữu hạn và định lý cấp lẻ của Feit và Thompson là hai định lý quan trọng nhất thuộc loại này.
- Một số định lý giả sử một kết quả chỉ được phát biểu ở đây. Giả thiết đó nằm trong định lý, viết bằng lời. Một ví dụ là câu của định lý O'Nan-Scott bắt đầu bằng “Giả sử giả thuyết Schreier đúng”.

Không chứng minh nào lặng lẽ dùng một định lý không được chứng minh ở đây. Vì vậy chính phát biểu của một định lý đã cho bạn biết nó có dựa vào sự phân loại hay không. Một kết quả mới chỉ có dưới dạng bản thảo được gọi là một tuyên bố. Văn bản cho ngày tháng của nó, và không chứng minh nào dùng nó.

## Cách đọc

Hãy thử mỗi định lý trên các nhóm nhỏ. Một vài nhóm trong số đó trở lại trong nhiều chương.

- $S_4$, với nhóm con chuẩn tắc $V_4$ và ba 2-nhóm con Sylow của nó.
- $A_5$ cấp 60 và phủ kép $\mathrm{SL}_2(5)$ của nó.
- Nhóm $\mathrm{GL}_3(2)$ cấp 168, tác động trên bảy điểm và trên bảy đường thẳng của mặt phẳng xạ ảnh nhỏ nhất.
- $S_6$, nhóm đối xứng duy nhất có một tự đẳng cấu không phải là phép liên hợp.
- Nhóm afin gồm mọi ánh xạ $x \mapsto ax + b$ trên một trường hữu hạn.
- Nhóm của hai cách tráo mười hai lá bài mở đầu Chương 1. Nó có 95040 phần tử, và đến Chương 11 ta mới biết tên của nó.

Ba thói quen sẽ có ích. Thứ nhất, hãy tính cấp của nhóm, và viết nó thành tích các thừa số nguyên tố. Cấp thường quyết định định lý nào có thể áp dụng. Thứ hai, hãy vẽ các nhóm con mà một chứng minh dùng thành một sơ đồ, với các nhóm con lớn hơn ở phía trên. Nhiều chứng minh của cuốn sách này đi từng bước theo các đường của một sơ đồ như vậy. Thứ ba, hãy tìm chỗ mà một giả thiết được dùng. Nếu cấp của hai nhóm phải nguyên tố cùng nhau, hãy tìm một ví dụ trong đó chúng không như vậy và định lý sai.

Nhiều lập luận lấy một phản ví dụ có cấp nhỏ nhất. Khi đó mọi nhóm nhỏ hơn đều tuân theo định lý, và chứng minh tìm một nhóm con chuẩn tắc để chia cho nó. Khi đọc một chứng minh như vậy, hãy viết các tính chất của phản ví dụ thành một danh sách. Chứng minh kết thúc khi hai dòng của danh sách mâu thuẫn với nhau.

## Ký hiệu

Mọi nhóm trong cuốn sách này đều hữu hạn, trừ khi văn bản nói khác. Một nhóm tác động từ bên trái, và $gx$ là ảnh của điểm $x$ qua $g$. Nhóm con ổn định của $x$ là $G_x$. Hoán tử là $[a, b] = aba^{-1}b^{-1}$, như trong A3. $H \le G$ nói rằng $H$ là một nhóm con, và $N \trianglelefteq G$ nói rằng $N$ chuẩn tắc. Chỉ số của $H$ là $|G : H|$.

Nhiều sách về nhóm hữu hạn viết tác động từ bên phải. Ở đó $x^g$ là ảnh của $x$, và cũng là phần tử liên hợp $g^{-1}xg$, còn hoán tử là $a^{-1}b^{-1}ab$. Để dịch một công thức của một cuốn sách như vậy, hãy giữ nguyên các phần tử và đọc mỗi tích theo thứ tự ngược lại. Khi đó $g^{-1}xg$ trở thành $gxg^{-1}$, và hoán tử $[a, b]$ của cuốn sách ấy trở thành $[b, a]$ của chúng ta.

Các chữ $p$ và $q$ là số nguyên tố. Trong Chương 8, 9 và 11, $q$ là một lũy thừa của số nguyên tố $p$. Một tập các số nguyên tố là $\pi$, và $\pi'$ là tập mọi số nguyên tố còn lại. $O_p(G)$ là $p$-nhóm con chuẩn tắc lớn nhất, và $O_{p'}(G)$ là nhóm con chuẩn tắc lớn nhất có cấp nguyên tố cùng nhau với $p$. $\Phi(G)$ là nhóm con Frattini, $F(G)$ là nhóm con Fitting, $E(G)$ là tầng (layer) của $G$, và $F^*(G) = E(G)F(G)$ là nhóm con Fitting suy rộng. $\operatorname{Soc}(G)$ là đế. Trong Chương 10, $T$ là một nhóm đơn không abel, và $T^k$ là tích của $k$ bản sao của nó.

$D_n$ là nhóm nhị diện có $2n$ phần tử, như trong A3. Với $Q_{2^n}$ và $SD_{2^n}$, chỉ số dưới là cấp của nhóm. Trường có $q$ phần tử là $\mathbb{F}_q$, và $\mathrm{GL}_n(q)$ thay cho $\mathrm{GL}_n(\mathbb{F}_q)$. Các phần tử của ma trận trong nhóm unita $\mathrm{GU}_n(q)$ nằm trong $\mathbb{F}_{q^2}$. Một tham chiếu như “A3, Mục 5.3” chỉ tới một mục của A3.

## Năm phần

Phần I, Chương 1 và 2, có hai ngôn ngữ của cuốn sách. Chương 1 nghiên cứu các nhóm hoán vị qua các khối của chúng, và chứng minh các định lý Jordan. Một trong số đó nói rằng một nhóm nguyên thủy có một 3-chu trình chứa cả nhóm thay phiên. Chương 2 bàn về các nhóm có cấp là lũy thừa của một số nguyên tố. Số nhóm như vậy quá lớn để lập một danh sách. Chương mô tả những nhóm có một nhóm con cyclic lớn và các nhóm siêu đặc biệt (extraspecial).

Phần II, Chương 3 đến 5, có các phương pháp địa phương. Chương 3 tách một nhóm theo một nhóm con chuẩn tắc có cấp và chỉ số nguyên tố cùng nhau, và mở rộng các định lý Sylow cho các tập số nguyên tố trong nhóm giải được. Chương 4 dựng phép chuyển và chứng minh định lý Burnside. Chương 5 hỏi khi nào hai phần tử của một nhóm con Sylow liên hợp với nhau trong cả nhóm. Định lý Alperin trả lời câu hỏi này bằng chuẩn hóa tử của một vài nhóm con.

Phần III, Chương 6 và 7, nói về các nhóm con chuẩn tắc. Chương 6 chứng minh định lý Thompson rằng hạt nhân Frobenius lũy linh. Chương 7 dựng nhóm con Fitting suy rộng, nhóm con kiểm soát phần còn lại của nhóm.

Phần IV, Chương 8 và 9, dựng các nhóm đơn từ các ma trận. Chương 8 bàn về các nhóm $\mathrm{PSL}_n(q)$, và Chương 9 bàn về các nhóm giữ nguyên một dạng thay phiên, dạng Hermite hoặc dạng toàn phương.

Phần V, Chương 10 và 11, ghép các phần lại với nhau. Chương 10 chứng minh định lý O'Nan-Scott. Chương 11 phát biểu định lý phân loại, dựng các nhóm Mathieu, và chứng minh định lý Brauer-Fowler, định lý đã biến việc phân loại thành một kế hoạch.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến, và chương trình của @fig:a15-chapter-graph kiểm tra điều này theo từng mục.

- Lộ trình ngắn nhất tới cột mốc: Mục 1.1 đến 1.4, 1.6 và 2.1 đến 2.3. Tiếp theo là Mục 3.1 đến 3.4, 3.8, 4.1 đến 4.4 và 4.8. Cuối cùng là Mục 7.1 đến 7.5, 7.7 và 10.1 đến 10.8.
- Các phương pháp địa phương: Mục 1.1 đến 1.3, 1.6, 1.7 và 2.1 đến 2.5. Tiếp theo là Mục 3.1 đến 3.4, 3.8, 4.1 đến 4.5 và 4.8. Cuối cùng là Mục 5.1 đến 5.8, 6.1 đến 6.6, 6.8 và 7.1 đến 7.6.
- Nhóm giải được: Mục 1.1 đến 1.3, 1.6, 1.7 và 2.1 đến 2.5, và Chương 3. Tiếp theo là Mục 4.1, 4.2, 4.4, 4.5, 6.1, 6.2, 6.5, 7.1 đến 7.3 và 7.6.
- Các nhóm tuyến tính và nhóm cổ điển: Mục 1.1 đến 1.3, 1.6, 1.7, 2.1 đến 2.3, 3.1 và 3.8. Tiếp theo là Mục 4.1 đến 4.4, 4.7, 4.8, 7.1 đến 7.5 và 7.7. Cuối cùng là Chương 8 và 9, và Mục 11.1 và 11.2.
- Lộ trình tới A24 Lý thuyết nhóm tiệm cận: Chương 1, và Mục 2.1 đến 2.3, 2.7, 2.9, 3.1 đến 3.4 và 3.8. Tiếp theo là Mục 4.1 đến 4.4, 4.7, 4.8, 7.1 đến 7.5, 7.7 và 8.1 đến 8.7. Cuối cùng là Mục 9.1 đến 9.4, 9.8, 10.1 đến 10.9, 11.1, 11.2, 11.7 và 11.8.
- Lộ trình tới A26 Biểu diễn của nhóm hữu hạn kiểu Lie: Mục 1.1 đến 1.3, 1.6, 1.7, 2.1, 2.2 và 2.4. Tiếp theo là Mục 4.1 đến 4.4 và 4.6 đến 4.8. Tiếp theo là Mục 5.1 đến 5.6, 5.8, 6.1 đến 6.3, 6.8 và 8.1 đến 8.7. Cuối cùng là Mục 9.1 đến 9.8, 11.1, 11.2 và 11.8.
- Một khóa học một học kỳ: Mục 1.1 đến 1.7, 2.1 đến 2.5, 3.1 đến 3.3, 3.5 và 3.8. Tiếp theo là Mục 4.1 đến 4.4, 4.7, 4.8, 5.1 đến 5.4, 7.1 đến 7.5 và 8.1 đến 8.4.
