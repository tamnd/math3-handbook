---
title: "Không gian vành địa phương"
source: content/G13-schemes/01-locally-ringed-spaces/06-lrs-local.md
source_hash: "04987eb3"
translator: agent
reviewed_by: ""
---

## Các giá trị cần một iđêan tối đại

Thớ của một không gian vành tổng quát có thể có nhiều iđêan tối đại hoặc không có iđêan tối đại nào. Ta đòi hỏi có đúng một, như trong một không gian với các hàm.

Nhắc lại từ A6 rằng một vành giao hoán $A$ là một [[local-ring|vành địa phương]] khi $A \ne 0$ và tổng của hai phần tử không khả nghịch là không khả nghịch (@def:flen-local-ring). Khi đó các phần tử không khả nghịch lập thành một iđêan $\mathfrak{m}_A$, và đây là iđêan tối đại duy nhất (@prop:flen-local-ideal). Ngược lại, một vành có đúng một iđêan tối đại $\mathfrak{m}$ là vành địa phương. Lý do là mỗi phần tử không khả nghịch nằm trong một iđêan tối đại (@cor:rquo-nonunit-maximal), và do đó nằm trong $\mathfrak{m}$.

::: definition def:lrs-local-hom (Đồng cấu địa phương)
Cho $A$ và $B$ là các vành địa phương với các iđêan tối đại $\mathfrak{m}_A$ và $\mathfrak{m}_B$. Một đồng cấu vành $\varphi : A \to B$ là một **đồng cấu địa phương giữa các vành địa phương** nếu $\varphi(\mathfrak{m}_A) \subseteq \mathfrak{m}_B$.
:::

::: lean def:lrs-local-hom
:::

::: lemma lem:lrs-local-hom (Ba dạng của điều kiện)
Với một đồng cấu $\varphi : A \to B$ giữa các vành địa phương, các điều sau tương đương.

1. Đồng cấu $\varphi$ là địa phương.
2. Ta có $\varphi^{-1}(\mathfrak{m}_B) = \mathfrak{m}_A$.
3. Nếu $\varphi(a)$ là phần tử khả nghịch của $B$ thì $a$ là phần tử khả nghịch của $A$.

Trong trường hợp này, $\varphi$ cảm sinh một đồng cấu trường $A/\mathfrak{m}_A \to B/\mathfrak{m}_B$.
:::

::: proof
Mọi đồng cấu vành gửi các phần tử khả nghịch đến các phần tử khả nghịch. Vậy $\varphi^{-1}(\mathfrak{m}_B)$ không chứa phần tử khả nghịch nào, và $\varphi^{-1}(\mathfrak{m}_B) \subseteq \mathfrak{m}_A$. Điều kiện 1 là bao hàm còn lại, nên các điều kiện 1 và 2 tương đương. Bao hàm này nói rằng nếu $a$ không khả nghịch thì $\varphi(a)$ không khả nghịch, và đó là điều kiện 3. Khẳng định cuối suy ra từ $\varphi(\mathfrak{m}_A) \subseteq \mathfrak{m}_B$.
:::

::: lean lem:lrs-local-hom
:::

Phép bao hàm $\mathbb{Z}_{(p)} \to \mathbb{Q}$ không phải là đồng cấu địa phương, vì $p$ trở thành phần tử khả nghịch. Phép rút gọn $\mathbb{Z}_{(p)} \to \mathbb{F}_p$ là địa phương.

::: definition def:lrs-locally-ringed (Không gian vành địa phương)
Một **không gian vành địa phương** là một không gian vành $(X, \mathcal{O}_X)$ sao cho thớ $\mathcal{O}_{X,x}$ là một vành địa phương với mỗi $x \in X$. Ta viết $\mathfrak{m}_x$ cho iđêan tối đại của nó và $\kappa(x) = \mathcal{O}_{X,x}/\mathfrak{m}_x$ cho trường thặng dư của nó. Với một hàm $h \in \mathcal{O}_X(U)$ và $x \in U$, *giá trị* $h(x) \in \kappa(x)$ là lớp của mầm $h_x$.

Một *cấu xạ giữa các không gian vành địa phương* là một cấu xạ $(f, f^\flat) : X \to Y$ của các không gian vành sao cho $f^\flat_x : \mathcal{O}_{Y,f(x)} \to \mathcal{O}_{X,x}$ là một đồng cấu địa phương với mỗi $x \in X$.
:::

