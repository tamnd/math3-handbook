---
title: "Các không gian chi tiết"
source: content/C6-signal-processing/07-wavelets/02-wvlt-mra.md
source_hash: "0dc21825"
translator: agent
reviewed_by: ""
---

Cho $V_j$ là không gian các hàm trong $L^2(\mathbb{R})$ là hằng trên mỗi khoảng $[k 2^{-j}, (k + 1) 2^{-j})$. Phép chiếu trực giao lên $V_j$ lấy giá trị trung bình trên các khoảng này. Khi $j$ tăng thêm $1$, không gian lớn lên, và bước từ $V_j$ đến $V_{j + 1}$ thêm vào các chi tiết của một tỉ lệ (@fig:wvlt-spaces). Mallat và Meyer nhận ra rằng chỉ vài tính chất của các không gian này là đủ cho một lý thuyết.

::: definition def:wvlt-mra (Giải tích đa phân giải) {lean="none: Mathlib has no dilation and translation operators on L^2 of the line as maps on the closed subspaces, so a multiresolution analysis has no short definition there"}
Một **giải tích đa phân giải** là một họ các không gian con đóng $V_j \subseteq L^2(\mathbb{R})$, $j \in \mathbb{Z}$, có bốn tính chất sau.

1. $V_j \subseteq V_{j + 1}$ với mọi $j$.
2. $f(x)$ thuộc $V_j$ khi và chỉ khi $f(2x)$ thuộc $V_{j + 1}$.
3. $\bigcap_j V_j = \{0\}$, và $\bigcup_j V_j$ trù mật trong $L^2(\mathbb{R})$.
4. Có một $\varphi \in V_0$ sao cho các hàm $\varphi(x - k)$, $k \in \mathbb{Z}$, là một cơ sở trực chuẩn của $V_0$.

Hàm $\varphi$ là một **hàm tỉ lệ** của họ.
:::

Theo tính chất 2, các hàm $\varphi_{j, k}$, $k \in \mathbb{Z}$, là một cơ sở trực chuẩn của $V_j$. Ta viết $P_j$ cho phép chiếu trực giao lên $V_j$.

::: figure fig:wvlt-spaces {fig=c6-wvlt-spaces width=0.95}
Một hàm trên $[0, 1]$ (nét mảnh) và các hình chiếu của nó lên $V_2$, $V_3$, $V_4$ và $V_5$ với hàm tỉ lệ Haar (nét đậm). Mỗi hình chiếu nhận các giá trị trung bình của hàm trên các khoảng có độ dài $2^{-j}$. Gần bước nhảy, sai số vẫn lớn trên một khoảng của mỗi tỉ lệ.
:::

::: example ex:wvlt-shannon-spaces (Hai họ)
1. Các hàm bậc thang ở trên, với $\varphi = \mathbf{1}_{[0, 1)}$. Đây là giải tích đa phân giải Haar.
2. Cho $V_j$ là không gian các $f \in L^2(\mathbb{R})$ có $\hat f(\xi) = 0$ với hầu hết $|\xi| > 2^{j - 1}$. Theo @thm:smpl-orthonormal, các hàm $\operatorname{sinc}(x - k)$ là một cơ sở trực chuẩn của $V_0$. Vậy $\varphi = \operatorname{sinc}$ là một hàm tỉ lệ, và đây là giải tích đa phân giải Shannon. Phép chiếu $P_j$ là bộ lọc lý tưởng đặt trước phép lấy mẫu ở tốc độ $2^j$.
:::

## Phương trình tinh chỉnh

