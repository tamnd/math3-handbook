---
title: "Những bảng nào là như nhau?"
source: content/F11-homotopy-type-theory/11-structure-identity-principle/01-sipr-opening.md
source_hash: "d4bbe6b4"
translator: agent
reviewed_by: ""
---

Hãy nhìn bốn bảng của @fig:sipr-tables. Mỗi bảng là bảng của một nhóm có bốn phần tử, và mỗi bảng dùng các tên riêng của nó. Các bảng này cho thấy bao nhiêu nhóm khác nhau?

Câu hỏi có hai câu trả lời. Như các tập hợp có phép toán, bốn bảng là bốn đối tượng khác nhau: các phần tử của chúng có tên khác nhau, và ngay cả $T_3$ và $T_4$, trông giống nhau, cũng có các phần tử khác nhau. Sai khác một phép đặt lại tên thì có hai nhóm. Phép đặt lại tên $0 \mapsto 1$, $1 \mapsto i$, $2 \mapsto -1$, $3 \mapsto -i$ chuyển bảng $T_1$ thành bảng $T_2$, và phép đặt lại tên $1 \mapsto e$, $3 \mapsto a$, $5 \mapsto b$, $7 \mapsto c$ chuyển $T_3$ thành $T_4$. Không có phép đặt lại tên nào chuyển $T_1$ thành $T_3$. Trong $T_1$, phần tử $1$ cần bốn bước để quay về $0$, còn trong $T_3$, bình phương của mỗi phần tử là đơn vị $1$. Một phép đặt lại tên tôn trọng các bảng thì giữ sự khác biệt này (@prop:grp-isomorphism-invariants).

Một nhà toán học đưa ra câu trả lời thứ hai mà không ngập ngừng. Bà nói “nhóm cyclic cấp $4$” và “nhóm bốn Klein”, như thể mỗi nhóm là một đối tượng. Rồi bà chứng minh một sự kiện cho một bảng và dùng nó cho mọi bảng cùng loại. Lý thuyết tập hợp không cho quy tắc nào cho bước này. Nó chỉ nói rằng một đẳng cấu mang theo mỗi tính chất mà chứng minh kiểm tra, và chứng minh phải kiểm tra lại điều này cho từng tính chất.

Toán học đơn trị biến thói quen này thành một định lý. Một nhóm là một phần tử của kiểu $\mathrm{Group}_{\mathcal{U}_i}$ của @ex:ntyp-groups. Một đường giữa hai nhóm trong kiểu này cũng chính là một đẳng cấu nhóm (@cor:sipr-groups). Vậy kiểu các nhóm có bốn phần tử có đúng hai phần, sai khác các đường, và một tính chất của các nhóm chuyển dọc theo mỗi đường bằng phép vận chuyển. Các phép đặt lại tên không mất đi. Có hai đường từ $T_1$ tới $T_2$, mỗi phép đặt lại tên cho một đường, và có sáu đường từ $T_3$ tới $T_4$. @sec:sipr-algebra đếm chúng.

Chương này chứng minh điều đó qua bốn bước. @sec:sipr-precategories định nghĩa các tiền phạm trù và các đẳng cấu của chúng. @sec:sipr-univalent đòi hỏi các đường giữa các vật là các đẳng cấu, và chứng minh điều này cho các tập hợp. @sec:sipr-principle nâng kết quả từ các tập hợp lên các tập hợp có cấu trúc. @sec:sipr-algebra áp dụng kết quả cho nhóm, thứ tự và không gian. Ba mục cuối nghiên cứu các hàm tử, các tương đương và bổ sung đầy đủ của một tiền phạm trù.

::: check chk:sipr-opening

1. Tìm nghịch đảo của $i$ trong $T_2$, và nghịch đảo của $3$ trong $T_3$.
2. Phần tử nào của $T_1$ được đưa tới $-i$ qua phép đặt lại tên trong bài? Có một phép đặt lại tên thứ hai từ $T_1$ tới $T_2$ tôn trọng các bảng không?
3. Các bảng $T_3$ và $T_4$ cho thấy cùng một mẫu màu. Chúng có phải là cùng một phần tử của một tập các bảng không?
:::
