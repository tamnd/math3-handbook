---
title: "Dàn hình học và dàn các phẳng"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/index.md
source_hash: "adc31073"
translator: agent
reviewed_by: ""
---

Các phẳng của một matroid, sắp theo quan hệ bao hàm, lập thành một dàn. Chương này tìm hai luật mà mọi dàn như vậy tuân theo, và chứng minh rằng hai luật đó là đủ: các dàn hữu hạn nửa môđula và nguyên tử chính là các dàn các phẳng. Hàm Möbius của dàn cho đa thức đặc trưng của matroid. Với một đồ thị, đa thức này đếm các cách tô màu đúng, và các hệ số của nó đếm các tập không chứa mạch khuyết (broken circuit) nào. Các phẳng môđula tách đa thức đó thành các nhân tử. Một hoán vị của dàn cho các bất đẳng thức giữa số phẳng có hạng thấp và số phẳng có hạng cao, và trong mặt phẳng nó cho thấy số đường thẳng không ít hơn số điểm. Chương này kết thúc với hai định lý về các hệ số, được chứng minh vào năm 2015 và năm 2020; chương chỉ phát biểu chúng mà không chứng minh. @fig:glt-partitions cho thấy các phẳng của matroid chu trình của $K_4$ bên cạnh các phân hoạch của tập đỉnh của nó.

::: figure fig:glt-partitions {fig=d13-glt-partitions width=0.95}
Các phẳng hạng 1 (hàng dưới) và hạng 2 (hàng trên) của $M(K_4)$. Trong mỗi bản của $K_4$, đỉnh 1 ở dưới bên trái, 2 ở dưới bên phải, 3 ở trên bên phải và 4 ở trên bên trái. Trong mỗi bản, các cạnh của một phẳng được vẽ bằng nét đậm. Bên dưới mỗi bản là phân hoạch của tập đỉnh thành các thành phần liên thông của đồ thị có các cạnh đó.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- đi từ một matroid đến dàn các phẳng của nó rồi đi ngược lại, và chứng minh rằng các dàn các phẳng chính là các dàn hình học;
- nhận ra dàn các phẳng của các matroid tự do, của các đồ thị, của các vectơ trên $\mathbb{F}_p$ và của các điểm của một không gian afin;
- tính đa thức đặc trưng của một matroid từ hàm Möbius, từ mọi tập con, từ các tập không chứa mạch khuyết nào, và với một đồ thị, từ đa thức sắc độ;
- kiểm tra xem một phẳng có môđula hay không, và phân tích đa thức đặc trưng thành nhân tử nhờ một phẳng môđula hoặc một xích các phẳng môđula, như với các đồ thị dây cung;
- chứng minh $W_1 + \dots + W_k \le W_{r-k} + \dots + W_{r-1}$ cho các số Whitney của một dàn hình học, và dùng bất đẳng thức đó để đếm các đường thẳng đi qua các điểm;
- phát biểu tính lõm lôgarit của các hệ số và bất đẳng thức nặng phía trên (top heavy), và kiểm tra chúng trên các matroid nhỏ.

## Kiến thức cần có

Bạn cần matroid từ Chương 8: hạng, mạch, bao đóng và phẳng (@def:mtd-circuit, @thm:mtd-rank, @thm:mtd-closure, @def:mtd-flat, @prop:mtd-flats), matroid chu trình của một đồ thị (@eq:mtd-graph-rank) và matroid Fano (@def:mtd-fano). Từ Chương 4, bạn cần hệ tập đóng (@def:dml-closure-system), nguyên tử và dàn nguyên tử (@def:dml-complement), cùng với dàn nửa môđula, dàn môđula và hàm hạng của chúng (@def:dml-semimodular, @thm:dml-semimodular, @cor:dml-both-sides). Từ Chương 9 của D2, bạn cần hàm Möbius (@def:mob-mobius), hệ thức truy hồi của nó (@eq:mob-recursion) và các giá trị của nó trên dàn phân hoạch (@thm:mob-partition-lattice). Từ Chương 6, bạn cần dấu của hàm Möbius (@thm:mfl-sign) và định lý nhát cắt ngang (@thm:mfl-crosscut). @sec:glt-characteristic và @sec:glt-modular-flats dùng đa thức sắc độ và đồ thị dây cung của Chương 5 của D3 (@def:vcol-chromatic-polynomial, @thm:vcol-deletion-contraction, @def:vcol-chordal, @thm:vcol-chordal-peo).
