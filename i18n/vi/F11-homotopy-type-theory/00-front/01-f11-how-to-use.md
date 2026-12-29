---
title: "Cách dùng cuốn sách này"
source: content/F11-homotopy-type-theory/00-front/01-f11-how-to-use.md
source_hash: "cf56bc04"
translator: agent
reviewed_by: ""
---

Hai vật có thể bằng nhau theo nhiều cách. Hãy lấy kiểu $\mathbf{2}$ với hai phần tử $0_{\mathbf{2}}$ và $1_{\mathbf{2}}$. Nó bằng chính nó nhờ ánh xạ đồng nhất, và cũng nhờ ánh xạ đổi chỗ hai phần tử. Trong cuốn sách này, cả hai ánh xạ đều cho đẳng thức giữa $\mathbf{2}$ và chính nó, và hai đẳng thức này khác nhau. Bảng dưới đây đếm các đẳng thức trong năm trường hợp.

| Cái gì bằng cái gì | Số đẳng thức | Chương |
| --- | --- | --- |
| Kiểu $\mathbf{2}$ và chính nó | 2 | 4 |
| Kiểu $\mathrm{Fin}(3)$ và chính nó | 6 | 4 |
| Điểm $\mathrm{base}$ của đường tròn $S^1$ và chính nó | mỗi số nguyên một đẳng thức | 8 |
| Vòng hằng tại một điểm của mặt cầu $S^2$ và chính nó, sai khác một đường | mỗi số nguyên một đẳng thức | 9 |
| Vòng hằng bậc $(n-1)$ tại một điểm của $S^n$ và chính nó, với $n \ge 1$, sai khác một đường (với $n = 1$, vòng này là chính điểm ấy) | mỗi số nguyên một đẳng thức | 10 |

Hai dòng đầu đến từ tiên đề đơn trị của Chương 4: một đẳng thức giữa hai kiểu là một tương đương giữa chúng. Kiểu $\mathrm{Fin}(3)$ có ba phần tử, và nó có $3 \cdot 2 \cdot 1 = 6$ tương đương với chính nó. Các dòng khác là những định lý về các kiểu có tính chất như những không gian. Ở dòng thứ ba, ta đếm số lần quấn của một vòng quanh đường tròn, và số đếm này có thể là số nguyên bất kỳ.

Dòng cuối là cột mốc của cuốn sách này. Nó suy ra từ định lý treo Freudenthal. Hatcher chứng minh định lý này cho các không gian tôpô [@hatcher2002, Section 4.2]. Theo các ghi chú của cuốn sách năm 2013, Lumsdaine đã đưa ra chứng minh của nó trong lý thuyết kiểu [@hottbook2013, Section 8.6], và Chương 10 đi theo chứng minh này. Chương đó dùng các phần của cả chín chương đứng trước nó. @fig:f11-chapter-graph cho thấy mười hai chương và cách chúng phụ thuộc vào nhau.

