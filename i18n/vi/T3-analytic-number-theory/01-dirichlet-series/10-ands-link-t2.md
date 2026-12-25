---
title: "Liên kết: các trường số"
source: content/T3-analytic-number-theory/01-dirichlet-series/10-ands-link-t2.md
source_hash: "0bb09f9e"
translator: agent
reviewed_by: ""
---

Mục này dành cho người đọc của T2. Các chương sau không phụ thuộc vào nó.

## Iđêan thay cho số nguyên {#sec:ands-t2-link link=T2}

T2 nghiên cứu các trường số như $K = \mathbb{Q}(i)$. Ở đó các iđêan thay chỗ các số nguyên dương, và mỗi iđêan $\mathfrak a$ có một chuẩn $N\mathfrak a$, là một số nguyên dương. Nếu $a_n$ là số iđêan có chuẩn $n$, thì hàm zeta Dedekind $\zeta_K(s) = \sum a_n n^{-s}$ (@def:dzet-zeta) là một chuỗi Dirichlet theo nghĩa của chương này. Mỗi iđêan có một cách phân tích duy nhất thành các iđêan nguyên tố, nên $\zeta_K$ có một tích Euler (@prop:dzet-euler).

Với $\mathbb{Q}(i)$, mỗi iđêan có một phần tử sinh, duy nhất nếu không kể phép nhân với bốn đơn vị. Vậy $a_n = \frac14 r_2(n)$, và @ex:ands-two-squares đếm các iđêan: có $\frac\pi4 x + O(\sqrt x)$ iđêan có chuẩn không vượt quá $x$. Với $x = 10^6$ ta được $\frac14 (3\,141\,549 - 1) = 785\,387$, và $\frac\pi4 x = 785\,398.2$. Với $\mathbb{Q}(\sqrt{-5})$, không phải iđêan nào cũng sinh bởi một phần tử. Ở đây $a_n = \sum_{d \mid n} \chi(d)$ với một hàm $\chi$ có chu kỳ 20. Hàm này bằng $1$ tại $1, 3, 7, 9$, bằng $-1$ tại $11, 13, 17, 19$, và bằng 0 tại các số khác. Phương pháp hyperbol tìm được 1 404 984 iđêan có chuẩn không vượt quá $10^6$.

T2 có định lý tổng quát: số iđêan là $h_K \kappa_K x + O(x^{1 - 1/n})$ với một trường bậc $n$ (@thm:dzet-ideal-count). Với $\mathbb{Q}(\sqrt{-5})$, số lớp là $h_K = 2$, và $\kappa_K = \frac{\pi}{\sqrt{20}}$. Vậy số hạng chính tại $10^6$ là 1 404 963. Các hệ số $a_n$ đều $\ge 0$, nên theo @thm:ands-landau, chuỗi có hoành độ tại cực điểm $s = 1$ của $\zeta_K$.
