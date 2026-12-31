---
title: "Những môđun bất khả quy nào là khả tích"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/05-ihwm-dominant.md
source_hash: "7b7a68bc"
translator: agent
reviewed_by: ""
---

Môđun $L(\Lambda)$ khả tích khi và chỉ khi $\Lambda$ là một trọng trội. Điều này đúng với mọi ma trận Cartan suy rộng, và chứng minh không cần dạng bất biến nào.

::: theorem thm:ihwm-integrable (Các môđun trọng cao nhất bất khả quy khả tích) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng, cho $\Lambda \in \mathfrak{h}^*$, và cho $v$ là vectơ trọng cao nhất của $L(\Lambda)$. Khi đó các điều sau tương đương:

1. $L(\Lambda)$ khả tích;
2. $\Lambda \in P_+$;
3. với mỗi $i$ có một lũy thừa của $f_i$ triệt tiêu $v$.

Trong trường hợp này $f_i^{m_i + 1} v = 0$ và $f_i^{m_i} v \ne 0$ với mỗi $i$, trong đó $m_i = \langle \Lambda, \alpha_i^\vee \rangle$.
:::

::: proof
*Từ 1 suy ra 3.* Điều này là một phần của định nghĩa.

*Từ 3 suy ra 2.* Cố định $i$, và cho $k \ge 1$ là số nhỏ nhất với $f_i^k v = 0$. Theo @lem:sltw-commutation trong bản sao $\mathfrak{s}_i$, và vì $e_i v = 0$,
$$ 0 = e_i f_i^k v = k f_i^{k-1} (\alpha_i^\vee - k + 1) v = k (m_i - k + 1) f_i^{k-1} v . $$
Ở đây $f_i^{k-1} v \ne 0$, nên $m_i = k - 1$, một số nguyên $\ge 0$. Điều này cũng chứng minh câu cuối của định lý, một khi ta biết rằng 2 kéo theo 3.

*Từ 2 suy ra $f_i^{m_i + 1} v = 0$.* Cho $u = f_i^{m_i + 1} v$. Với $j \ne i$ ta có $[e_j, f_i] = 0$, nên $e_j u = f_i^{m_i + 1} e_j v = 0$. Với $j = i$, @lem:sltw-commutation cho
$$ e_i u = (m_i + 1) f_i^{m_i} (\alpha_i^\vee - m_i) v = (m_i + 1)(m_i - m_i) f_i^{m_i} v = 0 . $$
Vậy mọi $e_j$ triệt tiêu $u$, và $u$ có trọng $\Lambda - (m_i + 1)\alpha_i \ne \Lambda$. Theo phần 2 của @prop:ihwm-schur, $u = 0$. Nói riêng 2 kéo theo 3.

*Từ 2 suy ra 1.* $L(\Lambda)$ thuộc $\mathcal{O}$ theo @prop:ihwm-verma. Mỗi $e_i$ lũy linh địa phương: với $u \in L(\Lambda)_\lambda$, $e_i^k u$ có trọng $\lambda + k\alpha_i \not\le \Lambda$ khi $k$ lớn.

Với $f_i$, cho $L^{(i)}$ là tập các $u$ thỏa mãn $f_i^N u = 0$ với một $N$ nào đó. Nó là một không gian con, và nó chứa $v$. Trong đại số các toán tử, phép nhân bên trái với $f_i$ là tổng của phép nhân bên phải với $f_i$ và $\operatorname{ad} f_i$, và hai ánh xạ này giao hoán với nhau. Vậy công thức nhị thức cho, với $x \in \mathfrak{g}$,
$$ f_i^M x = \sum_{p=0}^{M} \binom{M}{p} \big((\operatorname{ad} f_i)^p x\big) f_i^{M - p} . $$
Cho $u \in L^{(i)}$ với $f_i^N u = 0$. Theo @prop:kmal-locally-nilpotent có một $(\operatorname{ad} f_i)^R$ triệt tiêu $x$. Với $M = N + R$, mỗi số hạng của tổng triệt tiêu $u$: hoặc $p \ge R$, hoặc $M - p > N$. Vậy $xu \in L^{(i)}$. Do đó $L^{(i)}$ là một môđun con chứa $v$, và nó bằng $L(\Lambda)$.
:::

Tính bất khả quy chỉ được dùng ở bước dẫn đến $f_i^{m_i + 1}v = 0$. Trong $M(\Lambda)$ cùng phép tính đó chỉ chứng tỏ rằng $f_i^{m_i + 1} v_\Lambda$ là một vectơ trọng cao nhất (@ex:ihwm-verma-affine).

