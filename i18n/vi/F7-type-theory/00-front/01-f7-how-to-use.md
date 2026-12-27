---
title: Cách dùng cuốn sách này
source: content/F7-type-theory/00-front/01-f7-how-to-use.md
source_hash: "899eb41d"
translator: agent
reviewed_by: ""
---

Khi Lean chấp nhận một chứng minh, nó đã kiểm tra điều gì, và vì sao ta nên tin câu trả lời đó? F4 Toán học hình thức đã dạy bạn viết những chứng minh mà Lean chấp nhận. Cuốn sách đó dùng các quy tắc của Lean theo cách một người dùng gặp chúng: các hạng thức có kiểu, một mệnh đề là một kiểu mà các hạng thức của nó là các chứng minh của nó, và một chương trình nhỏ, nhân kiểm tra, kiểm tra mọi hạng thức chứng minh. Cuốn sách này phát biểu các quy tắc đó thành các hệ hình thức và chứng minh các định lý về chúng. Nó bắt đầu từ phép tính λ, một phép tính về các hàm không có kiểu nào cả. Nó thêm kiểu từng bước cho tới khi đạt tới lý thuyết kiểu của Lean, và trên đường đi nó chứng minh rằng các hệ đó là phi mâu thuẫn. @fig:f7-chapter-graph cho thấy bốn phần của cuốn sách, các chương trong mỗi phần, và cách các phần phụ thuộc vào nhau.

::: figure fig:f7-chapter-graph {fig=f7-front-chapter-graph width=0.95}
Bốn phần của cuốn sách này và các chương trong mỗi phần. Một mũi tên từ một phần tới một phần khác nói rằng phần thứ hai dùng phần thứ nhất. Một mũi tên suy ra được từ một chuỗi các mũi tên khác thì không được vẽ, nên các phần tạo thành một chuỗi. Phần I, được tô bóng, chứa phép tính λ và các kiểu đơn giản mà mọi phần sau đều dùng. Phần cốt lõi của cuốn sách là các Chương 1, 2, 3, 5, 7 và 8.
:::

## Vì sao nên đọc

Một chứng minh trong Lean là một hạng thức, và kiểm tra chứng minh nghĩa là kiểm tra kiểu của hạng thức đó. Ý tưởng này, rằng chứng minh là chương trình và mệnh đề là kiểu, là tương ứng Curry-Howard. Nó nối hai lĩnh vực đã tách xa nhau: logic của F2, với các phép suy dẫn và các quy tắc của nó, và lý thuyết chương trình, với các hàm và việc tính giá trị của chúng. Mỗi bên giải thích bên kia. Một bước tính giá trị loại bỏ một đường vòng khỏi một chứng minh, nên một chứng minh không thể rút gọn thêm là một chương trình đã làm xong việc của nó. Một logic là phi mâu thuẫn khi các chương trình của nó luôn dừng, vì một chứng minh đóng của một phát biểu sai sẽ phải dừng ở một giá trị của kiểu rỗng, và kiểu rỗng không có giá trị nào.

Cột mốc của cuốn sách là một định lý thuộc loại này. Định lý chuẩn hóa của Girard nói rằng mọi hạng thức của Hệ F, phép tính λ với các kiểu lượng hóa trên mọi kiểu, không có phép rút gọn vô hạn nào. Vì vậy logic mệnh đề trực giác bậc hai, logic của Hệ F, là phi mâu thuẫn. Chứng minh cần một ý tưởng mới, các ứng viên khả quy, vì phương pháp dùng được cho các kiểu đơn giản sẽ đi vòng tròn khi một kiểu có thể lượng hóa trên chính nó. Cùng vòng tròn đó trở lại trong vũ trụ `Prop` của Lean, vũ trụ cũng lượng hóa trên chính nó.

Nửa sau của cuốn sách dựng lý thuyết kiểu của Lean: các kiểu phụ thuộc, các kiểu quy nạp với các hàm đệ quy nguyên thủy của chúng, phép tính các cấu trúc quy nạp, và một thứ bậc các vũ trụ. Nó chỉ ra vì sao một kiểu của mọi kiểu dẫn tới mâu thuẫn, kiểu đồng nhất là gì và tiên đề đơn trị đọc nó thế nào, và nhân kiểm tra của Lean kiểm tra gì và tin vào gì. Nó kết thúc với sức mạnh của cả hệ thống: Lean chứng minh rằng ZFC là phi mâu thuẫn, và ZFC cùng vô hạn bản số không đạt tới được chứng minh rằng Lean là phi mâu thuẫn.

Khi đọc xong cuốn sách, bạn có thể:

