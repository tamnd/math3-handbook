---
title: Vành Noether và định lý cơ sở Hilbert
source: content/A4-rings/11-noetherian-rings/index.md
source_hash: "cbbd6dc2"
translator: agent
reviewed_by: ""
---

Trong một miền iđêan chính, mọi iđêan có một phần tử sinh. Vành $F[x, y]$ các đa thức hai biến không thuộc loại này: iđêan $(x, y)$ cần hai phần tử sinh (@prop:pring-not-principal). Một iđêan của $F[x, y]$ có thể cần bao nhiêu phần tử sinh? Iđêan $(x, y)^n$ được sinh bởi $n + 1$ đơn thức $x^n, x^{n-1}y, \dots, y^n$, và không thể bỏ đơn thức nào trong số đó. Vậy không có cận nào. Nhưng mọi iđêan của $F[x, y]$ có một tập hữu hạn các phần tử sinh. Đây là định lý cơ sở Hilbert, và nó đúng cho đa thức với một số hữu hạn biến bất kỳ.

Trường hợp đơn giản nhất cho thấy ý tưởng. Một iđêan của $F[x, y]$ sinh bởi các đơn thức được vẽ thành một tập các điểm $(a, b)$ trong mặt phẳng, mỗi điểm ứng với một đơn thức $x^a y^b$ mà iđêan chứa. Cùng với mỗi điểm, nó chứa cả góc phần tư phía trên và bên phải điểm đó. Tập này trông như một hình bậc thang, và các phần tử sinh mà nó cần là các góc của hình bậc thang (@fig:noeth-opening). Một hình bậc thang trong góc phần tư chỉ có hữu hạn góc.

::: figure fig:noeth-opening {fig=a4-noeth-opening width=0.6}
Iđêan đơn thức $I = (x^5, x^3y, xy^2, y^4)$ của $F[x, y]$. Một điểm $(a, b)$ đại diện cho đơn thức $x^a y^b$. Miền tô đậm chứa các đơn thức của $I$, và bốn góc của nó là bốn phần tử sinh. Mười điểm nằm dưới hình bậc thang là các đơn thức ngoài $I$, và các lớp của chúng tạo thành một cơ sở của $F[x, y]/I$.
:::

Chương này bắt đầu từ một điều kiện mà Noether đặt làm nền móng của lý thuyết iđêan. Một vành thỏa *điều kiện dây chuyền tăng* khi mọi dây chuyền tăng các iđêan đều dừng. Điều kiện này tương đương với việc mọi iđêan đều hữu hạn sinh. Chương 4 đã dùng nó cho các miền iđêan chính để chứng minh tính phân tích duy nhất. Ở đây nó trở thành định nghĩa của vành Noether, và nó cũng áp dụng cho môđun.

Phần còn lại của chương dùng điều kiện này. Định lý cơ sở Hilbert nói rằng $R[x]$ là vành Noether khi $R$ là vành Noether. Bổ đề Dickson cho bức tranh hình bậc thang của các iđêan đơn thức. Một đa tạp, tức tập các không điểm chung của một số đa thức, là tập không điểm của hữu hạn đa thức trong số đó. Trong một miền Noether, mọi phần tử phân tích được thành các phần tử bất khả quy, dù không phải lúc nào cũng theo một cách duy nhất, và mọi iđêan là giao của hữu hạn iđêan nguyên sơ. Chương kết thúc với điều kiện dây chuyền giảm và các vành Artin. Một gói Go tính toán với các iđêan đơn thức.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu ba dạng tương đương của điều kiện dây chuyền tăng, và chứng minh rằng chúng tương đương;
- xác định một vành hay một môđun có phải là Noether hay không, dùng thương, môđun con, tính hữu hạn sinh và các ví dụ của chương;
- chứng minh định lý cơ sở Hilbert bằng các iđêan hệ số cao nhất, và suy ra rằng $F[x_1, \dots, x_n]$ và $\mathbb{Z}[x_1, \dots, x_n]$ là vành Noether;
- tìm các phần tử sinh tối tiểu và hình bậc thang của một iđêan đơn thức, và dùng bổ đề Dickson;
- mô tả tập không điểm của một vài đa thức, và giải thích vì sao hữu hạn phương trình định nghĩa được mọi đa tạp;
- chỉ ra rằng phân tích thành các phần tử bất khả quy tồn tại trong một miền Noether;
- nhận ra các iđêan nguyên sơ, và phân tích một iđêan của $\mathbb{Z}$ hay một iđêan đơn thức thành các iđêan nguyên sơ;
- phân biệt điều kiện dây chuyền tăng với điều kiện dây chuyền giảm, với ví dụ cho mỗi loại.

## Kiến thức cần có

Từ Chương 1 và 2, bạn cần [[ideal|iđêan]], [[generated-ideal|iđêan sinh bởi]] một tập, [[quotient-ring|vành thương]], [[prime-ideal|iđêan nguyên tố]] và [[maximal-ideal|iđêan tối đại]], cùng định lý tương ứng cho iđêan (@thm:rquo-correspondence). Từ Chương 4, bạn cần [[principal-ideal-domain|miền iđêan chính]], [[irreducible-element|phần tử bất khả quy]] và [[unique-factorization-domain|miền phân tích duy nhất]], cùng các dây chuyền iđêan chính của @lem:ufd-ascending-principal. Từ Chương 5, bạn cần [[polynomial-ring|vành đa thức]] một biến và nhiều biến. Từ Chương 8, bạn cần [[module|môđun]], [[submodule|môđun con]] và [[quotient-module|môđun thương]], cùng các định lý đẳng cấu cho môđun (@thm:modh-isomorphism-theorems). Từ A1, bạn cần [[vector-space|không gian vectơ]] và [[dimension|số chiều]].