::: figure fig:f11-chapter-graph {fig=f11-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn. Các khung của cùng một phần có chung một màu, và khung viền dày đánh dấu Chương 10, chương có cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng một chương mà từ đó có một dãy mũi tên nối tiếp nhau tới nó, và hình không vẽ mũi tên cho cách dùng như vậy. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Trong lý thuyết kiểu của F7, một đẳng thức $x = y$ là một kiểu, và các phần tử của nó là các chứng minh của đẳng thức. F7 đã chỉ ra rằng hai chứng minh của cùng một đẳng thức không nhất thiết bằng nhau: các quy tắc không khẳng định rằng chúng bằng nhau. Lý thuyết kiểu đồng luân đọc kiểu $x = y$ như kiểu của các đường từ điểm $x$ tới điểm $y$ trong một không gian. Một đường giữa hai đường là một đồng luân, và cứ thế ở mỗi bậc. Với cách đọc này, các định lý về không gian trở thành các định lý về kiểu, và các quy tắc của lý thuyết kiểu chứng minh được chúng.

Hai điều bổ sung làm cho cách đọc này có sức mạnh. Tiên đề đơn trị nói rằng các kiểu tương đương thì bằng nhau. Vì vậy mỗi phát biểu về một kiểu cũng đúng cho mỗi kiểu tương đương với nó, và một nhóm đẳng cấu với một nhóm khác thì có cùng các tính chất. Các kiểu quy nạp bậc cao dựng những không gian như đường tròn và các mặt cầu từ các điểm và các đường. Khi đó một chứng minh bằng quy nạp trên đường tròn tính ra nhóm cơ bản của nó. Trong chứng minh không có số thực nào và không có ánh xạ liên tục nào. Mỗi chứng minh trong cuốn sách này là một hạng thức của lý thuyết kiểu, và một máy tính có thể kiểm tra nó.

Khi học xong cuốn sách, bạn có thể:

- nói mỗi quy tắc của lý thuyết kiểu Martin-Löf cho điều gì, và những đẳng thức nào đúng theo phán đoán;
- tính với các đường, phép vận chuyển và các đường nằm trên một đường, và chứng minh rằng không gian vòng bậc hai có tính giao hoán;
- chứng minh rằng một ánh xạ là một tương đương nhờ các thớ của nó, nhờ một nghịch đảo, hoặc trên các không gian toàn phần;
- dùng tiên đề đơn trị, và chứng minh tính ngoại diên của hàm từ tiên đề đó;
- tìm bậc chặt cụt của một kiểu, và nhờ đó chứng minh rằng một kiểu là một tập hợp;
- định nghĩa một không gian bằng một kiểu quy nạp bậc cao, và tìm không gian toàn phần của một họ trên một đối tích thớ đồng luân;
- dùng các phép chặt cụt và các ánh xạ liên thông, và phân tích một ánh xạ qua ảnh của nó;
- chứng minh rằng không gian vòng của đường tròn tương đương với $\mathbb{Z}$ bằng phép mã hóa và giải mã, và tìm không gian vòng của một bó đường tròn;
- dựng phân thớ Hopf, và dùng một dãy khớp dài các nhóm đồng luân;
- theo dõi được chứng minh của định lý treo Freudenthal và tính $\pi_n(S^n)$;
- phát biểu và chứng minh nguyên lý đồng nhất cấu trúc, và nói khi nào một phạm trù là đơn trị;
- nói những phần nào của cuốn sách là định lý của Lean, những phần nào không phải, và vì sao.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên cao học đã học xong F7 Lý thuyết kiểu và G5 Tôpô đại số. Sinh viên lôgic và sinh viên khoa học máy tính có thể đọc sách mà không cần G5, nếu họ bỏ qua các chỗ so sánh với không gian. Người lớn học ở nhà cũng dùng được sách, vì mỗi bài tập đều có lời giải. F23 Nền tảng đơn trị, một cuốn sách đang được dự kiến, bắt đầu từ cuốn sách này.

Bạn cần những phần sau của các cuốn sách trước.

- Từ F7: hàm phụ thuộc và cặp phụ thuộc ở Chương 7, các kiểu quy nạp và hàm đệ quy nguyên thủy của chúng ở Chương 8, các vũ trụ tích lũy và nghịch lý Girard ở Chương 10, và toàn bộ Chương 11 về các kiểu đồng nhất. Chương 1 của cuốn sách này nhắc lại các quy tắc, và các chương sau dùng chúng từ Chương 2 trở đi.
- Từ G5: đồng luân và nhóm cơ bản ở các Chương 1 và 2, phủ ở Chương 4, phức tế bào ở Chương 5, và đồng điều đơn hình ở Mục 6.3. Các Phần IV và V của cuốn sách này so sánh các định lý của chúng với G5, và các Chương 8 đến 10 dùng các hình vẽ của G5. Không chứng minh nào của cuốn sách này dùng một định lý về không gian tôpô.
- Từ F4: các hạng thức, vũ trụ và kiểu quy nạp của Lean ở Chương 2, đẳng thức và phép viết lại ở Mục 3.5, và kiểu thương ở Mục 8.6. Mỗi chương có một bài tập bằng Lean, và Chương 12 dùng Lean từ đầu đến cuối.
- Từ A3: nhóm, đồng cấu, tác động nhóm cùng quỹ đạo và nhóm con ổn định, và nhóm tự do. Các Chương 2, 4, 8, 9 và 11 dùng chúng. Từ A2: dãy khớp, cho Chương 9.

Hãy làm bài kiểm tra @sec:f11-are-you-ready trước. Bài này mất khoảng 75 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi với các số nhỏ, chẳng hạn các cách ghép cặp một tập hợp ba điểm với chính nó, hay số lần một sợi dây quấn quanh một chiếc cột. Bạn kiểm tra được các dữ kiện bằng tay hoặc bằng vài dòng chương trình. Chương giải thích câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Các mục. Một khái niệm tổng quát được gặp lần đầu trên một kiểu mà bạn đã biết. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó trong bốn dòng.
4. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
5. Các chương trình. Chúng được viết bằng ngôn ngữ Go, trong thư mục `examples/F11` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số trong văn bản. Chúng tính với các tập hữu hạn, các grupoit hữu hạn và các phức hữu hạn. Một mô hình như vậy cho thấy một ví dụ, và nó không chứng minh một định lý của lý thuyết kiểu. Lần nào văn bản cũng nói rõ điều này.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Đẳng thức của Lean chỉ có một chứng minh cho mỗi đẳng thức, nên tính đơn trị mâu thuẫn với Lean, như F7, Mục 11.7 chứng minh. Vì vậy các bài tập bằng Lean dùng những phần của cuốn sách này cũng đúng trong Lean: các kiểu hữu hạn, đệ quy, quy nạp đường và số học. Chương 12 nói những định lý nào của cuốn sách là định lý của Lean, và những định lý nào không phải.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt, có bảng các ký hiệu mới.
9. Từ 15 đến 18 bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) đánh dấu một bài toán dài hơn, đi từng bước tới một định lý nằm ngoài văn bản. Mỗi bài tập đều có lời giải.

