---
title: "Các hệ quả"
source: content/A9-lie-algebras/05-semisimple-weyl/06-ssla-consequences.md
source_hash: "d1eebc9e"
translator: agent
reviewed_by: ""
---

Ta áp dụng định lý Weyl cho $\mathfrak{gl}(V)$ và cho một môđun dựng từ một phép suy dẫn.

## Các phần của một ma trận nằm trong $L$

::: proposition prop:ssla-parts-in-l (Các phần của một ma trận nằm trong $L$) {lean="none: needs the abstract Jordan decomposition, which Mathlib does not have"}
Cho $V$ là một không gian hữu hạn chiều trên $\mathbb{C}$, và cho $L \subseteq \mathfrak{gl}(V)$ là một đại số con nửa đơn. Cho $x \in L$ có phân tích Jordan-Chevalley $x = s + n$ như một toán tử trên $V$. Khi đó $s, n \in L$. Vậy $x_s = s$ và $x_n = n$.
:::

::: proof
Gọi $M$ là không gian gồm mọi $y \in \mathfrak{gl}(V)$ có hai tính chất:

1. $[y, L] \subseteq L$;
2. nếu $L$ đưa một không gian con $W$ của $V$ vào chính nó, thì $yW \subseteq W$ và $\operatorname{tr}(y|_W) = 0$.

Thứ nhất, $L \subseteq M$. Với $y \in L$ chỉ có vết cần một chứng minh. Nó bằng $0$ vì $L = [L, L]$ (@cor:kill-ideals), và vết của một hoán tử trên $W$ bằng $0$.

Thứ hai, $s, n \in M$. Theo @eq:ssla-ad-parts, $\operatorname{ad} s$ và $\operatorname{ad} n$ là các phần của $\operatorname{ad} x$ trên $\mathfrak{gl}(V)$. Vậy chúng là các đa thức theo $\operatorname{ad} x$, và chúng đưa $L$ vào $L$. Ngoài ra $s$ và $n$ là các đa thức theo $x$, nên chúng đưa mỗi $W$ vào $W$. Toán tử $n|_W$ lũy linh và có vết $0$. Vậy $\operatorname{tr}(s|_W) = \operatorname{tr}(x|_W) - \operatorname{tr}(n|_W) = 0$.

Thứ ba, $M = L$. Tính chất 1 cho $[L, M] \subseteq L \subseteq M$, nên $M$ là một môđun trên $L$ với phép lấy móc, và $L$ là một môđun con. Theo @thm:ssla-weyl, $M = L \oplus N$ với một môđun con $N$. Khi đó $[L, N] \subseteq L \cap N = 0$. Cho $y \in N$, và cho $W$ là một môđun con bất khả quy của $V$. Toán tử $y|_W$ giao hoán với $L$. Một không gian riêng của $y|_W$ là một môđun con, nên $y|_W$ là một số. Vết của nó bằng $0$, nên $y|_W = 0$. Theo @thm:ssla-weyl, $V$ là một tổng của các môđun con bất khả quy. Vậy $y = 0$, $N = 0$ và $M = L$.

Vậy $s$ và $n$ nằm trong $L$. Theo nhận xét sau @eq:ssla-ad-parts, chúng là $x_s$ và $x_n$.
:::

Mệnh đề có thể sai cho các đại số khác. Trong @ex:ssla-line-types, đường thẳng sinh bởi $I + E_{12}$ không chứa các phần $I$ và $E_{12}$.

## Các biểu diễn giữ nguyên phân tích

::: theorem thm:ssla-preserve-jordan (Các biểu diễn giữ nguyên các phần) {lean="none: needs the abstract Jordan decomposition and Weyl's theorem, which Mathlib does not have"}
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$, và cho $\varphi : L \to \mathfrak{gl}(V)$ là một biểu diễn hữu hạn chiều. Với mỗi $x \in L$, phần chéo hóa được của toán tử $\varphi(x)$ là $\varphi(x_s)$, và phần lũy linh của nó là $\varphi(x_n)$.
:::

