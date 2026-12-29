---
title: "Ghi chú"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/notes.md
source_hash: "436b6afc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Theo [@hottbook2013, Chapter 8, Notes], Shulman đưa ra phép tính $\pi_1(S^1)$ theo cách của lý thuyết đồng luân. Về sau Licata tìm ra chứng minh bằng mã hóa và giải mã, và tìm ra phương pháp mã hóa và giải mã. Cũng phần ghi chú đó nói rằng chứng minh đầu tiên đi theo một lập luận cổ điển. Việc phân tích chứng minh ấy trong lý thuyết kiểu dẫn tới phương pháp mã hóa và giải mã. Trong chương này, chứng minh đầu tiên ấy là chứng minh thứ hai của @thm:scir-loops, đi qua không gian toàn phần co rút được của @prop:scir-cover-contractible. Licata và Shulman ghi rằng nó có từ một bài viết vào tháng 4 năm 2011 trên blog homotopytypetheory.org [@licatashulman2013].

Licata và Shulman công bố chứng minh bằng mã hóa và giải mã cùng với một bản hình thức hóa trong Agda [@licatashulman2013]. Bài báo của họ cũng cho biết rằng Hou (Favonia), Kapulkin, Angiuli và Licata đã dùng phương pháp này cho một bó gồm $n$ đường tròn. Đó là trường hợp $A \equiv \mathrm{Fin}(n)$ của @thm:scir-bouquet. Bài tập 8.2 của [@hottbook2013] yêu cầu chứng minh rằng $\Sigma A$ là một $1$-kiểu với một tập hợp $A$ có đẳng thức quyết định được. Bài tập đó gọi trường hợp không có đẳng thức quyết định được là một bài toán mở. Wärn cho biết rằng Brunerie đã hình thức hóa trường hợp có đẳng thức quyết định được vào năm 2012 [@warn2024, Section 5]. Kraus và Altenkirch đặt câu hỏi này vào khuôn khổ của các nhóm bậc cao tự do [@krausaltenkirch2018].

Lý thuyết kiểu lập phương của Coquand, Huber và Mörtberg làm cho các quy tắc của đường tròn tính được theo phán đoán [@coquandhubermortberg2018]. Cubical Agda đưa các quy tắc này vào một trợ lý chứng minh [@vezzosimortbergabel2021]. Trong một hệ thống như vậy, máy có thể tính số vòng quấn của một hạng thức đóng. Chúng tôi không chạy phép tính nào như vậy, nên không báo cáo phép tính nào.

## Đi tiếp từ đây

Chương 9 dựng phân thớ Hopf trên $S^2$ với thớ $S^1$. Cùng với các vòng của đường tròn từ chương này, nó cho $\pi_2(S^2) \simeq \mathbb{Z}$. Chương 10 chứng minh định lý Freudenthal, và từ đó suy ra $\pi_n(S^n) \simeq \mathbb{Z}$ với $n \ge 1$. Phương pháp mã hóa và giải mã của chương này xuất hiện trong cả hai chứng minh, mỗi lần với một họ mã được định nghĩa bằng tính đơn trị.

Bó đường tròn của @sec:scir-bouquet nối với A3. Nhóm tự do của @def:pres-free-group là nhóm cơ bản của một bó đường tròn trên một kiểu có đẳng thức quyết định được, theo phần 3 của @thm:scir-bouquet. Trong G5, cùng nhóm đó xuất hiện như nhóm cơ bản của một tổng nêm các đường tròn, theo định lý van Kampen (@prop:svk-wedge).

## Sách khác

[@hottbook2013, Section 8.1] đưa ra bốn cách nhìn $\pi_1(S^1)$: chứng minh cổ điển, phủ phổ dụng trong lý thuyết kiểu, chứng minh bằng mã hóa và giải mã, và chứng minh theo lý thuyết đồng luân. Mục đó kết thúc với phủ phổ dụng xem như một hệ đồng nhất. Mục 8.7 của cuốn đó chứng minh một định lý van Kampen trong lý thuyết kiểu, và Mục 8.9 phát biểu phương pháp mã hóa và giải mã ở dạng tổng quát. Bản thảo của [@rijke2025] trên arXiv có một chương về phủ phổ dụng của đường tròn. Chương đó làm việc với dữ liệu hạ xuống và với một tính chất phổ dụng của các số nguyên, và kết thúc với nhóm cơ bản của đường tròn. [@bezemetal2021] dựng đường tròn như kiểu của các $\mathbb{Z}$-torsor và tính các vòng của nó mà không dùng kiểu quy nạp bậc cao nào.
