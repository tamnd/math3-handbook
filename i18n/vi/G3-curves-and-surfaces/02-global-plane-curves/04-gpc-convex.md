---
title: Đường cong lồi và độ cong toàn phần
source: content/G3-curves-and-surfaces/02-global-plane-curves/04-gpc-convex.md
source_hash: "a18f24b9"
translator: agent
reviewed_by: ""
---

Một đường elip luôn uốn về cùng một phía. Một đường cong hình quả thận uốn sang trái trên phần lớn độ dài của nó nhưng uốn sang phải ở chỗ lõm. Mục này chứng minh rằng dấu của $\kappa_s$ cho biết một đường cong đóng đơn thuộc loại nào trong hai loại đó. Sau đó mục này cộng độ cong tuyệt đối dọc theo một đường cong đóng. Trong mặt phẳng tổng này ít nhất là $2\pi$, và định lý Fenchel chứng minh cùng chặn đó cho các đường cong đóng trong không gian.

## Đường cong lồi

::: definition def:gpc-convex-curve (Đường cong lồi)
Một đường cong phẳng đóng đơn chính quy là một **đường cong lồi** nếu với mỗi điểm của nó, đường cong nằm trong một trong hai nửa mặt phẳng đóng giới hạn bởi tiếp tuyến tại điểm đó.
:::

::: lean def:gpc-convex-curve
:::

