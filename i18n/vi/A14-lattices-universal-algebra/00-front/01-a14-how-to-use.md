---
title: "Cách dùng cuốn sách này"
source: content/A14-lattices-universal-algebra/00-front/01-a14-how-to-use.md
source_hash: "b79092fe"
translator: agent
reviewed_by: ""
---

Một số lớp đại số (theo nghĩa đại số phổ dụng) được định nghĩa bằng các đồng nhất thức, tức là bằng các phương trình đúng với mọi giá trị của các biến. Các nhóm abel là các nhóm thỏa mãn $x y = y x$. Các lớp khác không có định nghĩa như vậy. Không danh sách đồng nhất thức nào định nghĩa các trường, và cũng không danh sách nào định nghĩa các nhóm cyclic. Làm thế nào để phân biệt hai loại lớp này?

Bảng có sáu lớp. Một nhóm là một đại số với một phép nhân, một phép lấy nghịch đảo và một phần tử đơn vị, nên các đại số con của nó là các nhóm con của nó. Một vành có $+$, $-$, $\cdot$, $0$ và $1$, nên một vành con chứa 1. Ba cột ở giữa hỏi ba câu hỏi. Một đại số con của một đại số thuộc lớp có lại thuộc lớp không? Một ảnh đồng cấu của một đại số thuộc lớp có lại thuộc lớp không? Một tích của các đại số thuộc lớp có lại thuộc lớp không?

| Lớp | Đại số con | Ảnh | Tích | Định nghĩa bằng đồng nhất thức |
| --- | --- | --- | --- | --- |
| nhóm abel | có | có | có | có: $x y = y x$ |
| nhóm có $x^2 = 1$ với mọi $x$ | có | có | có | có: $x x = 1$ |
| dàn phân phối | có | có | có | có: luật phân phối |
| nhóm cyclic | có | có | không: $\mathbb{Z}/2 \times \mathbb{Z}/2$ | không |
| nhóm hữu hạn | có | có | không: vô hạn nhân tử | không |
| trường | không: $\mathbb{Z}$ trong $\mathbb{Q}$ | không: vành có một phần tử | không: $\mathbb{Q} \times \mathbb{Q}$ | không |

Trong mỗi dòng, cột cuối nói “có” khi và chỉ khi ba cột ở giữa nói “có”. Đây là cột mốc của cuốn sách, định lý mà Garrett Birkhoff công bố năm 1935. Một lớp đại số định nghĩa được bằng các đồng nhất thức khi và chỉ khi nó đóng đối với ảnh đồng cấu, đại số con và tích. Chương 7 chứng minh định lý cho các đại số thuộc mọi kiểu.

Một ý tưởng chạy xuyên suốt cuốn sách. Họ tất cả các tập đóng đối với một quy tắc lập thành một dàn. Hai ánh xạ giữa hai loại đối tượng, mỗi ánh xạ đảo ngược quan hệ bao hàm, làm cho hai dàn thành ảnh gương của nhau. Cuốn sách dùng ý tưởng này bốn lần. Nó dùng ý tưởng này cho các tập đóng và các toán tử bao đóng ở Chương 1, và cho các phần tử và các lọc nguyên tố ở các Chương 2 đến 4. Nó dùng ý tưởng này cho các lớp đại số và các tập đồng nhất thức ở Chương 7, và cho các phép toán và các quan hệ ở các Chương 10 đến 12. @fig:a14-chapter-graph cho thấy mười hai chương và cách chúng phụ thuộc vào nhau.

