---
title: "Siêu tích và định lý Łoś"
source: content/F8-model-theory/03-ultraproducts/index.md
source_hash: "408a8331"
translator: agent
reviewed_by: ""
---

Ta lấy một phần dư theo mỗi số nguyên tố: một số theo môđun 2, một số theo môđun 3, một số theo môđun 5, và cứ như thế. Ta cộng và nhân hai danh sách như vậy theo từng số nguyên tố. Danh sách $1, 1, 1, \dots$ cộng với chính nó là hai lần của 1 trong mỗi hàng của @fig:ulpr-opening. Trong mỗi hàng trừ hàng đầu tiên, danh sách tổng này có nghịch đảo. Hàng của số 2 làm hỏng quy luật, vì trong hàng ấy $1 + 1 = 0$.

::: figure fig:ulpr-opening {fig=f8-ulpr-opening width=0.95}
Các trường có $p$ phần tử, với tám số nguyên tố đầu tiên, mỗi hàng một trường. Mỗi cột là một danh sách có một phần dư cho mỗi số nguyên tố. Danh sách $h$ thỏa mãn $h \cdot (1 + 1) = 1$ trong mọi hàng trừ hàng đầu tiên. Danh sách $s$ thỏa mãn $s^2 = -1$ trong các hàng tô màu, và bằng 0 trong các hàng khác, nơi $-1$ không phải là số chính phương. Hình vẽ cho thấy tám hàng trong số vô hạn hàng, và không có gì trong hình quyết định được tập các hàng tô màu có lớn hay không.
:::

Vì vậy, ta hãy thỏa thuận xem những tập hàng nào là *lớn*, và coi hai danh sách là bằng nhau khi chúng trùng nhau trong một tập hàng lớn. Nếu các tập lớn là các phần tử của một siêu lọc, thì các lớp danh sách tạo thành một trường. Đó là siêu tích của F2, và định lý Łoś cho biết những câu nào đúng trong siêu tích: những câu đúng trong một tập hàng lớn. Nếu mọi tập hàng hữu hạn đều nhỏ, thì hàng của số 2 không được tính đến, và $1 + 1$ có nghịch đảo. Cũng vì lý do đó, không số nguyên tố nào bằng không trong trường mới, mặc dù mỗi số nguyên tố bằng không trong một hàng.

Chương này dùng cách xây dựng ấy như một công cụ. Mục 3.1 và 3.2 xét trường trong hình vẽ và bổ sung các tập định nghĩa được vào định lý. Mục 3.3 và 3.4 chỉ ra rằng siêu tích rất lớn, và siêu tích giải được đồng thời một số đếm được các điều kiện nếu mỗi phần hữu hạn của chúng có nghiệm. Mục 3.5 cho biết những lớp cấu trúc nào có tiên đề, và Mục 3.6 so sánh hai cấu trúc qua các siêu lũy thừa của chúng. Ba mục cuối đi tới các cấu trúc vô hạn trông như hữu hạn, tới các số $p$-adic, và tới các số vô cùng bé.

## Mục tiêu

Sau chương này bạn có thể:

- dùng định lý Łoś để quyết định xem một câu có đúng trong một siêu tích hay không;
- chứng minh rằng một câu trả lời phụ thuộc vào siêu lọc;
- tìm số phần tử của một siêu tích của các cấu trúc đếm được;
- giải đồng thời một số đếm được các điều kiện trong một siêu tích;
- chỉ ra rằng một lớp cấu trúc không có tiên đề bậc nhất;
- dựng một đẳng cấu giữa hai siêu lũy thừa, nếu giả thuyết continuum đúng;
- chứng minh rằng một cấu trúc là giả hữu hạn, hoặc không phải là giả hữu hạn;
- nói rõ định lý Ax-Kochen cho ta điều gì về các dạng trên các số $p$-adic;
- chứng minh một định lý của giải tích bằng các số vô cùng bé.

## Kiến thức cần có

Từ F2, bạn cần [[ultraproduct|siêu tích]] (@def:lsk-ultraproduct), [[los-theorem|định lý Łoś]] (@thm:lsk-los) và [[compactness-theorem|định lý compact]] (@thm:lsk-compactness). Từ F3, bạn cần [[set-ultrafilter|các siêu lọc]] trên một tập (@def:club-ultrafilter) và phép tính trên các bản số vô hạn (@thm:crd-hessenberg). Từ Chương 1, bạn cần tên của các phần tử (@def:mstr-expansion) và [[partial-elementary-map|các ánh xạ sơ cấp bộ phận]] (@def:mstr-partial-elementary). Các ví dụ dùng các trường hữu hạn (@prop:ffld-generators, @thm:ffld-uniqueness), phần tử nguyên thủy (@thm:sepn-primitive-element) và [[algebraically-closed-field|các trường đóng đại số]] (@prop:mstr-spectra). Mục cuối cùng dùng cận trên nhỏ nhất và tính liên tục từ N1 (@def:reals-complete-field, @def:continuous-at).
