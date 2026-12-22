---
title: "Ghi chú"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/notes.md
source_hash: "56288066"
translator: agent
reviewed_by: ""
---

## Lịch sử

Dedekind gắn biệt thức với một trường chứ không chỉ với một phương trình. Năm 1878 ông nghiên cứu chỉ số của một số nguyên $\theta$, và ông chỉ ra cách một đa thức quyết định một số nguyên tố có chia hết chỉ số này hay không [@dedekind1878]. Đa thức bậc ba $x^3 - x^2 - 2x - 8$ của @ex:nrmd-dedekind là ví dụ của ông. Ông tính biệt thức $-2012$ của các lũy thừa của một nghiệm và biệt thức $-503$ của trường, mà ông gọi là *Grundzahl* (số cơ bản) của trường, và ông chứng tỏ rằng mọi chỉ số đều chẵn. Về sau Hensel nghiên cứu những số nguyên tố chia hết mọi chỉ số của một trường [@hensel1894].

Dấu của biệt thức bắt nguồn từ Brill, trong một bài báo năm 1877 về biệt thức của một phương trình [@brill1877]. Bài báo của Stickelberger với thặng dư modulo $4$ nằm trong kỷ yếu của Đại hội Toán học Quốc tế đầu tiên, tổ chức tại Zürich năm 1897 [@stickelberger1897]. Bài giảng đã được thông báo, nhưng không có thời gian cho nó.

Với một đa thức ngẫu nhiên, điều kiện của @cor:nrmd-squarefree thường đúng, nhưng khó chứng minh rằng nó đúng vô hạn lần ở một bậc cho trước. Kedlaya đã cho một cách xây dựng với mọi bậc, và cả với mọi số nghiệm thực mà bậc đó cho phép [@kedlaya2012].

## Đi tiếp từ đây

Chương 4 giải thích những số nguyên tố nào chia hết $d_K$. Đó là những số nguyên tố mà iđêan của nó trong $\mathcal{O}_K$ có một nhân tử lặp. Cùng chương đó dùng chỉ số để phân tích các số nguyên tố, và chứng tỏ rằng trường bậc ba của Dedekind không có cơ sở nguyên lũy thừa nào. Trong Chương 5 số $\sqrt{\lvert d_K\rvert}$ là thể tích của một ô của một dàn, sai khác một lũy thừa của $2$, như trong @fig:nrmd-area. Chương 9 tìm biệt thức của mọi trường chia đường tròn.

Trong Mathlib [@mathlib2026] biệt thức của một họ phần tử là `Algebra.discr`, và $d_K$ là `NumberField.discr`. Định lý `NumberField.discr_eq_discr` nói rằng mọi cơ sở nguyên cho cùng một số. @prop:nrmd-square là `Algebra.discr_eq_det_embeddingsMatrixReindex_pow_two`, và dạng chuẩn của @prop:nrmd-power-basis là `Algebra.discr_powerBasis_eq_norm`. Phép thử phần tử khả nghịch trong @prop:nrmd-units là `NumberField.isUnit_iff_norm`, và @prop:nrmd-sign là `NumberField.sign_discr`.

## Sách khác

[@marcus2018, Chapter 2] trình bày biệt thức, các cơ sở nguyên và các trường hợp thành trong một chương, với nhiều bài tập. [@stewarttall2015] tính các cơ sở nguyên bằng cùng phép thử tại một số nguyên tố và có thêm nhiều ví dụ nhỏ. [@neukirch1999, Chapter I] ngắn hơn, và đặt biệt thức vào khung cảnh tổng quát của các mở rộng vành nguyên.
