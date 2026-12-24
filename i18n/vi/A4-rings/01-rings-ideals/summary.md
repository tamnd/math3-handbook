---
title: Tóm tắt
source: content/A4-rings/01-rings-ideals/summary.md
source_hash: "a62d405b"
translator: agent
reviewed_by: ""
---

- Một vành là một nhóm abel $(R, +)$ với một phép nhân kết hợp, có đơn vị $1$ và phân phối với phép cộng ở cả hai phía (@def:rng-ring). Vành là giao hoán khi $ab = ba$. Các quy tắc $0a = 0$, $(-a)b = -(ab)$ và $(-a)(-b) = ab$ suy ra từ các tiên đề, và $1 = 0$ chỉ trong vành không.
- Các ví dụ chính là các vành số, $\mathbb{Z}/n$, các vành ma trận $M_n(R)$, các vành đa thức $R[x]$ và các vành hàm số. Các ví dụ khác là $\mathbb{Z}[i]$, $\mathbb{Z}[\sqrt{2}]$, các quaternion $\mathbb{H}$, vành các tập con của một tập và các tích $R \times S$.
- Một phần tử khả nghịch có nghịch đảo hai phía, và các phần tử khả nghịch tạo thành nhóm $R^{\times}$ (@prop:rng-units-group). Một ước của không là một phần tử $a$ khác không với $ab = 0$ hoặc $ba = 0$ với một $b \neq 0$ nào đó, và nó không bao giờ khả nghịch. Trong $\mathbb{Z}/n$, mỗi phần tử $a$ khác không là khả nghịch khi $\gcd(a, n) = 1$ và là ước của không trong trường hợp ngược lại (@prop:rng-zn-unit-or-zero-divisor), và thuật toán Euclid mở rộng tìm ra nghịch đảo (@alg:rng-classify).
- Một phần tử lũy linh có $a^m = 0$, và một phần tử lũy đẳng có $e^2 = e$. Trong $\mathbb{Z}/n$, các phần tử lũy linh là các bội của tích các ước nguyên tố của $n$.
- Một trường là một vành giao hoán với $1 \neq 0$ mà mọi phần tử khác không đều khả nghịch, và một vành chia bỏ đi tính giao hoán. Các quaternion là một vành chia không phải là trường, và một vành chia hữu hạn là một trường.
- Một vành con chứa $1$ và đóng với phép trừ và phép nhân (@prop:rng-subring-test). Tâm $Z(R)$ là một vành con, và tâm của $M_n(F)$ là tập các ma trận vô hướng.
- Một đồng cấu vành tôn trọng tổng, tích và $1$ (@def:rng-homomorphism). Các ví dụ là phép rút gọn modulo $n$, phép tính giá trị tại một điểm, phép liên hợp phức, và đồng cấu duy nhất từ $\mathbb{Z}$. Nó là đơn ánh khi và chỉ khi hạt nhân của nó là $0$, và ảnh của nó là một vành con.
- Một iđêan là một nhóm con cộng tính đóng với phép nhân với mọi phần tử của vành ở cả hai phía (@def:rng-ideal). Hạt nhân của các đồng cấu là iđêan (@thm:rng-kernel-ideal). Một iđêan chứa một phần tử khả nghịch là toàn bộ vành.
- Trong một vành giao hoán, $(a_1, \dots, a_n)$ là iđêan nhỏ nhất chứa $a_1, \dots, a_n$, và $(a)$ là một iđêan chính. Tổng, giao và tích của các iđêan là iđêan, với $IJ \subseteq I \cap J$.
- Mọi iđêan của $\mathbb{Z}$ đều có dạng $n\mathbb{Z}$ (@thm:rng-ideals-of-z), và các iđêan của $\mathbb{Z}/n$ là các iđêan $(d)$ với $d$ là ước của $n$ (@alg:rng-ideals). Trong $\mathbb{Z}$, $(m) + (n) = (\gcd(m, n))$ và $(m) \cap (n) = (\operatorname{lcm}(m, n))$.
- Một vành giao hoán với $1 \neq 0$ là một trường khi và chỉ khi các iđêan duy nhất của nó là $0$ và chính nó (@thm:rng-field-ideals). Vì vậy một đồng cấu từ một trường vào một vành khác không là đơn ánh. Vành ma trận $M_n(F)$ chỉ có hai iđêan hai phía này, nhưng nó có các iđêan trái khác, và nó không phải là một trường.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{Z}/n$ | vành các số nguyên modulo $n$ | @sec:rng-rings |
| $M_n(R)$ | các ma trận $n \times n$ với phần tử trong một vành $R$ | @sec:rng-examples |
| $R[x]$ | các đa thức theo $x$ với hệ số trong một vành giao hoán $R$ | @sec:rng-examples |
| $\mathbb{Z}[i]$ | các số nguyên Gauss $a + bi$ với $a$ và $b$ nguyên | @sec:rng-examples |
| $\mathbb{H}$ | các quaternion $a + bi + cj + dk$ với $a$, $b$, $c$, $d$ thực | @sec:rng-examples |
| $R^{\times}$ | nhóm các phần tử khả nghịch của một vành $R$ | @sec:rng-units |
| $Z(R)$ | tâm của một vành $R$ | @sec:rng-subrings |
| $\ker \varphi$ | hạt nhân của một đồng cấu vành | @sec:rng-homomorphisms |
| $\operatorname{im} \varphi$ | ảnh của một đồng cấu vành | @sec:rng-homomorphisms |
| $(a)$ | iđêan chính sinh bởi $a$ | @sec:rng-ideals |
| $(a_1, \dots, a_n)$ | iđêan sinh bởi $a_1, \dots, a_n$ | @sec:rng-ideals |
