---
title: "Đối đồng điều của một bó"
source: content/A10-homological-algebra/04-derived-functors/06-drvf-sheaf.md
source_hash: "2fcd8088"
translator: agent
reviewed_by: ""
---

## Lát cắt toàn cục

Cho $X$ là một không gian tôpô và $\mathcal{F}$ là một bó nhóm abel trên $X$. Ta viết $\Gamma(X, \mathcal{F}) = \mathcal{F}(X)$ cho nhóm các lát cắt toàn cục. Một dãy khớp $0 \to \mathcal{F} \to \mathcal{G} \to \mathcal{H} \to 0$ các bó cho một dãy khớp
$$ 0 \to \Gamma(X, \mathcal{F}) \to \Gamma(X, \mathcal{G}) \to \Gamma(X, \mathcal{H}) , $$
vì hạt nhân của một cấu xạ của các bó được lấy trên các lát cắt (@thm:shv-abelian). Ánh xạ cuối cùng không nhất thiết là toàn ánh. Một lát cắt của $\mathcal{H}$ nâng lên được gần mỗi điểm, và các lát cắt nâng địa phương có thể không khớp với nhau. Vậy $\Gamma(X, -)$ là một hàm tử khớp trái từ $\mathsf{Sh}(X, \mathsf{Ab})$ đến các nhóm abel, và phạm trù nguồn của nó có đủ vật nội xạ (@thm:resl-sheaves).

::: definition def:drvf-sheaf-cohomology (Đối đồng điều của bó)
**Đối đồng điều của bó** của một không gian $X$ với giá trị trong một bó $\mathcal{F}$ các nhóm abel là
$$ H^i(X, \mathcal{F}) = R^i\Gamma(X, -)(\mathcal{F}) . $$
Với một nhóm abel $A$, ta viết $H^i(X, A)$ cho $H^i(X, \underline{A})$, trong đó $\underline{A}$ là [[constant-sheaf|bó hằng]].
:::

::: lean def:drvf-sheaf-cohomology
:::

