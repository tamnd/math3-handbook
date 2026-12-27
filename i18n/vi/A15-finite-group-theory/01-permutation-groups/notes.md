---
title: "Ghi chú"
source: content/A15-finite-group-theory/01-permutation-groups/notes.md
source_hash: "127531ee"
translator: agent
reviewed_by: ""
---

## Lịch sử

Galois coi sự khác nhau giữa nhóm nguyên thủy và nhóm không nguyên thủy là sự phân chia chính trong lý thuyết phương trình. Các bài viết của ông, được Liouville cho in năm 1846, có phát biểu rằng một phương trình nguyên thủy chỉ có thể giải được bằng căn thức nếu bậc của nó là lũy thừa của một số nguyên tố [@galois1846]. Cuốn sách năm 1870 của Jordan là bản trình bày dài đầu tiên về các nhóm hoán vị, và vì lý do này nó bàn về các nhóm tuyến tính trên $\mathbb{F}_p$ [@jordan1870]. Trong một bài báo năm 1872 về các giới hạn của tính bắc cầu, ông nghiên cứu xem một nhóm có thể bắc cầu đến mức nào nếu nó không chứa mọi hoán vị chẵn [@jordan1872]. Các định lý của @sec:prim-jordan bắt nguồn từ công trình của ông trong những năm đó.

Bochert đưa ra cận của @exr:prim-bochert năm 1889 [@bochert1889]. Cuốn sách năm 1911 của Burnside có một chương về các nhóm 2-bắc cầu hoặc nguyên thủy, cùng với các nhóm con chuẩn tắc tối tiểu [@burnside1911]. Các bài giảng của Wielandt trở thành cuốn sách nhỏ chuẩn mực về chủ đề này [@wielandt1964]. Việc nghiên cứu một nhóm qua các quỹ đạo của nó trên các cặp, với các đồ thị của @sec:prim-orbitals, phần lớn là nhờ Higman [@higman1967].

Atkinson công bố thuật toán tìm khối năm 1975 trên ba trang [@atkinson1975]. Dixon chứng minh năm 1969 rằng hai hoán vị ngẫu nhiên sinh ra $A_n$ hoặc $S_n$ với xác suất tiến tới 1 [@dixon1969]. Câu đố về hai cách tráo mười hai lá bài lấy từ một bài viết của Kriz và Siegel trên một tạp chí phổ thông, nơi nó cũng được đưa ra dưới dạng một trò chơi máy tính [@kriz2008].

## Đi tiếp từ đây

Chương 6 nghiên cứu các nhóm bắc cầu trong đó chỉ phần tử đơn vị giữ cố định hai điểm. Chương 8 chứng minh rằng $\mathrm{PSL}_n(q)$ là nhóm đơn nhờ tác động của nó lên các đường thẳng, một tác động 2-bắc cầu. Chương 10 tiếp tục @thm:prim-two-minimal: nó mô tả mọi nhóm nguyên thủy theo hình dạng của đế. Chương 11 trở lại nhóm của hai cách tráo và đặt tên cho nó. Trong D5, chính nhóm này trở lại với vai trò nhóm các phép đối xứng của một thiết kế khối trên mười hai điểm.

## Sách khác

[@dixon1996, Chapters 1 to 3] trình bày tác động, khối, đồ thị quỹ đạo và các định lý kiểu Jordan, còn [@dixon1996, Chapter 7] bàn về các nhóm bắc cầu bội. [@wielandt1964] ngắn và đến nay vẫn đáng đọc, với các tác động được viết ở bên phải. [@praegerschneider2018, Chapters 2 and 3] nghiên cứu các nhóm con chuẩn tắc tối tiểu của các nhóm hoán vị bằng các phương pháp hiện đại. Về thuật toán, xem [@seress2003], với chuỗi ổn định hóa trong Chương 4, khối trong Chương 5 và việc nhận ra $A_n$ và $S_n$ trong Chương 10.

Mathlib có khối dưới tên `MulAction.IsBlock`, sự tương ứng của @thm:prim-blocks dưới tên `MulAction.block_stabilizerOrderIso`, tác động nguyên thủy dưới tên `MulAction.IsPreprimitive`, tính bắc cầu bội dưới tên `MulAction.IsMultiplyPretransitive`, và các định lý Jordan trong tệp `Mathlib/GroupTheory/GroupAction/Jordan.lean` [@mathlib2026]. Đồ thị quỹ đạo và @thm:prim-higman không có ở đó.
