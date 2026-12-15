---
title: Ghi chú
source: content/N3-real-analysis/04-compactness/notes.md
source_hash: "222cf2d2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tính compact nảy sinh từ một định lý về hàm. Một hàm liên tục trên một khoảng đóng bị chặn thì liên tục đều trên đó. Peter Gustav Lejeune Dirichlet chứng minh điều này trong các bài giảng năm 1862 của ông, được in ra muộn hơn nhiều [@oconnor2006h]. Eduard Heine công bố một chứng minh năm 1872, trong một bài báo dựng các số thực từ các dãy cơ bản của Cantor [@heine1872]. Chứng minh của ông chọn một khoảng nhỏ quanh mỗi điểm và chỉ ra rằng hữu hạn khoảng như vậy là đủ. Những người viết sau thấy định lý phủ trong lập luận này, và vì vậy nó mang tên Heine.

Émile Borel phát biểu chính định lý phủ trong luận án năm 1895 của ông [@borel1895]. Ở đó nó xuất hiện như một công cụ cho việc nghiên cứu các hàm cho bởi chuỗi. Ông chứng minh nó cho một họ đếm được các khoảng mở phủ một khoảng đóng bị chặn, bằng phương pháp của @exr:cpt-borel-countable. Henri Lebesgue chứng minh nó năm 1904 cho một họ bất kỳ các khoảng mở, trong các bài giảng của ông về tích phân [@lebesgue1904]. Một chứng minh ngắn của dạng này lấy cận trên đúng của các điểm $x$ mà $[a, x]$ có một phủ con hữu hạn, và chỉ ra rằng cận này bằng $b$.

Từ compact là của Maurice Fréchet. Trong luận án năm 1906 của ông [@frechet1906], luận án đã khởi đầu lý thuyết không gian mêtric, ông gọi một tập là compact khi mỗi tập con vô hạn của nó có một điểm giới hạn. Điều này gần với tính compact theo dãy, dạng của @def:cpt-sequentially-compact. Felix Hausdorff đưa ra các tập hoàn toàn bị chặn trong cuốn sách năm 1914 của ông [@hausdorff1914], và ông chứng minh ở đó rằng một không gian mêtric là compact khi và chỉ khi nó đầy đủ và hoàn toàn bị chặn. Định nghĩa tính compact bằng phủ mở trở thành định nghĩa chuẩn vào những năm 1920, khi tô pô vượt ra ngoài các không gian mêtric và các dạng bằng dãy và bằng phủ không còn trùng nhau.

Georg Cantor mô tả tập các số có chữ số tam phân 0 và 2 năm 1883 [@cantor1883], như một ví dụ về một tập hoàn hảo không chứa khoảng nào. Năm sau, ông dựng hàm không đổi trên mỗi khoảng một phần ba ở giữa bị bỏ [@cantor1884], mà Chương 12 nghiên cứu dưới tên hàm Cantor. Định lý rằng mỗi không gian mêtric compact là một ảnh liên tục của tập Cantor là của Pavel Alexandroff và Felix Hausdorff vào những năm 1920, và [@kechris1995] cho một chứng minh hiện đại.

## Đi tiếp từ đây

Chương 5 chứng minh rằng một ánh xạ liên tục biến các tập compact thành các tập compact. Vậy một hàm thực liên tục trên một không gian compact có một giá trị lớn nhất và một giá trị nhỏ nhất, và nó liên tục đều trên đó, nhờ số Lebesgue của @thm:cpt-lebesgue-number. Chương 6 chỉ ra rằng tập Cantor hoàn toàn không liên thông. Chương 7 chứng minh rằng hình cầu đóng đơn vị của một không gian định chuẩn là compact khi và chỉ khi không gian có số chiều hữu hạn, điều này giải thích @prop:cpt-l2-ball. Chương 10 chứng minh định lý Arzelà và Ascoli, định lý tìm các tập compact của $C[a, b]$ theo cùng cách mà @exr:cpt-l2-tails tìm các tập compact của $\ell^2$. Nó cũng quay lại các tập compact của $\ell^p$. Chương 12 dựng hàm Cantor từ @sec:cpt-cantor-set, và Chương 13 chỉ ra rằng tập Cantor có độ đo không. Trên kệ G, tập sách về tô pô chứng minh định lý Tychonoff cho một tích bất kỳ của các không gian compact.

## Sách khác

[@rudin1976, Chapter 2] định nghĩa các tập compact bằng phủ mở và chứng minh định lý Heine và Borel trong $\mathbb{R}^k$, với tập Cantor ở cuối chương. [@pugh2015, Chapter 2] trình bày ba dạng của tính compact trong không gian mêtric, với nhiều hình vẽ, và dành một mục dài cho tập Cantor. [@tao2016b, Chapter 1] chứng minh cẩn thận sự tương đương của các dạng tính compact. [@searcoid2006] có các chương riêng về tính hoàn toàn bị chặn và về tính compact, với nhiều ví dụ trong các không gian dãy. [@munkres2000, Chapter 3] cho cách nhìn của tô pô đại cương, với tính chất giao hữu hạn, và chứng minh định lý Tychonoff trong một chương sau. [@kechris1995, Chapter 1] chứng minh các kết quả về tập Cantor của mục cuối, và nhiều hơn nữa về vai trò của tập Cantor trong các không gian mêtric compact. Mathlib phát biểu tính compact là `IsCompact`, với `IsSeqCompact` và `TotallyBounded` cho các dạng khác. Nó có `isCompact_iff_totallyBounded_isComplete` và `lebesgue_number_lemma_of_metric` cho các kết quả chính, `Metric.isCompact_iff_isClosed_bounded` cho định lý Heine và Borel trong các không gian proper, `isCompact_univ_pi` cho các tích, và `cantorSet` cho tập Cantor [@mathlib2026].
