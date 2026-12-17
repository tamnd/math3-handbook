---
title: Bài tập
source: content/S24-precalculus/12-ready-for-calculus/exercises.md
source_hash: "ea98b2f7"
translator: agent
reviewed_by: ""
---

::: exercise exr:rfc-sketch-xex {level=1}
Phác họa $y = x e^{-x}$ từ các mảnh của nó, với một bảng giá trị tại $x = -1, 0, 0.5, 1, 2, 3, 5$.
:::

::: exercise exr:rfc-sketch-rational {level=2}
Phác họa $y = \frac{x}{x^2 + 1}$. Chứng tỏ rằng nó là hàm lẻ, rằng nó dần tới 0 ở cả hai đầu, và rằng $|y| \le \frac12$, dấu bằng chỉ xảy ra tại $x = \pm 1$.
:::

::: exercise exr:rfc-domain-hunt {level=2}
@sec:nfo-domain-hunt đã tìm tập xác định của $f(x) = \frac{\ln(4 - x^2)}{x - 1}$. Hãy hoàn thành bản phác họa: tìm các nghiệm và dấu của $f$, và điều gì xảy ra gần $x = -2$, $x = 1$ và $x = 2$.
:::

::: exercise exr:rfc-ellipse-hyperbola {level=1}
Phác họa $\frac{x^2}{9} - \frac{y^2}{4} = 1$ từ các mảnh của nó, với một bảng giá trị cho $x = 3, 4, 5, 6$, và so sánh với @fig:rfc-ellipse.
:::

::: exercise exr:rfc-bisect-cubic {level=1}
Chứng tỏ rằng $x^3 = x + 1$ có một nghiệm trong $[1, 2]$, và thực hiện năm bước của phương pháp chia đôi.
:::

::: exercise exr:rfc-steps {level=1}
Bao nhiêu bước của phương pháp chia đôi trên $[0, 4]$ bảo đảm rằng trung điểm cách một nghiệm không quá $10^{-4}$? Không quá $10^{-8}$?
:::

::: exercise exr:rfc-count-roots {level=2}
Phương trình $e^x = 3x$ có bao nhiêu nghiệm? Tìm các khoảng có độ dài $0.1$ chứa chúng.
:::

::: exercise exr:rfc-iterate {level=2}
Phương trình $x e^x = 1$ có thể viết thành $x = e^{-x}$. Lặp $x_{n+1} = e^{-x_n}$ từ $x_0 = 0.5$ trong sáu bước. Các số hạng tiến tới $0.567$ từ một phía hay từ cả hai phía? Giải thích bằng một hình mạng nhện.
:::

::: exercise exr:rfc-secant-3x {level=1}
Tính hệ số góc các cát tuyến $\frac{3^h - 1}{h}$ với $h = \pm 0.1$ và $h = \pm 0.01$. Hệ số góc của $y = 3^x$ tại 0 nằm giữa hai số nào?
:::

::: exercise exr:rfc-secant-sym {level=2}
Chứng tỏ rằng hệ số góc đối xứng $\frac{2^h - 2^{-h}}{2h}$ là trung bình của $s(h)$ và $s(-h)$. Tính nó với $h = 0.1$. Vì sao nó gần $\ln 2$ hơn cả hai số kia?
:::

::: exercise exr:rfc-area-x2 {level=2}
Dùng $1^2 + 2^2 + \cdots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$ để tìm tổng phải $R_n$ cho diện tích dưới $y = x^2$ trên $[0, 1]$, và giới hạn của nó. Sau đó kiểm tra rằng hàm diện tích $A(x) = \frac{x^3}{3}$ có hệ số góc $x^2$, bằng cách dùng hệ số góc các cát tuyến của nó.
:::

::: exercise exr:rfc-area-ex {level=3}
Chứng tỏ rằng tổng trái cho diện tích dưới $y = e^x$ trên $[0, 1]$ với $n$ dải là $\frac{e - 1}{n\left(e^{1/n} - 1\right)}$. Dùng @thm:rfc-five để chứng tỏ rằng nó dần tới $e - 1$.
:::

