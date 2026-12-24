---
title: "Bài tập"
source: content/T5-local-fields/05-extensions/exercises.md
source_hash: "f53ee5d4"
translator: agent
reviewed_by: ""
---

::: exercise exr:lext-root-minus-three {level=1}
Hãy tính $\lvert 1 + \sqrt{-3} \rvert$ trong $\mathbb{Q}_2(\sqrt{-3})$ và trong $\mathbb{Q}_3(\sqrt{-3})$. Sau đó hãy tính $\lvert \sqrt{-3} \rvert$ trong cả hai trường.
:::

::: exercise exr:lext-quartic-polygon {level=1}
Hãy vẽ đa giác Newton của $x^4 + 3x^2 + 27$ trên $\mathbb{Q}_3$. Hãy tìm định giá của bốn nghiệm, và tìm $e$ và $f$ cho mỗi nhân tử bất khả quy.
:::

::: exercise exr:lext-two-quadratic {level=1}
Hãy tìm $e$, $f$, một phần tử đơn trị hóa và một cơ sở của vành định giá trên $\mathbb{Z}_5$ cho $\mathbb{Q}_5(\sqrt2)$ và cho $\mathbb{Q}_5(\sqrt5)$.
:::

::: exercise exr:lext-quintic-valuations {level=1}
Hãy tìm định giá của các nghiệm của $x^5 + 10x^2 + 25$ trên $\mathbb{Q}_5$ và trên $\mathbb{Q}_2$. Các nhân tử bất khả quy trên $\mathbb{Q}_5$ có những bậc nào?
:::

::: exercise exr:lext-dumas {level=2 source=dumas1906}
Cho $K$ là một trường với một định giá rời rạc, đầy đủ hoặc không. Cho $g(x) = a_nx^n + \dots + a_0 \in K[x]$ có đa giác Newton chỉ gồm một cạnh, và cho $v(a_0) - v(a_n)$ nguyên tố cùng nhau với $n$.

1. Hãy chứng tỏ rằng $g(x)$ bất khả quy trên $K$.
2. Hãy suy ra tiêu chuẩn Eisenstein.
3. Hãy chứng tỏ rằng $x^3 + 4x + 4$ bất khả quy trên $\mathbb{Q}$. Tiêu chuẩn Eisenstein với $p = 2$ có áp dụng được cho đa thức này không?
:::

::: exercise exr:lext-exponential {level=2}
Đặt $g_n(x) = 1 + x + \frac{x^2}{2!} + \dots + \frac{x^n}{n!}$.

1. Hãy vẽ đa giác Newton của $g_6(x)$ trên $\mathbb{Q}_2$, và tìm định giá của các nghiệm.
2. Cho $p$ là một ước nguyên tố của $n$. Hãy chứng tỏ rằng mọi nghiệm của $g_n(x)$ trong $\bar{\mathbb{Q}}_p$ có định giá $m$ với $0 < m < \frac1{p - 1}$. Hãy dùng bất đẳng thức $v_p(k!) < \frac k{p - 1}$ với $k \geq 1$.
3. Hãy kết luận rằng $g_n(x)$ không có nghiệm hữu tỉ khi $n \geq 2$.
:::

::: exercise exr:lext-not-equivalent {level=2}
Đa thức $x^2 - 2$ có một nghiệm $c \in \mathbb{Z}_7$ với $c \equiv 3 \pmod 7$. Gọi $\lvert y \rvert_1$ và $\lvert y \rvert_2$ là các giá trị tuyệt đối trên $\mathbb{Q}(\sqrt2)$ nhận được từ giá trị tuyệt đối $7$-adic qua $\sqrt2 \mapsto c$ và $\sqrt2 \mapsto -c$. Hãy chứng tỏ rằng chúng là hai chuẩn không tương đương trên $\mathbb{Q}$-không gian vectơ $\mathbb{Q}(\sqrt2)$. Hãy dùng các lũy thừa của một phần tử.
:::

::: exercise exr:lext-gaussian-tensor {level=2}
Hãy mô tả $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{Q}_p$ với $p = 2, 3, 5$ dưới dạng tích của các trường, cùng với $e$ và $f$. Với $p = 5$, hãy tìm phần tử của tích tensor ứng với $(1, 0) \in \mathbb{Q}_5 \times \mathbb{Q}_5$.
:::