::: figure fig:a14-chapter-graph {fig=a14-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn. Các khung của cùng một phần có chung một màu, và khung viền dày đánh dấu Chương 7, chương có cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng một chương mà từ đó có một đường đi theo các mũi tên tới nó, và hình không vẽ mũi tên cho cách dùng như vậy. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Một dàn là một tập sắp thứ tự trong đó hai phần tử bất kỳ có một cận trên nhỏ nhất và một cận dưới lớn nhất. Các nhóm con của một nhóm lập thành một dàn, và các iđêan của một vành, các tập đóng của một không gian và các lý thuyết của một logic cũng vậy. Đại số phổ dụng nghiên cứu những điểm chung của nhóm, vành, dàn và đại số Boole. Nó chứng minh các định lý đẳng cấu một lần cho tất cả chúng. Sau đó nó hỏi một phương trình mô tả được những lớp đại số nào, và một tập quan hệ cho phép những phép toán nào.

Cuốn sách bắt đầu với thứ tự. Phần I có các dàn, các toán tử bao đóng và các điểm bất động, luật môđula và luật phân phối, và các đối ngẫu Stone và Priestley. Các đối ngẫu này biến một đại số Boole hay một dàn phân phối thành một không gian. Các nhóm sắp thứ tự và định lý Hölder kết thúc Phần I. Phần II xây dựng đại số phổ dụng đến định lý Birkhoff và các điều kiện Mal'cev và Jónsson. Phần III có các clone (lớp đóng các phép toán), liên thông Galois giữa các phép toán và các quan hệ, và dàn Post gồm các clone trên hai phần tử. A22 Bài toán thỏa mãn ràng buộc bắt đầu từ Phần III.

Khi học xong cuốn sách, bạn có thể:

- chuyển qua lại giữa một dàn như một tập sắp thứ tự và như một đại số, và tìm các điểm bất động của một ánh xạ bảo toàn thứ tự;
- nhận ra các toán tử bao đóng và các dàn đại số, và xây dựng dàn các tập đóng của một phép đối cực;
- quyết định xem một dàn có môđula hay phân phối hay không qua các dàn con của nó, và biểu diễn mỗi dàn phân phối bằng các tập;
- đi từ một đại số Boole đến không gian Stone của nó và ngược lại, và từ một dàn phân phối đến không gian Priestley của nó và ngược lại;
- chứng minh định lý Hölder, và nói được những nhóm nào sắp thứ tự được;
- chứng minh các định lý đẳng cấu một lần cho mọi đại số, và viết một đại số dưới dạng một tích trực tiếp con của các đại số bất khả quy trực tiếp con;
- chứng minh định lý Birkhoff và tính đầy đủ của logic đẳng thức, và quyết định xem một lớp có phải là một đa tạp các đại số hay không;
- chứng minh các đặc trưng Mal'cev và Jónsson bằng hạng thức, và dùng bổ đề Jónsson để tìm các đa tạp con của một đa tạp;
- tính clone của một đại số và các quan hệ bất biến của nó, và chuyển qua lại giữa chúng;
- chứng minh định lý Taylor ở dạng với các đồng nhất thức độ cao một, dạng mà A22 dùng;
- chứng minh tiêu chuẩn Post cho các tập phép toán đầy đủ, đọc dàn Post, và chứng minh rằng tập các clone trên một tập có ba phần tử có lực lượng continuum.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất hoặc năm thứ hai cao học đã học xong A4 Vành, F2 Logic và G1 Tôpô. Sinh viên đại số, sinh viên logic và sinh viên khoa học máy tính đều dùng được. Người lớn học ở nhà cũng dùng được sách, vì mỗi bài tập đều có lời giải. A22 Bài toán thỏa mãn ràng buộc bắt đầu từ cuốn sách này.

Bạn cần những phần sau của các cuốn sách trước.

- Từ A4: iđêan và đồng cấu vành ở Mục 1.5 và 1.6, và vành thương cùng các định lý đẳng cấu ở Chương 2. Cũng cần iđêan tối đại nhờ bổ đề Zorn ở Mục 2.5, và định lý phần dư Trung Hoa ở Chương 7.
- Từ A3: nhóm con chuẩn tắc và nhóm thương ở Mục 3.3 và 3.4, và các định lý đẳng cấu cho nhóm ở Mục 3.5 và 3.6. Cũng cần dàn các nhóm con ở Mục 2.7.
- Từ F2: đại số Boole ở Mục 2.3 và 2.4, cùng với lọc, siêu lọc và định lý Stone ở Mục 2.5 và 2.6. Ngôn ngữ bậc nhất, hạng thức, cấu trúc và cấu trúc con nằm ở Chương 5. Siêu tích và định lý Łoś nằm ở Mục 8.3.
- Từ G1: không gian compact và không gian Hausdorff ở Mục 5.1 và 5.2, tích ở Mục 3.2, và định lý Tychonoff cùng khối lập phương Cantor ở Mục 9.1 và 9.4. Các Chương 3, 4 và 10 cần chúng, còn các chương khác thì không.
- Từ F1: quan hệ, quan hệ tương đương, phân hoạch, thứ tự bộ phận và cận trên nhỏ nhất ở Chương 6.
- Từ F3: bổ đề Zorn ở Mục 7.3, số thứ tự ở Chương 3, và đệ quy siêu hạn ở Chương 4.
- Từ N1: tính đầy đủ của tập số thực ở Mục 1.3, và tính trù mật của tập số hữu tỉ ở Mục 1.4.

Bạn không cần lý thuyết phạm trù, và không cần lý thuyết mô hình ngoài những gì có trong F2. Một số mục có nêu tên ngôn ngữ của phạm trù, nhưng không chứng minh nào cần nó. Nếu một chứng minh dùng thêm một sự kiện từ một cuốn sách trước, văn bản nêu chỗ của nó. Hãy làm bài kiểm tra @sec:a14-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi với các ví dụ nhỏ, chẳng hạn các nhóm con của một nhóm nhỏ hay các phép toán trên $\{0, 1\}$. Bạn kiểm tra được các dữ kiện bằng tay hoặc bằng vài dòng chương trình. Chương giải thích câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Các mục. Bạn gặp một khái niệm tổng quát lần đầu trên một ví dụ mà bạn tính được bằng tay. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó trong bốn dòng.
4. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
5. Các chương trình. Chúng được viết bằng ngôn ngữ Go, trong thư mục `examples/A14` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số trong văn bản. Mỗi chương có một gói. Gói của Chương 1 liệt kê các hệ tập đóng trên một tập nhỏ, tìm các điểm bất động nhỏ nhất, và xây dựng các lát cắt của một tập sắp thứ tự hữu hạn.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có dàn, dàn đầy đủ, định lý điểm bất động của Knaster và Tarski, toán tử bao đóng, liên thông Galois và phép bổ sung đầy đủ bằng lát cắt. Vào tháng 12 năm 2026 chúng tôi không tìm thấy clone hay đa tạp các đại số trong Mathlib. Mathlib định nghĩa không gian Priestley (`PriestleySpace`) nhưng không định nghĩa đối ngẫu Priestley. Một lần tìm kiếm trong Mathlib ở commit fc4f59e không thấy định lý Hölder cho nhóm sắp thứ tự. Vì vậy nhiều định lý của cuốn sách này vẫn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Từ 15 đến 18 bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) đánh dấu một bài toán dài hơn, đi từng bước tới một định lý nằm ngoài văn bản. Mỗi bài tập đều có lời giải.

