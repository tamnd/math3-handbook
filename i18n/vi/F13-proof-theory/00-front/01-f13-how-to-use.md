---
title: "Cách dùng cuốn sách này"
source: content/F13-proof-theory/00-front/01-f13-how-to-use.md
source_hash: "a9efb2d8"
translator: agent
reviewed_by: ""
---

Hãy viết số 4 thành $2^2$. Đổi mỗi số 2 thành số 3 rồi trừ đi 1. Kết quả là $3^3 - 1 = 26$. Trong cơ số 3, số này là $2 \cdot 3^2 + 2 \cdot 3 + 2$. Bây giờ đổi mỗi số 3 thành số 4 rồi trừ đi 1, ta được 41. Các số tiếp theo là 60, 83, 109, 139, 173 và 211, và dãy trông như sẽ tăng mãi. Không phải vậy. Dãy kết thúc bằng 0 khi cơ số là $3 \cdot 2^{402653211} - 1$, một số có 121210695 chữ số. Với mỗi số ban đầu, trò chơi này đều kết thúc. Đó là định lý Goodstein, và F3 chứng minh nó.

Chứng minh trong F3 dùng các số thứ tự vô hạn, nhưng định lý chỉ nói về các số tự nhiên. Có một chứng minh từ các tiên đề thông thường cho các số tự nhiên, tức là các tiên đề của số học Peano, hay không? Năm 1982, Kirby và Paris chỉ ra rằng không có chứng minh nào như vậy. Định lý này thật lạ. Có vô hạn chứng minh trong số học Peano, và không ai xem hết được chúng. Làm sao biết được rằng không chứng minh nào trong số đó kết thúc bằng định lý Goodstein?

