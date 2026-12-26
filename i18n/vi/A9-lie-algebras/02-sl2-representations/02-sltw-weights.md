---
title: "Trọng và vectơ nguyên thủy"
source: content/A9-lie-algebras/02-sl2-representations/02-sltw-weights.md
source_hash: "8e0e5d5a"
translator: agent
reviewed_by: ""
---

## Các trị riêng của h

Cho $V$ là một môđun trên $\mathfrak{sl}_2$. Như trong Chương 1, ta viết $xv$ cho tác động của $x \in \mathfrak{sl}_2$ lên $v \in V$. Khi đó một từ như $ef$ chỉ toán tử hợp $v \mapsto e(fv)$, và $f^k$ chỉ việc áp dụng $f$ đúng $k$ lần.

::: definition def:sltw-weight (Các trọng của một môđun trên $\mathfrak{sl}_2$)
Cho $V$ là một môđun trên $\mathfrak{sl}_2$ và cho $\lambda \in \mathbb{C}$. Đặt
$$ V_\lambda = \{ v \in V : hv = \lambda v \} . $$
Nếu $V_\lambda \ne 0$, thì $\lambda$ là một [trọng]{.idx} của $V$, và $V_\lambda$ là không gian trọng của nó.
:::

::: lean def:sltw-weight
:::

Vậy một trọng là một [[eigenvalue|trị riêng]] của $h$, và một không gian trọng là một không gian riêng. Ta dùng từ trọng vì Chương 6 thay $h$ bằng cả một đại số con gồm các phần tử giao hoán với nhau, và ở đó một trọng là một hàm tuyến tính trên đại số con này.

::: proposition prop:sltw-raise-lower (Nâng và hạ)
Cho $V$ là một môđun trên $\mathfrak{sl}_2$ và $\lambda \in \mathbb{C}$. Khi đó $eV_\lambda \subseteq V_{\lambda + 2}$ và $fV_\lambda \subseteq V_{\lambda - 2}$.
:::

::: proof
Cho $hv = \lambda v$. Theo quy tắc môđun $h(ev) - e(hv) = [h, e]v = 2ev$, nên $h(ev) = \lambda ev + 2ev = (\lambda + 2)ev$. Tương tự, $h(fv) = f(hv) + [h, f]v = (\lambda - 2)fv$.
:::

::: lean prop:sltw-raise-lower
:::

Chứng minh chỉ dùng các móc, nên mệnh đề đúng cho các môđun có số chiều bất kỳ, trên một trường bất kỳ. Vectơ $ev$ có thể bằng $0$. Mệnh đề không nói rằng $\lambda + 2$ là một trọng.

## Các vectơ bị e triệt tiêu

::: definition def:sltw-primitive (Vectơ nguyên thủy)
Một **vectơ nguyên thủy** có trọng $\lambda$ trong một môđun $V$ trên $\mathfrak{sl}_2$ là một $v \in V$ khác không với $hv = \lambda v$ và $ev = 0$.
:::

::: lean def:sltw-primitive
:::

Trong môđun các đa thức bậc $m$, đơn thức $x^m$ là một vectơ nguyên thủy có trọng $m$. Nhiều sách gọi nó là vectơ trọng cao nhất hoặc vectơ cực đại.

::: proposition prop:sltw-primitive-exists (Vectơ nguyên thủy tồn tại)
Mọi môđun khác không $V$ hữu hạn chiều trên $\mathfrak{sl}_2(\mathbb{C})$ chứa một vectơ nguyên thủy.
:::

::: proof
Vì $\mathbb{C}$ đóng đại số, $h$ có một vectơ riêng $v$, với $hv = \lambda v$. Theo @prop:sltw-raise-lower các vectơ $v, ev, e^2v, \dots$ lần lượt nằm trong $V_\lambda, V_{\lambda+2}, V_{\lambda+4}, \dots$. Các số $\lambda + 2j$ đôi một khác nhau. Các vectơ riêng ứng với các trị riêng khác nhau thì độc lập tuyến tính, nên có không quá $\dim V$ vectơ $e^jv$ khác $0$. Gọi $j$ là chỉ số lớn nhất với $e^jv \ne 0$. Khi đó $e^jv$ là một vectơ nguyên thủy có trọng $\lambda + 2j$.
:::