## Ba loại phát biểu

Cuốn sách xếp các phát biểu của nó thành ba loại.

- Phần lớn các định lý có chứng minh đầy đủ ở đây, hoặc trong một cuốn sách trước mà văn bản nêu tên. Mỗi chứng minh nói nó dùng những tiên đề nào. Cho đến hết Chương 3, không chứng minh nào dùng tiên đề. Nếu một phát biểu của các Chương 1 đến 3 cần tính ngoại diên của hàm, thì tính chất này là một giả thiết được nêu tên trong phát biểu đó.
- Một số định lý được phát biểu mà không chứng minh. Văn bản đánh dấu chúng bằng cụm từ “chỉ được phát biểu” và nêu nguồn. Không chứng minh nào của cuốn sách này dựa vào một định lý như vậy. Phần lớn chúng nói về các mô hình của lý thuyết kiểu, hoặc về các không gian.
- Một số câu hỏi còn mở. Từ “mở” luôn đi kèm một ngày tháng, vì lĩnh vực này tiến nhanh. Một kết quả mới chỉ có dưới dạng bản thảo được gọi là một tuyên bố. Văn bản cho ngày tháng của nó, và không chứng minh nào dùng nó.

Mục 1.7 phát biểu lý thuyết kiểu của cuốn sách một lần cho tất cả: các quy tắc của nó, tiên đề duy nhất của nó và các lược đồ quy tắc tạo ra các kiểu mới. Mọi chương sau đều dẫn về mục đó.

## Cách đọc

Hãy thử mỗi định lý trên các kiểu nhỏ. Một vài kiểu trong số đó xuất hiện lại trong nhiều chương.

- Các kiểu $\mathbf{2}$, $\mathrm{Fin}(3)$ và $\mathbb{N}$.
- Nhóm $S_3$ các hoán vị của ba điểm, và tác động của nó lên ba điểm.
- Đường tròn $S^1$, hình số tám, và mặt xuyến $S^1 \times S^1$.
- Các mặt cầu $S^2$ và $S^3$, và phép nối của hai tập hữu hạn.
- Các magma và các nhóm có nhiều nhất bốn phần tử.