## Ba loại phát biểu

Một vài định lý của môn học này cần những chứng minh dài từ các nguồn khác, và một số câu hỏi vẫn còn mở. Vì vậy cuốn sách xếp các phát biểu của nó thành ba loại.

- Phần lớn các định lý có chứng minh đầy đủ ở đây, hoặc trong một cuốn sách trước mà văn bản nêu tên.
- Một số định lý được phát biểu mà không chứng minh. Văn bản đánh dấu chúng bằng cụm từ “chỉ phát biểu”, nêu nguồn, và nói ngay tại chỗ đó rằng cuốn sách không chứng minh chúng. Không chứng minh nào của cuốn sách này dựa vào một định lý như vậy. Các ví dụ là danh sách các clone tối đại của Rosenberg ở Mục 10.7 và toàn bộ dàn Post ở Mục 12.5.
- Một số câu hỏi còn mở. Từ “mở” luôn đi kèm một ngày tháng. Một kết quả mới chỉ có dưới dạng bản thảo được gọi là một tuyên bố. Văn bản cho ngày tháng của nó, và không chứng minh nào dùng nó.

## Cách đọc

Hãy thử mỗi định lý trên các trường hợp nhỏ. Cuốn sách dùng đi dùng lại cùng các ví dụ, để bạn biết rõ chúng.

- Các xích 2, 3 và 4, trong đó xích $n$ có $n$ phần tử xếp thành một hàng.
- Hình vuông $2 \times 2$, hình thoi $M_3$ và ngũ giác $N_5$. Hai dàn cuối là các dàn có năm phần tử mà không phân phối.
- Các ước của 60, sắp thứ tự theo quan hệ chia hết.
- 15 phân hoạch của một tập có bốn phần tử.
- 6 nhóm con của nhóm đối xứng $S_3$, và 10 nhóm con của nhóm nhị diện cấp 8.
- Các đại số Boole có nhiều nhất 16 phần tử.
- Nhóm $\mathbb{Z}$ và các thương của nó, và các dàn tương đẳng của tất cả các ví dụ này.
- Các clone gồm các phép toán trên $\{0, 1\}$.

