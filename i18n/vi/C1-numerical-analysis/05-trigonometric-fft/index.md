---
title: Nội suy lượng giác và biến đổi Fourier nhanh
source: content/C1-numerical-analysis/05-trigonometric-fft/index.md
source_hash: "c7d1ca78"
translator: agent
reviewed_by: ""
---

Chương 3 và Chương 4 xấp xỉ các hàm trên một khoảng bằng đa thức. Nhiều hàm trong khoa học là tuần hoàn, như một sóng âm hay nhiệt độ trong một năm. Với các hàm này, cơ sở tự nhiên không phải là $1, x, x^2, \dots$ mà là các sóng $e^{ikx}$, và các điểm tự nhiên là các điểm cách đều. @fig:tgi-opening cho thấy hàm tuần hoàn $e^{\sin 2x}$ và các đa thức nội suy qua 8 và 16 mẫu của nó.

::: figure fig:tgi-opening {fig=c1-tgi-opening width=0.95}
Hàm $f(x) = e^{\sin 2x}$ (màu xám) trên $[0, 2\pi]$ và đa thức nội suy lượng giác của nó (màu nhấn) qua $N$ mẫu cách đều (các chấm). (a) $N = 8$: sai số lớn nhất là $0.0785$. (b) $N = 16$: sai số lớn nhất là $0.00107$, và không thể phân biệt hai đường cong.
:::

Khi gấp đôi số điểm, sai số nhỏ đi 73 lần. Với đa thức trên các điểm cách đều, Chương 3 cho thấy điều ngược lại, nhưng ở đây cả hàm lẫn cơ sở đều tuần hoàn.

Các hệ số của đa thức nội suy là một biến đổi Fourier rời rạc của các mẫu, nên chi phí của phương pháp là chi phí của biến đổi đó. Tổng trực tiếp cần $N^2$ phép nhân, còn biến đổi Fourier nhanh, hay FFT, cần khoảng $\frac{N}{2} \log_2 N$. Với FFT, các phép tích chập, tích của các đa thức dài và của các số nguyên dài, đạo hàm của dữ liệu tuần hoàn và các hệ số Chebyshev của Chương 4 đều tốn $O(N \log N)$ phép toán.

Các chương trình nằm trong `examples/C1/fourier/`, và mỗi hình được vẽ bởi một chương trình trong `figs/C1/` có kiểm tra các con số của hình.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính đa thức nội suy lượng giác của $N$ mẫu tuần hoàn, với $N$ chẵn và lẻ, từ một biến đổi Fourier rời rạc;
- giải thích hiện tượng chồng phổ bằng công thức chồng phổ, và chặn sai số của đa thức nội suy của một hàm giải tích tuần hoàn;
- dẫn ra FFT cơ số 2, đếm số phép toán của nó, và viết nó ở dạng lặp với hoán vị đảo bit;
- tính các tích chập vòng và tích chập tuyến tính bằng FFT, và dùng chúng để nhân các đa thức và các số nguyên dài;
- lấy đạo hàm phổ của dữ liệu tuần hoàn, và so sánh độ chính xác của nó với sai phân hữu hạn;
- tính các hệ số Chebyshev bằng một FFT, và ước lượng sai số làm tròn của FFT.

## Kiến thức cần có

Từ A2, bạn cần [[discrete-fourier-transform|biến đổi Fourier rời rạc]] (@def:cip-dft), tính trực chuẩn của cơ sở Fourier (@prop:cip-dft-unitary) và các hệ số Fourier của một hàm tuần hoàn (@eq:cip-fourier-coefficient). Từ N1, bạn cần [[trapezoidal-rule|công thức hình thang]] và sai số của nó (@thm:trapezoidal-error) và [[geometric-series|chuỗi hình học]]. Chương 1 cho [[unit-roundoff|đơn vị làm tròn]] $u$ (@def:flp-unit-roundoff) và sai số của phép lấy tổng (@thm:flp-recursive-sum). Chương 4 cho các đa thức Chebyshev (@def:bap-chebyshev-t) và các hệ số của đa thức nội suy Chebyshev (@eq:bap-coeff-sum). Một bước của @sec:tgi-aliasing dùng định lý Cauchy của giải tích phức.
