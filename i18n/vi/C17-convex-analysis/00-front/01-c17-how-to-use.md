---
title: "Cách dùng cuốn sách này"
source: content/C17-convex-analysis/00-front/01-c17-how-to-use.md
source_hash: "cf7c3598"
translator: agent
reviewed_by: ""
---

Hãy cực đại hóa $3x_1 + 2x_2$ với các điều kiện $x_1 + x_2 \le 4$, $x_1 + 3x_2 \le 6$, $x_1 \le 3$ và $x_1, x_2 \ge 0$. Điểm $(3, 1)$ thỏa mãn các điều kiện và có giá trị 11. Làm sao chứng minh rằng không điểm nào khác tốt hơn? Hãy cộng hai lần điều kiện thứ nhất với điều kiện thứ ba: $3x_1 + 2x_2 = 2(x_1 + x_2) + x_1 \le 8 + 3 = 11$. Các số $(2, 0, 1)$ là một chứng minh trọn vẹn của cận này, và C4 cho thấy mỗi bài toán quy hoạch tuyến tính có nghiệm đều có những số như vậy. Bây giờ hãy cực tiểu hóa $x_1$ với điều kiện ma trận đối xứng có các hàng $(0, x_1, 0)$, $(x_1, x_2, 0)$ và $(0, 0, x_1 + 1)$ là nửa xác định dương. Phần tử đầu tiên trên đường chéo của nó là 0, nên hàng đầu của nó bằng 0, và mọi điểm thỏa mãn điều kiện đều có $x_1 = 0$. Giá trị nhỏ nhất là 0. Nhưng cận tốt nhất mà các nhân tử chứng minh được ở đây là $-1$. Vì sao phương pháp này không còn đúng với ma trận trong khi vẫn đúng với quy hoạch tuyến tính, và sửa nó bằng cách nào? Và phương pháp này trở thành gì khi ẩn là một hàm? Cuốn sách này trả lời các câu hỏi đó. @fig:c17-chapter-graph cho thấy mười hai chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:c17-chapter-graph {fig=c17-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên rút gọn, trong các khung ứng với bốn phần. Lộ trình ngắn nhất đến cột mốc nằm trong các Chương 11 và 12, được tô nền. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương có một đường đi theo các mũi tên dẫn tới nó. Bảng các lộ trình đọc dưới đây nêu tên các mục, vì một chương thường chỉ dùng vài mục của một chương trước. Hình chỉ vẽ những mũi tên không suy ra được từ một đường đi khác gồm các mũi tên.
:::

## Vì sao nên đọc

Một phương pháp xuyên suốt cuốn sách này. Mỗi bài toán lồi có một bài toán đối ngẫu, và mỗi điểm đối ngẫu là một chứng minh cho một cận. Trước hết bạn tách hai tập lồi bằng một phiếm hàm tuyến tính. Sau đó bạn viết phiếm hàm này dưới dạng một hàm liên hợp, một dưới gradient, một nhân tử hay một vectơ bù. Lần nào bạn cũng đặt ra hai câu hỏi sau. Cận đối ngẫu tốt nhất có bằng giá trị của bài toán không? Có điểm đối ngẫu nào đạt được cận đó không?

Trong $\mathbb{R}^n$ các câu trả lời của C4 thường là có. Trong một không gian vô hạn chiều, có thể không có phiếm hàm nào tách được hai tập lồi đóng rời nhau. Tập các điểm mà tại đó một hàm lồi đóng nhận giá trị hữu hạn có thể trù mật và không có điểm trong nào, và khi đó các định lý của C4 về dưới gradient không áp dụng được. Cuốn sách này tìm ra các giả thiết đúng, chứng minh các định lý, và cho một ví dụ về mỗi trường hợp mà kết luận không còn đúng. Sau đó nó dùng phương pháp này cho các toán tử, cho các hàm không lồi, và cho quy hoạch tuyến tính và quy hoạch nón. Cột mốc của cuốn sách là định lý của Nesterov và Nemirovski về phương pháp bám đường. Định lý nói về một bài toán lồi trên một tập bị chặn có một hàm chắn tự tương hợp với tham số $\nu$. Từ một điểm trong cho trước, $O(\sqrt{\nu} \log(\nu/\varepsilon))$ bước của phương pháp Newton giải bài toán với độ chính xác tương đối $\varepsilon$. Hằng số chỉ phụ thuộc vào việc điểm trong đó gần biên đến mức nào.

Khi học xong cuốn sách, bạn có thể:

- nói khi nào một phiếm hàm tách hai tập lồi trong một không gian vô hạn chiều, và cho hai tập mà không phiếm hàm nào tách được;
- tính các hàm liên hợp, các hàm lùi xa và các $\varepsilon$-dưới vi phân, kể cả của các phiếm hàm tích phân;
- viết bài toán đối ngẫu của một bài toán lồi từ một phép nhiễu, và nêu tên giả thiết khép khe đối ngẫu;
- phân biệt việc hai giá trị bằng nhau với việc có một điểm đạt được giá trị đó, và cho một ví dụ về mỗi trường hợp mà điều đó không xảy ra;
- giải một phương trình với một toán tử đơn điệu, và tách một tổng của hai toán tử thành các bước mà bạn tính được;
- dùng một dưới vi phân khi không có tính lồi, và kiểm tra tính chính quy mêtric bằng một đối đạo hàm;
- chặn khoảng cách đến một tập đa diện bằng phần dư, và giải thích vì sao quy hoạch tuyến tính giải được trong thời gian đa thức;
- nói những gì đã biết về đường kính của các tập đa diện, và từ các đa diện con thoi dài dựng những đa diện lồi vượt quá cận của Hirsch;
- viết một bài toán thành một quy hoạch nón với nón Lorentz, nón mũ và nón nửa xác định dương;
- sửa một quy hoạch nửa xác định có khe đối ngẫu, bằng phép rút gọn mặt;
- kiểm tra một đa thức có hyperbolic hay không, và viết ra nón và hàm chắn của nó;
- tính tham số của một hàm chắn, và chứng minh số bước của một phương pháp bám đường mà chỉ dựa vào hàm chắn đó.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên cao học đã học xong C4 Tối ưu hóa và N7 Giải tích hàm. Nó cũng dành cho những người lớn tự học. C31 Phương pháp cấp một và C32 Quy hoạch nửa xác định và tổng bình phương bắt đầu từ cuốn sách này.

Bạn cần C4 cho cả bốn phần. Từ C4 bạn cần Chương 1 về tập lồi, Chương 2 về hàm lồi, Mục 3.4 và 3.6 về định lý KKT và điều kiện Slater, và Chương 4 về đối ngẫu. Chương 5 của cuốn sách này còn dùng Mục 10.2 và 10.3 của C4 về các toán tử gần kề, và Mục 7.3 dùng phân tích Moreau ở Mục 10.3. Mục 6.8 dùng bất đẳng thức Kurdyka-Łojasiewicz ở Mục 12.2 của C4. Phần III dùng Mục 5.1 đến 5.6 về quy hoạch tuyến tính, và Phần IV dùng Mục 8.2 về phương pháp Newton tắt dần và Mục 9.3 đến 9.7 về các phương pháp điểm trong.

Bạn cần N7 cho Phần I và II. Một số mục của Phần III và IV, như Mục 8.2 và 11.5, dùng các mục của Phần I, nên chúng cũng cần N7. Chương 4 của N7 cho định lý Hahn-Banach cùng phép tách trong một không gian định chuẩn. Chương 7 cho các tôpô yếu, với bổ đề Mazur, định lý Banach-Alaoglu và định lý Krein-Milman. Từ N7 bạn còn cần Mục 2.1, 2.4 và 2.7 về không gian Hilbert, và Chương 6 về các không gian đối ngẫu của $L^p$. Mục 5.2 và 5.3 cho định lý Banach-Steinhaus và định lý ánh xạ mở. Mục 12.2 của N7 cho các không gian lồi địa phương, còn Mục 9.2 và 9.8 cho các toán tử compact và định lý điểm bất động mà Mục 5.6 của cuốn sách này cần.

Một số định lý đến từ các cuốn sách làm nền tảng cho hai cuốn đó. Từ F3 bạn cần bổ đề Zorn ở Mục 7.3, và từ N1 cần bất đẳng thức Grönwall ở Mục 17.6. Từ N2 bạn cần tập compact và giá trị cực trị ở Mục 2.3 và 2.5, công thức Taylor ở Mục 6.4, và ánh xạ co ở Mục 8.2. Từ N3 bạn cần định lý Baire ở Mục 9.2, ánh xạ co ở Chương 8, và các định lý hàm ngược và hàm ẩn ở Mục 11.6 và 11.7. Từ N6 bạn cần các định lý hội tụ ở Chương 6, định lý Fubini ở Chương 7, và Mục 8.5 về các dãy con hội tụ hầu khắp nơi. Bạn còn cần phép đổi biến tuyến tính ở Mục 11.1 của N6 và biểu diễn Riesz của các phiếm hàm trên $C(K)$ ở Mục 12.4. Từ G1 bạn cần các không gian compact ở Chương 5 và định lý Tychonoff ở Chương 9. Từ A1 bạn cần quy tắc Cramer ở Mục 7.7, định lý phổ ở Mục 12.2 và phân tích Cholesky ở Mục 12.5. Từ A2 bạn cần căn bậc hai dương ở Mục 9.6 và định lý Courant-Fischer ở Mục 13.5. Văn bản nhắc lại mỗi định lý này ở chỗ dùng đến nó.

Bạn không cần tất cả những điều này ngay từ đầu. Mục 11.2 đến 11.4 và 12.2 đến 12.4 dẫn đến cột mốc. Chúng dùng C4 và giải tích của N2 và N3, và không dùng định lý nào của N7. Chương 7 chỉ dùng C4, đại số tuyến tính, và từ N6 là phép đổi biến tuyến tính. Hãy làm bài kiểm tra @sec:c17-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án nêu tên mục của một cuốn sách trước dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình, và một câu hỏi mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Mục đầu tiên của một chương là một trường hợp nhỏ với các con số. Các mục khác cho các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ. Một ví dụ thiếu một trong các giả thiết cho thấy vì sao định lý cần giả thiết đó. Một chứng minh dài bắt đầu bằng kế hoạch của nó.
5. Chương trình. Mỗi chương có một chương trình nhỏ viết bằng ngôn ngữ Go, và các con số trong các ví dụ đến từ nó. Các chương trình nằm trong thư mục `examples/C17` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và Mathlib là thư viện của nó. Một khung có tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó, và bạn có thể bỏ qua khung này. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt với một bảng các ký hiệu.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, và nhiều bài lấy từ các bài báo. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một định lý mà cuốn sách đưa ra không kèm chứng minh có cụm từ “chỉ phát biểu” bên cạnh, cùng nguồn của nó. Ở chỗ đó văn bản nói rằng định lý không được chứng minh ở đây, và không định lý nào có chứng minh đầy đủ lại dựa vào nó. Khi văn bản nói rằng một câu hỏi còn mở, nó cho biết ngày của khẳng định đó. Với một tuyên bố trong một bản thảo, nó cũng làm như vậy và ghi ngày.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy tự tìm ý tưởng trong vài phút. Sau khi đọc xong, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Với mỗi định lý, hãy hỏi nó đúng trong không gian nào. Đó có thể là một không gian lồi địa phương, một không gian định chuẩn, một không gian Banach, một không gian phản xạ, một không gian Hilbert hay $\mathbb{R}^n$. Mọi không gian vectơ trong cuốn sách này đều là thực. Hãy tìm các từ “đóng”, “chính thường”, “đạt được” và “hữu hạn” trong các giả thiết và trong kết luận. Khi gặp một từ như vậy, hãy bỏ nó đi và tìm một ví dụ mà ở đó định lý không còn đúng.

Hãy tính toán trước khi đọc một định lý tổng quát. Các ví dụ sau trở lại trong nhiều chương.

- Hàm $f(x) = \sum n x_n^2$ trên $\ell^2$, với giá trị $+\infty$ ở nơi tổng phân kỳ. Nó lồi và nửa liên tục dưới, nhưng nó không hữu hạn khắp nơi, và nó không liên tục tại bất kỳ điểm nào mà nó hữu hạn.
- Nón các hàm không âm trong $L^2[0, 1]$. Nó đóng và không có điểm trong nào.
- Biến phân toàn phần $\sum \lvert u_{i+1} - u_i \rvert$ của một tín hiệu ngắn $u$. Các biến đối ngẫu của nó là các số nằm giữa $-1$ và $1$, mỗi bước nhảy một số.
- Phép quay mặt phẳng một góc $90°$. Nó đơn điệu, và nó không là gradient của hàm nào.
- Hàm $\lvert x_1 \rvert - \lvert x_2 \rvert$ trên mặt phẳng. Có nhiều hơn một định nghĩa tốt cho dưới vi phân của nó tại 0, và chúng cho các tập khác nhau.
- Các ma trận đối xứng cỡ $2 \times 2$ và $3 \times 3$ nửa xác định dương. Khe đối ngẫu của ví dụ ở trên đã xuất hiện với các ma trận cỡ $3 \times 3$.
- Nón mũ, tức bao đóng của tập các bộ $(x, y, z)$ với $y > 0$ và $y e^{x/y} \le z$. Với nó bạn viết được các bài toán có lôgarit.
- Bài toán quy hoạch tuyến tính ở đầu trang này. Chương 7 tìm nghiệm và các giá của nó, và Chương 12 đi theo một đường cong trơn xuyên qua phần trong của đa giác đến điểm $(3, 1)$.

Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong các ví dụ này. Hãy chạy chương trình của chương sau khi bạn đã làm một trường hợp nhỏ bằng tay.

## Ký hiệu

$X$, $Y$ và $Z$ là các không gian vectơ thực có một tôpô, và văn bản nói rõ thuộc loại nào. Trong các Chương 8 đến 12, các chữ $X$ và $Z$ cũng có thể là các ma trận đối xứng. $H$ là một không gian Hilbert thực. $X^*$ là không gian đối ngẫu của $X$, và $\langle x, y \rangle$ là giá trị của $y \in X^*$ tại $x$. Trên $\mathbb{R}^n$ và trên $H$, cùng cặp ngoặc này là tích trong. $\mathbb{S}^n$ là không gian các ma trận đối xứng cỡ $n \times n$, với $\langle X, S \rangle = \operatorname{tr}(XS)$. Ta viết $X \succeq 0$ nếu $X$ nửa xác định dương và $X \succ 0$ nếu nó xác định dương. $\mathbb{S}^n_+$ là nón các ma trận $X \succeq 0$, và $\mathbb{L}^{n+1}$ là nón Lorentz gồm các cặp $(x, t)$ với $\lVert x \rVert \le t$. $K^*$ là nón đối ngẫu của một nón $K$, như trong C4.

$\iota_C$ là hàm chỉ của một tập $C$. Nó bằng 0 trên $C$ và bằng $+\infty$ ở ngoài. $\sigma_C(y)$ là supremum của $\langle x, y \rangle$ với $x \in C$. $\Gamma_0(X)$ là tập các hàm lồi, chính thường và nửa liên tục dưới từ $X$ vào $\mathbb{R} \cup \{+\infty\}$. $f^*$ là hàm liên hợp của $f$ và $\partial f$ là dưới vi phân của nó.

Có bốn ký hiệu cần chú ý. Tập cực $C^\circ$ là tập các $y$ thỏa mãn $\langle x, y \rangle \le 1$ với mọi $x \in C$. N7 dùng điều kiện $\lvert \langle x, y \rangle \rvert \le 1$ ở chỗ đó, và hai định nghĩa trùng nhau khi $C = -C$. Chữ $A$ là một tập, một ánh xạ tuyến tính hay một toán tử đơn điệu. Các toán tử nằm ở Chương 5, và lần nào văn bản cũng nói $A$ là gì. Tham số của một hàm chắn là $\nu$, còn C4 viết nó là $\vartheta$. $L$ là một hằng số Lipschitz trong Phần I và II, còn trong Chương 7 và 12 nó là số bit của một bài toán quy hoạch tuyến tính.

## Bốn phần

Phần I, Chương 1 đến 4, là giải tích lồi trong không gian vô hạn chiều. Chương 1 tách các tập lồi và nghiên cứu các tập cực và các nón lùi xa. Nó chứng minh bổ đề Farkas cho ảnh của các nón, và các định lý Bishop-Phelps và Krein-Šmulian. Chương 2 nói về các hàm lồi và các hàm liên hợp của chúng. Chương 3 nói về các dưới vi phân, với nguyên lý Ekeland và định lý Brøndsted-Rockafellar. Chương 4 chứng minh định lý đối ngẫu Fenchel-Rockafellar và các dạng của nó với giả thiết yếu hơn.

Phần II, Chương 5 và 6, đi từ các hàm sang các toán tử, rồi bỏ giả thiết lồi. Chương 5 nghiên cứu các toán tử đơn điệu cực đại, các giải thức của chúng, và các phương pháp tách một bài toán thành hai bài toán dễ hơn. Chương 6 là giải tích biến phân: các nón pháp tuyến và các dưới gradient khi không có tính lồi, và tính chính quy mêtric.

Phần III, Chương 7 đến 10, nói về quy hoạch tuyến tính và quy hoạch nón. Chương 7 trình bày các tập đa diện, độ lớn của các số trong một bài toán quy hoạch tuyến tính, phương pháp ellipsoid và đường kính. Chương 8 cho thấy những bài toán nào viết được bằng một nón. Chương 9 chứng minh đối ngẫu nón và sửa các khe đối ngẫu bằng phép rút gọn mặt. Chương 10 nói về các đa thức hyperbolic. Định thức của một ma trận đối xứng là một đa thức như vậy, và nón của nó là nón các ma trận nửa xác định dương.

Phần IV, Chương 11 và 12, nói về các phương pháp điểm trong. Chương 11 xây dựng các hàm chắn tự tương hợp và các quy tắc tính của chúng. Nó chứng minh rằng mỗi tập lồi đóng có số chiều $n$ và không chứa đường thẳng nào đều có một hàm chắn với tham số không quá $n + 1$. Chương 12 đi theo đường trung tâm và chứng minh cột mốc.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng. Mục đầu tiên của một chương là một trường hợp nhỏ, và không mục nào khác dùng nó. Các lộ trình bỏ mục này ra, nhưng hãy đọc nó khi bạn đến một chương mới.

| Lộ trình | Các mục |
| --- | --- |
| Lộ trình ngắn nhất đến cột mốc | 11.2 đến 11.4 và 12.2 đến 12.4 |
| Cột mốc cùng các hàm chắn của các nón, và quy hoạch tuyến tính trong thời gian đa thức | 1.2 đến 1.5, 1.7, 2.2 đến 2.5, 3.2, 3.3, 4.2 đến 4.4, 7.2 đến 7.4, 8.2, 9.2, 11.2 đến 11.7 và 12.2 đến 12.7 |
| Đối ngẫu trong không gian Banach | 1.2 đến 1.5, 1.7, 2.2 đến 2.6, 2.8, 3.2, 3.3 và 4.2 đến 4.8 |
| Toán tử đơn điệu và các phương pháp tách | 1.2 đến 1.5, 2.2 đến 2.4, 2.6, 2.7, 3.2, 3.3, 4.2, 4.3 và 5.2 đến 5.9 |
| Dưới vi phân khi không có tính lồi | 1.2 đến 1.4, 2.2 đến 2.5, 3.2 đến 3.5 và 6.2 đến 6.8 |
| Hình học của quy hoạch tuyến tính | 7.2 đến 7.7 |
| Quy hoạch nón và phép rút gọn mặt | 1.2 đến 1.5, 1.7, 1.8, 2.2 đến 2.5, 3.2, 3.3, 4.2 đến 4.4, 8.2, 8.3, 8.5 đến 8.7, 9.2, 9.3 và 9.5 đến 9.7 |
| Đa thức hyperbolic | 1.2 đến 1.4, 2.2 đến 2.4, 3.2, 3.3, 4.2, 4.3, 8.2, 8.3, 8.5 và 10.2 đến 10.7 |
| Một khóa học một học kỳ | 1.2 đến 1.8, 2.2 đến 2.7, 3.2 đến 3.5, 4.2 đến 4.5, 5.2 đến 5.4, 5.7, 5.8, 8.2, 9.2, 9.3, 9.5, 9.6, 11.2 đến 11.4 và 12.2 đến 12.4 |

Lộ trình ngắn nhất đến cột mốc bắt đầu từ C4. Nó giả định rằng hàm chắn đã được cho sẵn. Lộ trình thứ hai còn xây dựng các hàm chắn cho các nón thường gặp và cho mỗi miền lồi không chứa đường thẳng nào.
