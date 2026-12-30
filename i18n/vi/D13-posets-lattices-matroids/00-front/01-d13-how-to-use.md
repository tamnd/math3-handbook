---
title: "Cách dùng cuốn sách này"
source: content/D13-posets-lattices-matroids/00-front/01-d13-how-to-use.md
source_hash: "5156e539"
translator: agent
reviewed_by: ""
---

Hãy vẽ bốn đường thẳng trong mặt phẳng. Chúng chia mặt phẳng thành các miền, và một số miền bị chặn. Có bao nhiêu miền, và bao nhiêu miền trong đó bị chặn?

Câu trả lời phụ thuộc vào cách các đường thẳng gặp nhau. Bảng dưới đây có năm cách vẽ bốn đường thẳng, và một dòng với ba đường thẳng. Trong cột cuối, $n$ là số đường thẳng, và $c$ là một tổng trên các điểm mà tại đó các đường thẳng cắt nhau. Mỗi điểm góp vào tổng này một lượng bằng số đường thẳng đi qua nó trừ đi 1.

| Các đường thẳng | Số miền | Số miền bị chặn | $t^2 - n t + c$ |
| --- | --- | --- | --- |
| 4 đường, không có hai đường nào song song và không có ba đường nào đồng quy | 11 | 3 | $t^2 - 4t + 6$ |
| 4 đường cùng đi qua một điểm | 8 | 0 | $t^2 - 4t + 3$ |
| 2 đường song song và 2 đường song song khác, tạo thành một lưới | 9 | 1 | $t^2 - 4t + 4$ |
| 3 đường cùng đi qua một điểm, và thêm một đường nữa | 10 | 2 | $t^2 - 4t + 5$ |
| 3 đường song song, và thêm một đường nữa | 8 | 0 | $t^2 - 4t + 3$ |
| 3 đường, không có hai đường nào song song và cả ba không cùng đi qua một điểm | 7 | 1 | $t^2 - 3t + 3$ |

Hãy thay $t = -1$ vào đa thức của một dòng. Bạn được số miền. Hãy thay $t = 1$, và bạn được số miền bị chặn. Đa thức chỉ biết đường thẳng nào đi qua điểm nào, và không biết các góc hay các khoảng cách. Dòng thứ hai và dòng thứ năm có hình khác nhau và cùng một đa thức, nên chúng có cùng các số đếm. Đây là một trường hợp của cột mốc của cuốn sách này, định lý mà Zaslavsky công bố năm 1975. Trong các số chiều cao hơn, các dấu xuất hiện, và Chương 13 chứng minh định lý cho các siêu phẳng trong không gian có số chiều bất kỳ.

Một ý tưởng chạy xuyên suốt cuốn sách. Một thứ tự bộ phận nhớ vật nào nằm dưới vật nào và quên mọi điều khác, và như vậy thường là đủ để đếm. Mặt phẳng, các đường thẳng và các giao điểm của chúng lập thành một thứ tự như thế, và hàm Möbius của nó cho đa thức trên. Chứng minh của cột mốc dùng các phần của các Chương 4, 6, 8, 9, 12 và 13. @fig:d13-chapter-graph cho thấy mười ba chương và cách chúng phụ thuộc vào nhau.

::: figure fig:d13-chapter-graph {fig=d13-front-chapter-graph width=0.95}
Mười ba chương của cuốn sách này, với tên ngắn. Các khung của cùng một phần có chung một màu, và khung viền dày đánh dấu Chương 13, chương có cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng một chương mà từ đó có một đường đi theo các mũi tên tới nó, và hình không vẽ mũi tên cho cách dùng như vậy. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Một tập sắp thứ tự là một tập với một thứ tự mà trong đó hai phần tử không nhất thiết so sánh được. Các ước của một số lập thành một tập sắp thứ tự, và các tập con của một tập, các công việc của một dự án và các phẳng (flat) của một tập vectơ cũng vậy. Một dàn là một tập sắp thứ tự trong đó hai phần tử bất kỳ có một cận trên nhỏ nhất và một cận dưới lớn nhất. Từ một tập vectơ, một matroid chỉ giữ lại thông tin về việc những tập con nào độc lập. Cũng ba khái niệm ấy mô tả các chu trình của một đồ thị, các không gian con của một không gian vectơ và các mặt của một sắp xếp siêu phẳng.

