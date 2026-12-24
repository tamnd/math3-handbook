---
title: "Một dãy khớp ngắn là một nón"
source: content/A10-homological-algebra/02-long-exact-sequences/05-lexh-ses-cone.md
source_hash: "76ffcf68"
translator: agent
reviewed_by: ""
---

## Phép so sánh

Cho $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ là một dãy khớp ngắn các phức. Khi đó $C$ là đối hạt nhân của $f$. Nó liên hệ với nón của $f$ qua cấu xạ
$$ \varphi\colon \operatorname{cone}(f) \to C, \qquad \varphi(a, b) = gb . $$ {#eq:lexh-phi}
Cấu xạ này giao hoán với các vi phân, vì $g(fa + db) = dgb$.

::: proposition prop:lexh-ses-cone (Nón và thương) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với một dãy khớp ngắn các phức trong một phạm trù abel, $\varphi\colon \operatorname{cone}(f) \to C$ là một tựa đẳng cấu.
:::

::: proof
$\varphi$ là toàn cấu, vì $g$ là toàn cấu. Hạt nhân của nó gồm các $(a, b)$ với $gb = 0$, tức là $b = fa'$ với một $a'\colon X \to A^i$ duy nhất. Vậy $(a, a') \mapsto (a, fa')$ là một đẳng cấu từ $\operatorname{cone}(1_A)$ đến $\ker \varphi$, và nó giao hoán với các vi phân vì $d(a, fa') = (-da,\ f(a + da'))$. Theo @ex:lexh-cones, $\operatorname{cone}(1_A)$ co rút được, nên $\ker \varphi$ là acyclic. Dãy khớp dài của $0 \to \ker\varphi \to \operatorname{cone}(f) \to C \to 0$ cho thấy rằng $\varphi$ là một tựa đẳng cấu.
:::

Với $n\colon C \to C$, đây là khẳng định của @ex:lexh-cones rằng $\operatorname{cone}(n)$ có đối đồng điều của $C/nC$.

## Một dấu

Bây giờ $H^i(C)$ có hai cấu xạ đến $H^{i+1}(A)$: cấu xạ nối $\delta$, và $H^i(\pi) H^i(\varphi)^{-1}$ đi qua nón. Chúng không bằng nhau.

