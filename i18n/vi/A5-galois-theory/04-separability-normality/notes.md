---
title: Ghi chú
source: content/A5-galois-theory/04-separability-normality/notes.md
source_hash: "16089b72"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phần tử nguyên thủy có trước cả từ “trường”. Galois [@galois1846] mở đầu bản luận văn năm 1830 của ông bằng nó. Cho một phương trình có các nghiệm phân biệt $a, b, c, \dots$, ông lập một hàm $V = Aa + Bb + Cc + \dots$ với các hệ số nguyên được chọn sao cho các giá trị của nó dưới các phép hoán vị các nghiệm đều phân biệt. Khi đó mọi nghiệm là một hàm hữu tỉ của $V$. Đây là @thm:sepn-primitive-element cho trường phân rã, với cùng cách chọn hệ số để tránh hữu hạn va chạm như trong @fig:sepn-primitive. Galois giả thiết các nghiệm phân biệt, và trên $\mathbb{Q}$ điều này không tốn gì.

Steinitz [@steinitz1910] viết lý thuyết trừu tượng đầu tiên về trường vào năm 1910. Ông gặp các trường đặc số $p$ không hoàn chỉnh, chẳng hạn $\mathbb{F}_p(t)$, và ông đưa ra các mở rộng tách được và không tách được mà chương này nghiên cứu. Ông cũng chứng minh rằng một mở rộng hữu hạn là mở rộng đơn khi và chỉ khi nó có hữu hạn trường trung gian (@exr:sepn-steinitz).

Artin [@artin1944] xây dựng lại lý thuyết Galois quanh đại số tuyến tính trong các bài giảng của ông ở Notre Dame. Các mở rộng chuẩn tắc theo nghĩa của ông là các trường phân rã của các đa thức tách được. Chứng minh của ông cho định lý phần tử nguyên thủy đếm các trường trung gian, như trong @exr:sepn-artin, và phép đếm các phép nhúng trong @sec:sepn-embeddings theo cách tiếp cận của ông.

## Đi tiếp về đâu

Chương 5 dựng các trường hữu hạn, là các trường hoàn chỉnh và chuẩn tắc trên $\mathbb{F}_p$, và chứng minh rằng các mở rộng của chúng là mở rộng đơn, với một phần tử sinh của nhóm cyclic làm phần tử nguyên thủy. Chương 6 gọi một mở rộng hữu hạn vừa chuẩn tắc vừa tách được là một mở rộng Galois, và theo @prop:sepn-aut-equality đó là các mở rộng có đúng $[L : K]$ tự đẳng cấu. Định lý cơ bản ghép các trường trung gian của chúng với các nhóm con của nhóm Galois, và @fig:sepn-primitive-lattice là cái nhìn đầu tiên về dàn đó. Chương 10 dùng ước chung lớn nhất với đạo hàm để kiểm tra một đa thức có các nghiệm phân biệt hay không trước khi tính nhóm Galois của nó.

Gói `separable` nhập `numfield` từ Chương 1. Trong Mathlib [@mathlib2026], `Polynomial.derivative` là đạo hàm hình thức, và `Polynomial.Separable f` nói rằng $f$ và $f'$ nguyên tố cùng nhau, như trong `Polynomial.separable_def`. `Polynomial.nodup_roots` biến tính tách được thành tính phân biệt của các nghiệm, và `Irreducible.separable` là @thm:sepn-char-zero trong đặc số 0. Trường hoàn chỉnh là `PerfectField`, với `PerfectField.ofFinite` cho các trường hữu hạn. Mở rộng chuẩn tắc là `Normal`, với `Normal.of_isSplittingField` cho một chiều của @thm:sepn-normal-splitting. Các phép nhúng là `Field.Emb`, được đếm bởi `Field.finSepDegree`, và định lý của mục cuối chương này là `Field.exists_primitive_element`.

## Các sách khác

[@dummitfoote2004, Section 13.5] trình bày các đa thức tách được và không tách được, với $x^p - t$ trên $\mathbb{F}_p(t)$ và các trường hoàn chỉnh. Mở rộng chuẩn tắc và định lý phần tử nguyên thủy có trong các Mục 14.2 và 14.4, ở đó chứng minh dùng định lý cơ bản để đếm các trường trung gian.
