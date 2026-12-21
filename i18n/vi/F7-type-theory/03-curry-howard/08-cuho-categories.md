---
title: "Liên kết: phạm trù"
source: content/F7-type-theory/03-curry-howard/08-cuho-categories.md
source_hash: "5b5a85b1"
translator: agent
reviewed_by: ""
---

Mục này gặp F6. Nó đọc phép tính λ có kiểu đơn giản với các tích như một phạm trù, trong đó các công thức là các vật và các hạng thức chứng minh là các cấu xạ. Sau đó nó phát biểu mặt thứ ba của sự tương ứng, do Lambek tìm ra. Các chương sau không phụ thuộc vào nó.

## Phạm trù {#sec:cuho-link-f6 link=F6}

Một [[category|phạm trù]] (@def:cat-category) có các vật, các cấu xạ giữa chúng, một cấu xạ đồng nhất trên mỗi vật, và một phép hợp thành có tính kết hợp. Các hạng thức chứng minh cho một phạm trù. Lấy các công thức không có $\vee$ và $\bot$ làm các vật, cùng với một công thức nữa là $\top$, kiểu có hạng thức đóng duy nhất $\langle\rangle$ và quy tắc rằng mọi hạng thức của $\top$ đều bằng $\langle\rangle$. Một cấu xạ từ $A$ tới $B$ là một hạng thức $M$ với $x : A \vdash M : B$, xét sai khác đẳng thức βη và sai khác tên của $x$, như trong [[beta-eta-conversion|phép chuyển đổi βη]] có thêm các quy tắc η cho các cặp: $\langle \operatorname{fst} M, \operatorname{snd} M \rangle = M$. Cấu xạ đồng nhất trên $A$ là biến $x$, và hợp thành của một cấu xạ $M$ từ $A$ tới $B$ và một cấu xạ $N$ từ $B$ tới $C$, với $y : B \vdash N : C$, là phép thế $N[y := M]$. Phép hợp thành có tính kết hợp vì phép thế có tính đó: $P[z := N][y := M] = P[z := N[y := M]]$ với một cấu xạ $P$ có $z : C \vdash P : D$, vì $P$ không có biến tự do nào ngoài $z$.

Trong phạm trù này công thức $A \wedge B$ là một tích của $A$ và $B$. Các phép chiếu là $\operatorname{fst} x$ và $\operatorname{snd} x$, và hai cấu xạ $M : C \to A$ và $N : C \to B$ cho cấu xạ $\langle M, N \rangle : C \to A \wedge B$. Đó là cấu xạ duy nhất có các hợp thành với các phép chiếu là $M$ và $N$, theo các quy tắc β $\operatorname{fst} \langle M, N \rangle = M$ và $\operatorname{snd} \langle M, N \rangle = N$ cho sự tồn tại và theo quy tắc η cho các cặp cho tính duy nhất. Công thức $\top$ là một vật cuối: có đúng một cấu xạ tới nó từ mỗi vật. Và $A \to B$ là một lũy thừa: một cấu xạ $M : C \wedge A \to B$ tương ứng với một cấu xạ $\lambda a{:}A.M[x := \langle z, a \rangle] : C \to (A \to B)$, dạng curry hóa của $M$, và sự tương ứng là một song ánh theo β và η. Một phạm trù có một vật cuối, các tích của hai vật bất kỳ và các lũy thừa là một *phạm trù đóng Descartes*. F6 định nghĩa nó trong Chương 10 của tập đó, với các tập và các hàm là ví dụ đầu tiên, trong đó $A \to B$ là tập mọi hàm từ $A$ tới $B$.

Vậy các hạng thức chứng minh tạo thành một phạm trù đóng Descartes. Còn hơn thế: nó là phạm trù đóng Descartes tự do trên các biến $p, q, r, \dots$. Lấy một phạm trù đóng Descartes bất kỳ và một cách chọn bất kỳ một vật cho mỗi biến. Khi đó có đúng một hàm tử từ phạm trù các hạng thức gửi mỗi biến tới vật của nó và bảo toàn vật cuối, các tích và các lũy thừa. Theo chiều kia, mọi phạm trù đóng Descartes đều có một ngôn ngữ nội tại: các vật của nó là các kiểu, các cấu xạ của nó là các hạng thức, và các đẳng thức của nó là các đẳng thức của phép tính có kiểu với một số tiên đề được thêm vào. Lambek và Scott cho cả hai chiều và các phát biểu chính xác [@lambek1986].

Khi đó sự tương ứng có ba mặt. Một công thức là một kiểu và một vật, và một chứng minh là một hạng thức và một cấu xạ. Chuẩn hóa chứng minh là việc tính một dạng chuẩn tắc của một hạng thức, việc này quyết định hai hạng thức có là các cấu xạ bằng nhau hay không. Phép tuyển và $\bot$ thêm các đối tích và một vật đầu, và phạm trù trở thành đóng song Descartes; khi đó các phép chuyển giao hoán của @sec:cuho-normalization là các đẳng thức mà các tính chất phổ dụng của các đối tích buộc phải có.
