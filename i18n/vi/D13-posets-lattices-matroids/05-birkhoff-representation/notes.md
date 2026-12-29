---
title: "Ghi chú"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/notes.md
source_hash: "632aa219"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phần ghi chú của [@stanley2012, Chapter 3] nói rằng G. Birkhoff đã chứng minh định lý của @sec:brk-theorem, dưới dạng Định lý 17.3 trong bài báo năm 1933 của ông về sự kết hợp các đại số con [@birkhoff1933]. Cũng phần ghi chú đó nêu tên các dạng về sau của định lý cho các dàn phân phối vô hạn, của M. H. Stone và của H. A. Priestley. Phần ghi chú còn nói rằng Stanley là người đầu tiên phát biểu mối liên hệ giữa các xích của $J(P)$ và các ánh xạ bảo toàn thứ tự của $P$, trong luận án năm 1971 của ông. Đa thức zeta cũng là của ông.

Đẳng thức của @thm:brk-dimension bắt nguồn từ R. P. Dilworth, như một ứng dụng của định lý của ông về các xích [@dilworth1950, Theorem 1.2]. Gọi $k$ là số lớn nhất các phần tử cùng phủ một phần tử của một dàn phân phối hữu hạn $L$. Ông đã chứng minh rằng $L$ là một dàn con của một tích của $k$ xích, và $k$ là số nhỏ nhất có tính chất này. Với $L = J(P)$, số $k$ này là $w(P)$. Thật vậy, các tập dưới phủ $D$ thêm vào một phần tử tối tiểu của $P \setminus D$, và các phần tử tối tiểu này lập thành một phản xích. Ngược lại, với một phản xích $A$, các phần tử của $A$ là tối tiểu trong $P \setminus D$, với $D = \mathord{\downarrow} A \setminus A$.

Tên một bài báo năm 1984 của C. Blair nói rằng mọi dàn phân phối hữu hạn là một tập các cặp ghép ổn định [@blair1984]. Chúng tôi không dùng chính bài báo đó, và cách dựng trong @exr:brk-blair là của chúng tôi.

@sec:brk-dedekind liệt kê các giá trị đã biết của $D(n)$ cùng với năm và nguồn của chúng.

## Đi tiếp từ đây

Chương 6 tính các hàm Möbius của các dàn. Với một dàn phân phối, câu trả lời suy ra từ @thm:brk-birkhoff và @exr:brk-interval: đoạn $[x, y]$ là một dàn $J(Q)$, và hàm Möbius của nó bằng $0$ trừ khi $Q$ là một phản xích. Chương 6 còn giải thích các giá trị của $\Omega(P, m)$ tại các số $m$ âm, mà @exr:brk-zeta-chains gặp với tập sắp thứ tự zigzag. Cuốn A14 trình bày các dạng của định lý cho các dàn phân phối vô hạn.

## Sách khác

[@stanley2012, Sections 3.4 and 3.12] trình bày định lý và đa thức zeta, với cùng ký hiệu $J(P)$.

Trong Mathlib [@mathlib2026], `LowerSet` là kiểu các tập dưới của một thứ tự, và `LowerSet.completelyDistribLattice` biến nó thành một dàn phân phối. Phép đẳng cấu của @thm:brk-birkhoff là `OrderIso.lowerSetSupIrred`, và `LatticeHom.birkhoffFinset` nhúng một dàn phân phối hữu hạn vào một dàn các tập hữu hạn. Phiên bản Mathlib mà ấn bản này dùng không có đa thức zeta, không có số chiều của tập sắp thứ tự và không có cặp ghép ổn định.