Cuốn sách bắt đầu với thứ tự và không gì khác. Một tập sắp thứ tự lớn phải chứa một xích dài hoặc một phản xích lớn, và các định lý Mirsky và Dilworth nói chính xác điều đó xảy ra thế nào. Sau đó đến các dàn và các hàm Möbius của chúng. Mỗi dàn phân phối hữu hạn đến từ một tập sắp thứ tự, và một hàm Möbius là một đặc trưng Euler. Tiếp theo là matroid, cùng với thuật toán tham lam, đa thức Tutte và các cách tô màu của đồ thị. Cuối cùng, cũng các công cụ ấy đếm các miền của một sắp xếp.

Khi học xong cuốn sách, bạn có thể:

- tính độ rộng của một tập sắp thứ tự kèm một chứng chỉ, và chứng minh các định lý Mirsky và Dilworth;
- đếm các mở rộng tuyến tính, và nói được giả thuyết 1/3-2/3 phát biểu điều gì và ở đây nó được chứng minh cho những tập sắp thứ tự nào;
- tìm số chiều của một tập sắp thứ tự nhỏ, và chặn số chiều theo độ rộng và theo số phần tử;
- nhận ra các dàn phân phối, dàn môđula (modular) và dàn nửa môđula (semimodular) từ một hình vẽ, và chứng minh các tiêu chuẩn dùng $N_5$ và $M_3$;
- viết một dàn phân phối hữu hạn dưới dạng một dàn các tập dưới;
- tính các hàm Möbius bằng các định lý Weisner và Crapo và bằng các nhát cắt ngang (crosscut);
- đọc một hàm Möbius như một đặc trưng Euler, và tính nó bằng cách đếm các xích giảm (falling chain);
- đi từ mỗi cách mô tả một matroid đến mỗi cách khác, và chứng minh rằng thuật toán tham lam đúng cho các matroid và chỉ cho các matroid;
- chuyển qua lại giữa các matroid đơn và các dàn hình học;
- tính các đối ngẫu và các minor, và quyết định xem một matroid nhỏ có đến từ các vectơ trên một trường cho trước hay không;
- tính một đa thức Tutte, và đọc từ nó số các cơ sở, các cách tô màu, các phép định hướng và các luồng;
- tính đa thức đặc trưng của một sắp xếp bằng cách đếm các điểm trên một trường hữu hạn;
- đếm các miền, các miền bị chặn và các mặt của một sắp xếp thực.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất hoặc năm thứ hai cao học đã học xong D2 Tổ hợp và D3 Lý thuyết đồ thị. Sinh viên tổ hợp, sinh viên đại số và sinh viên khoa học máy tính đều dùng được. Người lớn học ở nhà cũng dùng được sách, vì mỗi bài tập đều có lời giải. Hai cuốn sách sau bắt đầu từ cuốn này: D20 Mở rộng tuyến tính và số chiều của thứ tự và X11 Lý thuyết Hodge tổ hợp.

Bạn cần những phần sau của các cuốn sách trước.

- Từ D2: tập sắp thứ tự, xích, phản xích và tập sắp thứ tự phân bậc ở Mục 9.1, dàn và dàn phân hoạch ở Mục 9.2, và đại số liên thuộc ở Mục 9.3. Hàm Möbius và giá trị của nó cho các tập con của một tập nằm ở Mục 9.4. Các giá trị của nó cho các ước, các không gian con và các phân hoạch nằm ở Mục 9.5, và định lý của Philip Hall về các xích nằm ở Mục 9.6. Các không gian con của một không gian vectơ trên $\mathbb{F}_p$ được đếm ở Mục 4.4.
- Từ D3: đa thức sắc độ với phép xóa và phép co, và định lý Stanley về các phép định hướng không chu trình, ở Mục 5.6. Đồ thị hoàn hảo nằm ở Mục 5.7. Đồ thị phẳng đã vẽ và đối ngẫu của nó nằm ở Mục 12.1, và định lý Wagner nằm ở Mục 12.3.
- Từ D1: định lý Erdős-Szekeres ở Mục 4.5, các định lý Hall và Kőnig ở Mục 12.2 và 12.3, và các đường tăng ở Mục 12.4. Cây khung nằm ở Chương 11, với thuật toán Kruskal ở Mục 11.4 và công thức Cayley ở Mục 11.6.
- Từ A1: các trường khác với trường số thực ở Mục 4.7, số chiều ở Chương 5, định lý hạng và số khuyết ở Mục 6.3, và định thức ở Chương 7. Các Mục 4.4 và 4.6 và các Chương 8, 10, 12 và 13 của cuốn sách này cần chúng, còn Phần I thì không.

