---
title: "Bài toán thuần nhất"
source: content/N24-integral-equations/08-riemann-hilbert/03-rhpr-homogeneous.md
source_hash: "90ef159d"
translator: agent
reviewed_by: ""
---

Ta giải $\Phi^+ = G\Phi^-$. Nếu $G = e^h$ với một hàm liên tục $h$, thì $\Phi = e^\Omega$ là một nghiệm ngay khi $\Omega^+ - \Omega^- = h$. Đây là bài toán bước nhảy của Chương 6, và $\Omega = Ch$ giải bài toán này. Nếu $\kappa \ne 0$, thì không có hàm $h$ như thế. Nhưng $t^{-\kappa} G(t)$ có chỉ số 0 nếu điểm 0 thuộc $D$, và ta có thể chuyển nhân tử $t^\kappa$ sang hàm ở phía ngoài.

Trong mục này, 0 thuộc $D$. Giả thiết này không làm mất tính tổng quát, vì ta có thể tịnh tiến đường cong. Ta cũng giả sử $G \in C^\alpha(\Gamma)$ với $0 < \alpha < 1$ và $G(t) \ne 0$ với mọi $t$. Một hàm thuộc $C^1(\Gamma)$, tức là một hàm thỏa mãn điều kiện Lipschitz (hàm này không nhất thiết có đạo hàm), thuộc $C^\alpha(\Gamma)$ với mỗi $\alpha < 1$. Vậy với số mũ 1, các kết quả đúng với mọi số mũ nhỏ hơn. Với chính số mũ 1, các kết quả này sai, vì định lý Privalov sai với số mũ đó.

## Nghiệm chính tắc

