---
title: "Ghi chú"
source: content/A8-representations-of-finite-groups/02-maschke/notes.md
source_hash: "a99398e9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Maschke chứng minh một trường hợp riêng của tính hoàn toàn khả quy trong một bài báo năm 1898 về các hệ số của các nhóm hữu hạn những phép thế tuyến tính [@maschke1898], và trường hợp tổng quát trên số phức vào năm 1899 [@maschke1899]. Tiêu đề bài báo của ông nói rằng một nhóm hữu hạn mà các ma trận có chung một khối hệ số bằng không thì không bắc cầu, tức là nó tách ra, như trong @exr:msk-maschke1899. Năm 1898, Moore, và độc lập với ông là Loewy, chứng minh rằng một nhóm hữu hạn những phép thế tuyến tính giữ nguyên một dạng Hermite xác định dương [@moore1898], đó chính là @thm:msk-invariant-inner-product. Một năm trước đó, Hurwitz đã sinh ra các bất biến bằng phép lấy tích phân trên các nhóm $SO(n)$ và $U(n)$ [@hurwitz1897]. Năm 1924, Schur dùng tích phân của Hurwitz để chứng minh tính hoàn toàn khả quy cho các nhóm phép quay. Năm 1925, Weyl mở rộng điều này cho các nhóm Lie nửa đơn compact, và nhờ thủ thuật unita của ông, cho các nhóm nửa đơn phức [@weyl1925]. Năm 1905, Schur xây dựng lại lý thuyết đặc trưng từ bổ đề của ông, với các tổng trên nhóm là công cụ chính [@schur1905].

## Đi tiếp từ đây

Chương 3 áp dụng phép lấy trung bình của @sec:msk-averaging cho $\operatorname{Hom}(V, W)$ và chứng minh tính trực giao của các đặc trưng. Mục 3.5 của chương đó nghịch đảo biến đổi Fourier của @def:msk-fourier, và Mục 3.6 cho các phép chiếu lên các thành phần đẳng hình bằng các đặc trưng. Chương 10 phân loại các biểu diễn thực, và Chương 11 nghiên cứu trường hợp đặc số chia hết $|G|$. Các vành nửa đơn của A6, Chương 10 và 11, là bối cảnh của @cor:msk-semisimple. Tích trong, toán tử unita và định lý phổ của A2, Chương 8 và 9, là công cụ của @sec:msk-unitary.

Trong Mathlib [@mathlib2026], @thm:msk-maschke là `MonoidAlgebra.Submodule.exists_isCompl`, và nó cho instance `IsSemisimpleModule` với mọi môđun trên `MonoidAlgebra k G`. @cor:msk-semisimple là instance `IsSemisimpleRing`. Phần tử lấy trung bình là `GroupAlgebra.average`, toán tử lấy trung bình là `Representation.averageMap`, và `Representation.isProj_averageMap` nói rằng nó là một phép chiếu lên các bất biến. @prop:msk-invariants-dim là `FDRep.average_char_eq_finrank_invariants`. @thm:msk-invariant-inner-product, @thm:msk-regular và @prop:msk-converse chưa có trong Mathlib ở dạng này.

## Sách khác

[@serre1977, Chapter 1] chứng minh định lý Maschke bằng cả hai cách lấy trung bình, của một phép chiếu và của một tích trong, và [@serre1977, Chapter 2] tìm biểu diễn chính quy. [@fultonharris1991, Lecture 1] chứng minh tính hoàn toàn khả quy trong vài dòng và chuyển ngay sang các đặc trưng. [@jamesliebeck2001, Chapter 8] chứng minh định lý Maschke với nhiều ví dụ, và chỉ ra chỗ nó không còn đúng khi đặc số chia hết $|G|$.
