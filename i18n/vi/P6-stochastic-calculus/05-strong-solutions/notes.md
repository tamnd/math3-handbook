---
title: Ghi chú
source: content/P6-stochastic-calculus/05-strong-solutions/notes.md
source_hash: "4694f607"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1946, Itô giải một phương trình tích phân ngẫu nhiên bằng phép xấp xỉ liên tiếp [@ito1946]. Bài chuyên khảo năm 1951 của ông xây dựng lý thuyết của @thm:ssde-existence và chứng minh tính Markov của các nghiệm [@ito1951b]. Năm 1955, Maruyama xấp xỉ các nghiệm bằng lược đồ mà ngày nay mang tên ông cùng với tên Euler [@maruyama1955]. Năm 1971, Yamada và Watanabe chứng minh @thm:ssde-yamada, trong cùng bài báo với định lý của họ rằng sự tồn tại nghiệm yếu và tính duy nhất theo quỹ đạo cho một nghiệm mạnh [@yamadawatanabe1971]. Năm 1974, Milstein thêm số hạng hiệu chỉnh của @alg:ssde-milstein và đạt được bậc mạnh $1$ [@milstein1974]. Tiêu chuẩn trong @thm:ssde-khasminskii lấy từ cuốn sách của Khasminskii về tính ổn định ngẫu nhiên [@hasminskii1980]. Năm 1985, Cox, Ingersoll và Ross dẫn ra phương trình của @ex:ssde-cir làm một mô hình cho lãi suất ngắn hạn [@coxingersollross1985]. Cuốn chuyên khảo năm 1990 của Kunita cho thấy rằng các hệ số trơn cho các luồng vi phôi [@kunita1990].

## Đi tiếp từ đây

Chương 6 bỏ chuyển động Brown cho trước: một nghiệm yếu đi kèm với không gian riêng của nó, và theo định lý Yamada-Watanabe, tính duy nhất theo quỹ đạo làm cho phân phối là duy nhất và nghiệm là nghiệm mạnh. Phương trình $dX = \operatorname{sgn}(X) \, dB$ của Mục 5.2 trở lại ở đó và trong Chương 9. Chương 7 thay đổi độ trôi của một phương trình bằng một phép đổi độ đo. Chương 11 định giá các quyền chọn dựa trên giá cổ phiếu của Mục 5.1. Chương 12 tìm toán tử sinh của nửa nhóm trong Mục 5.5 và giải các phương trình Kolmogorov và Feynman-Kac.

## Sách khác

[@karatzasshreve1991, Section 5.2] chứng minh các định lý Itô và Yamada-Watanabe, và Section 5.5 của cuốn đó trình bày tiêu chuẩn Feller cho sự bùng nổ. [@revuzyor1999, Chapter IX] trình bày nghiệm mạnh và nghiệm yếu cùng nhau, với phép so sánh các nghiệm trong trường hợp một chiều. [@oksendal2003, Chapter 5] giải nhiều phương trình tuyến tính. [@legall2016, Chapter 8] cho các chứng minh ngắn của định lý Itô và của tính Markov. [@kloedenplaten1992, Chapters 10 and 14] chứng minh bậc mạnh và bậc yếu của các lược đồ.

Mathlib có cận Grönwall dưới tên `gronwallBound`, với `norm_le_gronwallBound_of_norm_deriv_right_le` cho các hàm có đạo hàm bị chặn bởi $K \lvert f \rvert + \varepsilon$, và tính duy nhất cho phương trình vi phân thường với một trường Lipschitz dưới tên `ODE_solution_unique`. Nó có các quá trình của tiêu chuẩn Kolmogorov dưới tên `ProbabilityTheory.IsKolmogorovProcess`. Nó không có tích phân ngẫu nhiên và không có phương trình vi phân ngẫu nhiên tại commit dùng ở đây [@mathlib2026]. @exr:ssde-gronwall-lean chứng minh cận của @lem:ssde-gronwall cho một hàm khả vi trong Lean.
