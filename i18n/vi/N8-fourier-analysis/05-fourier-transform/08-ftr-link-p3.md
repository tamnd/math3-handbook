---
title: "Liên hệ: các hàm đặc trưng trong P3"
source: content/N8-fourier-analysis/05-fourier-transform/08-ftr-link-p3.md
source_hash: "ae363cd0"
translator: agent
reviewed_by: ""
---

Mục này so sánh chương với các hàm đặc trưng của P3. Các chương sau không phụ thuộc vào nó.

## Các hàm đặc trưng và mật độ {#sec:ftr-p3-link link=P3}

P3 Chương 6 đã gắn với một luật $\mu$ trên $\mathbb{R}$ hàm đặc trưng $\varphi(t) = \int e^{itx} \, d\mu(x)$ của nó (@def:chf-characteristic). Nếu $\mu$ có mật độ $f$ thì $\varphi(t) = \int f(x) e^{itx} \, dx$, và so sánh với @eq:ftr-transform cho
$$ \varphi(t) = \hat f\Big( {-\frac{t}{2\pi}} \Big) , \qquad \hat f(\xi) = \varphi(-2\pi \xi) . $$ {#eq:ftr-chf}
Vậy biến đổi Fourier của N8 là hàm đặc trưng của một mật độ, sai khác dấu của $t$ và một thừa số $2\pi$, và @prop:chf-density là định lý nghịch đảo của nó. Phép thế $t = -2\pi \xi$ biến công thức $f(x) = \frac{1}{2\pi} \int e^{-itx} \varphi(t) \, dt$ của @prop:chf-density thành $f(x) = \int \hat f(\xi) e^{2\pi i x \xi} \, d\xi$, tức là phần 2 của @thm:ftr-inversion.

Hai kết quả xuất phát từ những chỗ khác nhau. @prop:chf-density chỉ giả thiết rằng $\mu$ là một độ đo xác suất với $\varphi \in L^1$, và chứng minh rằng $\mu$ có một mật độ liên tục. Phần 2 của @thm:ftr-inversion giả thiết một mật độ $f \in L^1$, có thể nhận giá trị phức, với $\hat f \in L^1$, trên $\mathbb{R}^n$ với $n$ bất kỳ. Các chứng minh cũng khác nhau. P3 suy ra @prop:chf-density từ @thm:chf-inversion, mà chứng minh dựa trên tích phân Dirichlet. Chương này lấy tích chập của $f$ với các hàm Gauss $G_\delta$ và dùng công thức nhân.

Các kết quả khác tương ứng với nhau theo cùng một cách.

- Tính duy nhất. @thm:chf-uniqueness nói rằng $\varphi$ xác định $\mu$, với mọi luật. @cor:ftr-injective nói rằng $\hat f$ xác định $f$, nhưng chỉ với các luật có mật độ. Chứng minh trong P3 đi qua @thm:chf-inversion, định lý khôi phục $\mu$ của một khoảng.
- Các khoảng. Nhân của @thm:chf-inversion là $\frac{e^{-ita} - e^{-itb}}{it} = \int_a^b e^{-itu} \, du$, hàm đặc trưng của $\mathbf{1}_{[a,b]}$ sai khác dấu của $t$. Với $[a, b] = [-\frac12, \frac12]$ và $\mu$ là một khối lượng điểm tại $x$, @thm:chf-inversion chính là @prop:ftr-dirichlet-integral. Các nửa $\frac12 \mu(\{a\})$ và $\frac12 \mu(\{b\})$ là các giá trị $\frac12$ tại các bước nhảy của hàm hộp.
- Các tổng. Mật độ của $X + Y$ với $X$ và $Y$ độc lập có mật độ là $f * g$. Khi đó quy tắc $\varphi_{X+Y} = \varphi_X \varphi_Y$ của @prop:chf-sum chính là @thm:ftr-convolution.
- Laplace và Cauchy. @ex:chf-laplace-cauchy nghịch đảo $\frac{1}{1 + t^2}$, hàm đặc trưng của mật độ $\frac12 e^{-|x|}$, để được hàng Cauchy. Đây là @eq:ftr-exp-inverted sau phép thế của Mục 5.7.
- Các tam giác. Nghịch đảo $\hat \Lambda = \big( \frac{\sin \pi \xi}{\pi \xi} \big)^2$ với $\xi = \frac{x}{2\pi}$ cho $\Lambda(t) = \int \frac{1 - \cos x}{\pi x^2} e^{itx} \, dx$. Đây là phần 1 của @prop:chf-polya.

Hàng Gauss cũng khớp: @thm:ftr-gaussian cùng một phép co giãn và @eq:ftr-chf cho hàm đặc trưng $e^{-t^2/2}$ của mật độ chuẩn tắc.

::: check chk:ftr-link-p3
1. Tìm hàm đặc trưng của luật đều trên $[-\frac12, \frac12]$ từ hàng của hàm hộp.
2. Vì sao @cor:ftr-injective không chứng minh được @thm:chf-uniqueness?
3. Luật mũ có mật độ $e^{-x}$ với $x > 0$. Tìm $\hat f$ và $\varphi$, và giải thích vì sao $\varphi$ không khả tích.
:::
