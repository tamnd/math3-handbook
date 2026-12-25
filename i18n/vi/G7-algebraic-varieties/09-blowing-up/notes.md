---
title: "Ghi chú"
source: content/G7-algebraic-varieties/09-blowing-up/notes.md
source_hash: "34cd1a97"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong một bài viết ngắn năm 1871, Max Noether giải thích cách chuyển một đường cong phẳng thành một đường cong chỉ có các điểm bội thường [@noether1871]. Ông dùng phép biến đổi bậc hai, áp dụng lặp đi lặp lại tại các điểm xấu, như trong @exr:blw-noether-ordinary. Năm 1874, Alexander Brill và Noether nghiên cứu các nhóm điểm mà các đường cong khác cắt ra trên một đường cong cho trước [@brillnoether1874].

Năm 1934, Patrick Du Val mô tả các điểm kỳ dị cô lập của mặt mà không làm thay đổi các điều kiện phụ hợp [@duval1934]. Các mặt của @exr:blw-double-points thuộc loại này. Năm 1939, Oscar Zariski đưa ra một chứng minh đại số rằng mọi mặt xạ ảnh trong đặc số $0$ có một phép giải kỳ dị [@zariski1939]. Năm 1964, Heisuke Hironaka chứng minh sự tồn tại của phép giải kỳ dị trong mọi số chiều, cũng trong đặc số $0$ [@hironaka1964].

## Đi tiếp từ đây

Trong Chương 11, một mặt bậc ba trơn là mặt phẳng được nổ tại sáu điểm. Khi đó các lớp của Mục 9.8 mô tả các đường thẳng của nó. Chương 12 dán các đa tạp afin lại với nhau mà không cần không gian bao quanh, và hai bản đồ của $B$ là một ví dụ.

Trong ngôn ngữ của các lược đồ, phép nổ một đa tạp afin dọc theo iđêan $I$ của vành tọa độ $A$ của nó là $\operatorname{Proj}$ của vành phân bậc $A \oplus I \oplus I^2 \oplus \cdots$. Với iđêan tối đại của một điểm, đây là phép nổ của @def:blw-variety. Tập G13 viết về các lược đồ. Tập G29 trình bày phép giải kỳ dị trong số chiều cao hơn. Với các đường cong trong đặc số $0$, tập đó còn dùng các chuỗi lũy thừa với số mũ phân số.

Trong Mathlib [@mathlib2026] `reesAlgebra` là vành phân bậc ở trên. Ở đó chưa có phép nổ của một đa tạp và cũng chưa có phép giải kỳ dị của một đường cong. Mathlib có chuẩn hóa của một lược đồ trong một lược đồ khác.

## Sách khác

Fulton giải kỳ dị của các đường cong phẳng trong Chương 7 bằng các phép nổ và bằng các phép biến đổi bậc hai [@fulton1969]. Harris trình bày phép nổ trong Bài giảng 7 và các nón tiếp xúc trong Bài giảng 20 [@harris1992]. Shafarevich trình bày các phép nổ trong Chương II, Mục 4. Các số giao, cùng với các ánh xạ song hữu tỉ của mặt, nằm trong Chương IV của ông [@shafarevich2013]. Cuốn sách của Kollár chỉ viết về giải kỳ dị. Chương đầu tiên của nó đưa ra nhiều chứng minh cho các đường cong [@kollar2007].
