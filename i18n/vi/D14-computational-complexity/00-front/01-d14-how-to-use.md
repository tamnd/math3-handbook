---
title: "Cách dùng cuốn sách này"
source: content/D14-computational-complexity/00-front/01-d14-how-to-use.md
source_hash: "45e08a6b"
translator: agent
reviewed_by: ""
---

Một bản đồ có một triệu nước, và có người gửi cho bạn một cách tô màu bản đồ đó bằng ba màu. Người ấy nói rằng hai nước có chung biên giới không bao giờ cùng màu. Để chắc chắn, bạn phải so sánh các màu ở mỗi đường biên giới. Nếu chỉ xem một trăm đường biên giới, bạn có thể bỏ sót đúng đường bị sai. Vì vậy có vẻ như chỉ người đọc hết toàn bộ chứng minh mới tin được một chứng minh có thể chứa một lỗi nhỏ.

Thực ra không phải vậy. Người gửi có thể viết chứng minh ở một dạng khác, dài hơn nhưng không dài hơn nhiều, trong đó mỗi khẳng định sai để lộ lỗi ở hầu như mọi chỗ. Bạn tung vài đồng xu, và các đồng xu cho bạn biết một vài vị trí trong chứng minh. Bạn chỉ đọc các vị trí này. Nếu bản đồ có một cách tô màu, thì có một chứng minh mà bạn luôn chấp nhận. Nếu bản đồ không có cách tô màu nào, thì bạn bác bỏ mỗi chứng minh với xác suất ít nhất là $\frac12$. Dù bản đồ có một triệu nước hay một nghìn nước, số vị trí cần đọc vẫn như nhau.

Đó là định lý PCP. Định lý được chứng minh năm 1992 cho mọi bài toán trong NP, và năm 2007 Dinur đưa ra một chứng minh mới. Đây là cột mốc của cuốn sách. Định lý còn có một mặt thứ hai. Hãy lấy một công thức mà mỗi mệnh đề tuyển có ba literal, và tìm một phép gán thỏa mãn càng nhiều mệnh đề tuyển càng tốt. Nếu P khác NP, thì có một hằng số $c < 1$ sao cho không thuật toán thời gian đa thức nào luôn đạt được ít nhất $c$ lần kết quả của phép gán tốt nhất. Vậy với một số bài toán, tìm một đáp án tốt cũng khó như tìm đáp án tốt nhất.

Lý thuyết độ phức tạp tính toán hỏi một máy làm được gì với một lượng tài nguyên bị chặn. Tài nguyên đó có thể là thời gian, bộ nhớ, đồng xu, kích thước của một mạch, hoặc các câu hỏi gửi tới một ai đó biết nhiều hơn. Những câu hỏi lớn nhất của môn này còn mở. Vào ngày 24 tháng 12 năm 2026, chưa ai có một chứng minh đã được kiểm tra rằng P khác NP. Nhưng người ta đã biết nhiều về quan hệ giữa các tài nguyên, và cuốn sách này chứng minh những điều đó. @fig:d14-chapter-graph cho thấy con đường.