Theo @prop:rhpr-index, hàm $t^{-\kappa} G(t)$ có một lôgarit $h \in C^\alpha(\Gamma)$. Ta đặt
$$ \Omega = Ch , \qquad \Omega(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\log \big( \tau^{-\kappa} G(\tau) \big)}{\tau - z} \, d\tau , \qquad X(z) = \begin{cases} e^{\Omega(z)} & \text{nếu } z \in D , \\ z^{-\kappa} \, e^{\Omega(z)} & \text{nếu } z \text{ ở phía ngoài } \Gamma . \end{cases} $$ {#eq:rhpr-canonical}
Một lôgarit khác là $h + 2\pi i k$ với $k \in \mathbb{Z}$. Tích phân Cauchy của lôgarit này là $\Omega + 2\pi i k$ trong $D$ và $\Omega$ ở phía ngoài. Vậy $X$ không phụ thuộc vào cách chọn lôgarit.

::: theorem thm:rhpr-canonical (Nghiệm chính tắc) {lean="none: dựa trên định lý Privalov, mà thư viện không có"}
Cho $0 < \alpha < 1$, cho $G \in C^\alpha(\Gamma)$ không có không điểm, và đặt $\kappa = \operatorname{wind} G$. Hàm $X$ trong @eq:rhpr-canonical có các tính chất sau.

1. Hàm $X$ chỉnh hình trên $\mathbb{C} \setminus \Gamma$ và không có không điểm trên tập này. Các giới hạn $X^+$ và $X^-$ tồn tại, thuộc $C^\alpha(\Gamma)$ và không có không điểm. Mở rộng của $X$ lên $D \cup \Gamma$ liên tục Hölder với số mũ $\alpha$, và điều tương tự đúng với miền ngoài ở gần $\Gamma$.
2. Ta có $X^+(t) = G(t) \, X^-(t)$ với mọi $t \in \Gamma$.
3. Ta có $z^\kappa X(z) \to 1$ khi $z \to \infty$.

Trong các hàm chỉnh hình và không có không điểm ở phía trong và ở phía ngoài $\Gamma$, có giới hạn liên tục và không có không điểm ở cả hai phía của $\Gamma$, hàm $X$ là hàm duy nhất có tính chất 2 và tính chất 3.
:::

::: proof
*Các phần 1 và 2.* Theo @thm:plem-privalov, $\Omega$ liên tục Hölder với số mũ $\alpha$ trên $D \cup \Gamma$ và trên hợp của miền ngoài với $\Gamma$, và theo @thm:plem-sokhotski-plemelj, $\Omega^+ - \Omega^- = h$. Hàm $\Omega$ bị chặn, vì hàm này tiến tới 0 ở vô cực. Hàm mũ liên tục Lipschitz trên các tập bị chặn, nên $e^\Omega$ cũng liên tục Hölder ở cả hai phía. Nhân tử $z^{-\kappa}$ trơn ở gần $\Gamma$, vì $0 \in D$. Không nhân tử nào có không điểm. Trên $\Gamma$
$$ X^+ = e^{\Omega^+} = e^h e^{\Omega^-} = t^{-\kappa} G(t) \cdot t^\kappa X^-(t) = G(t) \, X^-(t) . $$

*Phần 3.* Một tích phân Cauchy tiến tới 0 ở vô cực, nên $z^\kappa X(z) = e^{\Omega(z)} \to 1$.

*Tính duy nhất.* Cho $Y$ là một hàm khác như vậy. Khi đó $q = \frac YX$ chỉnh hình ở phía trong và ở phía ngoài $\Gamma$, và có các giới hạn liên tục ở cả hai phía với $q^+ = \frac{GY^-}{GX^-} = q^-$. Vậy $q$ có một mở rộng liên tục lên $\mathbb{C}$, và theo @lem:plem-glue, mở rộng này là hàm nguyên. Theo phần 3 cho cả hai hàm, $q(z) \to 1$ khi $z \to \infty$. Vậy $q$ bị chặn, và theo @thm:cif-liouville, $q$ là hằng số 1.
:::

Hàm $X$ là **nghiệm chính tắc của bài toán Riemann-Hilbert** với hệ số $G$. Hàm này là một nghiệm của bài toán thuần nhất, vì nó có bậc hữu hạn ở vô cực. Trong mọi công thức của chương này, $X^+$ và $X^-$ là các giới hạn của $X$ trên $\Gamma$.

Ta thường tìm được $X$ mà không cần tích phân. Do tính duy nhất, ta chỉ phải viết $G$ thành một thương $\frac{X^+}{X^-}$, trong đó tử số có một mở rộng không có không điểm vào phía trong, và mẫu số có một mở rộng không có không điểm ra phía ngoài.

::: example ex:rhpr-rational (Đọc các nhân tử)
Cho $\Gamma$ là đường tròn đơn vị và $G(t) = \frac{2t - 1}{t + 3}$, với $\kappa = 1$. Mẫu số $t + 3$ không có không điểm ở phía trong. Tử số $2t - 1 = 2(t - \frac12)$ không có không điểm ở phía ngoài. Vậy một hàm có bước nhảy $G$ là $\frac{1}{z + 3}$ ở phía trong và $\frac{1}{2z - 1}$ ở phía ngoài. Tính chất 3 đòi hỏi $zX(z) \to 1$, nên ta nhân với 2:
$$ X(z) = \frac{2}{z + 3} \quad \text{ở phía trong} , \qquad X(z) = \frac{1}{z - \frac12} \quad \text{ở phía ngoài} . $$ {#eq:rhpr-rational}
Công thức @eq:rhpr-canonical cho cùng hàm này. Ở đây $h(t) = \log \frac{2t - 1}{t(t + 3)} = \log \big( 1 - \frac{1}{2t} \big) + \log \frac{2}{t + 3}$. Số hạng thứ nhất là giá trị biên của một hàm ở phía ngoài có giới hạn 0 tại $\infty$, và số hạng thứ hai là giá trị biên của một hàm ở phía trong. Vậy $\Omega(z) = \log \frac{2}{z + 3}$ ở phía trong và $\Omega(z) = -\log \big( 1 - \frac{1}{2z} \big)$ ở phía ngoài.
:::

::: example ex:rhpr-exponential (Một điểm kỳ dị cốt yếu)
Cho $\Gamma$ là đường tròn đơn vị và $G(t) = t^2 e^{t + 1/t}$. Khi đó $\kappa = 2$ và $h(t) = t + \frac1t$. Phần $t$ ứng với phía trong và phần $\frac1t$ ứng với phía ngoài, nên $\Omega(z) = z$ ở phía trong và $\Omega(z) = -\frac1z$ ở phía ngoài. Do đó
$$ X(z) = e^z \quad \text{ở phía trong} , \qquad X(z) = z^{-2} e^{-1/z} \quad \text{ở phía ngoài} . $$ {#eq:rhpr-exponential}
Hàm $z^{-2} e^{-1/z}$ có một điểm kỳ dị cốt yếu tại 0, nhưng 0 không thuộc miền xác định của nó. Chẳng hạn, $X(\frac i2) = 0.87758 + 0.47943i$ và $X(2i) = -0.21940 - 0.11986i$. Trên đường tròn, $\arg G = 2 \arg t$, vì $t + \frac1t$ là số thực. Vậy acgumen của $X$ có bước nhảy $2 \arg t$ (@fig:rhpr-canonical).
:::

::: figure fig:rhpr-canonical {fig=n24-rhpr-canonical width=0.72}
Các đường cong mà trên đó acgumen của nghiệm chính tắc với $G(t) = t^2 e^{t + 1/t}$ là hằng số, theo từng bước $\frac\pi6$. Bên trong đường tròn, acgumen là $\operatorname{Im} z$, nên các đường này nằm ngang. Ở xa, acgumen gần bằng $-2 \arg z$. Vậy trên một đường tròn lớn, acgumen đi hết hai vòng, và có 24 đường cong chạy ra vô cực.
:::

## Mọi nghiệm

::: theorem thm:rhpr-homogeneous (Bài toán thuần nhất) {lean="none: dựa trên thm:rhpr-canonical và lem:plem-glue"}
Cho $G$ và $X$ như trong @thm:rhpr-canonical.

1. Các nghiệm của $\Phi^+ = G\Phi^-$ là các hàm $\Phi = XP$ với $P$ là một đa thức. Đa thức này được xác định bởi $\Phi$.
2. Các nghiệm bị chặn ở vô cực tạo thành một không gian có số chiều $\kappa + 1$ nếu $\kappa \ge 0$. Đó là các hàm $XP$ với $\deg P \le \kappa$. Nếu $\kappa < 0$, thì chỉ có 0 là nghiệm như thế.
3. Các nghiệm có $\Phi(\infty) = 0$ tạo thành một không gian có số chiều $\kappa$ nếu $\kappa \ge 1$. Đó là các hàm $XP$ với $\deg P \le \kappa - 1$. Nếu $\kappa \le 0$, thì chỉ có 0 là nghiệm như thế.
:::

::: proof
Mỗi hàm $XP$ có bốn tính chất của một nghiệm. Bây giờ cho $\Phi$ là một nghiệm. Hàm $P = \frac{\Phi}{X}$ chỉnh hình ở phía trong và ở phía ngoài $\Gamma$. Trên $\Gamma$, các giới hạn từ hai phía của hàm này là $\frac{\Phi^+}{X^+} = \frac{G\Phi^-}{GX^-} = \frac{\Phi^-}{X^-}$. Vậy theo @lem:plem-glue, $P$ mở rộng được thành một hàm nguyên. Với $|z|$ đủ lớn, ta có $|\Phi(z)| \le M|z|^n$ và $|X(z)| \ge \frac12 |z|^{-\kappa}$, nên $|P(z)| \le 2M |z|^N$ với $N = \max(n + \kappa, 0)$. Theo @prop:cif-polynomial-growth, $P$ là một đa thức. Đây là phần 1.

Nếu $P \ne 0$ có bậc $d$ và hệ số cao nhất $p$, thì $z^{\kappa - d} X(z) P(z) \to p \ne 0$. Vậy $XP$ bị chặn ở vô cực khi và chỉ khi $d \le \kappa$, và có giới hạn 0 khi và chỉ khi $d < \kappa$. Các đa thức có $\deg P \le n$ tạo thành một không gian có số chiều $n + 1$ với $n \ge 0$. Ánh xạ $P \mapsto XP$ tuyến tính và đơn ánh.
:::

Từ định lý này, ta tìm lại được số nghiệm trong @ex:rhpr-three. Với $G = t$, ta có $X = 1$ ở phía trong và $X = \frac1z$ ở phía ngoài, và $X(z)(c_0 + c_1 z)$ là @eq:rhpr-first. Với hệ số $\frac{2t - 1}{t + 3}$, các nghiệm bị chặn ở vô cực là $\frac{2(c_0 + c_1 z)}{z + 3}$ ở phía trong và $\frac{c_0 + c_1 z}{z - 1/2}$ ở phía ngoài, như trong phần mở đầu.

Mỗi nghiệm thừa hưởng độ trơn của $X$. Vậy một nghiệm mà ta chỉ giả sử là liên tục cho đến tận $\Gamma$ thì liên tục Hölder ở đó.

## Bằng phép biến đổi Fourier nhanh

Trên đường tròn đơn vị, tích phân Cauchy là một tổng theo các hệ số Fourier. Cho $h(t) = \sum_k c_k t^k$. Theo @eq:plem-circle
$$ \Omega(z) = \sum_{k \ge 0} c_k z^k \quad (|z| < 1) , \qquad \Omega(z) = -\sum_{k < 0} c_k z^k \quad (|z| > 1) . $$ {#eq:rhpr-fourier}

::: algorithm alg:rhpr-canonical (Nghiệm chính tắc trên đường tròn)
Đầu vào: hệ số `G` và số điểm $n$, là một lũy thừa của 2. Đầu ra: chỉ số và các hệ số Fourier của $h = \log(t^{-\kappa} G)$. Lôgarit được theo dõi từ điểm này sang điểm kế tiếp như trong @eq:rhpr-log-steps, rồi một phép biến đổi Fourier nhanh cho các hệ số. Các giá trị của $X$ được tính từ @eq:rhpr-fourier. Đây là hàm `NewCanonical` của gói `examples/N24/rhp`.

```go file=examples/N24/rhp/rhp.go region=canonical
kappa := Winding(func(s float64) complex128 {
    return G(cmplx.Exp(complex(0, s)))
}, n)
h := make([]complex128, n)
last := G(1)
h[0] = cmplx.Log(last)
for j := 1; j < n; j++ {
    t := Point(j, n)
    next := cmplx.Pow(t, complex(float64(-kappa), 0)) * G(t)
    h[j] = h[j-1] + cmplx.Log(next/last)
    last = next
}
return Canonical{kappa, Fourier(h)}
```
:::

Nếu $G$ chỉnh hình và không có không điểm ở gần đường tròn, thì các hệ số $c_k$ giảm như một cấp số nhân, và ngay cả với $n$ nhỏ, sai số đã rất nhỏ. @exr:rhpr-fft đo sai số này.

::: check chk:rhpr-homogeneous
1. Cho $\Gamma$ là đường tròn đơn vị và $G = 5$. Tìm $X$ và mọi nghiệm bị chặn ở vô cực.
2. Tìm $X$ với $G(t) = \frac{t - 3}{2t + 1}$ trên đường tròn đơn vị.
3. Với những $\kappa$ nào thì có một nghiệm có giới hạn hữu hạn khác 0 tại $\infty$, không có không điểm ở phía trong và ở phía ngoài $\Gamma$, và có các giới hạn trên $\Gamma$ cũng không có không điểm?
:::
