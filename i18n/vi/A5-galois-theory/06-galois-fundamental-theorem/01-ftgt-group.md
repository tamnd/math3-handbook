---
title: Nhóm Galois
source: content/A5-galois-theory/06-galois-fundamental-theorem/01-ftgt-group.md
source_hash: "eb1e2026"
translator: agent
reviewed_by: ""
---

Chương 2 gắn với mỗi mở rộng $L/K$ nhóm $\operatorname{Aut}(L/K)$ gồm các tự đẳng cấu giữ cố định $K$. Khi $L$ là một trường phân rã, nhóm hoán vị các nghiệm, và một hoán vị các nghiệm xác định tự đẳng cấu (@prop:splf-roots-permuted). Chương này nghiên cứu nhóm đó với các mở rộng mà ở đó nó lớn nhất có thể. Ta bắt đầu với một cái tên và bốn ví dụ mà chương sẽ quay lại.

## Nhóm của một mở rộng

::: definition def:ftgt-galois-group (Nhóm Galois)
Cho $L/K$ là một mở rộng hữu hạn. **Nhóm Galois** của $L/K$ là nhóm
$$ \operatorname{Gal}(L/K) = \operatorname{Aut}(L/K) $$
gồm các tự đẳng cấu trường của $L$ giữ cố định mọi phần tử của $K$, với phép hợp thành.
:::

::: lean def:ftgt-galois-group
:::

Cái tên chủ yếu được dùng khi $L/K$ là một mở rộng Galois, định nghĩa ở @sec:ftgt-galois, và một số sách chỉ dùng nó cho trường hợp đó. Với các mở rộng khác, nhóm quá nhỏ để nói được nhiều. Với $L = \mathbb{Q}(\sqrt[3]{2})$, nhóm là tầm thường (@ex:splf-cbrt2-trivial), dù $[L : \mathbb{Q}] = 3$. Theo @prop:sepn-aut-equality, luôn có $\lvert\operatorname{Gal}(L/K)\rvert \le [L : K]$, với dấu bằng đúng khi $L/K$ chuẩn tắc và tách được.

Một phần tử của $\operatorname{Gal}(L/K)$ là một ánh xạ tuyến tính của $L$ xem như một không gian vectơ trên $K$, vì nó giữ cố định các vô hướng. Nó cũng bảo toàn tích. Vậy nó vừa là một tự đẳng cấu vành vừa là một ánh xạ $K$-tuyến tính, và cả hai cách nhìn đều hữu ích. Cách nhìn tuyến tính cho cận $\lvert\operatorname{Gal}(L/K)\rvert \le [L : K]$ một chứng minh thứ hai, bằng định lý Dedekind về tính độc lập (@exr:ftgt-dedekind-embeddings).

## Nhóm của một đa thức

Trong thực hành, phần lớn các nhóm Galois đến từ một đa thức. Trường phân rã là duy nhất sai khác một đẳng cấu, nên nhóm cũng vậy.

::: definition def:ftgt-poly-group (Nhóm Galois của một đa thức)
Cho $f \in K[x]$ là một đa thức tách được và $L$ là một trường phân rã của $f$ trên $K$. **Nhóm Galois của một đa thức** $f$ trên $K$ là $\operatorname{Gal}(f) = \operatorname{Gal}(L/K)$. Khi trường cơ sở quan trọng, ta viết $\operatorname{Gal}_K(f)$.
:::

::: lean def:ftgt-poly-group
:::

