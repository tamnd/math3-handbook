---
title: "Nhiều hơn một bên chứng minh"
source: content/D14-computational-complexity/10-interactive-proofs/09-ipsp-many-provers.md
source_hash: "d42837c5"
translator: agent
reviewed_by: ""
---

## Hai nghi phạm trong hai phòng

Hai nghi phạm ở hai phòng riêng đều có thể nói dối, nhưng khó mà nói dối giống nhau khi không biết người kia đã bị hỏi gì. Trong một [[multi-prover-interactive-proof|**chứng minh tương tác nhiều bên chứng minh**]], một bộ kiểm chứng chạy trong thời gian đa thức gửi các câu hỏi cho hai hoặc nhiều bên chứng minh. Các bên chứng minh có thể thống nhất một chiến lược từ trước, nhưng trong cuộc trao đổi không bên nào thấy các thông điệp của một bên khác. Tính đầy đủ và tính đúng đắn giống như trong @def:ipsp-class. Lớp này là $\mathrm{MIP}$. M. Ben-Or, S. Goldwasser, J. Kilian và A. Wigderson đã định nghĩa mô hình này [@benor1988].

Các câu trả lời về sau của một bên chứng minh có thể phụ thuộc vào mọi câu hỏi trước đó. Ta có thể hỏi lại một trong các câu hỏi trước đó với một bên chứng minh thứ hai, và bên thứ hai không biết bên thứ nhất đã thấy câu hỏi này trong bối cảnh nào. Vậy bên thứ nhất bị buộc phải theo một hàm được cố định từ trước.

::: theorem thm:ipsp-mip (Babai, Fortnow, Lund, chỉ phát biểu) {lean="none: được phát biểu mà không chứng minh; Mathlib chưa có chứng minh tương tác"}
Ta có $\mathrm{MIP} = \mathrm{NEXP}$.
:::

Chứng minh có trong [@babaifortnowlund1991]. Chứng minh này dùng kỹ thuật của @sec:ipsp-sum-check.

## Chứng minh cho công việc của một máy tính khác

Trong @sec:ipsp-shamir, bên chứng minh làm một khối lượng công việc cỡ hàm mũ. Để dùng được trong thực tế, bên này cũng cần chạy trong thời gian đa thức, và bộ kiểm chứng cần ít thời gian hơn nhiều.

::: theorem thm:ipsp-delegation (Goldwasser, Kalai, Rothblum, chỉ phát biểu) {lean="none: được phát biểu mà không chứng minh; Mathlib chưa có các mạch đều"}
Giả sử một tập được quyết định bởi các mạch Boole có cỡ đa thức và độ sâu $d(n)$, mà một máy viết ra được trong không gian lôgarit. Khi đó tập này có một chứng minh tương tác với đồng xu công khai, trong đó bên chứng minh chạy trong thời gian đa thức và bộ kiểm chứng dùng số bước là $n$ nhân với một đa thức theo $d(n)$ và $\log n$.
:::

Định lý này có trong [@goldwasserkalairothblum2015]. Bộ kiểm chứng đi qua mạch theo từng tầng, và một giao thức kiểm tra tổng biến một khẳng định về một tầng thành một khẳng định về tầng bên dưới.

## Các bên chứng minh có chung một trạng thái lượng tử

Nếu các bên chứng minh có chung một trạng thái vướng víu, như trong Chương 8, thì các bên vẫn không thể gửi thông điệp cho nhau, nhưng các câu trả lời có thể phù hợp với nhau theo những cách mà không kế hoạch chung nào cho phép. Lớp ứng với các bên chứng minh như vậy là $\mathrm{MIP}^*$. Năm 2021, Z. Ji, A. Natarajan, T. Vidick, J. Wright và H. Yuen công bố mệnh đề $\mathrm{MIP}^* = \mathrm{RE}$, trong đó $\mathrm{RE}$ là lớp các tập liệt kê được bằng thuật toán [@jinatarajan2021]. Một ghi chú của ban biên tập ở cùng nơi cho biết khi đó bài báo vẫn đang được phản biện. Không có gì trong cuốn sách này dựa vào mệnh đề đó.

## Một chứng minh dài

Giả sử một bên chứng minh đã cố định các câu trả lời của mình cho mọi câu hỏi. Khi đó không ai phải hỏi bên này nữa: mọi câu trả lời có thể được viết vào một danh sách dài. Bộ kiểm chứng tung các đồng xu của mình, tính các câu hỏi, và đọc các câu trả lời ở một vài chỗ của danh sách. Vậy danh sách lại là một chứng minh viết ra, mà người đọc chỉ xem một phần nhỏ. Chương 11 hỏi phần này có thể nhỏ đến mức nào với các tập trong $\mathrm{NP}$.

::: check chk:ipsp-many-provers
1. Vì sao $\mathrm{IP} \subseteq \mathrm{MIP}$?
2. Một bộ kiểm chứng hỏi cùng một câu hỏi với hai bên chứng minh không thể nói chuyện với nhau. Bộ kiểm chứng biết được gì nếu hai câu trả lời khác nhau?
3. Các câu trả lời của một bên chứng minh trong vòng thứ nhất của @thm:ipsp-gni được viết vào một danh sách, với một mục cho mỗi thông điệp $H$ có thể gặp. Có bao nhiêu mục cho đường đi và hình sao của @ex:ipsp-path-star?
:::
