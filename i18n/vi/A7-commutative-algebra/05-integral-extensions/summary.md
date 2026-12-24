---
title: "Tóm tắt"
source: content/A7-commutative-algebra/05-integral-extensions/summary.md
source_hash: "20cda901"
translator: agent
reviewed_by: ""
---

- Một phần tử $b \in B$ nguyên trên $A$ khi nó là nghiệm của một đa thức monic trên $A$. Điều này xảy ra đúng khi $A[b]$ là một $A$-môđun hữu hạn, hay khi $b$ tác động trên một $A[b]$-môđun trung thành hữu hạn trên $A$ (@thm:intx-integral-criteria). Chứng minh dùng mẹo định thức (@lem:intx-determinant-trick).
- Tổng và tích của các phần tử nguyên là nguyên, và các mở rộng nguyên hợp thành được theo tháp (@prop:intx-tower). Vậy bao đóng nguyên của $A$ trong $B$ là một vành con.
- Một miền phân tích duy nhất thì đóng nguyên (@prop:intx-ufd-normal). Bao đóng nguyên của $\mathbb{Z}$ trong $\mathbb{Q}(\sqrt d)$ là $\mathbb{Z}[\sqrt d]$ khi $d \equiv 2, 3 \pmod 4$ và là $\mathbb{Z}[(1 + \sqrt d)/2]$ khi $d \equiv 1 \pmod 4$ (@prop:intx-quadratic).
- Bao đóng nguyên giao hoán với phép địa phương hóa, và tính đóng nguyên là một tính chất địa phương (@prop:intx-normal-local).
- Trong một mở rộng nguyên của các miền nguyên, $A$ là một trường đúng khi $B$ là một trường (@prop:intx-field). Tính nằm trên, tính không so sánh được và tính đi lên đúng cho mọi mở rộng nguyên (@thm:intx-lying-over, @prop:intx-incomparability, @thm:intx-going-up), nên $\dim B = \dim A$ (@cor:intx-dimension).
- Tính đi xuống đúng với một mở rộng nguyên $A \subseteq B$ khi $B$ là một miền nguyên và $A$ đóng nguyên (@thm:intx-going-down). Nếu thiếu điều kiện thứ hai, nó có thể sai (@exr:intx-going-down-fails).
- Trên một số nguyên tố $p$, vành $\mathbb{Z}[i]$ có một iđêan nguyên tố khi $p = 2$, hai khi $p \equiv 1 \pmod 4$, và một khi $p \equiv 3 \pmod 4$. Thớ được đọc ra từ $x^2 + 1$ modulo $p$, và $efg = 2$ (@prop:intx-gaussian-fibres).
- Cho $A$ là một miền Noether đóng nguyên, và $L$ là một mở rộng hữu hạn tách được của trường các thương của nó. Bao đóng nguyên của $A$ trong $L$ là một $A$-môđun hữu hạn (@thm:intx-finite-closure). Chứng minh dùng dạng vết, một dạng không suy biến (@lem:intx-trace-form).
- Biệt thức của $\mathbb{Z}[\sqrt d]$ là $4d$, và biệt thức của $\mathbb{Z}[(1 + \sqrt d)/2]$ là $d$. Một vành con có chỉ số $m$ có biệt thức gấp $m^2$ lần (@prop:intx-discriminant).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{A}$ | bao đóng nguyên của một miền nguyên $A$ trong trường các thương của nó | @sec:intx-closure |
| $\mathcal{O}$ | bao đóng nguyên của $\mathbb{Z}$ trong $\mathbb{Q}(\sqrt d)$ | @sec:intx-closure |
| $\operatorname{disc}(w_1, \dots, w_n)$ | biệt thức của một cơ sở, $\det(\operatorname{Tr}(w_i w_j))$ | @sec:intx-finite |
| $\mathcal{O}_L$ | vành các số nguyên của một trường số $L$ | @sec:intx-closure |
