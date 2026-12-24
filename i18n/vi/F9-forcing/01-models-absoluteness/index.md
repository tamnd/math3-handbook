---
title: "Các mô hình của ZFC và tính tuyệt đối"
source: content/F9-forcing/01-models-absoluteness/index.md
source_hash: "177cc7c0"
translator: agent
reviewed_by: ""
---

Tầng $V_4$ của phân cấp tích lũy có 16 phần tử. Nếu 16 tập này là toàn bộ thế giới thì những tiên đề nào của lý thuyết tập hợp đúng? @fig:absm-opening cho thấy câu trả lời với một tiên đề. Các tập $a$ và $b$ thuộc $V_4$, và không phần tử nào của $V_4$ chứa cả hai.

::: figure fig:absm-opening {fig=f9-absm-opening width=0.95}
Các tầng từ $V_0$ đến $V_4$ dưới dạng các hàng chấm. Mỗi hàng chứa hàng nằm dưới nó, và các tập mới của mỗi tầng được tô đặc. Các vòng tròn đánh dấu hai phần tử $a = V_3$ và $b = \{V_2\}$ của $V_4$. Cặp $\{a, b\}$ là hình vuông rỗng ở phía trên. Cặp này có hạng 4, nên nó nằm ngoài $V_4$.
:::

Một tập $M$ lớn hơn có thể thỏa mọi tiên đề mà một chứng minh dùng đến, mà vẫn đếm được. Khi đó $M$ nói rằng đường thẳng thực không đếm được, còn ta nhìn từ bên ngoài và thấy rằng $M$ chỉ có đếm được số thực. Tập $M$ biết gì và không biết gì? Phương pháp forcing bắt đầu từ câu hỏi này.

Mục 1.1 đặt câu hỏi đó cho $V_4$. Mục 1.2 nói “đúng trong $M$” nghĩa là gì, và một lớp trở thành một chứng minh về tính phi mâu thuẫn như thế nào. Mục 1.3 tìm xem khi nào mỗi tiên đề đúng trong một lớp bắc cầu. Mục 1.4 và 1.5 tìm các khái niệm không đổi nghĩa trong một mô hình bắc cầu. Mục 1.6 dùng tất cả những điều này cho tiên đề chính quy. Mục 1.7 và 1.8 dựng các mô hình bắc cầu đếm được, và Mục 1.9 giao trường hợp hữu hạn cho một chương trình.

## Mục tiêu

Sau chương này bạn có thể:

- tương đối hóa một công thức về một lớp, và phân biệt một sơ đồ gồm nhiều định lý với một định lý;
- biến một lớp làm mô hình thành một chứng minh về tính phi mâu thuẫn tương đối;
- kiểm tra từng tiên đề của ZFC trong một lớp bắc cầu, và trong $H(\kappa)$;
- chỉ ra rằng một khái niệm là tuyệt đối bằng một công thức $\Delta_0$ hoặc bằng một phép đệ quy, và nêu các khái niệm không tuyệt đối;
- chứng minh rằng tiên đề chính quy phi mâu thuẫn tương đối với các tiên đề còn lại;
- dựng một mô hình bắc cầu đếm được của một danh sách hữu hạn các tiên đề, và nói “cho $M$ là một mô hình bắc cầu đếm được của ZFC” nghĩa là gì;
- dùng một mô hình con sơ cấp đếm được của $H(\theta)$ và phép co của nó;
- tính giá trị chân lý của một công thức trong một tập bắc cầu hữu hạn bằng một chương trình.

## Kiến thức cần có

Bạn cần các tiên đề của ZFC, số thứ tự, bản số và phép đệ quy từ F3. Từ Chương 10 của cuốn đó, bạn cần các tầng (@def:cum-stage), hạng (@def:cum-rank) và [[zf-reflection-principle|nguyên lý phản chiếu]] (@thm:cum-reflection). [[mostowski-collapse|Phép co]] là @thm:tfr-mostowski. Từ F2, bạn cần các phép suy dẫn, các [[elementary-substructure|cấu trúc con sơ cấp]], định lý Löwenheim-Skolem đi xuống (@thm:lsk-downward), và định lý bất toàn thứ hai của Gödel (@thm:inc-second).