Ba thói quen sẽ có ích. Thứ nhất, hãy vẽ biểu đồ Hasse của một dàn nhỏ trước khi đọc một định lý về nó. Phần tử lớn hơn nằm cao hơn, và mỗi hình nêu tên phần tử nhỏ nhất và phần tử lớn nhất. Thứ hai, hãy thử mỗi phát biểu trên các trường hợp biên: đại số có một phần tử, xích 2, một tập không có phép toán nào, và tích của hai bản sao của một đại số. Thứ ba, hãy viết đầy đủ mỗi đồng nhất thức cùng các biến của nó. Từ Chương 7 trở đi, dấu $\approx$ đánh dấu một đồng nhất thức, đúng với mọi giá trị của các biến của nó. Dấu $=$ nói rằng hai phần tử bằng nhau.

Một đại số có một tập nền khác rỗng, như một cấu trúc của F2, và đại số có một phần tử là một đại số. F2 đòi hỏi $0 \neq 1$ trong một đại số Boole. Từ Mục 3.2 trở đi, cuốn sách này cũng tính cả đại số Boole có một phần tử, vì mỗi lớp định nghĩa bằng đồng nhất thức chứa một đại số có một phần tử. Mỗi kết quả của F2 mà cuốn sách trích dẫn chỉ được dùng cho các đại số Boole có $0 \neq 1$. Một dàn không nhất thiết có phần tử nhỏ nhất hay phần tử lớn nhất. Một dàn bị chặn có cả hai, và một đồng cấu giữa các dàn bị chặn giữ nguyên chúng.

## Ký hiệu

$L$ và $M$ là các dàn, còn $K$ luôn là một lớp đại số. Hội và giao của hai phần tử là $a \vee b$ và $a \wedge b$, như trong F2 cho đại số Boole. Hội và giao của một tập $S$ là $\bigvee S$ và $\bigwedge S$. Phần tử nhỏ nhất và phần tử lớn nhất là 0 và 1, khi chúng tồn tại. Xích có $n$ phần tử được viết là $n$, không in đậm, và văn bản nói “xích 3” ở lần dùng đầu tiên trong một mục. Hình thoi và ngũ giác là $M_3$ và $N_5$. Burris và Sankappanavar viết $M_5$ cho hình thoi, và Mục 2.2 nhắc lại điều này. Tập dưới chính và tập trên chính của $a$ là $\mathord{\downarrow} a$ và $\mathord{\uparrow} a$. Đoạn $[a, b]$ là tập các $x$ với $a \le x \le b$.

Một toán tử bao đóng là $C$ hoặc $\operatorname{cl}$. G1 viết bao đóng của một tập trong một không gian bằng một gạch ngang ở trên, và Mục 1.6 nói rằng đó là một toán tử bao đóng trong số nhiều toán tử bao đóng. Đại số con sinh bởi một tập $X$ là $\operatorname{Sg}(X)$. Dàn tương đẳng của một đại số $A$ là $\operatorname{Con} A$, và $\operatorname{Cg}(a, b)$ là tương đẳng sinh bởi một cặp. Tương đẳng nhỏ nhất và tương đẳng lớn nhất là $\Delta_A$ và $\nabla_A$. Thương là $A/\theta$, và $a/\theta$ là lớp của $a$. F1 viết $[a]$ cho cùng lớp đó, và Mục 6.4 nói điều này.

Tích quan hệ $\theta \circ \varphi$ là $\theta$ trước, rồi đến $\varphi$: một cặp $(a, c)$ thuộc nó khi $a \mathrel{\theta} b$ và $b \mathrel{\varphi} c$ với một $b$ nào đó. A3 lấy hợp thành các ánh xạ theo thứ tự ngược lại, và Chương 8 nói điều này một lần. Các toán tử lớp là $H$, $S$, $P$ và $P_u$, cho ảnh, đại số con, tích và siêu tích. Đa tạp sinh bởi $K$ là $V(K)$. Đại số hạng thức trên một tập biến $X$ là $T(X)$, và $F_K(X)$ là đại số tự do của $K$ trên $X$. Một đồng nhất thức là $s \approx t$. Các đồng nhất thức của $K$ là $\operatorname{Id} K$, và các mô hình của một tập đồng nhất thức $\Sigma$ là $\operatorname{Mod} \Sigma$. Phép toán hạng thức của một hạng thức $t$ trên $A$ là $t^A$.

