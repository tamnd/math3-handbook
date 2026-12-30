---
title: "Sắp xếp siêu phẳng và đa thức đặc trưng"
source: content/D13-posets-lattices-matroids/12-hyperplane-arrangements/index.md
source_hash: "49d9d395"
translator: agent
reviewed_by: ""
---

Một tập hữu hạn các siêu phẳng trong một không gian vectơ là một sắp xếp siêu phẳng. Các giao của chúng, sắp theo quan hệ bao hàm ngược, lập thành một tập sắp thứ tự, và hàm Möbius của tập sắp thứ tự này cho đa thức đặc trưng của sắp xếp. Với các siêu phẳng đi qua một điểm chung, tập sắp thứ tự này là một dàn hình học, và đa thức là đa thức của Chương 9. Chương này tính đa thức theo bốn cách: từ hàm Möbius, từ một tổng theo các tập con, bằng phép xóa và phép hạn chế, và bằng cách đếm các điểm trên các trường hữu hạn. Các đồ thị cho sắp xếp bện và đa thức sắc độ. Các bản tịnh tiến của những siêu phẳng trong sắp xếp bện cho sắp xếp Shi (Shi arrangement) và sắp xếp Catalan, hai loại sắp xếp có đa thức với các nghiệm nguyên. Các sắp xếp siêu giải được và các sắp xếp tự do giải thích những nghiệm như vậy. @fig:har-cuts cho thấy ví dụ nhỏ nhất: ba đường thẳng trong mặt phẳng, và các tập sắp thứ tự gồm các giao của chúng.

::: figure fig:har-cuts {fig=d13-har-cuts width=0.95}
Hàng trên: ba đường thẳng $a$, $b$, $c$ ở bốn vị trí của @sec:har-opening, từ trường hợp 1 ở bên trái đến trường hợp 4 ở bên phải. Hàng dưới: mặt phẳng, các đường thẳng và các giao điểm của chúng trong từng trường hợp. Một đoạn thẳng nối hai đối tượng trong số đó khi đối tượng ở trên nằm trong đối tượng ở dưới và không có đối tượng nào nằm giữa chúng.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- quyết định xem một sắp xếp có phải là sắp xếp tâm, là cốt yếu hay ở vị trí tổng quát không, và tìm một dạng cốt yếu;
- vẽ tập sắp thứ tự các giao của một sắp xếp nhỏ, và tính đa thức đặc trưng của sắp xếp từ hàm Möbius và từ tổng Whitney theo các tập con tâm;
- dùng phép xóa và phép hạn chế, cùng với nón trên một sắp xếp, để tính các đa thức đặc trưng;
- chứng minh rằng số điểm của $\mathbb{F}_p^n$ không nằm trên siêu phẳng nào là $\chi(\mathcal{A}, p)$ với mọi số nguyên tố trừ hữu hạn số, và dùng điều này để tìm $\chi$ bằng cách đếm;
- nhận ra dàn lát cắt và đa thức sắc độ của một đồ thị trong sắp xếp của đồ thị đó;
- đếm các điểm không nằm trên siêu phẳng nào của sắp xếp Shi và sắp xếp Catalan, nhờ các cách xếp chỗ quanh một bàn tròn;
- phân tích $\chi$ thành nhân tử nhờ một xích môđula, và phát biểu định lý Terao về các sắp xếp tự do.

## Kiến thức cần có

Từ Chương 9, bạn cần dàn hình học và dàn các phẳng (@def:glt-geometric, @def:glt-lattice-of-flats, @thm:glt-correspondence, @prop:glt-intervals), đa thức đặc trưng (@def:glt-characteristic), dàn lát cắt và đa thức sắc độ (@prop:glt-examples, @prop:glt-chromatic), và các xích môđula (@def:glt-supersolvable, @cor:glt-supersolvable, @prop:glt-chordal). Từ Chương 8, bạn cần matroid vectơ và matroid chu trình (@prop:mtd-vectors, @prop:mtd-graphs, @eq:mtd-graph-rank). Từ Chương 9 của D2, bạn cần hàm Möbius, hệ thức truy hồi của nó, và nguyên lý bao hàm và loại trừ (@def:mob-mobius, @eq:mob-recursion, @prop:mob-inclusion-exclusion). Từ A1, bạn cần hạng, số chiều và định thức trên một trường (@thm:rank-nullity, @thm:row-rank-column-rank, @cor:consistency, @thm:det-invertible, @thm:det-formula). @sec:har-supersolvable dùng đồ thị dây cung của Chương 5 của D3 (@def:vcol-chordal, @thm:vcol-chordal-peo).
