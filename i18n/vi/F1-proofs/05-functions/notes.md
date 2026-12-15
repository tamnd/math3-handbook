---
title: Ghi chú
source: content/F1-proofs/05-functions/notes.md
source_hash: "5dfc4dd6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Từ “function” (hàm) bắt nguồn từ Gottfried Wilhelm Leibniz, người dùng nó từ năm 1673 cho các độ dài gắn với một đường cong, chẳng hạn các tiếp tuyến của nó. Johann Bernoulli và Leonhard Euler biến nó thành một từ chỉ các công thức. Trong cuốn sách về giải tích năm 1748, Euler định nghĩa một hàm của một đại lượng biến thiên là một biểu thức giải tích lập nên từ biến và các hằng số. Sau đó, một cuộc tranh luận về dây rung buộc người ta phải có cách nhìn rộng hơn. Hình dạng của một sợi dây bị gảy có một góc gãy, và không có công thức đơn lẻ nào của thời đó mô tả được nó. Năm 1822, Joseph Fourier khẳng định rằng mỗi hình dạng như vậy là một tổng của các hàm sin và cosin, điều này làm cho ranh giới cũ giữa “công thức” và “đường cong” trở nên không rõ ràng.

Năm 1837, Peter Gustav Lejeune Dirichlet phát biểu ý tưởng hiện đại bằng lời. Theo ông, $y$ là một hàm của $x$ khi ứng với mỗi giá trị của $x$ trong một khoảng có một giá trị của $y$. Việc giá trị đó được cho bởi một công thức hay bởi một quy tắc nào khác không quan trọng. Ví dụ của ông về một hàm bằng một giá trị trên các số hữu tỉ và bằng một giá trị khác trên các số vô tỉ có một đồ thị mà bạn không thể vẽ ra. Israel Kleiner kể câu chuyện này trong một bài tổng quan ngắn [@kleiner1989]. Đầu thế kỷ hai mươi, cùng với lý thuyết tập hợp, quy tắc trở thành một tập các cặp. Tập các cặp là định nghĩa trong phần lớn các sách về tập hợp ngày nay [@halmos1960, Section 8].

Các từ “injective”, “surjective” và “bijective” (đơn ánh, toàn ánh và song ánh) ra đời muộn hơn. Chúng đến từ nhóm các nhà toán học Pháp viết dưới bút danh Nicolas Bourbaki, và xuất hiện trong tập sách của Bourbaki về lý thuyết tập hợp vào khoảng năm 1950. Trước đó, sách vở nói về các hàm “một đối một” (one-to-one) và các hàm “lên” (onto) một tập, và những từ này vẫn còn phổ biến. Ký hiệu $g \circ f$ cho hàm hợp và $\operatorname{id}_A$ cho hàm đồng nhất cũng trở thành chuẩn mực trong thế kỷ hai mươi.

Tiên đề chọn, công cụ dựng một nghịch đảo phải trong @exr:fun-right-inverse-choice, được Ernst Zermelo phát biểu năm 1904. Nó gây ra một cuộc tranh luận dài, vì nó khẳng định một hàm tồn tại mà không có quy tắc nào mô tả hàm đó. Kurt Gödel năm 1938 và Paul Cohen năm 1963 đã chỉ ra rằng các tiên đề thông thường của tập hợp không chứng minh được nó, cũng không bác bỏ được nó.

## Đi tiếp từ đây

Hàm có mặt trong mọi chương sau. Chương 6 bàn về quan hệ, mà hàm là một trường hợp riêng, và dựng các hàm trên tập các lớp, nơi câu hỏi “quy tắc có được định nghĩa tốt không?” quay trở lại. Chương 7 định nghĩa dãy bằng đệ quy và chứng minh rằng một quy tắc đệ quy cho đúng một hàm. Chương 10 so sánh các tập vô hạn bằng đơn ánh và song ánh. Chương đó chứng minh rằng giữa $\mathbb{N}$ và $\mathbb{Q}$ có song ánh, còn giữa $\mathbb{N}$ và $\mathbb{R}$ thì không. Trong tập sách về đại số tuyến tính, ánh xạ tuyến tính là các hàm tương thích với phép cộng và phép nhân với vô hướng, và các câu hỏi của chương này trở thành các câu hỏi về hạt nhân và ảnh. Trong giải tích, các hàm liên tục và định lý hàm ngược mở rộng @sec:inverse-functions cho các hàm của biến thực.

## Sách khác

Cuốn “How to Prove It” của Velleman bàn về hàm ở Chương 5, với nhiều bài tập về ảnh, nghịch ảnh và hàm ngược [@velleman2019]. Cuốn “Book of Proof” miễn phí của Hammack trình bày cùng nội dung ở Chương 12, với các mục ngắn và nhiều hình vẽ [@hammack2018]. Cuốn “Naive Set Theory” của Halmos dựng hàm từ các tiên đề của tập hợp trong vài trang, và đó là bản trình bày ngắn gọn kinh điển [@halmos1960]. Về Lean, các tệp `Mathlib/Logic/Function/Basic.lean` và `Mathlib/Data/Set/Image.lean` của Mathlib chứa các bổ đề của @sec:functions-in-lean [@mathlib2026]. Các sách bài tập toán olympic, chẳng hạn IMO Compendium [@djukic2006], có nhiều bài toán về phương trình hàm như @exr:fun-imo-1987.
