---
title: "Ghi chú"
source: content/F13-proof-theory/08-fragments/notes.md
source_hash: "8bfdfe65"
translator: agent
reviewed_by: ""
---

## Lịch sử

C. Ryll-Nardzewski chứng minh năm 1952 rằng số học Peano không có danh sách tiên đề hữu hạn nào [@ryllnardzewski1952]. Chứng minh của ông dùng các mô hình, còn chứng minh trong @sec:frag-consistency dùng tính phi mâu thuẫn. Về sau D. Leivant chỉ ra rằng không thể thay phép quy nạp cho $\Pi_n$ ngay cả bằng tất cả các câu $\Pi_{n + 1}$ đúng gộp lại [@leivant1983].

C. Parsons so sánh phép thu thập với phép quy nạp trong một bài nói chuyện năm 1968 [@parsons1970]. Bài báo năm 1972 nói về các tiên đề và các quy tắc quy nạp có số các lượng từ cho trước [@parsons1972]. G. Mints tìm ra định lý của @sec:frag-parsons một cách độc lập và đọc các chương trình từ các chứng minh [@mints1972]. G. Takeuti chứng minh định lý ấy trong cuốn sách của mình bằng các số thứ tự của Gentzen [@takeuti1987]. Parsons dùng phép diễn giải của Gödel trong Chương 7: với quy nạp $\Sigma_1$, các hạng thức chỉ cần hàm đệ quy nguyên thủy (recursor) $R_\mathbb{N}$. W. Sieg nghiên cứu các mảnh của số học bằng một phương pháp chung cho các dãy suy diễn [@sieg1985]. Chứng minh ở đây đi theo S. R. Buss, người đã dùng các hàm nhân chứng trước hết cho số học với các lượng từ bị chặn.

J. Paris và L. Kirby nghiên cứu phép thu thập bằng các mô hình [@pariskirby1978]. H. Lessan chứng minh một cách độc lập, trong luận án của mình cùng năm ấy, rằng $\mathsf{I}\Sigma_n$ không chứng minh phép thu thập cho $\Sigma_{n + 1}$. Trước đó Parsons đã chỉ ra rằng $\mathsf{B}\Sigma_{n + 1}$ yếu hơn $\mathsf{I}\Sigma_{n + 1}$. Ai là người đầu tiên chứng minh @thm:frag-paris-friedman? Nhiều tài liệu nêu tên J. Paris và H. Friedman, và ta giữ tên gọi này. Bài tổng quan của Buss ghi định lý này là của Parsons năm 1970, với một chứng minh về sau của Paris và Kirby. Ta chưa thấy một chứng minh nào của Friedman được in ra.

*Những gì ta đã đọc.* Ta đã đọc nguyên bản bài tổng quan của Buss [@buss1998fragments], trong bản ở trang web của tác giả, và phần tóm tắt của bài báo của Leivant. Với mọi công trình khác của mục này, ta đã kiểm tra dữ liệu thư mục ngày 28 tháng 12 năm 2026, nhưng không mở được chúng. Những gì ta nói về các công trình ấy dựa theo bài tổng quan của Buss, còn đối với Ryll-Nardzewski và Sieg thì dựa theo hiểu biết chung. Hai kết quả được phát biểu không kèm chứng minh: @thm:frag-paris-friedman, và nửa thứ nhất của @thm:frag-strict. Cách phát biểu của cả hai phù hợp với bài tổng quan. Kết quả thứ nhất chỉ được dùng cho nửa thứ hai của @thm:frag-strict, trong một câu hỏi tự kiểm tra và trong một bài tập.

## Các quy ước khác

Một số cuốn sách viết $\mathsf{I}\Delta_0$ cho $\mathsf{I}\Sigma_0$ của ta. Một số cuốn sách đưa vào $\Sigma_n$ mọi công thức tương đương, trong lý thuyết đang xét, với một công thức có dạng của ta. Các lớp của ta đi theo dạng của công thức, nên một chương trình quyết định được chúng. Phần lớn các cuốn sách bắt đầu với một danh sách tiên đề cơ bản mạnh hơn, chẳng hạn có các luật của thứ tự. Điều này không tạo ra sự khác nhau nào, vì $\mathsf{I}\Sigma_0$ chứng minh chúng.

Tên $\mathsf{PRA}$ cũng được dùng cho một lý thuyết không có lượng từ. Theo định lý Herbrand, lý thuyết ấy chứng minh cùng các công thức không có lượng từ như lý thuyết của ta.

## Đi tiếp từ đây

Chương 9 đi xuống dưới $\mathsf{I}\Sigma_1$, đến phép quy nạp chỉ cho các công thức bị chặn. Ở đó $2^x$ không còn toàn phần, và phương pháp nhân chứng cho ta các chương trình chạy trong thời gian đa thức. Chương 10 thêm các tập hợp số. Lý thuyết $\mathsf{RCA}_0$ của chương ấy chứng minh cùng các câu số học như $\mathsf{I}\Sigma_1$, và do đó kết quả từng phần của @sec:frag-outlook cũng bao gồm nhiều phần của giải tích.

## Sách khác

Bài tổng quan của Buss [@buss1998fragments] chứng minh các định lý chính của chương này trong ít trang. Cuốn sách của P. Hájek và P. Pudlák [@hajekpudlak1993] là tài liệu chuẩn về các mảnh của số học, với cả chứng minh lẫn mô hình. R. Kaye [@kaye1991] trình bày phép thu thập và các công thức chân lý từ phía các mô hình. W. W. Tait [@tait1981] lập luận ủng hộ luận đề nói rằng toán học hữu hạn luận là toán học của $\mathsf{PRA}$.
