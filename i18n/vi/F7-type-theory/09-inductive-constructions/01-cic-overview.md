---
title: "Từ khối lập phương đến Lean"
source: content/F7-type-theory/09-inductive-constructions/01-cic-overview.md
source_hash: "1b1792d7"
translator: agent
reviewed_by: ""
---

Phép tính các cấu trúc của @def:dept-coc có hai loại, $*$ và $\square$, và các kiểu duy nhất của nó là các loại, các biến, các phép áp dụng và các kiểu Π. Số tự nhiên, danh sách và đẳng thức phải được mã hóa trong nó bằng các mã hóa phi vị từ, như trong Hệ F, và các mã này không có nguyên lý quy nạp. Chương 8 thêm các kiểu quy nạp vào Lean dưới dạng các hằng mới với các quy tắc riêng của chúng. **Phép tính các cấu trúc quy nạp** là phép tính các cấu trúc với ba bổ sung. Nó có một phân cấp các vũ trụ phía trên `Prop`, một môi trường toàn cục gồm các hằng chứa các định nghĩa và các khai báo quy nạp, và các bước ι cùng các bước δ trong phép chuyển đổi.

Coquand và Huet định nghĩa phép tính các cấu trúc [@coquand1988]. Coquand và Paulin thêm các kiểu quy nạp vào nó [@coquand1990], và Lean có cùng phần lõi đó [@demoura2021]. @fig:cic-family vẽ ra cả họ.

::: figure fig:cic-family {fig=f7-cic-family width=1.0}
Họ của phép tính này. Phép tính các cấu trúc là một góc của khối lập phương λ. Các kiểu quy nạp và các vũ trụ cho ta phép tính các cấu trúc quy nạp, và Coq cùng Lean là hai phiên bản của nó.
:::

Hai hệ khác nhau ở bốn chỗ. Thứ nhất, Coq có các loại `Prop`, `Set` và `Type i` với $\mathrm{Type}\,i \subseteq \mathrm{Type}\,(i+1)$, nên một kiểu của một vũ trụ cũng là một kiểu của mỗi vũ trụ lớn hơn; đó là tính tích lũy. Lean có các loại $\mathrm{Sort}\,u$ không có tính tích lũy: mỗi kiểu có đúng một loại. Thứ hai, đệ quy. Trong Coq một hàm đệ quy là một điểm bất động `fix` với một phép so khớp mẫu, và nhân kiểm tra một điều kiện canh trên các lời gọi đệ quy của nó. Trong Lean nhân chỉ biết các hàm đệ quy nguyên thủy (@prop:indt-compile). Thứ ba, chứng minh. Trong Lean hai chứng minh của cùng một mệnh đề bằng nhau theo định nghĩa, còn trong Coq thì không. Thứ tư, Lean thêm các kiểu thương vào nhân, một chủ đề của Chương 12.

Chương này đi theo Lean ở những chỗ hai hệ khác nhau, với điều kiện canh của Coq ở @sec:cic-recursion. Các vũ trụ và tính không phân biệt chứng minh là chủ đề của Chương 10. Ở đây một vũ trụ là một con số, như trong nhân của chương này, và Lean còn có các biến vũ trụ.