Đường tròn là lồi, vì cả đường tròn nằm ở phía của mỗi tiếp tuyến có chứa tâm. Với một đường cong $\boldsymbol{\beta}$ theo độ dài cung và một tham số cố định $s$, khoảng cách có dấu từ $\boldsymbol{\beta}(u)$ đến tiếp tuyến tại $\boldsymbol{\beta}(s)$ là [hàm độ cao]{.idx}
$$ h_s(u) = \big( \boldsymbol{\beta}(u) - \boldsymbol{\beta}(s) \big) \cdot J\mathbf{T}(s) . $$ {#eq:gpc-height}
Ta có $h_s(s) = 0$, $h_s'(u) = \mathbf{T}(u) \cdot J\mathbf{T}(s)$, nên $h_s'(s) = 0$, và $h_s''(s) = \mathbf{T}'(s) \cdot J\mathbf{T}(s) = \kappa_s(s)$. Đường cong là lồi khi với mỗi $s$, hàm $h_s$ hoặc $\ge 0$ ở mọi nơi hoặc $\le 0$ ở mọi nơi.

::: theorem thm:gpc-convex (Đường cong lồi và dấu của độ cong)
Một đường cong phẳng đóng đơn chính quy thuộc lớp $C^2$ là lồi khi và chỉ khi $\kappa_s \ge 0$ ở mọi nơi hoặc $\kappa_s \le 0$ ở mọi nơi.
:::

::: proof
Cho $\boldsymbol{\beta}$ có tốc độ đơn vị và chu kỳ $L$.

Trước hết giả sử $\kappa_s \ge 0$; với $\kappa_s \le 0$ thì đảo chiều đường cong. Cho $\theta$ là một hàm góc trên $\mathbb{R}$. Nó không giảm, vì $\theta' = \kappa_s \ge 0$. Theo @thm:gpc-hopf, $\theta(s + L) - \theta(s) = \pm 2\pi$, và hiệu này không âm, nên nó bằng $2\pi$. Giả sử đường cong không lồi. Khi đó với một $s_0$ nào đó, hàm độ cao $h_{s_0}$ nhận một giá trị dương và một giá trị âm. Nó đạt giá trị lớn nhất tại một $s_1$ và giá trị nhỏ nhất tại một $s_2$, với $h_{s_0}(s_1) > 0 > h_{s_0}(s_2)$. Tại các điểm này $h_{s_0}' = 0$, nên $\mathbf{T}(s_1)$ và $\mathbf{T}(s_2)$ trực giao với $J\mathbf{T}(s_0)$, tức là bằng $\pm\mathbf{T}(s_0)$. Trong ba vectơ $\mathbf{T}(s_0), \mathbf{T}(s_1), \mathbf{T}(s_2)$, có hai vectơ bằng nhau. Gọi các tham số của chúng là $a < b$, với $b < a + L$. Khi đó $\theta(b) - \theta(a)$ là một bội của $2\pi$ nằm trong $[0, 2\pi]$, vì $\theta$ không giảm và $\theta(a + L) = \theta(a) + 2\pi$. Nếu nó bằng $0$ thì $\theta$ hằng trên $[a, b]$. Nếu nó bằng $2\pi$ thì $\theta$ hằng trên $[b, a + L]$. Trong cả hai trường hợp $\mathbf{T}$ hằng trên một cung đi từ điểm này đến điểm kia, nên hiệu của hai điểm là một bội của $\mathbf{T}(s_0)$. Khi đó $h_{s_0}(a) = h_{s_0}(b)$. Nhưng ba giá trị $0$, $h_{s_0}(s_1)$ và $h_{s_0}(s_2)$ đôi một khác nhau, mâu thuẫn.

Ngược lại, giả sử đường cong là lồi. Với mỗi $s$, đặt $\sigma(s) = 1$ nếu $h_s \ge 0$ ở mọi nơi và $\sigma(s) = -1$ nếu $h_s \le 0$ ở mọi nơi. Hai điều này không thể cùng đúng. Nếu không thì cả đường cong nằm trên tiếp tuyến tại $\boldsymbol{\beta}(s)$, nên $\mathbf{T} = \pm\mathbf{T}(s)$ ở mọi nơi, và do tính liên tục $\mathbf{T}$ là hằng. Khi đó $\boldsymbol{\beta}(u) = \boldsymbol{\beta}(0) + u\mathbf{T}$ không tuần hoàn. Tập hợp nơi $\sigma = 1$ là đóng. Nếu $s_k \to s$ và $h_{s_k}(u) \ge 0$ với mọi $u$ và $k$ thì qua giới hạn $h_s(u) \ge 0$. Tương tự, tập hợp nơi $\sigma = -1$ là đóng. Hai tập hợp này rời nhau và phủ $\mathbb{R}$, nên $\sigma$ liên tục và do đó là hằng. Giả sử $\sigma = 1$. Khi đó mỗi $h_s$ đạt cực tiểu tại $u = s$, nên $\kappa_s(s) = h_s''(s) \ge 0$. Nếu $\sigma = -1$ thì tương tự $\kappa_s \le 0$.
:::

Định lý cần đường cong là đơn. Đường limaçon $r = \frac12 + \cos t$ có $\kappa_s > 0$ ở mọi nơi, như @sec:gpc-four-vertex tính, nhưng nó tự cắt, và vòng trong của nó nằm ở cả hai phía của một số tiếp tuyến. @fig:gpc-convex so sánh một đường cong lồi với một đường cong đơn không lồi.

::: figure fig:gpc-convex {fig=g3-gpc-convex width=1.0}
Bên trái: một đường oval, với tiếp tuyến tại một điểm, và cả đường cong nằm về một phía. Ở giữa: một đường cong đơn có chỗ lõm. Tiếp tuyến tại $\boldsymbol{\beta}(s_0)$ cắt đường cong, và các điểm $s_1$ và $s_2$ trong chứng minh của @thm:gpc-convex có tiếp tuyến song song với nó. Bên phải: $\kappa_s$ dọc theo mỗi đường cong, như một hàm của $s/L$. Nó chỉ đổi dấu với đường cong có chỗ lõm.
:::

## Độ cong toàn phần của đường cong phẳng

::: definition def:gpc-total-curvature (Độ cong toàn phần)
**Độ cong toàn phần** của một đường cong đóng chính quy $\boldsymbol{\beta}$ thuộc lớp $C^2$ có độ dài $L$, trong mặt phẳng hay trong không gian, là $\int_0^L \kappa(s)\,ds$, trong đó $\kappa \ge 0$ là độ cong của nó.
:::

::: lean def:gpc-total-curvature
:::

Với một đường cong phẳng, $\kappa = \lvert \kappa_s \rvert$, và độ cong toàn phần là tổng lượng quay của tiếp tuyến khi mọi lượng quay đều được tính là dương.

::: corollary cor:gpc-plane-total (Độ cong toàn phần của đường cong phẳng)
Một đường cong phẳng đóng chính quy thuộc lớp $C^2$ có chỉ số quay $n$ thì có độ cong toàn phần ít nhất là $2\pi\lvert n \rvert$. Một đường cong đóng đơn có độ cong toàn phần ít nhất là $2\pi$, với dấu bằng khi và chỉ khi nó lồi.
:::

::: proof
Theo @eq:gpc-index-integral, $2\pi\lvert n \rvert = \lvert \int_0^L \kappa_s\,ds \rvert \le \int_0^L \lvert \kappa_s \rvert\,ds$. Với một đường cong đóng đơn, $\lvert n \rvert = 1$ theo @thm:gpc-hopf. Với một hàm liên tục $f$, đẳng thức $\lvert \int f \rvert = \int \lvert f \rvert$ đúng khi và chỉ khi $f \ge 0$ ở mọi nơi hoặc $f \le 0$ ở mọi nơi. Với $f = \kappa_s$, @thm:gpc-convex hoàn tất chứng minh.
:::

## Chỉ đồ tiếp tuyến và định lý Fenchel

Với một đường cong trong không gian, độ cong không có dấu và chỉ số quay không có nghĩa. Độ cong toàn phần vẫn có nghĩa, và chặn $2\pi$ của nó vẫn đúng. Chứng minh xem vectơ tiếp tuyến đơn vị như một đường cong trên mặt cầu.

::: definition def:gpc-tangent-indicatrix (Chỉ đồ tiếp tuyến)
**Chỉ đồ tiếp tuyến** của một đường cong tốc độ đơn vị $\boldsymbol{\beta}$ trong $\mathbb{R}^3$ là đường cong $\mathbf{T} = \boldsymbol{\beta}'$ trên mặt cầu đơn vị $S^2$. @fig:gpc-indicatrix cho một ví dụ.
:::

::: lean def:gpc-tangent-indicatrix
:::

Nếu $\boldsymbol{\beta}$ đóng và thuộc lớp $C^2$ thì chỉ đồ là một đường cong đóng thuộc lớp $C^1$, và độ dài của nó là $\int_0^L \lVert \mathbf{T}' \rVert\,ds = \int_0^L \kappa\,ds$, độ cong toàn phần của $\boldsymbol{\beta}$. Nó có thể dừng lại nơi $\kappa = 0$, nên nó không nhất thiết chính quy. Chứng minh định lý Fenchel cần hai sự kiện về các đường cong trên mặt cầu.

::: lemma lem:gpc-sphere-distance (Đường cong trên mặt cầu dài ít nhất bằng cung đường tròn lớn)
Cho $\mathbf{c} : [0, t_1] \to S^2$ thuộc lớp $C^1$ có độ dài $\ell$. Khi đó $\arccos\big(\mathbf{c}(0) \cdot \mathbf{c}(t_1)\big) \le \ell$.
:::

::: proof
Đặt $\mathbf{p} = \mathbf{c}(0)$, $\phi(t) = \mathbf{p} \cdot \mathbf{c}(t)$, $f = \arccos\phi$, và cho $\ell(t)$ là độ dài của $\mathbf{c}$ trên $[0, t]$. Nơi $\lvert \phi \rvert < 1$, $f$ khả vi với $f' = -\phi'/\sqrt{1 - \phi^2}$. Vì $\mathbf{c} \cdot \mathbf{c} = 1$, vectơ $\mathbf{c}'$ trực giao với $\mathbf{c}$. Vậy $\phi' = (\mathbf{p} - \phi\mathbf{c}) \cdot \mathbf{c}'$, và $\lVert \mathbf{p} - \phi\mathbf{c} \rVert^2 = 1 - \phi^2$. Theo bất đẳng thức Cauchy-Schwarz, ở đó $\lvert f' \rvert \le \lVert \mathbf{c}' \rVert = \ell'$.

Giả sử $f(t_1) > \ell(t_1)$. Cho $t_0$ là $t \le t_1$ lớn nhất với $f(t) \le \ell(t)$; nó tồn tại vì $f(0) = 0 = \ell(0)$, và $f(t_0) = \ell(t_0)$ do tính liên tục. Trên $(t_0, t_1]$ ta có $f > \ell \ge 0$, nên $\phi < 1$. Cho $t_2$ là điểm đầu tiên của $(t_0, t_1]$ với $\phi(t_2) = -1$, hoặc $t_2 = t_1$ nếu không có điểm nào như vậy. Trên $(t_0, t_2)$, $f - \ell$ khả vi với đạo hàm $\le 0$. Theo định lý giá trị trung bình, $f(t_2) - \ell(t_2) \le f(t_0) - \ell(t_0) = 0$. Điều này mâu thuẫn với $f > \ell$ trên $(t_0, t_1]$.
:::

::: lemma lem:gpc-hemisphere (Đường cong đóng ngắn nằm trong một nửa mặt cầu)
Một đường cong đóng thuộc lớp $C^1$ trên $S^2$ có độ dài $\ell < 2\pi$ nằm trong một nửa mặt cầu mở $\{ \mathbf{x} \in S^2 : \mathbf{x} \cdot \mathbf{m} > 0 \}$ với một vectơ đơn vị $\mathbf{m}$ nào đó.
:::

::: proof
Cho $\mathbf{p}$ là điểm đầu. Theo định lý giá trị trung gian, có một điểm $\mathbf{q}$ của đường cong chia nó thành hai cung từ $\mathbf{p}$ đến $\mathbf{q}$, mỗi cung có độ dài $\ell/2 < \pi$. Theo @lem:gpc-sphere-distance, $\arccos(\mathbf{p} \cdot \mathbf{q}) < \pi$, nên $\mathbf{q} \ne -\mathbf{p}$. Đặt $\mathbf{m} = (\mathbf{p} + \mathbf{q})/\lVert \mathbf{p} + \mathbf{q} \rVert$, trung điểm của cung đường tròn lớn ngắn từ $\mathbf{p}$ đến $\mathbf{q}$. Khi đó $\mathbf{p} \cdot \mathbf{m} = (1 + \mathbf{p} \cdot \mathbf{q})/\lVert \mathbf{p} + \mathbf{q} \rVert > 0$.

Giả sử đường cong ra khỏi nửa mặt cầu mở quanh $\mathbf{m}$. Theo định lý giá trị trung gian, khi đó nó gặp đường tròn lớn $\mathbf{x} \cdot \mathbf{m} = 0$ tại một điểm $\mathbf{r}$ trên một trong hai cung. Giả sử cung này có độ dài $a$ từ $\mathbf{p}$ đến $\mathbf{r}$ và $b$ từ $\mathbf{r}$ đến $\mathbf{q}$, nên $a + b = \ell/2$. Cho $R\mathbf{x} = 2(\mathbf{x} \cdot \mathbf{m})\mathbf{m} - \mathbf{x}$ là phép quay một góc $\pi$ quanh trục $\mathbf{m}$. Vì $\lVert \mathbf{p} + \mathbf{q} \rVert^2 = 2(1 + \mathbf{p} \cdot \mathbf{q})$, ta được $R\mathbf{q} = \mathbf{p}$, và $R\mathbf{r} = -\mathbf{r}$. Ảnh qua $R$ của cung từ $\mathbf{r}$ đến $\mathbf{q}$ chạy từ $-\mathbf{r}$ đến $\mathbf{p}$ với độ dài $b$. Đi theo cung từ $\mathbf{r}$ ngược về $\mathbf{p}$, rồi theo ảnh này theo chiều ngược từ $\mathbf{p}$ đến $-\mathbf{r}$. Đường cong này nối $\mathbf{r}$ với $-\mathbf{r}$ với độ dài $a + b < \pi$. Nhưng $\arccos(\mathbf{r} \cdot (-\mathbf{r})) = \pi$, mâu thuẫn với @lem:gpc-sphere-distance.
:::

::: theorem thm:gpc-fenchel (Định lý Fenchel)
Một đường cong đóng chính quy thuộc lớp $C^2$ trong $\mathbb{R}^3$ có độ cong toàn phần ít nhất là $2\pi$. Một đường cong lồi phẳng có độ cong toàn phần đúng bằng $2\pi$.
:::

::: proof
Cho $\boldsymbol{\beta}$ có tốc độ đơn vị và độ dài $L$. Vì $\boldsymbol{\beta}$ đóng, $\int_0^L \mathbf{T}\,ds = \boldsymbol{\beta}(L) - \boldsymbol{\beta}(0) = \mathbf{0}$. Giả sử độ cong toàn phần, tức độ dài của chỉ đồ, nhỏ hơn $2\pi$. Theo @lem:gpc-hemisphere có một vectơ đơn vị $\mathbf{m}$ với $\mathbf{T} \cdot \mathbf{m} > 0$ ở mọi nơi. Khi đó $\int_0^L \mathbf{T} \cdot \mathbf{m}\,ds > 0$, mâu thuẫn với $\int_0^L \mathbf{T}\,ds = \mathbf{0}$. Khẳng định thứ hai là @cor:gpc-plane-total.
:::

Fenchel chứng minh nhiều hơn: độ cong toàn phần đúng bằng $2\pi$ chỉ với các đường cong lồi phẳng [@fenchel1929]. Ta không chứng minh phần này. Hai mươi năm sau, Fáry và Milnor tìm ra chặn tiếp theo, cho các nút. Một đường cong đóng trong không gian không tự cắt là bị thắt nút nếu không có phép biến dạng nào qua các đường cong như vậy đưa nó về một đường tròn. Một phát biểu chính xác cần ngôn ngữ của tôpô.

::: theorem thm:gpc-fary-milnor (Fáry-Milnor)
Một đường cong đóng bị thắt nút trong $\mathbb{R}^3$ có độ cong toàn phần lớn hơn $4\pi$ [@fary1949; @milnor1950].
:::

::: figure fig:gpc-indicatrix {fig=g3-gpc-indicatrix width=1.0}
Bên trái: đường cong đóng $(\cos t, \sin t, 0.6\sin 2t)$ trong không gian. Bên phải: chỉ đồ tiếp tuyến của nó trên mặt cầu đơn vị, vẽ chấm ở phần nằm sau mặt cầu. Chỉ đồ có độ dài $8.95 > 2\pi$, và nó không nằm trong nửa mặt cầu mở nào.
:::

::: check chk:gpc-convex
1. Dùng @thm:gpc-convex để chứng tỏ rằng đường elip $(\cos t, 2\sin t)$ là một đường cong lồi.
2. Tìm độ cong toàn phần của biên một sân vận động: hai nửa đường tròn bán kính $1$ nối với nhau bằng hai đoạn thẳng độ dài $3$. Đường cong chỉ thuộc lớp $C^1$; tính $\int \lvert \kappa_s \rvert\,ds$ theo từng mảnh.
3. Một đường cong đóng trong không gian có $\kappa \le 1$ ở mọi nơi. Chứng tỏ rằng độ dài của nó ít nhất là $2\pi$.
:::
