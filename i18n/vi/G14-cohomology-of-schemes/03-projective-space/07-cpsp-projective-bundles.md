---
title: "Phân thớ xạ ảnh"
source: content/G14-cohomology-of-schemes/03-projective-space/07-cpsp-projective-bundles.md
source_hash: "1ac96595"
translator: agent
reviewed_by: ""
---

## Một không gian xạ ảnh trên mỗi điểm

Mọi kết quả của Mục 3.2 đúng trên mọi vành $A$. Vậy chúng đúng đối với một họ không gian xạ ảnh. Cho $Y$ là một lược đồ và $\mathcal{E}$ là một bó tự do địa phương hạng $r \geq 2$ trên $Y$. Gọi $\pi : \mathbb{P}(\mathcal{E}) \to Y$ là [[projective-bundle|phân thớ xạ ảnh]] của $\mathcal{E}$ (@def:fop-projective-bundle), với thương phổ dụng $\pi^\ast\mathcal{E} \to \mathcal{O}(1)$. Vậy các điểm trên $y \in Y$ là các thương của $\mathcal{E}$, như trong @pit:fop-bundle.

Cho $V = \operatorname{Spec} A$ là một tập mở afin của $Y$ mà trên đó $\mathcal{E}$ có một cơ sở $e_0, \dots, e_n$, với $n = r - 1$. Ta gọi $V$ là một tập mở *nhỏ*. Khi đó $\pi^{-1}(V) = \mathbb{P}^n_A$, và thương phổ dụng gửi $e_j$ đến $x_j$. Vậy môđun $S_1$ của Mục 3.3 là $\Gamma(V, \mathcal{E})$, với $dx_j = e_j$. Các tập mở nhỏ lập thành một cơ sở của tôpô trên $Y$. Cấu xạ $\pi$ là tựa compact và tách, vì $\mathbb{P}^n_A \to \operatorname{Spec} A$ có các tính chất đó. Vậy theo @thm:cech-direct-image, các [[higher-direct-image|ảnh trực tiếp bậc cao]] của một bó tựa mạch lạc $\mathcal{H}$ thỏa mãn
$$ \Gamma(V, R^i\pi_\ast\mathcal{H}) = H^i(\mathbb{P}^n_A, \mathcal{H}) . $$ {#eq:cpsp-small}

Gọi $\operatorname{Sym}^m\mathcal{E}$ là bó liên kết với $W \mapsto \operatorname{Sym}^m\Gamma(W, \mathcal{E})$. Trên $V$, bó này tự do với một cơ sở là các đơn thức bậc $m$ theo các $e_j$. Ta đặt $\operatorname{Sym}^m\mathcal{E} = 0$ với $m < 0$. Đặt $\omega_{\mathbb{P}(\mathcal{E})/Y} = \Lambda^{r-1}\Omega_{\mathbb{P}(\mathcal{E})/Y}$.

::: theorem thm:cpsp-projective-bundle (Ảnh trực tiếp trên một phân thớ xạ ảnh) {lean="none: Mathlib không có phân thớ xạ ảnh"}
Cho $Y$ là một lược đồ, $\mathcal{E}$ là một bó tự do địa phương hạng $r \geq 2$ trên $Y$, và $\pi : \mathbb{P}(\mathcal{E}) \to Y$. Cho $m \in \mathbb{Z}$.

1. Ta có $\pi_\ast\mathcal{O}(m) \cong \operatorname{Sym}^m\mathcal{E}$. Nói riêng, $\pi_\ast\mathcal{O}_{\mathbb{P}(\mathcal{E})} = \mathcal{O}_Y$.
2. Ta có $R^i\pi_\ast\mathcal{O}(m) = 0$ với mọi $i \neq 0, r - 1$.
3. Ta có $\omega_{\mathbb{P}(\mathcal{E})/Y} \cong \pi^\ast(\det\mathcal{E}) \otimes \mathcal{O}(-r)$, và các ánh xạ vết của Mục 3.3 dán lại thành một đẳng cấu $R^{r-1}\pi_\ast\omega_{\mathbb{P}(\mathcal{E})/Y} \to \mathcal{O}_Y$.
4. Ta có $R^{r-1}\pi_\ast\mathcal{O}(m) \cong (\operatorname{Sym}^{-m-r}\mathcal{E} \otimes \det\mathcal{E})^\vee$. Bó này bằng $0$ với $m > -r$.
5. Với mọi bó tựa mạch lạc $\mathcal{G}$ trên $Y$, ta có $\pi_\ast\pi^\ast\mathcal{G} = \mathcal{G}$, và $R^i\pi_\ast\pi^\ast\mathcal{G} = 0$ với $i > 0$. Vậy $H^i(\mathbb{P}(\mathcal{E}), \pi^\ast\mathcal{G}) \cong H^i(Y, \mathcal{G})$ với mọi $i \geq 0$.
:::

::: proof
Trong mỗi phần, ta xây dựng một ánh xạ trên $Y$. Theo @eq:cpsp-small, có thể kiểm tra trên các tập mở nhỏ xem ánh xạ đó có là đẳng cấu hay không.

1. Lũy thừa thứ $m$ của thương phổ dụng là một ánh xạ $\pi^\ast\operatorname{Sym}^m\mathcal{E} \to \mathcal{O}(m)$. Nó ứng với một ánh xạ $\operatorname{Sym}^m\mathcal{E} \to \pi_\ast\mathcal{O}(m)$. Trên $V$, đây là ánh xạ $S_m \to H^0(\mathbb{P}^n_A, \mathcal{O}(m))$, một đẳng cấu theo @thm:cpsp-cohomology.
2. Trên $V$, đây là phần 2 của @thm:cpsp-cohomology.
3. Trên $\pi^{-1}(V)$, dãy Euler @eq:cpsp-euler-sequence là
$$ 0 \to \Omega_{\mathbb{P}(\mathcal{E})/Y} \xrightarrow{\ \theta\ } \pi^\ast\mathcal{E} \otimes \mathcal{O}(-1) \xrightarrow{\ \delta\ } \mathcal{O} \to 0 . $$ {#eq:cpsp-relative-euler}
Ở đây $\delta$ là thương phổ dụng, được xoắn với $-1$. Theo quy tắc đạo hàm hợp, $\sum_j \frac{\partial g}{\partial x_j}dx_j = \sum_j \frac{\partial g}{\partial x_j'}dx_j'$ đối với hai cơ sở $x_j$ và $x_j'$ của $S_1$, nên $\theta$ cũng không phụ thuộc vào cơ sở. Do đó các dãy này dán lại được với nhau. Theo @lem:smo-det, ta được $\omega_{\mathbb{P}(\mathcal{E})/Y} \cong \det(\pi^\ast\mathcal{E} \otimes \mathcal{O}(-1)) = \pi^\ast(\det\mathcal{E}) \otimes \mathcal{O}(-r)$. Theo @prop:cpsp-trace, ánh xạ vết $H^n(\mathbb{P}^n_A, \omega) \to A$ là như nhau đối với mọi cơ sở của $\mathcal{E}$ trên $V$. Theo phần 5 của @thm:cpsp-cohomology, ánh xạ vết tương thích với việc chuyển sang các tập $V$ nhỏ hơn. Vậy các đẳng cấu này dán lại được với nhau.

4. Theo phần 3 và @prop:cech-projection, ta có $R^{r-1}\pi_\ast\mathcal{O}(-r) \otimes \det\mathcal{E} \cong \mathcal{O}_Y$. Phép nhân với các lát cắt, như trong @eq:cpsp-action, cho ta
$$ \operatorname{Sym}^{-m-r}\mathcal{E} \otimes R^{r-1}\pi_\ast\mathcal{O}(m) \to R^{r-1}\pi_\ast\mathcal{O}(-r) \cong (\det\mathcal{E})^\vee . $$
Đây là một ánh xạ từ $R^{r-1}\pi_\ast\mathcal{O}(m)$ vào đối ngẫu của $\operatorname{Sym}^{-m-r}\mathcal{E} \otimes \det\mathcal{E}$. Trên $V$, ánh xạ này là một đẳng cấu theo @thm:cpsp-pairing với $-m - n - 1 = -m - r$ thay cho $m$.

5. Trên $V$, đặt $\mathcal{G} = \widetilde{M}$. Khi đó $\pi^\ast\mathcal{G}$ là $\mathcal{O} \otimes_A M$. Phần 1 và phần 2 của @thm:cpsp-cohomology với phép xoắn $0$ cho ta $H^0 = M$ và $H^i = 0$ với $i \neq 0, n$. Theo phần 4 của định lý đó, $H^n(\mathcal{O} \otimes_A M) = H^n(\mathcal{O}) \otimes_A M = 0$. Vậy ánh xạ chính tắc $\mathcal{G} \to \pi_\ast\pi^\ast\mathcal{G}$ là một đẳng cấu, và các $R^i$ bằng $0$ với $i > 0$. Khẳng định cuối cùng là phần 1 của @cor:shfc-leray.
:::

::: example ex:cpsp-ruled (Phân thớ có thớ là đường thẳng)

1. Cho $Y = \mathbb{P}^1_k$ và $\mathcal{E} = \mathcal{O} \oplus \mathcal{O}(e)$ với $e \geq 0$. Theo phần 5, mặt $X = \mathbb{P}(\mathcal{E})$ có $h^0(\mathcal{O}_X) = 1$ và $h^1(\mathcal{O}_X) = h^2(\mathcal{O}_X) = 0$. Theo các phần 1, 2 và 4 và @cor:shfc-leray, $H^i(X, \mathcal{O}(1)) = H^i(\mathbb{P}^1_k, \mathcal{E})$. Vậy $h^0(\mathcal{O}(1)) = e + 2$. Theo phần 4, $R^1\pi_\ast\mathcal{O}(-2) = \mathcal{O}(-e)$.
2. Cho $C$ là một đường cong phẳng bậc $d$ trên $k$, và $\mathcal{E}$ có hạng $2$ trên $C$. Khi đó $h^1(\mathbb{P}(\mathcal{E}), \mathcal{O}) = h^1(C, \mathcal{O}_C) = \frac{(d-1)(d-2)}{2}$ (@prop:cpsp-hypersurface), và $h^2(\mathbb{P}(\mathcal{E}), \mathcal{O}) = h^2(C, \mathcal{O}_C) = 0$. Vậy với $d \geq 3$, mặt này không đẳng cấu với bất kỳ mặt nào trong $\mathbb{P}^3$, vì đối với các mặt đó $h^1(\mathcal{O})$ bằng $0$.
:::

::: check chk:cpsp-projective-bundles

1. Cho $\mathcal{E} = \mathcal{O} \oplus \mathcal{O}(1) \oplus \mathcal{O}(1)$ trên $\mathbb{P}^1$. Tính $\pi_\ast\mathcal{O}(2)$ và $R^2\pi_\ast\mathcal{O}(-4)$ dưới dạng tổng của các bó $\mathcal{O}(a)$.
2. Phần 3 của @thm:cpsp-projective-bundle nói gì nếu $Y = \operatorname{Spec} A$ và $\mathcal{E} = \mathcal{O}_Y^{n+1}$?
3. Tính $h^i(\mathbb{P}^1 \times \mathbb{P}^2, \mathcal{O})$ với mọi $i$ theo hai cách: lần lượt dùng từng phép chiếu.
:::
