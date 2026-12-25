---
title: "Ghi chú"
source: content/G9-differential-topology/11-immersions-h-principle/notes.md
source_hash: "f7726115"
translator: agent
reviewed_by: ""
---

## Lịch sử

Whitney chứng minh @thm:hpri-whitney-graustein vào năm 1937 [@whitney1937]. Trong bài báo đó, ông nói rằng Graustein đã gợi ý cho ông định lý này và một chứng minh trực tiếp, và điều đó giải thích tên thứ hai. Cũng bài báo này tính chỉ số quay của một đường cong từ các chỗ tự cắt của nó.

Smale phân loại các phép dìm của mặt cầu hai chiều [@smale1959], rồi phân loại các phép dìm của mọi mặt cầu vào các không gian Euclid có số chiều lớn hơn [@smale1959b]. Cả hai bài báo ra đời năm 1959. Kết quả cho $S^2$ trong $\mathbb{R}^3$ nói rằng có thể lộn mặt trong của mặt cầu ra ngoài, nhưng bài báo không chỉ ra một phép lộn nào. Cùng năm đó, Hirsch mở rộng sự phân loại này đến mọi đa tạp, với các đa tạp đích có số chiều lớn hơn [@hirsch1959].

Chỉ ra một phép lộn mặt cầu là một bài toán riêng. Các phép lộn đầu tiên được thiết kế bằng tay. Arnold Shapiro tìm ra một phép lộn có giai đoạn giữa là mặt Boy, được phủ hai lần. Sau này Francis và Morin mô tả nó [@francismorin1980]. Bản thân mặt Boy là một phép dìm của mặt phẳng xạ ảnh, có từ năm 1903 [@boy1903]. Phillips công bố các hình vẽ của một phép lộn khác vào năm 1966 [@phillips1966], và Morin tìm ra một phép lộn có giai đoạn giữa với đối xứng bậc bốn. Công thức trong @sec:hpri-computing cũng có một giai đoạn giữa với đối xứng này, và nó dựa theo một bài báo của Bednorz và Bednorz [@bednorz2019]. Năm 1994, một bộ phim của Geometry Center cho thấy một phép lộn bằng các nếp gợn, theo một ý tưởng của Thurston. Bài tổng quan của Sullivan [@sullivan1999] kể lại câu chuyện này bằng hình ảnh.

Phillips chứng minh định lý về các phép ngập của các đa tạp mở vào năm 1967 [@phillips1967]. Bài báo năm 1954 của Nash [@nash1954] và bài báo năm 1955 của Kuiper [@kuiper1955] có trước tất cả các kết quả này, và chúng đã dùng các sóng nhỏ và nhanh. Gromov nhìn ra ý tưởng chung. Ông đưa ra tích phân lồi cho các quan hệ cấp một [@gromov1973], và cuốn sách năm 1986 của ông là nguồn chuẩn [@gromov1986]. Công thức của @prop:hpri-corrugation là của Theillière [@theilliere2022]. Nó thay cho tích phân dọc theo một đường tọa độ trong chứng minh của Gromov.

## Đi tiếp từ đây

Chỉ số quay của các đường cong phẳng cũng thuộc về G3, nơi nó được nghiên cứu cùng với độ cong. G3 cũng xét các phép nhúng đẳng cự của mặt, trong Chương 12. Trong nhiều tình huống ở đó, trường hợp trơn là cứng, còn trường hợp $C^1$ của @thm:hpri-nash-kuiper lại mềm dẻo. G36 xét ranh giới giữa các bài toán mềm dẻo và các bài toán cứng, với các đa tạp symplectic và các đa tạp tiếp xúc là lĩnh vực chính.

Trong cuốn sách này, chương này là một điểm cuối: các Chương 9 và 10 không dùng nó. Chứng minh nguyên lý h bằng xấp xỉ holonomic trong cuốn sách của Eliashberg và Mishachev là con đường thứ hai đến các định lý của @sec:hpri-flexible.

Van Doorn, Massot và Nash chứng minh trong Lean một dạng địa phương của @thm:hpri-ample, cho các ánh xạ giữa các không gian vectơ và có tham số, và từ đó họ suy ra phép lộn mặt cầu [@massotnashvandoorn2023]. Chứng minh của họ dùng phép tạo nếp gợn của Theillière, giống như chứng minh của chúng tôi. Đến năm 2026, dự án này còn có cả định lý toàn cục. Dự án này không phải là một phần của Mathlib [@mathlib2026]. Mathlib có các bao lồi, các phân hoạch đơn vị và các tích phân mà một chứng minh như thế cần, và có các phép dìm của các đa tạp. Mathlib không có jet, không có quan hệ và không có đồng luân chính quy.

## Sách khác

Cuốn sách của Eliashberg và Mishachev [@eliashberg2002] là cuốn nên đọc tiếp theo: ngắn, với nhiều hình vẽ và ứng dụng. Cuốn sách của Gromov [@gromov1986] là một chuyên khảo nghiên cứu và khó đọc. Hirsch [@hirsch1976] chứng minh việc xấp xỉ bằng các phép dìm trong Chương 2 của ông, không dùng nguyên lý h.
