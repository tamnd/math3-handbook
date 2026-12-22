---
title: "Vành Noether và vành Artin"
source: content/A7-commutative-algebra/03-noetherian-artinian/index.md
source_hash: "a0a233d1"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}$, một xích iđêan tăng $(12) \subsetneq (6) \subsetneq (3) \subsetneq (1)$ phải dừng, vì mỗi bước chia phần tử sinh cho một số lớn hơn $1$. Xích giảm thì khác: $(2) \supsetneq (4) \supsetneq (8) \supsetneq \cdots$ kéo dài mãi. Trong $\mathbb{Z}/12$ cả hai loại xích đều dừng, vì chỉ có sáu iđêan. Trong $k[x_1, x_2, \dots]$ không loại nào dừng (@fig:nart-opening).

::: figure fig:nart-opening {fig=a7-nart-opening width=0.95}
Các xích iđêan. Trong $\mathbb{Z}$, một xích tăng kết thúc tại toàn bộ vành, còn xích giảm gồm các lũy thừa của $2$ thì không bao giờ kết thúc. Trong $\mathbb{Z}/12$, cũng xích giảm đó dừng tại $(4)$, vì ở đó $8 = 2 \cdot 4$ và $4 = 2 \cdot 8$.
:::

Hai điều kiện về xích không ngang hàng nhau. Ta chứng minh rằng một vành có mọi xích giảm đều dừng là một vành có mọi xích tăng đều dừng và mọi iđêan nguyên tố đều tối đại. Một vành như vậy tách thành hữu hạn mảnh địa phương, mỗi mảnh ứng với một điểm của phổ. Mỗi mảnh có độ dài hữu hạn, và các độ dài, khi tính cùng với các trường thặng dư, cộng lại thành số chiều của một đại số hữu hạn chiều trên một trường. Về phía Noether, ta gặp quy nạp Noether và định lý Cohen, định lý cho phép kiểm tra điều kiện Noether chỉ trên các iđêan nguyên tố.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh rằng các thương, các địa phương hóa và các đại số hữu hạn sinh của một vành Noether đều là Noether, và lập luận bằng quy nạp Noether;
- kiểm tra một vành có là Noether hay không chỉ bằng cách xét các iđêan nguyên tố của nó;
- chứng minh rằng một vành là Artin đúng khi nó là Noether có số chiều $0$;
- tách một vành Artin như $\mathbb{Z}/360$ hoặc $\mathbb{F}_5[x]/(x^4 - 1)$ thành các vành địa phương, và tìm các phần tử lũy đẳng của nó;
- tính độ dài của một vành địa phương Artin như $k[x, y]/(x^2, xy, y^3)$;
- liên hệ số chiều của một đại số hữu hạn chiều trên một trường với các độ dài và các trường thặng dư của các nhân tử địa phương của nó.

## Kiến thức cần có

Từ A4 bạn cần các [[noetherian-ring|vành Noether]] cùng [[ascending-chain-condition|điều kiện dây chuyền tăng]], các [[artinian-ring|vành Artin]] và định lý cơ sở Hilbert (Chương 11), cùng các [[monomial-ideal|iđêan đơn thức]] (Chương 11). Từ A4 bạn cũng cần [[ring-chinese-remainder|định lý phần dư Trung Hoa]] và các [[idempotent-element|phần tử lũy đẳng]] (Chương 7). Từ A6 bạn cần [[module-length|độ dài]] của một môđun có [[finite-length-module|độ dài hữu hạn]] (Chương 9), các [[local-ring|vành địa phương]] (Chương 9) và [[jacobson-radical|căn Jacobson]] (Chương 12). Từ quyển này bạn cần [[nilradical|căn lũy linh]] và [[krull-dimension|chiều Krull]] (Chương 1), cùng [[ring-localization|địa phương hóa]] tại một iđêan nguyên tố (Chương 2). [[zorns-lemma|Bổ đề Zorn]] xuất hiện trong @sec:nart-cohen.
