---
title: "Hàm gamma và hàm beta"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/index.md
source_hash: "a986a049"
translator: agent
reviewed_by: ""
---

Hàm gamma nối tiếp các giai thừa: $\Gamma(n + 1) = n!$ với $n = 0, 1, 2, \dots$, và $\Gamma(x + 1) = x \Gamma(x)$ với mọi $x > 0$. Nhiều hàm khác cũng làm được như vậy. @fig:gmfn-impostor cho thấy một hàm trong số đó. Hàm này có giá trị 1 tại 1, thỏa mãn cùng quy tắc, và đi qua cùng các giai thừa. Trong hình bên trái, khó nói đường cong nào là đường cong đúng.

::: figure fig:gmfn-impostor {fig=n23-gmfn-impostor width=1}
Bên trái: hàm $\Gamma(x)$ (nét liền) và hàm $G(x) = \Gamma(x) (1 + 0.1 \sin 2\pi x)$ (nét đứt) với $0.15 \le x \le 4.4$. Các chấm là các giá trị $0!, 1!, 2!, 3!$ tại $x = 1, 2, 3, 4$. Bên phải: $\ln \Gamma(x)$ (nét liền) và $\ln G(x)$ (nét đứt) với $0.2 \le x \le 5$. Đồ thị thứ nhất lồi. Đồ thị thứ hai không lồi.
:::

Hình bên phải cho một gợi ý. Lôgarit của $\Gamma$ chỉ cong lên phía trên, còn lôgarit của hàm thứ hai thì không như vậy. Đây là một tính chất tách riêng $\Gamma$ khỏi tất cả các hàm khác có cùng quy tắc, theo một định lý của H. Bohr và J. Mollerup. Có một tính chất thứ hai cũng làm được điều đó trong mặt phẳng phức. Tính chất này là của H. Wielandt, và nói về độ lớn của hàm trong một dải.

Một định lý nói rằng “chỉ một hàm có các tính chất này” cũng là một công cụ. Để chứng minh một công thức cho $\Gamma$, ta chỉ ra rằng vế kia có các tính chất ấy. Chương này dùng công cụ đó cho công thức nhân Gauss. Sau đó chương xây dựng đạo hàm lôgarit của $\Gamma$, và đạo hàm này cho tổng chính xác của nhiều chuỗi. Chương kết thúc với các tích phân: trên một đơn hình, trên một chu tuyến trong mặt phẳng phức, và trên một phần của nửa đường thẳng. Tích phân trên chu tuyến cũng cho một cách tính $\Gamma$ nhanh.

Cuốn N5 có thác triển của $\Gamma$ lên mặt phẳng phức, các biểu diễn của $\Gamma$ thành tích, công thức phản xạ và [[beta-function|hàm beta]]. Ở đây chúng tôi dùng các kết quả ấy và không chứng minh lại.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng một hàm là $\Gamma$, bằng tính lồi của lôgarit của hàm đó hoặc bằng một cận trong một dải;
- tính toán với hàm digamma và các đạo hàm của nó, và tìm tổng chính xác của một chuỗi hội tụ có các số hạng hữu tỉ;
- dùng công thức nhân Gauss, và viết một tích vô hạn hội tụ gồm các thừa số hữu tỉ qua các hàm gamma;
- tính các tích phân trên một đơn hình và thể tích của các tập $\sum |x_i|^p \le 1$;
- viết $1/\Gamma$ thành một tích phân trên một chu tuyến trong mặt phẳng phức, với mỗi đối số phức, và nói được những chu tuyến nào cho cùng một giá trị;
- dùng các hàm gamma không đầy đủ và hàm sai số cùng với các cận;
- tính $\Gamma$ và lôgarit của nó trong mặt phẳng phức, và so sánh sai số của ba phương pháp.

## Kiến thức cần có

Bạn cần [[gamma-function|hàm gamma]] với $x > 0$ (@def:gamma-function, @prop:gamma-factorial) và [[euler-constant|hằng số Euler]] $\gamma$ (@cor:euler-constant) từ N1. Bạn cũng cần các [[convex-function|hàm lồi]] với các bất đẳng thức cho hệ số góc của các dây cung (@def:convex-function, @lem:mvt-three-chords).

Từ N5 bạn cần lôgarit chính và lũy thừa chính (@def:cps-principal-log, @def:cps-power), cùng định lý Cauchy và các hệ quả của nó (@thm:cint-simply-connected, @thm:cif-identity, @thm:cif-liouville, @thm:cif-weierstrass, @thm:cif-morera). Bạn cũng cần các kết quả về $\Gamma$ trong mặt phẳng phức: thác triển (@thm:gz-gamma-continuation), hai tích (@thm:gz-gamma-product), công thức phản xạ (@thm:gz-reflection) và hàm beta (@prop:gz-beta-gamma).

Từ N6 bạn cần hội tụ bị trội và các định lý Tonelli và Fubini (@thm:mct-dominated, @thm:fub-tonelli, @thm:fub-fubini). Chúng tôi dùng các định lý này cho các hàm nhận giá trị phức, bằng cách xét phần thực và phần ảo.

Với $x > 0$, ký hiệu $\ln x$ chỉ lôgarit tự nhiên. Với $z \ne 0$ phức, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ là lôgarit chính với $-\pi < \operatorname{Arg} z \le \pi$. Lũy thừa $z^s$ là $e^{s \operatorname{Log} z}$, trừ khi trong bài nêu một nhánh khác. *Mặt phẳng có vết cắt* là $\mathbb{C} \setminus (-\infty, 0]$, nơi $\operatorname{Log}$ chỉnh hình.
