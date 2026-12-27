---
title: "Các rào cản: tương đối hóa, chứng minh tự nhiên và đại số hóa lời sấm"
source: content/D14-computational-complexity/09-barriers/index.md
source_hash: "8b66b2eb"
translator: agent
reviewed_by: ""
---

Có người đưa cho bạn một chứng minh dài một trăm trang cho $\mathrm{P} \neq \mathrm{NP}$. Trước khi kiểm tra từng dòng, bạn có thể làm một phép thử. Hãy cho mỗi máy trong chứng minh một công cụ mới: trong một bước, máy được hỏi xem một từ có thuộc tập $\mathrm{TQBF}$ hay không. Nếu mọi dòng vẫn đúng, thì chứng minh ấy sai. Vì khi đó nó cũng chứng minh $\mathrm{P}^{\mathrm{TQBF}} \neq \mathrm{NP}^{\mathrm{TQBF}}$, mà hai lớp này bằng nhau (@fig:barr-worlds).

::: figure fig:barr-worlds {fig=d14-barr-worlds width=0.95}
Hai tập mà các máy có thể hỏi. Bên trái, $\mathrm{TQBF}$ làm cho $\mathrm{P}$, $\mathrm{NP}$ và $\mathrm{PSPACE}$ bằng nhau. Bên phải, tập $B$ của @thm:phie-baker-gill-solovay giữ $\mathrm{P}$ và $\mathrm{NP}$ tách rời nhau. Một chứng minh đúng trong cả hai hình không thể quyết định hình nào là thế giới của ta.
:::

Một *rào cản* là một định lý về các chứng minh: một chứng minh có một tính chất nào đó không thể trả lời câu hỏi $\mathrm{P} = \mathrm{NP}$. Chương này chứng minh ba rào cản. Rào cản thứ nhất nói về các chứng minh coi các máy như những hộp kín. Rào cản thứ hai nói về các chứng minh tìm ra một tính chất chung của các hàm khó, và nó cần một giả thiết. Rào cản thứ ba nói về các hộp kín còn trả lời được các câu hỏi về đa thức.

## Mục tiêu

Sau chương này bạn có thể:

- nói một định lý có đúng với mọi lời sấm hay không, và tìm dòng mà tại đó một chứng minh không còn đúng với một lời sấm;
- tính các xác suất cho một lời sấm ngẫu nhiên, và tách các lớp với xác suất $1$;
- kiểm tra ba điều kiện của một chứng minh tự nhiên cho một cận dưới cho trước;
- chứng minh rằng các chứng minh tự nhiên không cho cận nào lớn hơn mọi đa thức, nếu có một số hàm giả ngẫu nhiên nhất định;
- giải thích điều gì xảy ra nếu cỡ của mạch nhỏ nhất dễ tính;
- mở rộng một hàm trên các từ thành một đa thức trên một trường hữu hạn, và dựng một lời sấm có một đa thức giấu một từ.

## Kiến thức cần có

Bạn cần lập luận đường chéo cho thời gian (@sec:tihi-hierarchy), các lời sấm và hai lời sấm cho $\mathrm{P}$ và $\mathrm{NP}$ (@sec:phie-oracles, @sec:phie-two-oracles), và cỡ của mạch cùng với chứng minh bằng phép đếm (@sec:ckts-classes, @sec:ckts-counting). Từ F1 bạn cần số học modulo một số nguyên tố. Các trường hữu hạn khác xuất hiện trong @sec:barr-algebrization, và ở đó bạn luôn có thể nghĩ đến trường có $p$ phần tử.
