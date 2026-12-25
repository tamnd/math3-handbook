---
title: "Các thiết kế Witt và nhóm của chúng"
source: content/D5-coding-theory/11-assmus-mattson/06-asm-witt.md
source_hash: "1a401d4b"
translator: agent
reviewed_by: ""
---

Hai thiết kế có cùng tham số có thể khác nhau nhiều hơn là chỉ ở tên của các điểm. Một đẳng cấu giữa hai thiết kế là một song ánh giữa hai tập điểm, biến tập các khối của thiết kế thứ nhất thành tập các khối của thiết kế thứ hai. Một tự đẳng cấu là một đẳng cấu từ một thiết kế vào chính nó.

::: theorem thm:asm-witt (Tính duy nhất của các thiết kế Witt) {lean="none: the uniqueness of the Witt designs is not in Mathlib; the proof is long"}
Hai hệ Steiner $S(5, 8, 24)$ bất kỳ đều đẳng cấu, và hai hệ Steiner $S(5, 6, 12)$ bất kỳ cũng vậy. Điều tương tự đúng với $S(4, 7, 23)$ và với $S(4, 5, 11)$.
:::

Ta không chứng minh định lý này. E. Witt chứng minh nó năm 1938 [@witt1938], và một hệ có một trong bốn bộ tham số này là một **thiết kế Witt**. Theo mục trước, các mã Golay chứa cả bốn hệ đó. @fig:asm-table liệt kê các thiết kế của chương này.

::: figure fig:asm-table {fig=d5-asm-table width=1}
Các thiết kế từ mã: bộ tham số, số khối $b$, và tỉ lệ $k/v$ các điểm nằm trong một khối. Các thiết kế có thanh màu đậm có $\lambda = 1$ và là các hệ Steiner, còn bốn thiết kế Witt có dấu sao.
:::

## Các nhóm Mathieu

Nhóm tự đẳng cấu của $S(5, 8, 24)$ là nhóm Mathieu $M_{24}$. Nó cũng là nhóm tự đẳng cấu của $\mathcal{G}_{24}$. Lý do là các tự đẳng cấu của mã biến bộ tám thành bộ tám, và các bộ tám sinh ra mã, như một chương trình xác nhận. Nhóm này có
$$ |M_{24}| = 244823040 = 24 \cdot 23 \cdot 22 \cdot 21 \cdot 20 \cdot 48 $$ {#eq:asm-m24}
phần tử [@macwilliams1977]. Nhóm có thể biến mỗi bộ 5 điểm phân biệt có thứ tự thành mỗi bộ khác như vậy [@havlicek2001], và có đúng 48 phần tử cố định năm điểm cho trước.

Nhóm tự đẳng cấu của $S(5, 6, 12)$ là nhóm Mathieu $M_{12}$. Với hai bộ 5 điểm phân biệt có thứ tự bất kỳ, có đúng một phần tử của nhóm biến bộ thứ nhất thành bộ thứ hai [@havlicek2001]. Vậy $|M_{12}| = 12 \cdot 11 \cdot 10 \cdot 9 \cdot 8 = 95040$. Đây là nhóm của thiết kế. Các ánh xạ bảo toàn mã $\mathcal{G}_{12}$ còn có thể đổi dấu các chữ cái, nên chúng tạo thành một nhóm lớn hơn.

::: example ex:asm-count-systems (Có bao nhiêu bản)
Nhóm đối xứng trên 12 điểm tác động trên tập mọi hệ $S(5, 6, 12)$ với các điểm này. Theo @thm:asm-witt, chỉ có một quỹ đạo, và nhóm con ổn định của một hệ là nhóm tự đẳng cấu của nó. Vậy theo @thm:act-orbit-stabilizer, có $12!/95040 = 5040$ hệ trên 12 điểm cho trước. Tương tự, có $7!/168 = 30$ hệ $S(2, 3, 7)$ trên bảy điểm cho trước nếu hai hệ bất kỳ đều đẳng cấu, điều mà @exr:asm-seven-unique chứng minh.
:::

Với $t = 4$ và $t = 5$ và $t < k < v$, các hệ Steiner rất hiếm. Năm 2001, một bài báo về $S(5, 6, 12)$ viết rằng dường như người ta chỉ biết hữu hạn hệ với $t > 3$, và không biết hệ nào với $t > 5$ [@havlicek2001]. Mục tiếp theo kể lại điều gì đã thay đổi.

::: check chk:asm-witt
1. Có bao nhiêu phần tử của $M_{24}$ biến một bộ tám cho trước thành chính nó? Dùng sự kiện $M_{24}$ có thể biến mỗi bộ tám thành mỗi bộ tám khác.
2. Có bao nhiêu hệ Steiner $S(5, 8, 24)$ trên 24 điểm cho trước? Hãy cho kết quả dưới dạng một thương.
3. Một hoán vị của các vị trí biến mỗi khối trong 132 khối của $S(5, 6, 12)$ thành một khối và cố định các điểm $1, 2, 3, 4, 5$. Đó là hoán vị nào?
:::
