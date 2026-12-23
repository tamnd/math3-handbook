---
title: "Không gian Hilbert hạch tái sinh"
source: content/C5-data-analysis/11-kernel-methods/03-krn-rkhs.md
source_hash: "f3573273"
translator: agent
reviewed_by: ""
---

Một phương pháp hạch khớp một hàm, chẳng hạn hàm quyết định của một bộ phân loại. Mục này xây dựng một không gian đầy đủ gồm các hàm như vậy, với một tích trong lấy từ hạch. Cách xây dựng này chứng minh rằng mọi hạch xác định dương đều là tích trong của các đặc trưng.

## Định nghĩa

Một không gian vectơ gồm các hàm $\mathcal{X} \to \mathbb{R}$ có phép cộng và phép nhân với số theo từng điểm, $(f + g)(x) = f(x) + g(x)$ và $(a f)(x) = a f(x)$. Một không gian tích trong đầy đủ là một không gian tích trong (@def:inner-product-space) đầy đủ đối với khoảng cách $\lVert f - g \rVert$, xem như một không gian mêtric.

::: definition def:krn-rkhs (Không gian Hilbert hạch tái sinh)
Cho $\mathcal{H}$ là một không gian vectơ gồm các hàm $\mathcal{X} \to \mathbb{R}$, với một tích trong $\langle \cdot, \cdot \rangle_{\mathcal{H}}$ làm cho nó đầy đủ. Một hàm $k \colon \mathcal{X} \times \mathcal{X} \to \mathbb{R}$ là một hạch tái sinh của $\mathcal{H}$ nếu

1. $k(\cdot, x) \in \mathcal{H}$ với mỗi $x \in \mathcal{X}$, và
2. $f(x) = \langle f, k(\cdot, x) \rangle_{\mathcal{H}}$ với mỗi $f \in \mathcal{H}$ và mỗi $x \in \mathcal{X}$.

Một không gian có hạch tái sinh là một **không gian Hilbert hạch tái sinh**, hay RKHS. Quy tắc 2 là **tính chất tái sinh**.
:::

::: lean def:krn-rkhs
:::

Áp dụng quy tắc 2 cho $f = k(\cdot, y)$ ta được $k(x, y) = \langle k(\cdot, y), k(\cdot, x) \rangle_{\mathcal{H}}$. Vậy $k$ là một hạch xác định dương, theo phần 1 của @prop:krn-closure, với ánh xạ đặc trưng $\varphi(x) = k(\cdot, x)$ vào $\mathcal{H}$.

Với hạch tuyến tính $\langle x, y \rangle$ trên $\mathbb{R}^p$, không gian này là tập các hàm tuyến tính $f_w(x) = \langle w, x \rangle$ với $\langle f_w, f_v \rangle_{\mathcal{H}} = \langle w, v \rangle$. Nó đầy đủ vì $\mathbb{R}^p$ đầy đủ, nó chứa $k(\cdot, x) = f_x$, và $\langle f_w, f_x \rangle_{\mathcal{H}} = \langle w, x \rangle = f_w(x)$. Vậy chuẩn của một hàm tuyến tính là độ dài của vectơ trọng số của nó, chính là đại lượng mà máy vectơ hỗ trợ của C4 cực tiểu hóa.

## Phép lấy giá trị là liên tục

::: proposition prop:krn-evaluation (Phép lấy giá trị bị chặn bởi chuẩn)
Cho $\mathcal{H}$ là một RKHS với hạch $k$. Với mọi $f \in \mathcal{H}$ và $x, y \in \mathcal{X}$,
$$ |f(x)| \le \lVert f \rVert_{\mathcal{H}} \sqrt{k(x, x)} , \qquad |f(x) - f(y)| \le \lVert f \rVert_{\mathcal{H}} \sqrt{k(x, x) + k(y, y) - 2 k(x, y)} . $$
Do đó nếu $\lVert f_m - f \rVert_{\mathcal{H}} \to 0$ thì $f_m(x) \to f(x)$ tại mỗi $x$, và hội tụ đều trên mỗi tập mà trên đó $k(x, x)$ bị chặn.
:::

