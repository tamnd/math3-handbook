---
title: Định lý Ascoli
source: content/G1-topology/12-function-spaces/05-fsp-ascoli.md
source_hash: "c29d2e8d"
translator: agent
reviewed_by: ""
---

N3 đã tìm các tập compact của $C(K)$ với $K$ là một không gian mêtric compact: đó là các tập đóng, bị chặn và đồng liên tục (@thm:asc-arzela-ascoli). Ở đây $X$ là một không gian không có mêtric, và $C(X, \mathbb{R}^n)$ mang tôpô compact-mở. Ta dùng chuẩn $|\cdot|$ của $\mathbb{R}^n$. Định nghĩa [[equicontinuous-family|tính đồng liên tục]] tại một điểm cần một lân cận thay cho một số $\delta$.

Một họ $\mathcal{F} \subseteq C(X, \mathbb{R}^n)$ là *đồng liên tục tại* $x \in X$ khi với mỗi $\varepsilon > 0$ có một lân cận $N$ của $x$ với $|f(y) - f(x)| < \varepsilon$ với mọi $f \in \mathcal{F}$ và $y \in N$. Họ đó là đồng liên tục khi nó đồng liên tục tại mọi điểm. Nó [[pointwise-bounded|bị chặn từng điểm]] khi $\{ f(x) : f \in \mathcal{F} \}$ bị chặn với mỗi $x$. Khi $X$ là một không gian mêtric, đây chính là các định nghĩa của N3 (@def:asc-equicontinuous-at, @def:asc-pointwise-bounded). Chứng minh dựa trên một bổ đề.

::: lemma lem:fsp-equicontinuous-topologies (Hai tôpô trùng nhau)
Trên một họ đồng liên tục $\mathcal{G} \subseteq C(X, \mathbb{R}^n)$, tôpô hội tụ điểm và tôpô compact-mở bằng nhau.
:::

::: proof
Tôpô compact-mở mịn hơn. Ngược lại, cho $f \in \mathcal{G}$, cho $K$ compact và $\varepsilon > 0$. Theo @thm:fsp-compact-open-metric, ta chỉ cần tìm một lân cận hội tụ điểm của $f$ mà các điểm của nó trong $\mathcal{G}$ nằm trong $B_K(f, \varepsilon)$. Mỗi $x \in K$ có một lân cận $N_x$ với $|g(y) - g(x)| < \varepsilon/4$ với mọi $g \in \mathcal{G}$ và $y \in N_x$. Hữu hạn lân cận trong số đó, $N_{x_1}, \dots, N_{x_m}$, phủ $K$. Cho $g \in \mathcal{G}$ với $|g(x_i) - f(x_i)| < \varepsilon/4$ với mọi $i$. Với $y \in K$, lấy $i$ với $y \in N_{x_i}$. Khi đó
$$ |g(y) - f(y)| \le |g(y) - g(x_i)| + |g(x_i) - f(x_i)| + |f(x_i) - f(y)| < \tfrac34 \varepsilon . $$
Vậy $\sup_K |g - f| < \varepsilon$.
:::

::: theorem thm:fsp-ascoli (Định lý Ascoli)
Cho $X$ là một không gian Hausdorff compact địa phương và $\mathcal{F} \subseteq C(X, \mathbb{R}^n)$. Bao đóng của $\mathcal{F}$ trong tôpô compact-mở là compact khi và chỉ khi $\mathcal{F}$ đồng liên tục và bị chặn từng điểm.
:::

