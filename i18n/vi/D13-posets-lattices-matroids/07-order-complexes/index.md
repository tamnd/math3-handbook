---
title: "Phức thứ tự và định lý Philip Hall"
source: content/D13-posets-lattices-matroids/07-order-complexes/index.md
source_hash: "6961fc77"
translator: agent
reviewed_by: ""
---

Hàm Möbius của một tập sắp thứ tự là một tổng có dấu trên các xích. Chương này xem mỗi xích là một mặt của một không gian, gọi là phức thứ tự, và xem tổng đó là đặc trưng Euler rút gọn của không gian này. Khi đó các công cụ của hình học trở thành các công cụ để đếm. Một nón có số đếm bằng $0$, và một phép nối nhân các số đếm với nhau. Một phần tử có một phần tử phủ trên duy nhất có thể bỏ đi, và một thứ tự tốt của các mặt làm cho mọi dấu bằng nhau. Các chứng minh chỉ dùng các tập hữu hạn và phép đếm. Ở cuối chương, các nhãn trên các quan hệ phủ của một dàn cho $\mu$ dưới dạng một số đếm các xích, với một dấu mà ta biết trước.

::: figure fig:ocx-hexagon {fig=d13-ocx-hexagon width=0.6}
Bên trái: dàn Boole $B_3$ gồm các tập con của $\{1, 2, 3\}$. Bên phải: phần thực sự của nó, tức là sáu tập khác $\varnothing$ và $\{1, 2, 3\}$, với một đoạn thẳng nối hai tập khi tập này chứa tập kia. Các đoạn thẳng tạo thành một lục giác có $6$ đỉnh và $6$ đoạn thẳng, và $-1 + 6 - 6 = -1 = \mu(\varnothing, \{1, 2, 3\})$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính đặc trưng Euler rút gọn của một phức, kể cả bằng nón, phép nối và phép dán;
- tìm phức thứ tự của một đoạn mở, và tính $\mu$ từ phức đó bằng định lý Hall;
- đi từ một phức đến tập sắp thứ tự các mặt của nó và ngược lại, và thấy định lý tích của D2 trên các phức;
- tháo rời một tập sắp thứ tự bằng các phần tử gỡ được, và chứng minh rằng một tập sắp thứ tự tháo dỡ được (dismantlable poset) có tính chất điểm bất động;
- kiểm tra xem một thứ tự của các mặt tối đa có phải là một thứ tự bóc vỏ (shelling) hay không, tìm các tập hạn chế của nó, và đọc $\tilde{\chi}$ từ các mặt tối đa khép kín;
- chứng minh rằng một cách gán nhãn EL (EL-labelling) cho ta một thứ tự bóc vỏ, và đếm các xích giảm (falling chain) để tìm $\mu$;
- viết ra một cách gán nhãn EL của một dàn nửa môđula hoặc của một dàn phân phối, và dùng nó trên $\Pi_4$;
- tính các số $\beta(S)$ của một tập sắp thứ tự phân bậc dưới dạng số các xích có một tập điểm giảm cho trước.

## Kiến thức cần có

Bạn cần [[poset-chain|xích]] và độ dài của xích (@def:mob-chain), [[graded-poset|tập sắp thứ tự phân bậc]] (@def:mob-graded), đoạn (@def:mob-interval) và [[lattice-order|dàn]] (@def:mob-lattice) từ Chương 9 của D2. Từ cùng chương đó, bạn cần [[mobius-function-poset|hàm Möbius]] cùng với hệ thức truy hồi của nó (@prop:mob-recursion), định lý Hall (@thm:mob-hall) và định lý tích (@thm:mob-product). Bạn cũng cần các giá trị của hàm Möbius trên [[boolean-lattice|dàn Boole]], trên dàn ước, trên dàn các không gian con và trên [[partition-lattice|dàn phân hoạch]] (@thm:mob-boolean, @thm:mob-divisor, @thm:mob-subspace, @thm:mob-partition-lattice). @sec:ocx-ranks dùng các điểm giảm của hoán vị từ Chương 3 của D2 (@def:pst-descent).

Từ cuốn sách này, bạn cần [[join-irreducible-element|các phần tử bất khả quy đối với hội]] (@def:dml-join-irreducible, @prop:dml-irreducible-join), [[distributive-lattice|dàn phân phối]] (@def:dml-distributive) và [[semimodular-lattice|dàn nửa môđula]] (@def:dml-semimodular, @thm:dml-semimodular, @prop:dml-partitions) từ Chương 4. Từ Chương 5, bạn cần định lý Birkhoff (@thm:brk-birkhoff) và các xích tối đại của một [[lattice-of-down-sets|dàn các tập dưới]] (@prop:brk-maximal-chains). @sec:ocx-lattices so sánh kết quả của mục đó với định lý về dấu của Chương 6 (@thm:mfl-sign).
