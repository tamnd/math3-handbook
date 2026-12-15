---
title: Ghi chú
source: content/F2-logic/03-propositional-deduction/notes.md
source_hash: "9fd00c98"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn *Begriffsschrift* năm 1879 của G. Frege đưa ra ngôn ngữ hình thức đầu tiên cho logic với phép kéo theo, phép phủ định và các lượng từ, cùng các tiên đề và quy tắc chứng minh [@frege1879]. Phần mệnh đề của nó có sáu tiên đề của @exr:pnd-frege và modus ponens. Hệ Hilbert của @sec:pnd-hilbert có dạng này. Các hệ như vậy có ít quy tắc, điều này làm cho các định lý về chúng có chứng minh ngắn, nhưng các phép suy dẫn của chúng dài và không đi theo cách một nhà toán học lập luận.

G. Gentzen công bố suy diễn tự nhiên vào năm 1935 [@gentzen1935]. Mục đích của ông là một phép tính gần với lập luận thực tế, với các giả thiết được đặt ra rồi sau đó được rút bỏ. Ông cho mỗi phép nối các quy tắc để đưa nó vào và để dùng nó, và ông viết các phép suy dẫn thành các cây với các giả thiết có nhãn, như trong @sec:pnd-trees. Phép tính trực giác NJ và phép tính cổ điển NK của ông là hai hệ của @sec:pnd-classical, sai khác ở cách xử lý phép phủ định (@exr:pnd-gentzen). Trong cùng bài báo đó ông đưa ra phép tính sequent của @sec:pnd-hilbert, ở một dạng trực giác LJ và một dạng cổ điển LK [@gentzen1935].

Năm 1969 W. A. Howard viết một bản thảo ghép các phép suy dẫn của suy diễn tự nhiên với các hạng thức của phép tính lambda có kiểu, và nó được in năm 1980 [@howard1980]. Sự tương ứng này là lý do Lean có thể kiểm tra chứng minh dưới dạng hạng thức, như trong @sec:pnd-lean.

## Đi tiếp từ đây

Chương 4 chứng minh rằng $\Gamma \vdash \varphi$ đúng khi và chỉ khi $\Gamma \models \varphi$, và nó dùng @prop:pnd-finite-assumptions để chứng minh tính compact. Chương đó cũng đưa ra bảng ba giá trị chân lý cho thấy $\nvdash_{\mathrm{i}} p \vee \neg p$. Chương 6 thêm các quy tắc cho lượng từ vào hệ của chương này, và mở rộng gói examples/F2/nd. F4 dùng các quy tắc của chương này dưới dạng hạng thức và tactic của Lean, và F7 phát triển sự tương ứng giữa phép suy dẫn và hạng thức trong lý thuyết kiểu. F13 nghiên cứu các phép suy dẫn không có đường vòng và phép tính sequent.

## Sách khác

Cuốn *Logic and Structure* của D. van Dalen [@vandalen2013] dùng suy diễn tự nhiên dạng cây xuyên suốt, và có một chương về logic trực giác với các mô hình Kripke và định lý Glivenko. Cuốn *A Mathematical Introduction to Logic* của H. Enderton [@enderton2001] dùng một hệ Hilbert cho logic bậc nhất với modus ponens là quy tắc duy nhất, và chứng minh định lý suy diễn cho nó.