Bạn không cần tôpô, lý thuyết trường hay các đa diện lồi. Chương 7 có nhắc tới các nhóm đồng điều, và Mục 9.8 có nhắc tới một định lý dùng hình học đại số, nhưng không chứng minh nào cần chúng. Nếu một chứng minh dùng thêm một sự kiện từ một cuốn sách trước, văn bản nêu chỗ của nó. Hãy làm bài kiểm tra @sec:d13-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi với các số nhỏ, chẳng hạn các số từ 1 đến 10 hay bốn đường thẳng trong mặt phẳng. Bạn kiểm tra được các dữ kiện bằng tay hoặc bằng vài dòng chương trình. Chương giải thích câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Các mục. Một khái niệm tổng quát được gặp lần đầu trên một ví dụ mà bạn tính được bằng tay. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó trong bốn dòng.
4. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
5. Các chương trình. Chúng được viết bằng ngôn ngữ Go, trong thư mục `examples/D13` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số trong văn bản. Mỗi chương có một gói. Gói của Chương 1 tìm một phủ nhỏ nhất của một tập sắp thứ tự bằng các xích, cùng với một phản xích chứng minh rằng không có phủ nào nhỏ hơn.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có xích và phản xích, dàn, đại số liên thuộc với hàm Möbius, và matroid với đối ngẫu và minor. Vào tháng 12 năm 2026 chúng tôi không tìm thấy ở đó các định lý Dilworth và Mirsky, cũng không tìm thấy đa thức Tutte, matroid của một đồ thị hay các sắp xếp siêu phẳng. Vì vậy nhiều định lý của cuốn sách này vẫn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Từ 12 đến 18 bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) đánh dấu một bài toán dài hơn, đi từng bước tới một định lý nằm ngoài văn bản. Mỗi bài tập đều có lời giải.

## Ba loại phát biểu

Một vài định lý của môn học này cần các công cụ từ những lĩnh vực khác, và một số câu hỏi vẫn còn mở. Vì vậy cuốn sách xếp các phát biểu của nó thành ba loại.

- Phần lớn các định lý có chứng minh đầy đủ ở đây, hoặc trong một cuốn sách trước mà văn bản nêu tên.
- Một số định lý được phát biểu mà không chứng minh. Văn bản đánh dấu chúng bằng cụm từ “chỉ phát biểu”, nêu nguồn, và nói ngay tại chỗ đó rằng cuốn sách không chứng minh chúng. Không chứng minh nào của cuốn sách này dựa vào một định lý như vậy. Các ví dụ là định lý Greene-Kleitman ở Mục 1.8 và định lý về tính lõm lôgarit ở Mục 9.8.
- Một số câu hỏi còn mở. Từ “mở” luôn đi kèm một ngày tháng. Một kết quả mới chỉ có dưới dạng bản thảo được gọi là một tuyên bố. Văn bản cho ngày tháng của nó, và không chứng minh nào dùng nó. Một ví dụ là giả thuyết 1/3-2/3 ở Mục 2.8: vào tháng 12 năm 2026 có các bản thảo tuyên bố đã chứng minh được nó.

## Cách đọc

Mọi tập sắp thứ tự, dàn, matroid và sắp xếp của cuốn sách này đều hữu hạn, trừ khi một câu nói “hữu hạn địa phương” hoặc nêu một trường hợp khác. Mục đầu tiên của mỗi chương nhắc lại điều này.

Hãy thử mỗi định lý trên các trường hợp nhỏ. Một vài trường hợp trong số đó trở lại trong nhiều chương.

- Các số từ 1 đến 10, sắp thứ tự theo quan hệ chia hết.
- Các tập con của một tập có $n$ phần tử, sắp thứ tự theo quan hệ bao hàm.
- Tập sắp thứ tự $2 + 1$: một xích có hai phần tử, và thêm một phần tử không so sánh được với phần tử nào của xích đó.
- Ví dụ chuẩn $S_3$, với sáu phần tử $a_1, a_2, a_3, b_1, b_2, b_3$, trong đó $a_i < b_j$ đúng khi $i \neq j$.
- Ngũ giác $N_5$ và hình thoi $M_3$, hai dàn có năm phần tử mà không phân phối.
- Dàn $\Pi_4$ gồm 15 phân hoạch của một tập có 4 phần tử.
- Đồ thị đầy đủ $K_4$ và mặt phẳng Fano, với 7 điểm và 7 đường thẳng, mỗi đường thẳng có 3 điểm.
- Sắp xếp bện trong không gian ba chiều, gồm các mặt phẳng $x_i = x_j$, chia không gian thành 6 miền. Sắp xếp Shi (Shi arrangement) thêm các mặt phẳng $x_i - x_j = 1$ với $i < j$, và nó có 16 miền.

