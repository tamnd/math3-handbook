---
title: Sai phân hữu hạn
source: content/C1-numerical-analysis/06-quadrature/01-qdr-differences.md
source_hash: "972b6ac4"
translator: agent
reviewed_by: ""
---

Một chương trình cực tiểu hóa một hàm, hay giải $f(x) = 0$ bằng phương pháp Newton, thường cần $f'(x)$ khi trong tay chỉ có một thủ tục tính $f$. Định nghĩa $f'(x) = \lim_{h \to 0} (f(x + h) - f(x))/h$ gợi ý lấy một $h$ nhỏ. Với $f = \exp$ tại $x = 1$ và $h = 10^{-4}$, thương này là $2.7184177$, so với $e = 2.7182818$: bốn chữ số đúng.

## Các công thức từ định lý Taylor

::: definition def:qdr-finite-difference (Công thức sai phân hữu hạn)
Cho $k \ge 1$, cho $j_0 < j_1 < \dots < j_r$ là các số nguyên và cho $c_0, \dots, c_r$ là các số thực. **Công thức sai phân hữu hạn** với khuôn $j_0, \dots, j_r$ và các hệ số $c_i$ xấp xỉ đạo hàm $f^{(k)}(x)$ bởi
$$ D_h f(x) = \frac{1}{h^{k}} \sum_{i = 0}^{r} c_i \, f(x + j_i h) . $$
Nó có bậc $p$ nếu $D_h f(x) - f^{(k)}(x) = O(h^{p})$ khi $h \to 0$ với mọi $f$ có đủ các đạo hàm liên tục.
:::

::: lean def:qdr-finite-difference
:::

