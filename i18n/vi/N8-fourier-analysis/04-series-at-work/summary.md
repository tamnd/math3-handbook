---
title: "Tóm tắt"
source: content/N8-fourier-analysis/04-series-at-work/summary.md
source_hash: "8af29ba5"
translator: agent
reviewed_by: ""
---

- Bất đẳng thức Wirtinger: một hàm liên tục, thuộc lớp $C^1$ từng khúc trên $\mathbb{T}$ có trung bình $0$ thỏa mãn $\lVert f \rVert_2 \le \lVert f' \rVert_2$, với dấu bằng chỉ khi hàm có dạng $a \cos\theta + b \sin\theta$ (@thm:fwrk-wirtinger). Với các đầu mút bằng không trên $[0, \pi]$, hàm cực trị là $\sin x$ (@prop:fwrk-wirtinger-interval).
- Một đường cong đóng $z$ có chu kỳ $2\pi$ thỏa mãn $\frac{1}{2\pi} \int |z'|^2 = \sum n^2 |c_n|^2$ và có diện tích có hướng $\pi \sum n |c_n|^2$ (@prop:fwrk-area). Với một đường cong được chạy với tốc độ hằng, điều này cho đẳng thức Hurwitz $L^2 - 4\pi A = 4\pi^2 \sum (n^2 - n) |c_n|^2$, và do đó bất đẳng thức đẳng chu $4\pi A \le L^2$, với dấu bằng chỉ cho các đường tròn (@thm:fwrk-isoperimetric).
- Một dãy phân bố đều modulo $1$ khi mỗi khoảng nhận được phần công bằng của nó trong các phần lẻ (@def:fwrk-uniform-distribution). Theo tiêu chuẩn Weyl, chỉ cần kiểm tra các sóng $e^{2\pi i k x}$ (@thm:fwrk-weyl-criterion). Các bội $n\alpha$ của một số vô tỉ $\alpha$ vượt qua phép kiểm tra nhờ một tổng cấp số nhân (@thm:fwrk-equidistribution). Weyl cũng chứng minh điều này cho $p(n)$ khi một hệ số của đa thức $p$, khác hệ số tự do, là số vô tỉ (@prop:fwrk-polynomial-sequences).
- Chữ số đầu $d$ của $2^n$ có tần suất giới hạn $\log_{10}(1 + \frac1d)$, nên $30.1$ phần trăm các lũy thừa bắt đầu bằng $1$ (@cor:fwrk-benford).
- Phương trình truyền nhiệt trên đường tròn được giải bằng cách nhân các hệ số với $e^{-n^2 t}$ (@eq:fwrk-heat-series). Với các hệ số khả tổng, nghiệm trơn khi $t > 0$, nhận các giá trị ban đầu một cách liên tục, tuân theo nguyên lý cực đại và là duy nhất (@thm:fwrk-heat).
- Nghiệm là $H_t * f$, với nhân nhiệt trên đường tròn $H_t = \sum e^{-n^2 t} e^{in\theta}$ (@def:fwrk-heat-kernel). Họ $(H_t)$ là một họ các nhân tốt khi $t \to 0$ (@prop:fwrk-heat-kernel-good), nên $H_t * f \to f$ với mọi $f$ liên tục.
- Nhân de la Vallée Poussin $T_N = 2F_{2N+1} - F_N$ giữ nguyên chính xác các hệ số với $|n| \le N + 1$ (@def:fwrk-vallee-poussin). Tại một điểm mà $f$ có đạo hàm, $(T_N * f)'$ tăng không nhanh hơn $\log N$ (@prop:fwrk-vallee-poussin). Vì $T_{b^n - 1}$ cắt chuỗi Weierstrass sau số hạng thứ $n$ của nó, hàm Weierstrass không có đạo hàm tại điểm nào khi $b \ge 2$ là số nguyên và $ab > 1$ (@thm:fwrk-nowhere).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{A}(z)$ | diện tích có hướng của một đường cong đóng z, bằng một nửa tích phân của x nhân đạo hàm của y trừ y nhân đạo hàm của x trên một chu kỳ | @sec:fwrk-isoperimetric |
| $H_t$ | nhân nhiệt trên đường tròn tại thời điểm t, tổng của e^{-n^2 t} e^{i n theta} trên mọi n | @sec:fwrk-heat-kernel |
| $T_N$ | nhân de la Vallée Poussin 2 F_{2N+1} - F_N | @sec:fwrk-nowhere |
