---
title: "Tính khả quy hoàn toàn"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/07-ihwm-reducibility.md
source_hash: "5dd8efbb"
translator: agent
reviewed_by: ""
---

Với một ma trận đối xứng hóa được, một môđun khả tích thuộc $\mathcal{O}$ là một tổng trực tiếp của các môđun $L(\mu)$ với $\mu \in P_+$. Toán tử Casimir tách các hạng tử.

Trong mục này $A$ đối xứng hóa được. Ta cố định một lần một dạng chuẩn (@def:ivbf-standard) và một vectơ Weyl $\rho$ (@def:ivbf-weyl-vector). Các môđun thuộc $\mathcal{O}$ là môđun hạn chế (@sec:ihwm-verma), nên $\Omega$ tác động lên chúng và giao hoán với $\mathfrak{g}$ (@thm:ivbf-casimir).

Ta dùng hai sự kiện. Các môđun con và các môđun thương của các môđun khả tích là khả tích (@exr:ihwm-integrable-quotient). Bước từ 3 suy ra 2 trong @thm:ihwm-integrable chỉ dùng $e_i v = 0$ và $f_i^N v = 0$, nên một môđun trọng cao nhất khả tích có trọng cao nhất nằm trong $P_+$.

::: lemma lem:ihwm-dominant-length (Các trọng trội có độ dài khác nhau) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $\mu, \nu \in P_+$ với $\mu - \nu \in Q_+$ và $\mu \ne \nu$. Khi đó $|\mu + \rho|^2 - |\nu + \rho|^2$ là một số thực $> 0$.
:::

::: proof
Cho $\mu - \nu = \sum_j b_j \alpha_j$. Vì $(\alpha_j \mid \lambda) = \langle \lambda, \alpha_j^\vee \rangle / \varepsilon_j$,
$$ |\mu + \rho|^2 - |\nu + \rho|^2 = (\mu - \nu \mid \mu + \nu + 2\rho) = \sum_j \frac{b_j}{\varepsilon_j} \langle \mu + \nu + 2\rho, \alpha_j^\vee \rangle . $$
Mỗi giá trị $\langle \mu + \nu + 2\rho, \alpha_j^\vee \rangle$ là một số nguyên $\ge 2$, mỗi $b_j \ge 0$ là một số nguyên, có một $b_j > 0$, và $\varepsilon_j > 0$.
:::

::: theorem thm:ihwm-complete-reducibility (Tính khả quy hoàn toàn) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $A$ đối xứng hóa được, và cho $V$ là một môđun khả tích thuộc $\mathcal{O}$. Với mỗi $\mu$ cho $S_\mu$ là không gian các $u \in V_\mu$ sao cho $e_i u = 0$ với mọi $i$. Khi đó
$$ V \cong \bigoplus_{\mu \in P_+} L(\mu)^{\oplus \dim S_\mu} . $$
:::

::: proof
*Bước 1: mỗi $u \in S_\mu$ với $u \ne 0$ sinh ra một bản sao của $L(\mu)$, và $\mu \in P_+$.* Môđun $U = U(\mathfrak{g})u$ là một môđun trọng cao nhất với trọng cao nhất $\mu$, và nó khả tích, nên $\mu \in P_+$. Cho $U' \subset U$ là một môđun con thực sự khác không. Nó thuộc $\mathcal{O}$, nên theo phần 3 của @prop:ihwm-verma nó có một vectơ trọng cao nhất $u'$ có một trọng $\nu$. Vì $U_\mu = \mathbb{C}u$ và $u \notin U'$, ta có $\nu < \mu$. Như trước, $\nu \in P_+$. Theo @prop:ivbf-singular, $|\nu + \rho|^2 = |\mu + \rho|^2$, trái với @lem:ihwm-dominant-length. Vậy $U$ bất khả quy, và $U \cong L(\mu)$ theo @prop:ihwm-verma.

*Bước 2: các bản sao này tạo thành một tổng trực tiếp.* Với mỗi $\mu$ chọn một cơ sở $u_{\mu, 1}, \dots, u_{\mu, r_\mu}$ của $S_\mu$. Cho $X = \bigoplus_{\mu, s} L(\mu)$ với một bản sao cho mỗi $u_{\mu, s}$, và cho $\Phi : X \to V$ gửi vectơ trọng cao nhất của bản sao $(\mu, s)$ đến $u_{\mu, s}$. Các trọng $\mu$ với $S_\mu \ne 0$ nằm trong hữu hạn nón của $V$, và chỉ có hữu hạn trọng trong số đó $\ge$ một trọng cho trước. Vậy $X$ thuộc $\mathcal{O}$. Nếu $\ker \Phi \ne 0$, nó có một vectơ trọng cao nhất $z$ có một trọng $\nu$ nào đó. Mỗi thành phần của $z$ bị mọi $e_i$ triệt tiêu, nên theo phần 2 của @prop:ihwm-schur nó là một bội của vectơ trọng cao nhất của bản sao chứa nó. Thành phần đó bằng $0$ trừ khi bản sao đó là $L(\nu)$. Vậy $\Phi(z) = \sum_s c_s u_{\nu, s} = 0$, mọi $c_s = 0$ và $z = 0$. Do đó $\Phi$ là đơn ánh. Cho $V'$ là ảnh của nó.