Ba ví dụ cơ bản, cho đạo hàm cấp một và cấp hai, là
$$ \frac{f(x + h) - f(x)}{h} , \qquad \frac{f(x + h) - f(x - h)}{2h} , \qquad \frac{f(x + h) - 2 f(x) + f(x - h)}{h^{2}} , $$ {#eq:qdr-basic-differences}
sai phân tiến, sai phân trung tâm và sai phân trung tâm cấp hai. Các hệ số của mọi công thức đến từ định lý Taylor. Khai triển $f(x + jh) = \sum_{m} f^{(m)}(x) (jh)^{m}/m!$ và đòi hỏi tổ hợp $\sum_i c_i f(x + j_i h)$ có hệ số $h^{k}$ trước $f^{(k)}(x)$ và 0 trước các đạo hàm cấp thấp khác:
$$ \sum_{i = 0}^{r} c_i \, j_i^{m} = k! \, \delta_{mk} , \qquad m = 0, 1, \dots, r . $$ {#eq:qdr-difference-moments}
Đây là một hệ Vandermonde (@def:itp-vandermonde) với các nút phân biệt $j_i$, nên nó có đúng một nghiệm. Với khuôn $-1, 0, 1$ và $k = 1$, các phương trình là $c_0 + c_1 + c_2 = 0$, $-c_0 + c_2 = 1$ và $c_0 + c_2 = 0$, nên $c = (-\frac{1}{2}, 0, \frac{1}{2})$: sai phân trung tâm.

::: proposition prop:qdr-central-error (Sai số chặt cụt của các sai phân)
Cho $f$ thực trên một khoảng chứa $[x - h, x + h]$.

1. Nếu $f \in C^{2}$ thì $\dfrac{f(x + h) - f(x)}{h} - f'(x) = \dfrac{h}{2} f''(\xi)$ với một $\xi \in (x, x + h)$ nào đó.
2. Nếu $f \in C^{3}$ thì $\dfrac{f(x + h) - f(x - h)}{2h} - f'(x) = \dfrac{h^{2}}{6} f'''(\xi)$ với một $\xi \in (x - h, x + h)$ nào đó.
3. Nếu $f \in C^{4}$ thì $\dfrac{f(x + h) - 2f(x) + f(x - h)}{h^{2}} - f''(x) = \dfrac{h^{2}}{12} f^{(4)}(\xi)$ với một $\xi \in (x - h, x + h)$ nào đó.
:::

::: proof
1. Theo @thm:taylor-lagrange, $f(x + h) = f(x) + h f'(x) + \frac{h^{2}}{2} f''(\xi)$. Trừ $f(x)$ và chia cho $h$.
2. Theo @thm:taylor-lagrange, $f(x \pm h) = f(x) \pm h f'(x) + \frac{h^{2}}{2} f''(x) \pm \frac{h^{3}}{6} f'''(\xi_\pm)$ với $\xi_+ \in (x, x + h)$ và $\xi_- \in (x - h, x)$. Hiệu của hai dòng, chia cho $2h$, là $f'(x) + \frac{h^{2}}{6} \cdot \frac{1}{2} (f'''(\xi_+) + f'''(\xi_-))$. Trung bình của hai giá trị của hàm liên tục $f'''$ là một giá trị $f'''(\xi)$ nằm giữa chúng, theo định lý giá trị trung gian.
3. Cùng lập luận với thêm một số hạng: tổng của hai khai triển đến bậc 4 triệt tiêu các số hạng lẻ và để lại $2 f(x) + h^{2} f''(x) + \frac{h^{4}}{24} (f^{(4)}(\xi_+) + f^{(4)}(\xi_-))$.
:::

::: lean prop:qdr-central-error
:::

Vậy sai phân tiến có bậc 1 và hai sai phân trung tâm có bậc 2. Sai phân trung tâm tốn cùng hai giá trị của $f$ như sai phân tiến, và nhờ tính đối xứng, nó được thêm một bậc.

```go file=examples/C1/quad/quad.go region=central
return (f(x+h) - f(x-h)) / (2 * h)
```

Ngoại suy Richardson (@eq:num-richardson) áp dụng được ở đây như nó đã áp dụng cho công thức hình thang trong N1. Sai số của sai phân trung tâm là $c_2 h^{2} + c_4 h^{4} + \dots$, chỉ có các lũy thừa chẵn, nên $(4 D_{h/2} - D_h)/3$ có bậc 4. Ở dạng khuôn, nó là $(f(x - 2h) - 8 f(x - h) + 8 f(x + h) - f(x + 2h))/(12 h)$, công thức này cũng suy ra được từ @eq:qdr-difference-moments.

## Sai số làm tròn và bước tốt nhất

Bảng sai số với $e^{x}$ tại $x = 1$ cho thấy vấn đề của @fig:qdr-opening:

| $h$ | $10^{-2}$ | $10^{-4}$ | $10^{-6}$ | $10^{-8}$ | $10^{-10}$ | $10^{-12}$ |
| --- | --- | --- | --- | --- | --- | --- |
| tiến | $1.4 \cdot 10^{-2}$ | $1.4 \cdot 10^{-4}$ | $1.4 \cdot 10^{-6}$ | $6.6 \cdot 10^{-9}$ | $1.5 \cdot 10^{-6}$ | $4.3 \cdot 10^{-4}$ |
| trung tâm | $4.5 \cdot 10^{-5}$ | $4.5 \cdot 10^{-9}$ | $1.6 \cdot 10^{-10}$ | $6.6 \cdot 10^{-9}$ | $6.7 \cdot 10^{-7}$ | $2.1 \cdot 10^{-4}$ |

Các giá trị được tính $\hat{f}(x \pm h)$ mang sai số tương đối cỡ $u$, và tử số trừ hai số gần bằng nhau. Đây là sự triệt tiêu của @def:flp-cancellation: sai số tuyệt đối của tử số vẫn gần $u \lvert f \rvert$ trong khi chính tử số co lại như $h$.

::: proposition prop:qdr-best-step (Bước tốt nhất)
Cho $\lvert f \rvert \le M_0$ và $\lvert f''' \rvert \le M_3$ gần $x$, cho $x \pm h$ là các số dấu phẩy động, và cho các giá trị được tính thỏa mãn $\hat{f}(x \pm h) = f(x \pm h)(1 + \delta_\pm)$ với $\lvert \delta_\pm \rvert \le \varepsilon$. Nếu phép trừ và phép chia được thực hiện chính xác thì sai phân trung tâm được tính $\hat{D}$ thỏa mãn
$$ \lvert \hat{D} - f'(x) \rvert \le \frac{M_3 h^{2}}{6} + \frac{\varepsilon M_0}{h} . $$ {#eq:qdr-best-step}
Cận này nhỏ nhất tại $h_* = (3 \varepsilon M_0/M_3)^{1/3}$, ở đó nó bằng $\frac{3}{2} \varepsilon M_0/h_*$, có cỡ $\varepsilon^{2/3}$.
:::

::: proof
$\hat{D} - D_h = (f(x + h) \delta_+ - f(x - h) \delta_-)/(2h)$, có độ lớn không quá $2 \varepsilon M_0/(2h)$. Cộng thêm sai số chặt cụt của @prop:qdr-central-error. Đạo hàm của $g(h) = M_3 h^{2}/6 + \varepsilon M_0/h$ là $M_3 h/3 - \varepsilon M_0/h^{2}$, triệt tiêu tại $h_*$. Ở đó $M_3 h_*^{2}/6 = \frac{1}{2} \varepsilon M_0/h_*$, nên $g(h_*) = \frac{3}{2} \varepsilon M_0/h_*$.
:::

::: lean prop:qdr-best-step
:::

Với $e^{x}$ tại $1$, với $\varepsilon = u = 1.1 \cdot 10^{-16}$ và $M_0 = M_3 = e$, bước tốt nhất là $h_* = (3u)^{1/3} = 6.9 \cdot 10^{-6}$ và cận là $6.6 \cdot 10^{-11}$. Các sai số đo được tại $h = 10^{-5}$ và $10^{-6}$ là $5.9 \cdot 10^{-11}$ và $1.6 \cdot 10^{-10}$. Cùng lập luận cho sai phân tiến cho cận $M_2 h/2 + 2\varepsilon M_0/h$, với bước tốt nhất $2 (\varepsilon M_0/M_2)^{1/2}$ và sai số cỡ $\sqrt{\varepsilon}$. Trong độ chính xác kép, các quy tắc là: khoảng 8 chữ số với sai phân tiến và $h \approx \sqrt{u}$, và khoảng 10 chữ số với sai phân trung tâm và $h \approx u^{1/3}$. Một công thức bậc $p$ cho khoảng $u^{p/(p + 1)}$ với $h \approx u^{1/(p + 1)}$, nên bậc cao hơn có ích, nhưng không thể đạt độ chính xác đầy đủ.

Một phản ví dụ: khi $f$ là dữ liệu đo có nhiễu tương đối $\varepsilon = 10^{-3}$, bước tốt nhất cho sai phân trung tâm chỉ cho khoảng $\varepsilon^{2/3} = 10^{-2}$, hai chữ số. Phép lấy đạo hàm khuếch đại nhiễu, và không cách chọn công thức nào chữa được điều này.

## Bước phức

Nếu thủ tục tính $f$ cũng nhận các đối số phức thì có thể tránh được phép trừ.

::: definition def:qdr-complex-step (Đạo hàm bước phức)
Cho $f$ giải tích trong một đĩa quanh điểm thực $x$ và thực trên trục thực. Với $h > 0$ thực, **đạo hàm bước phức** là
$$ D^{\mathrm{cs}}_h f(x) = \frac{\operatorname{Im} f(x + ih)}{h} . $$
:::

::: lean def:qdr-complex-step
:::

Chuỗi Taylor tại $x$ có các hệ số thực, nên
$$ f(x + ih) = f(x) - \frac{h^{2}}{2} f''(x) + \dots + i \Bigl( h f'(x) - \frac{h^{3}}{6} f'''(x) + \dots \Bigr) , $$
và $D^{\mathrm{cs}}_h f(x) = f'(x) - \frac{h^{2}}{6} f'''(x) + O(h^{4})$. Sai số chặt cụt giống của sai phân trung tâm, nhưng không có hai giá trị nào bị trừ cho nhau: phần ảo được tính trực tiếp, với một sai số tương đối nhỏ. Vậy có thể lấy $h$ nhỏ tùy ý. Với $e^{x}$, bước phức là $e \sin h/h$, và trong @fig:qdr-opening, sai số của nó giảm như $h^{2}$ xuống $4.4 \cdot 10^{-15}$ tại $h = 10^{-7}$ và bằng 0 hoặc một đơn vị làm tròn với mọi $h$ nhỏ hơn. @exr:qdr-complex-step-error làm cho lập luận này chính xác.

```go file=examples/C1/quad/quad.go region=complex-step
return imag(f(complex(x, h))) / h
```

Với $f(z) = z^{2}$ tại $x = 3$, $\operatorname{Im}(3 + ih)^{2}/h = 6h/h = 6$ với mọi $h$: công thức chính xác với các hàm bậc hai.

::: pitfall pit:qdr-complex-step-code
Bước phức đòi hỏi chương trình tính $f$ phải tính một hàm giải tích của $z$. Một chương trình dùng $\lvert z \rvert$, $\bar{z}$, hay một phép so sánh như `if x > 0` trên đối số phức sẽ phá vỡ điều này. Ví dụ, $f(z) = z \bar{z}$ bằng $x^{2}$ trên trục thực, nhưng bước phức trả về $0$ thay vì $2x$. Hãy dùng $z^{2}$ thay cho nó.
:::

::: check chk:qdr-differences
1. Dùng @prop:qdr-central-error để dự đoán sai số của sai phân tiến với $e^{x}$ tại $1$ và $h = 10^{-3}$.
2. Vì sao sai phân trung tâm với $e^{x}$ tại $1$ tệ hơn khi $h = 10^{-12}$ so với khi $h = 10^{-4}$?
3. Tính bước phức với $f(z) = z^{3}$ tại $x = 1$ và $h = 0.1$, và so sánh nó với $f'(1) = 3$.
:::
