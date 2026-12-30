---
title: "Ghi chú"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/notes.md
source_hash: "83811d2a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1969, Moody nghiên cứu các đại số mà tập sách này gọi là afin, dưới tên gọi các đại số Lie Euclid [@moody1969]. Sun ghi công cho Garland (1980) về sự tồn tại của các mở rộng tâm phổ dụng của các đại số Lie hoàn hảo. Ông ghi công cho Kassel (1984) về các mở rộng tâm phổ dụng của các đại số đa vòng không xoắn, được dựng từ các vi phân Kähler [@sun2010]. Với sự thể hiện bằng các đại số vòng, ta theo [@kac1990, Chapters 7 and 8] và [@kleshchev2007, Chapters 7 and 8].

## Đi tiếp từ đây

Chương 6 dùng mức và các trọng cơ bản cho các môđun khả tích của $\mathfrak{g}(A)$.

Trong Mathlib [@mathlib2026], `LieAlgebra.loopAlgebra R A L` là đại số `AddMonoidAlgebra R A ⊗[R] L`, tức là đại số vòng khi $A = \mathbb{Z}$. Định nghĩa `LieAlgebra.LoopAlgebra.twoCocycleOfBilinear` dựng đối chu trình $\psi$ từ một dạng đối xứng bất biến. `LieAlgebra.Extension.ofTwoCocycle` dựng mở rộng tâm của @prop:afla-extensions.

## Sách khác

[@kac1990, Chapter 7] chứng minh sự thể hiện của các đại số không xoắn, và [@kac1990, Chapter 8] bàn về các đại số xoắn. [@kleshchev2007] trình bày cùng các cách dựng ấy trong một tập bài giảng. [@chari2010] là một bài tổng quan về các môđun hữu hạn chiều của các đại số vòng.

## Cùng trao đổi

1. Vì sao chứng minh của @thm:afla-cohomology chỉ cần bổ đề Whitehead cho các môđun hữu hạn chiều, trong khi $L\dot{\mathfrak{g}}$ vô hạn chiều?
2. Không có $d$, đại số $\hat L$ có cùng các phần tử sinh $e_i$, $f_i$ (@exr:afla-derived). Phần nào của @prop:kmal-recognition không đúng với $\hat L$?
3. Giải thích cho một người bạn vì sao $K$ tác động bằng $0$ trên các môđun hữu hạn chiều, và vì sao không có cặp ma trận $x, y$ nào thỏa hệ thức Heisenberg $[x, y] = 1$.
4. Dự án nhỏ: mở rộng chương trình `examples/A20/loop` cho đại số vòng xoắn của $\mathfrak{sl}_4$, và kiểm tra xem các phần tử sinh của nó cho ma trận Cartan nào.