Ba thói quen sẽ có ích. Thứ nhất, hãy vẽ biểu đồ Hasse của một tập sắp thứ tự nhỏ trước khi đọc một định lý về các tập sắp thứ tự, rồi thử định lý trên đó. Thứ hai, hãy thử mỗi phát biểu trên các trường hợp biên: tập sắp thứ tự rỗng, một phần tử, một xích, một phản xích và một tập sắp thứ tự gồm hai phần rời nhau. Thứ ba, hãy đếm các phần tử của một xích. D2 đo một xích bằng số bước của nó, nên một xích có $k + 1$ phần tử có độ dài $k$. Chiều cao của một tập sắp thứ tự đếm các phần tử của một xích dài nhất. Văn bản luôn nói rõ “phần tử” hay “độ dài”, vì trong một phép đếm như vậy rất dễ sai lệch 1.

## Ký hiệu

$P$ và $Q$ là các tập sắp thứ tự, còn $n$ là số phần tử của một tập sắp thứ tự, hoặc số chiều của không gian chứa một sắp xếp. Mỗi chương nói rõ đó là số nào. Phần tử nhỏ nhất và phần tử lớn nhất là $\hat 0$ và $\hat 1$, như trong D2. Độ rộng $w(P)$ là số phần tử của một phản xích lớn nhất, và chiều cao $h(P)$ là số phần tử của một xích dài nhất. Số các mở rộng tuyến tính là $e(P)$. Đa thức thứ tự là $\Omega(P, m)$, và đa thức thứ tự ngặt là $\Omega^\circ(P, m)$. Dàn các tập dưới của $P$ là $J(P)$.

Một dàn là $L$, với hội $x \vee y$ và giao $x \wedge y$, như trong D2. Ta viết $x \lessdot y$ khi $y$ phủ $x$. Hàm hạng của một tập sắp thứ tự phân bậc là $\rho$, như trong D2. Hàm Möbius và hàm zeta là $\mu$ và $\zeta$, với một hoặc hai đối số: $\mu(x) = \mu(\hat 0, x)$. Một phức đơn hình là $\Delta$, và $\tilde\chi(\Delta)$ là đặc trưng Euler rút gọn của nó.

Một matroid là $M$, với tập nền $E$, các tập độc lập $\mathcal{I}$, các cơ sở $\mathcal{B}$ và các mạch $\mathcal{C}$. Hạng và bao đóng của nó là $r(A)$ và $\operatorname{cl}(A)$. Hạng của một phẳng $F$ trong dàn các phẳng là $\rho(F) = r(F)$. Đối ngẫu là $M^*$, phép xóa cho $M \setminus e$ và phép co cho $M / e$. Với đồ thị ta cũng viết $G \setminus e$, chỗ mà D3 viết $G - e$. Dàn các phẳng là $L(M)$. Các đa thức đặc trưng là $\chi(M, t)$ và $\chi(\mathcal{A}, t)$, đa thức Tutte là $T(M; x, y)$, và bất biến beta (beta invariant) là $\beta(M)$.

Một sắp xếp siêu phẳng là $\mathcal{A}$, và $L(\mathcal{A})$ là tập sắp thứ tự các giao của nó. $R(\mathcal{A})$ là số miền của nó, và $B(\mathcal{A})$ là số miền bị chặn của nó. Một trường là $\mathbb{K}$, và $\mathbb{F}_p$ là trường có $p$ phần tử, với $p$ là một số nguyên tố.

Có hai điều cần chú ý. Đa thức sắc độ của D3 là $P(G, t)$, với hai đối số, và văn bản không bao giờ viết $P(t)$, nên dùng chữ $P$ cho một tập sắp thứ tự thì không gây nhầm lẫn. Sắc số của một đồ thị $G$ luôn được viết bằng lời, “sắc số của $G$”, vì $\chi$ là một đa thức trong cuốn sách này. Một chỉ dẫn như “D2, Mục 9.4” trỏ tới một mục của D2.