- viết các λ-hạng thức với tên và với chỉ số de Bruijn, thế mà không bắt biến, và chứng minh định lý Church-Rosser;
- gán kiểu cho một hạng thức của phép tính λ có kiểu đơn giản, tìm kiểu chính của nó, và chứng minh tính chuẩn hóa mạnh bằng phương pháp của Tait;
- biến một chứng minh trong suy diễn tự nhiên thành một λ-hạng thức và ngược lại, và đọc một bước rút gọn như việc loại bỏ một đường vòng khỏi một chứng minh;
- chứng minh định lý khử phép cắt cho một phép tính dãy của logic mệnh đề trực giác, và dùng nó để chứng minh tính chất công thức con và tính quyết định được của logic đó;
- lập trình với các kiểu đa hình trong Hệ F, và đọc ra một định lý tự do từ một kiểu;
- chứng minh định lý chuẩn hóa của Girard bằng các ứng viên khả quy, và nói vì sao chứng minh đó không thể làm trong số học bậc hai;
- kiểm tra kiểu các hạng thức với kiểu Π và kiểu Σ, và quyết định đẳng thức định nghĩa bằng chuẩn hóa;
- viết hàm đệ quy nguyên thủy của một kiểu quy nạp từ các hàm tạo của nó, và nói vì sao một hàm tạo không được nhận một đối số có kiểu âm;
- phát biểu các quy tắc của phép tính các cấu trúc quy nạp và khớp chúng với các khai báo của Lean;
- giải thích các vũ trụ của Lean, tính phi vị từ của `Prop` và tính không phân biệt chứng minh, và theo dõi nghịch lý Girard trong dạng ngắn của Hurkens;
- chứng minh các luật grupoit của kiểu đồng nhất bằng quy nạp đường, phát biểu tiên đề đơn trị, và nói vì sao nó mâu thuẫn với `Prop` của Lean;
- nêu tên những gì nhân kiểm tra của Lean kiểm tra và những gì nó tin vào, chứng minh định lý Diaconescu, và liệt kê các tiên đề mà một định lý dùng;
- giải thích vì sao một lý thuyết kiểu chuẩn hóa được là phi mâu thuẫn, và so sánh sức mạnh của Lean với sức mạnh của ZFC.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong F2 Logic và F4 Toán học hình thức. Nó cũng dành cho những người lớn tự học muốn biết vì sao có thể tin một trợ lý chứng minh, với các chứng minh đầy đủ, nhiều hình vẽ và các chương trình để chạy. Những lập trình viên muốn biết lý thuyết đằng sau các ngôn ngữ hàm có kiểu có thể đọc một lộ trình ngắn hơn qua cuốn sách (xem “Các lộ trình đọc” bên dưới). F11 Lý thuyết kiểu đồng luân, F13 Lý thuyết chứng minh và F24 Hình thức hóa quy mô lớn bắt đầu từ cuốn sách này.

Bạn cần suy diễn tự nhiên của F2 cho logic mệnh đề và logic bậc nhất, với các giả thiết mở và các giả thiết đã rút bỏ, sự khác nhau giữa logic trực giác và logic cổ điển, điều kiện biến riêng, và các phát biểu của các định lý bất toàn. Từ F4 bạn cần đọc và viết được các hạng thức và chứng minh ngắn trong Lean 4. Bạn cũng cần biết các kiểu hàm, các kiểu hàm phụ thuộc, các vũ trụ `Prop` và `Type`, các kiểu quy nạp và các hàm đệ quy nguyên thủy của chúng, đẳng thức định nghĩa, và ba tiên đề của Lean. Hãy làm bài kiểm tra @sec:f7-are-you-ready trước. Nó mất khoảng 45 phút. Mỗi đáp án nêu tên mục của F2 hoặc F4 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và ví dụ. Một định lý mà cuốn sách phát biểu không chứng minh thì nói rõ điều đó, và nêu tên một nguồn. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc. Một chứng minh dài, như một chứng minh chuẩn hóa, bắt đầu bằng kế hoạch của nó theo các bước đánh số và một bảng các vị từ mà nó định nghĩa.
5. Thuật toán. Mỗi chương đưa ra một bộ kiểm tra kiểu hoặc một bộ chuẩn hóa nhỏ bằng ngôn ngữ Go cho phép tính của chương. Mỗi chương trình in ra công việc của nó từng bước: một phép rút gọn dưới dạng một danh sách các hạng thức, một phép gán kiểu dưới dạng một cây suy dẫn, một lần kiểm tra đẳng thức định nghĩa dưới dạng các bước chuẩn hóa ở cả hai vế. Các vết chạy có cùng dạng với các phép suy dẫn và các bảng trong văn bản. Các chương trình nằm trong thư mục `examples/F7` của mã nguồn cuốn sách, cùng các phép thử kiểm tra mỗi vết chạy mà văn bản in ra. Nhiều hình của cuốn sách được vẽ từ đầu ra của một chương trình như vậy.
6. Lean. Mỗi chương gặp lại phép tính của nó trong Lean 4, hệ thống mà bạn đã dùng trong F4. Một số Church là một hạng thức Lean, một kiểu Π là một `∀` của Lean, một hàm đệ quy nguyên thủy là `Nat.rec`, và các tiên đề của một định lý là đầu ra của `#print axioms`. Mỗi khối Lean của văn bản đã được Lean kiểm tra, và bạn có thể gõ nó vào và thấy cùng phán đoán. Các khung có tên “Trong Lean” cho biết tên của một định lý trong Lean hoặc trong thư viện Mathlib, và phát biểu của nó theo cách Lean đọc. Mathlib không có phép tính λ và không có Hệ F, nên các phiên bản hình thức của các định lý chính của cuốn sách là công trình mới trong thư viện đi kèm của cuốn sách.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi chương có một bài tập để chạy với các chương trình của chương và một bài tập để làm trong Lean. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Hãy chạy bộ kiểm tra trước khi đọc chứng minh. Một quy tắc gán kiểu thì ngắn, và rất dễ đọc nó mà không thấy nó làm gì. Hãy gõ một hạng thức từ văn bản vào bộ kiểm tra của chương, chạy nó, và so sánh phép suy dẫn của nó với phép suy dẫn trên trang sách. Rồi đổi một kiểu và xem lần kiểm tra thất bại ở đâu và vì sao.

