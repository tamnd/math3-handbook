---
title: "Ghi chú"
source: content/A7-commutative-algebra/05-integral-extensions/notes.md
source_hash: "cb364c55"
translator: agent
reviewed_by: ""
---

## Lịch sử

Dedekind viết Phụ lục X cho các bài giảng của Dirichlet. Trong ấn bản năm 1871, phụ lục này định nghĩa các số nguyên của một trường số đại số là nghiệm của các đa thức monic có hệ số nguyên [@dedekind1871]. Ông chỉ ra rằng chúng tạo thành một vành, và ông thay các số bằng các iđêan để khôi phục sự phân tích duy nhất trong những vành như $\mathbb{Z}[\sqrt{-5}]$. Bài báo năm 1927 của Noether biến lý thuyết của ông thành các tiên đề [@noether1927]. Trong số đó có điều kiện vành phải đóng nguyên, và sự phụ thuộc nguyên trên một vành trở thành một khái niệm riêng. Krull là người đầu tiên chứng minh tính nằm trên, tính không so sánh được và tính đi lên cho các miền nguyên. Ông cũng chứng minh tính đi xuống cho các miền nguyên trên một vành cơ sở đóng nguyên [@swansonhuneke2006, Section 2.2]. Năm 1946, Cohen và Seidenberg chứng minh các định lý này trong khung tổng quát hơn [@cohenseidenberg1946]. Đó là tính nằm trên và tính đi lên cho mọi mở rộng nguyên, cùng tính đi xuống khi vành cơ sở là một miền đóng nguyên.

## Đi tiếp từ đây

Chương 6 chứng minh bổ đề Zariski bằng tính nguyên, và phép chuẩn hóa Noether làm cho mọi đại số affine trở thành nguyên và hữu hạn trên một vành đa thức. Chương 7 so sánh các số chiều bằng @cor:intx-dimension và @thm:intx-going-down. Chương 10 nghiên cứu các miền Dedekind, tức là các miền Noether đóng nguyên có số chiều $1$. Theo @thm:intx-finite-closure, vành các số nguyên của một trường số là một miền như vậy.

Trong Mathlib [@mathlib2026], một phần tử nguyên là `IsIntegral`, và một mở rộng nguyên là `Algebra.IsIntegral`. Một đại số hữu hạn là `Module.Finite`, và @thm:intx-integral-criteria đi qua `IsIntegral.of_finite`. Tháp các mở rộng nguyên là `isIntegral_trans` và `Algebra.IsIntegral.trans`. Bao đóng nguyên là `integralClosure`, với vị từ `IsIntegralClosure`. Một miền đóng nguyên là `IsIntegrallyClosed`, với `IsIntegrallyClosed.isIntegral_iff`, và @prop:intx-ufd-normal là thể hiện `UniqueFactorizationMonoid.instIsIntegrallyClosed`. @prop:intx-field là `Algebra.IsIntegral.isField_iff_isField`, với `isField_of_isIntegral_of_isField` cho một chiều. @thm:intx-lying-over là `Ideal.exists_ideal_over_prime_of_isIntegral`, với `Ideal.exists_ideal_over_maximal_of_isIntegral` và `Ideal.isMaximal_comap_of_isIntegral_of_isMaximal` cho các iđêan tối đại. @prop:intx-incomparability là `Ideal.under_lt_under_of_integral_mem_sdiff`. Một iđêan nguyên tố nằm trên một iđêan nguyên tố khác là `Ideal.LiesOver`. @thm:intx-going-up là thể hiện `Algebra.HasGoingUp.of_isIntegral` của lớp `Algebra.HasGoingUp`. Nó được dùng qua `Ideal.exists_ideal_ge_liesOver_of_le` và, cho một bước ngặt, `Ideal.exists_ideal_gt_liesOver_of_lt`. @thm:intx-going-down là một thể hiện không có tên riêng của lớp `Algebra.HasGoingDown`, trong tệp `Mathlib/RingTheory/IntegralClosure/GoingDown.lean`. Giống như chương này, nó đòi hỏi vành ở trên là một miền nguyên, dưới dạng `IsDomain` và `FaithfulSMul`. Nó được dùng qua `Ideal.exists_ideal_le_liesOver_of_le` và, cho một bước ngặt, `Ideal.exists_ideal_lt_liesOver_of_lt`. @thm:intx-finite-closure là `IsIntegralClosure.finite`, và câu cuối của nó là `IsIntegralClosure.isNoetherianRing`. Dạng vết là `Algebra.traceForm`, và @lem:intx-trace-form là `traceForm_nondegenerate`. @lem:intx-trace-integral là `Algebra.isIntegral_trace`, và biệt thức của @eq:intx-discriminant là `Algebra.discr`. @cor:intx-dimension chưa có trong thư viện.

## Sách khác

[@atiyahmacdonald1969, Chapter 5] chứng minh các định lý của chương này rồi chuyển sang các vành định giá. Chương “Integral Dependence and the Nullstellensatz” của [@eisenbud1995] nối tính nguyên với Nullstellensatz. [@matsumura1986] trình bày các mở rộng nguyên cùng tính đi lên và tính đi xuống trong một mục ngắn.
