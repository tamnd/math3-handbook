---
title: "Tính unita"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/08-ihwm-unitary.md
source_hash: "a9a8109c"
translator: agent
reviewed_by: ""
---

Trên $L(\Lambda)$ có một dạng Hermite mà đối với nó $f_i$ là liên hợp của $e_i$. Với $A$ đối xứng hóa được, dạng này xác định dương khi và chỉ khi $\Lambda$ là một trọng trội và thực.

## Phép đối hợp phản tuyến tính

Lấy cơ sở $\alpha_1^\vee, \dots, \alpha_n^\vee, h_1, \dots, h_m$ của $\mathfrak{h}$ và bao tuyến tính thực $\mathfrak{h}_{\mathbb{R}}$ của nó từ @sec:rirt-tits. Cho $h \mapsto \bar h$ là phép liên hợp giữ cố định $\mathfrak{h}_{\mathbb{R}}$, và cho $\mathfrak{h}^*_{\mathbb{R}}$ là tập các $\lambda$ nhận giá trị thực trên $\mathfrak{h}_{\mathbb{R}}$, chẳng hạn các $\alpha_j$. Khi đó $\langle \lambda, \bar h \rangle = \overline{\langle \lambda, h \rangle}$ với $\lambda \in \mathfrak{h}^*_{\mathbb{R}}$.

::: lemma lem:ihwm-compact (Phép đối hợp $\omega_0$) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Có duy nhất một ánh xạ phản tuyến tính $\omega_0 : \mathfrak{g}(A) \to \mathfrak{g}(A)$ bảo toàn móc và thỏa mãn
$$ \omega_0(e_i) = -f_i, \qquad \omega_0(f_i) = -e_i, \qquad \omega_0(h) = -\bar h \quad (h \in \mathfrak{h}) . $$
Khi đó $\omega_0^2 = 1$ và $\omega_0(\mathfrak{g}_\alpha) = \mathfrak{g}_{-\alpha}$. Nếu $A$ đối xứng hóa được và dạng chuẩn được dựng với $\mathfrak{h}'' = \mathbb{C}h_1 + \dots + \mathbb{C}h_m$, thì $(\omega_0 x \mid \omega_0 y) = \overline{(x \mid y)}$.
:::

::: proof
Cho $\bar{\mathfrak{g}}$ là $\mathfrak{g}$ với vô hướng $c$ tác động như $\bar c$. Các quy tắc $e_i \mapsto e_i$, $f_i \mapsto f_i$, $h \mapsto \bar h$ thỏa mãn @eq:kmal-relations trong $\bar{\mathfrak{g}}$, vì $\langle \alpha_i, \bar h \rangle = \overline{\langle \alpha_i, h \rangle}$. Vậy chúng cho một đồng cấu từ $\tilde{\mathfrak{g}}(A)$ lên $\bar{\mathfrak{g}}$ đưa $\tilde{\mathfrak{g}}_\alpha$ vào $\mathfrak{g}_\alpha$. Ảnh của $\mathfrak{r}$ là một iđêan có giao với $\mathfrak{h}$ bằng $0$, nên nó bằng $0$ (@sec:kmal-algebra). Điều này cho một ánh xạ phản tuyến tính $\kappa$ của $\mathfrak{g}$ bảo toàn móc và giữ cố định mọi $e_i, f_i$. Đặt $\omega_0 = \omega\kappa$ với phép đối hợp Chevalley $\omega$. Hai ánh xạ như vậy trùng nhau trên các phần tử sinh thì bằng nhau; điều này cho tính duy nhất và $\omega_0^2 = 1$. Ngoài ra $\kappa(\mathfrak{g}_\alpha) = \mathfrak{g}_\alpha$, nên $\omega_0(\mathfrak{g}_\alpha) = \mathfrak{g}_{-\alpha}$.

