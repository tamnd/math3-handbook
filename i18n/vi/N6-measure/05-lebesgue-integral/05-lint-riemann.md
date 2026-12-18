---
title: Tích phân Riemann và tích phân của N3
source: content/N6-measure/05-lebesgue-integral/05-lint-riemann.md
source_hash: "064eb121"
translator: agent
reviewed_by: ""
---

Riemann chia miền xác định thành các khoảng nhỏ và cộng giá trị nhân với độ dài. Lebesgue chia miền giá trị thành các lớp mỏng và cộng độ cao nhân với độ đo. @fig:lint-riemann-lebesgue cho thấy cả hai tổng cho một hàm. Với một hàm liên tục trên $[a, b]$, cả hai tổng tiến tới cùng một số. Mục này chứng minh rằng hai tích phân trùng nhau mỗi khi tích phân Riemann tồn tại.

::: figure fig:lint-riemann-lebesgue {fig=n6-lint-riemann-lebesgue width=0.95}
Hàm $f(x) = 1 + \sin(3x)/2 + x/4$ trên $[0, 3]$. Bên trái: một tổng Riemann với $12$ cột rộng $\frac14$, mỗi cột ở giá trị nhỏ nhất của $f$ trên cột đó. Bên phải: một tổng Lebesgue với các lớp dày $\frac14$. Tập nằm dưới mỗi lớp là tập mà trên đó $f$ cao hơn đỉnh của lớp, nên các lớp nằm dưới đồ thị, và vài tập trong số này là hợp của hai khoảng.
:::

## Hàm khả tích Riemann

::: theorem thm:lint-riemann (Hàm khả tích Riemann)
Cho $f : [a, b] \to \mathbb{R}$ khả tích Riemann. Khi đó $f$ đo được Lebesgue và khả tích trên $[a, b]$ với độ đo Lebesgue, và
$$ \int_{[a, b]} f \, dm = \int_a^b f(x) \, dx . $$
:::

::: proof
Một hàm khả tích Riemann thì bị chặn, nên $f + c \ge 0$ với một hằng số $c$. Hằng số có cùng tích phân theo cả hai nghĩa, nên theo @thm:lint-linear ta có thể giả sử $f \ge 0$. Gọi $P_n$ là phép chia $[a, b]$ thành $2^n$ mảnh bằng nhau, và gọi $s_n$ là hàm bằng cận dưới đúng của $f$ trên mỗi mảnh mở và bằng $f$ tại các điểm của $P_n$. Như trong chứng minh của @thm:leb-riemann-agree ở N3, các $s_n$ là hàm bậc thang, $0 \le s_1 \le s_2 \le \dots \le f$, và $\int_a^b s_n = L(f, P_n) \to \int_a^b f$. Một hàm bậc thang là hàm đơn giản, và tích phân của nó theo $m$ là tích phân Riemann của nó.

Tại mỗi điểm mà $f$ liên tục và không thuộc $P_n$ nào, $s_n(x) \to f(x)$. Theo tiêu chuẩn Lebesgue (@thm:leb-criterion), các điểm gián đoạn tạo thành một tập không, và các điểm của mọi $P_n$ là đếm được. Vậy $s_n \to f$ ngoài một tập không $N$. Khi đó $f$ đo được Lebesgue theo @prop:mfn-ae-change, vì độ đo Lebesgue là đầy đủ. Các hàm đơn giản $s_n \mathbf{1}_{N^c}$ tăng tới $f \mathbf{1}_{N^c}$ tại mọi điểm. Theo @thm:lint-simple-increasing và @prop:lint-zero-ae,
$$ \int f \, dm = \int f \mathbf{1}_{N^c} \, dm = \lim_n \int s_n \mathbf{1}_{N^c} \, dm = \lim_n L(f, P_n) = \int_a^b f(x) \, dx . $$
:::

Vì vậy ta giữ ký hiệu $\int_a^b f(x) \, dx$ cho tích phân trên $[a, b]$ theo độ đo Lebesgue. Các điểm có độ đo $0$, nên các tích phân trên $[a, b]$, $(a, b)$ và $[a, b)$ bằng nhau.

