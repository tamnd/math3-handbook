---
title: "Ghi chú"
source: content/N8-fourier-analysis/09-finite-abelian-groups/notes.md
source_hash: "801949fa"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gauss đã tìm ra một biến đổi nhanh từ lâu trước khi có máy tính. Luận văn tiếng Latinh của ông về nội suy bằng các tổng côsin và sin tách một tập các giá trị cách đều thành các tập nhỏ hơn và ghép các kết quả. Nó được viết vào khoảng năm 1805 và mãi đến năm 1866 mới được in, trong tuyển tập các công trình của ông [@gauss1866]. [@heideman1984] mô tả văn bản đó và các công trình về sau đã tiến gần tới nó. Cooley và Tukey công bố bài báo năm trang của họ vào năm 1965 [@cooley1965].

Dirichlet chứng minh định lý của ông về các số nguyên tố trong cấp số cộng vào năm 1837 [@dirichlet1837]. Ông viết các đặc trưng bằng các căn của đơn vị, không có khái niệm tổng quát về nhóm. Năm 1923, Walsh đưa ra một hệ trực chuẩn đầy đủ gồm các hàm trên một khoảng, nhận các giá trị $1$ và $-1$ ở ngoài các bước nhảy của chúng [@walsh1923].

## Đi tiếp từ đây

Chương 10 đưa đường tròn, đường thẳng, các số nguyên và các nhóm hữu hạn vào một lý thuyết, đối ngẫu Pontryagin. Chương 11 trở lại với $\mathbb{Z}/N\mathbb{Z}$ và chứng tỏ rằng một hàm và biến đổi của nó không thể cùng có ít giá trị khác không. Tập T3 dùng các đặc trưng Dirichlet cho các số nguyên tố, và tập C6 dùng biến đổi nhanh để lọc và nén tín hiệu.

## Sách khác

[@steinshakarchi2003a, Chapters 7 and 8] bàn về các nhóm abel hữu hạn, rồi chứng minh đầy đủ định lý Dirichlet. [@levin2017] là một cuốn sách về thời gian trộn, và [@higham2002, Chapter 24] nghiên cứu các sai số làm tròn của biến đổi nhanh.

Mathlib có các đặc trưng của một nhóm abel hữu hạn dưới tên `AddChar G ℂ`, và với $\mathbb{Z}/N\mathbb{Z}$, đẳng cấu với nhóm đối ngẫu là `AddChar.zmodAddEquiv` [@mathlib2026]. @thm:fagr-orthogonality là `AddChar.wInner_cWeight_eq_boole`, tổng trên các đặc trưng trong @eq:fagr-dual-orthogonality là `AddChar.sum_apply_eq_ite`, và cơ sở gồm các đặc trưng là `AddChar.complexBasis`. Biến đổi trên $\mathbb{Z}/N\mathbb{Z}$ là `ZMod.dft`, một tổng không có thừa số theo `ZMod.dft_apply`, với công thức nghịch đảo `ZMod.invDFT_apply`. @thm:fagr-double-dual là `AddChar.doubleDualEquiv`. Các đặc trưng Dirichlet là `DirichletCharacter`, và định lý Dirichlet là `Nat.infinite_setOfPred_prime_and_eq_mod`. Chúng tôi không tìm thấy biến đổi nhanh nào và biến đổi Walsh-Hadamard nào trong Mathlib. Một mô-đun Lean cho chương này sẽ là `Math3/N8/Ch09FiniteAbelianGroups.lean`.