::: lean prop:sltw-primitive-exists
:::

::: example ex:sltw-primitive-adjoint (Các vectơ nguyên thủy trong hai môđun)
Trong môđun của [[adjoint-representation|biểu diễn phụ hợp]] của $\mathfrak{sl}_2$ các trọng là $2, 0, -2$, với các vectơ trọng $e, h, f$. Vì $[e, e] = 0$, $[e, h] = -2e$ và $[e, f] = h$, hạt nhân của $\operatorname{ad} e$ là $\mathbb{C}e$. Vậy $e$ là vectơ nguyên thủy duy nhất, sai khác một vô hướng, và trọng của nó là $2$.

Trong $\mathbb{C}^2 \otimes \mathbb{C}^2$ viết $x, y$ cho cơ sở của mỗi nhân tử, như trong @eq:sltw-on-xy. Tác động $e(v \otimes w) = ev \otimes w + v \otimes ew$ cho $e(x \otimes x) = 0$ và $e(x \otimes y - y \otimes x) = x \otimes x - x \otimes x = 0$. Vậy $x \otimes x$ nguyên thủy có trọng $2$, và $x \otimes y - y \otimes x$ nguyên thủy có trọng $1 - 1 = 0$.
:::

## Chuyển e qua f

::: lemma lem:sltw-commutation (Các quy tắc giao hoán) {lean="none: thư viện này chỉ có tác động lên một vectơ nguyên thuỷ, chưa có các quy tắc cho toán tử"}
Trong đại số các toán tử tuyến tính trên một môđun $V$ trên $\mathfrak{sl}_2$, với mọi số nguyên $k \ge 1$,
$$ [h, f^k] = -2k f^k, \qquad [e, f^k] = k f^{k-1}(h - k + 1) . $$ {#eq:sltw-commutation}
:::

::: proof
Cả hai quy tắc dùng đồng nhất thức $[a, bc] = [a, b]c + b[a, c]$ cho các toán tử, và quy nạp theo $k$. Với $k = 1$ chúng là $[h, f] = -2f$ và $[e, f] = h$.

Giả sử chúng đúng với $k$. Với quy tắc thứ nhất, $[h, f^{k+1}] = [h, f^k]f + f^k[h, f] = -2kf^{k+1} - 2f^{k+1} = -2(k+1)f^{k+1}$. Với quy tắc thứ hai,
$$ [e, f^{k+1}] = [e, f^k]f + f^k[e, f] = kf^{k-1}(h - k + 1)f + f^kh . $$
Vì $hf = fh - 2f = f(h - 2)$, số hạng thứ nhất là $kf^k(h - 2 - k + 1) = kf^k(h - k - 1)$. Tổng là $f^k(kh - k(k + 1) + h) = (k + 1)f^k(h - k)$, tức quy tắc cho $k + 1$.
:::

Chứng minh không dùng phép chia, nên bổ đề đúng trên mọi trường. Trên một vectơ nguyên thủy $v$ có trọng $\lambda$ số hạng $f^kev$ bằng $0$, và quy tắc thứ hai trở thành
$$ e f^k v = k(\lambda - k + 1) f^{k-1} v . $$ {#eq:sltw-ef-primitive}
Trên $\mathbb{C}$ hệ số $k(\lambda - k + 1)$ bằng $0$ với một $k \ge 1$ nào đó chỉ khi $\lambda = k - 1$, một số nguyên không nhỏ hơn $0$.

Để thử, lấy $v = x^3$ và $k = 2$. Khi đó $f^2v = 6xy^2$ và $e(6xy^2) = 12x^2y$. Công thức cho $2(3 - 1)f(x^3) = 4 \cdot 3x^2y = 12x^2y$.

::: check chk:sltw-weights
1. Cho $v$ có trọng $5$. Trọng của $f^3v$ và của $e^2fv$ là gì, nếu các vectơ này khác $0$?
2. $x^2y$ có phải là một vectơ nguyên thủy không? Còn $x^3 + x^2$?
3. Tính $ef^4v$ với một vectơ nguyên thủy $v$ có trọng $3$.
:::
