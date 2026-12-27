---
title: "Các định lý Tauber: Hardy-Littlewood và Wiener"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/index.md
source_hash: "8acecef6"
translator: agent
reviewed_by: ""
---

Một trung bình che giấu các giá trị tạo nên nó. Giả sử ta biết mọi trung bình thuộc một loại nào đó. Ta có tìm được độ lớn của các giá trị không? Trường hợp nổi tiếng nhất nói về các số nguyên tố. Đặt $\Lambda(n) = \ln p$ nếu $n$ là một lũy thừa $p^k$ của một số nguyên tố $p$ với $k \ge 1$, và $\Lambda(n) = 0$ với mọi $n$ khác. Đặt $\psi(x) = \sum_{n \le x} \Lambda(n)$. Mỗi số nguyên dương là một tích các số nguyên tố, và từ đó ta có một công thức đúng cho một trung bình của $\psi$:
$$ \frac1x \sum_{n \le x} \psi \Big( \frac xn \Big) = \frac{\ln \lfloor x \rfloor !}{x} = \ln x - 1 + O \Big( \frac{\ln 2x}{x} \Big) , \qquad x \ge 1 . $$ {#eq:taub-factorial-mean}
Vậy ta biết trung bình này với một sai số nhỏ. Từ đó có suy ra $\psi(x)/x \to 1$ không? @fig:taub-primes gợi ý rằng có. Đường cong của $\psi(x)/x$ nhanh chóng ổn định ở gần 1. Đường cong của $\pi(x) \ln x / x$, trong đó $\pi(x)$ là số các số nguyên tố không vượt quá $x$, vẫn còn ở 1.084 khi $x = 10^6$.

::: figure fig:taub-primes {fig=n23-taub-primes width=0.85}
Các thương $\psi(x)/x$ (đậm) và $\pi(x) \ln x/x$ (nhạt) với $10 \le x \le 10^6$, trên thang lôgarit theo $x$. Đường nét đứt có độ cao 1. Tại $x = 10^6$, các giá trị là $0.9996$ và $1.0845$.
:::

Một định lý đi từ một trung bình trở về các giá trị được gọi là định lý Tauber, theo tên Alfred Tauber. Nếu không có thêm điều kiện thì một định lý như vậy sai. Đối với $\psi$, điều kiện là $\psi$ không bao giờ giảm. Đối với một chuỗi $\sum a_n$, điều kiện thường dùng là $n a_n$ có một cận dưới.

Chương này có hai định lý chính. Định lý của Hardy và Littlewood đi từ giới hạn của một chuỗi lũy thừa tại 1 đến tổng của chuỗi. Định lý Wiener xét cùng một lúc mọi trung bình được cho bởi một nhân, và điều kiện của định lý nói về biến đổi Fourier của nhân: biến đổi này không có không điểm. Ta chứng minh định lý Wiener từ đầu, bằng một phép chia các biến đổi Fourier. Khi đó trung bình của $\psi$ ở trên cho định lý số nguyên tố. Chứng minh dùng hai sự kiện về hàm zeta. Ở gần đường thẳng $\operatorname{Re} s = 1$, hàm này chỉnh hình, trừ một cực điểm đơn tại 1, và hàm này không có không điểm nào trên đường thẳng đó.

## Mục tiêu

Sau chương này bạn có thể:

- nói được điều kiện nào cho phép đi từ các trung bình Abel hoặc các trung bình cộng trở về sự hội tụ, và nêu một ví dụ khi không có điều kiện đó;
- chứng minh định lý của Hardy và Littlewood bằng các đa thức của Karamata;
- chia cho một biến đổi Fourier không có không điểm trên một đoạn compact, và vẫn ở trong $L^1(\mathbb{R})$;
- viết một trung bình thành một tích chập $k * h$, và kiểm tra biến đổi của nhân có không điểm hay không;
- dùng định lý Wiener và dạng của Pitt của định lý này cho các hàm giảm chậm;
- chứng minh định lý số nguyên tố từ độ lớn của $\ln \lfloor x \rfloor !$ và từ $\zeta(1 + it) \ne 0$;
- tìm giá trị trung bình của các hàm số học từ cực điểm của một chuỗi Dirichlet.

## Kiến thức cần có

Từ N1 bạn cần định lý Abel về chuỗi lũy thừa (@thm:abel), công thức Taylor (@thm:taylor-lagrange) và định lý Weierstrass về xấp xỉ bằng đa thức (@thm:weierstrass-approximation).

Từ N6 bạn cần các định lý hội tụ (@thm:mct-monotone, @thm:mct-dominated, @prop:mct-series) cùng các định lý Tonelli và Fubini (@thm:fub-tonelli, @thm:fub-fubini). Bạn cũng cần một số sự kiện về $L^1(\mathbb{R})$: phép tịnh tiến là liên tục (@prop:lsp-translation), tích chập thỏa mãn $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$ (@prop:lsp-young-convolution), các hàm bậc thang trù mật (@thm:lsp-dense), và không gian này đầy đủ (@thm:lsp-riesz-fischer). Ta dùng các định lý hội tụ cho các hàm nhận giá trị phức, bằng cách xét phần thực và phần ảo.

Từ N8 bạn cần các [[abel-mean|trung bình Abel]] (@def:fejr-abel-mean) và các [[cesaro-mean|trung bình Cesàro]] (@def:fejr-cesaro-mean). Bạn cũng cần [[fourier-transform|biến đổi Fourier]] trên $L^1(\mathbb{R})$: các quy tắc (@prop:ftr-rules), biến đổi của một tích chập (@thm:ftr-convolution), [[riemann-lebesgue-lemma|bổ đề Riemann-Lebesgue]] (@thm:ftr-riemann-lebesgue) và phép nghịch đảo (@thm:ftr-inversion, @cor:ftr-injective). Từ N5 bạn cần [[riemann-zeta-function|hàm zeta Riemann]] cùng với [[euler-product|tích Euler]] của hàm này (@thm:gz-euler-product), thác triển của hàm (@thm:gz-zeta-continuation) và định lý nói rằng hàm không có không điểm nào trên đường thẳng $\operatorname{Re} s = 1$ (@thm:gz-no-zeros-line). Hàm gamma không có không điểm (@cor:gz-gamma-no-zeros).

Biến đổi Fourier của ta là $\hat f(\xi) = \int_{\mathbb{R}} f(x) e^{-2\pi i x \xi} \, dx$, và $(f * g)(x) = \int_{\mathbb{R}} f(x - y) g(y) \, dy$. Với $x > 0$, $\ln x$ là lôgarit tự nhiên, và $\lfloor x \rfloor$ là số nguyên lớn nhất không vượt quá $x$. Trong chương này, $\psi$ luôn là tổng của các số $\Lambda(n)$, chứ không phải đạo hàm lôgarit của $\Gamma$. Một hằng số ẩn trong ký hiệu $O$ có thể phụ thuộc vào các tham số mà lời văn nêu tên, và không phụ thuộc vào gì khác. *Sai số* của một giá trị xấp xỉ là giá trị xấp xỉ trừ đi giá trị đúng.