::: proof
Cho $\mathcal{F}$ đồng liên tục và bị chặn từng điểm. Gọi $\mathcal{H}$ là bao đóng của $\mathcal{F}$ trong $(\mathbb{R}^n)^X$ với tôpô hội tụ điểm. Cho $x \in X$ và $\varepsilon > 0$, với $N$ như trong định nghĩa ứng với $\varepsilon/2$. Bất đẳng thức $|h(y) - h(x)| \le \varepsilon/2$ là một điều kiện đóng đối với $h$ trong tôpô hội tụ điểm, nên nó đúng với mọi $h \in \mathcal{H}$ và $y \in N$. Vậy $\mathcal{H}$ đồng liên tục, và các phần tử của nó liên tục. Với mỗi $x$, gọi $C_x$ là bao đóng của $\{ f(x) : f \in \mathcal{F} \}$, một tập compact của $\mathbb{R}^n$. Tích $\prod_x C_x$ compact theo @thm:tych-tychonoff, và nó đóng trong $(\mathbb{R}^n)^X$. Tích này chứa $\mathcal{F}$, nên chứa $\mathcal{H}$, và $\mathcal{H}$ compact trong tôpô hội tụ điểm. Theo @lem:fsp-equicontinuous-topologies, $\mathcal{H}$ compact trong $C(X, \mathbb{R}^n)$. Các tập compact của không gian Hausdorff $C(X, \mathbb{R}^n)$ là đóng (@prop:fsp-hausdorff, @thm:tcpt-compact-closed). Vậy bao đóng của $\mathcal{F}$ nằm trong $\mathcal{H}$, và là một tập con đóng của một tập compact nên nó compact.

Ngược lại, gọi $\mathcal{K}$ là bao đóng của $\mathcal{F}$, và giả sử nó compact. Ánh xạ $f \mapsto f(x)$ liên tục, nên $\{ f(x) : f \in \mathcal{K} \}$ compact, và $\mathcal{F}$ bị chặn từng điểm. Cho $x \in X$ và $\varepsilon > 0$. Lấy một tập compact $K$ và một tập mở $U$ với $x \in U \subseteq K$. Các tập $B_K(f, \varepsilon/3)$ với $f \in \mathcal{K}$ là mở theo @thm:fsp-compact-open-metric, và hữu hạn tập trong số đó phủ $\mathcal{K}$, chẳng hạn các tập ứng với $f_1, \dots, f_m$. Mỗi $f_i$ liên tục tại $x$, nên có một lân cận $N \subseteq U$ của $x$ với $|f_i(y) - f_i(x)| < \varepsilon/3$ với mọi $i$ và $y \in N$. Với $f \in \mathcal{F}$, lấy $i$ với $\sup_K |f - f_i| < \varepsilon/3$. Với $y \in N$,
$$ |f(y) - f(x)| \le |f(y) - f_i(y)| + |f_i(y) - f_i(x)| + |f_i(x) - f(x)| < \varepsilon . $$
Vậy $\mathcal{F}$ đồng liên tục tại $x$.
:::

Nửa đầu của chứng minh không dùng điều kiện nào trên $X$. Tính compact địa phương đi vào nửa sau, qua tập compact $K$ quanh $x$. Khi $X$ là một không gian mêtric compact, tôpô compact-mở là tôpô của chuẩn sup (@prop:fsp-comparison), và một họ đồng liên tục bị chặn từng điểm thì bị chặn (@prop:asc-uniform-bound). Vậy @thm:fsp-ascoli cho @thm:asc-arzela-ascoli của N3. Khi không có tính compact, điều kiện thay đổi. Các ánh xạ $f_n(x) = \sin(n x)$ trên $\mathbb{R}$ bị chặn bởi $1$ và không đồng liên tục tại $0$, nên bao đóng của chúng không compact. Mỗi ánh xạ $x \mapsto t x$ với $0 < t \le 1$ không bị chặn trên $\mathbb{R}$, vậy mà họ các ánh xạ này với $t \in [0, 1]$ có bao đóng compact.

::: check chk:fsp-ascoli
1. Họ $\{ x \mapsto x + c : c \in [0, 1] \}$ của $C(\mathbb{R}, \mathbb{R})$ có đồng liên tục không? Bao đóng của nó có compact không?
2. Họ các ánh xạ hằng $x \mapsto c$, $c \in \mathbb{R}$, có bị chặn từng điểm không?
3. Vì sao một dãy hội tụ trong $C(X, \mathbb{R}^n)$, cùng với giới hạn của nó, lập thành một tập compact? Dãy đó có đồng liên tục không?
:::
