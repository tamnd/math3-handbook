---
title: "Thời gian dài: Wiener và RAGE"
source: content/N12-spectral-theory/05-stone-theorem/06-ston-rage.md
source_hash: "4696d05c"
translator: agent
reviewed_by: ""
---

Loại phổ của một vectơ quyết định nó chuyển động ra sao khi thời gian dài. Cho $A$ tự liên hợp, với các không gian con phổ $\mathcal{H}_{pp}$, $\mathcal{H}_{ac}$ và $\mathcal{H}_{sc}$ của @thm:spbd-spectral-subspaces, định nghĩa này chuyển nguyên văn sang $A$ không bị chặn. Cho $\mathcal{H}_c = \mathcal{H}_{ac} \oplus \mathcal{H}_{sc} = \mathcal{H}_{pp}^\perp$ là không gian con liên tục, sao cho $x \in \mathcal{H}_c$ đúng khi $\mu_x$ không có nguyên tử. Tất cả các không gian con này rút gọn $A$, nên $e^{-itA}$ biến mỗi không gian vào chính nó. Biên độ quay về của $x$ là
$$ \langle x, e^{-itA} x \rangle = \int e^{-it\lambda} \, d\mu_x(\lambda) , $$ {#eq:ston-return}
tức là biến đổi Fourier của $\mu_x$, theo @eq:spub-unbounded-norm và đẳng thức phân cực. Với một vectơ riêng, môđun của nó là hằng; với hàm Gauss chuẩn hóa của @ex:ston-free-gaussian, môđun đó là $|1 + 2\pi i t|^{-1/2} \to 0$. Định lý Wiener lấy trung bình theo thời gian.

::: theorem thm:ston-wiener (Định lý Wiener về các nguyên tử)
Cho $A$ tự liên hợp và $x \in \mathcal{H}$. Khi đó
$$ \lim_{T \to \infty} \frac1T \int_0^T |\langle x, e^{-itA} x \rangle|^2 \, dt = \sum_{\lambda \in \mathbb{R}} \mu_x(\{ \lambda \})^2 . $$ {#eq:ston-wiener}
Nói riêng, $x \in \mathcal{H}_c$ khi và chỉ khi trung bình theo thời gian dần tới $0$.
:::

Đây là **định lý Wiener về các nguyên tử**: phép biến đổi Fourier tìm ra các nguyên tử.

::: proof
Viết $\mu = \mu_x$, một độ đo hữu hạn. Khi đó
$$ |\langle x, e^{-itA} x \rangle|^2 = \int e^{-it\lambda} \, d\mu(\lambda) \int e^{it\lambda'} \, d\mu(\lambda') = \iint e^{-it(\lambda - \lambda')} \, d\mu(\lambda) \, d\mu(\lambda') . $$
Hàm dưới dấu tích phân bị chặn và liên tục, và $\mu \times \mu$ hữu hạn, nên định lý Fubini (@thm:fub-fubini) trên $[0, T] \times \mathbb{R}^2$ cho
$$ \frac1T \int_0^T |\langle x, e^{-itA} x \rangle|^2 \, dt = \iint k_T(\lambda - \lambda') \, d\mu(\lambda) \, d\mu(\lambda') , \qquad k_T(u) = \frac1T \int_0^T e^{-itu} \, dt . $$
Ta có $|k_T| \le 1$, $k_T(0) = 1$, và với $u \ne 0$, $k_T(u) = (1 - e^{-iTu})/(iTu)$, nên $|k_T(u)| \le 2/(T|u|) \to 0$. Theo định lý hội tụ bị trội (@thm:mct-dominated), tích phân dần tới $(\mu \times \mu)(\Delta)$, trong đó $\Delta = \{ \lambda = \lambda' \}$ là đường chéo. Theo định lý Tonelli (@thm:fub-tonelli), $(\mu \times \mu)(\Delta) = \int \mu(\{ \lambda' \}) \, d\mu(\lambda')$. Hàm $\mu(\{ \lambda' \})$ triệt tiêu ngoài tập đếm được các nguyên tử, nên tích phân bằng $\sum_\lambda \mu(\{ \lambda \})^2$. Tổng này triệt tiêu đúng khi $\mu_x$ không có nguyên tử.
:::

Trên $\mathcal{H}_{ac}$ còn đúng nhiều hơn.

::: proposition prop:ston-ac-decay (Sự tắt dần trên không gian con liên tục tuyệt đối)
Cho $x \in \mathcal{H}_{ac}$ và $y \in \mathcal{H}$. Khi đó $\langle y, e^{-itA} x \rangle \to 0$ khi $|t| \to \infty$.
:::

Chứng minh, bằng định lý Radon-Nikodym (@thm:radn-radon-nikodym) và bổ đề Riemann-Lebesgue (@thm:ftr-riemann-lebesgue), là @exr:ston-ac-decay. Trên $\mathcal{H}_{sc}$ điều này có thể sai, như với độ đo Cantor.

::: example ex:ston-oscillator-returns (Dao động tử quay về)
Cho $\bar H$ là dao động tử của @prop:spub-oscillator, với các trị riêng $2\pi(2n + 1)$ và các hàm Hermite $e_n$, và cho $x = (e_0 + e_1)/\sqrt2$. Khi đó $\mu_x = \frac12 \delta_{2\pi} + \frac12 \delta_{6\pi}$ và
$$ |\langle x, e^{-it\bar H} x \rangle|^2 = \frac14 |e^{-2\pi i t} + e^{-6\pi i t}|^2 = \frac14 |1 + e^{-4\pi i t}|^2 = \cos^2(2\pi t) . $$
Trung bình theo thời gian của nó dần tới $\frac14 + \frac14$, và nó quay về $1$ tại mọi $t \in \frac12 \mathbb{Z}$. @fig:ston-wiener so sánh ba trường hợp.
:::

::: figure fig:ston-wiener {fig=n12-ston-wiener width=0.95}
(a) $|\langle x, e^{-itA} x \rangle|^2$ với vectơ dao động tử của @ex:ston-oscillator-returns và với hàm Gauss chuẩn hóa dưới $-d^2/dx^2$. (b) Các trung bình theo thời gian của chúng, dần tới $\frac12$ và $0$, và trung bình của vectơ hỗn hợp $\frac12(e_0 + e_1) \oplus 2^{-1/4} e^{-\pi x^2}$ dưới $\bar H \oplus (-d^2/dx^2)$ trên $L^2(\mathbb{R}) \oplus L^2(\mathbb{R})$, dần tới $\frac18$.
:::

## Định lý RAGE

Với các toán tử Hamilton thông thường, $\chi_R (1 + H)^{-1}$ compact, với $\chi_R$ là hàm chỉ thị của hình cầu bán kính $R$. Khi đó định lý RAGE, áp dụng trên $D(H)$ và mở rộng nhờ tính trù mật, nói rằng một trạng thái trong $\mathcal{H}_c$ rời khỏi mọi hình cầu theo nghĩa trung bình theo thời gian, còn một trạng thái trong $\mathcal{H}_{pp}$ ở lại trong một tập compact.

::: theorem thm:ston-rage (Định lý RAGE)
Cho $A$ tự liên hợp và $K$ compact.

1. Với $x \in \mathcal{H}_c$,
$$ \lim_{T \to \infty} \frac1T \int_0^T \lVert K e^{-itA} x \rVert^2 \, dt = 0 . $$ {#eq:ston-rage}
2. Với $x \in \mathcal{H}_{pp}$, quỹ đạo $\{ e^{-itA} x : t \in \mathbb{R} \}$ có bao đóng compact.
:::

Tên **định lý RAGE** lấy từ Ruelle, Amrein, Georgescu và Enss.

::: proof
*Phần 1.* Cho $U(t) = e^{-itA}$ và cho $P_c$ là phép chiếu lên $\mathcal{H}_c$. Cho $y \in \mathcal{H}$. Vì $U(t) x \in \mathcal{H}_c$, đẳng thức phân cực $\langle w, B v \rangle = \frac14 \sum_{k = 0}^{3} i^k \langle v + i^k w, B (v + i^k w) \rangle$ với $w = P_c y$ và $v = x$ cho
$$ |\langle y, U(t) x \rangle|^2 \le \frac14 \sum_{k = 0}^3 |\langle v_k, U(t) v_k \rangle|^2 , \qquad v_k = x + i^k P_c y \in \mathcal{H}_c . $$
Theo @thm:ston-wiener, mỗi số hạng có trung bình theo thời gian dần tới $0$. Đây là @eq:ston-rage với $K = \langle y, \cdot \rangle z$ có hạng một, và do đó với $K = \sum_{j=1}^m \langle y_j, \cdot \rangle z_j$ có hạng hữu hạn, vì $\lVert K v \rVert^2 \le m \sum_j |\langle y_j, v \rangle|^2 \lVert z_j \rVert^2$. Với một toán tử compact $K$, @prop:fred-finite-rank-limit cho một toán tử hạng hữu hạn $F$ với $\lVert K - F \rVert \le \varepsilon$, và $\lVert K v \rVert^2 \le 2 \lVert F v \rVert^2 + 2 \varepsilon^2 \lVert v \rVert^2$ chặn giới hạn trên bởi $2 \varepsilon^2 \lVert x \rVert^2$.

*Phần 2* là @exr:ston-rage-pp.
:::

Với $H = -d^2/dx^2$, $\chi_R (1 + H)^{-1}$ có nhân $\frac12 \chi_R(x) e^{-|x - y|}$, có bình phương với tích phân $\frac R2$, nên nó compact (@prop:cst-hs-compact).

::: example ex:ston-sech-well (Một giếng thế có một trạng thái liên kết)
Cho $H_V = H + V$ trên $L^2(\mathbb{R})$, với $H = -\frac{d^2}{dx^2}$ và $V = -2 \operatorname{sech}^2 x$. Thế này bị chặn và thực, nên $H_V$ tự liên hợp trên $H^2(\mathbb{R})$: theo phần 3 của @prop:sadj-sum-product, $(H + V)^* = H^* + V = H + V$. Vì $\operatorname{sech}'' = \operatorname{sech} - 2 \operatorname{sech}^3$, hàm $\psi = \operatorname{sech}(x)/\sqrt2$, có chuẩn $1$, thỏa mãn $H_V \psi = -\psi$. Ta lấy hai sự kiện từ Chương 12, ở đó $H$ được gọi là $H_0$ và $H_V$ được gọi là $H$: $\mathcal{H}_{pp}$ được sinh bởi $\psi$ (@prop:scat-sech-bound-state), và $\mathcal{H}_c = \mathcal{H}_{ac}$ (@thm:scat-agmon-kato-kuroda).

Quỹ đạo $e^{it} \psi$ giữ khối lượng $\tanh R$ trong $[-R, R]$. Với $x \in \mathcal{H}_c$, khối lượng $\lVert \chi_R e^{-itH_V} x \rVert^2$ dần tới $0$ theo nghĩa trung bình theo thời gian: $\chi_R (H_V + 3)^{-1} = \chi_R (H + 3)^{-1} (I - V (H_V + 3)^{-1})$ compact như trên, và với $x \in D(H_V) \cap \mathcal{H}_c$, một tập trù mật, $\chi_R e^{-itH_V} x = \chi_R (H_V + 3)^{-1} e^{-itH_V} (H_V + 3) x$, nên @thm:ston-rage áp dụng được. Vì $\lVert \chi_R e^{-itH_V} (x - x') \rVert \le \lVert x - x' \rVert$, xấp xỉ đều chuyển giới hạn sang mọi $x \in \mathcal{H}_c$. @fig:ston-rage cho thấy cả hai loại trạng thái.
:::

::: figure fig:ston-rage {fig=n12-ston-rage width=0.95}
(a) Mật độ của bó sóng $e^{-x^2/2 + 2ix}$, sau khi bỏ thành phần theo $\psi$ và chuẩn hóa, tại $t = 0$, $2$ và $4$, và một phần tư của thế (nét đứt). (b) Khối lượng trong $[-5, 5]$ với $\psi$ và với bó sóng, tính bằng phương pháp tách bước của @sec:ston-computing.
:::

::: check chk:ston-rage
1. Cho $x = \frac{1}{\sqrt3}(e_0 + e_1 + e_2)$ với dao động tử của @ex:ston-oscillator-returns. Tìm giới hạn của trung bình theo thời gian trong @eq:ston-wiener.
2. Chứng minh rằng @eq:ston-rage sai với $K = I$ và mọi $x \ne 0$, và giải thích vì sao điều này không mâu thuẫn với @thm:ston-rage.
:::
