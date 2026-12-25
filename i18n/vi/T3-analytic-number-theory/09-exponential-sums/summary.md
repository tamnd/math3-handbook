---
title: "Tóm tắt"
source: content/T3-analytic-number-theory/09-exponential-sums/summary.md
source_hash: "27b3a1f0"
translator: agent
reviewed_by: ""
---

- Một tổng của $e(n\alpha)$ có giá trị tuyệt đối không vượt quá $\frac{1}{2 \lVert \alpha \rVert}$ (@lem:anex-geometric), và một phân số $\frac aq$ gần $\alpha$ kiểm soát tổng của các cận như vậy (@lem:anex-sum-minima). Một đạo hàm đơn điệu và cách xa các số nguyên cho một cận không chứa $N$ (@thm:anex-kusmin-landau).
- Weyl bình phương tổng nhiều lần cho tới khi pha là tuyến tính (@thm:anex-weyl).
- Van der Corput chỉ dùng các hiệu ngắn (@lem:anex-van-der-corput). Điều này cho các tiêu chuẩn đạo hàm (@thm:anex-second-derivative, @thm:anex-kth-derivative).
- Các tiêu chuẩn này chứng minh $\zeta(\frac12 + it) = O(t^{1/6} \log t)$ (@thm:anex-zeta-half) và một miền rộng hơn không chứa không điểm (@thm:anex-littlewood). Chúng cũng cho số mũ $\frac13$ trong bài toán ước số và bài toán đường tròn (@thm:anex-divisor).
- Đồng nhất thức Vaughan tách $\Lambda$ thành các tổng loại I và loại II (@thm:anex-vaughan, @lem:anex-type-one, @lem:anex-type-two). Nhờ đó ta có cận cho các tổng theo số nguyên tố (@thm:anex-vinogradov), và $p\alpha$ phân bố đều modulo 1 với $\alpha$ vô tỉ (@thm:anex-alpha-p).
- Mômen bậc bốn cho một cận của tổng Kloosterman (@thm:anex-kloosterman). Các tổng đầy đủ cho cận của các tổng không đầy đủ (@lem:anex-completion).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e(x)$ | $e^{2\pi i x}$ | @sec:anex-opening |
| $\lVert x \rVert$ | khoảng cách tới số nguyên gần nhất | @sec:anex-slow |
| $b(x)$ | $\{x\} - \frac12$ | @sec:anex-uses |
| $\Lambda_{\le U}$, $\Lambda_{> U}$ | phần của $\Lambda$ tới $U$ và phần trên $U$ | @sec:anex-vaughan |
| $S(a, b; q)$ | tổng Kloosterman | @sec:anex-complete |
| $\hat g(h)$ | biến đổi Fourier hữu hạn với $e(\frac{hn}{q})$ | @sec:anex-complete |
