---
title: "Tóm tắt"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/summary.md
source_hash: "bb82c01f"
translator: agent
reviewed_by: ""
---

- Một dàn là môđula khi $x \le z$ kéo theo $x \vee (y \wedge z) = (x \vee y) \wedge z$, và là phân phối khi $x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z)$. Mỗi dàn phân phối là môđula, và luật phân phối kéo theo luật đối ngẫu của nó (@prop:mdi-distributive-dual).
- Các nhóm con chuẩn tắc, các iđêan của một vành và các môđun con lập thành các dàn môđula (@prop:mdi-modular-examples). Các nhóm con của $D_8$ không lập thành một dàn môđula: năm nhóm con trong số đó lập thành một ngũ giác (@ex:mdi-dihedral).
- Một dàn là môđula khi và chỉ khi nó không có dàn con nào đẳng cấu với $N_5$ (@thm:mdi-dedekind). Nó là phân phối khi và chỉ khi nó không có dàn con nào đẳng cấu với $N_5$ hoặc $M_3$ (@thm:mdi-birkhoff-criterion).
- Trong một dàn môđula, các đoạn $[a \wedge b, b]$ và $[a, a \vee b]$ đẳng cấu với nhau (@thm:mdi-transposition). Khi dàn có độ dài hữu hạn, mọi xích tối đại giữa hai phần tử có cùng độ dài, và độ cao thỏa mãn $h(a) + h(b) = h(a \vee b) + h(a \wedge b)$ (@prop:mdi-jordan-dedekind).
- Một dàn là phân phối khi và chỉ khi $x \wedge y = x \wedge z$ và $x \vee y = x \vee z$ kéo theo $y = z$; vậy trong một dàn phân phối bị chặn, phần bù là duy nhất (@prop:mdi-cancellation).
- Trong một dàn phân phối, cho một iđêan và một lọc rời nhau. Khi đó có một iđêan nguyên tố chứa iđêan đó và rời nhau với lọc đó (@thm:mdi-prime-ideal). Chứng minh dùng bổ đề Zorn.
- Các lọc nguyên tố tương ứng một-một với các đồng cấu lên $\mathbf{2}$ (@prop:mdi-two-element), và $a \mapsto \{F : a \in F\}$ nhúng mỗi dàn phân phối vào một tập lũy thừa (@thm:mdi-representation).
- Một dàn phân phối hữu hạn đẳng cấu với dàn các tập dưới của tập các phần tử bất khả quy đối với hội của nó (@prop:mdi-finite-birkhoff).
- Dàn phân phối tự do trên $n$ phần tử sinh là dàn các hàm Boole đơn điệu của $n$ biến không phải hàm hằng (@prop:mdi-free-distributive). Với $n = 1, \dots, 4$, nó có $1, 4, 18, 166$ phần tử. Các số Dedekind $2, 3, 6, 20, 168$ với $n = 0, \dots, 4$ đếm cả các hàm hằng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N_5$ | ngũ giác, một dàn có năm phần tử | @sec:mdi-modular-law |
| $M_3$ | hình thoi, một dàn có năm phần tử | @sec:mdi-modular-law |
| $[u, v]$ | đoạn gồm các $x$ với $u \le x \le v$ | @sec:mdi-transposition |
| $h(a)$ | độ cao của một phần tử $a$ | @sec:mdi-transposition |
| $\chi_F$ | hàm chỉ thị của một lọc nguyên tố $F$, nhận giá trị $1$ trên $F$ và $0$ ngoài tập đó | @sec:mdi-representation |
| $\operatorname{PF}(L)$ | tập các lọc nguyên tố của một dàn $L$ | @sec:mdi-representation |
| $\sigma(a)$ | tập các lọc nguyên tố chứa một phần tử $a$ | @sec:mdi-representation |
| $J(L)$ | tập các phần tử bất khả quy đối với hội của một dàn $L$ | @sec:mdi-representation |
| $\mathcal{O}(P)$ | dàn các tập dưới của một tập sắp thứ tự bộ phận $P$ | @sec:mdi-representation |
| $\operatorname{FD}(n)$ | dàn phân phối tự do trên $n$ phần tử sinh | @sec:mdi-free-distributive |
| $A_n$ | dàn các hàm Boole đơn điệu của $n$ biến không phải hàm hằng | @sec:mdi-free-distributive |
| $U(f)$ | họ các tập khác rỗng $S$ với $f(1_S) = 1$ | @sec:mdi-free-distributive |
| $d(n)$ | số Dedekind, số các hàm Boole đơn điệu của $n$ biến | @sec:mdi-free-distributive |
