---
title: "Định lý Dirichlet về các phần tử khả nghịch"
source: content/T2-algebraic-number-theory/07-unit-theorem/index.md
source_hash: "b02a8661"
translator: agent
reviewed_by: ""
---

Một vành các số nguyên có bao nhiêu phần tử khả nghịch? Trong $\mathbb{Z}[\sqrt{-5}]$ có hai, $1$ và $-1$. Trong $\mathbb{Z}[\sqrt2]$ có vô hạn. Phần trên của @fig:unth-opening cho thấy một số trong chúng, và ta không thấy quy luật đơn giản nào của các khoảng cách. Nhưng các lôgarit của giá trị tuyệt đối của chúng, ở phần dưới, là các điểm cách đều trên một đường thẳng. Vậy một phần tử khả nghịch, $1 + \sqrt2$, cho tất cả chúng.

::: figure fig:unth-opening {fig=t2-unth-opening width=0.85}
Ở trên, các phần tử khả nghịch dương $u = (1 + \sqrt2)^k$ của $\mathbb{Z}[\sqrt2]$ với $-3 \leq k \leq 3$, vẽ thành các điểm $(u, u')$ của mặt phẳng, trong đó $u'$ là liên hợp của $u$. Chúng nằm trên các hypebol $xy = 1$ và $xy = -1$. Ở dưới, các số $\log\lvert u\rvert$. Chúng là các bội của $\log(1 + \sqrt2) = 0.881\ldots$.
:::

Chương này chứng minh rằng bức tranh giống như vậy trong mọi trường số. Các lôgarit của các giá trị tuyệt đối tại các phép nhúng của $K$ biến các phần tử khả nghịch thành một dàn. Đường thẳng của hình trở thành một không gian có số chiều $r = r_1 + r_2 - 1$, nên $r$ phần tử khả nghịch cùng với các căn của đơn vị cho mọi phần tử khả nghịch. Chứng minh là một áp dụng của định lý Minkowski cho các hộp dài và mảnh. Sau đó ta học cách tìm những phần tử khả nghịch như vậy và cách chứng minh rằng một phần tử khả nghịch tìm được không phải là lũy thừa của một phần tử nhỏ hơn. Thể tích của một ô của dàn, sai khác một nhân tử hằng số, là số điều chỉnh. Ở cuối chương, ta cho phép các mẫu số từ một tập hữu hạn các số nguyên tố, và ta giải các phương trình: $x + y = 1$ trong các số như vậy, và $\operatorname{N}(\alpha) = m$ trong một vành các số nguyên.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm hạng của nhóm các phần tử khả nghịch của một trường số từ ký số của nó;
- giải thích vì sao các lôgarit của các phần tử khả nghịch tạo thành một dàn, và định lý Minkowski được dùng ở đâu;
- tính một số điều chỉnh, và dùng nó để so sánh hai hệ phần tử khả nghịch;
- tìm một phần tử khả nghịch từ hai phần tử sinh của cùng một iđêan, và chứng minh rằng nó là cơ bản trong một trường bậc ba có một phép nhúng thực;
- so sánh các phần tử khả nghịch của một trường CM với các phần tử khả nghịch của trường con thực của nó;
- mô tả các phần tử $S$-khả nghịch, và tìm mọi nghiệm của $x + y = 1$ với một tập $S$ nhỏ;
- viết các nghiệm của một phương trình chuẩn thành hữu hạn lớp.

## Kiến thức cần có

Từ tập này, bạn cần [[signature-number-field|ký số]] (Chương 1) và định lý Kronecker về các số nguyên đại số có các liên hợp nằm trong đĩa đơn vị (Chương 1). Bạn cũng cần biệt thức của một cơ sở lũy thừa (Chương 2), [[norm-of-ideal|chuẩn của một iđêan]] (Chương 3), và các [[euclidean-lattice|dàn]] cùng với hộp có các cận cho trước (Chương 5). Phần về các phần tử $S$-khả nghịch dùng việc nhóm lớp là hữu hạn (Chương 6). Từ A3, bạn cần các [[free-abelian-group|nhóm abel tự do]] và hạng của chúng (Chương 8). Từ T1, bạn cần phương trình Pell (Chương 8), là trường hợp đầu tiên của lý thuyết.

Trong chương này $K$ là một trường số có bậc $n$ và ký số $(r_1, r_2)$, và $r = r_1 + r_2 - 1$. Một *phần tử khả nghịch của $K$* nghĩa là một phần tử khả nghịch của $\mathcal{O}_K$.
