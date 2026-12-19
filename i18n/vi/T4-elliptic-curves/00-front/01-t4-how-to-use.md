---
title: Cách dùng cuốn sách này
source: content/T4-elliptic-curves/00-front/01-t4-how-to-use.md
source_hash: "137d95f0"
translator: agent
reviewed_by: ""
---

Diophantus tìm một số chính phương bằng một lập phương cộng với một số cho trước. Hãy lấy đường cong $y^2 = x^3 - 2$ và điểm $(3, 5)$ của nó, vì $25 = 27 - 2$. Tiếp tuyến tại $(3, 5)$ cắt đường cong thêm một lần nữa tại $(129/100, 383/1000)$, và ảnh phản xạ của nó $2(3,5) = (129/100, -383/1000)$ là một điểm hữu tỉ mới. Newton đã thấy hình học đằng sau điều này: một đường thẳng cắt một đường cong bậc ba tại ba điểm, nên hai điểm hữu tỉ cho một điểm thứ ba. Cuốn sách này biến quy tắc đó thành một nhóm. Hãy lấy một đường cong bậc ba không kỳ dị với một điểm $O$ được chọn. Các điểm của nó có tọa độ trong một trường tạo thành một nhóm abel, với $O$ là phần tử đơn vị. Trên $\mathbb{Q}$ nhóm này hữu hạn sinh, và đó là định lý Mordell, cột mốc của cuốn sách. Trên một trường hữu hạn nhóm này hữu hạn, và cấp của nó gần với số phần tử của trường. Trên $\mathbb{C}$ nhóm này là một xuyến, xuyến mà N5 đã dựng từ một dàn. @fig:t4-chapter-graph cho thấy năm phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:t4-chapter-graph {fig=t4-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong năm phần, với tiêu đề rút gọn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Một mũi tên từ một phần tới một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Một phần cũng dùng mọi phần mà từ đó có một đường đi gồm các mũi tên tới nó, nên mỗi phần ở trên dùng mọi phần đứng trước nó.
:::

## Vì sao nên đọc

Đường cong eliptic nằm ở nơi ba con đường gặp nhau. Con đường thứ nhất lâu đời nhất: các nghiệm hữu tỉ của phương trình. Bài toán số đồng dư hỏi những số nguyên dương nào là diện tích của các tam giác vuông có cạnh hữu tỉ, và đó là một câu hỏi về các điểm hữu tỉ của $y^2 = x^3 - n^2x$. Con đường thứ hai là mật mã. Nhóm các điểm của một đường cong trên một trường hữu hạn có một bài toán lôgarit rời rạc, và trên một đường cong được chọn tốt, các tấn công tốt nhất đã biết cần thời gian mũ. Vì vậy nhiều phép trao đổi bí mật của điện thoại và trình duyệt của bạn tính toán với các điểm trên đường cong eliptic. Cũng các nhóm đó cho phương pháp phân tích thừa số của Lenstra. Con đường thứ ba là định lý lớn Fermat. Frey gắn một đường cong với một nghiệm của $a^p + b^p = c^p$, và Ribet chứng minh rằng đường cong này không thể là modula. Wiles, cùng với Taylor, chứng minh rằng nó phải là modula, nên nghiệm đó không thể tồn tại. Cuốn sách kết thúc với định lý này và với giả thuyết Birch và Swinnerton-Dyer, một trong các Bài toán Thiên niên kỷ.

Khi đọc xong cuốn sách, bạn có thể:

- cộng các điểm trên một đường cong bậc ba bằng quy tắc dây cung và tiếp tuyến trên $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$ và $\mathbb{F}_p$, và chứng minh rằng quy tắc đó cho một nhóm;
- đưa một đường cong bậc ba có một điểm hữu tỉ về dạng Weierstrass, và tính biệt thức và bất biến j của nó;
- tìm mọi điểm hữu tỉ có cấp hữu hạn trên một đường cong có hệ số nguyên, bằng định lý Nagell-Lutz và bằng phép rút gọn modulo các số nguyên tố;
- chứng minh định lý Mordell cho các đường cong có một điểm hữu tỉ cấp 2, bằng độ cao và phương pháp xuống thang;
- tính hạng của $y^2 = x^3 - n^2x$ với $n$ nhỏ bằng phương pháp xuống thang bậc 2, và nói phương pháp đó có thể thất bại ở đâu;
- đếm các điểm của một đường cong trên $\mathbb{F}_p$, chứng minh chặn Hasse, và dùng nó để tìm cấp của một điểm;
- chạy Diffie-Hellman trên đường cong eliptic và phương pháp phân tích thừa số của Lenstra, và giải thích vì sao các tấn công tốt nhất đã biết lên lôgarit rời rạc của một đường cong cần thời gian mũ;
- chuyển qua lại giữa một dàn trong $\mathbb{C}$ và một đường cong $y^2 = 4x^3 - g_2x - g_3$, và đọc ra các điểm có cấp hữu hạn của đường cong từ dàn;
- tính các đẳng giống có bậc nhỏ bằng các công thức Vélu, và tính cặp ghép Weil trên các ví dụ nhỏ;
- liệt kê các bất biến j của các đường cong trên $\mathbb{Q}$ có phép nhân phức, mỗi bất biến ứng với một vành order có số lớp bằng một;
- quyết định một số $n < 1000$ có là số đồng dư hay không bằng tiêu chuẩn Tunnell, và nói tiêu chuẩn đó phụ thuộc vào điều gì;
- phát biểu giả thuyết Birch và Swinnerton-Dyer và định lý modula, kiểm tra cả hai trên đường cong có chuẩn dẫn 37, và theo dõi dàn ý của chứng minh định lý lớn Fermat.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong T1 Lý thuyết số sơ cấp, A5 Lý thuyết Galois và N5 Giải tích phức. Nó cũng dành cho những người lớn tự học. Đây là cuốn sách lý thuyết số của năm thứ ba. T10 Đa tạp abel, T12 Biểu diễn Galois, T16 Số học của đường cong eliptic và C9 Mật mã học bắt đầu từ cuốn sách này.

Bạn cần các Chương 1 đến 4 và 6 đến 9 của T1: đồng dư, căn nguyên thủy, thặng dư bậc hai và luật thuận nghịch, và các phương trình Diophantus của Chương 9, chương quan trọng nhất. Chương đó tìm các điểm hữu tỉ của một đường tròn bằng một đường thẳng qua một điểm, và chứng minh bằng phương pháp xuống thang rằng $x^4 + y^4 = z^2$ không có nghiệm nguyên dương. Cả hai ý tưởng đều trở lại trong bốn chương đầu của cuốn sách này. Chương 3 cũng dùng định giá $p$-adic của T1, Mục 10.2, và Chương 7 dùng các phương pháp phân tích thừa số của T1, Chương 11.

Bạn cần phần cốt lõi của A5, các Chương 1, 2, 4 và 6, và các Chương 5, 7, 10 và 12 của nó. Các chương này gồm các mở rộng trường và bậc của chúng, trường phân rã, định lý cơ bản của lý thuyết Galois, các trường hữu hạn và tự đẳng cấu Frobenius của chúng, biệt thức của một đa thức, và giới hạn ngược. Chương 4 của cuốn sách này cũng dùng các mở rộng Kummer của A5, Chương 8. Chương 1 cũng dùng bao đóng đại số và định lý Lüroth của A5, Chương 11. Từ A3 bạn cần định lý cấu trúc của nhóm abel hữu hạn sinh, A3, Chương 8.

Bạn cần phần cốt lõi của N5, các Chương 1 đến 6, và các Chương 11 đến 13 của nó. Bạn cũng cần N5, Mục 8.6 và các Mục 9.1 và 9.2, mà N5, Chương 12 và 13 dùng đến. Chương 13 của N5 đã dựng dàn chu kỳ, hàm Weierstrass $\wp$ và phương trình vi phân của nó, đường cong eliptic trên $\mathbb{C}$ và bất biến j của một dàn. Chương 8 của cuốn sách này bắt đầu từ đó. Chương 6 và 12 dùng hàm zeta Riemann và tích Euler của nó từ N5, Chương 12.

Bao đóng các kiến thức cần có của cuốn sách này còn gồm A1 đến A4, F1, N1 đến N3, và các cuốn sách phổ thông. Hãy làm bài kiểm tra @sec:t4-are-you-ready trước. Nó mất khoảng 45 phút. Mỗi đáp án nêu tên mục của T1, A3, A5 hoặc N5 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một đường cong mà bạn tính toán được bằng tay, rồi đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước được đánh số, và chứng minh đi theo kế hoạch đó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Một số mục đưa ra một thuật toán, với một chương trình bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/T4` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần các công cụ của các sách sau đại học. Định lý Mazur về phần xoắn của các đường cong trên $\mathbb{Q}$, định lý modula và định lý Tunnell nằm trong số đó. Văn bản đánh dấu từng định lý như vậy, nói nơi tìm chứng minh của nó, và kiểm tra nó trên các ví dụ.

Cuốn sách này không có khung nào chứa mã Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Nhiều định nghĩa của cuốn sách này được viết bằng Lean trong thư viện của bộ sách, và mỗi chương có một bài tập trong Lean. F1, Chương 12 dạy cách đọc Lean. Thư viện Lean Mathlib có các phương trình Weierstrass, các bất biến của chúng và nhóm các điểm. Nó chưa có chặn Hasse, định lý Nagell-Lutz hay định lý Mordell trên $\mathbb{Q}$, nên các định lý này chưa có chứng minh trong Lean.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Bốn đường cong trở lại trong mọi chương.

- Trên $y^2 = x^3 - 2$, điểm $(3, 5)$ có cấp vô hạn, và $2(3, 5) = (129/100, -383/1000)$.
- Trên $y^2 = x^3 + 1$, các điểm hữu tỉ là $O$, $(-1, 0)$, $(0, \pm 1)$ và $(2, \pm 3)$. Chúng tạo thành một nhóm cyclic cấp 6.
- Trên $y^2 = x^3 - x$, các điểm hữu tỉ là $O$, $(0, 0)$ và $(\pm 1, 0)$. Việc không có điểm nào khác nói rằng 1 không phải là số đồng dư.
- Trên $y^2 + y = x^3 - x$, đường cong có chuẩn dẫn 37, điểm $(0, 0)$ sinh ra mọi điểm hữu tỉ. Các bội $2P$ đến $6P$ của nó, với $P = (0, 0)$, là $(1, 0)$, $(-1, -1)$, $(2, -3)$, $(1/4, -5/8)$ và $(6, 14)$.

Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong các đường cong đó.

Hãy vẽ mọi luật nhóm. Trên $\mathbb{R}$, hãy vẽ đường cong, đường thẳng qua hai điểm, và điểm thứ ba của nó trên đường cong. Trên $\mathbb{F}_p$, hãy vẽ các điểm thành các chấm trong một lưới $p$ nhân $p$, và đường thẳng qua hai trong số chúng được cuộn lại modulo $p$. Đường cong $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$ có 9 điểm, và nhóm của nó là nhóm cyclic cấp 9. Nó đủ nhỏ để vẽ toàn bộ.

Hãy chạy chương trình của chương sau khi bạn đã làm một trường hợp nhỏ bằng tay. Máy tính giúp với độ cao, với việc đếm điểm trên các trường lớn và với việc phân tích thừa số. Chẳng hạn, phương pháp của Lenstra tìm ra thừa số 599 của $455\,839 = 599 \cdot 761$ trên đường cong $y^2 = x^3 + 5x - 5$ với điểm $(1, 1)$.

## Ký hiệu

$K$ là một trường và $\overline{K}$ là một bao đóng đại số của $K$, như trong A5. $\mathbb{P}^2(K)$ là mặt phẳng xạ ảnh trên $K$, và $[x : y : z]$ là một điểm của nó trong tọa độ thuần nhất, như trong A1. $O = [0 : 1 : 0]$ là điểm ở vô cực của một đường cong ở dạng Weierstrass. $E$ là một đường cong eliptic và $E(K)$ là nhóm các điểm của nó có tọa độ trong $K$, cùng với $O$. $P + Q$ là tổng của hai điểm trong nhóm này, và $P * Q$ là điểm thứ ba của đường thẳng qua $P$ và $Q$. $nP$ là tổng của $n$ bản sao của $P$.

Một phương trình Weierstrass là $y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6$; không có $a_5$. $b_2, b_4, b_6, b_8, c_4, c_6$ là các đại lượng mà Chương 2 dựng từ các $a_i$. $\Delta$ là biệt thức của phương trình, và $j = c_4^3/\Delta$ là bất biến j của nó. Với $y^2 = f(x)$, $\Delta = 16\,\Delta(f)$, trong đó $\Delta(f)$ là biệt thức của A5. $\psi_n$ và $\varphi_n$ là các đa thức phân chia của Chương 3. $E[n]$ là nhóm các điểm $P$ với $nP = O$, và $E(\mathbb{Q})_{\mathrm{tors}}$ là nhóm con các điểm có cấp hữu hạn. $r$ là hạng của $E(\mathbb{Q})$. $H$ là độ cao của một số hữu tỉ hay một điểm và $h = \log H$, và $\hat h$ là độ cao chính tắc.

Trên một trường hữu hạn, $a_p = p + 1 - \#E(\mathbb{F}_p)$ là vết của Frobenius, và $\varphi$ là tự đồng cấu Frobenius $(x, y) \mapsto (x^p, y^p)$. Ở những chỗ khác, $\varphi$ là một đẳng giống bất kỳ, $\deg \varphi$ là bậc của nó và $\hat\varphi$ là đẳng giống đối ngẫu của nó. $\operatorname{End}(E)$ là vành các tự đồng cấu của $E$. $e_n$ là cặp ghép Weil trên $E[n]$, và $T_\ell(E)$ là môđun Tate tại một số nguyên tố $\ell$. $h(D)$ là số lớp của một biệt thức $D$. $N$ là chuẩn dẫn của một đường cong trên $\mathbb{Q}$, và $L(E, s)$ là hàm L của nó. Chữ cái Kirin Ш chỉ nhóm Tate-Shafarevich.

Trong cuốn sách này, $h$ là một độ cao, không phải bước của một phương pháp số, và $h(D)$ trong Chương 10 là số lớp của một biệt thức $D$. $\varphi$ là một ánh xạ giữa các đường cong, không phải hàm Euler, và $N$ là một chuẩn dẫn, không phải một không gian không hay một chuẩn. Một tham chiếu như “T1, Mục 9.3” chỉ tới một mục của T1.

## Năm phần

Phần I, các Chương 1 và 2, đưa ra các đường cong và nhóm của chúng. Phần này có mặt phẳng xạ ảnh, giao của đường thẳng với đường cong bậc ba, và các đường cong bậc ba kỳ dị và không kỳ dị. Sau đó là quy tắc dây cung và tiếp tuyến, chứng minh rằng quy tắc đó cho một nhóm, và các phương trình Weierstrass. Phần II, các Chương 3 đến 5, nói về các điểm hữu tỉ: các điểm có cấp hữu hạn và định lý Nagell-Lutz, độ cao và định lý Mordell, và hạng bằng phương pháp xuống thang bậc 2. Phần III, các Chương 6 và 7, đếm các điểm trên trường hữu hạn, đưa ra chặn Hasse, mà Mục 9.4 hoàn tất chứng minh, và dùng các nhóm đó cho mật mã và cho phân tích thừa số. Phần IV, các Chương 8 đến 10, chuyển sang $\mathbb{C}$: đường cong như một xuyến phức, đẳng giống và tự đồng cấu, và một cái nhìn đầu tiên về phép nhân phức. Phần V, các Chương 11 và 12, bàn về hai bài toán nổi tiếng. Đó là các số đồng dư cùng định lý Tunnell, và giả thuyết Birch và Swinnerton-Dyer cùng tính modula và định lý lớn Fermat.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách sau.

- Phần cốt lõi, cho mọi người đọc: các Chương 1 đến 4.
- Lộ trình tới các điểm hữu tỉ: phần cốt lõi, rồi các Chương 5, 6, 8, 11 và 12.
- Lộ trình tới mật mã và tính toán (C9): các Chương 1 đến 4 và 6 đến 9.
- Lộ trình tới phép nhân phức và dạng modula (T12 và T16): phần cốt lõi, rồi các Chương 5, 6, 8, 9, 10 và 12.
- Một khóa học một học kỳ: các Chương 1 đến 7, với Chương 11 làm một đề tài. Mục 9.4 hoàn tất chứng minh chặn Hasse.
