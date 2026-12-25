---
title: "Ghi chú"
source: content/A7-commutative-algebra/10-valuations-dedekind/notes.md
source_hash: "812b20f0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1847, Kummer phân tích các số nguyên dựng từ các căn của đơn vị có cấp nguyên tố. Ông đưa vào các nhân tử nguyên tố lý tưởng ở những chỗ thiếu các nhân tử thực sự [@kummer1847]. Dedekind thay các nhân tử lý tưởng của Kummer bằng các tập số, tức các iđêan, trong Phụ lục X cho các bài giảng của Dirichlet năm 1871 [@dedekind1871]. Ông trở lại lý thuyết này trong Phụ lục XI của ấn bản năm 1894 [@dedekind1894]. Noether được ghi công về các tiên đề, trong đó có điều kiện dây chuyền và tính đóng nguyên. Bà cũng được ghi công về chứng minh sự phân tích duy nhất các iđêan từ các tiên đề này, trong một bài báo năm 1927 [@noether1927].

Steinitz được ghi công về cấu trúc của các môđun hữu hạn sinh trên một vành các số nguyên, trong một bài báo năm 1911 [@steinitz1911]. @thm:dede-steinitz phát biểu nó cho các môđun không xoắn trên mọi miền Dedekind.

Bài báo năm 1932 của Krull về các định giá tổng quát cho phép giá trị nằm trong một nhóm abel sắp thứ tự bất kỳ [@krull1932]. Trước đó, các giá trị là số thực. Cùng năm ấy, Prüfer nghiên cứu tính chia hết trong các trường [@prufer1932]. Các miền nguyên mà mọi iđêan hữu hạn sinh khác không đều khả nghịch mang tên ông. Tập thứ hai của Zariski và Samuel dành một chương dài cho các định giá [@zariskisamuel1960].

## Đi tiếp từ đây

Chương 8 đã làm đầy đủ một vành theo một iđêan. Chương 11 tổng quát hóa các DVR thành các vành địa phương chính quy, mà iđêan tối đại của chúng có số phần tử sinh ít nhất mà số chiều cho phép. T2 Algebraic Number Theory bắt đầu từ @prop:dede-closure và @thm:dede-factorization, chứng minh rằng nhóm lớp của một trường số là hữu hạn, và nghiên cứu các iđêan nguyên tố nằm trên một số nguyên tố. Trong G7 Algebraic Varieties, các DVR là các vành địa phương tại các điểm trơn của một đường cong, và nhóm lớp trở thành nhóm các lớp ước. G25 và A13 trở lại với các định giá và với các môđun trên miền Dedekind.

Trong Mathlib [@mathlib2026], một vành định giá là `ValuationRing`, hay `ValuationSubring` khi xét như một vành con của một trường. Một định giá là `Valuation`, với ký hiệu nhân cho các giá trị. @thm:dede-existence là `LocalSubring.exists_le_valuationSubring`, và @cor:dede-intersection là `iInf_valuationSubring_superset`. Một DVR là `IsDiscreteValuationRing`, và @thm:dede-dvr là `IsDiscreteValuationRing.TFAE`. Một miền Dedekind là `IsDedekindDomain`, với điều kiện số chiều `Ring.DimensionLEOne`, nên ở đó các trường cũng được tính. @prop:dede-local là `isDedekindDomain_iff_isDiscreteValuationRing_atPrime`, và @prop:dede-closure là `integralClosure.isDedekindDomain`. Một iđêan phân là `FractionalIdeal`, và @thm:dede-invertible là `isDedekindDomain_iff_mul_inv_cancel`. Cho sự phân tích, có `Ideal.uniqueFactorizationMonoid` và `Ideal.prod_normalizedFactors_eq_self`. Một iđêan nguyên tố khác không là một `IsDedekindDomain.HeightOneSpectrum`. Phần 1 của @prop:dede-crt là `IsDedekindDomain.exists_forall_sub_mem_ideal`, và @prop:dede-two-generators là `IsDedekindDomain.exists_eq_span_pair`. Nhóm lớp là `ClassGroup`, và `card_classGroup_eq_one_iff` là một phần của @prop:dede-class-trivial. Các chứng minh của @prop:dede-sum, @thm:dede-steinitz và @prop:dede-class-z-sqrt-5 là mới đối với thư viện này.

## Sách khác

[@atiyahmacdonald1969, Chapter 9] trình bày vành định giá rời rạc và miền Dedekind trong vài trang, còn Chương 5 của sách đó có các vành định giá. [@matsumura1986] và [@eisenbud1995] đặt cả hai vào lý thuyết tổng quát. [@swansonhuneke2006] trình bày chi tiết các định giá và bao đóng nguyên. [@zariskisamuel1958] cho lý thuyết iđêan cổ điển của miền Dedekind.
