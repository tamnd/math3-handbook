---
title: Phương trình thuần túy
source: content/A5-galois-theory/08-radicals/02-kumm-pure.md
source_hash: "46fb98ec"
translator: agent
reviewed_by: ""
---

Các phương trình đơn giản nhất được giải bằng căn thức là các phương trình thuần túy $x^n = a$. Mục này tìm nhóm Galois của chúng. Khi trường cơ sở chứa các căn bậc $n$ của đơn vị, nhóm là cyclic. Trên $\mathbb{Q}$ cũng phải ghép thêm các căn của đơn vị, và với $x^5 - 2$ nhóm có cấp 20.

## Trên một trường chứa các căn của đơn vị

Cho $n \geq 1$. Một căn nguyên thủy bậc $n$ của đơn vị trong một trường $K$ là một phần tử $\zeta \in K^\times$ có cấp đúng bằng $n$. Nếu $K$ chứa một phần tử như vậy thì $1, \zeta, \dots, \zeta^{n-1}$ là $n$ nghiệm phân biệt của $x^n - 1$, nên chúng là mọi nghiệm của nó. Trong $\mathbb{C}$ ta lấy $\zeta_n = e^{2\pi i/n}$. Nếu $\alpha^n = a \neq 0$ thì các nghiệm của $x^n - a$ là $\alpha, \zeta\alpha, \dots, \zeta^{n-1}\alpha$.

::: theorem thm:kumm-pure (Phương trình thuần túy trên một trường chứa các căn của đơn vị)
Cho $K$ là một trường có đặc số 0 chứa một căn nguyên thủy bậc $n$ của đơn vị $\zeta$. Cho $a \in K$, $a \neq 0$, và cho $L = K(\alpha)$ với $\alpha^n = a$. Khi đó:

1. $L$ là một trường phân rã của $x^n - a$, và $L/K$ là Galois.
2. Với mỗi $\sigma \in \operatorname{Gal}(L/K)$ có duy nhất một $k_\sigma \in \mathbb{Z}/n$ với $\sigma(\alpha) = \zeta^{k_\sigma}\alpha$. Ánh xạ $\sigma \mapsto k_\sigma$ là một đồng cấu đơn ánh $\operatorname{Gal}(L/K) \to \mathbb{Z}/n$.
3. Vậy $\operatorname{Gal}(L/K)$ là cyclic có cấp $d$ nào đó chia hết $n$, $[L : K] = d$, và $\alpha^d \in K$. Đặc biệt $d = n$ đúng khi $x^n - a$ bất khả quy trên $K$.
:::

::: proof
1. Các nghiệm $\zeta^k\alpha$ đều nằm trong $L$, và chúng phân biệt vì $\alpha \neq 0$. Vậy $L$ là một trường phân rã của đa thức tách được $x^n - a$, và $L/K$ là Galois theo @thm:ftgt-galois-equiv.
2. $\sigma(\alpha)$ là một nghiệm của $x^n - a$, nên $\sigma(\alpha) = \zeta^k\alpha$ với đúng một $k$ modulo $n$. Vì $\sigma$ giữ cố định $\zeta \in K$,
$$ \sigma\tau(\alpha) = \sigma(\zeta^{k_\tau}\alpha) = \zeta^{k_\tau}\zeta^{k_\sigma}\alpha , $$
nên $k_{\sigma\tau} = k_\sigma + k_\tau$. Nếu $k_\sigma = 0$ thì $\sigma$ giữ cố định $\alpha$ và $K$, nên $\sigma$ là ánh xạ đồng nhất trên $L = K(\alpha)$.
3. Một nhóm con của nhóm cyclic $\mathbb{Z}/n$ là cyclic có cấp $d$ chia hết $n$. Khi đó $[L : K] = \lvert\operatorname{Gal}(L/K)\rvert = d$ theo @thm:ftgt-galois-equiv. Cho $\sigma$ sinh ra nhóm. Ảnh $k_\sigma$ của nó có cấp $d$ trong $\mathbb{Z}/n$, nên $dk_\sigma \equiv 0 \pmod n$ và
$$ \sigma(\alpha^d) = \zeta^{dk_\sigma}\alpha^d = \alpha^d . $$
Vậy $\alpha^d$ được cả nhóm giữ cố định, và $\alpha^d \in K$ theo @thm:ftgt-galois-equiv. Cuối cùng, $x^n - a$ bất khả quy đúng khi $\alpha$ có bậc $n$ trên $K$, tức là khi $d = n$.
:::

::: lean thm:kumm-pure
:::

::: definition def:kumm-kummer (Mở rộng Kummer)
Cho $K$ là một trường có đặc số 0 chứa một căn nguyên thủy bậc $n$ của đơn vị. Một mở rộng $K(\alpha)/K$ với $\alpha^n \in K$ là một **mở rộng Kummer** có số mũ $n$.
:::

