---
title: "Xích và phản xích: các định lý Dilworth và Mirsky"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/index.md
source_hash: "c40ed77b"
translator: agent
reviewed_by: ""
---

Một tập sắp thứ tự hữu hạn có hai con số đo hình dạng của nó: số phần tử của xích dài nhất và số phần tử của phản xích lớn nhất. Chương này chứng minh rằng mỗi con số ấy cũng là đáp số của một câu hỏi về các phủ. Số ít nhất các phản xích phủ được tập sắp thứ tự bằng số phần tử của một xích dài nhất, và số ít nhất các xích phủ được nó bằng số phần tử của một phản xích lớn nhất. @fig:dlw-ten cho thấy cả hai đáp số với các số từ 1 đến 10.

::: figure fig:dlw-ten {fig=d13-dlw-ten width=0.7}
Các số từ 1 đến 10, sắp thứ tự theo quan hệ chia hết. Một đoạn thẳng đi lên từ $x$ tới $y$ khi $y$ phủ $x$. Năm màu cho thấy năm xích phủ cả mười số. Hàng trên cùng $6, 7, 8, 9, 10$ là một phản xích có năm phần tử, nên không có phủ nào dùng ít xích hơn.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính độ rộng và chiều cao của một tập sắp thứ tự hữu hạn, và chứng minh mỗi giá trị bằng một phủ cùng với một xích hoặc một phản xích có cùng kích thước;
- chứng minh định lý Mirsky bằng các tầng của một tập sắp thứ tự, và định lý Dilworth bằng phép quy nạp của Galvin;
- đổi một phủ bằng xích thành một cặp ghép của đồ thị tách và ngược lại, và tính một phủ nhỏ nhất bằng xích kèm một chứng chỉ;
- áp dụng hai định lý cho các dãy số, cho các đoạn của đường thẳng, cho các cặp ghép và cho các tập con của một tập hữu hạn;
- chứng minh rằng các phản xích cực đại của một tập sắp thứ tự lập thành một dàn, và dùng phần tử lớn nhất của dàn này để chứng minh định lý Sperner;
- chứng minh rằng các đồ thị so sánh và đồ thị bù của chúng là hoàn hảo, và chặn số phần tử của hợp của $k$ phản xích bằng một phân hoạch thành xích.

## Kiến thức cần có

Bạn cần tập sắp thứ tự, [[poset-chain|xích]] và [[antichain|phản xích]] (@def:mob-chain, @def:mob-antichain) và [[boolean-lattice|dàn Boole]] từ D2. @sec:dlw-mirsky và @sec:dlw-sequences dùng nguyên lý chuồng bồ câu (@thm:pigeonhole-general) và định lý Erdős-Szekeres (@thm:erdos-szekeres) từ D1. @sec:dlw-matchings dùng [[bipartite-graph|đồ thị hai phía]], [[matching|cặp ghép]] và [[vertex-cover|phủ đỉnh]] cùng với định lý Kőnig (@thm:konig) và cách tìm một cặp ghép (@alg:bipartite-matching) từ D1. @sec:dlw-families dùng [[perfect-graph|đồ thị hoàn hảo]] (@def:vcol-perfect) từ D3.
