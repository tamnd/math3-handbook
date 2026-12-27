---
title: "Phép lấy tổng Euler-Maclaurin và công thức Stirling"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/index.md
source_hash: "e26c57c0"
translator: agent
reviewed_by: ""
---

Một tổng có một triệu số hạng cần một triệu phép cộng. Một tích phân của cùng hàm đó thường chỉ cần một dòng. Tổng cách tích phân bao xa, và ta có thể tính hiệu của chúng không? @fig:eums-staircase so sánh hai đại lượng này đối với hàm $f(x) = 4/x$ trên $[1, 5]$. Tổng $f(2) + f(3) + f(4) + f(5)$ là diện tích của bốn hình chữ nhật, và tổng này nhỏ hơn tích phân một lượng 1.304. Một nửa của $f(1) - f(5)$ là 1.6, và lượng này lấp gần hết khoảng thiếu đó: các hình thang ở hình bên phải lớn hơn tích phân một lượng 0.296. Thêm một số hạng hiệu chỉnh nữa, $\frac{1}{12} (f'(5) - f'(1)) = 0.32$, chỉ dùng các đạo hàm tại hai đầu mút.

::: figure fig:eums-staircase {fig=n23-eums-staircase width=1}
Hàm $f(x) = 4/x$ trên $[1, 5]$. Hình bên trái: hình chữ nhật trên $[k - 1, k]$ có chiều cao $f(k)$, với $k = 2, 3, 4, 5$. Diện tích tô đậm giữa các hình chữ nhật và đồ thị là $4 \ln 5 - \frac{77}{15} = 1.304$. Hình bên phải: các dây cung trên cùng các khoảng đó. Diện tích tô đậm giữa các dây cung và đồ thị là $\frac{101}{15} - 4 \ln 5 = 0.296$.
:::

Công thức của Euler và Maclaurin kéo dài danh sách các số hạng hiệu chỉnh này xa tùy ý. Mỗi số hạng hiệu chỉnh cần thêm một đạo hàm cấp lẻ tại hai đầu mút, và hệ số của nó lấy từ một số Bernoulli. Công thức có một số hạng dư chính xác, nên mọi xấp xỉ trong chương này đều đi kèm một cận sai số.

Với công thức này, ta tính hằng số Euler và hàm zeta đến nhiều chữ số từ mười số hạng. Ta chứng minh công thức Stirling cho hàm gamma trên toàn mặt phẳng bỏ đi trục âm. Chuỗi các số hạng hiệu chỉnh của nó phân kỳ, vậy mà nó vẫn cho $\Gamma(10)$ với sai số tương đối nhỏ hơn $3 \cdot 10^{-29}$ nếu ta dừng ở số hạng thích hợp. Với một số tổng, mọi số hạng hiệu chỉnh đều bằng 0. Khi đó sai số của quy tắc hình thang nhỏ hơn nhiều so với bất kỳ lũy thừa nào của bước, và định lý thặng dư cho biết quy tắc này tốt đến mức nào. Chính các chu tuyến đó còn dẫn đến một công thức của Abel và Plana, trong đó một tích phân duy nhất thay cho các số hạng hiệu chỉnh.

## Mục tiêu

Sau chương này bạn có thể:

- tính toán với các đa thức Bernoulli và với các mở rộng tuần hoàn của chúng;
- dùng công thức Euler-Maclaurin cùng với số hạng dư của nó, và nói được khi nào sai số cùng dấu với số hạng bị bỏ đầu tiên;
- tính đến nhiều chữ số một tổng hội tụ chậm, hoặc hằng số trong độ tăng của một tổng phân kỳ;
- dùng công thức Stirling với một cận sai số cho đối số phức, và tìm độ lớn của $\Gamma$ trên các đường thẳng đứng;
- quyết định phải ngắt một chuỗi phân kỳ các số hạng hiệu chỉnh sau số hạng nào;
- dự đoán sai số của quy tắc hình thang đối với một hàm chỉnh hình từ bề rộng của một dải;
- viết một tổng thành một tích phân bằng công thức Abel-Plana.

## Kiến thức cần có

Từ N1 bạn cần tích phân từng phần, [[trapezoidal-rule|quy tắc hình thang]], [[euler-constant|hằng số Euler]] (@cor:euler-constant) và công thức Stirling cho giai thừa (@thm:stirling).

Từ N5 bạn cần lôgarit chính và lũy thừa chính (@def:cps-principal-log, @def:cps-power), [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity), định lý Weierstrass về giới hạn (@thm:cif-weierstrass), các tích phân chỉnh hình (@prop:cif-integral-holomorphic) và [[residue-theorem|định lý thặng dư]] (@thm:res-residue-theorem). Bạn cũng cần các công thức biểu diễn [[gamma-function|hàm gamma]] dưới dạng tích (@thm:gz-gamma-product) và thác triển của [[riemann-zeta-function|hàm zeta Riemann]] (@thm:gz-functional-equation). Các số Bernoulli $B_n$ là các số trong @eq:laur-bernoulli, với $B_1 = -\frac12$.

Từ N3 bạn cần tiêu chuẩn Weierstrass (@prop:nsp-m-test). Từ N6 bạn cần định lý hội tụ bị trội, định lý Tonelli và định lý Fubini (@thm:mct-dominated, @thm:fub-tonelli, @thm:fub-fubini). Ta dùng chúng cho các hàm nhận giá trị phức, bằng cách xét phần thực và phần ảo. Từ N8 bạn cần chuỗi Fourier của các đa thức Bernoulli (@prop:ltwo-bernoulli), các chuỗi Fourier hội tụ tuyệt đối (@thm:fser-absolute-convergence) và công thức tổng Poisson (@thm:psum-poisson).

Với $x > 0$, ta ký hiệu lôgarit tự nhiên là $\ln x$. Với $z \ne 0$ phức, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ là lôgarit chính với $-\pi < \operatorname{Arg} z \le \pi$, và $z^s = e^{s \operatorname{Log} z}$. *Mặt phẳng có vết cắt* là $\mathbb{C} \setminus (-\infty, 0]$. Số $\lfloor x \rfloor$ là số nguyên lớn nhất không vượt quá $x$.