Vậy $H^0(X, \mathcal{F}) = \mathcal{F}(X)$, và theo @thm:drvf-long-exact, một dãy khớp ngắn các bó cho dãy khớp dài
$$ 0 \to \mathcal{F}(X) \to \mathcal{G}(X) \to \mathcal{H}(X) \xrightarrow{\ \delta\ } H^1(X, \mathcal{F}) \to H^1(X, \mathcal{G}) \to H^1(X, \mathcal{H}) \xrightarrow{\ \delta\ } H^2(X, \mathcal{F}) \to \cdots . $$ {#eq:drvf-sheaf-long}

::: example ex:drvf-one-point (Các không gian không có gì để dán)
Giả sử $X$ có một điểm $x$ mà lân cận mở duy nhất là $X$. Khi đó $\mathcal{F}(X) = \mathcal{F}_x$ là một thớ, và đây là một hàm tử khớp theo $\mathcal{F}$. Vậy $H^i(X, \mathcal{F}) = 0$ với mọi $i > 0$ và mọi bó. Không gian một điểm và không gian Sierpiński, với $x = 0$, thuộc loại này.
:::

## Lôgarit

Cho $X = \mathbb{C} \setminus \{0\}$. Theo @prop:shv-exponential, dãy $0 \to \underline{2\pi i\mathbb{Z}} \to C(-, \mathbb{C}) \to C(-, \mathbb{C}^\times) \to 0$ với hàm mũ là khớp trên $X$. Cho $g\colon X \to \mathbb{C}^\times$ là liên tục. Theo @eq:drvf-sheaf-long,
$$ \delta(g) \in H^1(X, 2\pi i\mathbb{Z}) \quad \text{là } 0 \text{ đúng khi } g = \exp \circ f \text{ với một hàm liên tục } f\colon X \to \mathbb{C} . $$
Vậy $\delta(g)$ là cản trở đối với một lôgarit liên tục của $g$, và nó là một phần tử của một nhóm không biết gì về $g$. Với $g = z$ thì không có lôgarit. Nếu $z^k = \exp(f(z))$ trên $X$, thì $f(e^{it}) - ikt$ liên tục theo $t \in [0, 2\pi]$ với các giá trị trong $2\pi i\mathbb{Z}$. Vậy nó là hằng. Các giá trị của nó tại $0$ và $2\pi$ là $f(1)$ và $f(1) - 2\pi i k$, nên $k = 0$. Mà $\delta$ là một đồng cấu, và $\delta(z^k) = k\,\delta(z)$. Vậy $\delta(z)$ có cấp vô hạn, và $H^1(X, 2\pi i\mathbb{Z})$ chứa một bản sao của $\mathbb{Z}$. @fig:drvf-logarithm cho thấy các lôgarit địa phương không khớp với nhau ở đâu.

::: figure fig:drvf-logarithm {fig=a10-drvf-logarithm width=0.95}
Trái: đường tròn đơn vị, được cắt thành bốn cung. Phải: phần ảo của một lôgarit của $z = e^{it}$. Ta bắt đầu tại $z = 1$ với giá trị $0$ và đi theo đường tròn một vòng. Mỗi cung có một lôgarit liên tục, nhưng ở cuối đường, giá trị là $2\pi$. Bước nhảy $2\pi i$ là điều mà lớp $\delta(z)$ ghi lại.
:::

## Kéo lùi

Một ánh xạ liên tục $f\colon Y \to X$ kéo lùi các lát cắt: $s \in \mathcal{F}(X)$ cho lát cắt toàn cục của $f^{-1}\mathcal{F}$ (@def:shv-images) có mầm $s_{f(y)}$ tại điểm $y$, theo ký hiệu của @eq:shv-inverse-stalk. Tính phổ dụng đưa điều này lên mọi bậc.

::: proposition prop:drvf-pullback (Kéo lùi các lớp) {lean="none: phát biểu dùng đối đồng điều bó của một không gian tôpô như các hàm tử dẫn xuất của các nhát cắt toàn cục, mà Mathlib không có"}
Cho $f\colon Y \to X$ là liên tục. Có đúng một họ các đồng cấu $f^\ast\colon H^i(X, \mathcal{F}) \to H^i(Y, f^{-1}\mathcal{F})$ tự nhiên theo $\mathcal{F}$, giao hoán với $\delta$, và là phép kéo lùi các lát cắt với $i = 0$. Với $g\colon W \to Y$, ta có $(fg)^\ast = g^\ast f^\ast$.
:::

::: proof
Theo @eq:shv-inverse-stalk, hàm tử $f^{-1}$ giữ các thớ. Vậy nó là khớp (@thm:shv-abelian), và các hàm tử $\mathcal{F} \mapsto H^i(Y, f^{-1}\mathcal{F})$ lập thành một $\delta$-hàm tử. Các hàm tử $H^i(X, -)$ lập thành một $\delta$-hàm tử phổ dụng (@cor:drvf-universal). Vậy phép kéo lùi các lát cắt mở rộng theo đúng một cách. Cả $(fg)^\ast$ và $g^\ast f^\ast$ mở rộng phép kéo lùi các lát cắt theo $fg$, nên chúng bằng nhau.
:::

Với phép nhúng của một không gian con $Y \subseteq X$, ta viết $\mathcal{F}|_Y$ cho $f^{-1}\mathcal{F}$, $\alpha|_Y$ cho $f^\ast\alpha$, và $H^i(Y, \mathcal{F})$ cho $H^i(Y, \mathcal{F}|_Y)$. Với một tập mở $U$, bó $\mathcal{F}|_U$ là thu hẹp trên các tập con mở của $U$. Ảnh ngược của một bó hằng là bó hằng, nên cũng có $f^\ast\colon H^i(X, A) \to H^i(Y, A)$.

::: proposition prop:drvf-locally-zero (Các lớp bậc dương bằng không địa phương) {lean="none: phát biểu dùng đối đồng điều bó của một không gian tôpô như các hàm tử dẫn xuất của các nhát cắt toàn cục, mà Mathlib không có"}
Cho $i > 0$ và $\alpha \in H^i(X, \mathcal{F})$. Mỗi điểm của $X$ có một lân cận mở $U$ với $\alpha|_U = 0$.
:::

::: proof
Chọn một dãy khớp $0 \to \mathcal{F} \to \mathcal{I} \to \mathcal{Q} \to 0$ với $\mathcal{I}$ nội xạ. Vì $H^i(X, \mathcal{I}) = 0$, $\alpha = \delta(q)$ với một $q \in H^{i-1}(X, \mathcal{Q})$ nào đó. Cho $x \in X$. Nếu $i = 1$, thì $q$ là một lát cắt của $\mathcal{Q}$, và $\mathcal{I} \to \mathcal{Q}$ là toàn ánh trên thớ tại $x$. Vậy trên một lân cận mở $U$ nào đó của $x$, lát cắt $q|_U$ là ảnh của một lát cắt của $\mathcal{I}$, và $\alpha|_U = \delta(q|_U) = 0$. Nếu $i > 1$, thì theo quy nạp $q|_U = 0$ với một $U$ nào đó, và $\alpha|_U = \delta(q|_U) = 0$.
:::

Vậy ta không thể nhìn thấy một lớp đối đồng điều bậc dương ở gần một điểm. Nó nói rằng các nghiệm địa phương không lập thành một nghiệm toàn cục như thế nào.

::: check chk:drvf-sheaf
1. Cho $H^1(X, \mathcal{F}) = 0$. Điều này nói gì về các lát cắt của một bó thương $\mathcal{G}/\mathcal{F}$?
2. Cho $U \subseteq \mathbb{C} \setminus \{0\}$ là mặt phẳng bỏ đi tia gồm các số $t \leq 0$. Tính $\delta(z)|_U$.
3. Vì sao @prop:drvf-locally-zero sai với $i = 0$?
:::
