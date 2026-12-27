---
title: "Một bài toán ổn định thay thế"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/08-hske-tikhonov.md
source_hash: "38bf7dc8"
translator: agent
reviewed_by: ""
---

Để cắt chuỗi sau $m$ số hạng như trong mục trước, ta cần các hàm kỳ dị. Có một cách thay thế chỉ cần một phương trình tuyến tính loại hai. Ta không đòi hỏi $K f = g$. Ta tìm một hàm làm cho $\lVert K f - g \rVert$ nhỏ mà bản thân nó không lớn. Với $\alpha > 0$, đặt
$$ \Phi_\alpha(f) = \lVert K f - g \rVert^2 + \alpha \lVert f \rVert^2 \qquad (f \in L^2(I)) . $$ {#eq:hske-tikhonov-functional}
Đây là *phương pháp Tikhonov*. Số $\alpha$ quy định cái giá phải trả cho một $f$ lớn.

Trong mục này, $g$ là dữ kiện chính xác, và $g^\delta$ là dữ kiện đo được với $\lVert g^\delta - g \rVert \le \delta$. Ta viết $f_\alpha$ cho kết quả từ $g$ và $f_\alpha^\delta$ cho kết quả từ $g^\delta$.

::: theorem thm:hske-tikhonov (Phương pháp Tikhonov) {lean="none: thư viện không có khai triển Schmidt và không có phương pháp nào cho phương trình đặt không chỉnh"}
Cho $\alpha > 0$.

1. Với mỗi $g \in L^2(J)$, phiếm hàm $\Phi_\alpha$ có đúng một điểm cực tiểu $f_\alpha$. Điểm này là nghiệm duy nhất của $\alpha f + K^* K f = K^* g$, và
$$ f_\alpha = (\alpha I + K^* K)^{-1} K^* g = \sum_n \frac{s_n}{s_n^2 + \alpha} \, \langle \tilde e_n, g \rangle \, e_n . $$ {#eq:hske-tikhonov}
2. Giả sử $K f = g$ có nghiệm, gọi $f^\dagger$ là nghiệm có chuẩn nhỏ nhất, và cho $\lVert g^\delta - g \rVert \le \delta$. Khi đó
$$ \lVert f_\alpha^\delta - f^\dagger \rVert \le \frac{\delta}{2 \sqrt\alpha} + \lVert f_\alpha - f^\dagger \rVert , \qquad \lVert f_\alpha - f^\dagger \rVert \to 0 \quad (\alpha \to 0) . $$ {#eq:hske-tikhonov-error}
3. Nếu ta chọn $\alpha = \alpha(\delta)$ sao cho $\alpha(\delta) \to 0$ và $\frac{\delta^2}{\alpha(\delta)} \to 0$ khi $\delta \to 0$, thì $f_{\alpha(\delta)}^\delta \to f^\dagger$ trong $L^2(I)$.
:::

::: proof
*Phần 1.* Gọi $f_\alpha$ là tổng ở vế phải của @eq:hske-tikhonov. Tổng này hội tụ trong $L^2(I)$, vì $\frac{s_n}{s_n^2 + \alpha}$ bị chặn. Từ $K^* K f = \sum s_n^2 \langle e_n, f \rangle e_n$ và $K^* g = \sum s_n \langle \tilde e_n, g \rangle e_n$, ta thấy $\alpha f_\alpha + K^* K f_\alpha = K^* g$. Với $h \in L^2(I)$, ta nhân ra:
$$ \Phi_\alpha(f_\alpha + h) = \Phi_\alpha(f_\alpha) + 2 \operatorname{Re} \langle K^*(K f_\alpha - g) + \alpha f_\alpha , h \rangle + \lVert K h \rVert^2 + \alpha \lVert h \rVert^2 . $$ {#eq:hske-tikhonov-square}
Tích trong ở đây bằng 0. Vậy $\Phi_\alpha(f_\alpha + h) > \Phi_\alpha(f_\alpha)$ với $h \ne 0$, và $f_\alpha$ là điểm cực tiểu duy nhất. Nếu $\alpha h + K^* K h = 0$, thì $0 = \langle h, \alpha h + K^* K h \rangle = \alpha \lVert h \rVert^2 + \lVert K h \rVert^2$ và $h = 0$. Vậy phương trình chỉ có một nghiệm. Theo định lý luân phiên Fredholm, vế phải của phương trình có thể là một hàm bất kỳ trong $L^2(I)$, nên $\alpha I + K^* K$ có nghịch đảo.

*Phần 2.* Với $s > 0$, ta có $s^2 + \alpha \ge 2 s \sqrt\alpha$, nên $\frac{s}{s^2 + \alpha} \le \frac{1}{2 \sqrt\alpha}$. Phương pháp này tuyến tính theo dữ kiện, và bất đẳng thức Bessel cho
$$ \lVert f_\alpha^\delta - f_\alpha \rVert^2 = \sum_n \Big( \frac{s_n}{s_n^2 + \alpha} \Big)^2 |\langle \tilde e_n, g^\delta - g \rangle|^2 \le \frac{\delta^2}{4 \alpha} . $$
Đây là cận thứ nhất. Với phần thứ hai, ta có $\langle \tilde e_n, g \rangle = s_n \langle e_n, f^\dagger \rangle$, và $f^\dagger = \sum \langle e_n, f^\dagger \rangle e_n$ theo @thm:hske-picard. Vậy
$$ f^\dagger - f_\alpha = \sum_n \frac{\alpha}{s_n^2 + \alpha} \, \langle e_n, f^\dagger \rangle \, e_n . $$ {#eq:hske-bias}
Trong $\lVert f^\dagger - f_\alpha \rVert^2 = \sum_n \big( \frac{\alpha}{s_n^2 + \alpha} \big)^2 |\langle e_n, f^\dagger \rangle|^2$, mỗi số hạng tiến tới 0 khi $\alpha \to 0$, và không vượt quá $|\langle e_n, f^\dagger \rangle|^2$, một dãy có tổng hữu hạn. Theo định lý hội tụ trội cho các tổng, toàn bộ tổng tiến tới 0.

*Phần 3.* Cả hai số hạng của cận trong @eq:hske-tikhonov-error đều tiến tới 0.
:::

Trong @eq:hske-tikhonov, thừa số $\frac{1}{s_n}$ của chuỗi Picard được thay bằng $\frac{s_n}{s_n^2 + \alpha}$. Khi $s_n^2$ lớn hơn $\alpha$ nhiều, hai thừa số gần bằng nhau. Khi $s_n^2$ nhỏ hơn $\alpha$ nhiều, thừa số mới gần bằng $\frac{s_n}{\alpha}$, nên các số hạng này gần như biến mất. Trong gói chương trình, đây là một dòng mã cho các hệ số $c_n = \langle \tilde e_n, g \rangle$.

```go file=examples/N24/schmidt/schmidt.go region=tikhonov
c := s.Coefficients(g)
for n, sn := range s.S {
    c[n] *= sn / (sn*sn + alpha)
}
f := s.sum(c)
```

Sai số trong @eq:hske-tikhonov-error có hai phần kéo về hai hướng ngược nhau. Phần $\frac{\delta}{2 \sqrt\alpha}$ đến từ sai số của dữ kiện và tăng khi $\alpha$ trở nên nhỏ. Phần $\lVert f_\alpha - f^\dagger \rVert$ đến từ phương pháp và tăng theo $\alpha$. Vậy ở giữa có một $\alpha$ tốt nhất.

::: example ex:hske-noisy-derivative (Đạo hàm của một hàm có sai số)
Cho $g(x) = x - \frac{x^3}{3}$ trên $[0, 1]$. Nghiệm của $V f = g$ là $f^\dagger(x) = 1 - x^2$. Ta lấy 200 ô với các giá trị của $g$ tại tâm của chúng, và cộng vào mỗi giá trị một số ngẫu nhiên giữa $-0.01$ và $0.01$. Sai số có chuẩn $\delta = 0.00554$.

Tỉ số sai phân của các giá trị cạnh nhau là vô dụng: sai số lớn nhất là $3.76$. Phương pháp Tikhonov cho các sai số $\lVert f_\alpha^\delta - f^\dagger \rVert$ sau đây. Hàng “phương pháp” là $\lVert f_\alpha - f^\dagger \rVert$, và hàng “dữ kiện” là $\lVert f_\alpha^\delta - f_\alpha \rVert$.

| $\alpha$ | $10^{-6}$ | $10^{-4}$ | $10^{-3}$ | $5 \cdot 10^{-3}$ | $10^{-2}$ | $10^{-1}$ | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sai số | 1.7303 | 0.1565 | 0.0329 | 0.0155 | 0.0210 | 0.1465 | 0.5202 |
| phương pháp | 0.0000 | 0.0002 | 0.0020 | 0.0095 | 0.0184 | 0.1457 | 0.5200 |
| dữ kiện | 1.7303 | 0.1565 | 0.0328 | 0.0111 | 0.0069 | 0.0014 | 0.0003 |

Sai số nhỏ nhất là $0.0155$, ở gần $\alpha = 0.0047$. @fig:hske-tikhonov vẽ toàn bộ đường cong.
:::

::: figure fig:hske-tikhonov {fig=n24-hske-tikhonov width=0.8}
Sai số $\lVert f_\alpha^\delta - f^\dagger \rVert$ trong @ex:hske-noisy-derivative như một hàm của $\alpha$, với thang lôgarit trên cả hai trục. Các đường nét đứt là hai phần của nó, phần từ dữ kiện (đi xuống) và phần từ phương pháp (đi lên).
:::

## Chọn tham số như thế nào

Phần 3 của @thm:hske-tikhonov cho phép nhiều quy tắc, chẳng hạn $\alpha = \delta$. Nếu thiếu một trong hai điều kiện, phương pháp có thể thất bại.

- Nếu $\alpha$ không tiến tới 0, chẳng hạn $\alpha = \alpha_0$ với mọi $\delta$, thì $f_{\alpha_0}^\delta \to f_{\alpha_0}$ khi $\delta \to 0$, và theo @eq:hske-bias, giới hạn này không phải là $f^\dagger$ nếu $f^\dagger \ne 0$.
- Nếu $\alpha = \delta^2$ và $K$ có vô hạn giá trị kỳ dị, lấy $\delta = s_n$ và $g^\delta = g + \delta \tilde e_n$. Khi đó $f_\alpha^\delta - f_\alpha = \frac{s_n \delta}{s_n^2 + \alpha} e_n = \frac12 e_n$. Vậy kết quả vẫn giữ sai số $\frac12$ mặc dù $\delta = s_n \to 0$.

Sai số tiến tới 0 nhanh đến mức nào? Không có câu trả lời chung cho mọi $f^\dagger$: phần $\lVert f_\alpha - f^\dagger \rVert$ có thể tiến tới 0 chậm tùy ý, nếu các hệ số $\langle e_n, f^\dagger \rangle$ giảm chậm. Hệ số thứ $n$ của $f^\dagger - f_\alpha$ là $\frac{\alpha}{s_n^2 + \alpha} \langle e_n, f^\dagger \rangle$. Hệ số này ít nhất bằng một nửa của $\langle e_n, f^\dagger \rangle$ nếu $s_n^2 \le \alpha$. Ta cần biết một điều gì đó về $f^\dagger$. Một **điều kiện nguồn** (source condition) nói rằng bản thân $f^\dagger$ là kết quả của toán tử làm trơn: $f^\dagger = K^* w$ với $w \in L^2(J)$, hoặc mạnh hơn, $f^\dagger = K^* K w$ với $w \in L^2(I)$.

::: proposition prop:hske-rates (Các tốc độ) {lean="none: thư viện không có khai triển Schmidt và không có phương pháp nào cho phương trình đặt không chỉnh"}
Giả sử $K f = g$ có nghiệm, gọi $f^\dagger$ là nghiệm có chuẩn nhỏ nhất, và cho $\lVert g^\delta - g \rVert \le \delta$ với $\delta > 0$.

1. Nếu $f^\dagger = K^* w$ với $w \in L^2(J)$, thì $\lVert f_\alpha^\delta - f^\dagger \rVert \le \frac{\delta}{2 \sqrt\alpha} + \frac{\sqrt\alpha}{2} \lVert w \rVert$. Với $\alpha = \delta$, sai số không vượt quá $\frac{1 + \lVert w \rVert}{2} \, \delta^{1/2}$.
2. Nếu $f^\dagger = K^* K w$ với $w \in L^2(I)$, thì $\lVert f_\alpha^\delta - f^\dagger \rVert \le \frac{\delta}{2 \sqrt\alpha} + \alpha \lVert w \rVert$. Với $\alpha = \delta^{2/3}$, sai số không vượt quá $\big( \frac12 + \lVert w \rVert \big) \, \delta^{2/3}$.
:::

::: proof
Trong trường hợp thứ nhất, $\langle e_n, f^\dagger \rangle = \langle K e_n, w \rangle = s_n \langle \tilde e_n, w \rangle$. Hệ số trong @eq:hske-bias trở thành $\frac{\alpha s_n}{s_n^2 + \alpha} \langle \tilde e_n, w \rangle$, và $\frac{\alpha s_n}{s_n^2 + \alpha} \le \frac{\alpha}{2 \sqrt\alpha} = \frac{\sqrt\alpha}{2}$. Theo bất đẳng thức Bessel, $\lVert f_\alpha - f^\dagger \rVert \le \frac{\sqrt\alpha}{2} \lVert w \rVert$. Trong trường hợp thứ hai, $\langle e_n, f^\dagger \rangle = \langle K^* K e_n, w \rangle = s_n^2 \langle e_n, w \rangle$, và $\frac{\alpha s_n^2}{s_n^2 + \alpha} \le \alpha$. Vậy $\lVert f_\alpha - f^\dagger \rVert \le \alpha \lVert w \rVert$. Bây giờ dùng @eq:hske-tikhonov-error, và thay các giá trị của $\alpha$ vào.
:::

Với một toán tử làm trơn, điều kiện nguồn là một điều kiện về độ trơn của $f^\dagger$ và về các giá trị của nó tại các đầu của đoạn. Với $V$, ta có $(V^* w)(y) = \int_y^1 w(x) \, dx$. Vậy $f^\dagger = V^* w$ có nghĩa là $f^\dagger$ liên tục tuyệt đối với $f^\dagger(1) = 0$ và $w = -(f^\dagger)' \in L^2[0, 1]$.

::: example ex:hske-rates (Hai tốc độ cho đạo hàm)
Với $f^\dagger = 1 - x^2$, ta có $f^\dagger = V^* w_1$ với $w_1(x) = 2x$, và $w_1 = V w_2$ với $w_2 = 2$. Vậy cả hai điều kiện nguồn đều đúng, với $\lVert w_1 \rVert = \frac{2}{\sqrt3}$ và $\lVert w_2 \rVert = 2$. Ta lặp lại @ex:hske-noisy-derivative với các sai số ngẫu nhiên đến cỡ $\varepsilon$.

| $\varepsilon$ | $\delta$ | sai số với $\alpha = \delta$ | cận $1.077 \, \delta^{1/2}$ | sai số với $\alpha = \delta^{2/3}$ | cận $2.5 \, \delta^{2/3}$ | sai số nhỏ nhất, cùng $\alpha$ của nó |
| --- | --- | --- | --- | --- | --- | --- |
| 0.1 | 0.0554 | 0.1001 | 0.2536 | 0.2007 | 0.3634 | 0.0627, 0.0195 |
| 0.01 | 0.00554 | 0.0158 | 0.0802 | 0.0549 | 0.0783 | 0.0155, 0.0047 |
| 0.001 | 0.000554 | 0.0051 | 0.0254 | 0.0128 | 0.0169 | 0.0038, 0.0012 |
| 0.0001 | 0.0000554 | 0.0023 | 0.0080 | 0.0028 | 0.0036 | 0.0010, 0.0003 |

Mọi sai số đều nhỏ hơn các cận. Với $\alpha = \delta^{2/3}$, sai số chủ yếu đến từ phương pháp, và gần bằng $\alpha \lVert w_2 \rVert$. Với $\alpha = \delta$, sai số ở đây nhỏ hơn, vì các sai số ngẫu nhiên chỉ có một phần nhỏ theo mỗi hướng $\tilde e_n$, còn cận được tính cho hướng xấu nhất. Bây giờ hãy so sánh hai hàng cuối. Cận với $\alpha = \delta$ giảm đi $\sqrt{10} = 3.2$ lần, còn sai số chỉ giảm $2.2$ lần. Sai số này trước đó thấp hơn cận nhiều, và bây giờ đến gần cận hơn. Sai số với $\alpha = \delta^{2/3}$ giảm $4.5$ lần, gần với $10^{2/3} = 4.6$.
:::

Nếu $K$ có vô hạn giá trị kỳ dị, thì không thể làm cho số mũ $\frac23$ lớn hơn bằng một quy tắc tốt hơn để chọn $\alpha$ hay bằng một $f^\dagger$ trơn hơn (@exr:hske-tikhonov-order). Các quy tắc của @prop:hske-rates cần $\delta$ và một điều kiện nguồn. Trong thực hành, người ta cũng lấy $\alpha$ từ dữ kiện, chẳng hạn sao cho $\lVert K f_\alpha^\delta - g^\delta \rVert$ có cỡ $\delta$. Lý thuyết về các quy tắc như vậy có trong [@engl1996].

::: check chk:hske-tikhonov
1. Với nhân $k = 1$ trên $[0, 1]^2$ và dữ kiện $g = 1$, $f_\alpha$ là gì? Giới hạn của nó khi $\alpha \to 0$ là gì?
2. Quy tắc $\alpha = \delta^{1/2}$ có được phần 3 của @thm:hske-tikhonov cho phép không? Phần 1 của @prop:hske-rates cho kết quả gì với quy tắc này?
3. Hàm $f^\dagger = 1$ có thỏa mãn điều kiện nguồn $f^\dagger = V^* w$ không?
:::
