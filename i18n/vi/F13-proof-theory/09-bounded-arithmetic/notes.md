---
title: "Ghi chú"
source: content/F13-proof-theory/09-bounded-arithmetic/notes.md
source_hash: "a490b484"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1971, R. Parikh hỏi một chứng minh về sự tồn tại nói lên điều gì nếu vật tồn tại ấy quá lớn để có thể viết ra, và ông đã chứng minh @thm:barm-parikh [@parikh1971]. A. Cobham đã mô tả các hàm tính được trong thời gian đa thức bằng đệ quy theo các chữ số ngay từ năm 1965 [@cobham1965]. S. Cook kết hợp hai điều ấy: lý thuyết năm 1975 của ông có các đẳng thức giữa các hàm như vậy và một phép quy nạp theo các chữ số, và ông đã nối lý thuyết ấy với các chứng minh trong logic mệnh đề [@cook1975]. J. Paris và A. Wilkie nghiên cứu $\mathsf{I}\Delta_0$ và các mở rộng của lý thuyết này bằng các mô hình. Một trong các câu hỏi là có vô hạn số nguyên tố hay không [@pariswilkiewoods1988].

S. Buss định nghĩa các lý thuyết $\mathsf{S}^i_2$ và $\mathsf{T}^i_2$ trong luận án năm 1985 của mình, được in năm 1986 [@buss1985; @buss1986]. Ở đó ông chứng minh định lý nhân chứng cho mọi $i \ge 1$. Kết quả nói rằng $\mathsf{S}^{i + 1}_2$ và $\mathsf{T}^i_2$ chứng minh cùng các mệnh đề $\Sigma^b_{i + 1}$ là từ năm 1990 [@buss1990]. J. Krajíček, P. Pudlák và G. Takeuti tìm ra mối liên hệ với sự sụp đổ của hệ phân cấp [@krajicek1991], và Krajíček tìm ra mối liên hệ cho $\mathsf{S}^i_2$ và $\mathsf{T}^i_2$ [@krajicek1993].

*Những gì ta đã đọc.* Ta đã đọc nguyên bản bài tổng quan của Buss [@buss1998fragments], bài báo của ông về sự sụp đổ [@buss1995a] và bài báo năm 1993 của Krajíček. Với bài báo của Krajíček, Pudlák và Takeuti, ta đã đọc phần tóm tắt, không phải bài báo. Cách phát biểu phần 1 của @thm:barm-collapse lấy từ phần tóm tắt này, từ Mục 3.3.2 của bài tổng quan, và từ hai bài báo kia. Việc Cook dùng phép hợp giải mở rộng, và việc phép này tương đương với hệ Frege mở rộng, là lấy từ một bài tổng quan của Krajíček [@krajicek2019]. Với các công trình khác của mục này, ta đã kiểm tra dữ liệu thư mục ngày 28 tháng 12 năm 2026, và những gì ta nói về chúng dựa theo bài tổng quan của Buss và bài báo của ông về sự sụp đổ. Hai định lý @thm:barm-higher và @thm:barm-collapse được phát biểu không kèm chứng minh.

## Các quy ước khác

Các lý thuyết của ta có một ký hiệu cho mỗi hàm thuộc $\mathsf{FP}$, còn Buss có ít ký hiệu (@rem:barm-buss-language). S. Cook viết $\mathsf{PV}$ cho một lý thuyết có ký hiệu cho mọi hàm này, và một số cuốn sách viết $\mathsf{S}^1_2(\mathsf{PV})$ cho một lý thuyết giống như $\mathsf{S}^1_2$ của ta. Ta chỉ phát biểu rằng các tiên đề của ta trong $\mathsf{BFP}$ chứng minh được trong các lý thuyết của Buss, và ta đã không viết ra các chứng minh.

Trong đệ quy bị chặn của Cobham, cận là một điều kiện, còn đệ quy của ta cắt giá trị. Nhiều cuốn sách cho phép trong $\Sigma^b_i$ cả các lượng từ với cận $|t|$ ở bất kỳ chỗ nào, và nhiều lượng từ cùng một loại đứng cạnh nhau. Với $i \ge 1$, điều này không cho thêm tập nào mới. Hai tên $\Sigma^b_i$ và $\Sigma^p_i$ gần giống nhau, nhưng tên thứ nhất chỉ một lớp công thức, còn tên thứ hai chỉ một lớp tập.

## Đi tiếp từ đây

D14 trình bày hệ phân cấp đa thức và những gì đã biết về sự sụp đổ của nó. Cuốn sách dự kiến D24 nói về độ dài của các chứng minh trong logic mệnh đề, và các lý thuyết của chương này trở lại ở đó. Chương 10 của cuốn sách này đi theo hướng ngược lại. Chương ấy thêm các tập hợp số và hỏi các định lý của giải tích cần những tiên đề nào.

## Sách khác

Bài tổng quan của Buss [@buss1998fragments] là bước tiếp theo tốt nhất, với các chứng minh ngắn cho gần như mọi điều mà ta chỉ phát biểu. Cuốn sách của ông [@buss1986] có mọi chi tiết cho các lý thuyết ban đầu. J. Krajíček [@krajicek1995] trình bày các lý thuyết cùng với các chứng minh trong logic mệnh đề và các mạch. P. Hájek và P. Pudlák [@hajekpudlak1993] đặt số học bị chặn bên cạnh các mảnh mạnh hơn của Chương 8. S. Cook và P. Nguyen [@cooknguyen2010] dùng các lý thuyết với hai loại đối tượng là số và xâu, và trình bày nhiều lớp nằm dưới P theo cùng một cách.
