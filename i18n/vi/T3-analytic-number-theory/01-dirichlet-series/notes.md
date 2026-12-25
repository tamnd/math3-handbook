---
title: "Ghi chú"
source: content/T3-analytic-number-theory/01-dirichlet-series/notes.md
source_hash: "4f27ae51"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler tìm ra tích của $\zeta(s)$ và sự phân kỳ của $\sum \frac1p$ vào năm 1737 [@euler1737]. Dirichlet tìm ra giá trị trung bình của $\tau(n)$ với sai số $O(\sqrt x)$ vào năm 1849 [@dirichlet1849]. Mertens chứng minh các định lý của ông về các tổng và tích theo các số nguyên tố vào năm 1874 [@mertens1874]. Kết quả về sự hội tụ trong các nửa mặt phẳng là của J. L. W. V. Jensen, năm 1884 [@jensen1884], và E. Cahen phát triển lý thuyết này vào năm 1894 [@cahen1894]. Landau chứng minh bổ đề của ông vào năm 1905 [@landau1905]. Ông dùng nó cho một khẳng định của Chebyshev về các số nguyên tố dạng $4n + 1$ và $4n + 3$. Chứng minh trong @exr:ands-turan là của P. Turán, năm 1934 [@turan1934].

## Đi tiếp từ đây

Chương 2 thác triển $\zeta(s)$ vào dải tới hạn. Chương 3 đảo ngược @prop:ands-integral-formula: một tích phân chu tuyến cho số hạng chính của $A(x)$, và điều này chứng minh định lý số nguyên tố. Chương 7 dùng bổ đề Landau cho tích phân, và Chương 9 trở lại với bài toán ước số.

## Sách khác

[@montgomeryvaughan2007, Chương 1 và 2] có lý thuyết của chương này và nhiều bài tập hơn hẳn. [@davenport2000, Chương 7] có các tổng theo các số nguyên tố, [@titchmarsh1986, Chương 1] có các chuỗi tạo nên từ $\zeta(s)$, và [@hardyriesz1915] có sự hội tụ của các chuỗi Dirichlet tổng quát.

Mathlib có một phần lớn của chương này [@mathlib2026]. Nó có `sum_mul_eq_sub_integral_mul` cho phép lấy tổng từng phần, `LSeries_eq_mul_integral` cho @prop:ands-integral-formula và `LSeries_injOn` cho @thm:ands-uniqueness. Các chuỗi của $\mu$ và $\Lambda$ là `ArithmeticFunction.LSeries_zeta_mul_Lseries_moebius` và `ArithmeticFunction.LSeries_vonMangoldt_eq_deriv_riemannZeta_div`. Một phần của bổ đề Landau là `LSeries.positive_of_differentiable_of_eqOn`. `LSeries` của Mathlib là một tổng hội tụ tuyệt đối. Chúng tôi không tìm thấy hoành độ $\sigma_c$ và cũng không tìm thấy định lý Mertens nào. Một mô-đun Lean cho chương này sẽ là `Math3/T3/Ch01DirichletSeries.lean`.
