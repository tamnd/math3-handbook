---
title: Công thức Schwarz-Christoffel
source: content/N5-complex-analysis/09-conformal/08-conf-schwarz-christoffel.md
source_hash: "5680b493"
translator: agent
reviewed_by: ""
---

Ánh xạ $z \mapsto z^{\alpha}$ mở rộng hoặc thu hẹp góc tại $0$, và giữ thẳng các tia $(0, \infty)$ và $(-\infty, 0)$. Đạo hàm của nó là $\alpha z^{\alpha - 1}$, và acgumen của $z^{\alpha - 1}$ nhảy một lượng $(\alpha - 1)\pi$ khi $z$ đi qua $0$ dọc theo trục thực. Một tích của các thừa số như vậy, mỗi thừa số cho một góc, cho một hàm có đạo hàm với acgumen không đổi trên mỗi khoảng của trục thực, và do đó ánh xạ mỗi khoảng lên một đoạn thẳng. Đây là ý tưởng của công thức của Schwarz và Christoffel.

## Công thức

Cho $P$ là một đa giác bị chặn với các đỉnh $w_1, \dots, w_n$ theo thứ tự ngược chiều kim đồng hồ, và cho $(1 - \alpha_k)\pi$ là góc trong tại $w_k$, với $-1 < \alpha_k < 1$. Vậy $\alpha_k \pi$ là góc mà biên quay tại $w_k$, và $\sum_k \alpha_k = 2$, vì biên quay đúng một vòng.