Hãy viết mỗi hạng thức theo ba cách. Một hạng thức của cuốn sách này có thể được viết trên giấy với tên, được đưa cho chương trình Go với chỉ số de Bruijn, và được đưa cho Lean với cú pháp riêng của Lean. Khi ba cách không khớp nhau, một trong số chúng có lỗi, và việc tìm ra lỗi đó dạy nhiều hơn sự khớp nhau.

Hãy giữ hai tầng tách biệt. Phần lớn các định lý của cuốn sách này nói về một phép tính: chúng nói rằng mọi hạng thức của một hệ có một tính chất nào đó. Chứng minh của một định lý như vậy là một chứng minh quy nạp thông thường, trên các hạng thức, trên các kiểu hoặc trên các phép suy dẫn, chứ không phải một hạng thức của hệ. Khi văn bản chứng minh một định lý trong Lean, nó dựng một mô hình của phép tính bên trong Lean và chứng minh định lý về mô hình đó. Phần lớn các lỗi trong lĩnh vực này đến từ việc trộn lẫn phép tính được nghiên cứu với logic nghiên cứu nó.

Hãy đọc “bằng quy nạp trên phép suy dẫn” với phép suy dẫn ở trước mặt bạn. Một chứng minh quy nạp trên các phép suy dẫn có một trường hợp cho mỗi quy tắc. Văn bản làm trường hợp mang ý tưởng và để các trường hợp thường quy lại làm bài tập có lời giải. Hãy tự viết ra một trường hợp thường quy trước khi đi tiếp.

## Ký hiệu

Một λ-hạng thức được viết là $\lambda x.M$, với phép áp dụng $M\,N$ kết hợp về bên trái và thân của $\lambda$ kéo dài sang phải xa nhất có thể; $\lambda x{:}A.M$ là dạng có kiểu. $M[x := N]$ là phép thế $N$ cho $x$ trong $M$; F2 viết $\varphi[t/x]$ cho cùng phép toán đó trên các công thức. $M \to_\beta N$ là một bước rút gọn β, $M \twoheadrightarrow_\beta N$ là một dãy các bước và $M =_\beta N$ là phép chuyển đổi, và cùng các ký hiệu đó với η hoặc βη thì thêm phép rút gọn η. Một ngữ cảnh là $\Gamma = x_1 : A_1, \ldots, x_n : A_n$, và $\Gamma \vdash M : A$ nói rằng $M$ có kiểu $A$ trong $\Gamma$. Các kiểu đơn giản được dựng từ các kiểu cơ sở $o, p, q$ bằng $A \to B$, với các tích $A \times B$ và các tổng $A + B$. Trong Hệ F, $\forall X.A$ là một kiểu đa hình, $\Lambda X.M$ là một phép trừu tượng hóa kiểu và $M\,A$ là một phép áp dụng kiểu. $\Pi(x : A).B$ và $\Sigma(x : A).B$ là các kiểu phụ thuộc, mà Lean viết là `(x : A) → B` và `(x : A) × B`. $\Gamma \vdash A \equiv B$ nói rằng $A$ và $B$ bằng nhau theo định nghĩa. Các vũ trụ là `Sort u`, `Prop` và `Type u`, như trong F4. $\mathrm{Id}_A(a, b)$ là kiểu đồng nhất, $\mathrm{refl}_a$ là hàm tạo của nó và $J$ là hàm loại trừ của nó, và $A \simeq B$ là một phép tương đương giữa các kiểu. Một dãy (sequent) được viết là $\Gamma \Rightarrow A$. $\mathrm{SN}$ là tập các hạng thức chuẩn hóa mạnh, và $\nu(M)$ là độ dài của phép rút gọn dài nhất của $M$. Một tham chiếu như “F2, Định lý 3.9” chỉ tới một phát biểu được đánh số trong F2.