::: proof
Theo tính chất tái sinh và bất đẳng thức Cauchy-Schwarz (@thm:orth-cauchy-schwarz), $|f(x)| = |\langle f, k(\cdot, x) \rangle_{\mathcal{H}}| \le \lVert f \rVert_{\mathcal{H}} \lVert k(\cdot, x) \rVert_{\mathcal{H}}$, và $\lVert k(\cdot, x) \rVert_{\mathcal{H}}^2 = k(x, x)$. Tương tự, $f(x) - f(y) = \langle f, k(\cdot, x) - k(\cdot, y) \rangle_{\mathcal{H}}$, và bình phương chuẩn của $k(\cdot, x) - k(\cdot, y)$ là $k(x, x) + k(y, y) - 2 k(x, y)$. Khẳng định cuối cùng là cận thứ nhất áp dụng cho $f_m - f$.
:::

::: lean prop:krn-evaluation
:::

Với hạch Gauss, cận thứ hai có dạng $|f(x) - f(y)| \le \lVert f \rVert_{\mathcal{H}} \sqrt{2 - 2 k(x, y)}$. Một hàm có chuẩn nhỏ thay đổi ít giữa hai điểm có khoảng cách nhỏ hơn nhiều so với $\sigma$. Do đó một mức phạt trên chuẩn là một mức phạt trên độ gồ ghề ở thang $\sigma$, và @sec:krn-representer dùng nó theo cách đó.

## Mỗi hạch có không gian của nó

::: theorem thm:krn-moore-aronszajn (Moore và Aronszajn)
Cho $k$ là một hạch xác định dương trên $\mathcal{X}$. Có đúng một RKHS $\mathcal{H}_k$ gồm các hàm trên $\mathcal{X}$ có hạch tái sinh $k$. Bao tuyến tính $\mathcal{H}_0$ của các hàm $k(\cdot, x)$, $x \in \mathcal{X}$, trù mật trong $\mathcal{H}_k$.
:::

::: proof
*Một tích trong trên bao tuyến tính.* Với $f = \sum_i a_i k(\cdot, x_i)$ và $g = \sum_j b_j k(\cdot, y_j)$ trong $\mathcal{H}_0$, đặt
$$ \langle f, g \rangle_0 = \sum_i \sum_j a_i b_j \, k(x_i, y_j) = \sum_j b_j f(y_j) = \sum_i a_i g(x_i) . $$
Biểu thức ở giữa chỉ phụ thuộc vào $f$ qua các giá trị của nó, và biểu thức bên phải chỉ phụ thuộc vào $g$ qua các giá trị của nó. Vậy con số này không phụ thuộc vào cách viết $f$ và $g$ thành tổng. Nó song tuyến tính và đối xứng, $\langle f, f \rangle_0 = a^{\mathsf T} K a \ge 0$ theo @eq:krn-psd, và $\langle f, k(\cdot, x) \rangle_0 = f(x)$. Với mỗi số thực $t$, $0 \le \langle f + t g, f + t g \rangle_0$, một đa thức bậc hai theo $t$, nên biệt thức của nó cho $\langle f, g \rangle_0^2 \le \langle f, f \rangle_0 \langle g, g \rangle_0$. Với $g = k(\cdot, x)$, điều này cho $f(x)^2 \le \langle f, f \rangle_0 \, k(x, x)$. Vậy $\langle f, f \rangle_0 = 0$ buộc $f = 0$, và $\mathcal{H}_0$ là một không gian tích trong. Các cận của @prop:krn-evaluation đúng trong $\mathcal{H}_0$.

*Các dãy Cauchy hội tụ theo từng điểm.* Cho $(f_m)$ là một dãy Cauchy trong $\mathcal{H}_0$. Theo cận trên, $|f_m(x) - f_l(x)| \le \lVert f_m - f_l \rVert_0 \sqrt{k(x, x)}$, nên $(f_m(x))$ là một dãy Cauchy các số thực, có giới hạn $f(x)$. Ta khẳng định rằng nếu giới hạn theo từng điểm là $0$ thì $\lVert f_m \rVert_0 \to 0$. Các chuẩn bị chặn, chẳng hạn bởi $B$. Cho $\varepsilon > 0$, lấy $N$ sao cho $\lVert f_m - f_l \rVert_0 < \varepsilon$ với $m, l \ge N$. Cố định $m \ge N$ và viết $f_m = \sum_i a_i k(\cdot, x_i)$. Khi đó
$$ \lVert f_m \rVert_0^2 = \langle f_m, f_m - f_l \rangle_0 + \sum_i a_i f_l(x_i) \le B \varepsilon + \sum_i a_i f_l(x_i) , $$
và tổng cuối cùng tiến tới 0 khi $l \to \infty$. Vậy $\lVert f_m \rVert_0^2 \le B \varepsilon$ với mọi $m \ge N$.