::: exercise exr:lext-krasner-root-two {level=2}
1. Với những số thực $r$ nào, bổ đề Krasner nói rằng mỗi $b \in \bar{\mathbb{Q}}_2$ thỏa mãn $\lvert b - \sqrt2 \rvert < r$ đều có $\sqrt2 \in \mathbb{Q}_2(b)$?
2. Hãy tính $\lvert \sqrt{10} - \sqrt2 \rvert$ trong $\bar{\mathbb{Q}}_2$, và chứng tỏ rằng không thể thay số $r$ lớn nhất trong phần 1 bằng một số lớn hơn.
:::

::: exercise exr:lext-trace-onto {level=2}
Cho $K$ là một trường đầy đủ với một định giá rời rạc, và cho $L/K$ là một mở rộng hữu hạn với $e = 1$ và với mở rộng thặng dư $\ell/k$ tách được. Hãy chứng tỏ rằng vết ánh xạ $\mathcal{O}_L$ lên toàn bộ $\mathcal{O}_K$. Hãy dùng $\mathbb{Q}_2(\sqrt2)$ để chứng tỏ rằng điều này không đúng trong trường hợp tổng quát.
:::

::: exercise exr:lext-one-side {level=3}
Cho $K$ là một trường đầy đủ với một định giá rời rạc $v = v_K$, và cho $g \in K[x]$ là một đa thức bậc $n$ có hệ số cao nhất 1, sao cho đa giác của nó có một cạnh, từ $(0, h)$ đến $(n, 0)$, với $\gcd(h, n) = 1$. Cho $\alpha$ là một nghiệm của $g(x)$.

1. Hãy chứng tỏ rằng $K(\alpha)/K$ có $e = n$ và $f = 1$, và rằng $\alpha^s\pi^t$ là một phần tử đơn trị hóa nếu $sh + tn = 1$.
2. Ngược lại, cho $L/K$ là một mở rộng bậc $n$ với $e = n$, và cho $\alpha \in L$ với $v_L(\alpha)$ nguyên tố cùng nhau với $n$. Hãy chứng tỏ rằng $L = K(\alpha)$, và rằng đa thức tối tiểu của $\alpha$ có một đa giác như trên.
3. Hãy tìm một phần tử đơn trị hóa của $\mathbb{Q}_3(\sqrt[5]{27})$ và đa thức tối tiểu của nó.
:::

::: exercise exr:lext-finitely-between {level=3}
1. Hãy chứng tỏ rằng một mở rộng hữu hạn của $\mathbb{Q}_p$ chỉ có hữu hạn trường con chứa $\mathbb{Q}_p$.
2. Cho $K = \mathbb{F}_p(s)((t))$ và $L = K(\sigma, \tau)$ với $\sigma^p = s$ và $\tau^p = t$. Hãy tìm $e$, $f$ và bậc của $L/K$.
3. Hãy chứng tỏ rằng các trường $K(\sigma + c\tau)$ với $c \in K$ đều khác nhau. Vậy $K$ đầy đủ với một định giá rời rạc, và $L/K$ có vô hạn trường trung gian.
:::

::: exercise exr:lext-fourth-root {level=3}
Cho $L = \mathbb{Q}(\alpha)$ với $\alpha^4 = 2$.

1. Hãy tìm các bổ sung đầy đủ của $L$ tại các chỗ nằm trên $2$, $5$ và $7$, cùng với $e$ và $f$.
2. Hãy tính $\lvert 2 - \alpha \rvert_w$ cho mọi chỗ $w$ nằm trên $2$ và trên $7$, và kiểm tra phần 2 của @cor:lext-local-norm.
:::

::: exercise exr:lext-cp-invariants {level=3}
1. Hãy chứng tỏ rằng $\mathbb{C}_p$ có nhóm giá trị $p^{\mathbb{Q}}$ và trường thặng dư $\bar{\mathbb{F}}_p$.
2. Hãy chứng tỏ rằng các phần tử của $\mathbb{C}_p$ đại số trên $\mathbb{Q}$ trù mật trong $\mathbb{C}_p$. Vậy $\mathbb{C}_p$ có một tập con trù mật đếm được.
3. Hãy chứng tỏ rằng không có hình cầu $\{x : \lvert x \rvert \leq r\}$ nào trong $\mathbb{C}_p$ với $r > 0$ là compact.
:::

