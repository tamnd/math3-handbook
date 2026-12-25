---
title: "Liên kết: định giá trong lý thuyết số sơ cấp"
source: content/A7-commutative-algebra/10-valuations-dedekind/08-dede-link-t1.md
source_hash: "2c3e8b18"
translator: agent
reviewed_by: ""
---

T1 Elementary Number Theory làm việc với số mũ của một số nguyên tố trong một số nguyên. Bạn đọc đã biết T1 có thể đọc một số phần của nó bằng ngôn ngữ của chương này. Các chương sau không phụ thuộc vào mục này.

## Số mũ, phép nâng và tổng của hai bình phương {#sec:dede-link-t1-dictionary link=T1}

Số $v_p(n)$ của @def:cheb-valuation là giá trị của $n$ dưới định giá của DVR $\mathbb{Z}_{(p)}$. T1 định nghĩa nó cho các số nguyên khác không, và $v_p(a/b) = v_p(a) - v_p(b)$ mở rộng nó lên $\mathbb{Q}^\times$. Công thức $n = \pm\prod_p p^{v_p(n)}$ là @thm:dede-factorization cho $\mathbb{Z}$. Phát biểu rằng $m \mid n$ đúng khi $v_p(m) \le v_p(n)$ với mọi $p$ là phép so sánh nêu sau @eq:dede-exponents.

Một nghiệm của một đa thức modulo $p$ có thể nâng lên thành nghiệm modulo $p^2$ theo nhiều cách, hoặc không theo cách nào. Với một nghiệm đơn, @thm:zn-hensel nâng nó lên mọi lũy thừa của $p$ theo đúng một cách. Giới hạn của các phép nâng này nằm trong vành $\mathbb{Z}_p$ các số nguyên $p$-adic, và vành này cũng là một DVR với phần tử đơn trị hóa $p$. T1 là nơi trình bày phép nâng này.

Theo @thm:sqs-two-squares, một số nguyên $n \ge 1$ là tổng của hai bình phương đúng khi mọi số nguyên tố $q \equiv 3 \pmod 4$ có số mũ chẵn trong phân tích của số ấy. Vành $\mathbb{Z}[i]$ là một miền iđêan chính, nên $n = a^2 + b^2$ với các số nguyên nào đó đúng khi $\mathbb{Z}[i]$ có một iđêan có chuẩn $n$. Theo @prop:intx-gaussian-fibres, các iđêan nguyên tố của $\mathbb{Z}[i]$ có chuẩn $2$, hoặc $p$ với $p \equiv 1 \pmod 4$, hoặc $q^2$ với $q \equiv 3 \pmod 4$. Theo @thm:dede-factorization và @lem:dede-norm, chuẩn của các iđêan là các tích của những số này. Trong một tích như vậy, số mũ của mỗi $q$ là chẵn, còn các số nguyên tố khác nhận mọi số mũ. Đây là định lý của T1.

Với $\mathbb{Z}[\sqrt{-5}]$, cùng lập luận đó đếm các chuẩn của iđêan, chứ không đếm các số $a^2 + 5b^2$. Iđêan $P$ có chuẩn $2$, nhưng $2$ không có dạng này. Nhóm lớp là vật cản.