## Bốn phần

Phần I, các Chương 1 đến 3, có các tập sắp thứ tự. Chương 1 chứng minh các định lý Mirsky và Dilworth về xích và phản xích, và tìm một phủ nhỏ nhất bằng xích nhờ một cặp ghép. Chương 2 đếm các cách xếp các phần tử của một tập sắp thứ tự thành một hàng, và chứng minh định lý Linial về việc sắp xếp. Chương 3 viết một tập sắp thứ tự thành giao của một vài thứ tự tuyến tính, và chứng minh cận Hiraguchi cho số chiều.

Phần II, các Chương 4 đến 7, có các dàn. Chương 4 phân loại các dàn thành dàn phân phối, dàn môđula và dàn nửa môđula, với $N_5$ và $M_3$ làm phép thử. Chương 5 chứng minh định lý Birkhoff: mỗi dàn phân phối hữu hạn là dàn các tập dưới của một tập sắp thứ tự. Chương 6 tính các hàm Möbius bằng các định lý Weisner và Crapo. Chương 7 đọc một hàm Möbius như đặc trưng Euler của một phức, và tính nó bằng các cách gán nhãn cho các xích.

Phần III, các Chương 8 đến 11, có các matroid. Chương 8 đưa ra các cách mô tả bằng tập độc lập, cơ sở, mạch, hạng và bao đóng, và chứng minh rằng thuật toán tham lam đúng cho các matroid và chỉ cho các matroid. Chương 9 chỉ ra rằng các matroid đơn và các dàn hình học là cùng một thứ. Chương 10 có đối ngẫu và minor, các matroid trên một trường, và định lý Whitney về đồ thị phẳng. Chương 11 xây dựng đa thức Tutte, bất biến phổ dụng của phép xóa và phép co.

Phần IV, các Chương 12 và 13, có các sắp xếp siêu phẳng. Chương 12 định nghĩa đa thức đặc trưng và tính nó bằng cách đếm các điểm trên một trường hữu hạn. Chương 13 chứng minh định lý Zaslavsky, định lý đếm các miền và các miền bị chặn, như trong bảng ở phần mở đầu.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các chứng minh trong các mục của nó dùng đến, và chương trình của @fig:d13-chapter-graph kiểm tra điều này theo từng mục. Các lộ trình bỏ qua mục đầu tiên của mỗi chương, mục có câu hỏi mở đầu. Bạn cũng nên đọc mục đó: nó không cần gì trước, và nó nói vì sao có chương ấy.

- Lộ trình ngắn nhất tới cột mốc: Mục 4.2 đến 4.7, 6.2 và 6.5. Tiếp theo là Mục 8.2 đến 8.5, 8.8, 9.2, 9.3, 12.2 đến 12.4, 13.2 và 13.3.
- Tập sắp thứ tự: các Chương 1 đến 3, rồi Mục 4.2, 4.4 đến 4.7 và 5.2 đến 5.6.
- Dàn và hàm Möbius: Mục 2.2, 2.3, 2.5, 4.2 đến 4.7, 5.2, 5.3, 5.6 và 6.2 đến 6.8, rồi Chương 7.
- Matroid: Mục 4.2 đến 4.7 và 6.2 đến 6.5, rồi các Chương 8 đến 10.
- Đa thức Tutte: Mục 4.2 đến 4.7, 6.2 đến 6.5, 8.2 đến 8.5 và 8.8. Tiếp theo là Mục 9.2 đến 9.4, 10.2, 10.3, 10.5, 10.6, 10.8 và 11.2 đến 11.8.
- Sắp xếp siêu phẳng: lộ trình ngắn nhất tới cột mốc, cùng với Mục 6.3, 6.4, 9.4 đến 9.6, 12.5 đến 12.8, 13.4 đến 13.6 và 13.8.
- Một khóa học một học kỳ: Mục 1.2 đến 1.4, 1.6, 2.2, 2.3, 4.2 đến 4.7, 5.2, 5.3 và 6.2 đến 6.5. Tiếp theo là Mục 8.2 đến 8.6, 8.8, 9.2 đến 9.5, 10.2, 10.3 và 10.8. Cuối cùng là Mục 11.2 đến 11.4, 12.2 đến 12.7 và 13.2 đến 13.5.
