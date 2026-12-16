---
title: "Chọn: tổ hợp"
source: content/S21-counting-and-probability/03-choosing-subsets/index.md
source_hash: "b544a122"
translator: agent
reviewed_by: ""
---

Hai câu lạc bộ, mỗi câu lạc bộ có 10 thành viên. Câu lạc bộ thứ nhất chọn 3 thành viên vào một ban. Câu lạc bộ thứ hai chọn một chủ nhiệm, một thư ký và một thủ quỹ, là ba người khác nhau. Hai câu lạc bộ có cùng số cách chọn không?

::: figure fig:cmb-opening {fig=s21-cmb-opening width=0.9}
Bên trái là $3! = 6$ danh sách của ba người $A$, $B$ và $C$ làm chủ nhiệm, thư ký và thủ quỹ. Bên phải là một ban $\{A, B, C\}$. Cả sáu danh sách cho cùng một ban.
:::

Câu lạc bộ thứ hai điền ba chức vụ theo thứ tự, nên theo Chương 2 có $10 \cdot 9 \cdot 8 = 720$ cách chọn. Câu lạc bộ thứ nhất không xếp ban của mình theo thứ tự. Mỗi ban ba người xuất hiện trong danh sách 720 đúng $3! = 6$ lần, như @fig:cmb-opening cho thấy. Vậy câu lạc bộ thứ nhất chỉ có $\frac{720}{6} = 120$ cách chọn. Chương này biến phép chia đó thành một công thức, và dùng nó để đếm các bộ bài trên tay, các ban và các cách chia kẹo.

::: note {for=teachers}
Bước khó nhất trong một bài toán đếm đến trước mọi công thức. @sec:cmb-order bắt đầu bằng một phép thử: viết hai đối tượng mà bạn đếm, có cùng các thành phần nhưng theo thứ tự khác nhau, và quyết định xem chúng có phải là cùng một đối tượng không. @sec:cmb-formula định nghĩa các tổ hợp và hệ số nhị thức $\binom{n}{k}$, và chứng minh công thức của nó theo hai cách: bằng phép chia, và bằng một phép ghép với các xâu gồm Y và N. @sec:cmb-symmetry chứng minh $\binom{n}{k} = \binom{n}{n - k}$ bằng cách ghép mỗi cách chọn với các đồ vật mà nó bỏ ra. @sec:cmb-mixed kết hợp các tổ hợp với hai quy tắc của Chương 1. @sec:cmb-stars chia các đồ vật giống nhau bằng phương pháp chia kẹo. Hãy để học sinh áp dụng phép thử thành tiếng ở mỗi bài tập trước khi chọn một công thức.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. quyết định thứ tự có quan trọng trong một phép đếm hay không, bằng phép thử của @sec:cmb-order;
2. tính số $\binom{n}{k}$ các cách chọn $k$ đồ vật từ $n$ đồ vật;
3. chứng minh các đẳng thức của hệ số nhị thức bằng một phép đếm;
4. kết hợp các cách chọn bằng quy tắc nhân và quy tắc cộng;
5. đếm các cách chia những đồ vật giống nhau cho nhiều người.

## Những gì bạn cần

Từ Chương 1, bạn cần [[multiplication-principle]], [[addition-principle]] và các [[school-subset|tập con]] của một tập. Từ Chương 2, bạn cần các [[k-permutation|chỉnh hợp]] chập $k$ của $n$ đồ vật (@thm:pmn-some), [[n-factorial|giai thừa]] và các từ có chữ cái lặp lại (@thm:pmn-repeats).
