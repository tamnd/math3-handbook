---
title: Phương pháp giảm dư liên tiếp
source: content/C1-numerical-analysis/08-iterative-methods/04-itm-sor.md
source_hash: "e959c476"
translator: agent
reviewed_by: ""
---

Tại mỗi điểm, phép lặp Gauss-Seidel dời $x_i$ về phía giá trị làm cho phương trình $i$ đúng. Vì sai số trơn, các điểm lân cận sai lệch khoảng cùng một lượng như chính điểm đó, và bước dời bị hụt. Cách khắc phục, do Frankel và Young tìm ra vào khoảng năm 1950 [@frankel1950; @young1954], là đi xa hơn mức mà Gauss-Seidel chỉ ra.

## Phương pháp

::: definition def:itm-sor (Phương pháp giảm dư liên tiếp)
Cho $A$ có đường chéo khác không và cho $\omega$ là một số thực. Phương pháp **giảm dư liên tiếp** (SOR) với [tham số giảm dư]{.idx} $\omega$ tính lần lượt, với $i = 1, \dots, n$,
$$ (x_{k + 1})_i = (x_k)_i + \omega \bigl( \tilde{x}_i - (x_k)_i \bigr) , \qquad \tilde{x}_i = \frac{1}{a_{ii}} \Bigl( b_i - \sum_{j < i} a_{ij} (x_{k + 1})_j - \sum_{j > i} a_{ij} (x_k)_j \Bigr) . $$ {#eq:itm-sor}
:::

::: lean def:itm-sor
:::

Ở đây $\tilde{x}_i$ là giá trị Gauss-Seidel, và SOR đi một phần $\omega$ của quãng đường đến nó. Với $\omega = 1$, đó là phép lặp Gauss-Seidel, với $\omega > 1$ nó đi quá, và với $\omega < 1$ nó được gọi là giảm dư dưới. Nhân @eq:itm-sor với $a_{ii}$ và gom các giá trị mới sang vế trái:
$$ (D - \omega L) x_{k + 1} = \bigl( (1 - \omega) D + \omega U \bigr) x_k + \omega b . $$
Vậy SOR là phép tách với $M = \frac{1}{\omega} D - L$, và ma trận lặp của nó là
$$ G_\omega = (D - \omega L)^{-1} \bigl( (1 - \omega) D + \omega U \bigr) . $$ {#eq:itm-sor-matrix}
Mã dài hơn mã Gauss-Seidel một dòng. Theo thứ tự từng hàng, các điểm lân cận ở dưới và ở bên trái đã chứa giá trị mới khi một điểm được cập nhật:

```go file=examples/C1/iterative/iterative.go region=sor
for i := 0; i < m; i++ {
    for j := 0; j < m; j++ {
        k := i*m + j
        s := h2 * b[k]
        if i > 0 {
            s += x[k-m] // already new
        }
        if i < m-1 {
            s += x[k+m] // still old
        }
        if j > 0 {
            s += x[k-1] // already new
        }
        if j < m-1 {
            s += x[k+1] // still old
        }
        x[k] += omega * (s/4 - x[k]) // omega = 1 is Gauss-Seidel
    }
}
```

Một bước tốn khoảng $8n$ flop, so với $6n$ của Gauss-Seidel. Ví dụ: trên bài toán mẫu với $m = 16$, phép lặp Gauss-Seidel cần 533 bước để giảm phần dư $10^{8}$ lần, và SOR với $\omega = 1.69$ cần 64 bước.

Phản ví dụ: SOR với $\omega = 2$ không phải là một phương pháp hội tụ với bất kỳ ma trận đối xứng xác định dương nào, và $\omega \le 0$ cũng vậy. Kết quả tiếp theo cho thấy vì sao.

## Những tham số nào có thể dùng được

::: proposition prop:itm-kahan-bound (Cận của Kahan) {lean="none: chứng minh cần định thức của ma trận SOR như tích các trị riêng tính cả bội, và nó dài"}
Với mọi $A$ có đường chéo khác không và mọi $\omega$, $\rho(G_\omega) \ge \lvert \omega - 1 \rvert$. Vậy SOR chỉ có thể hội tụ với mọi điểm xuất phát nếu $0 < \omega < 2$.
:::

::: proof
Các ma trận $D - \omega L$ và $(1 - \omega) D + \omega U$ là ma trận tam giác, với các đường chéo $D$ và $(1 - \omega) D$. Vậy
$$ \det G_\omega = \frac{\det\bigl( (1 - \omega) D \bigr)}{\det D} = (1 - \omega)^{n} . $$
Định thức là tích của $n$ trị riêng, nên ít nhất một trong số chúng có $\lvert \lambda \rvert \ge \lvert 1 - \omega \rvert$. Nếu $\omega \le 0$ hoặc $\omega \ge 2$ thì $\rho(G_\omega) \ge 1$, và @thm:itm-splitting-converges cho một điểm xuất phát mà với nó SOR không hội tụ.
:::

Với các ma trận đối xứng xác định dương, điều kiện này cũng là đủ. Chứng minh là chứng minh của @prop:itm-gauss-seidel-spd với thêm một tham số.

::: theorem thm:itm-ostrowski-reich (Định lý Ostrowski-Reich) {lean="none: chứng minh cần chuẩn năng lượng của một ma trận xác định dương và bán kính phổ của một ma trận, và nó dài"}
Nếu $A$ là ma trận thực đối xứng xác định dương và $0 < \omega < 2$ thì $\rho(G_\omega) < 1$, và SOR hội tụ với mọi điểm xuất phát.
:::

::: proof
Như trước, $U = L^{\mathsf T}$. Cho $G_\omega v = \lambda v$ với $v \ne 0$, đặt $\delta = v^{*} D v > 0$ và $\alpha = v^{*} L v = a + \mathrm{i} c$, sao cho $v^{*} L^{\mathsf T} v = \bar{\alpha}$ và $v^{*} A v = \delta - 2a > 0$. Nhân $\bigl( (1 - \omega) D + \omega L^{\mathsf T} \bigr) v = \lambda (D - \omega L) v$ với $v^{*}$:
$$ (1 - \omega) \delta + \omega \bar{\alpha} = \lambda (\delta - \omega \alpha) . $$
Gọi vế trái là $p$ và thừa số ở vế phải là $q$. Cả hai có phần ảo $-\omega c$, nên
$$ \lvert q \rvert^{2} - \lvert p \rvert^{2} = (\delta - \omega a)^{2} - \bigl( (1 - \omega) \delta + \omega a \bigr)^{2} . $$
Đây là một hiệu của hai bình phương. Các thừa số của nó là $\delta - \omega a - (1 - \omega)\delta - \omega a = \omega(\delta - 2a)$ và $\delta - \omega a + (1 - \omega)\delta + \omega a = (2 - \omega)\delta$. Vậy
$$ \lvert q \rvert^{2} - \lvert p \rvert^{2} = \omega (2 - \omega) \, \delta \, (\delta - 2a) > 0 . $$
Nói riêng, $q \ne 0$, nên $\lambda = p/q$ và $\lvert \lambda \rvert < 1$.
:::

Định lý này là của Reich với $\omega = 1$ và của Ostrowski với mọi $\omega$ trong $(0, 2)$ [@reich1949; @ostrowski1954].

## Tham số tốt nhất

Với bài toán mẫu, lập luận về mức của @prop:itm-model-rates cho một hệ thức chính xác giữa các trị riêng của SOR và của Jacobi.

::: proposition prop:itm-optimal-omega (Hệ thức Young và tham số tối ưu) {lean="none: chứng minh cần mọi trị riêng của bài toán mẫu và hệ thức Young cho các ma trận có thứ tự nhất quán, và nó dài"}
Xét bài toán mẫu theo thứ tự từng hàng, và cho $0 < \omega < 2$, $\omega \ne 1$.

1. Một số $\lambda \ne 0$ là một trị riêng của $G_\omega$ đúng khi $(\lambda + \omega - 1)^{2} = \lambda \omega^{2} \mu^{2}$ với một trị riêng $\mu$ nào đó của $G_J$.
2. Với $\bar{\mu} = \rho(G_J) = \cos \pi h$, bán kính phổ $\rho(G_\omega)$ nhỏ nhất tại
$$ \omega_{\mathrm{opt}} = \frac{2}{1 + \sqrt{1 - \bar{\mu}^{2}}} = \frac{2}{1 + \sin \pi h} , \qquad \rho(G_{\omega_{\mathrm{opt}}}) = \omega_{\mathrm{opt}} - 1 = \frac{1 - \sin \pi h}{1 + \sin \pi h} . $$ {#eq:itm-omega-opt}
:::

::: proof
1. Với $B_L = D^{-1} L$ và $B_U = D^{-1} U$, ta có $\lambda (D - \omega L) - (1 - \omega) D - \omega U = D \bigl( (\lambda + \omega - 1) I - \omega (\lambda B_L + B_U) \bigr)$. Chọn $t$ với $t^{2} = \lambda$. Trong chứng minh của @prop:itm-model-rates, ta đã thấy $\lambda B_L + B_U$ đồng dạng với $t\, G_J$. Vậy $\lambda$ là một trị riêng của $G_\omega$ đúng khi $\lambda + \omega - 1 = \omega t \mu$ với một trị riêng $\mu$ nào đó của $G_J$. Vì cả $\pm\mu$ đều là trị riêng, điều này tương đương với $(\lambda + \omega - 1)^{2} = \omega^{2} \lambda \mu^{2}$.

2. Cố định một trị riêng $\mu \in [0, \bar{\mu}]$, và viết hệ thức của mục 1 dưới dạng một phương trình bậc hai theo $t = \sqrt{\lambda}$:
$$ t^{2} - \omega \mu t + (\omega - 1) = 0 . $$
Biệt thức $\omega^{2} \mu^{2} - 4(\omega - 1)$ của nó triệt tiêu tại $\omega_\mu = 2 / (1 + \sqrt{1 - \mu^{2}})$. Với $\omega \ge \omega_\mu$, hai nghiệm là hai số phức liên hợp, có tích bằng $\omega - 1$, nên $\lvert \lambda \rvert = \lvert t \rvert^{2} = \omega - 1$. Với $\omega < \omega_\mu$, các nghiệm là thực, và nghiệm lớn hơn là $t = \frac{1}{2} \bigl( \omega\mu + \sqrt{\omega^{2}\mu^{2} - 4(\omega - 1)} \bigr)$. Nghiệm này tăng theo $\mu$, nên $\rho(G_\omega)$ được cho bởi $\mu = \bar{\mu}$, và $\omega_{\bar{\mu}}$ là số lớn nhất trong các $\omega_\mu$. Trên $[\omega_{\bar{\mu}}, 2)$, mọi trị riêng có $\lvert \lambda \rvert \le \omega - 1$, với dấu bằng khi $\mu = \bar{\mu}$, nên $\rho(G_\omega) = \omega - 1$ tăng trên đó. Trên $(0, \omega_{\bar{\mu}})$, nghiệm $t^{2}$ giảm khi $\omega$ tăng, đây là một bài tập giải tích [@young1954, Section 4]. Vậy giá trị nhỏ nhất đạt tại $\omega_{\bar{\mu}}$, đó là @eq:itm-omega-opt với $\sqrt{1 - \cos^{2} \pi h} = \sin \pi h$.
:::

Hệ thức đúng với mọi ma trận được sắp thứ tự nhất quán có các trị riêng Jacobi thực, và Young đã chứng minh nó ở mức tổng quát này trong luận án năm 1950 của ông [@young1954]. @fig:itm-sor-omega cho thấy $\rho(G_\omega)$ với $h = 1/16$. Đường cong có một góc nhọn tại $\omega_{\mathrm{opt}} \approx 1.67$.

::: figure fig:itm-sor-omega {fig=c1-itm-sor-omega width=0.8}
Bán kính phổ của SOR theo $\omega$ với bài toán mẫu khi $h = 1/16$. Đường cong là công thức Young từ @prop:itm-optimal-omega, và các chấm là các trị riêng lớn nhất của $G_\omega$ được tính bằng numpy với $m = 15$. Tại $\omega = 1$ (Gauss-Seidel), bán kính là $\cos^{2}(\pi/16) \approx 0.96$; tại $\omega_{\mathrm{opt}} \approx 1.67$ (nét đứt), nó khoảng $0.67$.
:::

Vì đường cong dốc ở bên trái, đoán $\omega$ hơi lớn quá thì tốt hơn đoán hơi nhỏ quá. Với $h = 1/16$, $\omega = 1.6$ cho $\rho \approx 0.83$, còn $\omega = 1.75$ cho $0.75$.

Với $h$ nhỏ, $\sin \pi h \approx \pi h$, và
$$ \rho(G_{\omega_{\mathrm{opt}}}) \approx 1 - 2\pi h . $$
Khoảng cách $1 - \rho$ có bậc $h$ với SOR và bậc $h^{2}$ với Gauss-Seidel. @fig:itm-spectral-radius cho thấy ba khoảng cách trên các thang lôgarit. Với $h = 1/1{,}000$, một bước SOR tối ưu có giá trị bằng khoảng $2/(\pi h) \approx 640$ bước Gauss-Seidel.

::: figure fig:itm-spectral-radius {fig=c1-itm-spectral-radius width=0.8}
Khoảng cách $1 - \rho$ theo $h$ trên các thang lôgarit với Jacobi ($1 - \cos \pi h$), Gauss-Seidel ($1 - \cos^{2} \pi h$) và SOR với $\omega_{\mathrm{opt}}$ ($1 - \rho \approx 2\pi h$). Các điểm là các trị riêng được tính với $m = 3$, 7 và 15. Các hệ số góc là 2, 2 và 1, nên số bước tăng như $h^{-2}$ với hai phương pháp đầu và như $h^{-1}$ với SOR.
:::

Bây giờ chia đôi $h$ chỉ làm gấp đôi số bước: với $m = 16, 32, 64, 128$, mã Go cần 64, 124, 248 và 501 bước SOR. Tổng khối lượng tính toán có bậc $n h^{-1} = n^{3/2}$, không cần thêm bộ nhớ. Ngoài bài toán mẫu, người ta phải ước lượng $\omega_{\mathrm{opt}}$.

::: pitfall pit:itm-sor-count
Số bước 64 với $m = 16$ lớn hơn mức @eq:itm-steps dự đoán: $\rho = 0.69$ gợi ý khoảng 50 bước cho tám chữ số. Tại $\omega_{\mathrm{opt}}$, hai nghiệm của phương trình bậc hai trùng nhau, $G_\omega$ không chéo hóa được, và sai số diễn biến như $k \rho^{k}$ thay vì $\rho^{k}$. Bán kính phổ là chỉ dẫn đúng cho hành vi về lâu dài, nhưng các bước đầu có thể chậm hơn (@pit:itm-transient).
:::

::: check chk:itm-sor
1. $\det G_\omega$ bằng bao nhiêu với $\omega = 1.5$ và $n = 4$? Điều này nói gì về $\rho(G_\omega)$?
2. Tính $\omega_{\mathrm{opt}}$ và $\rho$ với $h = 1/100$. Khoảng bao nhiêu bước thì cho tám chữ số?
3. Vì sao SOR với $\omega_{\mathrm{opt}}$ vẫn chưa đủ cho một lưới với $m = 10^{4}$?
:::