::: lean def:kumm-kummer
:::

::: example ex:kumm-pure-examples (Ba phương trình thuần túy)
1. Trên $K = \mathbb{Q}(\omega)$, đa thức $x^3 - 2$ bất khả quy: một nghiệm trong $K$ sẽ có bậc không quá 2 trên $\mathbb{Q}$, nhưng $\sqrt[3]{2}$ có bậc 3. Vậy $\operatorname{Gal}(K(\sqrt[3]{2})/K)$ là cyclic cấp 3, sinh bởi $\sqrt[3]{2} \mapsto \omega\sqrt[3]{2}$.
2. Trên $K = \mathbb{Q}(i)$, với $\zeta = i$ và $n = 4$, lấy $a = 4$ và $\alpha = \sqrt 2$. Ở đây $d = 2$, và quả thật $\alpha^2 = 2 \in K$ và $x^4 - 4 = (x^2 - 2)(x^2 + 2)$.
3. Trên $K = \mathbb{Q}(i)$, trường $\mathbb{Q}(\sqrt[4]{2}, i)$ có bậc 8 trên $\mathbb{Q}$ (Chương 6), nên có bậc 4 trên $K$. Vậy $x^4 - 2$ bất khả quy trên $K$, và nhóm là cyclic cấp 4, sinh bởi $\sqrt[4]{2} \mapsto i\sqrt[4]{2}$.
:::

## Phương trình $x^5 = 2$ trên các số hữu tỉ

Trên $\mathbb{Q}$ thiếu các căn của đơn vị, và nhóm lớn lên. Cho $\alpha = \sqrt[5]{2}$ là căn bậc năm thực và $\zeta = \zeta_5$. Năm nghiệm của $x^5 - 2$ là $\alpha_k = \zeta^k\alpha$ với $k \in \mathbb{Z}/5$, các đỉnh của một ngũ giác đều (@fig:kumm-x5-minus-2-roots).

::: figure fig:kumm-x5-minus-2-roots {fig=a5-kumm-x5-minus-2-roots width=0.7}
Năm nghiệm $\alpha_k = \zeta^k\alpha$ của $x^5 - 2$ tạo thành một ngũ giác đều trên đường tròn bán kính $\alpha = \sqrt[5]{2} \approx 1.1487$. Nghiệm thực $\alpha_0$ nằm trên nửa trục dương. Phép liên hợp phức đổi chỗ $\alpha_1$ với $\alpha_4$ và $\alpha_2$ với $\alpha_3$.
:::

::: proposition prop:kumm-x5-minus-2 (Nhóm Galois của x⁵ − 2) {lean="none: phát biểu là một phép tính trong trường phân rã của x^5 - 2 trên Q, mà Mathlib không thực hiện"}
Trường phân rã $L = \mathbb{Q}(\alpha, \zeta)$ của $x^5 - 2$ có bậc 20 trên $\mathbb{Q}$. Mỗi $\sigma \in \operatorname{Gal}(L/\mathbb{Q})$ có $\sigma(\zeta) = \zeta^a$ và $\sigma(\alpha) = \zeta^b\alpha$ với $a \in (\mathbb{Z}/5)^\times$ và $b \in \mathbb{Z}/5$ nào đó, và khi đó $\sigma(\alpha_k) = \alpha_{ak + b}$. Ánh xạ gửi $\sigma$ tới $k \mapsto ak + b$ là một đẳng cấu từ $\operatorname{Gal}(L/\mathbb{Q})$ lên nhóm $F_{20}$ gồm các ánh xạ $k \mapsto ak + b$ của $\mathbb{Z}/5$ với $a \neq 0$.
:::

::: proof
Theo tiêu chuẩn Eisenstein tại 2 (@thm:irrt-eisenstein), $x^5 - 2$ bất khả quy, nên $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 5$. Theo @lem:rcc-prime-power, $[\mathbb{Q}(\zeta) : \mathbb{Q}] = 4$. Cả hai đều chia hết $[L : \mathbb{Q}]$ theo công thức tháp, nên 20 chia hết nó. Nhưng $L = \mathbb{Q}(\zeta)(\alpha)$, và $\alpha$ có bậc không quá 5 trên $\mathbb{Q}(\zeta)$, nên $[L : \mathbb{Q}] \leq 20$. Do đó $[L : \mathbb{Q}] = 20$, và nhóm Galois $G$ có 20 phần tử.

