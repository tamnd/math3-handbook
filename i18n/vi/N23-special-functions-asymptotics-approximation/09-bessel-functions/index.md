---
title: "Các hàm Bessel"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/index.md
source_hash: "10126ed0"
translator: agent
reviewed_by: ""
---

Hãy nghĩ đến nhiệt trong một hình trụ, ánh sáng phía sau một lỗ tròn, âm thanh của một cái trống, hoặc một sóng bị một quả cầu tán xạ. Trong mỗi bài toán này, khoảng cách $r$ đến một điểm hoặc đến một trục là biến tự nhiên, và cùng những hàm của $r$ xuất hiện. Đó là các hàm Bessel $J_\nu$ và những hàm họ hàng của chúng. Đối với đường tròn, chúng có vị trí mà hàm sin và hàm côsin có đối với sợi dây. @fig:bsfn-drum cho thấy vai trò của chúng.

::: figure fig:bsfn-drum {fig=n23-bsfn-drum width=0.9}
Sáu dạng dao động đầu tiên của một mặt trống tròn, từ tần số thấp nhất đến các tần số cao hơn. Màng đứng yên trên các đường nét đứt, và tại mỗi thời điểm, hai sắc độ đánh dấu các phần chuyển động ngược chiều nhau. Bên dưới mỗi dạng dao động là cặp $(n, k)$ và tần số chia cho tần số thấp nhất.
:::

Trong cuốn đầu tiên về phương trình vi phân, ta đã gặp $J_\nu$ dưới dạng một chuỗi lũy thừa. Một chuỗi lũy thừa tại 0 không cho thấy hàm có dáng điệu như thế nào ở xa. Khi $x$ lớn, chuỗi của $J_0(x)$ là tổng của những số rất lớn triệt tiêu nhau, và không có gì trong các số hạng cho thấy rằng $J_0$ có vô hạn không điểm cách nhau những khoảng gần bằng $\pi$.

Chương này cho $J_\nu(z)$ dưới những dạng khác: các tích phân trên một đoạn thẳng, trên một đường tròn và trên một đường đi ra vô cực, và một tích vô hạn theo các không điểm. Mỗi dạng cho thấy một mặt của hàm này. Các tích phân cho khai triển khi $z$ lớn, với một cận sai số đơn giản hết mức mà ta có thể mong đợi. Khai triển này cho các không điểm, trước hết một cách thô, rồi bằng một chuỗi tiệm cận. Các không điểm cho tích vô hạn, và cho các tổng $\sum j_{\nu,k}^{-2}$ mà không cần giá trị của một không điểm nào. Với các không điểm, ta có thể khai triển một hàm trên một đĩa theo các dạng dao động của mặt trống. Hai họ hàm đến từ $J_\nu$ khi ta thay đổi đối số hoặc cấp. Các hàm biến dạng $I_\nu$ và $K_\nu$ tăng và giảm thay vì dao động, còn các hàm cầu $j_n$ dùng cho các sóng trong không gian.

## Mục tiêu

Sau chương này bạn có thể:

- làm việc với $J_\nu$ và $Y_\nu$ có cấp và đối số phức, và tính định thức Wronski của chúng;
- viết $J_\nu$ dưới dạng tích phân theo ba cách, và chọn dạng mà một bài toán cần;
- tìm biến đổi Fourier của một hàm xuyên tâm trên $\mathbb{R}^d$;
- nêu khai triển Hankel của $J_\nu(z)$ khi $z$ lớn, và chặn sai số của khai triển này khi $\nu$ thực và $x > 0$;
- chứng minh rằng các không điểm của $J_\nu$ là thực và đơn khi $\nu > -1$, đếm chúng và xấp xỉ chúng;
- tính các tổng theo các không điểm từ tích vô hạn;
- dùng $I_\nu$ và $K_\nu$, và viết hàm Airy qua $K_{1/3}$;
- khai triển một hàm thành chuỗi Fourier-Bessel;
- khai triển một sóng phẳng theo các sóng cầu;
- chọn một phương pháp tốt để tính $J_n(x)$ với $n$ và $x$ cho trước.

## Kiến thức cần có

Từ N1 bạn cần phương pháp Newton (@alg:newton), và từ N2 bạn cần định lý hàm ẩn (@thm:implicit-function-two-variables). Từ N3 bạn cần định lý nói rằng các mômen xác định một hàm liên tục (@prop:sw-moments). Từ N4 bạn cần chuỗi và các hệ thức truy hồi của $J_\nu$ (@def:frob-bessel, @prop:frob-bessel-recurrence), các đa thức Legendre (@def:frob-legendre-poly) và các hàm Airy (@eq:frob-ai-bi). Một bài tập dùng định lý so sánh Sturm (@thm:strm-comparison).

Từ N5 bạn cần định lý Cauchy (@thm:cint-simply-connected), [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity), định lý Weierstrass và định lý Liouville (@thm:cif-weierstrass, @thm:cif-liouville), và định lý Hurwitz (@thm:argp-hurwitz). Bạn cũng cần công thức phản xạ và tích phân Beta (@thm:gz-reflection, @prop:gz-beta-gamma), và định lý phân tích Hadamard (@thm:ent-hadamard). Từ N6 bạn cần định lý hội tụ bị trội (@thm:mct-dominated), định lý Fubini (@thm:fub-fubini), định lý cơ bản cho tích phân Lebesgue (@thm:ldiff-ftc) và tọa độ cực trong $\mathbb{R}^d$ (@thm:cvar-polar). Từ N7 bạn cần các họ trực chuẩn (@thm:hilb-parseval), và từ N8 bạn cần biến đổi Fourier. Hai bài tập dùng định lý Plancherel (@thm:plch-plancherel) và sự hội tụ tuyệt đối của chuỗi Fourier (@thm:fser-absolute-convergence).

Từ Chương 1 của cuốn này bạn cần [[digamma-function|hàm digamma]] tại các số nguyên dương, các tích phân chỉnh hình trên nửa đường thẳng (@lem:gmfn-parameter) và tích phân Hankel (@thm:gmfn-hankel). Từ Chương 5 bạn cần khái niệm [[asymptotic-expansion|khai triển tiệm cận]]. Không chứng minh nào dùng Chương 2, 3, 4, 6, 7 hay 8.

Với $x > 0$, ta ký hiệu lôgarit tự nhiên là $\ln x$. Với $z \ne 0$ phức, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ là lôgarit chính với $-\pi < \operatorname{Arg} z \le \pi$, và $z^s = e^{s \operatorname{Log} z}$. *Mặt phẳng có vết cắt* là $\mathbb{C} \setminus (-\infty, 0]$, và $\sqrt z = z^{1/2}$. Số $j_{\nu,k}$ là không điểm dương thứ $k$ của $J_\nu$, và $H_m = 1 + \frac12 + \dots + \frac1m$ là một số điều hòa. Hàm $j_n$ có một chỉ số là một hàm Bessel cầu (@def:bsfn-spherical).