::: theorem thm:conf-schwarz-christoffel (Công thức Schwarz-Christoffel) {lean="none: the formula of Schwarz and Christoffel is not in Mathlib; the proof is long"}
Cho $f$ là một ánh xạ bảo giác từ $\mathbb{H}$ lên phần trong của $P$, thác triển liên tục tới trục thực, với $f(x_k) = w_k$ tại các điểm thực $x_1 < x_2 < \dots < x_n$, và với $f(\infty)$ nằm trên một cạnh của $P$. Khi đó có các hằng số $A \ne 0$ và $B$ sao cho
$$ f(z) = A \int_0^z \prod_{k=1}^n (\zeta - x_k)^{-\alpha_k} \, d\zeta + B , $$ {#eq:conf-schwarz-christoffel}
trong đó mỗi lũy thừa là nhánh trên $\mathbb{H}$ có acgumen của $\zeta - x_k$ trong $(0, \pi)$.
:::

::: proof (Phác thảo)
Trên mỗi khoảng $(x_k, x_{k+1})$, ánh xạ $f$ giải tích thực tới tận trục và nhận giá trị trên cạnh $[w_k, w_{k+1}]$. Nguyên lý phản xạ của Chapter 8 thác triển $f$ qua khoảng đó thành một hàm chỉnh hình, với $f' \ne 0$ ở đó, và các thác triển qua các khoảng khác nhau sai khác nhau bởi các phép dời hình Euclid của mặt phẳng. Ảnh hưởng của chúng triệt tiêu trong hàm $g = \frac{f''}{f'}$, do đó hàm này chỉnh hình trên $\mathbb{C}$ trừ tại các điểm $x_k$. Gần $x_k$, ánh xạ $f(z) = w_k + (z - x_k)^{1 - \alpha_k} h(z)$ mở góc $\pi$ thành góc $(1 - \alpha_k)\pi$, với $h$ chỉnh hình và $h(x_k) \ne 0$. Vậy $g$ có một cực điểm đơn tại $x_k$ với thặng dư $-\alpha_k$. Gần $\infty$, ánh xạ là bảo giác từ một nửa đĩa tại $\infty$ lên một nửa đĩa trên một cạnh, và ở đó $g(z) = -\frac{2}{z} + O(\frac{1}{z^2})$ dần tới $0$. Vậy $g(z) + \sum_k \frac{\alpha_k}{z - x_k}$ là một hàm nguyên dần tới $0$ tại $\infty$, và nó bằng $0$ theo định lý Liouville. Khi đó
$$ \frac{f''(z)}{f'(z)} = -\sum_{k=1}^n \frac{\alpha_k}{z - x_k} , $$
lấy tích phân được $f'(z) = A \prod_k (z - x_k)^{-\alpha_k}$, và lấy tích phân thêm một lần nữa được @eq:conf-schwarz-christoffel.
:::

**Công thức Schwarz-Christoffel** cho dạng của ánh xạ, nhưng không cho các số $x_k$, các tiền đỉnh. Ba trong số chúng có thể chọn tùy ý, vì một tự đẳng cấu của $\mathbb{H}$ gửi ba điểm thực tới ba điểm thực bất kỳ theo cùng thứ tự (@prop:conf-half-plane-automorphisms). $n - 3$ số còn lại được xác định bởi hình dạng của $P$, và phải được tìm bằng cách giải các phương trình cho độ dài các cạnh. Đây là bài toán tham số. Với một tam giác không có bài toán tham số, và với một hình chữ nhật tính đối xứng rút gọn nó về một số. Công thức cũng đúng khi một đỉnh nằm tại $\infty$ hoặc khi $f(\infty)$ là một đỉnh, với thừa số của đỉnh đó được bỏ đi.

Sự tồn tại của một ánh xạ bảo giác từ $\mathbb{H}$ lên $P$ là định lý ánh xạ Riemann của Chapter 10, cùng với sự thác triển tới biên mà Chapter 10 phát biểu. Ngược lại, có thể kiểm tra trực tiếp rằng mỗi tích phân @eq:conf-schwarz-christoffel với $\sum \alpha_k = 2$ ánh xạ $\mathbb{H}$ lên phần trong của một đa giác khi độ dài các cạnh khớp đúng.

## Hình chữ nhật

Cho $0 < k < 1$, và lấy bốn tiền đỉnh $-\frac1k, -1, 1, \frac1k$ với mọi $\alpha_j = \frac12$. Công thức trở thành
$$ f(z) = \int_0^z \frac{d\zeta}{\sqrt{1 - \zeta^2} \sqrt{1 - k^2 \zeta^2}} , $$ {#eq:conf-rectangle}
với các căn bậc hai chính, chúng chỉnh hình trên $\mathbb{H}$. Trên $[0, 1]$ hàm dưới dấu tích phân dương. Trên $(1, \frac1k)$ thừa số $\sqrt{1 - \zeta^2}$ bằng $-i \sqrt{\zeta^2 - 1}$ khi $\zeta$ đi tới từ $\mathbb{H}$, nên hàm dưới dấu tích phân là $\frac{i}{\sqrt{(\zeta^2 - 1)(1 - k^2 \zeta^2)}}$, và $f$ di chuyển lên trên. Trên $(\frac1k, \infty)$ hàm dưới dấu tích phân âm, và $f$ di chuyển sang trái. Với
$$ K = \int_0^1 \frac{dt}{\sqrt{(1 - t^2)(1 - k^2 t^2)}} , \qquad K' = \int_1^{1/k} \frac{dt}{\sqrt{(t^2 - 1)(1 - k^2 t^2)}} , $$ {#eq:conf-k}
các góc là $f(\pm 1) = \pm K$ và $f(\pm \frac1k) = \pm K + i K'$, và $f(\infty) = i K'$. Vậy $f$ ánh xạ $\mathbb{H}$ lên hình chữ nhật có các góc này. Các số $K$ và $K'$ là các tích phân eliptic đầy đủ loại một với môđun $k$ và $k' = \sqrt{1 - k^2}$. @fig:conf-schwarz-christoffel cho thấy ánh xạ với $k = \frac12$.

::: figure fig:conf-schwarz-christoffel {fig=n5-conf-schwarz-christoffel width=0.66 panels=2}
(a) Nửa mặt phẳng trên với các tiền đỉnh $\pm 1$ và $\pm 2$, các nửa đường tròn $|z| = r$ và các tia từ $0$. (b) Ảnh của chúng qua @eq:conf-rectangle với $k = \frac12$: các đường cong trong hình chữ nhật có các góc $\pm K$ và $\pm K + i K'$, trong đó $K = 1.6858$ và $K' = 2.1565$. Nửa đường tròn $|z| = \sqrt{1/k} = \sqrt2$ đi tới đoạn thẳng từ $K + \frac{i}{2} K'$ tới $-K + \frac{i}{2} K'$.
:::

## Tính ánh xạ

Các tích phân @eq:conf-k có các kỳ dị dạng căn bậc hai tại hai đầu mút. Phép đổi biến $t = \sin u$ khử kỳ dị trong $K$:
$$ K = \int_0^{\pi/2} \frac{du}{\sqrt{1 - k^2 \sin^2 u}} . $$
Với $K'$, phép đổi biến $t = 1 + (\frac1k - 1) \sin^2 u$ khử cả hai, và cho hàm dưới dấu tích phân $\frac{2}{k \sqrt{(t + 1)(\frac1k + t)}}$ trên $[0, \frac{\pi}{2}]$. Cả hai hàm dưới dấu tích phân đều trơn và tuần hoàn, và công thức Simpson hội tụ nhanh. Chapter 13 tính $K$ bằng trung bình cộng-nhân, $K = \frac{\pi}{2 M(1, k')}$, và chương trình dùng giá trị này để kiểm tra.