*Bước 3: $V' = V$.* $\Omega$ giữ mỗi $V_\lambda$, một không gian có chiều hữu hạn. Cho $V^{(c)}$ là tổng theo $\lambda$ của các không gian riêng suy rộng của $\Omega$ trên $V_\lambda$ ứng với trị riêng $c$. Nó là một môđun con, vì $\Omega$ giao hoán với $\mathfrak{g}$, và $V = \bigoplus_c V^{(c)}$. Theo @cor:ivbf-value, $\Omega$ tác động lên bản sao $(\nu, s)$ bằng $c_\nu = |\nu + \rho|^2 - |\rho|^2$. Vậy $V' \cap V^{(c)}$ là tổng của các bản sao với $c_\nu = c$.

Giả sử $V' \ne V$. Khi đó thương $V^{(c)} / (V' \cap V^{(c)})$ khác không với một $c$ nào đó, và nó thuộc $\mathcal{O}$. Theo phần 3 của @prop:ihwm-verma nó có một vectơ trọng cao nhất, có một trọng $\mu$. Nâng vectơ đó lên thành $u \in V^{(c)}_\mu$. Khi đó $u \notin V'$, và $e_i u \in V'$ với mọi $i$. Mỗi $x \in \mathfrak{g}_\alpha$ với $\alpha > 0$ là một tổng của các tích của các $e_i$ trong $U(\mathfrak{g})$, nên cũng có $x u \in V'$. Trong @eq:ivbf-casimir mỗi $T_\alpha$ kết thúc bằng một $x$ như vậy, nên
$$ \Omega u \equiv \big(2(\rho \mid \mu) + (\mu \mid \mu)\big) u = c_\mu u \pmod{V'} . $$
Do đó $c = c_\mu$. Ảnh của $u$ sinh ra một môđun trọng cao nhất khả tích trong thương, nên $\mu \in P_+$.

Nếu mọi $e_i u = 0$, thì $u \in S_\mu \subseteq V'$, điều này sai. Vậy có một $e_i u \ne 0$, và $e_i u \in V' \cap V^{(c)}$ có trọng $\mu + \alpha_i$. Khi đó một bản sao $L(\nu)$ với $c_\nu = c$ có trọng $\mu + \alpha_i$, nên $\nu \ge \mu + \alpha_i > \mu$, và $\nu \in P_+$. Khi đó $|\nu + \rho|^2 = |\mu + \rho|^2$, trái với @lem:ihwm-dominant-length. Vậy $V' = V$.
:::

Định lý này thực hiện lời hứa của @sec:ivbf-next, với $A$ đối xứng hóa được và $V$ thuộc $\mathcal{O}$. Chứng minh không bao giờ thay đổi $\rho$ hay dạng.

::: proposition prop:ihwm-tensor (Tích tensor) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $A$ đối xứng hóa được và $\Lambda, \Lambda' \in P_+$. Khi đó $L(\Lambda) \otimes L(\Lambda')$ là một môđun khả tích thuộc $\mathcal{O}$. Vậy nó là một tổng trực tiếp của các môđun $L(\mu)$ với $\mu \in P_+$, $\mu \le \Lambda + \Lambda'$, và mỗi $L(\mu)$ xuất hiện một số hữu hạn lần.
:::

::: proof
Không gian trọng của $\lambda$ là $\bigoplus V_\mu \otimes V'_{\mu'}$ lấy theo $\mu + \mu' = \lambda$, với $\Lambda - \mu$ và $\Lambda' - \mu'$ thuộc $Q_+$. Cả hai đều nằm dưới $\Lambda + \Lambda' - \lambda$, nên tổng là hữu hạn, và mọi trọng nằm trong $D(\Lambda + \Lambda')$. Phần tử $e_i$ tác động bằng $X \otimes 1 + 1 \otimes X$, hai toán tử giao hoán với nhau, nên
$$ (X \otimes 1 + 1 \otimes X)^N (u \otimes u') = \sum_p \binom{N}{p} X^p u \otimes X^{N - p} u' , $$
và tổng này bằng $0$ khi $X^a u = 0$, $X^b u' = 0$ và $N \ge a + b$. Điều tương tự đúng cho $f_i$. Bây giờ áp dụng @thm:ihwm-complete-reducibility. Số bản sao của $L(\mu)$ là $\dim S_\mu$, một số hữu hạn.
:::

::: example ex:ihwm-tensor-square (Bình phương của $L(\Lambda_0)$)
Với $\widehat{\mathfrak{sl}}_2$, viết các trọng của $L(\Lambda_0) \otimes L(\Lambda_0)$ dưới dạng $2\Lambda_0 - a\alpha_0 - b\alpha_1$. Bậc $(1, 0)$ có chiều $2$, với cơ sở $v \otimes f_0 v$, $f_0 v \otimes v$. $L(2\Lambda_0)$ lấp đầy một chiều, nên $L(2\Lambda_0 - \alpha_0) = L(2\Lambda_1 - \delta)$ xuất hiện. Bậc $(1, 1)$ có chiều $2$, và hai môđun này lấp đầy nó, nên $L(2\Lambda_0 - \delta)$ không xuất hiện. Chương trình của ta tìm ra các số bản sao sau:

| $n$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $L(2\Lambda_0 - n\delta)$ | 1 | 0 | 1 | 1 | 2 |
| $L(2\Lambda_1 - n\delta)$ | | 1 | 1 | 1 | 1 |
:::

::: check chk:ihwm-reducibility

1. Trong Bước 3, vì sao $u \in S_\mu$ kéo theo $u \in V'$?
2. Chỉ ra rằng $L(\Lambda) \otimes L(\Lambda')$ có một vectơ $u \ne 0$ có trọng $\Lambda + \Lambda'$ sao cho $e_i u = 0$ với mọi $i$.
:::
