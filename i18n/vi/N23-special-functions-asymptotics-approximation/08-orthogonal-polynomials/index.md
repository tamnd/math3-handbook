---
title: "Các đa thức trực giao"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/index.md
source_hash: "b4229237"
translator: agent
reviewed_by: ""
---

Một chương trình có thể tính tích phân của một hàm trơn trên $[-1, 1]$ với chín chữ số đúng mà chỉ dùng năm giá trị của hàm. Năm điểm được dùng là các không điểm của một đa thức. Chính những đa thức này cũng xuất hiện khi một nhà vật lý khai triển thế của một điện tích, và khi một nhà hóa học mô tả một electron trong nguyên tử. @fig:opol-simpson cho thấy trường hợp nhỏ nhất đáng quan tâm, với ba điểm.

Chương này bắt đầu từ một độ đo dương trên đường thẳng. Nếu các mômen của độ đo này hữu hạn thì quá trình Gram-Schmidt cho một dãy đa thức đôi một trực giao. Toàn bộ lý thuyết dựa trên ba kết quả. Các đa thức thỏa mãn một hệ thức truy hồi ba số hạng. Các không điểm của chúng là thực, đơn và xen kẽ. Các không điểm và các số Christoffel $\lambda_n(x)$ là các nút và các trọng số của quy tắc lấy tích phân tốt nhất.

Hệ thức truy hồi là một ma trận ba đường chéo đối xứng. Vậy chương này cũng nói về con đường từ một độ đo đến một ma trận và con đường ngược lại. Mỗi ma trận như vậy đến từ một độ đo có khối lượng toàn phần bằng 1, và nếu các phần tử bị chặn thì chỉ từ một độ đo như vậy. Nếu các phần tử không bị chặn thì hai độ đo khác nhau có thể có cùng các mômen.

Nửa sau của chương trình bày các họ Jacobi, Gegenbauer, Laguerre và Hermite. Với các họ này, mọi thứ đều có công thức tường minh: đạo hàm, phương trình vi phân, chuẩn và hàm sinh. Ở cuối chương, ta hỏi các đa thức này có dáng điệu như thế nào khi bậc lớn, và một chương trình tính các không điểm của chúng ra sao.

::: figure fig:opol-simpson {fig=n23-opol-simpson width=1}
(a) Hàm $e^x$ với các nút của quy tắc Simpson (hình vuông) và các nút $0$ và $\pm \sqrt{3/5}$ (dấu chấm). (b) Sai số của hai quy tắc đối với tích phân của $x^m$ trên $[-1, 1]$, với $m$ chẵn. Quy tắc Simpson chính xác đến bậc 3, và quy tắc kia chính xác đến bậc 5.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm các đa thức trực chuẩn của một độ đo và hệ thức truy hồi của chúng;
- dùng công thức Christoffel-Darboux, và giải thích hàm Christoffel đo điều gì;
- chứng minh rằng các không điểm là thực, đơn và xen kẽ;
- xây dựng quy tắc Gauss của một độ đo, và chặn sai số của quy tắc này;
- đi từ một hệ thức truy hồi trở về độ đo, và nêu hai độ đo khác nhau có cùng các mômen;
- trong nhiều trường hợp, xác định được các đa thức có đầy đủ trong $L^2(\mu)$ hay không;
- suy ra công thức Rodrigues, phương trình vi phân, chuẩn và hàm sinh của một họ cổ điển;
- mô tả các đa thức Legendre khi bậc lớn, ở bên trong khoảng và ở gần hai đầu khoảng;
- tính các nút và các trọng số từ một ma trận, và nói được vì sao các hệ số của đa thức là một điểm xuất phát tồi.

## Kiến thức cần có

Từ N1 bạn cần định lý Rolle (@thm:rolle), định lý Weierstrass (@thm:weierstrass-approximation) và tích phân Gauss (@thm:gaussian-integral). Từ N3 bạn cần cách chọn một dãy chéo (@prop:asc-diagonal) và [[chebyshev-polynomial|các đa thức Chebyshev]]. Từ N4 bạn cần các đa thức Legendre (@def:frob-legendre-poly, @thm:frob-legendre-orthogonal), định lý so sánh Sturm (@thm:strm-comparison) và chuỗi của các hàm Bessel (@def:frob-bessel).

Từ N5 bạn cần định lý đồng nhất (@thm:cif-identity), định lý Hurwitz (@thm:argp-hurwitz) và tích phân Beta (@prop:gz-beta-gamma). Từ N6 bạn cần [[dominated-convergence-theorem|định lý hội tụ bị trội]] (@thm:mct-dominated), các định lý về chuỗi và tích phân (@cor:mct-series-signed), và cách lập độ đo từ các hàm đơn điệu (@thm:omeas-stieltjes). Từ N7 bạn cần tiêu chuẩn để một họ trực chuẩn là đầy đủ (@thm:hilb-parseval). Từ N8 bạn cần tính đơn ánh của biến đổi Fourier (@cor:ftr-injective). Từ A1 bạn cần quá trình Gram-Schmidt (@thm:gram-schmidt) và định lý phổ cho ma trận đối xứng (@thm:spectral-real).

Từ Chương 1 của cuốn này bạn cần các tích phân chỉnh hình trên nửa đường thẳng (@lem:gmfn-parameter) và [[pochhammer-symbol|ký hiệu Pochhammer]]. Từ Chương 2 bạn cần thương của hai hàm gamma (@cor:eums-ratio), và từ Chương 6 bạn cần tích phân Laplace (@prop:sdpt-legendre-integral). @sec:opol-classical dùng hàm siêu bội của Chương 7. Không chứng minh nào dùng Chương 3, 4 hay 5.

Với $x > 0$, ta ký hiệu lôgarit tự nhiên là $\ln x$. Với $z \ne 0$ phức, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ là lôgarit chính với $-\pi < \operatorname{Arg} z \le \pi$, và $z^s = e^{s \operatorname{Log} z}$. Ký hiệu $P_n$ luôn chỉ một đa thức Legendre, và $p_n$ luôn chỉ một đa thức trực chuẩn. Một tổng rỗng bằng 0, và một tích rỗng bằng 1.