Ba thói quen sẽ có ích. Thứ nhất, hãy tách bạch hai loại đẳng thức. Một đẳng thức phán đoán $a \equiv b$ là một sự kiện của phép tính, còn một đường $p : a = b$ là một phần tử của một kiểu. Mỗi lần văn bản nói rằng hai vật bằng nhau, nó nói rõ đó là loại nào. Thứ hai, hãy vẽ các đường. Một đường là một mũi tên từ một điểm tới một điểm khác, và một đồng luân là một mặt nằm giữa hai mũi tên. Thứ ba, hãy xem các kiểu sai khác một tương đương. Khi văn bản nói “kiểu này là”, nó cho kèm tương đương đó.

## Ký hiệu

Các vũ trụ là $\mathcal{U}_0$, $\mathcal{U}_1$ và cứ thế tiếp tục, và $\mathcal{U}$ là một vũ trụ bất kỳ trong số đó. F7 viết $\mathrm{Type}$ cho một vũ trụ, với cùng ý nghĩa. Một định nghĩa được viết là $a := b$, một đẳng thức phán đoán là $a \equiv b$, và một kiểu các đường là $x =_A y$, hoặc $x = y$ nếu kiểu $A$ đã rõ. F7 viết $\mathrm{Id}_A(x, y)$ cho cùng kiểu đó. Đường hằng từ $a$ tới chính nó là $\mathrm{refl}_a$.

Kiểu của các hàm phụ thuộc là $\prod_{x : A} B(x)$, và kiểu của các cặp phụ thuộc là $\sum_{x : A} B(x)$. Trong dòng văn bản, chúng là $\Pi(x : A)\, B(x)$ và $\Sigma(x : A)\, B(x)$. Các phép chiếu của một cặp là $\mathrm{pr}_1$ và $\mathrm{pr}_2$. Kiểu rỗng là $\mathbf{0}$, kiểu đơn vị $\mathbf{1}$ có phần tử $\star$, và $\mathbf{2}$ có các phần tử $0_{\mathbf{2}}$ và $1_{\mathbf{2}}$. Văn bản viết $0$ và $1$ cho chúng khi điều này không gây nhầm lẫn. Kiểu $\mathrm{Fin}(n)$ có $n$ phần tử, với các tên từ $0$ đến $n - 1$.

Với các đường, $p \bullet q$ là hợp thành của $p$ và $q$, và $p^{-1}$ là nghịch đảo của $p$. Một ánh xạ $f$ đưa một đường $p$ tới $\mathrm{ap}_f(p)$, và $\mathrm{transport}^P(p, -)$ chuyển một phần tử của $P(x)$ dọc theo $p$ tới $P(y)$. Một đồng luân giữa hai ánh xạ là $f \sim g$, và một tương đương giữa hai kiểu là $A \simeq B$. Tiên đề đơn trị có ánh xạ $\mathrm{ua}$ từ các tương đương tới các đường. Không gian vòng của một kiểu có điểm gốc là $\Omega A$.

Đường tròn $S^1$ có điểm $\mathrm{base}$ và đường $\mathrm{loop}$. Phép treo $\Sigma A$ có các điểm $\mathrm{N}$ và $\mathrm{S}$ và các đường $\mathrm{merid}(a)$. Đối tích thớ đồng luân của một span là $B \sqcup^A C$. Phép nối là $A * B$, và tổng nêm là $A \vee B$. Các mặt cầu là $S^n$, với $S^0 := \mathbf{2}$. Các phép chặt cụt là $\|A\|$ và $\|A\|_n$, với các phần tử $|a|_n$, và $\pi_n(A)$ là nhóm đồng luân thứ $n$.

Bậc của các kiểu bắt đầu từ $-2$: một kiểu co rút được có bậc $-2$, một mệnh đề có bậc $-1$ và một tập hợp có bậc $0$. F7, Mục 11.6 đếm từ $0$, và Mục 5.5 nêu cách chuyển đổi. Một chỉ dẫn như “F7, Mục 11.2” trỏ tới một mục của F7.