Một trường phân rã khác $L'$ cho một nhóm đẳng cấu: một đẳng cấu $\varphi \colon L \to L'$ trên $K$ tồn tại theo @thm:splf-uniqueness, và $\sigma \mapsto \varphi\sigma\varphi^{-1}$ là một đẳng cấu từ $\operatorname{Gal}(L/K)$ lên $\operatorname{Gal}(L'/K)$.

Đánh số các nghiệm của $f$ trong $L$ là $\alpha_1, \dots, \alpha_n$. Mỗi $\sigma \in \operatorname{Gal}(f)$ gửi một nghiệm tới một nghiệm, nên có một hoán vị $\pi_\sigma$ của $\{1, \dots, n\}$ với
$$ \sigma(\alpha_i) = \alpha_{\pi_\sigma(i)}, \qquad i = 1, \dots, n . $$
Theo phần 3 của @prop:splf-roots-permuted, $\sigma \mapsto \pi_\sigma$ là một đơn cấu $\operatorname{Gal}(f) \to S_n$. Vậy $\operatorname{Gal}(f)$ là một nhóm hoán vị các nghiệm, và cấp của nó chia hết $n!$. Một cách đánh số khác của các nghiệm thay đổi ảnh bởi một phép liên hợp trong $S_n$, nên ảnh được xác định sai khác một phép liên hợp.

Nhóm tác động lên tập các nghiệm, và tác động này có các quỹ đạo (A3, @def:act-orbit). Các quỹ đạo là các tập nghiệm của các nhân tử bất khả quy.

::: proposition prop:ftgt-transitive (Bất khả quy nghĩa là bắc cầu)
Cho $f \in K[x]$ tách được bậc $n$, với các nghiệm $\alpha_1, \dots, \alpha_n$ trong một trường phân rã $L$, và $G = \operatorname{Gal}(f)$.

1. Nếu $g$ là một nhân tử bất khả quy của $f$ trong $K[x]$ thì các nghiệm của $g$ tạo thành một quỹ đạo của $G$.
2. $f$ bất khả quy trên $K$ đúng khi $G$ tác động bắc cầu lên các nghiệm của $f$.
3. Nếu $f$ bất khả quy thì $n$ chia hết $\lvert G\rvert$.
:::

::: proof
1. Cho $\alpha, \beta$ là các nghiệm của $g$. Theo @thm:splf-extension, có một đẳng cấu $K(\alpha) \to K(\beta)$ trên $K$ với $\alpha \mapsto \beta$. Trường $L$ là một trường phân rã của $f$ trên cả $K(\alpha)$ lẫn $K(\beta)$, nên theo @thm:splf-uniqueness, đẳng cấu này mở rộng thành một tự đẳng cấu $\sigma$ của $L$. Nó giữ cố định $K$, nên $\sigma \in G$, và $\sigma(\alpha) = \beta$. Vậy các nghiệm của $g$ nằm trong một quỹ đạo. Ngược lại, mọi $\sigma \in G$ gửi một nghiệm của $g$ tới một nghiệm của $g$ (@prop:splf-roots-permuted). Vậy quỹ đạo đúng bằng tập các nghiệm của $g$.
2. Nếu $f$ bất khả quy, phần 1 với $g = f$ nói rằng tác động là bắc cầu. Giả sử $f = gh$ với $g, h$ có bậc dương, và cho $g_1$ là một nhân tử bất khả quy của $g$. Theo phần 1, các nghiệm của $g_1$ tạo thành một quỹ đạo. Vì $f$ tách được, các nghiệm của $h$ không là nghiệm của $g_1$. Vậy quỹ đạo không phải là toàn bộ tập nghiệm, và tác động không bắc cầu.
3. Theo định lý quỹ đạo-nhóm con ổn định (A3, @thm:act-orbit-stabilizer), $\lvert G\rvert$ bằng $n$ nhân với cấp của nhóm con ổn định của $\alpha_1$.
:::

::: lean prop:ftgt-transitive
:::

Vậy một nhóm hoán vị [[transitive-action|bắc cầu]] là dấu hiệu của một đa thức bất khả quy. Với $f = x^4 - x - 1$ của @ex:rcc-quartic, nhóm là một nhóm con bắc cầu của $S_4$, và cấp của nó là một bội của 4. Chương 10 chỉ ra rằng nó là toàn bộ $S_4$.

::: pitfall pit:ftgt-transitive-not-all (Bắc cầu không có nghĩa là mọi hoán vị)
Một nhóm hoán vị bắc cầu các nghiệm có thể nhỏ hơn $S_n$ rất nhiều. Với $x^4 + 1$ trên $\mathbb{Q}$, một đa thức bậc bốn bất khả quy, nhóm có cấp 4, không phải 24 (@ex:splf-x4-plus-1). Các phần tử của nó gửi $\zeta_8$ tới $\zeta_8^k$ với $k = 1, 3, 5, 7$, và $k^2 \equiv 1 \pmod 8$, nên mỗi phần tử có cấp không quá 2 và nhóm là $V_4$. Mỗi phần tử khác phần tử đơn vị di chuyển cả bốn nghiệm.
:::

## Bốn ví dụ

Bốn nhóm dưới đây quay lại trong mọi mục của chương.

::: example ex:ftgt-four-groups (Bốn nhóm Galois)
1. $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, trường phân rã của $(x^2 - 2)(x^2 - 3)$. Nhóm của nó là nhóm bốn Klein $V_4$ (@ex:splf-v4). Ta viết $\sigma$ cho tự đẳng cấu với $\sqrt 2 \mapsto -\sqrt 2$, $\sqrt 3 \mapsto \sqrt 3$, và $\tau$ cho tự đẳng cấu với $\sqrt 2 \mapsto \sqrt 2$, $\sqrt 3 \mapsto -\sqrt 3$. Khi đó $V_4 = \{1, \sigma, \tau, \sigma\tau\}$. Đa thức là khả quy, và nhóm có hai quỹ đạo $\{\pm\sqrt 2\}$ và $\{\pm\sqrt 3\}$ trên bốn nghiệm.
2. $L = \mathbb{Q}(\theta, \omega)$ với $\theta = \sqrt[3]{2}$ và $\omega = e^{2\pi i/3}$, trường phân rã của $x^3 - 2$. Nhóm của nó là toàn bộ $S_3$, sinh bởi $\rho \colon \theta \mapsto \omega\theta$, $\omega \mapsto \omega$ và phép liên hợp phức $\kappa$ (@prop:splf-cbrt2-s3). Nó tác động lên các nghiệm $\theta, \omega\theta, \omega^2\theta$ như các phép đối xứng của một tam giác (@fig:splf-s3-triangle).
3. $L = \mathbb{F}_{p^n}$, trường hữu hạn có $p^n$ phần tử, trên $\mathbb{F}_p$. Chương 5 chỉ ra rằng $L$ là trường phân rã của $x^{p^n} - x$, đa thức có các nghiệm phân biệt, và nhóm của nó là nhóm cyclic cấp $n$. Nó sinh bởi ánh xạ Frobenius $a \mapsto a^p$.
4. $L = \mathbb{Q}(\zeta)$ với $\zeta = e^{2\pi i/7}$, trường phân rã của $x^7 - 1$. Nhóm của nó là nhóm các phần tử khả nghịch $(\mathbb{Z}/7)^\times$, nhóm cyclic cấp 6. Chứng minh ở ngay dưới đây.
:::

::: example ex:ftgt-zeta7 (Nhóm của các căn bậc bảy của đơn vị)
Cho $\zeta = e^{2\pi i/7}$ và $L = \mathbb{Q}(\zeta)$. Các nghiệm của $x^7 - 1$ là các lũy thừa $\zeta^k$, nên $L$ là trường phân rã của nó. Khi đó $\zeta$ là một nghiệm của $1 + x + \dots + x^6$, đa thức có bậc 6 trên $\mathbb{Q}$ theo @lem:rcc-prime-power, nên đây là đa thức tối tiểu của nó, và $[L : \mathbb{Q}] = 6$. Một tự đẳng cấu $\sigma$ gửi $\zeta$ tới một nghiệm của đa thức này, nên $\sigma(\zeta) = \zeta^a$ với một $a \in \{1, \dots, 6\}$ nào đó, và $a$ xác định $\sigma$. Ta viết $\sigma_a$ cho nó.

Vì các nghiệm của $x^7 - 1$ phân biệt, @thm:splf-aut-bound cho $\lvert\operatorname{Gal}(L/\mathbb{Q})\rvert = 6$. Vậy cả sáu $\sigma_a$ đều tồn tại. Chúng hợp thành theo $\sigma_a\sigma_b(\zeta) = \sigma_a(\zeta^b) = \zeta^{ab}$, nên $\sigma_a \mapsto a \bmod 7$ là một đẳng cấu lên $(\mathbb{Z}/7)^\times$. Các lũy thừa của 3 modulo 7 là $3, 2, 6, 4, 5, 1$, nên nhóm là cyclic, sinh bởi $\sigma_3$.
:::

Bốn nhóm có cấp 4, 6, $n$ và 6, và trong mỗi trường hợp cấp bằng bậc $[L : K]$. Đẳng thức đó là điều làm cho các mở rộng này là Galois, và @sec:ftgt-galois lấy nó làm một trong bốn định nghĩa tương đương. Trong hai ví dụ đầu, nhóm sinh bởi các tự đẳng cấu di chuyển từng phần tử sinh của $L$ một. Trong hai ví dụ cuối, nhóm sinh bởi một phần tử, nên mọi nhóm con là cyclic và có một nhóm con cho mỗi ước của cấp.

::: pitfall pit:ftgt-depends-on-base (Nhóm phụ thuộc vào trường cơ sở)
$\operatorname{Gal}(f)$ phụ thuộc vào trường $K$ mà $f$ được xét trên đó. Trên $\mathbb{Q}$, $x^2 - 3$ có nhóm $\mathbb{Z}/2$. Trên $\mathbb{Q}(\sqrt 3)$, cùng đa thức đó phân rã, và nhóm của nó là tầm thường. Trên $\mathbb{Q}(\omega)$, nhóm của $x^3 - 2$ là $\langle\rho\rangle \cong \mathbb{Z}/3$, không phải $S_3$, vì $\kappa$ di chuyển $\omega$.
:::

::: check chk:ftgt-group
1. $\operatorname{Gal}_{\mathbb{Q}}(x^2 + 1)$ là gì, và nó tác động lên các nghiệm thế nào? $\operatorname{Gal}_{\mathbb{R}}(x^2 + 1)$ là gì?
2. Trong $\operatorname{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q})$ với $\zeta = e^{2\pi i/7}$, $\sigma_a$ nào là phép liên hợp phức? Cấp của nó là bao nhiêu?
3. Đa thức $(x^2 - 2)(x^2 - 3)$ là khả quy. @prop:ftgt-transitive nhận ra điều này thế nào?
:::
