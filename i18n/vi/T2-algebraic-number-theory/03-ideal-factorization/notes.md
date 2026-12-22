---
title: "Ghi chú"
source: content/T2-algebraic-number-theory/03-ideal-factorization/notes.md
source_hash: "469356e8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kummer làm việc với các số nguyên xây dựng từ một căn của đơn vị có cấp nguyên tố. Trong một bài báo năm 1847 ông thêm vào các nhân tử nguyên tố lý tưởng ở những chỗ thiếu nhân tử thật, định nghĩa chúng bằng các phép thử tính chia hết mà chúng thỏa mãn, và chứng minh rằng cách phân tích thành chúng là duy nhất [@kummer1847]. Chứng minh tổng quát của ông cho định lý cuối cùng của Fermat với các số nguyên tố chính quy xuất hiện năm 1850 [@kummer1850]. Edwards đi theo con đường này theo thứ tự lịch sử, với một chương về các nhân tử lý tưởng và một chương về các số nguyên tố chính quy [@edwards1977].

Dedekind thay các số lý tưởng bằng các tập hợp gồm các số thật. Phần phụ lục năm 1871 của ông cho các bài giảng của Dirichlet đưa ra các iđêan cho mọi trường các số đại số [@dedekind1871]. Bài khảo luận năm 1877 giải thích lý thuyết với các số $a + b\sqrt{-5}$ [@dedekind1877], và Stillwell đã dịch nó [@dedekind1996]. Năm 1882 Dedekind và Weber xây dựng lý thuyết các hàm đại số một biến với cùng các iđêan đó [@dedekindweber1882]. Đây là một nguồn gốc của lý thuyết chung trong A7. Đặc trưng của Carlitz cho các trường có nhiều nhất hai lớp là từ năm 1960 [@carlitz1960].

## Đi tiếp từ đây

Chương 4 phân tích $p\mathcal{O}_K$ với mỗi số nguyên tố $p$, và nó nói các nguyên tố của $L$ nằm trên các nguyên tố của $K$ như thế nào. Chương 6 chứng minh rằng $\operatorname{Cl}(K)$ hữu hạn với mọi $K$, tính nó cho nhiều trường, và trở lại với các phương trình của @sec:idfn-equations. Chương 8 nối các lớp của một trường bậc hai với các dạng toàn phương hai biến, và giải thích hai hàng của @fig:idfn-classes. Chương 9 trở lại với các vành của Kummer, và Chương 10 đếm các iđêan theo chuẩn của chúng.

Trong Mathlib [@mathlib2026] chuẩn của một iđêan là `Ideal.absNorm`. Nó được định nghĩa như một đồng cấu của các vị nhóm, nên @thm:idfn-norm-multiplicative là một phần của định nghĩa. @prop:idfn-norm-determinant là `Ideal.natAbs_det_basis_change`, @prop:idfn-norm-principal là `Ideal.absNorm_span_singleton`, và @prop:idfn-finite là `Ring.HasFiniteQuotients.finite_absNorm_le`. @exr:idfn-norm-inside là `Ideal.absNorm_mem`. Quy tắc nói rằng chứa là chia hết là `Ideal.dvd_iff_le`. Nhóm lớp là `ClassGroup`, và một iđêan có lớp tầm thường khi và chỉ khi nó là iđêan chính theo `ClassGroup.mk0_eq_one_iff`. Chuẩn của một iđêan phân là `FractionalIdeal.absNorm`.

## Sách khác

[@marcus2018, Chapter 3] trình bày sự phân tích các nguyên tố trong các vành số với nhiều bài tập. [@stewarttall2015] đi từ các số đại số đến nhóm lớp và áp dụng lý thuyết cho định lý cuối cùng của Fermat. [@neukirch1999, Chapter I] ngắn gọn hơn. Cuốn sách đó chứng minh sự phân tích cho các miền Dedekind rồi xét các chuẩn và các lớp.
