---
title: Ánh xạ trực giao của vectơ chuẩn
source: content/P2-statistics/02-sampling-laws/03-sdist-orthogonal.md
source_hash: "846a5a17"
translator: agent
reviewed_by: ""
---

Mật độ của một vectơ chuẩn tắc $\mathbf{Z}$ trong $\mathbb{R}^n$ là
$$ \prod_{i=1}^n \frac{1}{\sqrt{2\pi}} e^{-z_i^2/2} = (2\pi)^{-n/2} e^{-\lVert \mathbf{z} \rVert^2 / 2} . $$
Nó chỉ phụ thuộc vào điểm $\mathbf{z}$ qua độ dài của điểm đó. Vậy phân phối không có hướng ưu tiên: một phép quay không gian không làm nó thay đổi. Mục này biến nhận xét đó thành một công cụ. Trong tọa độ của một cơ sở trực chuẩn bất kỳ, một vectơ chuẩn tắc vẫn có các tọa độ chuẩn tắc độc lập. Đây là sự kiện nằm sau mọi kết quả của hai mục tiếp theo.

## Phép quay giữ nguyên phân phối chuẩn tắc

::: proposition prop:sdist-orthogonal-invariance (Tính bất biến trực giao)
Cho $\mathbf{Z}$ là một vectơ chuẩn tắc trong $\mathbb{R}^n$ và cho $Q$ là một ma trận trực giao cỡ $n \times n$. Khi đó $Q\mathbf{Z}$ là một vectơ chuẩn tắc. Tổng quát hơn, nếu $\mathbf{X} \sim \mathcal{N}_n(\boldsymbol{\mu}, \sigma^2 I)$ thì $Q\mathbf{X} \sim \mathcal{N}_n(Q\boldsymbol{\mu}, \sigma^2 I)$.
:::

::: proof
Theo @thm:sdist-mvn-affine, $Q\mathbf{X}$ có phân phối chuẩn với kỳ vọng $Q\boldsymbol{\mu}$ và ma trận hiệp phương sai $Q(\sigma^2 I)Q^{\mathsf T} = \sigma^2 QQ^{\mathsf T} = \sigma^2 I$, vì $Q$ trực giao (@def:orthogonal-matrix). Khẳng định thứ nhất là trường hợp $\boldsymbol{\mu} = \mathbf{0}$, $\sigma = 1$.
:::

@fig:sdist-rotation minh họa mệnh đề trên một đám mây điểm. Mệnh đề cần một ma trận hiệp phương sai có dạng $\sigma^2 I$. Với một $\Sigma$ khác, ma trận hiệp phương sai $Q\Sigma Q^{\mathsf T}$ của $Q\mathbf{X}$ nói chung không bằng $\Sigma$, và một phép quay làm xoay các trục của các ellipse ở @fig:sdist-mvn-contours.

::: figure fig:sdist-rotation {fig=p2-sdist-rotation width=1}
Bên trái: 1500 lần rút một vectơ chuẩn tắc $\mathbf{Z}$ trong mặt phẳng, với ba điểm được đánh dấu. Bên phải: cũng các lần rút đó sau phép quay $Q$ một góc $50^\circ$, với ba điểm đánh dấu di chuyển dọc theo các cung tròn. Hai đám mây có cùng phân phối. Với mỗi đám mây, các phương sai mẫu của hai tọa độ và hệ số tương quan mẫu của chúng lệch khỏi 1, 1 và 0 không quá 0.04.
:::

Cho $\mathbf{u}_1, \ldots, \mathbf{u}_n$ là một cơ sở trực chuẩn của $\mathbb{R}^n$ (@def:orthonormal). Các tọa độ của $\mathbf{Z}$ trong cơ sở này là các số $\mathbf{u}_i^{\mathsf T}\mathbf{Z}$, và chúng là các thành phần của $Q\mathbf{Z}$, trong đó $Q$ là ma trận có các hàng $\mathbf{u}_i^{\mathsf T}$. Ma trận $Q$ này trực giao, nên mệnh đề cho:

