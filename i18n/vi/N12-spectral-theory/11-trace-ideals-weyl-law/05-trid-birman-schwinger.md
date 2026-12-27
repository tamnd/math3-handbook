---
title: "Nguyên lý Birman-Schwinger"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/05-trid-birman-schwinger.md
source_hash: "5c67948f"
translator: agent
reviewed_by: ""
---

Toán tử $-\Delta + V$ có bao nhiêu trạng thái liên kết trong $\mathbb{R}^3$? Các hàm thử cho các cận dưới. Ở đây ta tìm một cận trên.

Cho $V \le 0$ thuộc $L^1(\mathbb{R}^3) \cap L^\infty(\mathbb{R}^3)$, đặt $W = |V|^{1/2}$, và cho $H = -\Delta + V$ trên $H^2(\mathbb{R}^3)$. Theo @thm:essp-schrodinger, $H$ tự liên hợp và phổ âm của nó gồm các trị riêng có bội hữu hạn. Dạng của nó là $q(u) = \lVert \nabla u \rVert^2 - \lVert W u \rVert^2$ trên $H^1(\mathbb{R}^3)$. Với $E > 0$, $R_E = (-\Delta + E)^{-1}$ là phép lấy tích chập với $e^{-\sqrt E |x|} / (4\pi |x|)$ (@prop:tdis-helmholtz). Toán tử Birman-Schwinger là
$$ K_E = W R_E W , \qquad k_E(x, y) = W(x) \, \frac{e^{-\sqrt E |x - y|}}{4\pi |x - y|} \, W(y) . $$ {#eq:trid-bs-kernel}
Đặt $\lVert V \rVert_R^2 = \int\!\!\int |V(x)| |V(y)| \, |x - y|^{-2} \, dx \, dy$. Đại lượng này hữu hạn: phần ứng với $|x - y| \ge 1$ không quá $\lVert V \rVert_1^2$, và phần ứng với $|x - y| < 1$ không quá $4\pi \lVert V \rVert_\infty \lVert V \rVert_1$. Vậy $k_E \in L^2$, và như trong chứng minh của @prop:trid-kss-two, $K_E \ge 0$ là một toán tử Hilbert-Schmidt với
$$ \lVert K_E \rVert_{\mathcal{S}_2}^2 = \frac{1}{16\pi^2} \int\!\!\int \frac{|V(x)| |V(y)|}{|x - y|^2} \, e^{-2\sqrt E |x - y|} \, dx \, dy \le \frac{\lVert V \rVert_R^2}{16\pi^2} . $$ {#eq:trid-bs-hs}

::: theorem thm:trid-birman-schwinger (Nguyên lý Birman-Schwinger)
Cho $V$ như trên và $E > 0$.

1. Số $-E$ là một trị riêng của $H$ có bội $m$ khi và chỉ khi $1$ là một trị riêng của $K_E$ có bội $m$.
2. Số $N(-E, H)$ các trị riêng của $H$ nhỏ hơn $-E$ bằng số các trị riêng của $K_E$ lớn hơn $1$, cả hai đều kể cả bội.
:::

::: proof
*Phần 1.* Nếu $Hu = -Eu$ với $u \in H^2$ thì $(-\Delta + E) u = W^2 u$, nên $u = R_E W \varphi$ với $\varphi = W u$, và $K_E \varphi = W u = \varphi$. Đảo lại, nếu $K_E \varphi = \varphi$, đặt $u = R_E W \varphi \in H^2$. Khi đó $W u = \varphi$, nên $(-\Delta + E) u = W \varphi = W^2 u$ và $Hu = -Eu$. Các ánh xạ $u \mapsto Wu$ và $\varphi \mapsto R_E W \varphi$ là các song ánh ngược nhau giữa hai không gian riêng.

*Phần 2.* Đặt $X = W R_E^{1/2}$, một toán tử bị chặn với $X X^* = K_E$. Vì $\lVert X^* \varphi \rVert^2 = \langle \varphi, K_E \varphi \rangle$ và $K_E$ compact nên $X^*$ compact, do đó $X$ và $X^* X$ cũng compact. Với $\mu \ne 0$, $X$ đưa đơn ánh không gian riêng của $X^* X$ ứng với $\mu$ vào không gian riêng của $X X^*$, và $X^*$ đưa ngược lại, nên $X^* X$ và $K_E$ có cùng các trị riêng lớn hơn $1$. Bây giờ $R_E^{1/2}$ đưa $L^2$ lên $H^1$, và với $u = R_E^{1/2} w$, định lý Plancherel cho $\lVert \nabla u \rVert^2 + E \lVert u \rVert^2 = \lVert w \rVert^2$. Vậy $q(u) + E \lVert u \rVert^2 = \lVert w \rVert^2 - \langle w, X^* X w \rangle$. Theo @lem:mmax-glazman, $N(-E, H)$ là số chiều lớn nhất của một không gian con của $H^1$ mà trên đó vế trái âm. Vậy nó là số chiều lớn nhất của một không gian con của $L^2$ mà trên đó $\langle w, X^* X w \rangle > \lVert w \rVert^2$. Theo cùng bổ đề ấy áp dụng cho $-X^* X$, số này là số các trị riêng của $X^* X$ lớn hơn $1$.
:::

Đây là **nguyên lý Birman-Schwinger** [@birman1961; @schwinger1961]. Các trị riêng của $K_E$ giảm theo $E$, và mỗi lần một trị riêng cắt mức $1$ tại $E$ cho trị riêng $-E$ của $H$ (@fig:trid-birman-schwinger).

::: figure fig:trid-birman-schwinger {fig=n12-trid-birman-schwinger width=0.95}
Giếng $V = -12 \cdot \mathbf{1}_{|x| < 1}$ trong $\mathbb{R}^3$. (a) Hai trị riêng xuyên tâm lớn nhất của $K_E$ (nét liền) và trị riêng lớn nhất ứng với mômen động lượng $1$ (nét đứt, bội $3$) theo $E$. (b) Cũng các đường ấy theo $\log_{10} E$. Các đường cắt mức $1$ tại $E = 6.32$ và $E = 1.12$, nên $H$ có bốn trị riêng âm kể cả bội, so với cận $36$ của @ex:trid-square-well.
:::

::: corollary cor:trid-bs-bound (Cận Birman-Schwinger)
Số các trị riêng âm của $H$ thỏa mãn
$$ N(0, H) \le \frac{1}{16\pi^2} \int\!\!\int \frac{|V(x)| |V(y)|}{|x - y|^2} \, dx \, dy . $$ {#eq:trid-bs-bound}
:::

::: proof
Toán tử $K_E \ge 0$ có không quá $\sum_k \mu_k(K_E)^2 = \lVert K_E \rVert_{\mathcal{S}_2}^2$ trị riêng lớn hơn $1$. Theo định lý trên và @eq:trid-bs-hs, $N(-E, H)$ không quá vế phải với mọi $E > 0$. Khi $E \downarrow 0$, $N(-E, H)$ tăng tới $N(0, H)$.
:::

Cả hai kết quả đúng với mọi $V \le 0$ có $\lVert V \rVert_R < \infty$, tức là lớp Rollnik, chứa $L^{3/2}(\mathbb{R}^3)$, với $H$ là một tổng dạng [@reedsimon1978, Section XIII.3]. Cận này chuyển sang được lớp ấy bằng phép cắt cụt. Đặt $V_k = \max(V, -k) \mathbf{1}_{|x| < k}$ và $H_k = -\Delta + V_k$, với dạng $q_k \ge q$ trên $H^1(\mathbb{R}^3)$. Cho $L$ là một không gian con có số chiều hữu hạn với $q < 0$ trên $L \setminus \{0\}$. Theo định lý hội tụ đơn điệu, $q_k \to q$ trên $L$, hội tụ đều trên mặt cầu đơn vị của $L$ vì $\dim L < \infty$, nên $q_k < 0$ trên mặt cầu đơn vị của $L$ khi $k$ lớn. Theo @lem:mmax-glazman, $N(0, H) \le \sup_k N(0, H_k) \le \lVert V \rVert_R^2 / (16\pi^2)$, vì $|V_k| \le |V|$. Tính đơn điệu theo $V$ không cho điều này, vì $V_k \ge V$.

::: example ex:trid-square-well (Giếng vuông)
Cho $V = -g \mathbf{1}_{B_a}$ với $g > 0$ và hình cầu $B_a$ bán kính $a$. Hai hình cầu bán kính $a$ có tâm cách nhau $r \le 2a$ giao nhau theo một tập có thể tích $\pi (4a + r)(2a - r)^2 / 12$. Trong tọa độ cực của $z = x - y$, $\int_{B_a}\!\int_{B_a} |x - y|^{-2} \, dx \, dy = \int_0^{2a} \frac{\pi (4a + r)(2a - r)^2}{12} \, 4\pi \, dr = 4\pi^2 a^4$. Vậy $N(0, H) \le g^2 a^4 / 4$, và $H$ không có trạng thái liên kết nào khi $g a^2 < 2$; trạng thái đầu tiên xuất hiện tại $g a^2 = \pi^2 / 4$ (@exr:trid-bs-ball). Khi $g$ lớn, cận tăng như $g^2$, còn số trạng thái liên kết thực sự tăng như $g^{3/2}$.
:::

::: theorem thm:trid-clr (Cận Cwikel-Lieb-Rozenblum)
Tồn tại một hằng số $C$ sao cho $N(0, -\Delta + V) \le C \int_{\mathbb{R}^3} |V|^{3/2} \, dx$ với mọi $V \le 0$ trong $L^{3/2}(\mathbb{R}^3)$.
:::

Cận này có lũy thừa đúng. Cwikel, Lieb và Rozenblum tìm ra ba chứng minh trong thập niên 1970 [@cwikel1977; @lieb1976; @rozenblum1972]. Chứng minh của Lieb thay $\lVert K_E \rVert_{\mathcal{S}_2}^2$ bằng $\operatorname{tr} F(K_E)$ với một hàm $F$ thích hợp [@franklaptevweidl2022, Chapter 4].

::: check chk:trid-birman-schwinger
1. Vì sao @eq:trid-bs-bound không đổi khi thay $V(x) \mapsto \lambda^2 V(\lambda x)$ với $\lambda > 0$? Số trạng thái liên kết có đổi không?
2. Chứng minh rằng $H$ không có trạng thái liên kết nào nếu $\lVert V \rVert_R < 4\pi$.
:::