::: figure fig:d14-chapter-graph {fig=d14-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các Chương 5, 11 và 12, được tô nền, dẫn tới cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ những mũi tên không thể thay bằng một đường đi khác theo các mũi tên. Thường thì chỉ cần vài mục của chương trước. Chẳng hạn, chứng minh của cột mốc chỉ cần một mục của Chương 1 và một mục của Chương 6.
:::

## Vì sao nên đọc

Một thuật toán cho thấy điều gì làm được. Một định lý của cuốn sách này thường cho thấy điều mà cả một loại máy không làm được, hoặc cho thấy hai loại máy làm được những việc như nhau. Nhiều định lý trong số này gây bất ngờ. Một máy biết đoán không cần thêm nhiều bộ nhớ khi nó phải thôi đoán. Một phép tính có $t$ bước chỉ cần khoảng $\sqrt{t}$ ô nhớ. Nếu có thể loại bỏ các đồng xu khỏi một phép thử nổi tiếng, thì có một hàm nào đó cần các mạch lớn.

Các định lý này cũng giúp bạn đỡ tốn công. Nếu biết rằng một bài toán là đầy đủ cho một lớp, bạn biết những thuật toán nào không cần tìm. Nếu biết rằng một phương pháp chứng minh không thể tách P khỏi NP, bạn biết rằng cần một ý tưởng mới, và biết ý tưởng ấy phải làm được gì.

Khi học xong cuốn sách, bạn có thể:

- chứng minh rằng có thêm thời gian hoặc thêm bộ nhớ thì quyết định được nhiều tập hơn, và nói vì sao cùng chứng minh ấy không tách P khỏi NP;
- đặt một bài toán vào chỗ của nó trong danh sách L, NL, P, NP, PSPACE, EXP, và chứng minh rằng bài toán đó đầy đủ cho lớp của nó;
- thay một máy không tất định dùng bộ nhớ $s$ bằng một máy tất định dùng bộ nhớ cỡ $s^2$, và chứng minh rằng NL đóng với phép lấy phần bù;
- dựa vào các lượng từ của một bài toán, tìm mức của hệ phân cấp đa thức chứa bài toán đó;
- làm cho sai số của một thuật toán ngẫu nhiên hóa trở nên nhỏ, và nói cần có điều gì để loại bỏ các đồng xu của nó;
- dựng tường minh một đồ thị giãn nở, và chứng minh rằng trị riêng thứ hai của nó nhỏ;
- biến một máy thành các mạch, và suy ra rằng hệ phân cấp sụp đổ nếu SAT có các mạch nhỏ;
- chứng minh rằng vĩnh thức là #P-đầy đủ, và rằng một số đếm quyết định được mỗi tập của hệ phân cấp đa thức;
- định nghĩa lớp BQP của các máy tính lượng tử, và chứng minh rằng một phép tìm kiếm lượng tử trong $N$ phần tử cần ít nhất một hằng số nhân với $\sqrt{N}$ câu hỏi;
- nói một lời sấm cho biết điều gì về một phương pháp chứng minh, và vì sao phần lớn các cận dưới đã biết cho mạch là các chứng minh tự nhiên;
- chạy tay giao thức kiểm tra tổng, và chứng minh rằng IP = PSPACE;
- chứng minh định lý PCP, và từ đó suy ra rằng một số bài toán không có sơ đồ xấp xỉ nếu P ≠ NP.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong F5 Tính toán được, D4 Phương pháp xác suất và D12 Thuật toán. Sách cũng dành cho người lớn tự học. Sáu cuốn sách về sau dùng trực tiếp cuốn này. Đó là A22 về thỏa mãn ràng buộc, A28 về hạng tensor, C38 về tính toán lượng tử, D16 về tính giả ngẫu nhiên, D24 về mạch và chứng minh, và D26 về các số mũ chính xác.

Bạn không cần vật lý, lý thuyết mã, giải tích Fourier hay phần logic vượt quá F2. Bạn cần những phần sau của các cuốn sách trước.

- Từ F5: Chương 2 về máy Turing, Chương 6 và 7 về máy phổ dụng và về các phép quy dẫn, và Chương 14 về thời gian. Bạn cũng cần Mục 8.1 và 8.2, Mục 10.1 đến 10.5 về lượng từ và lời sấm, và Mục 12.6 về các xâu đối xứng.
- Từ D12: Chương 11 và 12 về P, NP và các bài toán NP-đầy đủ đầu tiên. Mục 4.6 về hàm băm, Mục 7.6 về phủ tập hợp, và Mục 8.4 và 8.6 về hai thuật toán quy hoạch động được dùng một hoặc hai lần.
- Từ D4: Mục 1.2 về trung bình, và Mục 11.1, 11.2 và 11.5 về các thuật toán không dùng đồng xu và về tính độc lập từng đôi.
- Từ P1: Chương 1, 2, 4 và 5 và Mục 10.3. Bất đẳng thức Markov, bất đẳng thức Chebyshev và bất đẳng thức Hoeffding được dùng nhiều nhất.
- Từ A1: Chương 7 về định thức, Mục 3.8 về các hành trình trong một đồ thị, Mục 10.1 và 10.2 về tích trong, và Mục 12.1, 12.2 và 12.6 về ma trận đối xứng.
- Từ F2: Mục 1.4 về các phép gán giá trị chân lý, và Mục 2.1, 2.2 và 2.7 về các dạng chuẩn và về tính thỏa được.
- Từ D3: Chương 10 về các ma trận của một đồ thị.
- Từ P3: Mục 3.3 và 3.5 về tính độc lập từng đôi và về luật không-một của Kolmogorov.
- Từ F1: Chương 9 về số học modulo một số nguyên tố.

Những cuốn sách mà cuốn này dựa vào, trực tiếp hay gián tiếp, còn có D1, F3, G1, N1, N2, N3 và N6, và các cuốn của bậc phổ thông. Hãy làm bài kiểm tra @sec:d14-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình vẽ và một câu hỏi mà chương trả lời, trên một ví dụ đủ nhỏ để bạn giữ được trong đầu.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Trong đó có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ tính với con số. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng chương trình viết bằng ngôn ngữ Go. Ví dụ là phép tìm kiếm ít tốn bộ nhớ của Savitch, giao thức kiểm tra tổng, và một chương trình nhỏ mô phỏng máy tính lượng tử. Các chương trình nằm trong thư mục `examples/D14` của mã nguồn cuốn sách, cùng các phép thử kiểm tra những con số mà chương trình cho ra.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có máy Turing, một định nghĩa về các hàm tính được bằng máy trong thời gian đa thức, vĩnh thức, và bổ đề Schwartz-Zippel. Chúng tôi không tìm thấy trong đó lớp P, lớp NP, định lý phân cấp, mạch Boole hay định lý PCP. Vì vậy phần lớn các định lý của cuốn sách này vẫn đang chờ một chứng minh trong Mathlib. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần cả một cuốn sách riêng. Hai định lý trong số đó là định lý lặp song song của Raz và định lý của Håstad về các phương trình tuyến tính. Văn bản đánh dấu mỗi định lý như vậy bằng cụm từ “được phát biểu” và nêu tên nguồn. Không kết quả nào có chứng minh đầy đủ lại dựa vào một định lý như vậy. Có vài kết quả dựa vào một định lý như vậy, chẳng hạn tính khó của bài toán phủ tập hợp ở Mục 12.6. Mỗi kết quả này nêu tên định lý ấy ngay trong những từ đầu tiên.

Nhiều kết quả cần một giả thiết mà ngày nay chưa ai chứng minh được, như P ≠ NP. Khi đó giả thiết nằm ngay trong những từ đầu tiên của kết quả. Khi văn bản nói rằng một câu hỏi còn mở, văn bản ghi rõ điều đó đúng đến ngày nào.

Mục cuối của mỗi chương, trừ Chương 3 và 4, cho thấy chương đó liên hệ với một cuốn sách khác ở chỗ nào. Tiêu đề hoặc các dòng đầu của mục đó nêu tên cuốn sách ấy. Không mục nào về sau của cuốn sách này dùng một mục như vậy.

## Cách đọc

Đừng đọc một chứng minh về máy như đọc một danh sách ký hiệu. Trước hết hãy hỏi tại một thời điểm của lần chạy, trên mỗi băng đang viết gì, hoặc trong bộ nhớ đang giữ gì. Khi biết điều này, bạn thường dễ tìm ra cận. Sau đó hãy đặt ba câu hỏi.

1. Chứng minh tiêu tài nguyên nào, và tiết kiệm tài nguyên nào? Chứng minh của định lý Savitch tiết kiệm bộ nhớ và tốn nhiều thời gian.
2. Chứng minh có nhìn vào bên trong một máy không, hay nó chỉ chạy máy đó và dùng câu trả lời của máy? Một chứng minh chỉ chạy các máy vẫn đúng khi mọi máy đều được dùng cùng một lời sấm. Chương 9 cho thấy vì sao một chứng minh như vậy không thể quyết định câu hỏi P có bằng NP hay không.
3. Kết quả đúng với mỗi đầu vào, hay với phần lớn các đầu vào? Trong cuốn sách này, một cận cho sai số của một thuật toán ngẫu nhiên hóa đúng với mỗi đầu vào. Xác suất được lấy theo các đồng xu.

Một vài đối tượng trở lại trong nhiều chương. Hãy thử mỗi định nghĩa mới trên chúng.

- SAT, tập các công thức thỏa được. Bài toán này đầy đủ cho NP, bài toán đếm của nó đầy đủ cho #P, và dạng có lượng từ của nó đầy đủ cho PSPACE.
- Bài toán đường đi: trong một đồ thị có hướng, có đường đi từ $s$ đến $t$ không? Bài toán này đầy đủ cho NL.
- Vĩnh thức, một định thức không có dấu. Khó tính được đúng giá trị của vĩnh thức, nhưng có thể tính xấp xỉ giá trị này nếu không phần tử nào âm.
- Đồ thị giãn nở, một đồ thị có ít cạnh mà trong đó một bước ngẫu nhiên ngắn đi tới một đỉnh có phân phối gần như đều. Nó làm cho một khoảng cách lớn lên ở Chương 11 và tiết kiệm đồng xu ở Chương 12.
- Đa thức bậc thấp trên một trường hữu hạn. Hai đa thức khác nhau như vậy chỉ bằng nhau tại ít điểm, nên một điểm ngẫu nhiên phân biệt được chúng.

## Ký hiệu

Đầu vào là một xâu $x$ trên $\{0, 1\}$, nếu văn bản không nêu bảng chữ cái khác, và $n$ là độ dài của xâu đó. Trong Chương 11 và 12, chữ $n$ còn đếm số biến hoặc số đỉnh, và văn bản nói rõ điều này. Một bài toán là một tập các xâu. Mọi lôgarit đều có cơ số 2. Lôgarit tự nhiên là $\ln$.

Tên của một lớp được viết bằng chữ đứng, như $\mathrm{P}$, $\mathrm{NP}$ và $\mathrm{PSPACE}$. Lớp $\mathrm{DTIME}(T)$ gồm các tập mà một máy nhiều băng quyết định trong thời gian $O(T(n))$. Trong F5, lớp $\mathrm{TIME}(T)$ dành cho các máy một băng, và Mục 1.2 so sánh hai lớp này. Các lớp $\mathrm{NTIME}(T)$, $\mathrm{SPACE}(S)$ và $\mathrm{NSPACE}(S)$ dành cho thời gian không tất định và cho bộ nhớ. Với bộ nhớ, băng đầu vào chỉ đọc và không được tính. Một cận thời gian ít nhất là $n + 1$ và một cận bộ nhớ ít nhất là $\log n$, trừ khi văn bản nói khác.

Phép quy dẫn thời gian đa thức là $\le_p$, như trong D12, và phép quy dẫn không gian lôgarit là $\le_{\ell}$. Các lớp $\Sigma_k^p$ và $\Pi_k^p$ của hệ phân cấp đa thức có chỉ số trên $p$, còn các lớp của phân cấp số học trong F5 thì không có. Lớp $\mathrm{P}^A$ dành cho các máy được phép hỏi lời sấm $A$.

Từ Mục 5.6 trở đi, một đồ thị có thể có khuyên và cạnh song song. Trong D3, đồ thị không có chúng. Vĩnh thức của một ma trận là $\operatorname{perm} M$. Một trạng thái của một máy tính lượng tử là $\lvert \psi \rangle$, và ký hiệu này chỉ có trong Chương 8. Xác suất được lấy theo các đồng xu của máy, và kỳ vọng là $\mathbb{E}$, khác với lớp $\mathrm{E}$ của thời gian hàm mũ. Một tham chiếu như “D12, Mục 12.2” chỉ tới một mục của D12.

## Bốn phần

Phần I, Chương 1 đến 4, nói về thời gian và bộ nhớ. Chương 1 chứng minh rằng một máy có nhiều thời gian hơn thì quyết định được nhiều tập hơn, và tìm ra đúng chỗ mà chứng minh cần một phép mô phỏng tốt. Chương 2 trở lại với P và NP. Chương này chứng minh rằng trong trường hợp P ≠ NP có các bài toán nằm giữa hai lớp, và không tập thưa nào là NP-đầy đủ. Chương 3 nói về bộ nhớ. Các định lý của chương là định lý của Savitch, định lý của Immerman và Szelepcsényi, và định lý của Williams, người đã chứng minh năm 2025 rằng thời gian $t$ chỉ cần khoảng $\sqrt{t}$ bộ nhớ. Chương 4 đặt các lượng từ trước một bài toán trong P, và đưa ra hai lời sấm dẫn tới hai câu trả lời trái ngược nhau cho câu hỏi về P và NP.

Phần II, Chương 5 đến 8, cho máy thêm một thứ. Trong Chương 5, máy có các đồng xu, và chương dựng tường minh một họ đồ thị giãn nở. Trong Chương 6, mỗi độ dài của đầu vào có một mạch mới. Trong Chương 7, máy được biết có bao nhiêu chứng chỉ, và con số này đủ để quyết định mọi tập của hệ phân cấp đa thức. Trong Chương 8, máy là một máy tính lượng tử.

Phần III, Chương 9, hỏi vì sao chưa ai chứng minh được P khác NP. Chương đưa ra ba lý do, mỗi lý do có một chứng minh: nhiều phương pháp tương đối hóa được, nhiều phương pháp là tự nhiên, và nhiều phương pháp vẫn đúng sau khi đại số hóa lời sấm.

Phần IV, Chương 10 đến 12, nói về chứng minh và phép xấp xỉ. Trong Chương 10, một bộ kiểm chứng yếu nói chuyện với một bên chứng minh mạnh và biết được sự thật về mỗi bài toán trong PSPACE. Trong Chương 11, chứng minh là một xâu dài mà bộ kiểm chứng chỉ đọc vài bit, và chương chứng minh định lý PCP. Chương 12 tìm hiểu xem có thể xấp xỉ một số bài toán khó tốt đến đâu, và từ đâu thì không thể xấp xỉ tốt hơn nữa.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và chứng minh trong các mục của nó dùng đến, và chương trình của @fig:d14-chapter-graph kiểm tra điều này theo từng mục. Một số mục còn phát biểu một kết quả nằm ngoài lộ trình, hoặc nêu tên một kết quả như vậy để so sánh. Ở những chỗ ấy, chỉ cần phát biểu là đủ.

- Cột mốc: Mục 1.2, 5.7, 5.8, 6.2, 11.2 đến 11.9, 12.2 và 12.3.
- Bộ nhớ: Mục 1.2 đến 1.5, 3.2 đến 3.5, 3.8 và 3.9.
- Chứng minh bằng đối thoại: Mục 1.2 đến 1.6, 2.2, 3.2, 3.6, 3.8, 5.2, 5.3, 7.2, 10.2, 10.6 và 10.7.
- Phép đếm: Mục 1.2 đến 1.6, 2.2, 4.2, 4.4, 5.2, 5.3 và 7.1 đến 7.7.
- Máy tính lượng tử, cũng là lộ trình tới C38 Tính toán lượng tử: Mục 1.2 đến 1.6, 2.2, 4.2, 4.4, 5.2, 5.3 và 7.2, và Chương 8.
- Lộ trình tới D24 Độ phức tạp mạch và chứng minh: Mục 1.2 đến 1.6, 2.2, 3.2, 3.3, 3.6, 4.2 đến 4.4, 4.8, 5.2 và 5.3. Tiếp theo là Chương 6 và Mục 9.4 đến 9.8.
- Lộ trình tới D16 Giả ngẫu nhiên: Mục 1.2 đến 1.6, 2.2, 3.2, 3.3, 5.2, 5.3, 5.6 đến 5.9, 6.2 và 6.3. Tiếp theo là Mục 11.2 đến 11.9 và 12.2 đến 12.4.
- Lộ trình tới A22 Bài toán thỏa mãn ràng buộc: Mục 1.2, 5.7, 5.8, 6.2, 11.2 đến 11.9, 12.2, 12.3, 12.5, 12.8 và 12.9.
- Một khóa học một học kỳ: Mục 1.2 đến 1.6, 2.2, 2.4, 3.2 đến 3.6, 3.8, 4.2 đến 4.4, 4.8 và 5.2 đến 5.5. Tiếp theo là Mục 6.2, 6.4, 6.5, 7.1 đến 7.4, 10.2, 10.6 và 10.7.
