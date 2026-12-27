---
title: "Ghi chú"
source: content/F8-model-theory/08-omitting-types/notes.md
source_hash: "11a61461"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1959, Ryll-Nardzewski chứng minh rằng một lý thuyết đầy đủ trong một ngôn ngữ đếm được là $\aleph_0$-phạm trù khi và chỉ khi với mỗi số biến, chỉ có hữu hạn công thức, sai khác tương đương [@ryllnardzewski1959]. Engeler và Svenonius tìm ra định lý này trong cùng năm, một cách độc lập [@engeler1959; @svenonius1959]. Vaught kể lại câu chuyện này trong bài báo năm 1961 của ông, và nói thêm rằng Ehrenfeucht đã làm cho chứng minh đơn giản hơn [@vaught1961].

Cũng trong bài báo ấy, Vaught trình bày định lý bỏ qua kiểu cho đếm được kiểu. Vaught ghi công định lý này cho Ehrenfeucht, và mô tả chứng minh như một biến đổi của chứng minh định lý đầy đủ do Henkin đưa ra. Bài báo cũng định nghĩa các mô hình đếm được thuần nhất, phổ dụng và bão hòa, và chứng minh rằng không lý thuyết đầy đủ nào có đúng hai mô hình đếm được. Mục cuối của bài báo xuất phát từ một câu hỏi mà Raphael Robinson nêu ra năm 1957. Mục ấy đưa ra lý thuyết của Ehrenfeucht có ba mô hình đếm được, và các lý thuyết có đúng $n$ mô hình đếm được.

Năm 1970, Morley chứng minh rằng số các mô hình đếm được nhiều nhất là $\aleph_1$ hoặc bằng đúng $2^{\aleph_0}$ [@morley1970]. Shelah, Harrington và Makkai chứng minh giả thuyết Vaught cho các lý thuyết $\omega$-ổn định năm 1984 [@harringtonmakkaishelah1984].

MacDowell và Specker công bố định lý về mở rộng về cuối năm 1961, trong cùng tập sách với bài báo của Vaught [@macdowellspecker1961]. Bài báo dài của Gaifman về các mô hình và các kiểu của $\mathsf{PA}$ đi xa hơn nhiều [@gaifman1976].

## Tình trạng của giả thuyết Vaught

Vào cuối năm 2026, có ba bản thảo tuyên bố rằng giả thuyết Vaught là sai. Chưa bản thảo nào được bình duyệt, và ta chỉ đọc phần tóm tắt cùng các phát biểu in kèm theo, vào ngày 27 tháng 12 năm 2026.

1. Ngày 10 tháng 10 năm 2026, Ackerman, Freer và Knight tuyên bố có một câu của logic vô hạn $L_{\omega_1, \omega}$ có đúng $\aleph_1$ mô hình đếm được và không có tập hoàn hảo nào gồm các mô hình đếm được không đẳng cấu. Các tác giả nói rằng một trợ lý chứng minh, Lean, đã kiểm tra chứng minh này [@ackermanfreerknight2026b].
2. Baldwin, Conant, Freitag, Harrison-Trainor và Terry, trong phiên bản 2 ngày 14 tháng 12 năm 2026, tuyên bố rằng một phản ví dụ trong logic vô hạn chuyển được sang logic bậc nhất. Cùng với công trình của Ackerman, Freer và Knight, khi đó giả thuyết sẽ không đúng với các lý thuyết bậc nhất. Các tác giả nói rằng AI đã viết một số phần của văn bản [@baldwinconantfreitag2026].
3. Ngày 15 tháng 12 năm 2026, Ackerman, Freer và Knight tuyên bố có một phản ví dụ ngắn trong logic bậc nhất: một lý thuyết đồ thị đầy đủ, nhỏ, quyết định được, có đúng $\aleph_1$ mô hình đếm được và không có tập hoàn hảo khác rỗng nào gồm các mô hình đếm được đôi một không đẳng cấu. Các tác giả nói rằng một chứng minh bằng Lean cho kết quả này đã được kiểm tra bằng công cụ Comparator, và rằng AI đã viết phần lớn văn bản [@ackermanfreerknight2026].

Các mô hình đếm được của một ngôn ngữ cố định có thể được mã hóa bằng các số thực, và khi đó một tập hoàn hảo các mô hình là một tập mã đóng, khác rỗng, không có điểm cô lập. Dạng mạnh hơn của giả thuyết nói rằng: nếu số mô hình đếm được của $T$, sai khác một đẳng cấu, là không đếm được, thì $T$ có một tập hoàn hảo gồm các mô hình đếm được đôi một không đẳng cấu. Một tập như vậy có $2^{\aleph_0}$ phần tử. Dạng này không phụ thuộc vào giả thuyết continuum, và các tuyên bố trên, nếu đúng, bác bỏ dạng này. Dạng trong Mục 8.8 thì khác. Nếu giả thuyết continuum đúng, thì $\aleph_1 = 2^{\aleph_0}$, và một lý thuyết có $\aleph_1$ mô hình đếm được phù hợp với dạng ấy. Một lý thuyết như vậy chỉ bác bỏ dạng ấy nếu giả thuyết continuum không đúng.

## Đi tiếp từ đây

Chương 9 dựng các cấu trúc $\aleph_0$-phạm trù, chẳng hạn đồ thị ngẫu nhiên, như là giới hạn của các cấu trúc hữu hạn. Chương 10 định nghĩa hạng Morley và các lý thuyết $\omega$-ổn định. Chương 11 chứng minh định lý Morley về tính phạm trù ở các cỡ không đếm được, và dùng các mô hình nguyên tố trên các tập, theo tinh thần của Mục 8.4.

## Sách khác

- Chương “Realizing and omitting types” [@marker2002, Chương 4].
- Chương “Countable models” [@tentziegler2012, Chương 4].
- Một giáo trình về các mô hình của $\mathsf{PA}$ [@kaye1991].