::: proof
Đặt $L' = \varphi(L)$. Nếu $L' = 0$, mọi toán tử bằng $0$. Cho $L' \neq 0$. Khi đó $L' \cong L/\ker \varphi$ nửa đơn (@cor:kill-ideals).

Trước hết ta chỉ ra rằng $\varphi(x) = \varphi(x_s) + \varphi(x_n)$ là phân tích Jordan trừu tượng trong $L'$. Với $y, z \in L$ ta có $\operatorname{ad} \varphi(y)(\varphi(z)) = \varphi([y, z])$. Vậy $\varphi$ đưa một vectơ riêng của $\operatorname{ad} x_s$ đến $0$ hoặc đến một vectơ riêng của $\operatorname{ad} \varphi(x_s)$ trên $L'$. Các vectơ riêng của $\operatorname{ad} x_s$ sinh ra $L$, nên các ảnh của chúng sinh ra $L'$, và $\operatorname{ad} \varphi(x_s)$ chéo hóa được trên $L'$. Cũng như vậy $(\operatorname{ad} x_n)^k = 0$ cho $(\operatorname{ad} \varphi(x_n))^k = 0$ trên $L'$. Ngoài ra $[\varphi(x_s), \varphi(x_n)] = \varphi([x_s, x_n]) = 0$. Tính duy nhất trong @thm:ssla-abstract-jordan chứng minh khẳng định.

Theo @prop:ssla-parts-in-l cho $L' \subseteq \mathfrak{gl}(V)$, các phần trừu tượng của $\varphi(x)$ là các phần của nó như một toán tử trên $V$.
:::

Vậy câu trả lời cho câu hỏi thứ nhất của chương là có. Một [[semisimple-element-lie|phần tử nửa đơn]] tác động bằng một toán tử chéo hóa được lên mọi môđun hữu hạn chiều, và một phần tử ad-lũy linh tác động bằng một toán tử lũy linh. Ta có thể kiểm tra loại của $x$ trên một môđun trung thành bất kỳ, chẳng hạn $\mathbb{C}^n$ với $\mathfrak{sl}_n$.

::: corollary cor:ssla-integer-eigenvalues (Các trị riêng nguyên) {lean="none: needs Weyl's theorem and the modules of sl2, which Mathlib does not have"}
Cho $L$ là một đại số Lie trên $\mathbb{C}$ với các phần tử $e, h, f$ sao cho $[h, e] = 2e$, $[h, f] = -2f$ và $[e, f] = h$. Khi $L$ tác động lên một môđun $V$ hữu hạn chiều, $h$ chéo hóa được với các trị riêng nguyên. Các trị riêng $a$ và $-a$ có các không gian riêng cùng số chiều.
:::

::: proof
Ba phần tử xác định một đồng cấu $\mathfrak{sl}_2(\mathbb{C}) \to L$, nên $V$ là một môđun trên $\mathfrak{sl}_2$. Theo @thm:ssla-weyl nó là một tổng trực tiếp của các môđun bất khả quy, và theo @thm:sltw-classification mỗi môđun này là một $V(m)$. Trên $V(m)$ phần tử $h$ là đường chéo với các trị riêng $m, m - 2, \dots, -m$, mỗi số một lần.
:::

## Bổ đề Whitehead

Một phép suy dẫn của $L$ là một ánh xạ tuyến tính $\delta : L \to L$ với $\delta([x, y]) = [x, \delta(y)] - [y, \delta(x)]$. Ở dạng này ta có thể thay $L$ thứ hai bằng một môđun bất kỳ.

