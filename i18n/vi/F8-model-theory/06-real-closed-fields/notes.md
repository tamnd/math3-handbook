---
title: "Ghi chú"
source: content/F8-model-theory/06-real-closed-fields/notes.md
source_hash: "88a3e42e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1829, Sturm đọc công trình của mình về việc giải số các phương trình trước Viện Hàn lâm Paris, và công trình này được in năm 1835 [@sturm1835]. Công trình đếm các nghiệm thực của một đa thức trong một khoảng bằng các lần đổi dấu của một dãy đa thức. Đây là @thm:rcfm-sturm, và dãy ấy mang tên ông.

Năm 1888, Hilbert viết về việc biểu diễn các dạng xác định thành tổng các bình phương của những dạng [@hilbert1888]. Đa thức Motzkin trong @prop:rcfm-motzkin là một đa thức xác định kiểu này mà không phải là một tổng các bình phương của những đa thức. Bài toán thứ mười bảy của Hilbert hỏi liệu các bình phương của những hàm hữu tỉ có đủ hay không.

Năm 1927, Artin và Schreier viết về việc xây dựng đại số các trường thực [@artinschreier1927]. Các Mục 6.2 đến 6.5 trình bày chủ đề này. Trong cùng tập tạp chí đó, Artin viết về việc phân tích các hàm xác định thành các bình phương [@artin1927b], và @thm:rcfm-hilbert là định lý của ông. Bài báo thứ hai của Artin và Schreier trong cùng tập đó có tên nói tới một đặc trưng của các trường đóng thực [@artinschreier1927b]. @exr:rcfm-artin-schreier chứng minh một đặc trưng của các trường đóng thực.

Tarski tìm ra một thủ tục quyết định mỗi mệnh đề của đại số và hình học sơ cấp trên các số thực. Thủ tục này được công bố trong một báo cáo của RAND năm 1948, và bản in thứ hai ra năm 1951 [@tarski1951]. Năm 1954, Seidenberg công bố một phương pháp quyết định mới cho đại số sơ cấp [@seidenberg1954]. Năm 1969, Cohen đưa ra các thủ tục quyết định cho trường số thực và các trường $p$-adic [@cohen1969].

Năm 1975, Collins đưa ra phân hoạch đại số hình trụ [@collins1975]. Chương 13 chia các tập định nghĩa được thành các ô trong một khung cảnh tổng quát hơn. Năm 1988, Davenport và Heintz chỉ ra rằng phép khử lượng từ trên các trường đóng thực có độ phức tạp mũ kép [@davenportheintz1988], và đó là @thm:rcfm-doubly-exponential.

Năm 1967, Pfister viết về việc biểu diễn các hàm xác định thành tổng các bình phương [@pfister1967]. Định lý của ông, ở dạng @thm:rcfm-pfister, cho cận $2^n$ bình phương với $n$ biến.

Lý thuyết của trường $\mathbb{R}$ với hàm mũ có quyết định được không? Câu hỏi này thường được cho là của Tarski. Phương pháp của chương này không trả lời câu hỏi ấy: theo @prop:rcfm-growth, hàm mũ không phải là nửa đại số. Năm 1996, Macintyre và Wilkie chứng minh rằng lý thuyết này là quyết định được nếu giả thuyết Schanuel đúng [@macintyrewilkie1996], và Wilkie trở lại mối liên hệ này năm 1997 [@wilkie1997]. Một bản thảo của OpenAI, đề ngày 9 tháng 12 năm 2026 và chưa được bình duyệt, tuyên bố có một chứng minh của giả thuyết ấy [@openai2026j]. Các kiểm tra độc lập đối với chứng minh Lean của bản thảo không giải quyết được câu hỏi: phát biểu hình thức có nói đúng điều mà bản thảo tuyên bố hay không [@sutherland2026schanuel].

## Đi tiếp từ đây

Chương 13 trình bày hình học của các tập định nghĩa được của chương này trong một khung cảnh tổng quát hơn, đó là các cấu trúc o-cực tiểu. Chương ấy xuất phát từ @cor:rcfm-line. Tập C32, đang được lên kế hoạch, tìm các tổng bình phương của những đa thức bằng quy hoạch nửa xác định. Mục 6.8 cho biết phương pháp này làm được gì với đa thức Motzkin. Tập F18, cũng đang được lên kế hoạch, nghiên cứu các cấu trúc lớn hơn trên $\mathbb{R}$, chẳng hạn trường với hàm mũ.

## Sách khác

- Các trường đóng thực và phép khử lượng từ trong một giáo trình sau đại học về lý thuyết mô hình, với đại số của các trường sắp thứ tự ở phần phụ lục [@marker2002, Mục 3.3 và Phụ lục B].
- Các trường sắp thứ tự và các trường đóng thực, các tập nửa đại số, định lý Tarski-Seidenberg như một công cụ để chuyển các mệnh đề giữa các trường đóng thực, và bài toán thứ mười bảy của Hilbert [@bochnakcosteroy1998, Chương 1, 2, 5 và 6].
- Các trường đóng thực nhìn từ góc độ thuật toán [@basupollackroy2006, Chương 2].
- Các lớp `IsFormallyReal` và `IsRealClosed`, và dãy `Polynomial.sturmSeq` trong tệp `Mathlib/Algebra/Polynomial/Sturm/Sequence.lean` [@mathlib2026]. Tệp ấy có các bổ đề về dãy này. Tệp không có dạng nào của @thm:rcfm-sturm, và không có tệp nào khác của phiên bản này dùng `sturmSeq`.
