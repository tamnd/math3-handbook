---
title: Hàm sinh mômen xác định phân phối
source: content/P1-probability/09-generating-functions-and-transforms/05-gf-uniqueness.md
source_hash: "ec0c6f19"
translator: agent
reviewed_by: ""
---

Một hàm sinh xác suất xác định phân phối của một số đếm, vì các hệ số của nó chính là các xác suất (@prop:gf-pgf-properties). Với một hàm sinh mômen, không có hệ số nào để đọc ra các xác suất. Chuỗi trong @thm:mgf-moments chỉ cho các mômen. Dù vậy hàm sinh mômen vẫn xác định phân phối, nếu nó hữu hạn gần 0.

::: theorem thm:mgf-uniqueness (Tính duy nhất của hàm sinh mômen)
Cho $h > 0$, và cho $X$ và $Y$ là các biến ngẫu nhiên với $M_X(t) = M_Y(t) < \infty$ với mọi $t$ trong $(-h, h)$. Khi đó $X$ và $Y$ có cùng phân phối: $F_X = F_Y$.
:::

::: lean thm:mgf-uniqueness
:::

Chứng minh cần giải tích phức hoặc biến đổi Fourier, và nó nằm ở Tập P3 Chương 6. Với các số đếm, nó suy ra từ @prop:gf-pgf-properties: đặt $s = e^t$, và các hàm sinh xác suất trùng nhau trên khoảng $(e^{-h}, e^h)$, khoảng này chứa $[e^{-h}, 1]$. Với các biến tổng quát, trong sách này ta dùng định lý mà không chứng minh, và ta đánh dấu mỗi lần dùng.

Định lý biến @thm:mgf-sum-independent thành một cách tìm phân phối của một tổng. Tính tích các hàm sinh mômen, rồi nhận ra kết quả trong một bảng.

::: example ex:gf-mgf-uniqueness-apps (Ví dụ: tổng của các biến mũ)
Cho $X_1, \ldots, X_r$ độc lập với phân phối $\operatorname{Exp}(\lambda)$. Hàm sinh mômen của tổng là $(\lambda / (\lambda - t))^r$ với $t < \lambda$, hàm sinh mômen của $\operatorname{Gamma}(r, \lambda)$. Theo @thm:mgf-uniqueness, $X_1 + \cdots + X_r \sim \operatorname{Gamma}(r, \lambda)$. Tương tự, tổng của các biến $\operatorname{Gamma}(\alpha, \lambda)$ và $\operatorname{Gamma}(\beta, \lambda)$ độc lập có phân phối $\operatorname{Gamma}(\alpha + \beta, \lambda)$.
:::

@exr:gf-normal-sum dùng cùng phương pháp với @prop:mgf-normal, và nó cho thấy tổng của các biến chuẩn độc lập là một biến chuẩn.

## Các mômen không xác định phân phối

@thm:mgf-moments và @thm:mgf-uniqueness cùng nói rằng: nếu hàm sinh mômen hữu hạn gần 0, thì các mômen xác định hàm sinh mômen, và hàm sinh mômen xác định phân phối. Điều kiện này là cần thiết. Có hai phân phối với cùng các mômen mọi cấp nhưng có mật độ khác nhau.

::: example ex:gf-lognormal (Ví dụ: hai phân phối với cùng các mômen)
Cho $Z \sim \mathcal{N}(0, 1)$ và $X = e^Z$. Khi đó $X$ có mật độ $f(x) = \frac{1}{x \sqrt{2\pi}} e^{-(\log x)^2 / 2}$ với $x > 0$, theo @thm:density-transform. Các mômen của nó là $\mathbb{E}[X^n] = \mathbb{E}[e^{nZ}] = M_Z(n) = e^{n^2/2}$, đều hữu hạn. Đặt
$$ g(x) = f(x) \big( 1 + \sin(2\pi \log x) \big) , \qquad x > 0 . $$
Khi đó $g \ge 0$. Ta chứng minh rằng $\int_0^\infty x^n f(x) \sin(2\pi \log x) \, dx = 0$ với mọi $n = 0, 1, 2, \ldots$ Với $n = 0$ điều này làm $g$ thành một mật độ, và với mỗi $n$ nó cho $g$ cùng mômen cấp $n$ với $f$. Thế $x = e^y$:
$$ \int_0^\infty x^n f(x) \sin(2\pi \log x) \, dx = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{\infty} e^{ny - y^2/2} \sin(2\pi y) \, dy . $$
Viết $ny - y^2/2 = n^2/2 - (y - n)^2/2$, và thế $y = n + u$. Vì $\sin(2\pi (n + u)) = \sin(2\pi u)$ với $n$ nguyên, tích phân bằng $\frac{e^{n^2/2}}{\sqrt{2\pi}} \int e^{-u^2/2} \sin(2\pi u) \, du$. Hàm dưới dấu tích phân lẻ theo $u$, nên tích phân bằng 0.
:::

Hai mật độ $f$ và $g$ khác nhau, nên các phân phối khác nhau (@fig:gf-mgf-infinite). Các mômen $e^{n^2/2}$ tăng nhanh đến mức chuỗi $\sum_n \mathbb{E}[X^n] t^n / n!$ phân kỳ với mọi $t > 0$. Thật vậy, $M_X(t) = \infty$ với mọi $t > 0$, vì $e^{tx}$ tăng nhanh hơn $f(x)$ giảm.

::: figure fig:gf-mgf-infinite {fig=p1-mgf-infinite width=1}
Các phân phối không có hàm sinh mômen gần 0. (a) Hàm dưới dấu tích phân $e^{tx} f(x)$ với $t = 0.5$. Với mật độ chuẩn tắc, nó là một cái bướu bao một diện tích hữu hạn. Với mật độ Cauchy chuẩn tắc, nó tăng không bị chặn khi $x$ lớn. (b) Mật độ lôga chuẩn $f$ và mật độ $f(x)(1 + \sin(2\pi \log x))$. Chúng có cùng các mômen mọi cấp.
:::

::: pitfall pit:gf-moments-law (Các mômen bằng nhau không có nghĩa là các phân phối bằng nhau)
Hai phân phối với cùng kỳ vọng và phương sai thường khác nhau, và ngay cả các mômen mọi cấp bằng nhau cũng không xác định phân phối, như @ex:gf-lognormal cho thấy. Để dùng @thm:mgf-uniqueness, hãy kiểm tra rằng một hàm sinh mômen hữu hạn trên một khoảng $(-h, h)$. Với các biến bị chặn điều này luôn đúng, và các mômen xác định phân phối.
:::

::: check chk:gf-uniqueness
1. $X$ và $Y$ độc lập, $X \sim \operatorname{Poisson}(2)$, và $X + Y \sim \operatorname{Poisson}(5)$. Hãy dùng hàm sinh mômen để tìm phân phối của $Y$.
2. $X$ có hàm sinh mômen $e^{2t + 8t^2}$. Hãy gọi tên phân phối của $X$.
3. Vì sao @ex:gf-lognormal không mâu thuẫn với @thm:mgf-uniqueness?
:::