$$ \text{các tọa độ } \mathbf{u}_1^{\mathsf T}\mathbf{Z}, \ldots, \mathbf{u}_n^{\mathsf T}\mathbf{Z} \text{ độc lập và có phân phối } \mathcal{N}(0, 1) . $$ {#eq:sdist-coordinates}

::: example ex:sdist-sum-difference (Tổng và hiệu của hai lần đo)
Sara đo một độ dài hai lần. Hai số đọc $X_1$ và $X_2$ của Sara độc lập và có phân phối $\mathcal{N}(\mu, \sigma^2)$. Lấy cơ sở trực chuẩn $\mathbf{u}_1 = \frac{1}{\sqrt 2}(1, 1)^{\mathsf T}$, $\mathbf{u}_2 = \frac{1}{\sqrt 2}(1, -1)^{\mathsf T}$, tức các trục quay đi $45^\circ$ và một trục bị đảo chiều. Theo @prop:sdist-orthogonal-invariance, hai tọa độ
$$ \frac{X_1 + X_2}{\sqrt 2} \sim \mathcal{N}(\sqrt 2 \, \mu, \sigma^2) , \qquad \frac{X_1 - X_2}{\sqrt 2} \sim \mathcal{N}(0, \sigma^2) $$
là độc lập. Vậy trung bình $\overline{X} = \frac{X_1 + X_2}{2}$ độc lập với $X_1 - X_2$, do đó độc lập với $S^2 = \frac{(X_1 - X_2)^2}{2}$, và $\frac{S^2}{\sigma^2}$ là bình phương của một biến chuẩn tắc. Đây là trường hợp $n = 2$ của @sec:sdist-normal-sample.
:::

## Phép chiếu lên các không gian con trực giao

Các tọa độ của @eq:sdist-coordinates có thể được gộp thành nhóm. Cho $L_1, \ldots, L_m$ là các không gian con của $\mathbb{R}^n$ trực giao từng đôi và cùng nhau sinh ra $\mathbb{R}^n$, để $\mathbb{R}^n = L_1 \oplus \cdots \oplus L_m$. Cho $P_j$ là ma trận chiếu lên $L_j$ (@prop:orth-projection-matrix). Nó đối xứng với $P_j^2 = P_j$, và $P_iP_j = 0$ khi $i \ne j$, vì ảnh của $P_j$ trực giao với $L_i$. Một vectơ tách thành $\mathbf{z} = P_1\mathbf{z} + \cdots + P_m\mathbf{z}$, với các phần trực giao nhau.

::: corollary cor:sdist-independent-projections (Hình chiếu lên các không gian con trực giao thì độc lập)
Cho $\mathbf{Z}$ là một vectơ chuẩn tắc trong $\mathbb{R}^n$ và cho $P_1, \ldots, P_m$ là các ma trận chiếu lên các không gian con trực giao từng đôi $L_1, \ldots, L_m$. Khi đó các vectơ $P_1\mathbf{Z}, \ldots, P_m\mathbf{Z}$ độc lập, và $P_j\mathbf{Z} \sim \mathcal{N}_n(\mathbf{0}, P_j)$.
:::

::: proof
Xếp chồng các vectơ thành một vectơ $B\mathbf{Z}$ có độ dài $mn$, trong đó $B$ là ma trận cỡ $mn \times n$ gồm các khối $P_1, \ldots, P_m$ đặt chồng lên nhau. Theo @thm:sdist-mvn-affine, $B\mathbf{Z}$ có phân phối chuẩn với ma trận hiệp phương sai $BB^{\mathsf T}$, có khối $(i, j)$ là $P_iP_j^{\mathsf T} = P_iP_j$. Với $i \ne j$, khối này bằng 0, nên các khối $P_j\mathbf{Z}$ độc lập theo @thm:sdist-mvn-independence. Khối $(j, j)$ là $P_j^2 = P_j$.
:::

Với dữ liệu chuẩn, các phần không tương quan của dữ liệu mang thông tin độc lập. Với một mẫu có kỳ vọng $\mu\mathbf{1}$, hình chiếu lên đường thẳng của $\mathbf{1} = (1, \ldots, 1)^{\mathsf T}$ chứa $\overline{X}$, và hình chiếu lên phần bù trực giao của nó chứa các độ lệch $X_i - \overline{X}$. @sec:sdist-normal-sample dùng đúng cách tách này.

## Ma trận Helmert

Một cơ sở trực chuẩn bắt đầu bằng hướng của $\mathbf{1}$ làm cho cách tách trở nên cụ thể. Friedrich Robert Helmert, một nhà trắc địa, đã dùng cơ sở sau đây vào năm 1876 để tìm phân phối của phương sai mẫu của các sai số chuẩn [@helmert1876; @miller2026h].

::: definition def:sdist-helmert-matrix (Ma trận Helmert)
**Ma trận Helmert** cấp $n \ge 2$ là ma trận $H$ cỡ $n \times n$ có hàng thứ nhất là $\frac{1}{\sqrt n}(1, 1, \ldots, 1)$ và, với $k = 1, \ldots, n - 1$, hàng thứ $k + 1$ là
$$ \mathbf{h}_{k+1}^{\mathsf T} = \frac{1}{\sqrt{k(k + 1)}} (\underbrace{1, \ldots, 1}_{k}, -k, 0, \ldots, 0) . $$
:::

Ma trận này trực giao. Hàng thứ $k + 1$ có bình phương độ dài $\frac{k + k^2}{k(k + 1)} = 1$, và các phần tử của nó có tổng 0, nên nó trực giao với hàng thứ nhất. Với $k < l$, hàng thứ $l + 1$ không đổi trên $k + 1$ vị trí đầu, là nơi chứa các phần tử khác không của hàng thứ $k + 1$, nên hai hàng trực giao. Với $n = 4$:
$$ H = \begin{pmatrix} \frac12 & \frac12 & \frac12 & \frac12 \\ \frac{1}{\sqrt 2} & -\frac{1}{\sqrt 2} & 0 & 0 \\ \frac{1}{\sqrt 6} & \frac{1}{\sqrt 6} & -\frac{2}{\sqrt 6} & 0 \\ \frac{1}{\sqrt{12}} & \frac{1}{\sqrt{12}} & \frac{1}{\sqrt{12}} & -\frac{3}{\sqrt{12}} \end{pmatrix} . $$

Cho $\mathbf{Y} = H\mathbf{x}$ với một vectơ dữ liệu $\mathbf{x}$. Tọa độ thứ nhất là $Y_1 = \frac{1}{\sqrt n}\sum_i x_i = \sqrt n \, \overline{x}$. Tọa độ $Y_{k+1}$ so sánh $x_{k+1}$ với trung bình của $x_1, \ldots, x_k$: nó là một bội của $\overline{x}_k - x_{k+1}$. Một ma trận trực giao giữ nguyên độ dài (@prop:orthogonal-matrix), nên $\sum_i Y_i^2 = \sum_i x_i^2$, và
$$ Y_2^2 + \cdots + Y_n^2 = \sum_{i=1}^n x_i^2 - n\overline{x}^2 = \sum_{i=1}^n (x_i - \overline{x})^2 . $$ {#eq:sdist-helmert-split}
Tổng bình phương các độ lệch là một tổng của $n - 1$ bình phương các tọa độ không chứa $\overline{x}$. @fig:sdist-helmert cho thấy hình học của trường hợp $n = 3$.

::: figure fig:sdist-helmert {fig=p2-sdist-helmert width=0.8}
Vectơ dữ liệu $\mathbf{x} = (1, 2, 6)^{\mathsf T}$ trong $\mathbb{R}^3$, hình chiếu $\overline{x}\mathbf{1} = (3, 3, 3)^{\mathsf T}$ của nó lên đường thẳng của $\mathbf{1}$, và phần dư $\mathbf{x} - \overline{x}\mathbf{1} = (-2, -1, 3)^{\mathsf T}$, trực giao với $\mathbf{1}$. Các bình phương độ dài là $41 = 27 + 14$, và $14$ là tổng bình phương các độ lệch, $2S^2$. Phần dư nằm trong mặt phẳng $x_1 + x_2 + x_3 = 0$, được vẽ thành một đĩa nhạt.
:::

Áp dụng $H$ cho một mẫu chuẩn $\mathbf{X} \sim \mathcal{N}_n(\mu\mathbf{1}, \sigma^2 I)$. Theo @prop:sdist-orthogonal-invariance, $\mathbf{Y} = H\mathbf{X} \sim \mathcal{N}_n(H\mu\mathbf{1}, \sigma^2 I)$. Các hàng $2, \ldots, n$ của $H$ trực giao với $\mathbf{1}$, nên $H\mathbf{1} = \sqrt n \, \mathbf{e}_1$. Do đó $Y_1, \ldots, Y_n$ độc lập, $Y_1 \sim \mathcal{N}(\sqrt n \, \mu, \sigma^2)$, và $Y_2, \ldots, Y_n$ có phân phối $\mathcal{N}(0, \sigma^2)$. Cùng với @eq:sdist-helmert-split, đây là chứng minh của Helmert cho @sec:sdist-normal-sample (@exr:sdist-normal-sample-helmert).

::: check chk:sdist-orthogonal
1. Cho $Z_1, Z_2$ là các biến chuẩn tắc độc lập. Tìm phân phối của $(0.6Z_1 + 0.8Z_2, \, 0.8Z_1 - 0.6Z_2)$.
2. Tính $H\mathbf{x}$ với ma trận Helmert cấp 4 và $\mathbf{x} = (2, 4, 4, 6)^{\mathsf T}$, và kiểm tra @eq:sdist-helmert-split.
3. Cho $\mathbf{X} \sim \mathcal{N}_2(\mathbf{0}, \Sigma)$ với $\Sigma$ chéo có các phần tử 1 và 4. Với phép quay $Q$ một góc $90^\circ$, phân phối của $Q\mathbf{X}$ có giống phân phối của $\mathbf{X}$ không?
:::
