---
title: "Phương trình loại một"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/07-hske-picard.md
source_hash: "187de3f4"
translator: agent
reviewed_by: ""
---

Ta đi đến câu hỏi thứ hai của @sec:hske-opening: tìm $f$ từ $g = K f$. Một phương trình
$$ \int_I k(x, y) \, f(y) \, dy = g(x) \qquad (x \in J) , $$ {#eq:hske-first-kind}
trong đó ẩn $f$ chỉ đứng dưới dấu tích phân, là một **phương trình tích phân loại một**. Trong một phương trình loại hai, số hạng $u$ ở ngoài tích phân giữ cho nghiệm ổn định. Ở đây số hạng ấy không có, và điều này làm thay đổi tất cả. Toán tử $K$ làm cho các hàm trơn hơn và thu nhỏ hướng $e_n$ theo thừa số $s_n$. Để tìm $f$, ta phải làm ngược lại quá trình ấy.

Khai triển theo giá trị kỳ dị nói chính xác khi nào có thể làm được việc này. Như trước, $k \in L^2(J \times I)$, còn $s_n$, $e_n$, $\tilde e_n$ như trong @eq:hske-schmidt-operator. Hạt nhân của một toán tử được viết là $N(\cdot)$.

::: theorem thm:hske-picard (Tiêu chuẩn Picard) {lean="none: thư viện không có khai triển Schmidt và không có tiêu chuẩn Picard"}
Cho $g \in L^2(J)$.

1. Các hàm $\tilde e_n$ là một hệ trực chuẩn đầy đủ của $N(K^*)^\perp$, và không gian này là bao đóng của ảnh của $K$. Các hàm $e_n$ là một hệ trực chuẩn đầy đủ của $N(K)^\perp$.
2. Phương trình $K f = g$ có một nghiệm $f \in L^2(I)$ khi và chỉ khi
$$ g \perp N(K^*) \qquad \text{và} \qquad \sum_n \frac{|\langle \tilde e_n, g \rangle|^2}{s_n^2} < \infty . $$ {#eq:hske-picard}
3. Nếu @eq:hske-picard đúng, thì
$$ f^\dagger = \sum_n \frac{\langle \tilde e_n, g \rangle}{s_n} \, e_n $$ {#eq:hske-picard-series}
là một nghiệm. Tập tất cả các nghiệm là $f^\dagger + N(K)$, và $f^\dagger$ là nghiệm duy nhất trong $N(K)^\perp$ và là nghiệm duy nhất có chuẩn nhỏ nhất.
4. Giả sử $K$ có vô hạn giá trị kỳ dị. Khi đó có những $g \perp N(K^*)$ mà với chúng $K f = g$ không có nghiệm. Cũng không có hằng số $C$ nào sao cho $\lVert f \rVert \le C \lVert K f \rVert$ với mọi $f \in N(K)^\perp$.
:::

::: proof
*Phần 1.* Theo @eq:hske-schmidt-operator, $\lVert K f \rVert^2 = \sum s_n^2 |\langle e_n, f \rangle|^2$. Vậy $K f = 0$ khi và chỉ khi $f$ trực giao với mọi $e_n$. Điều này nói rằng $N(K)$ là phần bù trực giao của bao tuyến tính đóng của các $e_n$. Theo @prop:hilb-perp-perp, bao tuyến tính đóng này là $N(K)^\perp$. Cũng như vậy, $K^* g = \sum s_n \langle \tilde e_n, g \rangle e_n$ cho thấy bao tuyến tính đóng của các $\tilde e_n$ là $N(K^*)^\perp$. Mỗi $\tilde e_n = K e_n / s_n$ thuộc ảnh của $K$, và mỗi $K f$ thuộc bao tuyến tính đóng của các $\tilde e_n$. Vậy bao tuyến tính đóng này là bao đóng của ảnh.

*Phần 2 và phần 3.* Cho $K f = g$. Khi đó $g$ thuộc ảnh, nên $g \perp N(K^*)$. Ngoài ra, $\langle \tilde e_n, g \rangle = \langle K^* \tilde e_n, f \rangle = s_n \langle e_n, f \rangle$. Vậy $\sum |\langle \tilde e_n, g \rangle|^2 / s_n^2 = \sum |\langle e_n, f \rangle|^2 \le \lVert f \rVert^2$ là hữu hạn.

Bây giờ giả sử @eq:hske-picard đúng. Chuỗi của $f^\dagger$ hội tụ trong $L^2(I)$ theo @lem:hilb-series, và $K f^\dagger = \sum \langle \tilde e_n, g \rangle \tilde e_n = g$, vì $g \in N(K^*)^\perp$ và hệ các $\tilde e_n$ đầy đủ trong không gian ấy. Mọi nghiệm khác là $f = f^\dagger + z$ với $z \in N(K)$. Vì $f^\dagger \in N(K)^\perp$, ta có $\lVert f \rVert^2 = \lVert f^\dagger \rVert^2 + \lVert z \rVert^2$. Vậy $f^\dagger$ là nghiệm duy nhất có chuẩn nhỏ nhất, và $f \in N(K)^\perp$ chỉ khi $z = 0$.

*Phần 4.* Vì $s_n \to 0$, có các chỉ số $n_1 < n_2 < \cdots$ với $s_{n_j} \le 2^{-j}$. Hàm $g = \sum_j s_{n_j} \tilde e_{n_j}$ thuộc $N(K^*)^\perp$, và tổng trong @eq:hske-picard có vô hạn số hạng bằng 1. Vậy không có nghiệm. Các hàm $e_n \in N(K)^\perp$ có chuẩn 1, và $\lVert K e_n \rVert = s_n \to 0$. Vậy không có $C$ nào như thế.
:::

Hai điều kiện trong @eq:hske-picard, hay nói ngắn gọn là điều kiện thứ hai, là **tiêu chuẩn Picard**. Tiêu chuẩn này đòi hỏi các hệ số của $g$ giảm nhanh hơn các giá trị kỳ dị, sao cho các thương có tổng bình phương hữu hạn. Phần 4 nói rằng nghiệm, khi tồn tại, không phụ thuộc liên tục vào dữ kiện: nếu $g$ có sai số $\delta \tilde e_n$, thì nghiệm có sai số
$$ \frac{\delta}{s_n} \, e_n . $$ {#eq:hske-amplify}
Một bài toán có tính chất này được gọi là *đặt không chỉnh*. Khi $s_n$ càng nhỏ, tình hình càng xấu. Vậy những nhân tốt nhất trong phần đầu của chương bây giờ là những nhân xấu nhất.

::: example ex:hske-differentiation (Phép lấy đạo hàm)
Phương trình $V f = g$, tức là $\int_0^x f(y) \, dy = g(x)$ trên $[0, 1]$, nói rằng $g(0) = 0$ và $f = g'$. Vậy giải phương trình này chính là lấy đạo hàm. Ở đây $s_n = \frac{1}{\omega_n}$ với $\omega_n = (n - \frac12) \pi$, và $\tilde e_n = \sqrt2 \sin \omega_n x$. Sai số $\delta \sqrt2 \sin \omega_n x$ trong $g$ trở thành $\delta \omega_n \sqrt2 \cos \omega_n x$ trong $f$. Với $\delta = 0.001$ và $n = 100$, chuẩn của nó là $0.001 \cdot 99.5 \pi = 0.3126$.

@exr:hske-picard-volterra chỉ ra rằng tiêu chuẩn Picard với $V$ đúng khi và chỉ khi $g$ liên tục tuyệt đối với $g(0) = 0$ và $g' \in L^2[0, 1]$. Các giá trị kỳ dị của $V$ chỉ giảm như $\frac1n$. Phương trình này chỉ đặt không chỉnh ở mức nhẹ.
:::

Với nhân Gauss, cùng hiệu ứng ấy mạnh hơn nhiều.

::: example ex:hske-gaussian-data (Nhân Gauss với một sai số $5 \cdot 10^{-7}$)
Cho $G$ là toán tử với nhân $e^{-(x - y)^2}$ trên $[0, 1]$, cho $f(y) = y$, và đặt $g = G f$. Ta tính $g$ bằng một công thức Gauss với 30 nút, và tại mỗi nút ta cộng thêm một sai số ngẫu nhiên giữa $-10^{-6}$ và $10^{-6}$. Chuẩn của sai số này là $\delta = 4.8 \cdot 10^{-7}$. Sau đó ta lấy $m$ số hạng đầu của @eq:hske-picard-series, một lần cho dữ kiện chính xác và một lần cho dữ kiện có sai số. Các số $g_m = \langle \tilde e_m, g \rangle$ là các hệ số.

| $m$ | $s_m$ | $\lvert g_m \rvert$, chính xác | $\lvert g_m \rvert$, có sai số | sai số của $f$ sau $m$ số hạng, chính xác | sai số của $f$ sau $m$ số hạng, có sai số |
| --- | --- | --- | --- | --- | --- |
| 1 | $0.865$ | $0.432$ | $0.432$ | $0.290$ | $0.290$ |
| 2 | $0.126$ | $0.0364$ | $0.0364$ | $0.0356$ | $0.0356$ |
| 3 | $8.56 \cdot 10^{-3}$ | $2.66 \cdot 10^{-4}$ | $2.66 \cdot 10^{-4}$ | $0.0173$ | $0.0173$ |
| 4 | $3.69 \cdot 10^{-4}$ | $6.37 \cdot 10^{-6}$ | $6.36 \cdot 10^{-6}$ | $0.00115$ | $0.00115$ |
| 5 | $1.17 \cdot 10^{-5}$ | $1.2 \cdot 10^{-8}$ | $1.19 \cdot 10^{-7}$ | $0.00054$ | $0.0092$ |
| 6 | $2.97 \cdot 10^{-7}$ | $1.6 \cdot 10^{-10}$ | $1.39 \cdot 10^{-7}$ | $0.000024$ | $0.47$ |
| 7 | $6.23 \cdot 10^{-9}$ | $1.3 \cdot 10^{-13}$ | $6.5 \cdot 10^{-8}$ | $0.000011$ | $10.5$ |
| 8 | $1.12 \cdot 10^{-10}$ | $1.3 \cdot 10^{-15}$ | $7.2 \cdot 10^{-9}$ | $0.0000004$ | $65.3$ |

Các hệ số chính xác giảm nhanh hơn $s_m$, đúng như tiêu chuẩn nói. Các hệ số của sai số không giảm theo $s_m$: phần lớn chúng ở gần $10^{-7}$, như @fig:hske-picard cho thấy. Từ $m = 5$ trở đi, dữ kiện chứa chủ yếu là sai số. Với bốn số hạng, kết quả là tốt, với năm số hạng, nó vẫn còn dùng được, và từ số hạng thứ sáu trở đi, nó không còn giá trị gì.
:::

::: figure fig:hske-picard {fig=n24-hske-picard width=0.8}
Các giá trị kỳ dị $s_n$ của nhân $e^{-(x-y)^2}$ (đường nối), và các hệ số $|\langle \tilde e_n, g \rangle|$ ứng với dữ kiện chính xác và dữ kiện có sai số của @ex:hske-gaussian-data. Thang là thang lôgarit. Các hệ số của dữ kiện có sai số ngừng giảm ở gần $10^{-7}$ và vượt lên trên đường của các $s_n$.
:::

::: pitfall pit:hske-residual (Phần dư nhỏ không chứng tỏ điều gì)
Trong @ex:hske-gaussian-data, gọi $f_8$ là tổng của 8 số hạng đầu ứng với dữ kiện có sai số. Phần dư $\lVert G f_8 - g \rVert$ của nó so với dữ kiện này là $3.9 \cdot 10^{-7}$, nhỏ hơn độ lớn của các sai số. Nhưng $\lVert f_8 - f \rVert = 65.3$. Với một phương trình loại một, một hàm có thể khớp tốt với dữ kiện mà vẫn ở xa nghiệm. Để kiểm tra một chương trình, hãy dùng dữ kiện từ một $f$ đã biết và so sánh với $f$.
:::

::: check chk:hske-picard
1. Cho $K$ có nhân $xy$ trên $[0, 1]^2$. Với những $g$ nào thì $K f = g$ có nghiệm, và $f^\dagger$ là gì?
2. Một toán tử có $s_n = 2^{-n}$. Dữ kiện có một sai số với chuẩn $10^{-3}$. Do đó, sai số của 5 số hạng đầu của @eq:hske-picard-series có thể lớn đến mức nào?
3. Giả sử $K$ chỉ có hữu hạn giá trị kỳ dị. Khi đó khẳng định nào trong phần 4 của @thm:hske-picard sai?
:::
