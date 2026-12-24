---
title: Điểm bất động và các kiểu
source: content/N5-complex-analysis/09-conformal/06-conf-types.md
source_hash: "63e49e5e"
translator: agent
reviewed_by: ""
---

Một ánh xạ Möbius được xác định bởi ba điểm, và ánh xạ đồng nhất là ánh xạ duy nhất có ba điểm bất động. Vậy mọi ánh xạ Möbius khác có một hoặc hai điểm bất động trong $\hat{\mathbb{C}}$, và các điểm bất động quyết định ánh xạ trông như thế nào.

## Điểm bất động

Cho $T(z) = \frac{az + b}{cz + d}$ với $ad - bc = 1$, và giả sử $T$ không phải là ánh xạ đồng nhất. Một điểm $z \in \mathbb{C}$ là bất động khi $cz^2 + (d - a) z - b = 0$. Nếu $c \ne 0$, phương trình bậc hai này có các nghiệm
$$ z = \frac{a - d \pm \sqrt{(a + d)^2 - 4}}{2c} , $$ {#eq:conf-fixed-points}
và $\infty$ không bất động. Nếu $c = 0$, thì $\infty$ bất động, và $T(z) = \frac{a}{d} z + \frac{b}{d}$ có thêm một điểm bất động khi $a \ne d$. Trong cả hai trường hợp, $T$ có đúng một điểm bất động khi $(a + d)^2 = 4$, và có hai điểm bất động trong các trường hợp còn lại. Số $\tau = a + d$ là [[trace|vết]] của ma trận. Nó được xác định sai khác một dấu, nên $\tau^2$ chỉ phụ thuộc vào $T$.

## Dạng chuẩn tắc

Nếu $T$ có hai điểm bất động $p$ và $q$ trong $\mathbb{C}$, đặt $S(z) = \frac{z - p}{z - q}$, ánh xạ này gửi $p$ tới $0$ và $q$ tới $\infty$. Khi đó $S \circ T \circ S^{-1}$ giữ cố định $0$ và $\infty$, nên nó là một ánh xạ $w \mapsto k w$ với $k \ne 0$, $k \ne 1$. Theo $T$,
$$ \frac{T(z) - p}{T(z) - q} = k \, \frac{z - p}{z - q} . $$ {#eq:conf-normal-two}
Số $k$ là hệ số nhân của $T$ tại $p$. Nếu $T$ có một điểm bất động $p \in \mathbb{C}$, đặt $S(z) = \frac{1}{z - p}$. Khi đó $S \circ T \circ S^{-1}$ chỉ giữ cố định $\infty$, nên nó là một phép tịnh tiến $w \mapsto w + \beta$ với $\beta \ne 0$, và
$$ \frac{1}{T(z) - p} = \frac{1}{z - p} + \beta . $$ {#eq:conf-normal-one}
Khi một điểm bất động là $\infty$, ta dùng $S(z) = z - p$ thay cho các ánh xạ này.

Vết tìm được hệ số nhân mà không cần các điểm bất động. Ánh xạ $w \mapsto k w$ có ma trận $\operatorname{diag}(\sqrt k, 1/\sqrt k)$ với định thức $1$. Phép liên hợp không làm thay đổi vết của một ma trận, nên
$$ \tau^2 = \Big( \sqrt k + \frac{1}{\sqrt k} \Big)^2 = k + 2 + \frac1k . $$ {#eq:conf-trace-multiplier}
Hai nghiệm của phương trình này theo $k$ là $k$ và $\frac1k$, các hệ số nhân tại $p$ và tại $q$.

::: theorem thm:conf-types (Các kiểu ánh xạ Möbius) {lean="none: Mathlib has the types of matrices but not the normal forms up to conjugation"}
Cho $T$ là một ánh xạ Möbius khác ánh xạ đồng nhất, với một ma trận có định thức $1$ và vết $\tau$. Khi đó $T$ thuộc đúng một trong các kiểu sau.

1. Parabolic: $\tau^2 = 4$. Khi đó $T$ có một điểm bất động, và nó liên hợp với một phép tịnh tiến.
2. Eliptic: $\tau^2$ thực và $0 \le \tau^2 < 4$. Khi đó hệ số nhân là $k = e^{i\alpha}$ với $0 < \alpha < 2\pi$, và $T$ liên hợp với một phép quay.
3. Hyperbolic: $\tau^2$ thực và $\tau^2 > 4$. Khi đó hệ số nhân $k$ là số thực dương, và $T$ liên hợp với một phép co giãn.
4. Loxodromic: $\tau^2$ không thuộc $[0, \infty)$. Khi đó $|k| \ne 1$ và $k$ không phải là một số dương, và $T$ liên hợp với một phép quay kết hợp với một phép co giãn.
:::

::: proof
Phần 1 là phép đếm số điểm bất động ở trên. Trong các trường hợp còn lại, theo @eq:conf-trace-multiplier, $t = k + \frac{1}{k} = \tau^2 - 2$, và $k, \frac1k$ là các nghiệm của $k^2 - t k + 1 = 0$. Nếu $t = 2\cos\alpha$ với $0 < \alpha < 2\pi$, các nghiệm là $e^{\pm i\alpha}$. Điều này bao gồm các $t$ thực trong $[-2, 2)$, tức là $\tau^2 \in [0, 4)$. Nếu $t > 2$ là số thực, các nghiệm là số dương, và chúng khác $1$. Ngược lại, nếu $|k| = 1$, thì $t = 2 \operatorname{Re} k$ nằm trong $[-2, 2]$, và nếu $k > 0$, thì $t \ge 2$. Vậy trong trường hợp còn lại, $t$ không thực hoặc $t < -2$, hệ số nhân có $|k| \ne 1$ và không phải là số dương.
:::

Một số sách gọi mọi ánh xạ có $|k| \ne 1$ là loxodromic, khi đó các ánh xạ hyperbolic là các ánh xạ loxodromic thuộc một loại đặc biệt. Với một ma trận thực, $\tau^2$ là số thực không âm, nên các tự đẳng cấu của $\mathbb{H}$ không bao giờ là loxodromic.

## Phép lặp

Dạng chuẩn tắc tính được các phép lặp $T^n = T \circ \dots \circ T$. Theo @eq:conf-normal-two, $S \circ T^n \circ S^{-1}$ là $w \mapsto k^n w$. Nếu $|k| < 1$, thì $k^n w \to 0$ với mọi $w \ne \infty$, nên $T^n(z) \to p$ với mọi $z \ne q$. Điểm $p$ hút và $q$ đẩy. Nếu $|k| = 1$, các điểm di chuyển trên các đường tròn mà trên đó $|S(z)|$ không đổi, đó là các đường tròn Apollonius của $p$ và $q$. Theo @eq:conf-normal-one, một ánh xạ parabolic có $T^n(z) \to p$ với mọi $z$, nhưng chậm hơn, cỡ $\frac{1}{n\beta}$.

@fig:conf-types cho thấy các quỹ đạo của một ánh xạ eliptic và của một ánh xạ hyperbolic với các điểm bất động $\pm 1$. Trong trường hợp eliptic, mỗi quỹ đạo nằm trên một đường tròn bao quanh một điểm bất động. Trong trường hợp hyperbolic, mỗi quỹ đạo chạy dọc một cung của một đường tròn đi qua cả hai điểm bất động, từ $-1$ tới $1$.

::: figure fig:conf-types {fig=n5-conf-types width=0.66 panels=2}
(a) Ánh xạ eliptic với các điểm bất động $1$ và $-1$ và hệ số nhân $e^{i\pi/6}$. Các quỹ đạo của $0.4$, $1.8$ và $-1.8$ có chu kỳ $12$ và nằm trên các đường tròn $|z - 1| = \lambda |z + 1|$ với $\lambda = \frac37, \frac27, \frac72$. (b) Ánh xạ hyperbolic với cùng các điểm bất động và hệ số nhân $k = \frac23$ tại $1$. Các quỹ đạo của $-0.95 \pm 0.4i$ và $-0.9 \pm 1.2i$ di chuyển dọc các đường tròn qua $\pm 1$ về phía $1$.
:::

::: check chk:conf-types
1. Tìm các điểm bất động và kiểu của $z \mapsto \frac{1}{z}$ và của $z \mapsto -\frac{1}{z}$.
2. Tìm kiểu của $z \mapsto \frac{z}{z + 1}$, và tính phép lặp thứ $n$ của nó.
3. Tìm kiểu của $z \mapsto 2iz + 1$.
:::
