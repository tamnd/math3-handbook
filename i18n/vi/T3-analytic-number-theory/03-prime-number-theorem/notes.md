---
title: "Ghi chú"
source: content/T3-analytic-number-theory/03-prime-number-theorem/notes.md
source_hash: "7836e1fc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Legendre đề xuất $\frac{x}{\log x - 1.08366}$ cho $\pi(x)$ vào năm 1808 [@legendre1808]. Chebyshev xác định đúng cấp độ lớn của $\pi(x)$ và chứng minh định đề Bertrand vào năm 1852 [@chebyshev1852]. Riemann thác triển $\zeta(s)$ vào năm 1859 và nối các không điểm của nó với các số nguyên tố [@riemann1859]. J. Hadamard [@hadamard1896] và Ch.-J. de la Vallée Poussin [@vallee1896] chứng minh định lý số nguyên tố vào năm 1896. Bài báo của Hadamard chứng tỏ $\zeta(s)$ không có không điểm trên đường thẳng $\sigma = 1$, và từ đó suy ra định lý. E. Landau đưa ra một chứng minh mới vào năm 1903 [@landau1903]. S. Ikehara suy ra định lý từ công trình của N. Wiener vào năm 1931 [@ikehara1931], và định lý tổng quát của Wiener ra đời năm 1932 [@wiener1932]. Các chứng minh sơ cấp ra đời năm 1949 [@selberg1949; @erdos1949]. D. J. Newman công bố chu tuyến của mình vào năm 1980 [@newman1980]. Chúng tôi theo phiên bản dùng tích phân của D. Zagier [@zagier1997].

## Đi tiếp từ đây

Chương 5 chứng minh định lý cho các số nguyên tố trong cấp số cộng bằng @thm:anpt-tauberian. Chương 6 tìm một miền không chứa không điểm ở bên trái đường thẳng $\sigma = 1$. Chương 7 chuyển miền này thành một số hạng sai số, nối sai số với các không điểm của $\zeta(s)$ và phát biểu định lý Littlewood. Chương 12 trở lại với $M(x)$.

## Sách khác

[@korevaar1982] trình bày ngắn gọn phương pháp của Newman. [@montgomeryvaughan2007, Các mục 8.1 đến 8.3] có các dạng của định lý, một chứng minh sơ cấp và định lý của Wiener và Ikehara. [@ingham1932, Các chương 1 và 2] là một tài liệu kinh điển.

Mathlib có định lý số nguyên tố [@mathlib2026]: `Chebyshev.tendsto_psi_div_atTop`, `Chebyshev.isEquivalent_theta_id` và `Nat.isEquivalent_primeCounting`. Với các số nguyên tố $p_n$, thư viện này chỉ có $p_{n + 1} \sim p_n$, dưới tên `Nat.isEquivalent_nth_prime_succ`. Chứng minh ở đó dùng `WienerIkehara.tendsto_sum_div`. Bước từ $\theta$ sang $\pi$ là `Chebyshev.primeCounting_eq_theta_div_log_add_integral`. Chúng tôi không tìm thấy ở đó định lý Newman và công thức Selberg. Một mô-đun Lean cho chương này sẽ là `Math3/T3/Ch03PrimeNumberTheorem.lean`.