::: proposition prop:ssla-whitehead (Bổ đề thứ nhất của Whitehead) {lean="none: Mathlib has no Lie algebra cohomology in degree one with the Casimir element"}
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$, và cho $V$ là một môđun hữu hạn chiều trên $L$. Cho $\delta : L \to V$ là một ánh xạ tuyến tính với
$$ \delta([x, y]) = x\delta(y) - y\delta(x) \quad \text{với mọi } x, y \in L . $$ {#eq:ssla-cocycle}
Khi đó có một vectơ $v \in V$ với $\delta(x) = xv$ cho mọi $x \in L$.
:::

::: proof
Trên không gian $E = V \oplus \mathbb{C}$ cho $x \in L$ tác động bởi
$$ x(u, t) = (xu + t\delta(x), 0) . $$
Đây là một môđun: $x(y(u, t)) - y(x(u, t))$ là $([x, y]u + t(x\delta(y) - y\delta(x)), 0)$, và theo @eq:ssla-cocycle đó là $[x, y](u, t)$. Không gian $V \oplus 0$ là một môđun con có đối chiều $1$. Theo @lem:ssla-codim-one nó có một phần bù tầm thường. Đó là một đường thẳng với một vectơ cơ sở $(u, 1)$. Với mọi $x$ ta được $0 = x(u, 1) = (xu + \delta(x), 0)$. Vậy $\delta(x) = -xu$, và $v = -u$ là vectơ mà ta cần.
:::

Một ánh xạ tuyến tính thỏa mãn @eq:ssla-cocycle được gọi là một phép suy dẫn từ $L$ đến $V$, và $x \mapsto xv$ được gọi là phép suy dẫn trong (@fig:ssla-whitehead). Với $V = L$, mệnh đề là @thm:kill-derivations-inner.

::: figure fig:ssla-whitehead {fig=a9-ssla-whitehead width=0.8}
Một phép suy dẫn $\delta$ từ $\mathfrak{sl}_2$ đến $V(1)$ với $\delta(e) = v_0$, $\delta(h) = -v_1$ và $\delta(f) = 0$. Một vectơ cho cả ba giá trị: $\delta(x) = xv_1$. Mệnh đề nói rằng mọi phép suy dẫn có dạng này.
:::

::: example ex:ssla-whitehead (Một phép suy dẫn không phải là phép suy dẫn trong)
Cho $L = \mathbb{C}x$ có số chiều $1$, cho $V = \mathbb{C}$ là môđun tầm thường, và cho $\delta(x) = 1$. Khi đó @eq:ssla-cocycle đúng, vì cả hai vế bằng $0$. Nhưng $xv = 0$ với mọi $v \in V$, nên $\delta$ không phải là phép suy dẫn trong. Môđun $E$ của chứng minh là $\mathbb{C}^2$ với $x$ tác động bởi $E_{12}$, tức môđun thứ hai của @ex:ssla-line-types.
:::

## Các thành phần đẳng hình

Theo @thm:ssla-weyl, một môđun $V$ của $\mathfrak{sl}_2$ trên $\mathbb{C}$ là một tổng trực tiếp của các môđun $V(m)$. Gọi $n_m$ là số các hạng tử đẳng cấu với $V(m)$. Với $a \in \mathbb{Z}$ gọi $V_a$ là không gian riêng của $h$ ứng với $a$. Khi $m \ge 0$, hạng tử $V(l)$ có trị riêng $m$ khi và chỉ khi $l \ge m$ và $l - m$ chẵn. Vậy các hạng tử có $m$ mà không có $m + 2$ là các $V(m)$, và
$$ n_m = \dim V_m - \dim V_{m+2} \quad \text{với } m \ge 0 . $$ {#eq:ssla-multiplicity}
Vậy các số $n_m$ không phụ thuộc vào cách chọn các hạng tử. Tổng của mọi môđun con đẳng cấu với $V(m)$ là [[isotypic-component|thành phần đẳng hình]] của A6 (@def:ssm-isotypic). Theo @ex:ssla-casimir-sl2 nó là không gian riêng của $ef + \tfrac12h^2 + fe$ ứng với giá trị $\tfrac12m(m + 2)$.

::: example ex:ssla-isotypic (Đại số $\mathfrak{sl}_3$ như một môđun của $\mathfrak{sl}_2$)
Đặt $\mathfrak{sl}_2$ vào góc trên bên trái của $\mathfrak{sl}_3$, với $h = E_{11} - E_{22}$. Nó tác động lên $\mathfrak{sl}_3$ bằng móc. Trị riêng của $h$ trên $E_{12}$ là $2$, trên $E_{13}$ và $E_{32}$ là $1$, trên các ma trận đường chéo là $0$, trên $E_{23}$ và $E_{31}$ là $-1$, và trên $E_{21}$ là $-2$. Vậy các số chiều của $V_2$, $V_1$, $V_0$ là $1$, $2$, $2$. Theo @eq:ssla-multiplicity, $n_2 = 1$, $n_1 = 2$ và $n_0 = 2 - 1 = 1$, và
$$ \mathfrak{sl}_3 \cong V(2) \oplus V(1) \oplus V(1) \oplus V(0) . $$
Hạng tử $V(2)$ là chính góc đó, và $V(0)$ sinh bởi $\operatorname{diag}(1, 1, -2)$. Hai môđun $V(1)$ là không gian sinh bởi $E_{13}, E_{23}$ và không gian sinh bởi $E_{31}, E_{32}$. Chúng tạo thành một thành phần đẳng hình có số chiều $4$ (@fig:ssla-isotypic).
:::

::: figure fig:ssla-isotypic {fig=a9-ssla-isotypic width=0.9}
Môđun $\mathfrak{sl}_3$ của góc $\mathfrak{sl}_2$. Các cột là các trị riêng của $h$, và mỗi chấm là một vectơ cơ sở, với $z = \operatorname{diag}(1, 1, -2)$. Ba dải tô nền là các thành phần đẳng hình ứng với $V(2)$, $V(1)$ và $V(0)$, có các số chiều $3$, $4$ và $1$.
:::

::: example ex:ssla-isotypic-sl3 (Hai môđun của $\mathfrak{sl}_3$)
Cho $V = \mathbb{C}^3$ với $L = \mathfrak{sl}_3(\mathbb{C})$. Theo @ex:ssla-casimir-tensor, phần tử Casimir cắt $V \otimes V$ thành các tensor đối xứng, có số chiều $6$, và các tensor phản đối xứng, có số chiều $3$. Các tensor phản đối xứng tạo thành một môđun bất khả quy. Thật vậy, cho $W$ là một môđun con. Các ma trận đường chéo có ba hệ trị riêng khác nhau trên các $e_i \otimes e_j - e_j \otimes e_i$, nên $W \neq 0$ chứa một trong các vectơ này, và các $E_{kl}$ đưa nó đến các vectơ còn lại.

Các tensor đối xứng cũng tạo thành một môđun bất khả quy. Trên $e_i \otimes e_j + e_j \otimes e_i$ với $i \le j$ sáu hệ trị riêng khác nhau, nên một môđun con $W \neq 0$ chứa một trong các vectơ này. Từ $e_i \otimes e_j + e_j \otimes e_i$ với $i \neq j$ ma trận $E_{ij}$ cho $2e_i \otimes e_i$. Từ $e_i \otimes e_i$ các ma trận $E_{ki}$ cho mọi vectơ còn lại, lần lượt từng vectơ một. Vậy $V \otimes V$ là tổng của hai môđun bất khả quy không đẳng cấu, và mỗi môđun là một thành phần đẳng hình. Cũng như vậy $V \otimes V^* \cong \mathfrak{sl}_3 \oplus \mathbb{C}$.
:::

::: check chk:ssla-consequences
1. Cho $x \in \mathfrak{sl}_n(\mathbb{C})$ là một ma trận lũy linh. $x \otimes 1 + 1 \otimes x$ có lũy linh trên $\mathbb{C}^n \otimes \mathbb{C}^n$ không? Đưa ra hai lý do.
2. Trên một môđun $V$ của $\mathfrak{sl}_2$ phần tử $h$ có các trị riêng $3, 1, 1, 1, -1, -1, -1, -3$. Tìm các hạng tử.
3. Cho $\delta(x) = xv$ và cũng có $\delta(x) = xv'$ với mọi $x \in L$. Bạn biết gì về $v - v'$?
:::
