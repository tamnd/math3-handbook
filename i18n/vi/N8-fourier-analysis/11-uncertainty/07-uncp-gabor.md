---
title: "Thời gian và tần số"
source: content/N8-fourier-analysis/11-uncertainty/07-uncp-gabor.md
source_hash: "61071583"
translator: agent
reviewed_by: ""
---

Biến đổi của một giai điệu chứa mọi nốt của nó, nhưng không cho thấy mỗi nốt được chơi khi nào. Để thấy điều này, ta nhìn tín hiệu qua một cửa sổ trượt dọc theo trục thời gian.

::: definition def:uncp-stft (Biến đổi Fourier thời gian ngắn)
Cho $f, g \in L^2(\mathbb{R})$. Ta gọi là **biến đổi Fourier thời gian ngắn** của $f$ với cửa sổ $g$ hàm trên $\mathbb{R}^2$
$$ V_g f(x, \xi) = \int_{\mathbb{R}} f(t) \, \overline{g(t - x)} \, e^{-2\pi i t \xi} \, dt . $$ {#eq:uncp-stft}
:::

::: lean def:uncp-stft
:::

Hàm dưới dấu tích phân là tích của hai hàm trong $L^2(\mathbb{R})$, nên tích phân hội tụ. Với $g_{x, \xi}(t) = e^{2\pi i \xi t} g(t - x)$ ta có $V_g f(x, \xi) = \langle g_{x, \xi}, f \rangle$. Hàm $g_{x, \xi}$ là một *nguyên tử thời gian-tần số*. Nếu $g$ có các trung bình $\mu(g) = \mu(\hat g) = 0$, thì $g_{x, \xi}$ có trung bình $x$ và biến đổi của nó có trung bình $\xi$, với các độ phân tán của $g$. Hàm $|V_g f|^2$ là *phổ đồ* của $f$. Trong mục này $g(t) = 2^{1/4} e^{-\pi t^2}$ trừ khi ta nói khác. Nó có chuẩn $1$, và theo @prop:uncp-equality nó có tích các độ phân tán tốt nhất.

::: proposition prop:uncp-stft-inversion (Năng lượng và phép nghịch đảo) {lean="none: Mathlib has no short-time Fourier transform and no inversion for it"}
1. Cho $f, g \in L^2(\mathbb{R})$. Khi đó $\iint |V_g f(x, \xi)|^2 \, d\xi \, dx = \lVert f \rVert^2 \lVert g \rVert^2$.
2. Cho $f, g \in \mathcal{S}(\mathbb{R})$ với $\lVert g \rVert = 1$. Khi đó với mọi $t \in \mathbb{R}$
$$ f(t) = \int_{\mathbb{R}} \Big( \int_{\mathbb{R}} V_g f(x, \xi) \, g(t - x) \, e^{2\pi i t \xi} \, d\xi \Big) \, dx . $$ {#eq:uncp-stft-inversion}
:::

::: proof
Với $x$ cố định, $\xi \mapsto V_g f(x, \xi)$ là biến đổi của $k_x(t) = f(t) \overline{g(t - x)}$. Theo định lý Tonelli (@thm:fub-tonelli), $\iint |f(t)|^2 |g(t - x)|^2 \, dx \, dt = \lVert f \rVert^2 \lVert g \rVert^2$. Vậy $k_x \in L^1 \cap L^2$ với hầu hết mọi $x$, và định lý Plancherel theo $t$ cho phần 1. Trong phần 2, $k_x \in \mathcal{S}(\mathbb{R})$. Theo @thm:ftr-inversion tích phân bên trong là $g(t - x) \, k_x(t) = f(t) \, |g(t - x)|^2$, và tích phân của nó theo $x$ là $f(t)$.
:::

::: example ex:uncp-chirp (Phổ đồ của một hàm chirp)
Cho $c > 0$ và $f(t) = e^{i\pi c t^2}$. Pha $\pi c t^2$ có đạo hàm $2\pi c t$, nên tại thời điểm $t$ hàm dao động với tần số $ct$. Nó không nằm trong $L^2(\mathbb{R})$, nhưng tích phân @eq:uncp-stft hội tụ với cửa sổ Gauss. Với $s = t - x$,
$$ |V_g f(x, \xi)| = 2^{1/4} \Big| \int_{\mathbb{R}} e^{-\pi (1 - ic) s^2} e^{-2\pi i s (\xi - cx)} \, ds \Big| . $$
Biến đổi của $e^{-\pi z s^2}$ là $z^{-1/2} e^{-\pi \xi^2 / z}$ với $\operatorname{Re} z > 0$ (@exr:tdis-chirp). Với $z = 1 - ic$, $|z| = \sqrt{1 + c^2}$ và $\operatorname{Re} \frac1z = \frac{1}{1 + c^2}$, nên
$$ |V_g f(x, \xi)|^2 = \sqrt{\frac{2}{1 + c^2}} \; \exp\!\Big( {-\frac{2\pi (\xi - cx)^2}{1 + c^2}} \Big) . $$ {#eq:uncp-chirp}
Phổ đồ lớn nhất trên đường thẳng $\xi = cx$, tần số tại thời điểm $x$ (@fig:uncp-spectrogram).
:::

::: figure fig:uncp-spectrogram {fig=n8-uncp-spectrogram width=0.95}
Bên trái: phần thực $\cos 2\pi t^2$ của hàm chirp với $c = 2$. Bên phải: phổ đồ của nó, với đường thẳng $\xi = 2x$. Các dải cho thấy những nơi $|V_g f|^2$ ít nhất bằng $\frac34$, $\frac12$, $\frac14$ và $\frac1{16}$ của giá trị lớn nhất $0.6325$.
:::

::: algorithm alg:uncp-stft (Phổ đồ với một cửa sổ Gauss)
1. đầu vào: $f$ trên $\mathbb{R}$, một điểm $(x, \xi)$, một nửa độ dài $T$ của cửa sổ và một số $N$
2. đặt $h = \frac{2T}{N}$ và $s_j = -T + jh$ với $j = 0, \dots, N$; đặt $V = 0$
3. với mỗi $j$ cộng $h \, f(x + s_j) \, 2^{1/4} e^{-\pi s_j^2} e^{-2\pi i (x + s_j) \xi}$ vào $V$
4. trả về $|V|^2$
:::

```go file=examples/N8/uncertainty/uncertainty.go region=stft
h := 2 * t / float64(n)
var v complex128
for j := 0; j <= n; j++ {
    s := -t + float64(j)*h
    g := math.Pow(2, 0.25) * math.Exp(-math.Pi*s*s)
    v += complex(h*g, 0) * f(x+s) * cmplx.Exp(complex(0, -2*math.Pi*(x+s)*xi))
}
return real(v)*real(v) + imag(v)*imag(v)
```

Với hàm chirp có $c = 2$, $T = 6$ và $N = 1200$ chương trình trả về $0.6325$ tại $(1, 2)$ và $0.1800$ tại $(1, 3)$, như trong @eq:uncp-chirp.

Một cửa sổ dài hơn cho tần số rõ hơn và thời gian kém rõ hơn. Theo @thm:uncp-heisenberg hộp của một nguyên tử, với các nửa cạnh $\Delta(g)$ và $\Delta(\hat g)$, có diện tích ít nhất là $\frac1\pi$. Vậy không cửa sổ nào phân giải được cả hai.

## Dàn của Gabor

Năm 1946 Gabor đề nghị viết một tín hiệu thành tổng của các nguyên tử trên một dàn, $g_{m, n}(t) = e^{2\pi i n t} g(t - m)$ với $m, n \in \mathbb{Z}$ và một hàm Gauss $g$ [@gabor1946]. Có một nguyên tử cho mỗi ô có diện tích $1$ (@fig:uncp-gabor). Một câu hỏi tự nhiên là có một cơ sở trực chuẩn dạng này không. Với hàm hộp $g = \mathbf{1}_{[0, 1)}$ các nguyên tử tạo thành một cơ sở như vậy: chúng là các cơ sở Fourier của các khoảng $[m, m + 1)$. Nhưng $\Delta(\hat g) = \infty$.

::: figure fig:uncp-gabor {fig=n8-uncp-gabor width=0.95}
Bên trái: phần thực của các nguyên tử $g_{0,0}$ và $g_{2,3}$ với cửa sổ Gauss. Bên phải: dàn của Gabor. Mỗi hộp có tâm tại $(m, n)$ và các nửa cạnh $\Delta(g) = \Delta(\hat g) = 0.2821$, và hai nguyên tử ở bên trái được tô nền.
:::

Định lý Balian-Low nói rằng đây không phải là ngẫu nhiên. Nếu các hàm $e^{2\pi i n t} g(t - m)$, $m, n \in \mathbb{Z}$, tạo thành một cơ sở trực chuẩn của $L^2(\mathbb{R})$, thì $\lVert tg \rVert \, \lVert \xi \hat g \rVert = \infty$. Vậy cửa sổ có độ phân tán vô hạn theo thời gian hoặc theo tần số. Ta phát biểu nó không kèm chứng minh. Balian [@balian1981] và Low [@low1985] tìm ra nó một cách độc lập. Các chứng minh của họ có một lỗ hổng, về sau được lấp lại, và [@benedetto1994] cho một chứng minh. Nói riêng, các nguyên tử Gauss trên dàn này không phải là một cơ sở trực chuẩn.

::: check chk:uncp-gabor
1. Cho $f(t) = e^{2\pi i \nu t}$. Tìm $|V_g f(x, \xi)|^2$ với cửa sổ Gauss.
2. Cho $u(t) = f(t - 5)$. $|V_g u|$ liên hệ thế nào với $|V_g f|$?
3. Giả thiết nào của định lý Balian-Low không đúng với các hàm $e^{2\pi i nt/2} g(t - m)$ với hàm hộp $g = \mathbf{1}_{[0, 1)}$?
:::