Với $\mathfrak{h}''$ này, dạng @eq:ivbf-cartan nhận giá trị thực trên $\mathfrak{h}_{\mathbb{R}}$, vì các $\varepsilon_i$ là số thực. Dạng $(x, y) \mapsto \overline{(\omega_0 x \mid \omega_0 y)}$ là song tuyến tính và bất biến, và trên $\mathfrak{h}$ nó bằng $\overline{(\bar h \mid \bar h')} = (h \mid h')$. Theo tính duy nhất trong @thm:ivbf-form, nó là dạng chuẩn.
:::

Từ nay, với $A$ đối xứng hóa được, ta dùng $\mathfrak{h}''$ này và một vectơ Weyl $\rho \in \mathfrak{h}^*_{\mathbb{R}}$.

::: definition def:ihwm-contravariant (Dạng Hermite phản biến) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $V$ là một $\mathfrak{g}(A)$-môđun. Theo định nghĩa, một **dạng Hermite phản biến** trên $V$ là một [[hermitian-form|dạng Hermite]] $H$, phản tuyến tính theo biến thứ nhất, với
$$ H(xu, w) = -H(u, \omega_0(x) w) \qquad (x \in \mathfrak{g}(A),\ u, w \in V) . $$
:::

Vậy $H(f_i u, w) = H(u, e_i w)$, và $H(hu, w) = H(u, hw)$ với $h \in \mathfrak{h}_{\mathbb{R}}$.

::: proposition prop:ihwm-contravariant (Dạng trên $L(\Lambda)$) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng và $\Lambda \in \mathfrak{h}^*_{\mathbb{R}}$. Khi đó $L(\Lambda)$ có đúng một dạng Hermite phản biến $H$ với $H(v, v) = 1$. Các không gian trọng khác nhau trực giao đối với $H$, và $H$ không suy biến.
:::

::: proof
Mọi trọng của $L = L(\Lambda)$ nằm trong $\Lambda - Q_+ \subseteq \mathfrak{h}^*_{\mathbb{R}}$. Cho $L^\vee = \bigoplus_\lambda L_\lambda^\dagger$, trong đó $L_\lambda^\dagger$ là không gian các ánh xạ phản tuyến tính $L_\lambda \to \mathbb{C}$, mở rộng bằng $0$ trên các không gian trọng khác, với $(x\varphi)(u) = -\varphi(\omega_0(x)u)$. Đây là một môđun, và $(h\varphi)(u) = \varphi(\langle \lambda, \bar h \rangle u) = \langle \lambda, h \rangle \varphi(u)$ với $\varphi \in L_\lambda^\dagger$.

Với một môđun con $N \subseteq L^\vee$, các không điểm chung của mọi $\varphi \in N$ tạo thành một môđun con của $L$, nên $N = 0$ hoặc $N = L^\vee$, theo từng trọng. Vậy $L^\vee$ bất khả quy. Ánh xạ $\varphi_0$ với $\varphi_0(v) = 1$ là một vectơ trọng cao nhất có trọng $\Lambda$. Theo @prop:ihwm-verma có một đẳng cấu $\Theta : L \to L^\vee$ với $\Theta(v) = \varphi_0$. Đặt $H(u, w) = \Theta(w)(u)$. Khi đó $H(xu, w) = -(\omega_0(x)\Theta(w))(u) = -H(u, \omega_0(x)w)$, $H(v, v) = 1$, các không gian trọng trực giao với nhau, và $H$ không suy biến.

Một dạng thứ hai $H'$ như vậy cũng làm cho các không gian trọng trực giao với nhau, nên $w \mapsto H'(\cdot, w)$ là một đồng cấu $L \to L^\vee$. Theo @prop:ihwm-schur nó bằng $c\Theta$, và $c = H'(v, v) = 1$. Cuối cùng $(u, w) \mapsto \overline{H(w, u)}$ cũng là một dạng như vậy, nên $H$ là Hermite.
:::

## Tính dương trên phần dưới

Với $A$ đối xứng hóa được, đặt $B(x, y) = -(\omega_0 x \mid y)$ trên $\mathfrak{n}_-$. Theo @lem:ihwm-compact nó là Hermite, các $\mathfrak{g}_{-\alpha}$ trực giao với nhau, và $B(f_i, f_i) = \varepsilon_i > 0$. Với một nghiệm dương $\alpha$ đặt
$$ c_\alpha = 2(\rho \mid \alpha) - (\alpha \mid \alpha) . $$

::: lemma lem:ihwm-constant (Hằng số $c_\alpha$) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $A$ đối xứng hóa được và $\alpha \in \Delta_+$. Khi đó $c_\alpha = 0$ nếu $\alpha$ là nghiệm đơn, và $c_\alpha > 0$ trong trường hợp ngược lại.
:::

::: proof
Viết $\alpha = \sum_j n_j \alpha_j$. Vì $\varepsilon_j (\alpha_j \mid \alpha_j) = 2$ và $(\rho \mid \alpha_j) = 1/\varepsilon_j$, ta được $2(\rho \mid \alpha) = \sum_j n_j (\alpha_j \mid \alpha_j) > 0$. Với $\alpha = \alpha_i$ điều này cho $c_\alpha = 0$. Nếu $\alpha$ là nghiệm ảo, thì $(\alpha \mid \alpha) \le 0$ theo @cor:rirt-imaginary-length, nên $c_\alpha > 0$. Cho $\alpha = w(\alpha_i)$ là nghiệm thực và không đơn. Theo phần 5 của @prop:rirt-real, $(\alpha \mid \alpha) > 0$ và
$$ \alpha^\vee = \frac{2\nu^{-1}(\alpha)}{(\alpha \mid \alpha)} = \sum_j \frac{n_j (\alpha_j \mid \alpha_j)}{(\alpha \mid \alpha)} \alpha_j^\vee , $$
vì $\nu(\alpha_j^\vee) = \varepsilon_j \alpha_j$. Vậy $2(\rho \mid \alpha) = (\alpha \mid \alpha) \operatorname{ht}\alpha^\vee$, trong đó $\operatorname{ht}\alpha^\vee$ là tổng của các hệ số này. Chúng là các số nguyên $\ge 0$, vì $\alpha^\vee = w(\alpha_i^\vee)$ và $W$ đưa $\sum_j \mathbb{Z}\alpha_j^\vee$ vào chính nó. Nếu $\operatorname{ht}\alpha^\vee = 1$, thì $\alpha$ là một bội của một $\alpha_j$ nào đó, nên $\alpha = \alpha_j$ theo phần 2 của @prop:rirt-real. Do đó $\operatorname{ht}\alpha^\vee \ge 2$ và $c_\alpha = (\alpha \mid \alpha)(\operatorname{ht}\alpha^\vee - 1) > 0$.
:::

::: proposition prop:ihwm-lower (Dạng trên $\mathfrak{n}_-$) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Với $A$ đối xứng hóa được, $B$ xác định dương trên $\mathfrak{n}_-$.
:::

::: proof
Ta chứng minh rằng $B$ xác định dương trên $\mathfrak{g}_{-\alpha}$ bằng quy nạp theo $\operatorname{ht}\alpha$. Với một nghiệm đơn, điều này là $B(f_i, f_i) > 0$. Cho $\alpha$ không đơn, và giả sử khẳng định đúng với các chiều cao nhỏ hơn. Với mỗi $\beta \in \Delta_+$ với $\alpha - \beta \in \Delta_+$, chọn một cơ sở trực chuẩn đối với $B$, $e_{-\beta}^{(s)}$, của $\mathfrak{g}_{-\beta}$, cơ sở này tồn tại theo giả thiết quy nạp vì $\operatorname{ht}\beta < \operatorname{ht}\alpha$, và đặt $e_\beta^{(s)} = -\omega_0(e_{-\beta}^{(s)})$. Khi đó $(e_\beta^{(s)} \mid e_{-\beta}^{(t)}) = B(e_{-\beta}^{(s)}, e_{-\beta}^{(t)}) = \delta_{st}$: đây là các cơ sở đối ngẫu như trong @eq:ivbf-casimir.

Cho $y \in \mathfrak{g}_{-\alpha}$, và cho $v_0$ là vectơ trọng cao nhất của $M(0)$. Theo @cor:ivbf-value, $\Omega = 0$ trên $M(0)$. Trong @eq:ivbf-casimir chỉ các $\beta$ ở trên cho một $T_\beta y v_0 = \sum_s e_{-\beta}^{(s)} [e_\beta^{(s)}, y] v_0$ khác không, vì trong trường hợp ngược lại $[e_\beta^{(s)}, y]$ nằm trong $\mathfrak{h} + \mathfrak{n}_+$ và triệt tiêu $v_0$. Vậy $c_\alpha y v_0 = 2S v_0$ với $S = \sum_\beta \sum_s e_{-\beta}^{(s)} [e_\beta^{(s)}, y]$, và $c_\alpha y = 2S$ trong $U(\mathfrak{n}_-)$ theo phần 1 của @prop:ihwm-verma.

Cho $\gamma = \alpha - \beta$, $x \in \mathfrak{g}_\beta$ và $z \in \mathfrak{g}_\gamma$. Trong cả hai tensor $\sum_s e_{-\beta}^{(s)} \otimes [e_\beta^{(s)}, y]$ và $\sum_t [y, e_\gamma^{(t)}] \otimes e_{-\gamma}^{(t)}$, ghép cặp nhân tử thứ nhất với $x$ và nhân tử thứ hai với $z$. Cả hai đều cho $([x, y] \mid z) = (x \mid [y, z])$, nên hai tensor bằng nhau. Do đó $S = \sum_\gamma \sum_t [y, e_\gamma^{(t)}] e_{-\gamma}^{(t)}$, và chuyển $e_{-\gamma}^{(t)}$ sang bên trái cho $S = -S + T$ với
$$ T = \sum_\beta \sum_s [e_{-\beta}^{(s)}, [e_\beta^{(s)}, y]] , \qquad c_\alpha y = T . $$ {#eq:ihwm-lower}
Tính bất biến cho $B(y, [e_{-\beta}^{(s)}, w]) = B([e_\beta^{(s)}, y], w)$. Vậy
$$ c_\alpha B(y, y) = B(y, T) = \sum_\beta \sum_s B([e_\beta^{(s)}, y], [e_\beta^{(s)}, y]) . $$
Mỗi $[e_\beta^{(s)}, y]$ nằm trong $\mathfrak{g}_{-(\alpha - \beta)}$, có chiều cao nhỏ hơn, nên mỗi số hạng đều $\ge 0$. Nếu $y \ne 0$, thì $[e_i, y] \ne 0$ với một $i$ nào đó theo @lem:kmal-vacuum. Khi đó $\alpha - \alpha_i$ là một nghiệm, dương vì $\alpha$ không đơn, nên $\beta = \alpha_i$ xuất hiện trong tổng. Cơ sở của $\mathfrak{g}_{-\alpha_i}$ là $f_i/\sqrt{\varepsilon_i}$ với $e_{\alpha_i}^{(1)} = e_i/\sqrt{\varepsilon_i}$. Vậy tổng $> 0$, và $B(y, y) > 0$ theo @lem:ihwm-constant.
:::

Với $\widehat{\mathfrak{sl}}_2$ và dạng chuẩn hóa, $\rho = 2\Lambda_0 + \tfrac12\alpha_1$, và @eq:ivbf-light-cone cho $c_\alpha = 2m + 4n - 2m^2$ với $\alpha = m\alpha_1 + n\delta$ (@fig:ihwm-unitary).

::: figure fig:ihwm-unitary {fig=a20-ihwm-unitary width=0.85}
Hằng số $c_\alpha$ cho các nghiệm dương của $\widehat{\mathfrak{sl}}_2$ có chiều cao không quá $12$. Chấm tròn: các nghiệm thực, trên đường thẳng $c = 2(\mathrm{ht} - 1)$. Hình vuông: các nghiệm ảo $n\delta$, trên đường thẳng $c = 2\,\mathrm{ht}$. Chỉ các nghiệm đơn có $c_\alpha = 0$.
:::

## Tính dương trên môđun

::: definition def:ihwm-unitary (Môđun trọng cao nhất unita) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Với $\Lambda \in \mathfrak{h}^*_{\mathbb{R}}$, theo định nghĩa, $L(\Lambda)$ là một **môđun trọng cao nhất unita** nếu dạng $H$ của @prop:ihwm-contravariant là [[positive-definite|xác định dương]].
:::

::: theorem thm:ihwm-unitary (Tính unita) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
1. Cho $A$ đối xứng hóa được và $\Lambda \in P_+ \cap \mathfrak{h}^*_{\mathbb{R}}$. Khi đó $L(\Lambda)$ là unita.
2. Cho $A$ là một ma trận Cartan suy rộng bất kỳ và $\Lambda \in \mathfrak{h}^*$. Nếu $L(\Lambda)$ có một dạng Hermite phản biến xác định dương, thì $\Lambda \in P_+ \cap \mathfrak{h}^*_{\mathbb{R}}$.
:::

::: proof
*Phần 1.* Với mỗi $\beta \in \Delta_+$ lấy các cơ sở đối ngẫu của @prop:ihwm-lower; chúng tồn tại vì $B$ xác định dương trên $\mathfrak{g}_{-\beta}$. Khi đó $\omega_0(e_\beta^{(s)}) = -e_{-\beta}^{(s)}$, nên $H(e_\beta^{(s)} u, w) = H(u, e_{-\beta}^{(s)} w)$. Cho $u \in L(\Lambda)_\lambda$. Theo @eq:ivbf-casimir và @cor:ivbf-value,
$$ \big(|\Lambda + \rho|^2 - |\lambda + \rho|^2\big) H(u, u) = 2 \sum_{\beta \in \Delta_+} \sum_s H(e_\beta^{(s)} u, e_\beta^{(s)} u) , $$ {#eq:ihwm-unitary}
một tổng hữu hạn. Nhân tử ở vế trái là số thực và $> 0$ với $\lambda \ne \Lambda$. Thật vậy, cho $\mu = w\lambda \in P_+$ (@cor:ihwm-dominant-orbit). Khi đó $\lambda = w^{-1}\mu \le \mu$ theo phần 3 của hệ quả đó, $\mu \le \Lambda$, $|\lambda|^2 = |\mu|^2$ theo phần 5 của @prop:rirt-real, và
$$ |\Lambda + \rho|^2 - |\lambda + \rho|^2 = \big(|\Lambda + \rho|^2 - |\mu + \rho|^2\big) + 2(\rho \mid \mu - \lambda) . $$
Cả hai số hạng đều $\ge 0$. Số hạng thứ nhất $> 0$ với $\mu \ne \Lambda$ theo @lem:ihwm-dominant-length, và số hạng thứ hai $> 0$ với $\mu \ne \lambda$, vì $(\rho \mid \alpha_j) = 1/\varepsilon_j$. Vì $\lambda \ne \Lambda$, một trong hai số hạng $> 0$.

Bây giờ ta chứng minh $H > 0$ trên $L(\Lambda)_\lambda$ bằng quy nạp theo $\operatorname{ht}(\Lambda - \lambda)$, bắt đầu từ $H(v, v) = 1$. Với $\lambda \ne \Lambda$ mỗi $e_\beta^{(s)}u$ gần $\Lambda$ hơn, nên vế phải của @eq:ihwm-unitary $\ge 0$. Nếu $u \ne 0$, thì có một $e_i u \ne 0$ theo phần 2 của @prop:ihwm-schur, và số hạng của $e_i/\sqrt{\varepsilon_i}$ là $> 0$. Vậy $H(u, u) > 0$. Các không gian trọng trực giao với nhau, nên $H$ xác định dương.

*Phần 2.* Với $h \in \mathfrak{h}_{\mathbb{R}}$, $\overline{\langle \Lambda, h \rangle} H(v, v) = H(hv, v) = H(v, hv) = \langle \Lambda, h \rangle H(v, v)$, nên $\Lambda \in \mathfrak{h}^*_{\mathbb{R}}$. Cho $m = \langle \Lambda, \alpha_i^\vee \rangle$. Theo @lem:sltw-commutation,
$$ H(f_i^k v, f_i^k v) = H(f_i^{k-1} v, e_i f_i^k v) = k(m - k + 1) H(f_i^{k-1} v, f_i^{k-1} v) . $$
Nếu $m$ không phải là một số nguyên $\ge 0$, cho $k$ là số nhỏ nhất với $m - k + 1 < 0$. Khi đó các nhân tử trước bước $k$ đều $> 0$, và $H(f_i^k v, f_i^k v) < 0$. Điều này sai, nên $m \in \mathbb{Z}_{\ge 0}$.
:::

Đây là dạng xác định dương đã hứa trong @sec:ivbf-next. Với $L(-\Lambda_0)$ của $\widehat{\mathfrak{sl}}_2$, $H(f_0 v, f_0 v) = -1$ (@exr:ihwm-not-unitary).

::: check chk:ihwm-unitary

1. Với $\widehat{\mathfrak{sl}}_2$, tính $c_\alpha$ với $\alpha = \alpha_1 + \delta$ và với $\alpha = 2\delta$.
2. Trong $L(\Lambda_0)$, tính $H(f_1 f_0 v, f_1 f_0 v)$ bằng quy tắc $H(f_i u, w) = H(u, e_i w)$.
:::
