---
title: "Phép diễn giải Dialectica và tính hiện thực hóa được"
source: content/F13-proof-theory/07-dialectica/index.md
source_hash: "3d3bbf38"
translator: agent
reviewed_by: ""
---

Một giáo viên chứng minh trên lớp rằng có một số với một tính chất nào đó. Một học sinh giơ tay hỏi: “Đó là số nào?” Đôi khi giáo viên có thể chỉ vào một dòng của chứng minh. Đôi khi đó là một chứng minh bằng phản chứng, và không có dòng nào như vậy. Khi ấy có phải chứng minh không nói gì về con số này không?

Trong nhiều trường hợp, chứng minh cho biết cách tính con số ấy. Trong những năm từ 1941 đến 1978, các nhà logic học đã tìm ra nhiều cách đọc một chứng minh như một chương trình. Các cách này dùng được cho mỗi chứng minh trong số học Peano, kể cả cho các chứng minh bằng phản chứng. Nếu định lý nói rằng “với mọi $x$ có một $y$” và một máy tính có thể kiểm tra cặp số này, thì chứng minh chứa một chương trình tính $y$ từ $x$. Chương này chỉ ra cách lấy chương trình ấy ra.

Với mỗi hàm $f$ trên các số, có một chỗ $i$ sao cho $f(i) \le f(i + 1)$. Một chứng minh lấy một chỗ mà ở đó $f$ có giá trị nhỏ nhất. Một chứng minh khác đi từ bên trái cho đến khi gặp một chỗ như vậy. Trong @fig:dial-opening, hai câu trả lời khác nhau. Ở cuối chương, một chương trình biến chứng minh thứ nhất thành chứng minh thứ hai.

::: figure fig:dial-opening {fig=f13-dial-opening width=0.95}
Một hàm có các giá trị 5, 3, 2, 2 ở đầu và giá trị 0 ở một chỗ xa hơn nhiều. Chứng minh thứ hai đi từ bên trái và dừng ở $i = 2$. Chứng minh thứ nhất chỉ vào chỗ của giá trị nhỏ nhất, và chỗ này có thể ở xa bao nhiêu tùy ý.
:::

Các mục từ 7.1 đến 7.4 loại bỏ logic cổ điển. @sec:dial-heyting dịch $\mathsf{PA}$ sang số học Heyting, tức là số học không có chứng minh bằng phản chứng. @sec:dial-realizability đọc mỗi chứng minh của số học này như một chương trình máy tính. @sec:dial-friedman chỉ ra rằng không định lý nào có dạng “với mọi $x$ có một $y$” bị mất. Các mục từ 7.5 đến 7.7 thay các chương trình bằng các hạng thức có kiểu, và đi đến phép diễn giải của Gödel, với một danh sách hạng thức cho các nhân chứng và một danh sách cho các phản ví dụ. Các mục 7.8 và 7.9 thu hoạch kết quả. Ta tìm ra Hệ T tính được những hàm nào, và ta đọc ra một cận cho các dãy từ một chứng minh không nhắc đến cận nào.

## Mục tiêu

Sau chương này bạn có thể:

- dịch một chứng minh trong số học Peano thành một chứng minh trong số học Heyting, và nói rõ điều gì bị mất;
- viết ra một chương trình hiện thực hóa một câu, và dùng các chương trình để chỉ ra rằng $\mathsf{HA}$ không chứng minh một số câu nhất định;
- loại bỏ một chứng minh bằng phản chứng nhờ phép dịch của Friedman;
- tính $A^D$ với một công thức $A$ cho trước, và giải thích mệnh đề cho phép kéo theo;
- đi theo một phép suy dẫn qua từng quy tắc và viết ra các hạng thức của nó;
- chứng minh rằng Hệ T tính đúng những hàm mà $\mathsf{PA}$ chứng minh là toàn phần;
- tìm một cận cho chỗ mà từ đó một dãy đơn điệu bị chặn sẽ lặng trong một khoảng thời gian cho trước.

## Kiến thức cần có

Từ F2 bạn cần suy diễn tự nhiên (@def:pnd-intuitionistic, @def:fnd-forall-rules, @def:fnd-exists-rules). Từ F5 bạn cần số của các chương trình cùng với định lý s-m-n (@thm:halt-smn) và bài toán dừng (@thm:halt-halting). Từ F7 bạn cần phép dịch âm cho logic mệnh đề (@def:cuho-negative, @prop:cuho-double-negation) và Hệ T (@def:indt-system-t, @thm:indt-system-t-sn). Từ Chương 1 bạn cần ngôn ngữ của $\mathsf{PRA}$ (@def:hilp-pra, @lem:hilp-indicator). Chỉ @sec:dial-system-t cần Chương 5 (@def:ptot-provably-total, @lem:ptot-search, @thm:ptot-classification).

Nếu bạn muốn đến phép diễn giải của Gödel càng sớm càng tốt, hãy đọc các mục 7.1, 7.2, 7.6 và 7.7, và đọc nửa đầu của @sec:dial-modified để biết về các kiểu.
