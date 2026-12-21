---
title: Ghi chú
source: content/F1-proofs/11-n-to-q/notes.md
source_hash: "3b7b6436"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong phần lớn lịch sử, các số tự nhiên không cần một nền móng nào. Euclid chứng minh các sự kiện về chúng, và không ai hỏi chúng là gì. Câu hỏi xuất hiện vào thế kỷ mười chín, khi các số thực của giải tích được đặt trên một nền tảng vững chắc. Richard Dedekind xây dựng các số thực từ các số hữu tỉ bằng các lát cắt năm 1872 [@dedekind1872]. Điều còn lại là điểm xuất phát: các số tự nhiên.

Hermann Grassmann đã định nghĩa phép cộng và phép nhân bằng đệ quy trong một cuốn sách giáo khoa phổ thông năm 1861, và ông chứng minh các quy tắc của chúng bằng quy nạp. Dedekind đi xa hơn trong cuốn sách năm 1888 của ông [@dedekind1888]. Ông định nghĩa một *einfach unendliches System*, một “hệ vô hạn đơn”, chính là hệ Peano của chúng ta, và ông thấy rằng các định nghĩa đệ quy cần một chứng minh. Ông chứng minh định lý đệ quy, và chứng minh rằng hai hệ như vậy bất kỳ là như nhau, chỉ khác tên gọi các phần tử (@exr:nq-peano-unique). Giuseppe Peano công bố các tiên đề của ông một năm sau đó, trong một cuốn sách ngắn viết bằng tiếng Latin và bằng một hệ ký hiệu logic mới [@peano1889]. Các tiên đề của ông nói cùng điều với các tiên đề của Dedekind, và Peano ghi nhận cuốn sách của Dedekind. Cái tên “tiên đề Peano” được giữ lại, một phần vì dạng phát biểu của Peano ngắn gọn và dễ trích dẫn.

Theo lời kể của Heinrich Weber, Leopold Kronecker nói rằng Chúa tạo ra các số nguyên, còn mọi thứ khác là công việc của con người. Các phép xây dựng của chương này làm đúng theo lời ông, với “các số tự nhiên” thay cho “các số nguyên”. Năm 1923, John von Neumann đưa ra các số tự nhiên theo lý thuyết tập hợp $0 = \varnothing$ và $s(n) = n \cup \{n\}$, sao cho mỗi số là tập các số nhỏ hơn nó. Cuốn Grundlagen der Analysis năm 1930 của Edmund Landau xây dựng toàn bộ chuỗi từ các tiên đề Peano đến các số phức trong 301 định lý được đánh số, không có hình vẽ và không có lời dẫn dắt [@landau1930]. Lời nói đầu của nó yêu cầu người học quên đi những gì đã học. Nhiều cuốn sách về sau, kể cả chương này, đi theo thứ tự của Landau.

Lỗ hổng tại $\sqrt2$ cũng đã có từ lâu. Tấm đất sét Babylon YBC 7289, từ khoảng năm 1800 đến 1600 trước Công nguyên, vẽ một hình vuông cùng đường chéo của nó và giá trị của $\sqrt2$ trong cơ số 60 là $1;24,51,10$, xấp xỉ $1.4142130$. Phương pháp của @sec:gaps-in-q, thay $b$ bằng trung bình cộng của $b$ và $\frac{2}{b}$, cho những giá trị như vậy, và Heron xứ Alexandria đã mô tả nó vào thế kỷ thứ nhất. Từ chứng minh của @thm:no-rational-square-two, người Hy Lạp biết rằng không có tỉ số nào của hai số tự nhiên có bình phương bằng 2. Eudoxus xây dựng một lý thuyết về tỉ số của các độ dài tránh được vấn đề này, và các nhà sử học so sánh các lát cắt của Dedekind với lý thuyết đó.

## Đi tiếp từ đây

Chương 1 của N1 lấy số thực là một trường sắp thứ tự đầy đủ và chứng minh các kết quả đầu tiên từ tiên đề này. Chương đó phát biểu lỗ hổng của @prop:rationals-gap thành @prop:reals-rationals-gap, với một ánh xạ khác: chứng minh ở đó đưa $q$ tới $\frac{2q + 2}{q + 2}$, ánh xạ này đưa một số hữu tỉ dương lại gần $\sqrt2$ sau một bước, từ phía nào cũng vậy. N1 cũng phác thảo các phép xây dựng bằng lát cắt và bằng dãy Cauchy. A1 làm việc với các trường nói chung. Các chứng minh của @prop:nq-int-rules và @prop:rat-pair-field-ops là những trường hợp đầu tiên của một phép xây dựng trong đại số, trường các thương của một miền nguyên. S23 thêm các số phức. Chương 12 cho thấy một trợ lý chứng minh kiểm tra các chứng minh như những chứng minh của chương này như thế nào, và vì sao kiểu quy nạp `MyNat` của @sec:numbers-in-lean là một hệ Peano ngay từ cách xây dựng.

## Sách khác

Cuốn “Analysis I” của Tao bắt đầu từ các tiên đề Peano và xây dựng các số nguyên, các số hữu tỉ và các số thực trong những chương đầu, với nhiều bài tập yêu cầu bạn chứng minh từng quy tắc [@tao2016]. Cuốn “Foundations of Analysis” của Landau trình bày mọi chứng minh một cách đầy đủ [@landau1930]. Tiểu luận của Dedekind đến nay vẫn dễ đọc, và bản dịch tiếng Anh của nó được phát hành miễn phí [@dedekind1888]. Cuốn “How to Prove It” của Velleman xây dựng các số nguyên và các số hữu tỉ dưới dạng tập thương trong chương về quan hệ [@velleman2019], và cuốn “Book of Proof” của Hammack đưa ra cùng các phép xây dựng ở dạng ngắn hơn [@hammack2018]. Cuốn “Naive Set Theory” của Halmos xây dựng các số tự nhiên từ các tập hợp và chứng minh định lý đệ quy [@halmos1960]. Natural Number Game cho bạn chứng minh các quy tắc của @sec:nat-arithmetic bằng Lean, trong một trình duyệt web, từng màn một [@buzzard2023]. Bản thân Lean định nghĩa $\mathbb{Q}$. Trong Mathlib, tệp `Mathlib/Data/Rat/Defs.lean` chứng minh các quy tắc đầu tiên về số hữu tỉ, và tệp `Mathlib/Basic/Real/Basic.lean` định nghĩa $\mathbb{R}$ [@mathlib2026].
