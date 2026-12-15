---
title: 'Vành $\mathbb{Z}/n\mathbb{Z}$ và nhóm các phần tử khả nghịch của nó'
source: content/T1-elementary-number-theory/01-integers-mod-n/index.md
source_hash: "fd68b018"
translator: agent
reviewed_by: ""
---

Hãy viết các tích của các số $0, 1, \dots, 11$ modulo 12 vào một bảng, như trong @fig:zn-opening. Bốn hàng, đó là các hàng của 1, 5, 7 và 11, chứa mỗi số dư đúng một lần, nên mỗi số này có một nghịch đảo modulo 12. Các hàng khác lặp lại giá trị và đạt tới 0 ở những chỗ khác cột đầu tiên: $3 \cdot 4 = 12 \equiv 0$, dù không thừa số nào bằng 0. Vậy các số dư modulo 12 chia thành hai loại. Có những số có thể giản ước ở cả hai vế của một đồng dư thức, và có những số không thể.

::: figure fig:zn-opening {fig=t1-zn-opening width=0.85}
Các tích modulo 12. Ô ở hàng $a$ và cột $b$ chứa $ab \bmod 12$. Các hàng của các phần tử khả nghịch 1, 5, 7 và 11 (màu xanh) chứa mỗi số dư đúng một lần. Trong các hàng khác không, một ô màu cam chứa một tích bằng 0 của hai thừa số khác không.
:::

F1 đã gặp đồng dư, nghịch đảo modulo $n$, các định lý Fermat và Euler, và định lý phần dư Trung Hoa. Chương này gom các sự kiện đó vào một đối tượng, tập $\mathbb{Z}/n\mathbb{Z}$ của các lớp đồng dư cùng phép cộng và phép nhân của chúng, và đặt ra các câu hỏi tiếp theo. Ta giải được những phương trình đồng dư bậc nhất nào, và chúng có bao nhiêu nghiệm? Một đa thức có thể có bao nhiêu nghiệm modulo $n$? Các nghiệm modulo một số nguyên tố $p$ cho ta các nghiệm modulo $p^2$, $p^3$, và cứ thế, như thế nào? Và một máy tính làm mọi việc này nhanh đến đâu, khi $n$ có hàng trăm chữ số?

Các câu trả lời là công cụ của cả cuốn sách. Định lý phần dư Trung Hoa, khi đọc như một ánh xạ, tách mỗi câu hỏi modulo $n$ thành các câu hỏi modulo lũy thừa của số nguyên tố. Định lý Lagrange chặn số nghiệm modulo một số nguyên tố, và nó cho định lý Wilson. Phép nâng nghiệm Hensel leo từ một số nguyên tố lên các lũy thừa của nó. Gói Go của chương, `modarith`, thực hiện các phép tính, và Chương 2, 3, 4, 11 và 12 nhập gói này.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán trong $\mathbb{Z}/n\mathbb{Z}$, và phân biệt các phần tử khả nghịch với các ước của không nhờ một ước chung lớn nhất;
- quyết định một phương trình đồng dư bậc nhất $ax \equiv b \pmod{n}$ có nghiệm hay không, và tìm mọi nghiệm của nó;
- giải một hệ phương trình đồng dư, kể cả khi các môđun không nguyên tố cùng nhau;
- dùng định lý phần dư Trung Hoa để đếm số nghiệm của một phương trình đồng dư modulo $n$ từ số nghiệm modulo các lũy thừa của số nguyên tố;
- chặn số nghiệm của một đa thức modulo một số nguyên tố, và chứng minh định lý Wilson cùng mệnh đề đảo của nó;
- nâng một nghiệm modulo $p$ thành một nghiệm modulo $p^k$;
- tính lũy thừa, nghịch đảo và nghiệm của các hệ với ít phép toán, và đếm số phép toán.

## Kiến thức cần có

Từ Chương 8 của F1, bạn cần [[divides|tính chia hết]] và [[remainder]], [[greatest-common-divisor|ước chung lớn nhất]], [[bezout-identity|đẳng thức Bézout]] và [[extended-euclidean-algorithm|thuật toán Euclid mở rộng]]. Từ Chương 9, bạn cần [[prime|các số nguyên tố]] và [[euclid-lemma|bổ đề Euclid]], [[congruence|đồng dư]] và [[residue-class|các lớp đồng dư]], và [[modular-inverse|nghịch đảo modulo n]]. Bạn cũng cần [[fermat-little-theorem|định lý Fermat nhỏ]], [[euler-phi|hàm phi Euler]], [[euler-theorem|định lý Euler]] và [[chinese-remainder-theorem|định lý phần dư Trung Hoa]] từ chương đó. @sec:zn-residues dùng [[quotient-set|các tập thương]] (F1, Chương 6). @sec:zn-lagrange và @sec:zn-hensel dùng các đa thức có hệ số nguyên và phép chia đa thức cho $x - a$, như đã học ở phổ thông.
