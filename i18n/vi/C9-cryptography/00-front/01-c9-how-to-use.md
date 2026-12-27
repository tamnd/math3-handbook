---
title: "Cách dùng cuốn sách này"
source: content/C9-cryptography/00-front/01-c9-how-to-use.md
source_hash: "39a4db4c"
translator: agent
reviewed_by: ""
---

Alice và Bob công khai thống nhất với nhau số nguyên tố 2039 và số 4. Alice chọn bí mật 123 và gửi $4^{123} \equiv 572$. Bob chọn bí mật 456 và gửi $4^{456} \equiv 1777$. Alice nâng 1777 lên lũy thừa 123, Bob nâng 572 lên lũy thừa 456, và cả hai cùng được 348. Eve nghe được 2039, 4, 572 và 1777. Cô ấy có tìm được 348 không? Với các số cỡ này, một chương trình ngắn tìm ra ngay. Với một số nguyên tố 2048 bit thì chưa ai biết cách nào, và cũng chưa ai chứng minh được rằng không có cách nào. Vậy nói rằng cuộc trao đổi này an toàn có nghĩa là gì? T1 và T4 đã dạy cách tính một cuộc trao đổi như vậy. Cuốn sách này hỏi có thể chứng minh được gì về một kẻ tấn công cũng biết tính toán. Với mỗi phương pháp, nó cho ba thứ: một định nghĩa về những gì kẻ tấn công được làm, một giả thiết, và một chứng minh rằng ai phá được phương pháp thì cũng phá được giả thiết. @fig:c9-chapter-graph cho thấy mười một chương của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:c9-chapter-graph {fig=c9-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này trong bốn phần, với tên rút gọn. Các hộp của mỗi phần có cùng một màu. Một mũi tên liền nét từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên liền nét đến nó. Một mũi tên đứt nét nói rằng chỉ một mục cần dùng đến chương kia, hoặc chỉ một mục được dùng, và số của mục đó đứng cạnh mũi tên. Các Mục 8.7 và 9.8 và đoạn về EdDSA trong Mục 8.6 dùng Chương 7. Chương 10 dùng các Mục 4.3 và 5.1, và phần tấn công vào số dùng một lần của nó dùng Mục 8.6.
:::

## Vì sao nên đọc

Mỗi trang web, mỗi lần thanh toán và mỗi tin nhắn trên điện thoại đều dựa vào một vài phương pháp của mật mã học. Trong phần lớn lịch sử, người ta tin một hệ mã cho đến khi có ai đó phá được nó. Môn học hiện đại làm theo cách khác. Trước hết nó định nghĩa sự an toàn bằng một trò chơi giữa một người thách đấu và một kẻ tấn công. Sau đó nó chứng minh rằng có thể biến một kẻ tấn công thắng trò chơi thành một chương trình giải một bài toán khó, chẳng hạn bài toán phân tích các số lớn ra thừa số. Chứng minh này không cho thấy bài toán là khó. Nó cho thấy sơ đồ ít nhất cũng vững như bài toán, nên người ta có thể nghiên cứu một bài toán gọn gàng thay cho nhiều sơ đồ.

Cuốn sách bắt đầu với khóa bí mật. Nó chỉ ra cách một khóa ngẫu nhiên ngắn trở thành một dãy đệm dài, một hệ mã và một bằng chứng cho biết ai đã viết một văn bản. Sau đó hai người chưa từng gặp nhau thống nhất được một khóa, bằng RSA, bằng các lũy thừa modulo một số nguyên tố, và bằng đường cong eliptic. Tiếp theo là chữ ký và chứng minh không tiết lộ tri thức. Một máy tính lượng tử lớn sẽ phá được các phương pháp của Phần II, và Phần IV trả lời bằng các dàn. Cột mốc của cuốn sách là sơ đồ mã hóa của Regev, dựng từ bài toán học với lỗi. Sự an toàn của nó dựa trên trường hợp xấu nhất của các bài toán về dàn. Chương cuối mô tả ba tiêu chuẩn của năm 2024. Hai trong số đó dựa trên các dàn, và tiêu chuẩn thứ ba chỉ dùng một hàm băm.

Khi học xong cuốn sách, bạn có thể:

- định nghĩa một trò chơi an toàn, chứng minh rằng đệm dùng một lần có độ mật hoàn hảo và khóa của nó không thể ngắn hơn, và viết một chứng minh bằng quy dẫn cùng với độ hao hụt của nó;
- nói một hàm một chiều là gì, chứng minh định lý Goldreich-Levin, và dựng các bộ sinh, các hàm và các hoán vị mà không kẻ tấn công hiệu quả nào phân biệt được với các đối tượng ngẫu nhiên;
- chứng minh rằng chế độ bộ đếm an toàn trước tấn công bản rõ chọn trước, giải thích từng bước của AES, và phá một sơ đồ có trả lời về lỗi độn;
- dựng các mã xác thực thông điệp từ các hàm và từ các đa thức, chứng minh định lý Merkle-Damgård, và kết hợp mã hóa với xác thực;
- liệt kê những cách mà RSA sách giáo khoa thất bại, chứng minh định lý Wiener, và chứng minh rằng một dạng có độn hoặc có băm là an toàn trong mô hình tiên tri ngẫu nhiên;
- so sánh ba bài toán Diffie-Hellman, chứng minh rằng ElGamal an toàn dưới giả thiết của bài toán quyết định, và chứng minh cận dưới cho các thuật toán tổng quát;
- chọn một đường cong eliptic an toàn, phá một đường cong dị thường và một đường cong có bậc nhúng nhỏ, và dựng từ một cặp ghép một phép mã hóa dùng tên làm khóa;
- định nghĩa chữ ký số, chứng minh sự an toàn của chữ ký Lamport, chữ ký băm toàn miền và chữ ký Schnorr, và giải thích cuộc trao đổi mở đầu một kết nối web;
- viết một chứng minh không tiết lộ tri thức cùng với bộ mô phỏng của nó, chứng minh rằng bài toán tô 3 màu có một chứng minh như vậy, và biến một cuộc đối thoại thành một chữ ký hoặc một chứng minh ngắn;
- chặn độ dài vectơ ngắn nhất của một dàn bằng định lý Minkowski, và chạy thuật toán LLL;
- chứng minh sự an toàn của sơ đồ Regev từ bài toán học với lỗi, và giải thích vì sao độ khó của bài toán này suy ra từ trường hợp xấu nhất của các bài toán về dàn;
- nhân bằng phép biến đổi lý thuyết số, và mô tả ba tiêu chuẩn hậu lượng tử của năm 2024 cùng các chứng minh đằng sau chúng.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ tư đại học đã học xong T4 Đường cong eliptic và P1 Xác suất. Bạn không cần đã học thuật toán hay độ phức tạp: Chương 1 định nghĩa thế nào là một kẻ tấn công hiệu quả. Nó cũng dành cho người lập trình và cho người lớn tự học. Bạn có thể học cùng bạn bè hay một lớp, tấn công các hệ mã đồ chơi của nhau và so sánh các con số.

Từ T4 bạn cần các Chương 1 đến 4 và 6 đến 9, và Mục 10.3 về số lớp. Các chương này có luật nhóm, hạt nhân của phép rút gọn, cận Hasse và cấu trúc của nhóm trên một trường hữu hạn. Chúng cũng có các đường cong siêu kỳ dị, lôgarit rời rạc trên một đường cong, ECDSA, các đẳng giống và cặp ghép Weil. Các Chương 7 và 8 dùng đến hầu hết những điều này. Các Chương 1 đến 6 không dùng đường cong, nhưng các Chương 4 và 6 dùng hai kết quả của T4, Mục 7.3, mà chứng minh của chúng đúng trong mọi nhóm cyclic hữu hạn.

Từ P1 bạn cần các Chương 1 đến 6, 10, 12 và 13. Các chương này có xác suất có điều kiện, tính độc lập, kỳ vọng, các phân phối thường gặp và các cận đuôi dạng mũ. Chúng cũng có khoảng cách biến phân toàn phần và các phương pháp mô phỏng.

Từ T1 bạn cần các Chương 1 và 2, các Mục 3.1, 3.2, 3.4, 3.5, 4.6 và 7.4, và Chương 11. Các phần này có số học modulo $n$, cấp và căn nguyên thủy, và tiêu chuẩn Euler. Chúng cũng có căn bậc hai modulo một số nguyên tố và modulo $n$, ký hiệu Jacobi, tiêu chuẩn Legendre cho phân số hội tụ, và các phép thử và phương pháp cho số nguyên tố và thừa số.

Bao đóng của cuốn sách này cũng chứa A1 đến A5, D1, F1, N1, N2, N3, N5 và các cuốn sách phổ thông. Từ A5 bạn cần trường hữu hạn và đa thức chia đường tròn, từ A4 cần vành thương, và từ A3 cần nhóm cyclic và các nhóm con của $\mathbb{Z}^n$. Từ A1 bạn cần quá trình Gram-Schmidt. Từ D1 bạn cần thời gian chạy và đồ thị, từ A2 cần biến đổi Fourier rời rạc, và từ N5 cần hàm theta. D12 Thuật toán, D5 Lý thuyết mã và N8 Giải tích Fourier không nằm trong bao đóng. Nhiều người đọc đã gặp chúng, và mỗi Chương 1, 3, 10 và 11 kết thúc bằng một mục liên kết đến một trong ba cuốn đó. Bạn có thể bỏ qua các mục liên kết này. Hãy làm bài kiểm tra @sec:c9-are-you-ready trước. Bài kiểm tra mất khoảng 45 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó. @sec:c9-recall liệt kê những gì cuốn sách nhắc lại từ các cuốn trước.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mở đầu, chẳng hạn làm sao một người lạ kiểm tra được ai đã viết một văn bản. Chương tính ra một câu trả lời trên một hệ nhỏ trước khi phát biểu một định lý.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Mỗi mục trình bày các định nghĩa, các định lý với chứng minh, và các ví dụ có lời giải. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước đánh số, và chứng minh đi theo kế hoạch đó.
5. Chương trình. Mỗi chương có một gói trong ngôn ngữ Go, trong thư mục `examples/C9` của mã nguồn cuốn sách, với các phép kiểm thử kiểm tra nó.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
8. Một bản tóm tắt.
9. Mười tám bài tập trên một thang bốn bậc, và hai mươi bài trong Chương 5 cũng như trong Chương 10. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần một lựa chọn phương pháp hoặc hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu. Một bài tập yêu cầu bạn tính toán bằng chương trình của chương, và một bài yêu cầu bạn viết một chứng minh bằng Lean. Mọi bài tập đều có lời giải hoặc gợi ý.

Một vài định lý được phát biểu mà không có chứng minh, vì chứng minh của chúng cần nhiều hơn những gì cuốn sách này chứa được. Định lý Coppersmith về các nghiệm nhỏ trong Chương 5, định lý Minkowski và bước lượng tử của định lý Regev trong Chương 10 nằm trong số đó. Cuốn sách đánh dấu mỗi định lý như vậy và nói có thể tìm chứng minh của nó ở đâu.

Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh, và F1, Chương 12 dạy cách đọc nó. Thư viện Mathlib của Lean có trường hữu hạn, ký hiệu Legendre và ký hiệu Jacobi, phân số hội tụ, nhóm của một đường cong eliptic, các dàn và định lý Minkowski. Nó không có hệ mã nào, không có trò chơi an toàn, không có chữ ký và không có bài toán học với lỗi. Vì vậy các bài tập Lean của cuốn sách này làm việc với phần đại số, phần đếm và các bất đẳng thức bên trong các chứng minh.

## Cách đọc

Các chứng minh bằng quy dẫn là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì, và vẽ hai người chơi cùng các thông điệp giữa họ. Hãy đặt ba câu hỏi cho mỗi chứng minh. Kẻ tấn công thấy gì? Bài toán khó đi vào ở đâu? Dọc đường hao hụt bao nhiêu? Sau khi đọc chứng minh, hãy gấp sách lại và viết lại nó bằng lời của bạn.

Cuốn sách giữ bốn quy tắc.

- Cùng một nhóm hệ nhỏ đi suốt cuốn sách, và một chương có dùng hệ nào thì gặp hệ đó trước khi gặp một định lý. Có năm hệ như vậy. Hai hệ đầu là một khóa RSA với môđun 1032247 và một nhóm có cấp 1019 modulo 2039. Các hệ còn lại là ba đường cong eliptic trên trường có 1019 phần tử, một dàn trong mặt phẳng, và một trường hợp nhỏ của sơ đồ Regev. @sec:c9-recall mô tả từng hệ.
- Một cuộc tấn công hoặc một phép tính đến trước mỗi định nghĩa. Trước một định nghĩa về sự an toàn, bạn thấy một sơ đồ không đạt định nghĩa đó, và sau một định lý là một phép kiểm tra trên một trong các hệ nhỏ.
- Mọi con số in trong sách đều được một chương trình Go tính lại, nên bạn cũng có thể tính lại nó.
- Mỗi chương có từ 8 đến 10 hình, mỗi hình được một chương trình trong thư mục `figs/C9` vẽ ra. Một chương trình vẽ hình cho thấy một sự kiện tính được thì kiểm tra sự kiện đó, chẳng hạn một số điểm, một xác suất hay một kích thước.

Bạn có thể kiểm tra một số con số của cuốn sách ngay bây giờ. Khóa RSA với $N = 1019 \cdot 1013 = 1032247$ và $e = 3$ đưa 2024 đến $2024^3 \bmod N = 461920$. Hai xâu chữ số 69235 và 95303 có các giá trị SHA-256 bắt đầu bằng cùng 32 bit. Đường cong $y^2 = x^3 + 5x + 33$ trên trường có 1019 phần tử có đúng 1019 điểm, và Chương 7 chỉ ra vì sao điều này là một thảm họa. Dàn gồm mọi tổ hợp nguyên của $(23, 14)$ và $(37, 23)$ chứa vectơ $(1, 3)$, và nó không có vectơ khác không nào ngắn hơn.

Các hệ nhỏ là để học. Một chương trình trong cuốn sách này cho thấy một ý tưởng. Nó không che giấu thời gian chạy của mình, các khóa của nó quá ngắn, và chưa ai rà soát để tìm lỗi trong nó. Đừng bảo vệ dữ liệu thật bằng nó, hay bằng bất kỳ hệ mã nào mà bạn tự viết theo một cuốn sách. Hãy dùng một thư viện do các chuyên gia bảo trì, chẳng hạn gói `crypto` của Go. Mỗi chương nêu tên phần của thư viện làm công việc của chương đó. Chỉ tấn công các hệ thống của chính bạn, hoặc các hệ thống mà chủ của chúng đã nhờ bạn tấn công.

## Ký hiệu

Tham số an toàn là $\lambda$, và một thuật toán hiệu quả chạy trong thời gian đa thức theo $\lambda$. T1 viết $\lambda_C(n)$ cho hàm Carmichael, và Chương 5 giữ chữ $C$, nên hai ký hiệu không lẫn vào nhau. Một kẻ tấn công là $\mathcal{A}$, một người thách đấu là $\mathcal{C}$ và một phép quy dẫn là $\mathcal{B}$. Lợi thế của $\mathcal{A}$ được viết là $\mathrm{Adv}$. Trong một trò chơi mà $\mathcal{A}$ đoán một bit $b$, lợi thế đó là $|\Pr[b' = b] - 1/2|$. Ta viết $x \leftarrow S$ cho một lựa chọn đều từ một tập hữu hạn $S$, và $x \leftarrow D$ cho một lựa chọn theo phân phối $D$. $\Pr$ là xác suất trên mọi lựa chọn ngẫu nhiên của một trò chơi, mà P1 viết là $\mathbb{P}$. Khoảng cách biến phân toàn phần của hai phân phối là $\Delta(X, Y)$, mà P1 viết là $d_{TV}$. Dấu $\oplus$ là tổng của các từ theo từng bit, tức phép xor, và $\|$ nối các từ.

Một sơ đồ mã hóa là một bộ ba $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$. Một cơ chế đóng gói khóa là $(\mathrm{Gen}, \mathrm{Encaps}, \mathrm{Decaps})$, một mã xác thực là $(\mathrm{Gen}, \mathrm{Mac}, \mathrm{Vrfy})$, và một sơ đồ chữ ký là $(\mathrm{Gen}, \mathrm{Sign}, \mathrm{Vrfy})$. Khóa bí mật là $sk$ và khóa công khai là $pk$. $H$ là một hàm băm hoặc một tiên tri ngẫu nhiên.

Trong Chương 5, $N = pq$ là một môđun RSA. Trong các Chương 6, 8 và 9, $\mathbb{G}$ là một nhóm có cấp nguyên tố $q$ với phần tử sinh $g$, viết theo lối nhân. Nhóm các điểm của một đường cong được viết theo lối cộng, như trong T4. Trong các Chương 10 và 11, $q$ là môđun và các vectơ là vectơ hàng. Chữ $n$ là số chiều trong Chương 10, và là bậc của $X^n + 1$ trong Chương 11. Các hàng của một ma trận cơ sở là các vectơ cơ sở. Một phân phối Gauss rời rạc có độ rộng $s$ có các trọng số $e^{-\pi \|x\|^2/s^2}$. Ở đây $\|x\|$ là độ dài của vectơ $x$, còn $\|$ giữa hai từ thì nối chúng. Với $s \ge 2$, độ lệch chuẩn trên $\mathbb{Z}$ gần với $s/\sqrt{2\pi}$. Lôgarit $\log_2$ được viết kèm cơ số, và $\log$ không kèm cơ số là lôgarit tự nhiên. Một tham chiếu như “T4, Định lý 6.9” chỉ đến một kết quả của T4.

## Bốn phần

Phần I, các Chương 1 đến 4, nói về khóa bí mật. Chương 1 định nghĩa sự an toàn bằng các trò chơi, chứng minh định lý Shannon về đệm dùng một lần, và giới thiệu các chứng minh bằng quy dẫn. Chương 2 bắt đầu từ các hàm một chiều và dựng các bộ sinh, các hàm và các hoán vị giả ngẫu nhiên, cho đến định lý Luby-Rackoff. Chương 3 mã hóa nhiều thông điệp bằng một khóa, giải thích AES và các chế độ của nó, và trình bày các cuộc tấn công đầu tiên vào các giao thức có thật. Chương 4 xét các mã xác thực, hàm băm, cây Merkle và mô hình tiên tri ngẫu nhiên, và ghép mã hóa với xác thực.

Phần II, các Chương 5 đến 7, nói về khóa công khai. Chương 5 định nghĩa mã hóa khóa công khai, chỉ ra RSA sách giáo khoa thất bại thế nào, và chứng minh sự an toàn của các dạng có độn và có băm. Chương 6 xét các bài toán Diffie-Hellman, phép mã hóa ElGamal và phép mã hóa Cramer-Shoup, và cận dưới cho các thuật toán tổng quát. Chương 7 chọn các đường cong eliptic, tấn công các đường cong yếu, và dùng cặp ghép để biến một cái tên thành một khóa công khai.

Phần III, các Chương 8 và 9, nói về chữ ký và chứng minh. Chương 8 dựng chữ ký từ hàm một chiều, từ RSA và từ lôgarit rời rạc, và giải thích các chứng chỉ. Chương 9 định nghĩa chứng minh không tiết lộ tri thức bằng một bộ mô phỏng, chứng minh rằng bài toán tô 3 màu có một chứng minh như vậy, và biến các cuộc đối thoại thành các chứng minh ngắn không cần đối thoại.

Phần IV, các Chương 10 và 11, nói về các dàn. Chương 10 chặn độ dài vectơ ngắn nhất của một dàn bằng định lý Minkowski, rút gọn các cơ sở bằng thuật toán LLL, và đi đến cột mốc, sơ đồ Regev cùng sự an toàn của nó. Chương 11 thêm cấu trúc của một vành, và mô tả các tiêu chuẩn ML-KEM, ML-DSA và SLH-DSA.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Chương trình của @fig:c9-chapter-graph kiểm tra rằng mỗi lộ trình chứa mọi chương và mọi mục mà nó dùng.

- Phần cốt lõi, cho mọi người đọc: các Chương 1 đến 4.
- Lộ trình khóa công khai: phần cốt lõi, rồi các Chương 5 và 6.
- Lộ trình đến đường cong: lộ trình khóa công khai, rồi Chương 7.
- Lộ trình đến chữ ký và chứng minh: lộ trình khóa công khai, rồi các Mục 8.1 đến 8.6 và 8.8, và các Mục 9.1 đến 9.7. Hãy bỏ qua đoạn về EdDSA trong Mục 8.6. Đoạn đó và Mục 8.7 dùng Chương 7, còn Mục 9.8 dùng các Chương 6 và 7.
- Lộ trình đến cột mốc: các Chương 1 và 2, các Mục 4.3 và 5.1, và Chương 10, không kể phần tấn công vào số dùng một lần trong Mục 10.3.
- Lộ trình đến các tiêu chuẩn hậu lượng tử: lộ trình đến chữ ký và chứng minh, rồi các Chương 10 và 11.
- Một khóa học một học kỳ: các Chương 1 đến 6, cùng các Mục 8.1 đến 8.6 và 8.8, không kể đoạn về EdDSA trong Mục 8.6.