::: corollary cor:ihwm-dominant-orbit (Các trọng trội trong một quỹ đạo) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $\Lambda \in P_+$, và cho $P(\Lambda)$ là tập các trọng của $L(\Lambda)$.

1. $P(\Lambda)$ ổn định dưới $W$, và $\dim L(\Lambda)_{w\lambda} = \dim L(\Lambda)_\lambda$ với mọi $w \in W$.
2. Với mỗi $\lambda \in P(\Lambda)$ có một $w \in W$ với $w\lambda \in P_+$.
3. Nếu $\mu \in P_+$ và $w \in W$, thì $w\mu \le \mu$.
:::

::: proof
Phần 1 suy ra từ @thm:ihwm-integrable và @prop:ihwm-weyl-invariance. Với phần 2, mọi $w\lambda$ nằm trong $P(\Lambda) \subseteq D(\Lambda)$, nên các chiều cao $\operatorname{ht}(\Lambda - w\lambda)$ là các số nguyên $\ge 0$. Chọn $w$ sao cho chiều cao này nhỏ nhất, và cho $\mu = w\lambda$. Nếu $\langle \mu, \alpha_i^\vee \rangle < 0$ với một $i$ nào đó, thì $r_i\mu = \mu - \langle \mu, \alpha_i^\vee \rangle \alpha_i$ có chiều cao nhỏ hơn, điều này không thể xảy ra. Vậy $\mu \in P_+$, vì $\mu \in P$ theo @prop:ihwm-weyl-invariance. Với phần 3, $L(\mu)$ khả tích, nên $w\mu$ là một trọng của nó theo phần 1, và mọi trọng của nó đều $\le \mu$.
:::

::: example ex:ihwm-strings (Các dây trong $L(\Lambda_0)$)
Với $\widehat{\mathfrak{sl}}_2$, trọng $\Lambda_0$ nằm trong $P_+$, nên $L(\Lambda_0)$ khả tích. Viết $\lambda = \Lambda_0 + m\alpha_1 - n\delta$. Khi đó $\langle \lambda, \alpha_1^\vee \rangle = 2m$ và $\langle \lambda, \alpha_0^\vee \rangle = 1 - 2m$, nên
$$ r_1(m, n) = (-m, n), \qquad r_0(m, n) = (1 - m, n + 1 - 2m) $$
theo các tọa độ $(m, n)$. Dây $\alpha_1$ qua $\lambda$ nằm ngang, từ $(m, n)$ đến $(-m, n)$. Vì $\alpha_0 = \delta - \alpha_1$, các dây $\alpha_0$ đi theo hướng $(1, 1)$. Chẳng hạn dây $\alpha_1$ qua $\Lambda_0 - \alpha_0 = (1, 1)$ là $(1, 1), (0, 1), (-1, 1)$, như trong @sec:ihwm-opening. Cả hai ánh xạ giữ nguyên $n - m^2$: với $r_0$, $(n + 1 - 2m) - (1 - m)^2 = n - m^2$ (@fig:ihwm-strings).
:::

::: figure fig:ihwm-strings {fig=a20-ihwm-strings width=0.95}
Các trọng $\Lambda_0 + m\alpha_1 - n\delta$ của $L(\Lambda_0)$ với $n \le 4$, tại các điểm $(m, -n)$, cùng với các bội của chúng. Bên trái: các dây $\alpha_1$ nằm ngang. Bên phải: các dây $\alpha_0$, theo hướng $(1, -1)$. Dọc theo mỗi dây các bội đối xứng (@cor:ihwm-dominant-orbit). Ở bên phải một số dây còn tiếp tục xuống dưới $n = 4$, và chỉ một phần của chúng được vẽ.
:::

::: pitfall pit:ihwm-dominant-not-enough (Trội là chưa đủ cho $M(\Lambda)$)
Với $\Lambda \in P_+$ môđun $M(\Lambda)$ vẫn không khả tích, và một số môđun nằm giữa $M(\Lambda)$ và $L(\Lambda)$ cũng không khả tích: với $\widehat{\mathfrak{sl}}_2$, $M(\Lambda_0)/U(\mathfrak{g})f_1 v_{\Lambda_0}$ có $f_0^k v \ne 0$ với mọi $k$.
:::

::: check chk:ihwm-dominant

1. Với $\widehat{\mathfrak{sl}}_2$ và $\Lambda = 2\Lambda_0 + \Lambda_1$, các lũy thừa nào của $f_0$ và của $f_1$ triệt tiêu $v$ trong $L(\Lambda)$?
2. Dùng @ex:ihwm-strings để tìm ảnh của $\Lambda_0 - 2\delta$ dưới $r_0 r_1$, và xác định xem nó có phải là một trọng của $L(\Lambda_0)$ hay không.
:::