::: algorithm alg:conf-schwarz-christoffel (Ánh xạ lên một hình chữ nhật)
1. cho $0 < k < 1$, một số bước Simpson $n$ và các điểm $z_1, \dots, z_m$ trong $\overline{\mathbb{H}}$
2. đặt $K$ và $K'$ bằng các tổng Simpson của hai tích phân theo $u$ trên $[0, \frac{\pi}{2}]$
3. so sánh $K$ với $\frac{\pi}{2 M(1, \sqrt{1 - k^2})}$ và $K'$ với $\frac{\pi}{2 M(1, k)}$
4. với $j = 1, \dots, m$
5. | đặt $f(z_j)$ bằng tổng Simpson của @eq:conf-rectangle dọc theo đoạn $[0, z_j]$
6. trả về $K$, $K'$ và các giá trị $f(z_j)$
:::

```go file=examples/N5/mobius/mobius.go region=sides
first := Simpson(func(u float64) float64 {
    s := math.Sin(u)
    return 1 / math.Sqrt(1-k*k*s*s)
}, 0, math.Pi/2, n)
second := Simpson(func(u float64) float64 {
    s := math.Sin(u)
    t := 1 + (1/k-1)*s*s
    return 2 / (k * math.Sqrt((t+1)*(1/k+t)))
}, 0, math.Pi/2, n)
return first, second
```

Với $k = \frac{1}{\sqrt2}$ hai tích phân bằng nhau, và hình chữ nhật là một hình vuông có cạnh $2K = 3.7081$. Các phép thử kiểm tra điều này, kiểm tra rằng $f(1000 i)$ gần $i K'$, và kiểm tra tính đối xứng $f(-\bar z) = -\overline{f(z)}$, đến từ tính đối xứng của hình chữ nhật qua trục ảo.

::: check chk:conf-schwarz-christoffel
1. Đa giác nào là ảnh của $\mathbb{H}$ qua $\int_0^z \zeta^{-1/2} (\zeta - 1)^{-1/2} \, d\zeta$, với thừa số tại $\infty$ được bỏ đi?
2. Với một tam giác có các góc $\frac{\pi}{2}, \frac{\pi}{4}, \frac{\pi}{4}$, viết ra các số $\alpha_k$ và kiểm tra rằng tổng của chúng bằng $2$.
3. Chứng tỏ rằng $f'(z)$ trong @eq:conf-rectangle là thuần ảo trên $(1, \frac1k)$.
:::