Tích phân của N3 cũng trùng với tích phân này. Một hàm trên $u$ của @def:leb-upper-function là giới hạn hầu khắp nơi của các hàm bậc thang $\varphi_n \uparrow u$ có tích phân bị chặn. Các hàm đơn giản $\varphi_n - \varphi_1 \ge 0$ tăng tới $u - \varphi_1$ hầu khắp nơi. Như trong chứng minh trên, @thm:lint-simple-increasing cho $\int (u - \varphi_1) \, dm = \lim \int_a^b (\varphi_n - \varphi_1)$, và số này hữu hạn. Vậy $u$ khả tích và $\int u \, dm$ là tích phân của N3. Một hàm khả tích Lebesgue của N3 là hiệu của hai hàm trên hầu khắp nơi (@def:leb-integrable), nên hai tích phân của nó cũng trùng nhau.

## Tích phân suy rộng

Một tích phân suy rộng là giới hạn của các tích phân trên $[a, b]$ khi $b \to \infty$. Với một hàm không âm, tích phân Lebesgue trên $[a, \infty)$ chính là giới hạn này.

::: theorem thm:lint-improper (Tích phân suy rộng)
Cho $f : [a, \infty) \to \mathbb{R}$ khả tích Riemann trên mỗi $[a, b]$. Khi đó $f$ khả tích trên $[a, \infty)$ với độ đo Lebesgue khi và chỉ khi $\int_a^\infty |f(x)| \, dx$ hội tụ. Trong trường hợp này
$$ \int_{[a, \infty)} f \, dm = \int_a^\infty f(x) \, dx = \lim_{b \to \infty} \int_a^b f(x) \, dx . $$
Điều tương tự đúng tại một đầu mút mà ở đó $f$ không bị chặn, chẳng hạn $\int_0^1$ với $f$ trên $(0, 1]$.
:::

::: proof
Hàm $f$ đo được trên mỗi $[a, n]$ theo @thm:lint-riemann, nên nó đo được trên hợp $[a, \infty)$ của chúng. Trước hết cho $g \ge 0$ đo được trên $[a, \infty)$. Ta chứng minh $\int g \, dm = \lim_{b \to \infty} \int g \mathbf{1}_{[a, b]} \, dm$. Vế phải không vượt quá vế trái, và nó là giới hạn của một hàm tăng theo $b$. Cho $\varphi \le g$ là hàm đơn giản. Độ đo $\nu(E) = \int \varphi \mathbf{1}_E \, dm$ của @sec:lint-simple liên tục, nên $\int \varphi \mathbf{1}_{[a, b]} \, dm \to \int \varphi \, dm$ khi $b \to \infty$ qua các số nguyên. Mỗi số hạng không vượt quá $\int g \mathbf{1}_{[a, b]} \, dm$. Vậy $\int \varphi \, dm$ không vượt quá vế phải, và cận trên đúng $\int g \, dm$ cũng vậy.

Áp dụng điều này cho $g = |f|$, dùng @thm:lint-riemann trên mỗi $[a, b]$: $\int |f| \, dm = \lim_b \int_a^b |f(x)| \, dx$. Số này hữu hạn đúng khi tích phân suy rộng của $|f|$ hội tụ. Trong trường hợp đó, áp dụng cùng bước này cho $f^+$ và $f^-$, rồi trừ. Hàm $f^+ = \max(f, 0)$ liên tục tại mọi điểm mà $f$ liên tục, nên nó khả tích Riemann trên mỗi $[a, b]$ theo @thm:leb-criterion, và $f^-$ cũng vậy. Trường hợp một đầu mút mà ở đó $f$ không bị chặn cũng như vậy, với $[c, 1]$ và $c \to 0^+$ thay cho $[a, b]$.
:::

Vậy tích phân Lebesgue chỉ thấy các tích phân suy rộng hội tụ tuyệt đối. Những tích phân khác bị mất, như ví dụ sau cho thấy. @fig:lint-sinc vẽ ví dụ này.

::: figure fig:lint-sinc {fig=n6-lint-sinc width=0.9}
Hàm $\sin x / x$ trên $(0, 4\pi]$ và, bằng nét đứt, $|\sin x| / x$. Các bướu của $\sin x / x$ đổi dấu xen kẽ và nhỏ dần, nên tích phân suy rộng hội tụ. Các bướu của $|\sin x| / x$ đều nằm trên trục. Bướu trên $[(n - 1)\pi, n\pi]$ có diện tích ít nhất $2/(n\pi)$, và các số này có tổng vô hạn.
:::

