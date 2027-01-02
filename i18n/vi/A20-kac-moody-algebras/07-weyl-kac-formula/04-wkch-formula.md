---
title: "Công thức"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/04-wkch-formula.md
source_hash: "8e6ca752"
translator: agent
reviewed_by: ""
---

Tính phản đối xứng di chuyển các hệ số của @eq:wkch-linkage dọc theo các quỹ đạo của $W$, và mặt cầu chỉ cho phép một quỹ đạo. Điều này chứng minh **công thức đặc trưng Weyl-Kac** với mọi ma trận đối xứng hóa được.

## Định lý

::: theorem thm:wkch-character-formula (Công thức đặc trưng Weyl-Kac) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Cho $A$ đối xứng hóa được, cho $\Lambda \in P_+$, và cho $V$ là một thương khả tích của $M(\Lambda)$. Khi đó
$$ e^\rho R \operatorname{ch} V = \sum_{w \in W} \varepsilon(w)\, e^{w(\Lambda + \rho)} . $$ {#eq:wkch-character-formula}
Các số mũ $w(\Lambda + \rho)$ đôi một phân biệt và $\le \Lambda + \rho$, nên vế phải thuộc $\mathcal{E}$.
:::

::: proof
*Kế hoạch.* Viết $F = e^\rho R \operatorname{ch} V$ như trong @eq:wkch-linkage. Vì $\operatorname{ch} V$ bất biến dưới $W$, $F$ là phản đối xứng, và $W$ hoán vị các hệ số của nó, sai khác một dấu. Trong mỗi quỹ đạo mang một hệ số $c_\lambda \ne 0$, ta lấy một điểm cao nhất. Điểm đó là trội, và khi đó mặt cầu buộc nó phải là $\Lambda$. Cuối cùng, $W$ di chuyển $\Lambda + \rho$ mà không có điểm bất động.

*Tính phản đối xứng.* Theo phần 2 của @prop:ihwm-weyl-invariance, $\dim V_{w\lambda} = \dim V_\lambda$, nên $w \operatorname{ch} V = \operatorname{ch} V$. Tích $F$ được xác định, vì cả hai nhân tử đều thuộc $\mathcal{E}$. Theo @lem:wkch-action và @lem:wkch-antisymmetric, $wF = \varepsilon(w) F$. Viết $F = \sum_\lambda c_\lambda e^{\lambda + \rho}$, với $c_\lambda$ như trong @prop:wkch-linkage và $c_\lambda = 0$ khi $\lambda \notin S(\Lambda)$. Hệ số của $e^{w(\lambda + \rho)}$ trong $wF$ là $c_\lambda$, nên
$$ c_{w(\lambda + \rho) - \rho} = \varepsilon(w)\, c_\lambda \qquad (\lambda \in \mathfrak{h}^*,\ w \in W) . $$ {#eq:wkch-coefficients}

*Một điểm trội.* Cho $c_\lambda \ne 0$. Theo @eq:wkch-coefficients, mọi $\mu$ sao cho $\mu + \rho \in W(\lambda + \rho)$ đều có $c_\mu \ne 0$. Vậy $\mu \in S(\Lambda)$, và $\Lambda - \mu \in Q_+$ có một chiều cao. Chọn một $\mu$ như vậy sao cho chiều cao của $\Lambda - \mu$ nhỏ nhất. Cố định $i$, và đặt $k = \langle \mu + \rho, \alpha_i^\vee \rangle$. Khi đó $k = \langle \Lambda + \rho, \alpha_i^\vee \rangle - \langle \Lambda - \mu, \alpha_i^\vee \rangle$ là một số nguyên, vì $\Lambda \in P$ và các $a_{ij}$ là số nguyên.

- Nếu $k < 0$ thì $r_i(\mu + \rho) - \rho = \mu - k\alpha_i$ nằm trong quỹ đạo, và $\Lambda - (\mu - k\alpha_i)$ có chiều cao nhỏ hơn. Điều này không thể xảy ra.
- Nếu $k = 0$ thì $r_i(\mu + \rho) = \mu + \rho$. Khi đó @eq:wkch-coefficients cho $c_\mu = -c_\mu$, nên $c_\mu = 0$, điều này sai.

Vậy $\langle \mu + \rho, \alpha_i^\vee \rangle \ge 1$ với mọi $i$.

*Điểm đó là $\Lambda$.* Đặt $\Lambda - \mu = \sum_i k_i \alpha_i$ với mọi $k_i \ge 0$. Vì $\mu \in S(\Lambda)$,
$$ 0 = |\Lambda + \rho|^2 - |\mu + \rho|^2 = \big(\Lambda - \mu \mid (\Lambda + \rho) + (\mu + \rho)\big) = \sum_i k_i \big((\Lambda + \rho \mid \alpha_i) + (\mu + \rho \mid \alpha_i)\big) . $$
Theo @eq:ivbf-coroot, $(\nu \mid \alpha_i) = \frac{1}{2}\langle \nu, \alpha_i^\vee \rangle (\alpha_i \mid \alpha_i)$, và $(\alpha_i \mid \alpha_i) > 0$. Vậy mỗi biểu thức trong ngoặc đều dương, và mọi $k_i = 0$. Do đó $\mu = \Lambda$, và $\lambda + \rho \in W(\Lambda + \rho)$.

*Không có điểm bất động.* Cho $w \ne 1$ sao cho $w(\Lambda + \rho) = \Lambda + \rho$. Theo phần 4 của @prop:rirt-length, có một $j$ sao cho $w\alpha_j \in \Delta_-$, chẳng hạn $w\alpha_j = -\sum_i k_i \alpha_i$ với các $k_i \ge 0$ không đồng thời bằng $0$. Dạng này bất biến dưới $W$ (phần 5 của @prop:rirt-real), nên
$$ (\Lambda + \rho \mid \alpha_j) = \big(w(\Lambda + \rho) \mid w\alpha_j\big) = -\sum_i k_i (\Lambda + \rho \mid \alpha_i) . $$
Vế trái dương và vế phải âm, như ở trên. Vậy $w \mapsto w(\Lambda + \rho)$ là đơn ánh.

*Kết thúc.* Theo hai bước vừa rồi, $c_\lambda \ne 0$ chỉ khi $\lambda + \rho = w(\Lambda + \rho)$, với đúng một $w$ cho mỗi $\lambda$ như vậy. Khi đó $c_\lambda = \varepsilon(w) c_\Lambda = \varepsilon(w)$ theo @eq:wkch-coefficients.
:::

Chứng minh chỉ dùng tính khả tích thông qua tính bất biến của $\operatorname{ch} V$. Bước “không có điểm bất động” là @lem:rirt-chamber đọc trong $\mathfrak{h}^*$; @exr:wkch-stabilizer suy ra bước đó từ bổ đề này.

::: corollary cor:wkch-irreducible (Các thương khả tích là bất khả quy) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Cho $A$ đối xứng hóa được và $\Lambda \in P_+$. Mỗi thương khả tích $V$ của $M(\Lambda)$ đẳng cấu với $L(\Lambda)$, và
$$ \operatorname{ch} L(\Lambda) = \frac{\sum_{w \in W} \varepsilon(w)\, e^{w(\Lambda + \rho) - \rho}}{\prod_{\alpha \in \Delta_+} (1 - e^{-\alpha})^{\operatorname{mult}\alpha}} \qquad \text{trong } \mathcal{E} . $$
:::

::: proof
Môđun $L(\Lambda)$ khả tích theo @thm:ihwm-integrable, và nó là một thương của $M(\Lambda)$. Vậy @thm:wkch-character-formula áp dụng được cho $V$ và cho $L(\Lambda)$, với cùng một vế phải. Phần tử $e^\rho R$ khả nghịch trong $\mathcal{E}$ (@sec:wkch-algebra), nên $\operatorname{ch} V = \operatorname{ch} L(\Lambda)$; điều này cũng cho công thức ở trên. Theo phần 2 của @prop:ihwm-verma, $V$ ánh xạ lên $L(\Lambda)$. Hạt nhân $K$ có $\dim K_\nu = \dim V_\nu - \dim L(\Lambda)_\nu = 0$ với mọi $\nu$, nên $K = 0$.
:::

## Quỹ đạo của $\widehat{\mathfrak{sl}}_2$

Với $\widehat{\mathfrak{sl}}_2$ và $\Lambda = \Lambda_0$, các số $\langle \Lambda_0 + \rho, \alpha_i^\vee \rangle$ là $2$ và $1$. Viết $w(\Lambda_0 + \rho) = \Lambda_0 + \rho - (a, b)$. Một bước theo $r_i$ cộng $\langle \Lambda_0 + \rho - (a, b), \alpha_i^\vee \rangle$ vào tọa độ thứ $i$. Từ $(0, 0)$, các bước cho $(2, 0)$ và $(0, 1)$, rồi $(4, 1)$ và $(2, 5)$, rồi $(10, 5)$ và $(4, 8)$. Vậy
$$ e^{-\Lambda_0 - \rho} \sum_w \varepsilon(w) e^{w(\Lambda_0 + \rho)} = 1 - e^{-2\alpha_0} - e^{-\alpha_1} + e^{-4\alpha_0 - \alpha_1} + e^{-2\alpha_0 - 5\alpha_1} - \cdots . $$
Mọi điểm đều nằm trên parabol $(a - b)^2 = 2a + b$ của @sec:wkch-linkage. Khác với @fig:wkch-sphere, mọi điểm nguyên của parabol trong hình chữ nhật của @fig:wkch-orbit đều nằm trong quỹ đạo. Chương trình `examples/A20/character` chia tổng này cho tích; @sec:wkch-denominator đọc kết quả.

::: figure fig:wkch-orbit {fig=a20-wkch-orbit width=0.6}
Các điểm $(a, b)$ sao cho $w(\Lambda_0 + \rho) = \Lambda_0 + \rho - a\alpha_0 - b\alpha_1$ với $\widehat{\mathfrak{sl}}_2$, cùng với các dấu $\varepsilon(w)$. Đó là mọi điểm nguyên với $a, b \ge 0$ trên parabol $(a - b)^2 = 2a + b$ trong hình chữ nhật.
:::

## Kiểu hữu hạn

Cho $A$ có kiểu hữu hạn, và cho $L$ là đại số Lie nửa đơn có ma trận Cartan $A^T$. Theo @thm:kmal-finite, $\mathfrak{g}(A) \cong L$, với $\mathfrak{h}$ là một đại số con Cartan. Các nghiệm là các nghiệm của $L$, mỗi nghiệm có bội $1$, và $W$ là nhóm Weyl của $L$. Khi đó một vectơ Weyl bằng một nửa tổng các nghiệm dương, vì cả hai đều có $\langle \rho, \alpha_i^\vee \rangle = 1$ và $\mathfrak{h} = \mathfrak{h}'$. Vậy $e^\rho R = \prod_{\alpha > 0} (e^{\alpha/2} - e^{-\alpha/2})$, và theo @eq:wchf-identity, tích này bằng $\sum_w \varepsilon(w) e^{w\rho}$. Môđun $L(\Lambda)$ là môđun $L(\lambda)$ của A9, có chiều hữu hạn theo @thm:hwm-dominant-finite. Vậy @thm:wkch-character-formula trở thành @eq:wchf-character-formula, và chứng minh của nó là một chứng minh thứ hai của @thm:wchf-character-formula.

Với $\mathfrak{sl}_3$, viết $(x, y) = x\omega_1 + y\omega_2$ như trong @sec:wkch-linkage, và cho $\Lambda + \rho = (x, y)$ với $x, y \ge 1$. Quỹ đạo của $(x, y)$, cùng với các dấu, là
$$ +(x, y), \quad -(-x, x + y), \quad -(x + y, -y), \quad +(-x - y, x), \quad +(y, -x - y), \quad -(-y, -x) . $$
Ánh xạ $e^{(a, b)} \mapsto t^{2a + 2b}$ là một đồng cấu vành từ các tổng hữu hạn vào các đa thức Laurent theo $t$. Nó gửi tổng đan dấu đến
$$ t^{2x + 2y} - t^{2x} - t^{2y} + t^{-2x} + t^{-2y} - t^{-2x - 2y} = (t^x - t^{-x})(t^y - t^{-y})(t^{x + y} - t^{-x - y}) . $$
Mỗi nhân tử có dạng $t^{-k}(t^2 - 1)[k]$ với $[k] = 1 + t^2 + \dots + t^{2k - 2}$. Vì $\operatorname{ch} L(\Lambda)$ là một tổng hữu hạn, ảnh $P(t)$ của nó thỏa $P(t)\,[1][1][2] = t^{c}\,[x][y][x + y]$ với một số nguyên $c$ nào đó, sau khi giản ước nhân tử $(t^2 - 1)^3$. Tại $t = 1$, điều này cho
$$ \dim L(\Lambda) = \frac{x\, y\, (x + y)}{2} , $$
là công thức của @thm:wchf-dimension cho $\mathfrak{sl}_3$. Với $\Lambda = \omega_1 + \omega_2$, công thức cho $8$, tức là môđun phụ hợp.

::: check chk:wkch-formula

1. Trong chứng minh của @thm:wkch-character-formula, vì sao điểm cao nhất $\mu$ không thể có $\langle \mu + \rho, \alpha_i^\vee \rangle = 0$?
2. Từ công thức cuối, hãy tính $\dim L(2\omega_1)$ với $\mathfrak{sl}_3$.
:::
