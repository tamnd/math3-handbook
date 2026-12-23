---
title: "Các sàng khác"
source: content/T3-analytic-number-theory/10-large-sieve/10-anls-link-t9.md
source_hash: "7fcdb719"
translator: agent
reviewed_by: ""
---

Mục này nhìn trước tới tập T9 (Phương pháp sàng), một tập đã có trong kế hoạch. Các chương sau không cần mục này.

## Các sàng của Brun và Selberg {#sec:anls-t9-link}

Cái sàng của @thm:anls-sieve cần một khoảng, vì $S(\alpha)$ là một tổng trên một khoảng các số nguyên. Các sàng của T9 xuất phát từ nguyên lý bao hàm và loại trừ cho các ước số. Chúng dùng được cho mọi dãy mà ta biết số phần tử trong các lớp 0 modulo $d$: chẳng hạn $n^2 + 1$, hoặc $p + 2$ với các số nguyên tố $p$.

Sàng Brun cắt tổng bao hàm và loại trừ sau một số cố định các thừa số nguyên tố. Sàng Selberg thay $\sum_{d \mid n} \mu(d)$ bằng một bình phương $\big(\sum_{d \mid n} \lambda_d\big)^2$ với $\lambda_1 = 1$ và $\lambda_d = 0$ khi $d > Q$. Nó chọn các số thực $\lambda_d$ sao cho tổng theo $n$ nhỏ nhất. Giá trị nhỏ nhất có số hạng chính $\frac NL$, với cùng $L$ như trong @eq:anls-sieve. Hai phương pháp này đối ngẫu với nhau theo nghĩa của @lem:anls-duality.

Cả hai sàng đều mất một thừa số 2 đối với các số nguyên tố. T9 giải thích giới hạn này, được gọi là bài toán tính chẵn lẻ.