Mỗi $\sigma \in G$ gửi $\zeta$ tới một căn nguyên thủy bậc năm của đơn vị, $\zeta^a$ với $a \neq 0$, và gửi $\alpha$ tới một nghiệm $\zeta^b\alpha$. Khi đó $\sigma(\alpha_k) = \sigma(\zeta)^k\sigma(\alpha) = \zeta^{ak + b}\alpha = \alpha_{ak + b}$. Vậy $\sigma$ tác động lên các chỉ số bởi $k \mapsto ak + b$. Đây là một đồng cấu, vì hợp các tự đẳng cấu thì hợp các tác động của chúng lên các nghiệm. Nó là đơn ánh, vì $\sigma$ được xác định bởi $\sigma(\alpha)$ và $\sigma(\zeta)$. Cả hai nhóm đều có 20 phần tử, nên nó là một đẳng cấu.
:::

Nhóm $F_{20}$ có một nhóm con chuẩn tắc $T = \{k \mapsto k + b\}$ gồm các phép tịnh tiến, cyclic cấp 5, và $F_{20}/T \cong (\mathbb{Z}/5)^\times$ là cyclic cấp 4. Vậy $F_{20}$ giải được, với dãy dẫn xuất $F_{20} \supset T \supset 1$. Sai khác liên hợp, các nhóm con của nó là nhóm tầm thường, $\{k \mapsto \pm k\}$ cấp 2, $\{k \mapsto ak\}$ cấp 4, $T$ cấp 5, $D_5 = \{k \mapsto \pm k + b\}$ cấp 10, và chính $F_{20}$. Theo định lý cơ bản, mỗi nhóm con có một trường cố định:

- các ánh xạ $k \mapsto ak$ giữ cố định $\alpha_0 = \alpha$, và chúng có cấp 4 $= [L : \mathbb{Q}(\alpha)]$, nên chúng giữ cố định đúng $\mathbb{Q}(\alpha)$;
- các phép tịnh tiến giữ cố định $\zeta$, nên chúng giữ cố định $\mathbb{Q}(\zeta)$, có bậc 4 $= 20/5$;
- $D_5$ giữ cố định $\sqrt 5 = \zeta - \zeta^2 - \zeta^3 + \zeta^4$, vì $a = \pm 1$ gửi $\{\zeta, \zeta^4\}$ và $\{\zeta^2, \zeta^3\}$ vào chính chúng, nên $D_5$ giữ cố định $\mathbb{Q}(\sqrt 5)$;
- các ánh xạ $k \mapsto \pm k$ giữ cố định $\alpha$ và $\sqrt 5$, nên chúng giữ cố định $\mathbb{Q}(\alpha, \sqrt 5)$, có bậc $10$.

Ánh xạ $k \mapsto -k$ là phép liên hợp phức. @fig:kumm-f20-lattices vẽ hai dàn.

::: figure fig:kumm-f20-lattices {fig=a5-kumm-f20-lattices width=0.95}
Trái: các nhóm con của $F_{20}$ sai khác liên hợp, với cấp của chúng, các nhóm con chuẩn tắc $1$, $T$, $D_5$ và $F_{20}$ được đánh dấu. Phải: các trường tương ứng nằm giữa $\mathbb{Q}$ và $L = \mathbb{Q}(\sqrt[5]{2}, \zeta_5)$, với bậc của chúng trên $\mathbb{Q}$. Nhóm con cấp 4 ứng với $\mathbb{Q}(\sqrt[5]{2})$, và năm liên hợp của nó ứng với năm trường $\mathbb{Q}(\alpha_k)$.
:::

Cùng lập luận đó đúng với mọi $n$ và mọi $a \neq 0$ trong một trường $K$ có đặc số 0. Cho $\alpha$ là một nghiệm của $x^n - a$, cho $\zeta$ là một căn nguyên thủy bậc $n$ của đơn vị, và cho $\alpha_k = \zeta^k\alpha$. Khi đó mỗi tự đẳng cấu của $K(\alpha, \zeta)$ trên $K$ tác động lên các chỉ số bởi $k \mapsto ck + b$, với $c \in (\mathbb{Z}/n)^\times$ và $b \in \mathbb{Z}/n$. Vậy nhóm Galois của $x^n - a$ là một nhóm con của nhóm các ánh xạ này, tức là [[semidirect-product|tích nửa trực tiếp]] $\mathbb{Z}/n \rtimes (\mathbb{Z}/n)^\times$ của A3. Nhóm đó giải được, với các phép tịnh tiến là một nhóm con chuẩn tắc abel và một thương abel. Vậy nhóm Galois của mọi phương trình thuần túy đều giải được (@thm:solv-closure).

::: check chk:kumm-pure
1. Nhóm Galois của $x^3 - 5$ trên $\mathbb{Q}(\omega)$ là gì? Của $x^3 - 8$ thì sao?
2. Trên $\mathbb{Q}(i)$, tìm $d$ với $x^4 + 4$, và kiểm tra rằng $\alpha^d \in \mathbb{Q}(i)$ với một nghiệm $\alpha$.
3. Trong $F_{20}$, tính hợp của $k \mapsto 2k + 1$ và $k \mapsto 3k$ theo cả hai thứ tự.
:::
