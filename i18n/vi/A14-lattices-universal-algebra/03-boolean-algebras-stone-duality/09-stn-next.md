---
title: "Đối ngẫu Stone đi về đâu"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/09-stn-next.md
source_hash: "e6cf25c1"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các kết quả và các mối liên hệ mà không chứng minh.

Các ánh xạ $A \mapsto S(A)$ và $h \mapsto h^*$ biến các đại số Boole thành các không gian Boole, và theo @thm:stn-maps, chúng đảo ngược phép hợp thành. Các ánh xạ $X \mapsto \operatorname{Clop} X$ và $f \mapsto f^{-1}$ đi theo chiều ngược lại. Theo @thm:stn-stone-space và @thm:stn-recover, mỗi vòng đi và về cho lại một đối tượng đẳng cấu, và các đẳng cấu $a \mapsto \widehat{a}$ và $\varepsilon$ tương thích với mọi ánh xạ. Theo ngôn ngữ của F6, đối ngẫu Stone là một tương đương đối ngẫu giữa phạm trù các đại số Boole và phạm trù các không gian Boole.

Mathlib có các phạm trù `BoolAlg` của các đại số Boole và `FinBoolAlg` của các đại số Boole hữu hạn. Hàm tử `fintypeToFinBoolAlgOp` của nó biến một kiểu hữu hạn $X$ thành tập lũy thừa của $X$, đó là trường hợp hữu hạn của $\operatorname{Clop}$. Mathlib định nghĩa `Profinite` là phạm trù các không gian Hausdorff compact hoàn toàn không liên thông, và theo @prop:stn-boolean-space, đó chính là các không gian Boole. Mathlib cũng chứng minh, với tên `Profinite.asLimit`, rằng mỗi không gian như vậy là giới hạn của các thương rời rạc hữu hạn của nó. Cuốn sách này không tìm thấy dạng nào của @thm:stn-stone-space hay @thm:stn-maps trong Mathlib ở commit fc4f59e577f [@mathlib2026].

Đối ngẫu Stone cũng có tác dụng trong lý thuyết ôtômat. Các ngôn ngữ chính quy trên một bảng chữ cái hữu hạn lập thành một đại số Boole. Gehrke, Grigorieff và Pin nhắc lại rằng không gian Stone của nó là không gian các *từ tiền hữu hạn*, một nhận xét của Almeida và của Pippenger. Gọi một tập các ngôn ngữ chính quy là một dàn ngôn ngữ khi nó đóng đối với hợp hữu hạn và giao hữu hạn. Họ đã chứng minh rằng một tập các ngôn ngữ chính quy là một dàn ngôn ngữ khi và chỉ khi nó được định nghĩa bởi một tập các phương trình tiền hữu hạn $u \to v$. Họ cũng chứng minh rằng phép nhân các từ tiền hữu hạn đối ngẫu với các phép toán thặng dư trên các ngôn ngữ chính quy [@gehrkegrigorieffpin2008, p. 1].

Chương 4 bỏ phần bù. Một dàn phân phối bị chặn cũng có một không gian các lọc nguyên tố, nhưng không gian đó cần một thứ tự cùng với một tôpô. Kết quả là đối ngẫu Priestley, và @thm:mdi-prime-ideal đóng vai trò của bổ đề siêu lọc.

::: check chk:stn-next

1. Định lý nào của chương này nói rằng ánh xạ $X \mapsto \operatorname{Clop} X$ không làm mất thông tin nào về một không gian Boole?
2. Một đại số Boole có $8$ phần tử. Đối tượng nào của `Profinite` trong Mathlib là không gian Stone của nó?
:::