*Bổ sung đầy đủ dưới dạng các hàm.* Cho $\widehat{\mathcal{H}}$ là bổ sung đầy đủ của không gian mêtric $\mathcal{H}_0$, tức là tập các lớp dãy Cauchy của nó (@thm:cmpl-completion-exists). Xét ánh xạ đưa lớp của $(f_m)$ tới giới hạn theo từng điểm $f$. Hai dãy trong cùng một lớp khác nhau một dãy có chuẩn tiến tới 0, nên theo cận trên chúng có cùng giới hạn. Hai dãy có cùng giới hạn khác nhau một dãy Cauchy có giới hạn 0, nên theo khẳng định trên chúng ở trong cùng một lớp. Vậy ánh xạ này được xác định tốt và là đơn ánh, và nó tuyến tính. Cho $\mathcal{H}_k$ là ảnh của nó, với $\langle f, g \rangle = \lim_m \langle f_m, g_m \rangle_0$. Giới hạn này tồn tại, vì theo Cauchy-Schwarz
$$ |\langle f_m, g_m \rangle_0 - \langle f_l, g_l \rangle_0| \le \lVert f_m - f_l \rVert_0 \lVert g_m \rVert_0 + \lVert f_l \rVert_0 \lVert g_m - g_l \rVert_0 . $$
Giới hạn không phụ thuộc vào các đại diện: nếu $(f'_m)$ ở trong lớp của $(f_m)$ thì $|\langle f_m - f'_m, g_m \rangle_0| \le \lVert f_m - f'_m \rVert_0 \lVert g_m \rVert_0 \to 0$, và tương tự cho $g$. Giới hạn này song tuyến tính, đối xứng và $\ge 0$, với $\lVert f \rVert = \lim_m \lVert f_m \rVert_0$, chính là khoảng cách của bổ sung đầy đủ. Nếu $\lVert f \rVert = 0$ thì lớp của $(f_m)$ là lớp của 0, nên $f = 0$ vì ánh xạ sang các hàm là đơn ánh. Vậy đây là một tích trong, $\mathcal{H}_k$ đầy đủ, và $\mathcal{H}_0$, ảnh của các dãy hằng, trù mật trong nó. Với $f$ là giới hạn của $(f_m)$, $\langle f, k(\cdot, x) \rangle = \lim_m \langle f_m, k(\cdot, x) \rangle_0 = \lim_m f_m(x) = f(x)$. Vậy $\mathcal{H}_k$ là một RKHS với hạch $k$.

*Tính duy nhất.* Cho $\mathcal{G}$ là một RKHS với hạch $k$. Nó chứa $\mathcal{H}_0$, với $\langle k(\cdot, x), k(\cdot, y) \rangle_{\mathcal{G}} = k(x, y)$, nên với tích trong $\langle \cdot, \cdot \rangle_0$. Một dãy Cauchy của $\mathcal{H}_0$ hội tụ trong $\mathcal{G}$, và theo @prop:krn-evaluation giới hạn của nó trong $\mathcal{G}$ là giới hạn theo từng điểm của nó. Vậy $\mathcal{G}$ chứa $\mathcal{H}_k$ với cùng tích trong, và $\mathcal{H}_k$ đóng trong $\mathcal{G}$ vì nó đầy đủ. Cho $g \in \mathcal{G}$, gọi $d$ là khoảng cách từ nó tới $\mathcal{H}_k$, và lấy $h_m \in \mathcal{H}_k$ với $\lVert g - h_m \rVert_{\mathcal{G}} \to d$. Đẳng thức hình bình hành cho
$$ \tfrac14 \lVert h_m - h_l \rVert^2 = \tfrac12 \lVert g - h_m \rVert^2 + \tfrac12 \lVert g - h_l \rVert^2 - \big\lVert g - \tfrac12 (h_m + h_l) \big\rVert^2 \le \tfrac12 \lVert g - h_m \rVert^2 + \tfrac12 \lVert g - h_l \rVert^2 - d^2 , $$
và vế phải tiến tới 0. Vậy $h_m$ hội tụ tới một $h \in \mathcal{H}_k$ nào đó với $\lVert g - h \rVert = d$. Với $u \in \mathcal{H}_k$ và $t$ thực, $\lVert g - h - t u \rVert^2 \ge d^2$, nên $\langle g - h, u \rangle_{\mathcal{G}} = 0$. Với $u = k(\cdot, x)$, điều này cho $(g - h)(x) = 0$ với mỗi $x$. Vậy $g = h \in \mathcal{H}_k$, và $\mathcal{G} = \mathcal{H}_k$.
:::

::: lean thm:krn-moore-aronszajn
:::

Định lý này trả lời câu hỏi của @sec:krn-opening. Một hàm $k$ là tích trong của một ánh xạ đặc trưng nào đó khi và chỉ khi nó là một hạch xác định dương, và $\varphi(x) = k(\cdot, x) \in \mathcal{H}_k$ là một ánh xạ đặc trưng cho nó.

## Định lý Mercer

Trên một khoảng compact, một hạch liên tục có một ánh xạ đặc trưng tạo từ các hàm riêng, giống như một ma trận Gram có một ánh xạ đặc trưng tạo từ các vectơ riêng theo định lý phổ.

::: theorem thm:krn-mercer (Mercer) {lean="none: Mathlib has no spectral theorem for a compact self-adjoint integral operator on L^2 with continuous eigenfunctions, on which the series of Mercer rests"}
Cho $k$ là một hạch xác định dương liên tục trên $[a, b]$, và đặt $T f(x) = \int_a^b k(x, y) f(y) \, dy$ với $f$ liên tục. Tồn tại các số $\mu_1 \ge \mu_2 \ge \dots \ge 0$ và các hàm liên tục $e_1, e_2, \dots$ với $T e_j = \mu_j e_j$, và $\int_a^b e_j e_l = 1$ nếu $j = l$ và $0$ nếu ngược lại, sao cho
$$ k(x, y) = \sum_j \mu_j \, e_j(x) \, e_j(y) , $$
trong đó chuỗi hội tụ tuyệt đối và đều trên $[a, b] \times [a, b]$.
:::

Mercer chứng minh định lý này năm 1909 [@mercer1909]. Nó cho ánh xạ đặc trưng $\varphi(x) = (\sqrt{\mu_j} \, e_j(x))_j$ vào không gian các dãy bình phương khả tổng. Ta không dùng nó về sau.

## Liên kết: không gian Hilbert {#sec:krn-link-n6 link=N6}

N6 gọi một không gian tích trong đầy đủ là một không gian Hilbert và chứng minh hai sự kiện về nó mà mục này đã dùng trong các trường hợp đặc biệt. Mỗi không gian con đóng có một phép chiếu trực giao, đó là lập luận bằng đẳng thức hình bình hành trong phần tính duy nhất ở trên. Và mỗi phiếm hàm tuyến tính liên tục $\ell$ có dạng $\ell(f) = \langle f, g \rangle$ với một $g$ duy nhất, theo định lý biểu diễn Riesz.

Với các sự kiện này có một định nghĩa ngắn hơn. Một RKHS là một không gian Hilbert gồm các hàm trên $\mathcal{X}$ trong đó mỗi phép lấy giá trị $f \mapsto f(x)$ là liên tục. Khi đó định lý Riesz cho hàm $k(\cdot, x)$ biểu diễn phép lấy giá trị tại $x$, và tính chất tái sinh là phương trình định nghĩa của nó. @prop:krn-evaluation là chiều ngược lại.

::: check chk:krn-rkhs
1. Trong không gian các hàm tuyến tính của hạch tuyến tính, hãy tìm $\lVert f \rVert_{\mathcal{H}}$ với $f(x) = 3 x_1 - 4 x_2$ trên $\mathbb{R}^2$, và kiểm tra @prop:krn-evaluation tại $x = (1, 1)$.
2. Cho $f = k(\cdot, x_1) - k(\cdot, x_2)$ với hạch Gauss độ rộng 1, tại $x_1 = 0$ và $x_2 = 1$ trên đường thẳng. Hãy tìm $\lVert f \rVert_{\mathcal{H}}^2$.
3. Vì sao mọi hàm trong RKHS của hạch Gauss đều phải bị chặn?
:::