Vì $\varphi \in V_0 \subseteq V_1$, hàm $\varphi$ là một tổ hợp của các hàm $\varphi_{1, n}(x) = \sqrt2 \, \varphi(2x - n)$ trong cơ sở của $V_1$. Vậy có một $h \in \ell^2(\mathbb{Z})$ với
$$ \varphi(x) = \sqrt2 \sum_{n \in \mathbb{Z}} h[n] \, \varphi(2x - n) , \qquad h[n] = \langle \varphi_{1, n}, \varphi \rangle . $$ {#eq:wvlt-refinement}
Đây là **phương trình tinh chỉnh**. Nó nói rằng $\varphi$ được ghép từ những bản sao nhỏ hơn của chính nó. Với Haar, $h[0] = h[1] = \frac{1}{\sqrt2}$, vì một hộp gồm hai nửa hộp. Dãy $h$ là một bộ lọc, và ta dùng đáp ứng tần số của nó với thừa số $\frac{1}{\sqrt2}$:
$$ m_0(\omega) = \frac{1}{\sqrt2} \, \hat h(\omega) = \frac{1}{\sqrt2} \sum_n h[n] \, e^{-in\omega} . $$ {#eq:wvlt-m0}
Biến đổi của $\varphi(2x - n)$ là $\frac12 e^{-i\pi n \xi} \hat\varphi(\frac\xi2)$ theo các quy tắc cho phép dời và phép đổi tỉ lệ (@prop:ftr-rules). Chúng cũng đúng trên $L^2(\mathbb{R})$, vì cả hai vế phụ thuộc liên tục vào $\varphi$ trong $L^2$, như với @eq:plch-rules. Vậy @eq:wvlt-refinement trở thành một tích:
$$ \hat\varphi(\xi) = m_0(\pi\xi) \, \hat\varphi\big( \tfrac\xi2 \big) . $$ {#eq:wvlt-refinement-hat}

::: proposition prop:wvlt-refinement (Các bản dời trực chuẩn) {lean="none: the orthonormal translates and the refinement equation need the periodization of the Fourier transform on L^2 and the dilation operator, which Mathlib does not have"}
Cho $\varphi \in L^2(\mathbb{R})$.

1. Các bản dời $\varphi(x - k)$, $k \in \mathbb{Z}$, là trực chuẩn khi và chỉ khi
$$ \sum_{k \in \mathbb{Z}} |\hat\varphi(\xi + k)|^2 = 1 \quad \text{với hầu hết } \xi . $$ {#eq:wvlt-orthonormal}
2. Nếu chúng trực chuẩn và $\varphi$ thỏa mãn @eq:wvlt-refinement với một $h \in \ell^2(\mathbb{Z})$, thì
$$ |m_0(\omega)|^2 + |m_0(\omega + \pi)|^2 = 1 \quad \text{với hầu hết } \omega . $$ {#eq:wvlt-cmf}
3. Nếu thêm nữa $\varphi \in L^1(\mathbb{R})$ và $|\hat\varphi(0)| = 1$, thì các bao tuyến tính đóng $V_j$ của các $\varphi_{j, k}$, $k \in \mathbb{Z}$, là một giải tích đa phân giải với hàm tỉ lệ $\varphi$.
:::

::: proof
*Phần 1.* Bản dời $\varphi(x - k)$ có biến đổi $e^{-2\pi i k \xi} \hat\varphi(\xi)$. Theo định lý Plancherel,
$$ \int_{\mathbb{R}} \overline{\varphi(x)} \, \varphi(x - k) \, dx = \int_{\mathbb{R}} |\hat\varphi(\xi)|^2 e^{-2\pi i k\xi} \, d\xi = \int_0^1 F(\xi) \, e^{-2\pi i k \xi} \, d\xi , \qquad F(\xi) = \sum_l |\hat\varphi(\xi + l)|^2 . $$
Hàm $F$ có chu kỳ $1$ và khả tích trên $[0, 1]$. Các bản dời là trực chuẩn khi và chỉ khi hệ số Fourier với chỉ số $k$ của $F$ là $1$ khi $k = 0$ và $0$ khi $k \ne 0$. Theo @thm:fser-uniqueness, điều này có nghĩa là $F = 1$ hầu khắp nơi.

*Phần 2.* Thay $2\xi$ vào $F$ và dùng @eq:wvlt-refinement-hat. Hàm $m_0$ có chu kỳ $2\pi$, nên các số hạng có $l$ chẵn có thừa số $|m_0(2\pi\xi)|^2$ và các số hạng có $l$ lẻ có thừa số $|m_0(2\pi\xi + \pi)|^2$:
$$ 1 = F(2\xi) = \sum_l \big| m_0(2\pi\xi + \pi l) \big|^2 \, \big| \hat\varphi\big( \xi + \tfrac l2 \big) \big|^2 = |m_0(2\pi\xi)|^2 F(\xi) + |m_0(2\pi\xi + \pi)|^2 F\big( \xi + \tfrac12 \big) . $$
Cả hai giá trị của $F$ ở bên phải đều là $1$.

*Phần 3.* Các hàm $\varphi_{j, k}$ là một cơ sở trực chuẩn của $V_j$, nên các tính chất 2 và 4 đúng. Theo @eq:wvlt-refinement, $\varphi_{j, k} = \sum_n h[n] \, \varphi_{j + 1, 2k + n}$, nên tính chất 1 đúng. Với tính chất 3, chỉ cần chứng tỏ rằng $P_j f \to f$ khi $j \to \infty$ và $P_j f \to 0$ khi $j \to -\infty$ với mọi $f$ trong một tập trù mật, vì $\lVert P_j \rVert \le 1$. Khi đó một hàm $f$ thuộc mọi $V_j$ có $f = P_j f \to 0$.

Trước hết cho $\hat f$ bị chặn với $\hat f(\xi) = 0$ khi $|\xi| > R$, và cho $2^j \ge 2R$. Theo định lý Plancherel,
$$ \langle \varphi_{j, k}, f \rangle = 2^{-j/2} \int_{|\xi| \le 2^{j - 1}} \overline{\hat\varphi(2^{-j} \xi)} \, \hat f(\xi) \, e^{2\pi i k 2^{-j} \xi} \, d\xi . $$
Đây là các hệ số Fourier của một hàm trên một khoảng có độ dài $2^j$. Vậy đẳng thức Parseval cho
$$ \lVert P_j f \rVert^2 = \sum_k |\langle \varphi_{j, k}, f \rangle|^2 = \int_{\mathbb{R}} |\hat\varphi(2^{-j} \xi)|^2 \, |\hat f(\xi)|^2 \, d\xi . $$ {#eq:wvlt-projection}
Ở đây $|\hat\varphi| \le 1$ theo phần 1, và $\hat\varphi$ liên tục với $|\hat\varphi(0)| = 1$. Theo định lý hội tụ bị trội, $\lVert P_j f \rVert^2 \to \lVert f \rVert^2$ khi $j \to \infty$, nên $\lVert f - P_j f \rVert^2 = \lVert f \rVert^2 - \lVert P_j f \rVert^2 \to 0$.

Bây giờ cho $f$ bằng $0$ ở ngoài $[-R, R]$, và cho $2^j R < \frac12$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \lVert P_j f \rVert^2 \le \lVert f \rVert^2 \sum_k \int_{-R}^R |\varphi_{j, k}(x)|^2 \, dx = \lVert f \rVert^2 \sum_k \int_{-2^j R}^{2^j R} |\varphi(y - k)|^2 \, dy . $$
Tổng này là tích phân của $|\varphi|^2$ trên các điểm có khoảng cách đến $\mathbb{Z}$ không quá $2^j R$. Nó tiến đến $0$ khi $j \to -\infty$, theo định lý hội tụ bị trội.
:::

Cả hai lớp hàm trong phần 3 đều trù mật trong $L^2(\mathbb{R})$. Phương trình @eq:wvlt-cmf là một điều kiện chỉ về bộ lọc. Các kỹ sư đã biết những bộ lọc như vậy trước khi có sóng con.

::: definition def:wvlt-conjugate-mirror (Bộ lọc gương liên hợp)
Một dãy $h \in \ell^2(\mathbb{Z})$ là một **bộ lọc gương liên hợp** nếu $m_0 = \frac{1}{\sqrt2} \hat h$ thỏa mãn @eq:wvlt-cmf.
:::

::: lean def:wvlt-conjugate-mirror
:::

Viết theo các hệ số của bộ lọc, @eq:wvlt-cmf nói rằng $h$ trực giao với các bản dời của nó theo những số chẵn:
$$ \sum_n \overline{h[n]} \, h[n + 2k] = \begin{cases} 1 & k = 0 , \\ 0 & k \ne 0 . \end{cases} $$ {#eq:wvlt-cmf-taps}
Thật vậy, vế trái là hệ số Fourier với chỉ số $2k$ của $|\hat h|^2$, sai khác dấu của chỉ số. Tổng $|\hat h(\omega)|^2 + |\hat h(\omega + \pi)|^2$ giữ đúng các hệ số có chỉ số chẵn và nhân đôi chúng.

Nếu $h$ là một bộ lọc gương liên hợp có hữu hạn hệ số và $\hat\varphi$ liên tục với $\hat\varphi(0) \ne 0$, thì @eq:wvlt-refinement-hat tại $\xi = 0$ cho
$$ m_0(0) = 1 , \qquad \sum_n h[n] = \sqrt2 , \qquad m_0(\pi) = 0 , $$ {#eq:wvlt-sum}
trong đó giá trị cuối đến từ @eq:wvlt-cmf. Vậy $h$ cho các tín hiệu chậm đi qua và chặn tần số $\pi$. Nó là một bộ lọc thông thấp.

::: example ex:wvlt-hat (Hàm mái nhà)
Cho $\varphi(x) = \max(0, 1 - |x - 1|)$, một mái nhà trên $[0, 2]$. Hình vẽ cho thấy nó được ghép từ ba mái nhà rộng bằng một nửa:
$$ \varphi(x) = \tfrac12 \varphi(2x) + \varphi(2x - 1) + \tfrac12 \varphi(2x - 2) , \qquad h = \tfrac{1}{2\sqrt2} \, (1, 2, 1) . $$
Vậy $\varphi$ thỏa mãn một phương trình tinh chỉnh, với $m_0(\omega) = \big( \frac{1 + e^{-i\omega}}{2} \big)^2$. Nhưng
$$ |m_0(\omega)|^2 + |m_0(\omega + \pi)|^2 = \cos^4 \tfrac\omega2 + \sin^4 \tfrac\omega2 = 1 - \tfrac12 \sin^2 \omega , $$
nên các bản dời không trực chuẩn. Thật vậy, $\lVert \varphi \rVert^2 = \frac23$ và $\int \varphi(x) \varphi(x - 1) \, dx = \frac16$. Tổng $F(\xi) = \frac23 + \frac13 \cos 2\pi\xi$ nằm giữa $\frac13$ và $1$. Theo phần 1, hàm có biến đổi $\hat\varphi/\sqrt F$ có các bản dời trực chuẩn, nhưng không có khoảng bị chặn nào mà ở ngoài nó hàm này bằng $0$.
:::

::: check chk:wvlt-mra
1. Trong họ Haar, $\mathbf{1}_{[1/4, 1)}$ thuộc $V_j$ với những $j$ nào?
2. $m_0$ và $h$ của hàm tỉ lệ $\operatorname{sinc}$ là gì?
3. $h = (\frac12, \frac12, \frac12, -\frac12)$ có phải là một bộ lọc gương liên hợp không? Có đúng là $\sum_n h[n] = \sqrt2$ không?
:::
