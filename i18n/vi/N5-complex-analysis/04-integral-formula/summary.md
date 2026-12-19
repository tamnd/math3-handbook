---
title: Tóm tắt
source: content/N5-complex-analysis/04-integral-formula/summary.md
source_hash: "c456b08a"
translator: agent
reviewed_by: ""
---

- Nếu $\bar D(a, r)$ nằm trong tập mở mà $f$ chỉnh hình trên đó, thì $f(z) = \frac{1}{2\pi i} \oint_{C(a, r)} \frac{f(\zeta)}{\zeta - z} \, d\zeta$ với $|z - a| < r$ (@thm:cif-integral-formula). Tại tâm, điều này nói rằng $f(a)$ là trung bình của $f$ trên đường tròn (@prop:cif-mean-value).
- Một hàm chỉnh hình là giải tích: chuỗi Taylor của nó tại $a$ hội tụ về nó trên đĩa lớn nhất tâm $a$ trong miền xác định, với các hệ số cho bởi tích phân (@thm:cif-analytic). Nó có đạo hàm mọi cấp, cho bởi @eq:cif-derivatives (@cor:cif-smooth, @thm:cif-derivative-formula).
- Các ước lượng Cauchy chặn $|f^{(n)}(a)|$ bởi $n! M_r/r^n$ (@thm:cif-estimates). Chúng cho định lý Liouville, rằng các hàm nguyên bị chặn là hằng (@thm:cif-liouville), dạng đa thức của nó (@prop:cif-polynomial-growth) và định lý cơ bản của đại số (@thm:cif-fta).
- Một hàm liên tục có tích phân trên mỗi tam giác bằng $0$ là chỉnh hình (@thm:cif-morera). Giới hạn đều địa phương của các hàm chỉnh hình là chỉnh hình, và các đạo hàm cũng hội tụ (@def:cif-locally-uniform, @thm:cif-weierstrass, @cor:cif-series). Tích phân với tham số chỉnh hình là chỉnh hình (@prop:cif-integral-holomorphic).
- Mỗi không điểm của một hàm chỉnh hình không bằng $0$ gần nó có cấp hữu hạn, và $f(z) = (z - a)^m g(z)$ với $g(a) \ne 0$ (@def:cif-order-of-zero, @prop:cif-factor). Các không điểm là cô lập, và hai hàm chỉnh hình trên một miền trùng nhau trên một tập có điểm giới hạn trong miền thì bằng nhau (@prop:cif-zeros-isolated, @thm:cif-identity).
- Trên một miền, $|f|$ không có cực đại địa phương trừ khi $f$ là hằng, nên trên một bao đóng compact cực đại nằm trên biên (@thm:cif-maximum-modulus, @cor:cif-maximum-boundary). Khi không có không điểm, điều tương tự đúng cho cực tiểu (@cor:cif-minimum-modulus).
- Nếu chu trình $\Gamma$ không quấn quanh điểm nào ngoài $U$, thì $n(\Gamma, z) f(z) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{\zeta - z} \, d\zeta$ và $\oint_\Gamma f = 0$. Chứng minh của Dixon dùng tính liên tục của thương sai phân và định lý Liouville (@lem:cif-difference-quotient, @thm:cif-general-formula).
- Công thức hình thang với $N$ điểm trên một đường tròn cho các hệ số Taylor dưới dạng một tổng Fourier rời rạc (@alg:cif-coefficients). Sai số của nó là tổng chồng phổ của @eq:cif-aliasing, giảm như $(r/\rho)^N$ (@prop:cif-trapezoid-error), cộng với một sai số làm tròn khoảng $\varepsilon \max |f|/r^n$ (@eq:cif-rounding).