::: exercise exr:rfc-approx-mental {level=1}
Ước lượng bằng một xấp xỉ tuyến tính, và so sánh với máy tính: $\sqrt{4.2}$, $\sqrt{8.9}$, $1.003^{10}$, $e^{-0.02}$, $\ln 0.97$, $\sin 0.05$.
:::

::: exercise exr:rfc-cube-root {level=2}
Chứng tỏ rằng $(1 + x)^{1/3} \approx 1 + \frac{x}{3}$ gần 0, bằng cách lập phương $1 + \frac{x}{3}$. Dùng nó để ước lượng $\sqrt[3]{28}$ và $\sqrt[3]{1.06}$.
:::

::: exercise exr:rfc-tangent-at-4 {level=2}
Tìm xấp xỉ tuyến tính của $\sqrt{x}$ tại $x = 4$. Chứng tỏ rằng sai số của nó không vượt quá $\frac{h^2}{64}$ tại $x = 4 + h$ với $h \ge 0$, và dùng nó để ước lượng $\sqrt{4.41}$.
:::

::: exercise exr:rfc-rule-70 {level=3}
Tiền tăng $r\%$ mỗi năm. Quy tắc 70 nói rằng nó nhân đôi sau khoảng $\frac{70}{r}$ năm. Dùng phần 5 của @thm:rfc-five để chứng tỏ rằng thời gian nhân đôi thực sự $n = \frac{\ln 2}{\ln(1 + r/100)}$ thỏa mãn $\frac{69.3}{r} \le n \le \frac{69.3}{r} + 0.7$. Kiểm tra điều này với $r = 2, 5, 10$.
:::

::: exercise exr:rfc-hump-general {level=3}
Cho $k \ge 1$ là một số tự nhiên. Chứng tỏ rằng $x^k e^{-x}$ đồng biến trên $[0, k]$ và nghịch biến trên $[k, \infty)$, nên giá trị lớn nhất của nó với $x \ge 0$ là $\frac{k^k}{e^k}$. Phác họa các đường cong với $k = 1, 2, 3$ trên cùng một hệ trục.
:::

::: exercise exr:rfc-log-area {level=4}
Cắt $[1, 2]$ thành $n$ dải tại các điểm $1, q, q^2, \ldots, q^n = 2$, với $q = 2^{1/n}$. Chứng tỏ rằng các hình chữ nhật dưới $y = \frac1x$ với chiều cao bên phải có tổng diện tích $n\left(1 - 2^{-1/n}\right) = s(-\tfrac1n)$, và các hình chữ nhật với chiều cao bên trái có tổng diện tích $s(\tfrac1n)$. Kết luận rằng diện tích dưới $\frac1x$ từ 1 đến 2 là $\ln 2$.
:::

## Cùng thảo luận

1. Một chương trình vẽ đồ thị vẽ $x^2 e^{-x}$ trong một giây. Bản phác họa bằng tay cho ta điều gì mà màn hình không cho?
2. Phương pháp chia đôi không bao giờ thất bại, còn phép lặp đôi khi thất bại. Vì sao người ta vẫn dùng phép lặp?
3. Các kỹ sư viết $\sin\theta \approx \theta$ khi góc dưới $10^\circ$. Sai số đó có nhỏ không?

Dự án: đường cong $y = x^x = e^{x\ln x}$ với $x > 0$. Phác họa nó, và tìm điểm thấp nhất của nó bằng một bảng giá trị (điểm đó ở $x = \frac1e$, với giá trị $0.6922$). Giải $x^x = 2$ bằng phương pháp chia đôi, ước lượng diện tích trên $[0, 1]$ bằng các hình chữ nhật (diện tích đó là $0.78343$), và ước lượng hệ số góc tại $x = 1$.
