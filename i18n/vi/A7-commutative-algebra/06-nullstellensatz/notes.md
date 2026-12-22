---
title: "Ghi chú"
source: content/A7-commutative-algebra/06-nullstellensatz/notes.md
source_hash: "dda0122e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hilbert chứng minh định lý về không điểm năm 1893, trong một bài báo về các bất biến [@hilbert1893]. Ông phát biểu nó cho các đa thức thuần nhất và khử lần lượt từng biến bằng kết thức, như @exr:nlst-hilbert làm. Cùng bài báo đó chứa một dạng thuần nhất của phép chuẩn hóa Noether. [@stevens2023] theo dõi chi tiết chứng minh này và các chứng minh ban đầu khác.

Rabinowitsch suy ra dạng mạnh từ dạng yếu trong một bài báo dài mười ba dòng [@rabinowitsch1930]. Noether dùng phép chuẩn hóa cho các bất biến của nhóm hữu hạn trong đặc số $p$ [@noether1926]. Năm 1947 Zariski đưa ra chứng minh dựa trên bổ đề của ông [@zariski1947b]. Năm 1951, Krull [@krull1951] và Goldman [@goldman1951] độc lập với nhau nghiên cứu các vành mà trong đó mọi iđêan nguyên tố đều là giao của các iđêan tối đại, và chứng minh @prop:nlst-jacobson. Krull đặt tên chúng theo Jacobson, còn Goldman gọi chúng là vành Hilbert. [@goelpatilverma2018] khảo sát các định lý này, cùng với chứng minh của @exr:nlst-uncountable.

Bài báo năm 1926 của Hermann đưa ra chặn đầu tiên cho bậc trong một chứng chỉ [@hermann1926]. Cuốn tiểu sử [@reid1970] kể câu chuyện về Hilbert và thời đại của ông.

## Đi tiếp từ đây

Chương 7 nghiên cứu độ cao của một iđêan nguyên tố qua số phương trình định nghĩa nó. Chương 9 đo số chiều của một vành địa phương theo hai cách nữa, và Chương 13 thay việc tìm kiếm trong @alg:nlst-certificate bằng cơ sở Gröbner.

Trong Mathlib [@mathlib2026], một đại số affine là `Algebra.FiniteType`, và @thm:nlst-zariski là `finite_of_finite_type_of_isJacobsonRing`, với vành cơ sở là một vành Jacobson bất kỳ. Phần 1 của @thm:nlst-weak là `MvPolynomial.isMaximal_iff_eq_vanishingIdeal_singleton`, và @thm:nlst-strong là `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`. @prop:nlst-finite-field-normalization là `exists_finite_inj_algHom_of_fg`. Bậc siêu việt là `Algebra.trdeg`, và một vành Jacobson là `IsJacobsonRing`. Các phép đổi biến tuyến tính trong @thm:nlst-noether-normalization, cùng @thm:nlst-dimension, @prop:nlst-catenary và @prop:nlst-z-residue ở dạng phát biểu tại đây, đều chưa có trong thư viện.

## Sách khác

[@atiyahmacdonald1969] chứng minh bổ đề Zariski trong phần chính văn, và để phép chuẩn hóa cùng dạng mạnh cho phần bài tập. Chương “Integral Dependence and the Nullstellensatz” của [@eisenbud1995] làm việc với vành Jacobson ngay từ đầu. [@matsumura1986] trình bày định lý này cùng với số chiều của các đại số affine.