Cách làm là coi một chứng minh như một đối tượng đo được. Một chứng minh hình thức là một cây. Nó có thể có các đường vòng, tức là những chỗ mà nó chứng minh một phát biểu tổng quát chỉ để dùng một trường hợp của phát biểu ấy. Trong những năm 1930, Gentzen tìm ra cách bỏ các đường vòng đi. Cây trở nên lớn hơn nhiều, và trong số học nó trở thành vô hạn, nhưng chiều cao của nó là một số thứ tự ở dưới một cận cố định, số thứ tự $\varepsilon_0$. Một cây không có đường vòng không giấu điều gì. Từ nó ta đọc được một hàm có thể tăng nhanh tới đâu nếu số học Peano chứng minh rằng chương trình của hàm đó luôn dừng. Các dãy Goodstein kéo dài hơn mức mà mọi hàm như vậy cho phép. @fig:f13-chapter-graph cho thấy mười hai chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:f13-chapter-graph {fig=f13-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Chương 4 và 5, được tô nền, chứa cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mỗi chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ các mũi tên mà không dãy mũi tên nào khác cho được. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Năm 1931, Gödel chỉ ra rằng một lý thuyết phi mâu thuẫn có đủ số học và có một danh sách tiên đề tính được thì không thể chứng minh tính phi mâu thuẫn của chính nó. Các sách logic thường dừng ở đó. Cuốn sách này hỏi điều gì đến tiếp theo. Nếu số học Peano không chứng minh được rằng nó phi mâu thuẫn, thì chính xác là nó thiếu gì? Câu trả lời của Gentzen là một nguyên lý duy nhất: phép quy nạp dọc theo số thứ tự $\varepsilon_0$. Số học Peano chứng minh phép quy nạp này tới mỗi số thứ tự nhỏ hơn, và nó không chứng minh phép quy nạp tới chính $\varepsilon_0$. Một lý thuyết yếu chỉ có các phương tiện hữu hạn, khi thêm đúng một phép quy nạp ấy, chứng minh được rằng số học Peano phi mâu thuẫn. Định lý này, cùng danh sách các hàm mà số học Peano chứng minh là toàn phần, là cột mốc của cuốn sách.

Cũng phương pháp đó trả lời những câu hỏi trông rất khác. Một chứng minh rằng có một số có chứa một chương trình tìm ra số ấy hay không? Một định lý cần bao nhiêu quy nạp? Số học còn lại gì nếu mỗi chương trình phải chạy trong thời gian đa thức? Những tiên đề nào về các tập số nằm sau các định lý của một khóa giải tích đầu tiên? Trong mỗi trường hợp, ta lấy các chứng minh của một lý thuyết, đưa chúng về một dạng đơn giản, và đọc câu trả lời từ dạng đó.

Khi học xong cuốn sách, bạn có thể:

- nói chương trình Hilbert còn lại gì sau Gödel, và phân biệt một chứng minh hữu hạn luận với một chứng minh khác;
- khử các phép cắt khỏi một phép suy dẫn trong logic bậc nhất, và nói kết quả có thể lớn tới đâu;
- đọc các nhân chứng từ một chứng minh rằng có một đối tượng nào đó, bằng định lý Herbrand;
- tính toán với các mã của các số thứ tự ở dưới $\varepsilon_0$, và đi xuống từ một số thứ tự theo các bước có kiểm soát;
- chứng minh định lý Gentzen theo cả hai chiều, và nói chứng minh tính phi mâu thuẫn dùng phép quy nạp nào;
- quyết định, với một hàm tính được có tốc độ tăng đã biết, số học Peano có chứng minh được rằng hàm đó toàn phần hay không;
- chứng minh rằng định lý Goodstein, trò chơi hydra và nguyên lý Paris-Harrington là đúng và không có chứng minh trong số học Peano;
- chuyển một chứng minh trong số học thành một chương trình, bằng tính hiện thực hóa được và bằng phép diễn giải Dialectica của Gödel;
- nói một chứng minh cần bao nhiêu quy nạp, và điều gì thay đổi nếu mọi cận phải là đa thức;
- xác định chỗ của một định lý của giải tích trong năm hệ của số học bậc hai, và giải thích các số thứ tự $\Gamma_0$ và $\psi(\varepsilon_{\Omega + 1})$ đo điều gì.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong F3 Lý thuyết tập hợp, F5 Tính toán được và F7 Lý thuyết kiểu. Người lớn tự học ở nhà cũng dùng được sách, vì mỗi bài tập có lời giải hoặc gợi ý. Ba cuốn sách tiếp theo, hiện còn trong dự kiến, bắt đầu từ cuốn này: F20 Toán học đảo ngược, F22 Khai thác chứng minh và D24 Độ phức tạp mạch và chứng minh.

Bạn cần những phần sau của các cuốn sách trước.

- Từ F2: bổ đề Kőnig ở Mục 4.6, các công thức dạng tiền tố ở Mục 5.8, suy diễn tự nhiên ở Chương 3 và 6, và các định lý đầy đủ và compact ở Chương 7 và 8. Mục 9.6 có các phép diễn giải một cấu trúc trong một cấu trúc khác. Số học Peano nằm ở Chương 10, còn các số Gödel và hai định lý bất toàn nằm ở Chương 11. F5 và F7 cũng cần F2, nên có lẽ bạn đã đọc nó.
- Từ F3: các thứ tự tốt ở Chương 3, và quy nạp cùng đệ quy siêu hạn ở Chương 4. Bạn cũng cần cả Chương 5 về số học số thứ tự, với số thứ tự $\varepsilon_0$ ở Mục 5.6 và định lý Goodstein ở Mục 5.7. Chương 12 của cuốn sách này còn dùng số thứ tự không đếm được đầu tiên ở Mục 6.2 của F3.
- Từ F5: các hàm đệ quy nguyên thủy ở Chương 3, và dạng chuẩn Kleene ở Mục 4.4. Bạn cũng cần bài toán dừng và các tập đếm được một cách hiệu quả ở Chương 6 và 8, và Chương 9 về tính bất toàn với định lý Löb. Chương 5 của cuốn sách này còn dùng các chương trình thanh ghi ở Mục 1.2 của F5. Chương 8 và 10 dùng phân cấp số học ở Chương 10 của F5. Chương 9 dùng thời gian và lớp NP ở Mục 14.1 đến 14.3. Chương này còn dùng máy nhiều băng, và cách viết một băng bằng hai số, ở Mục 2.4 và 2.5.
- Từ F7: phép tính dãy suy diễn và khử cắt cho logic mệnh đề ở Chương 4, phần này chuẩn bị cho Chương 2. Chương 7 còn dùng cách xem chứng minh là phép dựng ở Mục 3.1, phép dịch âm ở Mục 3.7 và Hệ T ở Mục 8.1.

Bạn không cần phương pháp forcing, lý thuyết độ đo hay giải tích hàm. Chương 10 dùng các số thực và các khoảng như trong một khóa học đầu tiên, và nó định nghĩa lại những gì nó dùng. Cuốn sách không nhắc lại chứng minh của định lý đầy đủ hay của các định lý bất toàn. Nó nhắc lại các định lý ấy nói gì và nêu tên mục có chứng minh. Hãy làm bài kiểm tra @sec:f13-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi mà bạn có thể thử bằng tay. Đó có thể là một chứng minh của $2 + 2 = 4$ từ tám quy tắc, một trò chơi với các hộp, hoặc một con hydra có vài cái đầu. Chương giải thích câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Một khái niệm tổng quát được nhìn thấy trước hết trên một phép suy dẫn nhỏ hoặc một số thứ tự nhỏ. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Nhiều chứng minh của cuốn sách này là các chương trình: chúng nhận một phép suy dẫn và trả lại một phép suy dẫn khác. Mỗi chương có các chương trình viết bằng ngôn ngữ Go cho những cách dựng chính của nó. Chúng nằm trong thư mục `examples/F13` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các số trong văn bản.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có các hàm Veblen trên các số thứ tự, các tựa thứ tự tốt và các hàm đệ quy nguyên thủy. Nó không có phép tính dãy suy diễn và không có lý thuyết về các chứng minh trong số học, nên nhiều định lý của cuốn sách này vẫn chờ một chứng minh hình thức ở đó. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài dài hơn, dẫn bạn tới một định lý. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một số định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần cả một cuốn sách riêng. Dạng hữu hạn của định lý Kruskal ở Mục 6.8, hai hệ cuối trong năm hệ ở Mục 10.8 và cận trên ở Mục 12.5 là các ví dụ. Văn bản đánh dấu từng định lý như vậy và nói nơi tìm chứng minh của nó, và không chứng minh nào của cuốn sách này dùng chúng.

Một số kết quả mới nhất chưa được phản biện. Ở đây, một kết quả chỉ có dưới dạng bản thảo được gọi là một tuyên bố. Văn bản cho ngày tháng và đường liên kết của nó, và nói rằng chưa có người phản biện nào kiểm tra nó. Không định lý nào của cuốn sách này là một tuyên bố như vậy, và không chứng minh nào dùng một tuyên bố như vậy.

## Cách đọc

Hãy cầm bút chì và vẽ các phép suy dẫn thành cây. Một bổ đề biến đổi một phép suy dẫn thì dễ theo dõi trên một cây có năm nút, và khó theo dõi dưới dạng một công thức. Các chương trình trong `examples/F13` cho bạn làm điều tương tự với các cây lớn hơn.

Hai thói quen sẽ có ích.

Thứ nhất, hãy hỏi một phát biểu được chứng minh trong lý thuyết nào. “Đúng là mỗi dãy Goodstein kết thúc” và “Số học Peano chứng minh rằng mỗi dãy Goodstein kết thúc” là hai câu khác nhau. Câu thứ nhất là một định lý, còn câu thứ hai thì sai. Cuốn sách này không bao giờ dùng câu này thay cho câu kia, và ghi chép của bạn cũng không nên làm vậy.

Thứ hai, hãy viết hai số cạnh mỗi phép suy dẫn. Số thứ nhất là chiều cao của nó. Số thứ hai là hạng cắt của nó, cho biết các đường vòng của nó phức tạp tới đâu. Mỗi bước khử cắt làm số thứ hai nhỏ đi và số thứ nhất lớn lên. Nếu bạn biết số thứ nhất lớn lên bao nhiêu, bạn đã biết phần lớn định lý.

Một vài đối tượng trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Tiên đề quy nạp cho một công thức, với phép suy dẫn của nó là một chiếc lược có một răng cho mỗi số.
- Số thứ tự $\varepsilon_0$, với các tháp $\omega$, $\omega^{\omega}$, $\omega^{\omega^{\omega}}$ ở dưới nó.
- Hàm Ackermann, một hàm tính được và tăng nhanh hơn mỗi hàm đệ quy nguyên thủy.
- Câu $\mathrm{Con}_{\mathsf{PA}}$, nói rằng không số nào là mã của một chứng minh của $0 = 1$ trong số học Peano.
- Dãy Goodstein bắt đầu từ 4.

## Ký hiệu

Các chữ $A$, $B$ và $C$ là các công thức, còn $\Gamma$ và $\Delta$ là các tập hữu hạn các công thức. Ký hiệu $\Gamma_0$ với chỉ số 0 luôn là một số thứ tự, từ Chương 11 trở đi. Ta viết $T \vdash A$ nếu lý thuyết $T$ chứng minh $A$. Trong $\vdash^{\alpha}_{\rho} \Gamma$, số ở trên $\alpha$ chặn chiều cao của một phép suy dẫn, và mỗi phép cắt trong nó có hạng nhỏ hơn số ở dưới $\rho$.

$\mathsf{PA}$ là số học Peano, $\mathsf{Q}$ là lý thuyết nhỏ của Robinson, $\mathsf{PRA}$ là số học đệ quy nguyên thủy và $\mathsf{HA}$ là số học với logic trực giác. $\mathsf{I}\Sigma_n$ chỉ có phép quy nạp cho các công thức của lớp $\Sigma_n$. Câu $\mathrm{Con}_T$ nói rằng $T$ phi mâu thuẫn.

Các số thứ tự là $\alpha$, $\beta$, $\gamma$, và các số thứ tự giới hạn là $\lambda$. Bước thứ $n$ đi xuống từ $\lambda$ là $\lambda[n]$. Các hàm tăng nhanh là $F_{\alpha}$. Chúng lặp $n + 1$ lần, nên $F_{\alpha + 1}(n)$ là kết quả của $n + 1$ lần dùng $F_{\alpha}$ trên $n$. Một số sách và Mathlib lặp $n$ lần, và các số ở đó khác đi. Hãy cẩn thận khi so sánh.

$\varphi_e$ với chỉ số Latinh là hàm mà chương trình $e$ tính, như trong F5. $\varphi_{\alpha}$ với chỉ số Hy Lạp là một hàm Veblen trên các số thứ tự, chỉ ở Chương 11 và 12. Một tham chiếu như “F3, Mục 5.6” chỉ tới một mục của F3.

## Bốn phần

Phần I, Chương 1 và 2, biến một chứng minh thành một đối tượng. Chương 1 có chương trình Hilbert, một lý thuyết cho các phương tiện hữu hạn, và những gì định lý thứ hai của Gödel nói về chúng. Chương 2 khử các phép cắt khỏi các phép suy dẫn trong logic bậc nhất, và tìm ra các nhân chứng mà một chứng minh giấu đi.

Phần II, Chương 3 đến 6, nói về số học Peano và $\varepsilon_0$. Chương 3 dựng các mã cho các số thứ tự mà một lý thuyết yếu xử lý được. Chương 4 có định lý Gentzen theo cả hai chiều. Chương 5 tìm mọi hàm mà số học Peano chứng minh là toàn phần. Chương 6 dùng chúng để chỉ ra rằng một số phát biểu đúng về các đối tượng hữu hạn không có chứng minh trong số học Peano.

Phần III, Chương 7 đến 9, đọc các chương trình từ các chứng minh và làm cho các lý thuyết yếu đi. Chương 7 có tính hiện thực hóa được và phép diễn giải của Gödel. Chương 8 đo xem một chứng minh dùng bao nhiêu quy nạp. Chương 9 đi xuống tới thời gian đa thức.

Phần IV, Chương 10 đến 12, đi lên. Chương 10 thêm các tập số, với năm hệ tiên đề cho chúng. Chương 11 đi tới số thứ tự $\Gamma_0$ và chứng minh định lý Kruskal về các cây hữu hạn. Chương 12 xem xét một định nghĩa dùng chính tập mà nó định nghĩa, và số thứ tự Bachmann-Howard. Bước cuối của nó là một phác thảo.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các kết quả chính trong các mục của nó dùng đến, và chương trình của @fig:f13-chapter-graph kiểm tra điều này theo từng mục. Một số ví dụ, nhận xét và kết quả phụ nhắc tới một mục nằm ngoài lộ trình. Bạn có thể bỏ qua chúng.

- Lộ trình ngắn nhất tới cột mốc: Mục 1.1 đến 1.5, 2.1 đến 2.3, 3.1 đến 3.6, 4.1 đến 4.8 và 5.1 đến 5.7.
- Các phát biểu đúng mà số học Peano không chứng minh được: Mục 1.1 đến 1.5, 2.1 đến 2.3, 3.1 đến 3.6, 4.1 đến 4.5, 4.7 và 4.8. Tiếp theo là Mục 5.1 đến 5.7 và 6.1 đến 6.7.
- Chương trình từ chứng minh: Mục 1.1 đến 1.6, 2.1 đến 2.5, 3.1 đến 3.6, 4.1 đến 4.5, 4.7, 4.8 và 5.1 đến 5.7. Tiếp theo là Chương 7 và Mục 8.1 đến 8.5 và 9.1 đến 9.7.
- Các số thứ tự lớn hơn: Mục 1.1 đến 1.5 và 2.1 đến 2.3, Chương 3, và Mục 4.1 đến 4.7, 5.1, 5.2 và 8.1 đến 8.5. Tiếp theo là Mục 10.1 đến 10.8, 11.1 đến 11.8 và 12.1 đến 12.8.
- Lộ trình tới cuốn sách dự kiến F20 Toán học đảo ngược: Mục 1.1 đến 1.5, 2.1 đến 2.3, 3.1 đến 3.6 và 3.8. Sau đó đọc Mục 4.1 đến 4.7, 5.1, 5.2 và 8.1 đến 8.5. Tiếp theo là Chương 10 và Mục 11.1 đến 11.8.
- Lộ trình tới cuốn sách dự kiến F22 Khai thác chứng minh: Mục 1.1 đến 1.6, 2.1 đến 2.5 và 3.1 đến 3.6. Sau đó đọc Mục 4.1 đến 4.5, 4.7, 4.8 và 5.1 đến 5.7. Tiếp theo là Chương 7 và Mục 8.1 đến 8.5.
- Lộ trình tới cuốn sách dự kiến D24 Độ phức tạp mạch và chứng minh: Mục 1.1 đến 1.5, 2.1 đến 2.4, 2.8, 5.1, 5.2 và 8.1 đến 8.5. Tiếp theo là Chương 9.
- Một khóa học một học kỳ: lộ trình ngắn nhất tới cột mốc. Hãy thêm Mục 2.4 và 6.1 đến 6.3.