::: proposition prop:lint-sinc (Hàm sin x / x)
Tích phân Riemann suy rộng $\int_0^\infty \frac{\sin x}{x} \, dx$ hội tụ, nhưng $\frac{\sin x}{x}$ không khả tích trên $(0, \infty)$ với độ đo Lebesgue.
:::

::: proof
N1 chứng minh rằng tích phân suy rộng hội tụ (@exr:tech-sin-over-x). Trên $[(n - 1)\pi, n\pi]$ ta có $x \le n\pi$, nên
$$ \int_{(n - 1)\pi}^{n\pi} \frac{|\sin x|}{x} \, dx \ge \frac{1}{n\pi} \int_{(n - 1)\pi}^{n\pi} |\sin x| \, dx = \frac{2}{n\pi} . $$
Vậy $\int_0^{N\pi} \frac{|\sin x|}{x} \, dx \ge \frac{2}{\pi} \sum_{n=1}^N \frac1n \to \infty$, và @thm:lint-improper cho thấy $\frac{\sin x}{x}$ không khả tích.
:::

Cả $\int (\sin x / x)^+ \, dm$ và $\int (\sin x / x)^- \, dm$ đều bằng $\infty$. Vậy tích phân Lebesgue của $\sin x / x$ trên $(0, \infty)$ không tồn tại, mặc dù tích phân suy rộng có giá trị $\pi/2$. Đây là cái giá của một lý thuyết trong đó tích phân của một tổng các hàm luôn bằng tổng các tích phân của chúng, và trong đó việc sắp xếp lại không làm thay đổi giá trị.

## Tổng Lebesgue trên máy tính

::: algorithm alg:lint-level-sum (Một tổng Lebesgue và một tổng Riemann)
1. cho $f$ trên $[0, 1]$, một độ dày lớp $2^{-n}$ và $M$ ô bằng nhau với các trung điểm $x_i$
2. với mỗi $i$, cộng $1/M$ vào độ đo của lớp $k = \lfloor 2^n f(x_i) \rfloor$
3. trả về tổng Lebesgue $\sum_k k \, 2^{-n} \cdot (\text{độ đo của lớp } k)$ và tổng Riemann $\frac1M \sum_i f(x_i)$
:::

Độ đo của các lớp ở bước 2 được ước lượng trên lưới. Vậy tổng Lebesgue là tích phân của hàm đơn giản $2^{-n} \lfloor 2^n f \rfloor$, hàm làm tròn $f$ xuống lưới các lớp. Độ đo đặt trọng số $1/M$ lên mỗi trung điểm. Bước 2 và bước 3 là

```go file=examples/N6/integral/integral.go region=levels
h := math.Ldexp(1, -n) // the height 2^-n of a slab
count := map[int]int{} // slab k = [k h, (k + 1) h) -> number of cells
for i := 0; i < m; i++ {
    x := (float64(i) + 0.5) / float64(m)
    count[int(math.Floor(f(x)/h))]++
}
sum := 0.0
for k, c := range count {
    sum += float64(k) * h * float64(c) / float64(m)
}
return sum
```

Các bài kiểm thử dùng $f(x) = x \sin(1/x)$, có tích phân chính xác trên $[0, 1]$ là $\frac12 \sin 1 + \frac12 (\cos 1 - \frac{\pi}{2} + \operatorname{Si}(1)) \approx 0.37853$, trong đó $\operatorname{Si}(1) = \int_0^1 \frac{\sin t}{t} \, dt$. Với $M = 2^{20}$, tổng Riemann cách nó không quá $10^{-5}$, và với mỗi $n$ tổng Lebesgue nằm dưới tổng Riemann một lượng nhỏ hơn $2^{-n}$. @exr:lint-level-compute yêu cầu tính các sai số.

::: check chk:lint-riemann
1. $\mathbf{1}_{\mathbb{Q} \cap [0, 1]}$ có khả tích Riemann không? Nó có khả tích Lebesgue không, và với tích phân bằng bao nhiêu?
2. $\int_1^\infty \frac{\cos x}{x^2} \, dx$ có tồn tại như một tích phân Lebesgue không?
3. Vì sao tổng Lebesgue của @alg:lint-level-sum nằm dưới tổng Riemann trên cùng lưới?
:::