::: exercise exr:lext-henselian-unique {level=3}
Cho $K$ là một trường với một giá trị tuyệt đối phi Archimedes và với vành định giá $\mathcal{O}$. Hãy chứng tỏ rằng $\mathcal{O}$ là vành Hensel (@def:lhen-henselian) khi và chỉ khi giá trị tuyệt đối của $K$ chỉ có một cách thác triển lên mỗi mở rộng hữu hạn của $K$.

1. Giả sử các cách thác triển là duy nhất. Hãy chứng tỏ rằng với mọi đa thức bất khả quy $g \in \mathcal{O}[x]$ có hệ số cao nhất 1, rút gọn $\bar g(x)$ là một lũy thừa của một đa thức bất khả quy.
2. Gọi $v$ là chỗ của $K$. Giả sử có ít nhất hai chỗ nằm trên $v$ của một mở rộng Galois hữu hạn $N/K$ với nhóm $G$. Cho $w$ là một trong các chỗ này và $Z$ là trường gồm các phần tử được $D_w$ giữ nguyên. Hãy tìm $b \in Z$ với $\lvert b - 1 \rvert_w < 1$ và $\lvert b \rvert_{w'} < 1$ tại mọi chỗ khác $w'$ nằm trên $v$. Rút gọn của đa thức tối tiểu của $b$ trên $K$ là gì?
:::

::: exercise exr:lext-not-spherical {level=4 source=robert2000}
Một trường phi Archimedes là *đầy đủ cầu* nếu mọi dãy $D_1 \supseteq D_2 \supseteq \dots$ gồm các đĩa đóng $D_n = \{x : \lvert x - a_n \rvert \leq r_n\}$ với $r_n > 0$ đều có một điểm chung.

1. Hãy chứng tỏ rằng một trường đầy đủ với một định giá rời rạc là đầy đủ cầu.
2. Hãy chứng tỏ rằng $\mathbb{C}_p$ không đầy đủ cầu. Hãy dùng một tập con trù mật đếm được $\{c_1, c_2, \dots\}$, và chọn $D_n$ sao cho $c_n \notin D_n$.
:::

::: exercise exr:lext-compute-degrees {level=2 compute=true}
Xét các đa thức $g(x) = x^4 + ax + b$ với $1 \leq a, b \leq 10$. Bỏ qua $x^4 + 4x + 3 = (x + 1)^2(x^2 - 2x + 3)$, đa thức có một nghiệm kép, nên còn lại $99$ đa thức. Với $p = 2$ và $p = 3$, hãy dùng @alg:lext-places để tìm các cặp $(e, f)$ của các nhân tử bất khả quy trên $\mathbb{Q}_p$. Mỗi kiểu xuất hiện bao nhiêu lần? Với những đa thức nào thuật toán không quyết định được, và bạn có thể xử lý chúng như thế nào?
:::

::: exercise exr:lext-lean-spectral {level=2 lean=true}
Trong Lean với Mathlib, cho `K` là một trường định chuẩn phi Archimedes và `L` là một mở rộng đại số. Nếu `K` đầy đủ thì hàm `spectralNorm K L` là giá trị tuyệt đối trong @thm:lext-extension. Hãy chứng minh rằng nó nhận các giá trị đã cho trên `K`, và rằng một phần tử `a : L` với `a ^ 2 = algebraMap K L c` có độ lớn `‖c‖ ^ (1 / 2 : ℝ)`.
:::

::: lean exr:lext-lean-spectral
:::

## Thảo luận

- Hãy giải thích cho một người bạn vì sao $3 + \sqrt2$ có một độ lớn đối với số nguyên tố $2$ và hai độ lớn đối với số nguyên tố $7$. Điều gì xảy ra với số nguyên tố $3$?
- Bổ đề Krasner so sánh khoảng cách đến $a$ với khoảng cách từ $a$ đến các phần tử liên hợp của nó. Hãy vẽ hình cho $\mathbb{C}$ trên $\mathbb{R}$. Bạn phải thêm hệ số nào khi dùng bất đẳng thức tam giác thông thường?
- Đối với $\mathbb{R}$, chỉ cần thêm một căn bậc hai của $-1$ là được một trường đóng đại số. Đối với $\mathbb{Q}_p$, điều gì cản trở việc này, và vì sao ta cần hai bước vô hạn?
- Dự án: hãy chọn một đa thức bậc $4$ với hệ số nguyên, và tìm các nhân tử của nó trên $\mathbb{Q}_p$ với mọi $p < 50$. Hãy lập danh sách các kiểu. Bạn dự đoán nhóm Galois là nhóm nào?
