---
title: Ghi chú
source: content/A5-galois-theory/11-algebraic-closure/notes.md
source_hash: "d3343b41"
translator: agent
reviewed_by: ""
---

## Lịch sử

Liouville [@liouville1844] đưa ra những số siêu việt đầu tiên trong hai bài ghi chú năm 1844. Ông chứng minh rằng một số đại số bậc $d$ không bị tiến tới gần hơn $c/q^d$, và dựng những số như $\sum 10^{-k!}$ vi phạm mọi cận như vậy. Ông đưa ra các ví dụ dưới dạng cả liên phân số lẫn chuỗi. Năm 1851, ông công bố một bài báo dài hơn với chuỗi thập phân mà ngày nay được gọi là hằng số Liouville.

Năm 1874, Cantor [@cantor1874] chứng minh rằng các số đại số thực đếm được còn các số thực thì không. Cách liệt kê theo độ cao của ông là @exr:aclo-cantor-1874. Vậy các số siêu việt tồn tại, và hầu hết mọi số thực đều là số siêu việt, mà không cần gọi tên số nào. Lập luận đường chéo của @fig:aclo-diagonal xuất hiện muộn hơn, vào năm 1891.

Năm 1873, Hermite [@hermite1873] chứng minh $e$ siêu việt, bằng các xấp xỉ hữu tỉ của $e^x, e^{2x}, \dots$ có chung mẫu số. Năm 1882, Lindemann [@lindemann1882] mở rộng phương pháp đó để chứng minh $e^\alpha$ siêu việt với mọi $\alpha \neq 0$ đại số. Vì $e^{i\pi} = -1$, điều này chỉ ra rằng $\pi$ siêu việt, và không thể cầu phương hình tròn bằng thước và compa. Năm 1996, Nesterenko chứng minh $\pi$ và $e^\pi$ độc lập đại số. Câu hỏi $e$ và $\pi$ có độc lập đại số hay không vẫn còn mở.

Năm 1910, Steinitz [@steinitz1910] đặt nền móng cho lý thuyết trường trừu tượng. Ông chứng minh mọi trường đều có một bao đóng đại số, duy nhất sai khác một đẳng cấu, và ông đưa vào các cơ sở siêu việt và bậc siêu việt. Ông phân loại các trường đóng đại số theo đặc số và bậc siêu việt (@prop:aclo-closed-isomorphic). Ông dùng định lý sắp thứ tự tốt. Chứng minh của @thm:aclo-existence với một biến cho mỗi đa thức là của Artin, và có trong [@lang2002, Section V.2].

Năm 1876, Lüroth [@luroth1876] chứng minh định lý của ông cho các trường con của $\mathbb{C}(t)$. Steinitz mở rộng nó cho một trường $K$ bất kỳ. Năm 1894, Castelnuovo chứng minh một mặt đơn hữu tỉ trên $\mathbb{C}$ là hữu tỉ. Ở chiều ba, điều tương tự không còn đúng, như một số tác giả đã chỉ ra vào đầu những năm 1970.

## Đi tiếp về đâu

Chương 12 xây dựng lý thuyết Galois cho các mở rộng đại số vô hạn. Các nhóm $\operatorname{Gal}(\overline{\mathbb{F}}_p/\mathbb{F}_p)$ và $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ là các nhóm profinite với tôpô Krull, và các nhóm con đóng tương ứng với các trường trung gian. Nhóm thứ nhất được sinh về mặt tôpô bởi ánh xạ Frobenius của Mục 2. Nhóm thứ hai có không đếm được phần tử (@exr:aclo-galois-qbar) và vẫn chưa được hiểu rõ.

Bậc siêu việt là số chiều của hình học đại số. Một đa tạp trên $K$ có số chiều $\operatorname{trdeg}_K K(V)$, là bậc siêu việt của trường hàm của nó. Một đường cong là một đa tạp có số chiều 1, và định lý Lüroth nói rằng một đường cong bị đường thẳng phủ lên thì chính nó là một đường thẳng. Trường hàm của một đường cong elliptic có bậc siêu việt 1 nhưng không siêu việt thuần túy. Đây là chỗ T4 tiếp tục mạch này.

Các số đại số $\overline{\mathbb{Q}}$ và các vành số nguyên trong các trường con hữu hạn của nó là đối tượng của lý thuyết số đại số. Xấp xỉ Diophantine làm sắc nét cận của Liouville. Năm 1955, Roth chứng minh rằng với mọi số vô tỉ đại số $\alpha$ và mọi $\varepsilon > 0$, bất đẳng thức $|\alpha - p/q| < 1/q^{2 + \varepsilon}$ chỉ có hữu hạn nghiệm $p/q$.

Gói `transcend` liệt kê các số đại số thực theo độ cao, tính các tổng riêng của số của Liouville, và tìm bậc siêu việt bằng hạng của ma trận Jacobi. Trong Mathlib [@mathlib2026], `IsAlgClosed` là @def:aclo-closed, và `AlgebraicClosure K` là phép dựng của @thm:aclo-existence. `IsAlgClosure.equiv` cho tính duy nhất, và `IsAlgClosed.lift` cho việc mở rộng phép nhúng trong @thm:aclo-uniqueness. `Algebraic.countable` là @prop:aclo-countable. Vị từ `Liouville x` là @def:aclo-liouville, và `Liouville.transcendental` là @cor:aclo-liouville-transcendental. `liouvilleNumber m` là $\sum_{i \geq 0} m^{-i!}$, và `liouville_liouvilleNumber` chứng minh nó là một số Liouville. `AlgebraicIndependent` là @def:aclo-independent, và `IsTranscendenceBasis` cùng với `exists_isTranscendenceBasis` là @def:aclo-basis cùng với phần tồn tại của @thm:aclo-degree-invariant. `Algebra.trdeg` là bậc siêu việt. Phép phân loại @prop:aclo-closed-isomorphic là `IsAlgClosed.equivOfTranscendenceBasis`, và `IsAlgClosed.ringEquiv_of_equiv_of_char_eq` là hệ quả của nó cho các trường không đếm được có cùng lực lượng và cùng đặc số.

## Sách khác

[@lang2002, Chapters V and VIII] chứng minh sự tồn tại và tính duy nhất của bao đóng đại số bằng phép dựng của Artin, rồi trình bày các cơ sở siêu việt và bậc siêu việt. [@dummitfoote2004, Sections 13.4 and 14.9] trình bày bao đóng đại số, cơ sở siêu việt và bậc siêu việt, với $\mathbb{C}$ là ví dụ chính. Không cuốn nào chứng minh định lý Liouville. Về các số siêu việt, cuốn Introduction to the Theory of Numbers của Hardy và Wright chứng minh định lý Liouville và tính siêu việt của $e$ và $\pi$, trong Chương XI.