Clone của một đại số $A$ là $\operatorname{Clo}(A)$, và phần có ngôi $n$ của nó là $\operatorname{Clo}_n(A)$. Clone của mọi phép toán trên một tập $A$ là $O_A$, và clone các phép chiếu là $P_A$. Các đa cấu của một tập quan hệ $\Gamma$ là $\operatorname{Pol} \Gamma$, và các quan hệ bất biến của một tập phép toán $F$ là $\operatorname{Inv} F$. Trong cuốn sách này, $\operatorname{Pol}$ không bao giờ có nghĩa là đa thức. Không gian Stone của một đại số Boole $A$ là $S(A)$, và không gian Priestley của một dàn phân phối $L$ là $X(L)$. Nón dương của một nhóm sắp thứ tự $G$ là $G^+$.

Một chỉ dẫn như “A4, Mục 2.2” trỏ tới một mục của A4.

## Ba phần

Phần I, các Chương 1 đến 5, có các dàn và thứ tự. Chương 1 đưa ra hai định nghĩa của dàn, chứng minh định lý điểm bất động của Knaster và Tarski, và xây dựng các dàn từ các toán tử bao đóng và các phép đối cực. Chương 2 chứng minh các tiêu chuẩn Dedekind và Birkhoff cho dàn môđula và dàn phân phối, và biểu diễn mỗi dàn phân phối bằng các tập. Chương 3 chứng minh đối ngẫu Stone giữa các đại số Boole và các không gian Hausdorff compact có một cơ sở gồm các tập vừa đóng vừa mở. Chương 4 mở rộng nó cho các dàn phân phối bằng đối ngẫu Priestley. Chương 5 sắp thứ tự các nhóm và chứng minh định lý Hölder: mỗi nhóm sắp thứ tự Archimedes đẳng cấu, như một nhóm sắp thứ tự, với một nhóm con của tập số thực.

Phần II, các Chương 6 đến 9, có đại số phổ dụng. Chương 6 chứng minh các định lý đẳng cấu cho mọi đại số và định lý Birkhoff về tích trực tiếp con. Chương 7 xây dựng các đại số tự do và chứng minh cột mốc, cùng với tính đầy đủ của logic đẳng thức. Chương 8 chứng minh định lý Mal'cev về các đa tạp mà các tương đẳng giao hoán với nhau. Chương 9 chứng minh bổ đề Jónsson và định lý Baker và Pixley.

Phần III, các Chương 10 đến 12, có các clone và các quan hệ. Chương 10 định nghĩa clone và đa cấu, và chứng minh định lý Taylor. Chương 11 làm việc trên một tập hữu hạn. Nó chứng minh rằng các ánh xạ Pol và Inv cho tương ứng các clone với các tập quan hệ đóng đối với phép định nghĩa bằng công thức dương nguyên thủy. Chương 12 chứng minh tiêu chuẩn Post và vẽ dàn Post gồm các clone trên $\{0, 1\}$.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các chứng minh trong các mục của nó dùng đến, và chương trình của @fig:a14-chapter-graph kiểm tra điều này theo từng mục. Các lộ trình bỏ qua mục đầu tiên của mỗi chương, mục có câu hỏi mở đầu. Bạn cũng nên đọc mục đó: nó không cần gì trước, và nó nói vì sao có chương ấy.

- Lộ trình ngắn nhất tới cột mốc: Mục 1.2 đến 1.4, 1.6 đến 1.8, 6.2 đến 6.5 và 7.2 đến 7.6.
- Dàn và đối ngẫu: các Chương 1 đến 4.
- Nhóm sắp thứ tự: Mục 1.2 đến 1.4 và 2.2 đến 2.5, và Chương 5.
- Con đường tới A22: Mục 1.2 đến 1.4, 1.6 đến 1.8, 2.2, 6.2 đến 6.6, 7.2 đến 7.6 và 7.8. Tiếp theo là Mục 8.2, 8.3, 8.5, 9.2, 9.7, 10.2 đến 10.6 và 11.2 đến 11.6.
- Một khóa học một học kỳ: các Chương 1, 2, 6 và 7, rồi Mục 8.2, 8.3, 8.5, 9.2 đến 9.4 và 10.2 đến 10.6. Chương 12 có thể đọc vào cuối khóa mà không cần bài giảng.