## Năm phần

Phần I, các Chương 1 đến 3, trình bày lý thuyết kiểu và các đường của nó. Chương 1 nhắc lại lý thuyết kiểu Martin-Löf, và phát biểu các quy tắc cùng tiên đề của toàn bộ cuốn sách. Chương 2 hợp thành các đường và chuyển các phần tử dọc theo chúng, và tìm ra các luật grupoit. Chương 3 định nghĩa các tương đương, và chứng minh rằng chúng là các ánh xạ có các thớ co rút được.

Phần II, các Chương 4 và 5, thêm tính đơn trị. Chương 4 phát biểu tiên đề, và chứng minh tính ngoại diên của hàm từ tiên đề đó. Chương 5 xếp các kiểu theo bậc: các kiểu co rút được, mệnh đề, tập hợp, grupoit và cứ thế tiếp tục. Nó chứng minh định lý Hedberg: một kiểu có đẳng thức quyết định được là một tập hợp.

Phần III, các Chương 6 và 7, dựng các không gian từ các kiểu. Chương 6 định nghĩa đường tròn, các phép treo và các đối tích thớ đồng luân như các kiểu quy nạp bậc cao, và tìm các họ trên chúng. Chương 7 biến một kiểu thành một mệnh đề, một tập hợp hay một $n$-kiểu, và phân tích mỗi ánh xạ qua ảnh của nó.

Phần IV, các Chương 8 đến 10, tính các nhóm đồng luân. Chương 8 chứng minh rằng các vòng của đường tròn là các số nguyên. Chương 9 phân loại các phủ, và dựng phân thớ Hopf với $\pi_3(S^2) \cong \pi_3(S^3)$. Chương 10 chứng minh định lý treo Freudenthal và $\pi_n(S^n) \cong \mathbb{Z}$ với mọi $n \ge 1$.

Phần V, các Chương 11 và 12, dùng tính đơn trị cho toán học và cho Lean. Chương 11 chứng minh rằng các cấu trúc đẳng cấu thì bằng nhau, và nghiên cứu các phạm trù đơn trị. Chương 12 so sánh cuốn sách với Lean và thư viện Mathlib của nó.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các chứng minh trong các mục của nó dùng đến, và chương trình của @fig:f11-chapter-graph kiểm tra điều này theo từng mục. Các lộ trình bỏ qua mục đầu tiên của mỗi chương, mục có câu hỏi mở đầu. Bạn cũng nên đọc mục đó: nó không cần gì trước, và nó nói vì sao có chương ấy.

- Lộ trình ngắn nhất tới cột mốc: Mục 1.2 đến 1.6, 1.8, 2.2 đến 2.7, 3.2 đến 3.8 và 4.2 đến 4.6. Tiếp theo là Mục 5.2 đến 5.7, 6.2 đến 6.8, 7.2 đến 7.5, 7.8 và 8.2 đến 8.4. Cuối cùng là Mục 9.4 đến 9.8 và 10.2 đến 10.7.
- Đường tròn: Mục 1.2 đến 1.6, 1.8, 2.2 đến 2.7, 3.2 đến 3.8 và 4.2 đến 4.6. Tiếp theo là Mục 5.2 đến 5.7, 6.2, 6.3, 6.6, 6.7, 7.2 đến 7.4 và 8.2 đến 8.5.
- Lôgic và tập hợp: Chương 1 đến 5, Mục 6.2, 6.3 và 6.6, và Mục 7.2 đến 7.7.
- Phạm trù và cấu trúc: Chương 1 đến 5, Mục 6.2, 6.3, 7.2 và 7.3, và Chương 11.
- Một khóa học một học kỳ: Mục 1.2 đến 1.8, 2.2 đến 2.7, 3.2 đến 3.8 và 4.2 đến 4.6. Tiếp theo là Mục 5.2 đến 5.7, 6.2 đến 6.7, 7.2 đến 7.5, 8.2 đến 8.5, 9.4 và 9.5. Chương 12 có thể để đọc ở nhà.
