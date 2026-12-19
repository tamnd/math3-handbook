---
title: Ghi chú
source: content/N10-dynamical-systems/08-symbolic-dynamics/notes.md
source_hash: "d341db37"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hadamard nghiên cứu các đường trắc địa của các mặt có độ cong âm vào năm 1898 [@hadamard1898]. Ông cắt một mặt như vậy thành các mảnh và mô tả một đường trắc địa bằng danh sách các mảnh mà nó đi qua. Các đường trắc địa khác nhau có các danh sách khác nhau, và các danh sách có thể có được mô tả bằng các quy tắc trên các ký hiệu kề nhau. Đây là lần mã hóa đầu tiên một hệ động lực bằng các dãy.

Morse và Hedlund biến phương pháp này thành một chuyên ngành và đặt tên cho nó [@morse1938]. Bài báo năm 1938 của họ nghiên cứu các dãy ký hiệu vì chính chúng: các dãy hồi quy, dãy Morse, và số khối độ dài $n$ mà một dãy chứa. Bài báo năm 1969 của Hedlund [@hedlund1969] mô tả các ánh xạ liên tục của $\Sigma_N$ giao hoán với phép dịch. Mỗi ánh xạ như vậy là một mã khối trượt, tính mỗi ký hiệu của ảnh từ một cửa sổ bị chặn các ký hiệu. Parry tìm ra độ đo có entropy lớn nhất trên một dịch con kiểu hữu hạn, độ đo ngày nay mang tên ông [@parry1964].

Artin và Mazur định nghĩa hàm zeta của một ánh xạ vào năm 1965 [@artin1965]. Họ chứng minh rằng với một tập trù mật các vi phôi của một đa tạp compact, các số $N_n$ tăng nhiều nhất theo cấp mũ. Vậy chuỗi @eq:symb-zeta có bán kính hội tụ dương, và họ đặt câu hỏi khi nào hàm này là hữu tỉ. Bowen và Lanford chứng minh rằng nó hữu tỉ với các dịch con kiểu hữu hạn và không hữu tỉ với mọi dịch con [@bowen1970].

Adler và Weiss tìm ra các phân hoạch Markov của các ánh xạ con mèo [@adler1970]. Họ dùng chúng để chỉ ra rằng hai ánh xạ như vậy của mặt xuyến có cùng entropy thì đẳng cấu như các ánh xạ bảo toàn độ đo. Sau đó Sinai và Bowen dựng các phân hoạch Markov cho các lớp rộng các ánh xạ hyperbolic, nhờ đó các dịch con kiểu hữu hạn trở thành mô hình cho chúng. Cuốn sách của Lind và Marcus [@lind1995] trình bày lý thuyết các phép dịch và ứng dụng của nó trong việc mã hóa dữ liệu.

## Đi tiếp đến đâu

Chương 9 tìm thấy phép dịch hai phía bên trong ánh xạ móng ngựa của Smale và ánh xạ Hénon, bằng một phép mã hóa thuộc loại dùng trong @sec:symb-logistic theo hai hướng. Chương 10 định nghĩa hỗn loạn bằng các tính chất của phép dịch đã chứng minh trong @thm:symb-shift, và gọi $\log \lambda$ của @thm:symb-growth là entropy tô pô. Các dãy nhào trộn của Chương 7 là các hành trình của điểm tới hạn của ánh xạ logistic, với $\mu \le 4$, khi không điểm nào thoát ra.

## Sách khác

[@lind1995, Chapters 1 to 4] trình bày các không gian dịch, các dịch con kiểu hữu hạn và đồ thị của chúng, định lý Perron và Frobenius và entropy ở mức độ của chương này. Các chương sau của sách trình bày việc phân loại các dịch con và hàm zeta. [@devaney2003, Chapter 1] trình bày phép dịch, phép mã hóa họ bậc hai khi tham số vượt quá $4$ và các dịch con kiểu hữu hạn, với nhiều bài tập.

Mathlib có một lý thuyết tổng quát về các phép dịch [@mathlib2026]. Trong `SymbolicDynamics.FullShift`, một cấu hình là một ánh xạ `G → A` từ một vị nhóm vào một bảng chữ cái, và `shift g x` là cấu hình `fun h => x (g + h)`. Với `G = ℕ` đây là $\sigma^g$ trên các dãy một phía, và với `G = ℤ` là phép dịch hai phía. Tập `cylinder U x` cố định các giá trị trên một tập hữu hạn `U`, với `isOpen_cylinder` và `isClosed_cylinder` như trong @prop:symb-cylinders. Một `Subshift A G` là một tập đóng bất biến dưới mọi phép dịch. Tập `forbidden F` chứa các cấu hình tránh một tập các mẫu. Hàm dựng `Subshift.ofForbidden` cho dịch con $X_F$ của @def:symb-sft. `AddAction.IsTopologicallyTransitive` là tính bắc cầu của @def:symb-transitive cho một tác động. `cantorSet` là tập Cantor bỏ một phần ba ở giữa, với `isClosed_cantorSet` và `isCompact_cantorSet`. @exr:symb-lean dùng `Matrix.trace`.