## Bốn phần

Phần I, các Chương 1 tới 4, nói về phép tính λ và các kiểu đơn giản. Chương 1 định nghĩa phép tính λ không định kiểu, phép thế và các chỉ số de Bruijn, và chứng minh định lý Church-Rosser. Chương 2 thêm các kiểu đơn giản, tìm các kiểu chính, và chứng minh bằng phương pháp của Tait rằng mọi hạng thức có kiểu đều chuẩn hóa mạnh. Chương 3 là tương ứng Curry-Howard giữa suy diễn tự nhiên và các hạng thức có kiểu, với tính chất công thức con, bài toán cư trú và các mô hình Kripke. Chương 4 chứng minh định lý khử phép cắt cho một phép tính dãy của logic mệnh đề trực giác.

Phần II, các Chương 5 và 6, nói về tính đa hình. Chương 5 định nghĩa Hệ F, mã hóa dữ liệu trong nó, và chứng minh định lý trừu tượng của Reynolds, từ đó suy ra các định lý tự do. Chương 6 chứng minh định lý chuẩn hóa của Girard bằng các ứng viên khả quy, cột mốc của cuốn sách, và cùng với nó là tính phi mâu thuẫn của logic mệnh đề trực giác bậc hai.

Phần III, các Chương 7 tới 11, nói về các kiểu phụ thuộc. Chương 7 định nghĩa kiểu Π và kiểu Σ, khối lập phương λ và phép tính các cấu trúc, và dựng một bộ kiểm tra kiểu hai chiều. Chương 8 nghiên cứu các kiểu quy nạp, các hàm đệ quy nguyên thủy của chúng, tính dương ngặt và các kiểu W. Chương 9 ghép các thứ đó lại thành phép tính các cấu trúc quy nạp và dựng một nhân kiểm tra nhỏ. Chương 10 nghiên cứu các vũ trụ, `Prop` phi vị từ, tính không phân biệt chứng minh và nghịch lý Girard. Chương 11 nghiên cứu kiểu đồng nhất, quy nạp đường và tiên đề đơn trị.

Phần IV, các Chương 12 và 13, nói về Lean và sức mạnh của lý thuyết kiểu. Chương 12 đọc nhân kiểm tra của Lean: các biểu thức của nó, cách nó kiểm tra đẳng thức định nghĩa, các thương và ba tiên đề. Chương 13 chứng minh tính phi mâu thuẫn bằng chuẩn hóa và bằng các mô hình, và đặt Lean vào giữa các lý thuyết tập hợp.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các Chương 1, 2, 3, 5, 7 và 8 là phần cốt lõi, và phần lớn các lộ trình bắt đầu với chúng. Các lộ trình dưới đây thêm các chương cho mục đích mà bạn có.

- Tới cột mốc: các Chương 1, 2, 3, 5 và 6.
- Tới nhân kiểm tra của Lean: phần cốt lõi, rồi các Chương 9, 10 và 12.
- Tới tính đơn trị: phần cốt lõi, rồi các Chương 9, 10 và 11.
- Tới F13 Lý thuyết chứng minh: các Chương 1 tới 6 và Mục 8.1 về Hệ T, rồi các Chương 9, 10 và 13.
- Cho lập trình viên: phần cốt lõi, rồi Chương 9.
- Một khóa học một học kỳ: các Chương 1 tới 3, 5, 7 tới 10 và 12.

Một số mục ở cuối một chương có chữ “Liên kết” trong tiêu đề. Chúng nối chương với một cuốn sách không phải là kiến thức cần có của cuốn sách này. Các cuốn sách đó là F5 Tính toán được, cho phép tính λ không định kiểu như một mô hình tính toán, và F6 Lý thuyết phạm trù, cho các phạm trù đóng cartesian, các phép biến đổi tự nhiên và các phép tương đương phạm trù. Cuốn thứ ba là F3 Lý thuyết tập hợp, cho các vũ trụ và các bản số không đạt tới được. Bạn có thể bỏ qua chúng, và không chương nào về sau cần đến chúng.
