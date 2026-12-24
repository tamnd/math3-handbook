---
title: Tóm tắt
source: content/T1-elementary-number-theory/02-primitive-roots/summary.md
source_hash: "612cc7a8"
translator: agent
reviewed_by: ""
---

- Cấp $\operatorname{ord}_n(a)$ của một phần tử khả nghịch là số $k \geq 1$ nhỏ nhất với $a^k \equiv 1 \pmod n$. Khi đó $a^m \equiv 1$ khi và chỉ khi $\operatorname{ord}_n(a) \mid m$, nên cấp chia hết $\varphi(n)$ (@prop:ord-divides), và $a^j$ có cấp $\operatorname{ord}_n(a)/\gcd(j, \operatorname{ord}_n(a))$ (@prop:ord-order-of-power).
- Modulo một số nguyên tố $p$, mỗi $d \mid p - 1$ là cấp của đúng $\varphi(d)$ phần tử khả nghịch (@prop:ord-count-of-order-d), vì $\sum_{d \mid n} \varphi(d) = n$ (@thm:ord-sum-phi) và $x^d \equiv 1$ có nhiều nhất $d$ nghiệm.
- Một căn nguyên thủy modulo $n$ là một phần tử khả nghịch cấp $\varphi(n)$. Mọi số nguyên tố có $\varphi(p - 1)$ căn như vậy (@thm:ord-primitive-p). Một phần tử khả nghịch $g$ là căn nguyên thủy khi và chỉ khi $g^{(p-1)/q} \not\equiv 1$ với mỗi số nguyên tố $q \mid p - 1$ (@prop:ord-test), và @alg:ord-primitive-root tìm căn nhỏ nhất.
- Căn nguyên thủy modulo $n$ tồn tại khi và chỉ khi $n$ là 2, 4, $p^k$ hoặc $2p^k$ với $p$ là một số nguyên tố lẻ (@thm:ord-which-n). Một căn modulo $p$ nâng lên được modulo $p^2$ trừ những trường hợp hiếm, và sau đó lên mọi $p^k$ (@prop:ord-lift-prime-power). Modulo $2^k$ với $k \geq 3$, mọi phần tử khả nghịch đều có dạng $\pm 5^j$ (@prop:ord-two-power).
- Chỉ số $\operatorname{ind}_g(a)$ biến tích thành tổng modulo $p - 1$ (@prop:ord-index-rules). Nhờ nó, $x^k \equiv a$ giải được khi và chỉ khi $a^{(p-1)/d} \equiv 1$ với $d = \gcd(k, p - 1)$, và khi đó có $d$ nghiệm (@thm:ord-power-residue). Phương pháp bước nhỏ bước lớn tìm một chỉ số trong khoảng $\sqrt p$ bước (@alg:ord-bsgs), và phép trao đổi khóa Diffie-Hellman dựa vào chi phí tính chỉ số.
- Hàm Carmichael $\lambda_C(n)$ là cấp lớn nhất của một phần tử khả nghịch, bằng bội chung nhỏ nhất của các giá trị trên các lũy thừa nguyên tố của $n$ (@prop:ord-carmichael-formula). Nó chia hết $\varphi(n)$, và $a^{\lambda_C(n)} \equiv 1$ với mọi phần tử khả nghịch.
- Với $\gcd(n, 10) = 1$, chu kỳ thập phân của $1/n$ là $\operatorname{ord}_n(10)$ (@prop:ord-decimal-period). Giả thuyết Artin nói rằng mọi $a$ khác $-1$ và khác các số chính phương là căn nguyên thủy modulo vô hạn số nguyên tố; tính đến tháng 12 năm 2026 chưa có chứng minh nào đã được bình duyệt.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{ord}_n(a)$ | cấp của một phần tử khả nghịch modulo $n$, số $k$ nhỏ nhất với $a^k = 1$ | @sec:ord-order |
| $\operatorname{ind}_g(a)$ | chỉ số của một phần tử khả nghịch theo cơ sở là một căn nguyên thủy, tức lôgarit rời rạc của nó | @sec:ord-indices |
| $\lambda_C(n)$ | hàm Carmichael, cấp lớn nhất của một phần tử khả nghịch modulo $n$ | @sec:ord-carmichael |
