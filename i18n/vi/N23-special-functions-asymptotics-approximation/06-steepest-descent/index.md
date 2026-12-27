---
title: "Phương pháp Laplace, pha dừng và đường dốc nhất"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/index.md
source_hash: "ea00f4c5"
translator: agent
reviewed_by: ""
---

Nhiều hàm được cho bởi tích phân, và tích phân thường chứa một số lớn. Tích phân của $(1 - t^2)^n$ trên $[-1, 1]$ là một ví dụ. Với $n = 1000$, không ai muốn khai triển lũy thừa này. Hình vẽ cho thấy cách làm tốt hơn: @fig:sdpt-peak cho thấy tích phân tập trung trong một vùng hẹp quanh $t = 0$, và trong vùng này hàm gần như là một hàm Gauss. Vậy giá trị của tích phân vào khoảng $\sqrt{\pi/n}$.

::: figure fig:sdpt-peak {fig=n23-sdpt-peak width=1}
(a) Các hàm $(1 - t^2)^n$ với $n = 10$, $100$ và $1000$. (b) Cũng các hàm đó theo biến $s = \sqrt n \, t$ với $n = 2$ và $n = 10$, và giới hạn $e^{-s^2}$ (nét đứt).
:::

Chương này xây dựng một lý thuyết từ ý tưởng đó. Số mũ có thể là thực, thuần ảo hoặc chỉnh hình. Trong trường hợp cuối, định lý Cauchy cho phép ta chọn đường lấy tích phân. Một đường tốt đi qua một điểm yên ngựa, và từ đó đi xuống nhanh nhất có thể ở cả hai phía. Trên một đường như vậy, tích phân lại có một đỉnh.

Bằng phương pháp này, ta tìm được dáng điệu của các hàm Airy với đối số lớn ở cả hai phía của 0, và cỡ của các hàm Bessel cấp lớn. Các công thức không dùng được ở nơi hai điểm yên ngựa nhập vào nhau, hoặc ở nơi một điểm yên ngựa nhập vào một đầu mút. Các khai triển đều khắc phục điều này. Cuối chương, cũng các đường đó được dùng để tính toán. Một tổng 10 số hạng cho $\mathrm{Ai}(5)$ với 10 chữ số.

## Mục tiêu

Sau chương này bạn có thể:

- tìm số hạng chính và số hạng hiệu chỉnh đầu tiên của một tích phân có số mũ thực lớn;
- dùng phương pháp này với nhiều biến;
- tìm các số hạng của các điểm dừng và của các đầu mút của một tích phân dao động;
- tìm các điểm yên ngựa của một hàm chỉnh hình và các hướng dốc nhất;
- dời một đường đến một điểm yên ngựa, và nói được vì sao điều này được phép;
- suy ra các dạng tiệm cận của $\mathrm{Ai}$ và $\mathrm{Bi}$, và của $J_n$ với cấp lớn;
- nói được khai triển đều là gì, và một khai triển đơn giản không dùng được ở đâu;
- tính một tích phân bằng quy tắc hình thang trên một đường dốc nhất.

## Kiến thức cần có

Từ N1 bạn cần công thức Taylor và tích phân Gauss (@thm:gaussian-integral). Từ N2 bạn cần định lý hàm ngược (@thm:inverse-function), tích phân Gauss nhiều biến (@prop:gaussian-integral-rn) và [[hessian-matrix|ma trận Hesse]]. Từ N4 bạn cần các chuỗi lũy thừa của các hàm Airy (@eq:frob-ai-bi), hàm sinh của các hàm Bessel (@eq:frob-generating) và công thức Rodrigues (@prop:frob-rodrigues).

Từ N5 bạn cần định lý Cauchy (@thm:cint-simply-connected) và công thức Cauchy cho các đạo hàm (@thm:cif-derivative-formula). Bạn cũng cần dạng địa phương của một hàm chỉnh hình (@thm:argp-local-form) và công thức phản xạ của hàm gamma (@thm:gz-reflection). Từ N6 bạn cần [[dominated-convergence-theorem|định lý hội tụ bị trội]] (@thm:mct-dominated). Từ N8 bạn cần biến đổi Fourier của các hàm trơn (@thm:ftr-inversion, @thm:ftr-multiplication).

Từ Chương 1 của cuốn này bạn cần [[gamma-function|hàm gamma]], các tích phân chỉnh hình trên nửa đường thẳng (@lem:gmfn-parameter) và hàm $\operatorname{erfc}$ (@def:gmfn-erf). Từ Chương 2 bạn cần quy tắc hình thang trên đường thẳng (@thm:eums-trapezoid-line). Từ Chương 5 bạn cần các phép toán đại số trên khai triển (@prop:asxp-algebra) và bổ đề Watson (@thm:asxp-watson). Không chứng minh nào dùng Chương 3 hay Chương 4.

Với $x > 0$, ta ký hiệu lôgarit tự nhiên là $\ln x$. Với $z \ne 0$ phức, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ là lôgarit chính với $-\pi < \operatorname{Arg} z \le \pi$, và $z^s = e^{s \operatorname{Log} z}$. Trong chương này, tham số lớn $x$ là số thực, trừ những chỗ ta nói rõ rằng $x$ là số phức. *Trơn* có nghĩa là khả vi vô hạn lần.