::: lean def:lrs-locally-ringed
:::

Không có thớ nào của một không gian vành địa phương là vành không. Vậy $1 \ne 0$ trong $\mathcal{O}_X(U)$ với mỗi tập mở khác rỗng $U$. Vành $\mathcal{O}_X(\varnothing)$ là vành không, nhưng tập rỗng không có thớ nào. Vậy không gian rỗng cũng là một không gian vành địa phương.

Hợp thành của các đồng cấu địa phương là địa phương (@exr:lrs-local-compose), nên các không gian vành địa phương lập thành một phạm trù. Một đẳng cấu không gian vành giữa hai không gian như vậy là một cấu xạ trong phạm trù này, vì một đẳng cấu giữa các vành địa phương là địa phương.

## Ý nghĩa của điều kiện

::: proposition prop:lrs-vanish (Kéo lùi của không điểm là không điểm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f : X \to Y$ là một cấu xạ giữa các không gian vành, và cho $X$ và $Y$ là các không gian vành địa phương. Các điều sau tương đương.

1. Cấu xạ $f$ là một cấu xạ giữa các không gian vành địa phương.
2. Với mỗi tập mở $V \subseteq Y$, mỗi $h \in \mathcal{O}_Y(V)$ và mỗi $x \in f^{-1}(V)$ có $h(f(x)) = 0$, hàm $f^\flat(h)$ có giá trị $0$ tại $x$.

Trong trường hợp này có một đồng cấu trường $\kappa(f(x)) \to \kappa(x)$ gửi $h(f(x))$ đến $f^\flat(h)(x)$ với mọi $h$. Vậy $h(f(x)) = 0$ khi và chỉ khi $f^\flat(h)(x) = 0$.
:::

::: proof
Giá trị của $h$ tại $f(x)$ bằng $0$ khi và chỉ khi mầm $h_{f(x)}$ thuộc $\mathfrak{m}_{f(x)}$. Mầm của $f^\flat(h)$ tại $x$ là $f^\flat_x(h_{f(x)})$ theo @eq:lrs-stalk-ring. Mỗi phần tử của $\mathcal{O}_{Y,f(x)}$ là một mầm $h_{f(x)}$. Vậy điều kiện 2 nói rằng $f^\flat_x$ gửi $\mathfrak{m}_{f(x)}$ vào $\mathfrak{m}_x$ với mọi $x$, và đây là điều kiện 1. Đồng cấu trường là đồng cấu của @lem:lrs-local-hom, và nó là đơn ánh.
:::

## Ba ví dụ

::: example ex:lrs-continuous (Các hàm liên tục)
Cho $h$ là một hàm thực liên tục gần một điểm $x$ của một không gian tôpô $X$. Nếu $h(x) \ne 0$ thì $h$ không có không điểm nào trên một tập mở quanh $x$, và $1/h$ liên tục ở đó. Vậy $h_x$ khả nghịch. Nếu $h(x) = 0$ thì $h_x$ không khả nghịch. Vậy các phần tử không khả nghịch tạo thành hạt nhân của đồng cấu vành $\mathcal{C}_{X,x} \to \mathbb{R}$, $h_x \mapsto h(x)$. Do đó $\mathcal{C}_{X,x}$ là một vành địa phương, $\mathfrak{m}_x$ là hạt nhân này, và $\kappa(x) = \mathbb{R}$.

Vậy $(X, \mathcal{C}_X)$ là một không gian vành địa phương, và giá trị trừu tượng $h(x) \in \kappa(x)$ chính là giá trị thông thường. Với một ánh xạ liên tục $f : X \to Y$, cấu xạ có $f^\flat(h) = h \circ f$ thỏa mãn điều kiện 2 của @prop:lrs-vanish. Theo cùng cách đó, một không gian với các hàm của G7 là một không gian vành địa phương với $\kappa(x) = k$, theo các nhận xét trước @prop:lrs-functions.
:::

::: example ex:lrs-not-local (Một cấu xạ không địa phương)
Cho $R$ là một vành định giá rời rạc với trường các thương $K$, và cho $X = \{s, \eta\}$ là không gian của @ex:lrs-two-point với phép bao hàm $R \to K$. Các thớ $R$ và $K$ là các vành địa phương. Vậy $X$ là một không gian vành địa phương, với $\kappa(s) = R/\mathfrak{m}_R$ và $\kappa(\eta) = K$. Cho $T = (\{\ast\}, K)$. Theo @ex:lrs-map-from-point, một cấu xạ giữa các không gian vành $T \to X$ là một điểm của $X$ cùng với một đồng cấu từ thớ của điểm đó đến $K$. Ta so sánh hai cấu xạ như vậy (@fig:lrs-local).

1. *Đến điểm mở.* Gửi $\ast$ đến $\eta$, với ánh xạ đồng nhất $K \to K$. Đồng cấu này là địa phương. Một hàm trên $X$ là một phần tử $a \in R$, và kéo lùi của nó là $a \in K$.
2. *Đến điểm đóng.* Gửi $\ast$ đến $s$, với phép bao hàm $R \to K$. Đây là một cấu xạ giữa các không gian vành. Nhưng một phần tử sinh $\pi$ của $\mathfrak{m}_R$ là khả nghịch trong $K$, nên phép bao hàm không phải là đồng cấu địa phương. Hàm $\pi$ có giá trị $0$ tại $s$, còn kéo lùi của nó có giá trị $\pi \ne 0$.

Trên các hàm toàn cục, cả hai cấu xạ cho cùng một đồng cấu $R \to K$. Điều kiện trên các thớ loại trừ cấu xạ thứ hai, và Chương 2 cần điều này.
:::

::: figure fig:lrs-local {fig=g13-lrs-local width=0.95}
Hai cấu xạ giữa các không gian vành từ một điểm với trường $K$. Trái: điểm này được gửi đến $\eta$, với ánh xạ đồng nhất của $K$. Phải: điểm này được gửi đến $s$, và phép bao hàm của $R$ trong $K$ gửi phần tử không khả nghịch $\pi$ đến một phần tử khả nghịch. Chỉ có cấu xạ bên trái là một cấu xạ giữa các không gian vành địa phương. Chấm rỗng là một điểm mở.
:::

::: example ex:lrs-tangent (Một ánh xạ từ điểm kép là một hướng tiếp xúc)
Cho $P = (\{\ast\}, k[\varepsilon])$. Một phần tử $a + b\varepsilon$ với $a \ne 0$ có nghịch đảo $a^{-1} - a^{-2}b\varepsilon$, còn các phần tử $b\varepsilon$ có bình phương bằng $0$. Vậy $k[\varepsilon]$ là một vành địa phương với iđêan tối đại $(\varepsilon)$ và trường thặng dư $k$, và $P$ là một không gian vành địa phương.

Cho $k$ đóng đại số, và cho $Y$ là đường thẳng afin $\mathbb{A}^1$ của G7 với các hàm chính quy của nó. Thớ của nó tại $a$ là vành các phân thức $g/h$ của các đa thức theo $t$ với $h(a) \ne 0$. Ta tìm các cấu xạ $k$-tuyến tính $P \to Y$ giữa các không gian vành địa phương. Cho $\ast \mapsto a$. Hàm $t - a$ triệt tiêu tại $a$, nên theo @prop:lrs-vanish kéo lùi của nó có giá trị $0$. Do đó $t \mapsto a + b\varepsilon$ với một $b \in k$ nào đó, và như trong @eq:lrs-derivative, một đa thức $g$ được gửi đến
$$ g(a + b\varepsilon) = g(a) + b \, g'(a) \, \varepsilon . $$
Với mỗi $b$, ánh xạ này mở rộng được lên thớ theo đúng một cách, vì mỗi $h$ với $h(a) \ne 0$ được gửi đến một phần tử khả nghịch. Vậy các cấu xạ $k$-tuyến tính $P \to \mathbb{A}^1$ là các cặp $(a, b)$ gồm một điểm và một vectơ tiếp xúc tại điểm đó.
:::

::: check chk:lrs-local
1. Trong các không gian vành có một điểm sau đây, những không gian nào là không gian vành địa phương: các vành $\mathbb{Z}$, $\mathbb{Z}/8$, $\mathbb{Z}/6$, $k[\varepsilon]$, vành không?
2. Phép bao hàm $k \to k[\varepsilon]$ có là địa phương không? Đồng cấu $k[\varepsilon] \to k$ có là địa phương không?
3. Trong @ex:lrs-not-local, cho $\ast \mapsto s$, và cho đồng cấu $R \to R/\mathfrak{m}_R$ thay cho phép bao hàm, với trường $R/\mathfrak{m}_R$ trên điểm đó. Đây có phải là một cấu xạ giữa các không gian vành địa phương không?
:::
