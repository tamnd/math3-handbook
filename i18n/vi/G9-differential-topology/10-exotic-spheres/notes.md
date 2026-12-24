---
title: "Ghi chú"
source: content/G9-differential-topology/10-exotic-spheres/notes.md
source_hash: "1d1369c4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Milnor không đi tìm các mặt cầu lạ. Trong những năm 1950, ông nghiên cứu các đa tạp đóng có số chiều $2n$ mà các nhóm đồng luân ở dưới số chiều giữa đều tầm thường. Trường hợp đơn giản nhất trong số chiều $8$ là một mặt cầu 4 chiều cùng với một 8-ô. Để dựng các ví dụ, ông lấy các phân thớ đĩa trên $S^4$ có biên mang đồng điều của $S^7$, và thử đóng chúng bằng một đĩa. Định lý ký số của Thom và Hirzebruch cho một mâu thuẫn. Vậy biên không thể là $S^7$ như một đa tạp trơn. Ông tìm ra hàm có hai điểm tới hạn, và hàm này cho thấy biên là $S^7$ như một không gian tôpô. Bài báo có bảy trang [@milnor1956].

Trong một bản thảo năm 1959, Milnor dựng một mặt cầu đồng luân bằng phép dán ống và thêm một quai nữa, từ một ma trận chẵn có hạng $8$ và định thức $1$. Cách dựng đơn giản hơn với đồ thị $E_8$ là do Hirzebruch gợi ý. Trong cùng năm đó, bài báo của Milnor về các cấu trúc trơn trên các mặt cầu được công bố [@milnor1959]. Năm 1960, Kervaire tìm được một đa tạp tôpô đóng có số chiều $10$ hoàn toàn không có cấu trúc trơn nào [@kervaire1960]. Eells và Kuiper đưa ra bất biến tinh hơn vào năm 1962 [@eellskuiper1962], còn Kervaire và Milnor viết bài báo về các nhóm $\Theta_n$ vào năm 1963 [@kervairemilnor1963]. Năm 1966, Brieskorn nối chủ đề này với các điểm kỳ dị của các siêu mặt phức [@brieskorn1966].

Các nhóm $\Theta_n$ phụ thuộc vào các nhóm đồng luân ổn định của các mặt cầu, và người ta vẫn đang tính các nhóm này. Hill, Hopkins và Ravenel trả lời được câu hỏi của Kervaire trong mọi số chiều trừ $126$ [@hillhopkinsravenel2016]. Wang và Xu tìm ra rằng $61$ là số chiều lẻ cuối cùng chỉ có một mặt cầu trơn [@wangxu2017]. Isaksen, Wang và Xu mở rộng các bảng đến số chiều $90$, với một vài chỗ trống nhỏ [@isaksenwangxu2023]. Trong số chiều $4$, câu hỏi vẫn còn mở. Một bản thảo tháng 12 năm 2026, chưa qua bình duyệt, khẳng định rằng có các mặt cầu lạ 4 chiều [@openai2026k].

## Đi tiếp từ đây

G11 xây dựng các lớp Pontryagin và chứng minh định lý ký số, và nhờ đó khung trong @sec:exot-invariant trở nên đầy đủ. Độ cong đưa đến các câu hỏi tiếp theo. Mặt cầu của Gromoll và Meyer có một mêtric với độ cong không âm [@gromollmeyer1974], và ta có thể hỏi những mặt cầu lạ nào có các mêtric với độ cong dương.

Mathlib [@mathlib2026] có các đa tạp trơn và các phân thớ vectơ, nhưng không có các lớp đặc trưng và không có ký số của một đa tạp. Mathlib phát biểu sự tồn tại của một mặt cầu lạ 7 chiều như một kết quả đang được mong đợi, không có chứng minh. Mathlib có ma trận $E_8$ cùng với định thức của nó, như ma trận Cartan của một đại số Lie. @exr:exot-lean-values dùng ma trận này.

## Sách khác

Bài báo của Milnor [@milnor1956] ngắn, và bạn có thể đọc được sau chương này. Về các lớp đặc trưng, hãy đọc Milnor và Stasheff [@milnorstasheff1974]: Mục 15 có các lớp Pontryagin, Mục 19 có định lý ký số, và Mục 20 bàn về các mặt cầu lạ. Kosinski [@kosinski1993, Chương 6 và 10] trình bày phép dán ống và các nhóm $\Theta_n$ bằng các quai. Crowley và Escher [@crowleyescher2003] phân loại mọi phân thớ trên $S^4$ có thớ là mặt cầu 3 chiều.
