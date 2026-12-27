---
title: "Một chứng minh chứng minh quá nhiều"
source: content/D14-computational-complexity/09-barriers/01-barr-opening.md
source_hash: "b863f1cd"
translator: agent
reviewed_by: ""
---

Lấy máy $D$ trong chứng minh của định lý phân cấp thời gian (@thm:tihi-time-hierarchy). Máy nhận một từ $w$, chạy máy có mã $w$ trên $w$ trong một thời gian có giới hạn, và cho câu trả lời ngược lại. Vì vậy $D$ khác mọi máy nhanh.

Bây giờ mọi máy đều có một lời sấm $A$, kể cả $D$. Khi máy được mô phỏng đặt một câu hỏi, $D$ đặt cùng câu hỏi đó. Không có gì khác thay đổi, và $D$ lại khác mọi máy nhanh có lời sấm $A$. Ta đã chứng minh một định lý về $\mathrm{EXP}$, và ta nhận được một định lý cho mỗi tập $A$ mà không phải làm thêm gì.

Điều này trông như một món quà, nhưng nó cũng là một giới hạn. Giả sử một phép chéo hóa khéo hơn chứng minh $\mathrm{P} \neq \mathrm{NP}$, và nó cũng chỉ chạy các máy và đổi các câu trả lời. Khi đó nó sẽ chứng minh $\mathrm{P}^A \neq \mathrm{NP}^A$ với mỗi $A$. Với $A = \mathrm{TQBF}$ điều này sai (@thm:phie-baker-gill-solovay). Vậy không có phép chéo hóa nào như vậy. Ta biết điều này mà không cần một ý tưởng nào về hình dạng của chứng minh.

Cùng phép thử đó tìm ra một chỗ sai trong một lập luận phổ biến. “Một máy cho $\mathrm{SAT}$ phải thử cả $2^n$ phép gán, vì nó không thể biết phép gán nào đúng. Vậy $\mathrm{SAT} \notin \mathrm{P}$.” Câu thứ nhất coi công thức như một hộp kín: ta được đưa vào một phép gán và nhìn thấy một bit. Với một hộp kín thật, điều này đúng, và đó là cách tập $B$ của @sec:phie-two-oracles giấu từ của nó. Nhưng một công thức không phải là một hộp kín, vì một máy đọc được nó.

Phép thử cũng dùng được theo chiều ngược lại. Giả sử có người chứng minh $\mathrm{P} = \mathrm{NP}$ bằng một phép mô phỏng khéo léo các máy đoán. Nếu phép mô phỏng đó cũng chạy được với tập $B$, thì nó mâu thuẫn với $\mathrm{P}^B \neq \mathrm{NP}^B$. Một chứng minh đúng của $\mathrm{P} = \mathrm{NP}$ phải nhìn vào bên trong các máy hoặc bên trong các công thức.

::: check chk:barr-opening
1. Một chứng minh chỉ ra $\mathrm{P} \neq \mathrm{PSPACE}$, và mọi dòng của nó vẫn đúng với mọi lời sấm. Hãy tìm mâu thuẫn.
2. Lập luận “ta phải thử cả $2^n$ phép gán” sai ở đâu đối với các công thức dạng $2$-CNF?
3. Việc $\mathrm{P}^A \neq \mathrm{EXP}^A$ đúng với mỗi $A$ có phải là một mâu thuẫn không?
:::
