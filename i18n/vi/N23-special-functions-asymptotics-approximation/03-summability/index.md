---
title: "Các phương pháp khả tổng"
source: content/N23-special-functions-asymptotics-approximation/03-summability/index.md
source_hash: "86f7dfd7"
translator: agent
reviewed_by: ""
---

Chuỗi $1 - 1 + 1 - 1 + \cdots$ có các tổng riêng $1, 0, 1, 0, \dots$, nên chuỗi này không có tổng. Nhưng một phép tính dùng đến chuỗi này thường cho kết quả đúng nếu ta đặt giá trị $\frac12$ vào chỗ của nó. @fig:smby-grandi cho thấy ba lý do dẫn đến con số này. Trung bình của các tổng riêng đầu tiên tiến tới $\frac12$. Các trung bình với trọng số nhị thức bằng $\frac12$ kể từ trung bình thứ hai trở đi. Và tổng của chuỗi lũy thừa $1 - x + x^2 - \cdots$ tiến tới $\frac12$ khi $x$ tiến tới 1 từ bên trái.

::: figure fig:smby-grandi {fig=n23-smby-grandi width=0.85}
Chuỗi $1 - 1 + 1 - 1 + \cdots$. Các vòng tròn rỗng: các tổng riêng $s_n$ với $0 \le n \le 20$. Các chấm: các trung bình $\frac{1}{n + 1}(s_0 + \dots + s_n)$; tại $n = 0$, vòng tròn che mất chấm. Các hình vuông: các trung bình $2^{-n} \sum_k \binom nk s_k$, bằng $\frac12$ với $n \ge 1$. Đường cong nét liền: chuỗi lũy thừa $\frac{1}{1 + x}$ tại $x = 1 - \frac{1}{n + 1}$.
:::

Chương này nghiên cứu những quy tắc như vậy. Một quy tắc tốt phải gán cho mỗi chuỗi hội tụ đúng tổng cũ của chuỗi đó. Đối với các quy tắc lấy trung bình với trọng số là các phần tử của một ma trận, một định lý của Silverman và Toeplitz nêu điều kiện cần và đủ để có tính chất này, và chứng minh của định lý cần đến định lý Banach-Steinhaus.

Sau đó ta so sánh các quy tắc cổ điển. Các trung bình Cesàro có một cấp $k$, và cấp càng lớn thì càng lấy được tổng của nhiều chuỗi hơn. Quy tắc Abel mạnh hơn tất cả các quy tắc đó. Từ chuỗi đan dấu $1 - 2^{-s} + 3^{-s} - \cdots$, quy tắc này cho giá trị của hàm zeta tại mọi số phức. Quy tắc Borel lấy được tổng của $1 + z + z^2 + \cdots$ trong nửa mặt phẳng $\operatorname{Re} z < 1$. Quy tắc Euler còn là một công cụ cho các chuỗi hội tụ: mười một số hạng của $1 - \frac12 + \frac13 - \cdots$ cho $\ln 2$ với sai số $4 \cdot 10^{-5}$, còn tổng thông thường của chính các số hạng đó có sai số 0.04. Mục cuối giải thích con số $-\frac1{12}$ mà người ta gắn cho $1 + 2 + 3 + \cdots$, và chứng minh rằng không quy tắc nào có hai tính chất tự nhiên lại gán được một tổng cho chuỗi này.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định một ma trận có cho một phương pháp khả tổng chính quy hay không, và tìm một dãy bị chặn mà ma trận đó không lấy được tổng;
- tính các trung bình Cesàro cấp $k > -1$ bất kỳ, và từ độ lớn của các số hạng chỉ ra rằng một chuỗi không khả tổng $(C, k)$;
- tìm tổng Abel của $\sum (-1)^{n-1} n^{-s}$ với mọi số phức $s$;
- nói được với những giá trị $z$ nào các phương pháp Cauchy, Abel, Euler và Borel lấy được tổng của chuỗi hình học;
- tăng tốc một chuỗi đan dấu bằng biến đổi Euler, và chặn sai số;
- thay cận trên đột ngột của một tổng bằng một hàm cắt, và tìm số hạng hằng của kết quả;
- quyết định hai phương pháp có thể cho hai tổng khác nhau hay không.

## Kiến thức cần có

Từ N1 bạn cần chuỗi số, [[cauchy-product|tích Cauchy]] (@thm:cauchy-product) và định lý Abel về chuỗi lũy thừa (@thm:abel). Từ N8 bạn cần [[cesaro-mean|trung bình Cesàro]] (@def:fejr-cesaro-mean), [[abel-mean|trung bình Abel]] (@def:fejr-abel-mean) và định lý Fejér (@thm:fejr-fejer).

Từ N7 bạn cần [[banach-steinhaus-theorem|định lý Banach-Steinhaus]] (@thm:omap-banach-steinhaus). Từ N3 bạn cần các hàm có [[bounded-variation|biến phân bị chặn]] (@def:bv-bounded-variation) và tiêu chuẩn Weierstrass (@prop:nsp-m-test). Từ N6 bạn cần định lý hội tụ bị trội, định lý Tonelli và định lý Fubini (@thm:mct-dominated, @thm:fub-tonelli, @thm:fub-fubini). Ta dùng chúng cho các hàm nhận giá trị phức, bằng cách xét phần thực và phần ảo.

Từ N5 bạn cần [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity), định lý Weierstrass về giới hạn (@thm:cif-weierstrass), các tích phân chỉnh hình (@prop:cif-integral-holomorphic), [[gamma-function|hàm gamma]] (@thm:gz-gamma-product) và [[riemann-zeta-function|hàm zeta Riemann]] trên toàn mặt phẳng (@thm:gz-functional-equation). Từ chính cuốn này bạn cần công thức Euler-Maclaurin (@thm:eums-euler-maclaurin), và chỉ dùng đến trong @sec:smby-cutoff.

Mọi chuỗi đều có số hạng phức nếu ta không nói gì khác. Với $x > 0$, ta ký hiệu lôgarit tự nhiên là $\ln x$, và $x^s = e^{s \ln x}$ với $s$ phức. Ký hiệu $\varepsilon \to 0+$ có nghĩa là $\varepsilon$ tiến tới 0 qua các số dương.
