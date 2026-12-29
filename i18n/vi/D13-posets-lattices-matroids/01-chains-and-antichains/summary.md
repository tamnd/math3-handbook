---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/summary.md
source_hash: "a7934c34"
translator: agent
reviewed_by: ""
---

- Độ rộng $w(P)$ là số phần tử của một phản xích lớn nhất, và chiều cao $h(P)$ là số phần tử của một xích dài nhất. Cả hai đếm số phần tử, không đếm số bước (@def:dlw-width).
- Một xích gặp một phản xích tại nhiều nhất một phần tử. Vậy mỗi phủ bằng xích có ít nhất $w(P)$ thành viên, và mỗi phủ bằng phản xích có ít nhất $h(P)$ thành viên (@prop:dlw-easy). Mỗi phủ cho một phân hoạch mà không có thêm thành viên (@prop:dlw-partition).
- Định lý Mirsky: các tầng $L_k = \{x : h(x) = k\}$ là $h(P)$ phản xích phân hoạch $P$ (@thm:dlw-mirsky). Vậy $\lvert P \rvert \le w(P) \, h(P)$, và một tập sắp thứ tự có $rs + 1$ phần tử có một xích với $r + 1$ phần tử hoặc một phản xích với $s + 1$ phần tử (@cor:dlw-chain-or-antichain).
- Định lý Dilworth: có một phân hoạch thành xích với đúng $w(P)$ thành viên (@thm:dlw-dilworth). Phép quy nạp của Galvin bỏ đi một phần tử tối đại và có hai trường hợp. Một quy tắc dựa trên các con số không cho một phủ nhỏ nhất, và cách chọn tham lam một xích dài nhất cũng không (@sec:dlw-dilworth, @exr:dlw-six).
- Một dãy các số khác nhau là một tập sắp thứ tự gồm các điểm. Các xích của nó là các dãy con tăng và các phản xích của nó là các dãy con giảm, và điều này chứng minh lại định lý Erdős-Szekeres. Trong $rs + 1$ đoạn, có $r + 1$ đoạn rời nhau hoặc có $s + 1$ đoạn có một điểm chung (@prop:dlw-intervals).
- Một cặp ghép có $m$ cạnh trong đồ thị tách $S(P)$ cho một phủ bằng $\lvert P \rvert - m$ xích, và ngược lại (@prop:dlw-split). Cùng với định lý Kőnig, điều này chứng minh lại định lý Dilworth và cho một thuật toán trả về một phủ và một phản xích có cùng kích thước (@alg:dlw-chain-cover). Định lý Kőnig là trường hợp chiều cao $2$ (@prop:dlw-konig).
- Với hai phản xích cực đại $A$ và $B$, các tập $\operatorname{Max}(A \cup B)$ và $\operatorname{Min}(A \cup B)$ là các phản xích cực đại, và là hội và giao trong dàn $\mathfrak{A}(P)$ (@thm:dlw-maximum-antichains). Mỗi tự đẳng cấu giữ nguyên phần tử lớn nhất của dàn này, và với $B_n$ điều này cho định lý Sperner (@cor:dlw-sperner).
- Các đồ thị so sánh và đồ thị bù của chúng là hoàn hảo (@prop:dlw-perfect). Một hợp của $k$ phản xích có nhiều nhất $\sum_i \min(k, \lvert C_i \rvert)$ phần tử với mỗi phân hoạch thành xích (@prop:dlw-greene-kleitman-easy), và định lý Greene-Kleitman nói rằng cận này đạt được.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $w(P)$ | độ rộng của $P$, số phần tử của một phản xích lớn nhất | @sec:dlw-width |
| $h(P)$ | chiều cao của $P$, số phần tử của một xích dài nhất | @sec:dlw-width |
| $x \lessdot y$ | $y$ phủ $x$: $x < y$, và không có $z$ nào thỏa mãn $x < z < y$ | @sec:dlw-width |
| $h(x)$ | chiều cao của một phần tử, số phần tử của một xích dài nhất có phần tử lớn nhất là $x$ | @sec:dlw-mirsky |
| $L_k$ | tầng $k$, tập các phần tử $x$ với $h(x) = k$ | @sec:dlw-mirsky |
| $S(P)$ | đồ thị tách của $P$, với các đỉnh $x^-$ và $x^+$ và các cạnh $x^- y^+$ khi $x < y$ | @sec:dlw-matchings |
| $\operatorname{Max}(S)$ | tập các phần tử tối đại của một tập con $S$ | @sec:dlw-maximum |
| $\operatorname{Min}(S)$ | tập các phần tử tối tiểu của một tập con $S$ | @sec:dlw-maximum |
| $A \preceq B$ | mỗi phần tử của phản xích $A$ nhỏ hơn hoặc bằng một phần tử nào đó của phản xích $B$ | @sec:dlw-maximum |
| $\mathfrak{A}(P)$ | dàn các phản xích cực đại của $P$, sắp thứ tự theo $\preceq$ | @sec:dlw-maximum |
| $G(P)$ | đồ thị so sánh của $P$ | @sec:dlw-families |
| $d_k(P)$ | số phần tử lớn nhất của một hợp của $k$ phản xích của $P$ | @sec:dlw-families |
