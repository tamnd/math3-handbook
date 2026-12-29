---
title: "Hàm Möbius của dàn: các định lý Weisner và Crapo"
source: content/D13-posets-lattices-matroids/06-mobius-functions-of-lattices/index.md
source_hash: "bc68db53"
translator: agent
reviewed_by: ""
---

Chương 9 của D2 tính hàm Möbius của một tập sắp thứ tự bằng một hệ thức truy hồi chạy qua mọi phần tử của một đoạn. Trong một dàn có những cách tốt hơn. Mỗi phần tử $a \ne \hat{0}$ thu hẹp hệ thức truy hồi, chỉ còn lại các phần tử có hội với $a$ bằng $\hat{1}$. Các tập gồm các nguyên tử có hội bằng $\hat{1}$ xác định $\mu(\hat{0}, \hat{1})$, và các phần bù của một phần tử bất kỳ cũng vậy. Chương này chứng minh các quy tắc đó và rút ra các hệ quả. Đó là dấu của $\mu$ trong một dàn nửa môđula, giá trị $0$ trong nhiều dàn, luật thuận nghịch của đa thức thứ tự và một định thức của H. J. S. Smith. @fig:mfl-partitions cho thấy quy tắc thứ nhất được áp dụng trong dàn phân hoạch $\Pi_4$.

::: figure fig:mfl-partitions {fig=d13-mfl-partitions width=0.9}
Dàn phân hoạch $\Pi_4$, sắp theo hạng. Ta gọi tên một phân hoạch bằng các khối có nhiều hơn một phần tử của nó. Cặp $a = 12$ là chấm rỗng ở hạng $1$. Năm chấm lớn là các phân hoạch $x$ có $x \vee a = \hat{1}$: phần tử trên cùng và bốn phân hoạch có hai khối tách $1$ khỏi $2$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính toán trong đại số Möbius của một dàn hữu hạn với cơ sở gồm các lũy đẳng trực giao của nó;
- dùng định lý Weisner để tính $\mu(\hat{0}, \hat{1})$ từ các giá trị trên các đoạn nhỏ hơn;
- chứng minh rằng dấu của $\mu(x, y)$ trong một dàn nửa môđula hữu hạn là $(-1)^{\rho(y) - \rho(x)}$, và nói chính xác khi nào $\mu(\hat{0}, x)$ khác $0$;
- tính $\mu(\hat{0}, \hat{1})$ từ các tập gồm các nguyên tử có hội bằng $\hat{1}$, và từ các phần bù của một phần tử;
- chuyển hàm Möbius qua một toán tử bao đóng, và chứng minh $\Omega(P, -m) = (-1)^n \, \Omega^{\circ}(P, m)$ cho một tập sắp thứ tự $P$ có $n$ phần tử.

## Kiến thức cần có

Bạn cần đại số liên thuộc, hàm zeta và hàm Möbius của Chương 9 của D2 (@def:mob-incidence-algebra, @def:mob-mobius) cùng với hệ thức truy hồi của nó (@prop:mob-recursion). Bạn cũng cần các giá trị của nó trên dàn Boole và dàn phân hoạch (@thm:mob-boolean, @thm:mob-partition-lattice). Từ Chương 4, bạn cần phần bù và nguyên tử (@def:dml-complement), toán tử bao đóng (@sec:dml-closure) và dàn nửa môđula với hàm hạng của nó (@def:dml-semimodular, @thm:dml-semimodular). @sec:mfl-closures dùng đa thức thứ tự của Chương 2 (@def:lnx-order-polynomial), cùng với dàn các tập dưới và đa thức zeta của Chương 5. @sec:mfl-determinant dùng định thức từ A1.
