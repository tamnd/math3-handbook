---
title: Ghi chú
source: content/A4-rings/05-polynomial-rings/notes.md
source_hash: "90af5874"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các đa thức với hệ số nguyên và các đồng dư của chúng chiếm trọn Phần 2 của *Disquisitiones Arithmeticae* của Gauss [@gauss1801]. Trong điều 42 ông chứng minh rằng nếu hai đa thức monic với hệ số hữu tỉ không cùng có hệ số nguyên, thì tích của chúng không có hệ số nguyên. Đây là dạng của bổ đề Gauss trong @exr:pring-gauss-art42. Trong điều 43 ông chứng minh rằng một đồng dư bậc $m$ modulo một số nguyên tố có nhiều nhất $m$ nghiệm, và ông ghi công định lý này cho Lagrange. Chứng minh là chứng minh của @thm:pring-roots, viết bằng đồng dư.

Dạng hiện đại của bổ đề, với nội dung trên một UFD tùy ý, đến cùng với các vành trừu tượng của thế kỷ hai mươi. Định lý rằng $R[x]$ là một UFD khi $R$ là một UFD, và do đó phân tích duy nhất trong $\mathbb{Z}[x_1, \dots, x_n]$ và $F[x_1, \dots, x_n]$, ngày nay là nội dung chuẩn trong các giáo trình [@dummitfoote2004, Section 9.3].

## Đi tiếp từ đây

Chương 6 dùng bổ đề Gauss để kiểm tra tính bất khả quy của các đa thức trên $\mathbb{Z}$: bằng phép rút gọn modulo một số nguyên tố, và bằng tiêu chuẩn Eisenstein, mà chứng minh của nó là phép rút gọn của @sec:pring-gauss-lemma. Chương 11 chứng minh định lý cơ sở Hilbert: mọi iđêan của $F[x_1, \dots, x_n]$ đều hữu hạn sinh, dù nó không nhất thiết là iđêan chính. A5 Lý thuyết Galois ghép thêm các nghiệm của các đa thức bất khả quy trên $\mathbb{Q}$, và bổ đề Gauss cho phép nó làm việc với các hệ số nguyên và rút gọn chúng modulo các số nguyên tố.

Vành $F[x_1, \dots, x_n]$ là điểm khởi đầu của hình học đại số. Các iđêan nguyên tố của nó, chẳng hạn $(x^2 + y^2 - 1)$ trong @ex:pring-circle, mô tả các đường cong và mặt, và các iđêan tối đại $(x - a, y - b)$ của nó mô tả các điểm.

## Sách khác

[@dummitfoote2004, Chapter 9] trình bày cùng nội dung. Mục 9.1 bàn về vành đa thức và Mục 9.2 về vành đa thức trên một trường. Mục 9.3 chứng minh bổ đề Gauss và định lý UFD, và Mục 9.4 cho các phép kiểm tra tính bất khả quy. Sách chứng minh bổ đề theo cùng cách, bằng phép rút gọn modulo một số nguyên tố.
