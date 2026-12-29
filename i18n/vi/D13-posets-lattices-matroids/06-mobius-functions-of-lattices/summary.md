---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/06-mobius-functions-of-lattices/summary.md
source_hash: "0014098a"
translator: agent
reviewed_by: ""
---

- Trong một dàn hữu hạn, nhiều hạng tử của hệ thức truy hồi cho $\mu(\hat{0}, \hat{1})$ triệt tiêu nhau. Các định lý của chương này cho biết những hạng tử nào là đủ (@sec:mfl-opening).
- Đại số Möbius $A(L)$ của một dàn hữu hạn có cơ sở $L$ và phép nhân $x \cdot y = x \wedge y$ (@def:mfl-mobius-algebra). Các phần tử $e_x = \sum_{y \le x} \mu(y, x) \, y$ là các lũy đẳng trực giao, và $x = \sum_{y \le x} e_y$ (@prop:mfl-idempotents). Vậy $A(L)$ là tích của $\lvert L \rvert$ bản sao của $\mathbb{Q}$.
- Định lý Weisner: nếu $a > \hat{0}$ thì tổng của $\mu(\hat{0}, x)$ trên mọi $x$ thỏa mãn $x \vee a = \hat{1}$ bằng $0$ (@thm:mfl-weisner). Với một cách chọn $a$ tốt, chỉ còn lại ít hạng tử, và các giá trị cho tập con và cho ước số suy ra chỉ trong vài dòng.
- Trong một dàn nửa môđula hữu hạn, dấu của $\mu(x, y)$ là $(-1)^{\rho(y) - \rho(x)}$, hoặc $\mu(x, y) = 0$. Nếu dàn đó còn là dàn nguyên tử thì $\mu(x, y) \ne 0$ với mọi $x \le y$ (@thm:mfl-sign).
- Nhát cắt ngang: $\mu(\hat{0}, \hat{1}) = \sum_k (-1)^k N_k$, trong đó $N_k$ là số tập gồm $k$ nguyên tử có hội bằng $\hat{1}$ (@thm:mfl-crosscut). Nếu $\hat{1}$ không phải là hội của các nguyên tử thì $\mu(\hat{0}, \hat{1}) = 0$ (@cor:mfl-atoms). Tổng như vậy cũng đúng cho mỗi nhát cắt ngang (@thm:mfl-crosscut-general).
- Định lý Crapo: với mỗi $a$, $\mu(\hat{0}, \hat{1})$ là tổng của $\mu(\hat{0}, x) \, \mu(y, \hat{1})$ trên các cặp $x \le y$ gồm các phần bù của $a$ (@thm:mfl-crapo). Nếu một phần tử nào đó không có phần bù thì $\mu(\hat{0}, \hat{1}) = 0$ (@cor:mfl-no-complement).
- Với một toán tử bao đóng trên một dàn hữu hạn, các tổng của $\mu(x, z)$ trên các phần tử $z$ có cùng một bao đóng cho trước cho ta hàm Möbius của các phần tử đóng (@prop:mfl-closure). Trong một dàn các tập dưới, $\mu(D, E)$ bằng $(-1)^{\lvert E \setminus D \rvert}$ hoặc bằng $0$ (@prop:mfl-down-sets). Từ đó suy ra $\Omega(P, -m) = (-1)^n \Omega^{\circ}(P, m)$ với một tập sắp thứ tự có $n$ phần tử (@thm:mfl-reciprocity).
- Định thức của ma trận $f(x \wedge y)$ trên một tập dưới của một dàn hữu hạn là tích của các giá trị $g(x) = \sum_{y \le x} \mu(y, x) f(y)$ (@prop:mfl-determinant). Với các số $\gcd(i, j)$, kết quả này cho $\varphi(1) \, \varphi(2) \cdots \varphi(n)$ (@eq:mfl-smith).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A(L)$ | đại số Möbius của một dàn hữu hạn $L$, với phép nhân $x \cdot y = x \wedge y$ | @sec:mfl-mobius-algebra |
| $A^{\vee}(L)$ | đại số Möbius đối ngẫu của $L$, với phép nhân $x \cdot y = x \vee y$ | @sec:mfl-mobius-algebra |
| $e_x$ | lũy đẳng $\sum_{y \le x} \mu(y, x) \, y$ của $A(L)$ | @sec:mfl-mobius-algebra |
| $f_x$ | lũy đẳng $\sum_{y \ge x} \mu(x, y) \, y$ của $A^{\vee}(L)$ | @sec:mfl-mobius-algebra |
| $L^{*}$ | dàn đối ngẫu, tức là tập $L$ với thứ tự đảo ngược | @sec:mfl-mobius-algebra |
| $N_k$ | số tập gồm $k$ nguyên tử có hội bằng $\hat{1}$ | @sec:mfl-crosscuts |
| $\operatorname{comp}(a)$ | tập các phần bù của một phần tử $a$ của một dàn | @sec:mfl-crapo |
| $\overline{x}$ | bao đóng của một phần tử $x$ đối với một toán tử bao đóng trên một dàn | @sec:mfl-closures |
| $\mu_Q$ | hàm Möbius của tập sắp thứ tự $Q$ gồm các phần tử đóng | @sec:mfl-closures |
| $\eta$ | hàm $\zeta - \delta$ của một đại số liên thuộc | @sec:mfl-closures |
| $\Omega^{\circ}(P, m)$ | số ánh xạ bảo toàn thứ tự ngặt $P \to [m]$ | @sec:mfl-closures |
| $\varphi(n)$ | số các số $i \in [n]$ thỏa mãn $\gcd(i, n) = 1$ | @sec:mfl-determinant |
