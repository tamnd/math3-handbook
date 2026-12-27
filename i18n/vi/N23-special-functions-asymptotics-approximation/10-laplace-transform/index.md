---
title: "Biến đổi Laplace và phép tính toán tử"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/index.md
source_hash: "f8e1e438"
translator: agent
reviewed_by: ""
---

Một hạt cườm trượt không ma sát xuống theo một đường cong. Nếu xuất phát ở chỗ cao hơn, hạt cườm phải đi một quãng đường dài hơn, nhưng cũng đi nhanh hơn. Có đường cong nào mà thời gian trượt xuống là như nhau từ mọi độ cao không? Niels Henrik Abel đã đặt câu hỏi tổng quát: cho biết thời gian ứng với mỗi độ cao, hãy tìm đường cong. Đây là một phương trình mà ẩn là một hàm nằm dưới dấu tích phân. Biến đổi Laplace đưa phương trình này về một phép chia, và một dòng cho ta đáp số. @fig:lopc-abel cho thấy đường cong ấy.

::: figure fig:lopc-abel {fig=n23-lopc-abel width=0.8}
Đường cong có thời gian trượt bằng nhau, $x = a(\varphi + \sin\varphi)$, $y = a(1 - \cos\varphi)$ với $0 \le \varphi \le \pi$, ở đây $a = 1$. Bốn hạt cườm xuất phát từ trạng thái đứng yên ở các độ cao $2$, $1.4$, $0.5$ và $0.1$ (các điểm lớn). Các điểm nhỏ cho thấy mỗi hạt cườm sau $\frac14$, $\frac12$ và $\frac34$ thời gian trượt xuống. Cả bốn hạt đến điểm thấp nhất vào cùng một lúc.
:::

[[laplace-transform|Biến đổi Laplace]] của một hàm $f$ trên $[0, \infty)$ là $F(s) = \int_0^\infty e^{-st} f(t) \, dt$. Cuốn đầu tiên về phương trình vi phân dùng biến đổi này như một cỗ máy: một bảng đưa phương trình tuyến tính về đại số, và cũng bảng ấy đưa kết quả đại số trở về một hàm. Ở đó còn hai câu hỏi để ngỏ. Hàm $F$ có xác định $f$ không? Và làm thế nào để tìm được $f$ từ một hàm $F$ không có trong bảng?

Chương này chứng minh rằng $F$ xác định $f$, thậm chí chỉ từ các giá trị tại các điểm $1, 2, 3, \dots$ Sau đó chương đi từ $F$ trở về $f$ theo bốn cách. Cách thứ nhất là một tích phân trên một đường thẳng đứng trong mặt phẳng. Cách thứ hai dùng các đạo hàm của $F$ tại các điểm thực, và dẫn đến một định lý về các hàm có các đạo hàm với dấu đan xen. Cách thứ ba cho dáng điệu của $f(t)$ khi $t$ lớn từ dáng điệu của $F(s)$ ở gần một điểm duy nhất. Cách cuối cùng uốn đường thẳng về bên trái và cho mười chữ số đúng với 24 giá trị của $F$. Giữa các cách ấy là phương trình Abel, với các tích phân cấp $\frac12$, và phép tính của Heaviside, người đã chia cho $\frac{d}{dt}$ trước khi có một chứng minh rằng việc đó là hợp lệ.

## Mục tiêu

Sau chương này bạn có thể:

- tìm nửa mặt phẳng mà trong đó một biến đổi Laplace hội tụ, cả khi biến đổi không hội tụ tuyệt đối;
- chứng minh rằng một biến đổi xác định hàm của nó, và dùng điều này để tính các tích phân;
- lấy biến đổi của một tích chập, và tìm các giới hạn của $f$ từ $F$ hoặc ngược lại, ở những chỗ việc đó là hợp lệ;
- nghịch đảo một biến đổi bằng một tích phân trên một đường thẳng, bằng thặng dư, và bằng một tích phân quanh một vết cắt;
- xấp xỉ $f$ từ các đạo hàm của $F$ tại các điểm thực, và nói được sai số lớn bao nhiêu;
- nhận ra một hàm đơn điệu hoàn toàn và tìm độ đo của hàm ấy;
- tính toán với các tích phân cấp $\alpha$, và giải phương trình Abel;
- giải phương trình nhiệt trên một nửa đường thẳng với một đầu nóng;
- đọc ra dáng điệu của $f$ với thời gian lớn từ điểm kỳ dị của $F$ tại 0;
- tính một biến đổi ngược đến mười chữ số, và nói được khi nào phương pháp thất bại.

## Kiến thức cần có

Từ N1 bạn cần tích phân của $e^{-x^2}$ (@thm:gaussian-integral). Từ N3 bạn cần các hàm có [[bounded-variation|biến phân bị chặn]], tích của chúng (@exr:bv-algebra) và phân tích Jordan (@thm:bv-jordan), định lý giá trị trung bình thứ hai (@prop:bv-second-mean-value), và định lý nói rằng các mômen xác định một hàm liên tục (@prop:sw-moments). Từ N4 bạn cần bảng các biến đổi và quy tắc cho đạo hàm (@def:lsys-laplace), và chuỗi của $J_0$ (@def:frob-bessel).

Từ N5 bạn cần các định lý Weierstrass và Liouville (@thm:cif-weierstrass, @thm:cif-liouville), [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity), định lý thặng dư (@thm:res-residue-theorem) và bổ đề Jordan (@thm:res-jordan-lemma), chuỗi nhị thức (@prop:cps-binomial) và công thức cho [[beta-function|hàm Beta]] (@prop:gz-beta-gamma). Từ N6 bạn cần các định lý về giới hạn dưới dấu tích phân (@thm:mct-monotone, @thm:mct-dominated, @thm:mct-parameter-derivative) và các định lý Tonelli và Fubini (@thm:fub-tonelli, @thm:fub-fubini). Bạn cũng cần tích chập (@prop:fub-convolution-l1), độ đo Lebesgue-Stieltjes (@thm:omeas-stieltjes) và định lý cơ bản cho tích phân Lebesgue (@thm:ldiff-ftc). Từ N8 bạn cần bổ đề Riemann-Lebesgue (@thm:ftr-riemann-lebesgue), phép nghịch đảo Fourier (@thm:ftr-inversion) và tích phân của $\frac{\sin u}{u}$ (@prop:ftr-dirichlet-integral).

Từ Chương 1 của cuốn này bạn cần định nghĩa của $\operatorname{erfc}$ (@def:gmfn-erf), và từ Chương 2 bạn cần quy tắc hình thang trên cả đường thẳng (@thm:eums-trapezoid-line). Từ Chương 5 bạn cần định lý về tích phân trên một vòng (@thm:asxp-loop), và từ Chương 8 bạn cần bổ đề về các dãy con hội tụ của các hàm đơn điệu (@lem:opol-selection). Không chứng minh nào dùng Chương 3, 4, 6, 7 hay 9.

Với $x > 0$, ta ký hiệu lôgarit tự nhiên là $\ln x$. Với $z \ne 0$ phức, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ là lôgarit chính với $-\pi < \operatorname{Arg} z \le \pi$, và $z^a = e^{a \operatorname{Log} z}$. Nói riêng, $\sqrt z = z^{1/2}$ có phần thực không âm. *Mặt phẳng có vết cắt* là $\mathbb{C} \setminus (-\infty, 0]$. Các tích phân là tích phân Lebesgue, và một hàm trên $[0, \infty)$ được coi là bằng 0 với $t < 0$ khi một công thức cần đến giá trị ở đó.
