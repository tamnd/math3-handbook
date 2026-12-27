---
title: "Ghi chú"
source: content/F13-proof-theory/07-dialectica/notes.md
source_hash: "025cf8dc"
translator: agent
reviewed_by: ""
---

## Lịch sử

K. Gödel và G. Gentzen tìm ra phép dịch âm năm 1933, mỗi người đều không biết về người kia. Gentzen rút bài báo của mình khi ông nghe nói về bài của Gödel. A. Kolmogorov đã có một phép dịch tương tự ngay từ năm 1925, nhưng ít người biết đến nó. Các tiên đề của A. Heyting cho logic trực giác và số học trực giác có từ năm 1930.

S. C. Kleene công bố tính hiện thực hóa được năm 1945 [@kleene1945]. Ông muốn phát biểu chính xác ý sau: một khẳng định tồn tại theo nghĩa trực giác là một thông báo chưa đầy đủ, và một nhân chứng làm cho nó đầy đủ. Định lý nói rằng mọi định lý của $\mathsf{HA}$ đều hiện thực hóa được là của học trò ông, D. Nelson. Cũng bài báo ấy của Kleene có một biến thể đòi hỏi các chứng minh trong một số mệnh đề, gần với biến thể trong @exr:dial-disjunction-property. Dạng đòi hỏi thêm rằng chính công thức đúng, thường dùng ngày nay, do R. J. Grayson đưa ra đầu tiên. Đó là một biến thể của tính q-hiện thực hóa được của Kleene và Troelstra.

Gödel có phép diễn giải của mình từ lâu trước khi ông công bố nó. Ông nói về nó trong một bài giảng ở Yale năm 1941, và bài báo ra mắt năm 1958, trong một số của *Dialectica* nhân sinh nhật lần thứ 70 của P. Bernays [@godel1958]. S. Feferman đã viết về vị trí của nó trong sự nghiệp của Gödel [@feferman1998]. Trong những năm 1950, G. Kreisel đặt câu hỏi: khi đã chứng minh một định lý bằng những phương tiện hạn chế, ta biết thêm điều gì ngoài việc định lý ấy đúng? Phép diễn giải không phản ví dụ của ông có từ năm 1951 [@kreisel1951]. Tính hiện thực hóa được cải biên bắt nguồn từ bài báo năm 1959 của ông [@kreisel1959]. C. Spector mở rộng phép diễn giải của Gödel cho giải tích. Ông mất năm 1961, và bài báo ra mắt năm 1962 [@spector1962]. W. W. Tait chứng minh năm 1967 rằng các hạng thức của Hệ T có dạng chuẩn [@tait1967].

H. Friedman công bố phép dịch của mình năm 1978 [@friedman1978]. A. Dragalin tìm ra cùng ý tưởng ấy một cách độc lập. Từ những năm 1990, U. Kohlenbach và những người khác đã dùng các phép diễn giải để tìm ra các cận mới trong giải tích, dưới tên gọi *khai thác chứng minh* (proof mining) [@kohlenbach2008].

Ta không mở được các bài báo gốc của Kleene, Kreisel, Spector, Friedman và Gödel, và cũng không mở được phụ lục của Howard trong cuốn sách của Troelstra. Ta cũng chưa đọc chính các cuốn sách [@troelstra1973; @kohlenbach2008] và bài tổng quan [@avigadfeferman1998]. Các dữ liệu thư mục được kiểm tra ngày 27 tháng 12 năm 2026. Những gì ta nói về nội dung của tất cả các công trình này dựa theo các bài báo về sau có trích dẫn chúng. Về lịch sử của tính hiện thực hóa được, ta đã dùng các bài tổng quan của J. van Oosten và của J. R. Moschovakis. Các chứng minh trong chương này được viết ra đầy đủ và không phụ thuộc vào các công trình ấy. Hai kết quả mà ta chỉ thuật lại, @thm:dial-spector và cận của Howard trong @rem:dial-extensionality, không được dùng trong chứng minh nào. Ta đã kiểm tra cách phát biểu của kết quả thứ nhất trong luận án của T. Powell, và của kết quả thứ hai trong các bài báo của Kohlenbach về các phiếm hàm làm trội được.

## Các quy ước khác

Nhiều cuốn sách định nghĩa $\mathsf{HA}^\omega$ với các tổ tử (combinator) ở chỗ của $\lambda$, và thêm các đẳng thức giữa những hạng thức có kiểu cao hơn làm công thức. Một lý thuyết quyết định được các đẳng thức như vậy là lý thuyết *có tính nội hàm* (intensional), còn một lý thuyết có một quy tắc ngoại diên yếu là lý thuyết *có tính ngoại diên yếu* (weakly extensional). Ta chỉ có các đẳng thức giữa các số và đồng nhất các hạng thức chuyển đổi được cho nhau.

Phép dịch âm có nhiều dạng. Dạng của Kuroda đặt một phủ định kép ở trước công thức và một phủ định kép ngay sau mỗi $\forall$. Dạng của J. R. Shoenfield kết hợp phép dịch với phép diễn giải của Gödel thành một bước, chỉ với hai danh sách lượng từ cho mỗi công thức.

Khi phải gộp hai thách thức, ta cũng có thể giữ cả hai và chặn thách thức bằng một tập hữu hạn. Đây là biến thể của J. Diller và W. Nahm. Biến thể này không cần quyết định về $A_D$. Phép diễn giải *đơn điệu* (monotone) của Kohlenbach chỉ đòi hỏi một cận của nhân chứng và là công cụ chính của khai thác chứng minh.

V. de Paiva mô tả phép diễn giải như một cách dựng các phạm trù. Mathlib có cách dựng này dưới tên `CategoryTheory.Dial` trong tệp `CategoryTheory/Dialectica/Basic.lean`. Phần này của Mathlib không cho chứng minh của định lý nào trong chương này.

## Đi tiếp từ đây

Các câu hỏi ấy trở lại với những lý thuyết có sức mạnh khác. Trong Chương 8, phép quy nạp được hạn chế vào các công thức $\Sigma_1$, và khi đó phép diễn giải chỉ cần $R_{\mathbb{N}}$, đủ để tính mọi hàm đệ quy nguyên thủy theo nghĩa thông thường. Chương 9 xét các lý thuyết mà các chương trình của chúng chạy trong thời gian đa thức. Cuốn sách dự kiến F22, Khai thác chứng minh, áp dụng phương pháp này cho các định lý của giải tích và của lý thuyết ergodic.

## Sách khác

Bài tổng quan của J. Avigad và S. Feferman [@avigadfeferman1998] là tài liệu nhập môn chuẩn về phép diễn giải Dialectica, và nó đi đến tận giải tích. Cuốn sách của Kohlenbach [@kohlenbach2008] trình bày mọi phép diễn giải của chương này với nhiều ứng dụng. Chương 14 của cuốn sách ấy nói về phép dịch Friedman. Cuốn sách của Troelstra [@troelstra1973] có các lý thuyết và các mô hình với đầy đủ chi tiết. Các bài giảng của M. H. Sørensen và P. Urzyczyn [@sorensen2006] nối chủ đề này với các hạng thức có kiểu, như trong F7.