::: proposition prop:lexh-triangle-sign (Dấu của tam giác) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với một dãy khớp ngắn các phức trong một phạm trù abel,
$$ \delta \circ H^i(\varphi) = -H^i(\pi) . $$ {#eq:lexh-sign}
Vậy hợp thành $H^i(C) \cong H^i(\operatorname{cone}(f)) \to H^{i+1}(A)$ là $-\delta$.
:::

::: proof
Cho $(a, b)\colon X \to \operatorname{cone}(f)^i$ là một đối chu trình. Khi đó $da = 0$ và $fa + db = 0$. Đối chu trình $\varphi(a, b) = gb$ của $C$ có cấu xạ nâng $b$, và $db = f(-a)$. Theo @prop:lexh-delta-formula, $\delta[gb] = -[a] = -H^i(\pi)[(a, b)]$. Sau một phủ, mọi cấu xạ đến $H^i(\operatorname{cone}(f))$ là lớp của một đối chu trình.
:::

::: example ex:lexh-sign (Dấu trên trường có ba phần tử)
Cho $A = \mathbb{F}_3[-1]$, cho $B$ là $\mathbb{F}_3 \xrightarrow{1} \mathbb{F}_3$ ở các bậc $0$ và $1$, và cho $C = \mathbb{F}_3$ ở bậc $0$. Phép nhúng $f$ ở bậc $1$ và ánh xạ thương $g$ ở bậc $0$ tạo thành một dãy khớp ngắn. Cho $c = 1$. Phần tử nâng của nó là $b = 1$, và $db = 1$, nên $\delta[1] = [1]$. Một đối chu trình của $\operatorname{cone}(f)$ ở bậc $0$ là một cặp $(a, b)$ với $a + b = 0$. Cặp đi đến $c = 1$ là $(-1, 1)$, và $\pi(-1, 1) = -1$. Trong $\mathbb{F}_3$ ta có $-1 \neq 1$.
:::

Cuốn sách này giữ $\pi$ và đặt dấu vào phép so sánh. @exr:lexh-negative nghiên cứu lựa chọn kia, $-\pi$.

## Các dãy chẻ ra ở từng bậc

Khi nào $\varphi$ là một tương đương đồng luân? Trong @ex:chcx-no-inverse thì không: với dãy $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ ở bậc $0$, cấu xạ $\varphi$ là tựa đẳng cấu $P \to \mathbb{Z}/2$, và nó không có nghịch đảo trong $\mathsf{K}(\mathsf{Ab})$.

::: definition def:lexh-split (Dãy chẻ ra theo từng bậc) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Một **dãy chẻ ra theo từng bậc** trong một phạm trù cộng tính gồm các cấu xạ phức $A \xrightarrow{f} B \xrightarrow{g} C$ và các cấu xạ $s^i\colon C^i \to B^i$ và $r^i\colon B^i \to A^i$ với mọi $i$, với
$$ rf = 1, \qquad gs = 1, \qquad gf = 0, \qquad rs = 0, \qquad fr + sg = 1 . $$ {#eq:lexh-split}
:::

Vậy mỗi $B^i$ là song tích $A^i \oplus C^i$, nhưng $s$ và $r$ không nhất thiết giao hoán với các vi phân. Một dãy khớp ngắn các phức trong một phạm trù abel thuộc loại này khi mỗi $g^i$ có một lát cắt $s^i$. Khi đó $r^i$ được xác định bởi $fr = 1 - sg$. Điều này luôn xảy ra khi các $C^i$ là xạ ảnh, hoặc khi các $A^i$ là nội xạ. Dãy @eq:lexh-cone-ses của một nón chẻ ra ở từng bậc, với $s(a) = (a, 0)$ và $r(a, b) = b$.

::: theorem thm:lexh-split-cone (Dãy chẻ ra theo từng bậc và nón) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A \xrightarrow{f} B \xrightarrow{g} C$ với $s$ và $r$ là một dãy chẻ ra theo từng bậc trong một phạm trù cộng tính. Đặt
$$ \theta = r\,d\,s\colon C^i \to A^{i+1} . $$ {#eq:lexh-theta}

1. $\theta\colon C \to A[1]$ là một cấu xạ phức. Trong một phạm trù abel, $H^i(\theta) = \delta$.
2. $\varphi\colon \operatorname{cone}(f) \to C$ là một tương đương đồng luân. Một nghịch đảo là $\psi(c) = (-\theta c,\ sc)$, và $\varphi\psi = 1$.
3. $\varphi\iota = g$ và $\pi\psi = -\theta$.
:::

::: proof
Trước hết ta so sánh $d$ với $s$ và $r$. Ta có $g(ds - sd) = dgs - d = 0$. Vậy $ds - sd = (fr + sg)(ds - sd) = fr(ds - sd) = frds$, vì $rs = 0$. Tức là
$$ ds = sd + f\theta . $$ {#eq:lexh-ds}
Theo cùng cách, $(rd - dr)f = 0$, nên $rd - dr = (rd - dr)sg = rdsg$, và
$$ rd = dr + \theta g . $$ {#eq:lexh-rd}

*Phần 1.* Áp dụng $d$ cho @eq:lexh-ds. Khi đó $0 = d^2s = dsd + f d\theta = (sd + f\theta)d + fd\theta = f(\theta d + d\theta)$. Vì $rf = 1$, $\theta d = -d\theta$, và $-d$ là vi phân của $A[1]$. Nếu $c$ là một đối chu trình, thì $sc$ là một cấu xạ nâng của $c$, và $dsc = f\theta c$. Vậy $\delta[c] = [\theta c]$ theo @prop:lexh-delta-formula.

*Phần 2.* Cấu xạ $\psi$ giao hoán với các vi phân:
$$ d\psi(c) = \bigl(d\theta c,\ -f\theta c + dsc\bigr) = \bigl(-\theta dc,\ sdc\bigr) = \psi(dc) . $$
Hơn nữa $\varphi\psi = gs = 1$. Với hợp thành kia, đặt $h(a, b) = (rb, 0)$. Khi đó
$$ \begin{aligned} (dh + hd)(a, b) &= (-drb,\ frb) + \bigl(r(fa + db),\ 0\bigr) \\ &= (a + \theta gb,\ frb) = (a, b) - (-\theta gb,\ sgb) = (1 - \psi\varphi)(a, b) , \end{aligned} $$
trong đó ta đã dùng @eq:lexh-rd và $frb = b - sgb$.

*Phần 3.* Cả hai đẳng thức suy ra từ các định nghĩa.
:::

Vậy trong $\mathsf{K}(\mathcal{A})$, dãy $A \to B \to C$ cùng với $-\theta\colon C \to A[1]$ đẳng cấu với dãy $A \to B \to \operatorname{cone}(f) \to A[1]$. Dấu là dấu của @prop:lexh-triangle-sign. @exr:lexh-not-split cho thấy $\theta$ quyết định như thế nào việc dãy có chẻ ra như một dãy các phức hay không.

## Trụ

Mọi cấu xạ trở thành cấu xạ thứ nhất của một dãy chẻ ra theo từng bậc, nếu ta thay đích của nó bằng một phức tương đương đồng luân.

::: definition def:lexh-cylinder (Trụ của một cấu xạ) {lean="none: Mathlib không có trụ của một cấu xạ các phức"}
Cho $f\colon A \to B$ là một cấu xạ phức trong một phạm trù cộng tính. **Trụ của một cấu xạ** $f$ là phức $\operatorname{cyl}(f)$ với
$$ \operatorname{cyl}(f)^i = A^i \oplus A^{i+1} \oplus B^i, \qquad d(a, a', b) = (da - a',\ -da',\ fa' + db) . $$ {#eq:lexh-cylinder}
:::

::: proposition prop:lexh-cylinder (Trụ và nón) {lean="none: phát biểu dùng trụ của một cấu xạ các phức, mà Mathlib không có"}
Đặt $k(a) = (a, 0, 0)$, $j(b) = (0, 0, b)$ và $q(a, a', b) = fa + b$. Khi đó $d^2 = 0$ trong $\operatorname{cyl}(f)$, và $k$, $j$ và $q$ là các cấu xạ phức với $qk = f$ và $qj = 1$. Cấu xạ $q\colon \operatorname{cyl}(f) \to B$ là một tương đương đồng luân với nghịch đảo $j$. Có một dãy chẻ ra theo từng bậc
$$ A \xrightarrow{\ k\ } \operatorname{cyl}(f) \xrightarrow{\ (a, a', b) \mapsto (a', b)\ } \operatorname{cone}(f) . $$ {#eq:lexh-cylinder-sequence}
:::

::: proof
Thành phần thứ nhất của $d^2(a, a', b)$ là $d(da - a') + da' = 0$, và hai thành phần kia là các thành phần của nón. Hơn nữa $qd(a, a', b) = fda - fa' + fa' + db = dq(a, a', b)$, và các khẳng định về $k$ và $j$ có ngay. Đặt $h(a, a', b) = (0, -a, 0)$. Khi đó
$$ (dh + hd)(a, a', b) = (a,\ da,\ -fa) + (0,\ -da + a',\ 0) = (a,\ a',\ -fa) = (1 - jq)(a, a', b) . $$
Dãy chẻ ra bởi $s(a', b) = (0, a', b)$ và $r(a, a', b) = a$.
:::

@fig:lexh-cylinder vẽ ba phức. Với dãy @eq:lexh-cylinder-sequence, $\theta(a', b) = rds(a', b) = -a'$. Vậy $-\theta = \pi$, phù hợp với dấu ở trên. Trong tôpô, trụ của một ánh xạ $X \to Y$ dán $X \times [0, 1]$ vào $Y$ dọc theo một đầu, và nón co đầu kia thành một điểm.

::: figure fig:lexh-cylinder {fig=a10-lexh-cylinder width=0.95}
Trụ của $f$ và các thương của nó, với một cấu xạ từ một đoạn $A$ đến một đoạn $B$. Trái: trụ chứa $A$ ở trên cùng và $B$ ở dưới cùng. Phải: thương theo $A$ là nón.
:::

::: check chk:lexh-ses-cone
1. Cho $f\colon A \to B$ là đơn cấu trong $\mathsf{Ch}(\mathcal{A})$ và là một tựa đẳng cấu, với $\mathcal{A}$ abel. Đối đồng điều của $B/f(A)$ là gì?
2. Trong @thm:lexh-split-cone, cho $s$ giao hoán với các vi phân. $\theta$ và $\delta$ là gì?
3. Mô tả $\operatorname{cyl}(f)$ với $f\colon 0 \to B$ và với $f\colon A \to 0$.
:::
