---
title: "Một toán tử trung tâm"
source: content/A9-lie-algebras/02-sl2-representations/07-sltw-casimir.md
source_hash: "0e66060b"
translator: agent
reviewed_by: ""
---

## Một toán tử giao hoán với mọi toán tử

Các toán tử $e$, $h$ và $f$ trên một môđun không giao hoán với nhau. Một tổ hợp bậc $2$ thì giao hoán với cả ba.

::: proposition prop:sltw-c-central (Toán tử $c$ là trung tâm) {lean="none: Mathlib has no Casimir element of sl2 in the enveloping algebra"}
Trên mọi môđun trên $\mathfrak{sl}_2$ toán tử
$$ c = ef + fe + \tfrac12 h^2 $$ {#eq:sltw-c}
giao hoán với $e$, $h$ và $f$.
:::

::: proof
Ta dùng $[ab, z] = a[b, z] + [a, z]b$ cho các toán tử. Với $[f, e] = -h$ và $[h, e] = 2e$,
$$ \begin{aligned} [ef, e] &= e[f, e] = -eh, \\ [fe, e] &= [f, e]e = -he, \\ [\tfrac12 h^2, e] &= \tfrac12(h \cdot 2e + 2e \cdot h) = he + eh . \end{aligned} $$
Tổng bằng $0$. Với $[e, f] = h$ và $[h, f] = -2f$, tương tự, $[ef, f] = hf$, $[fe, f] = fh$ và $[\tfrac12 h^2, f] = -hf - fh$, với tổng $0$. Cuối cùng, $[ef, h] = e[f, h] + [e, h]f = 2ef - 2ef = 0$. Tương tự $[fe, h] = 0$, và $h^2$ giao hoán với $h$.
:::

Lưu ý rằng $c$ là một toán tử trên $V$ chứ không phải một phần tử của $\mathfrak{sl}_2$. Tích $ef$ không có nghĩa trong một đại số Lie. Chương 10 dựng một đại số kết hợp chứa $c$. Với $ef = fe + h$ ta cũng có thể viết
$$ c = 2fe + h + \tfrac12 h^2 = 2ef - h + \tfrac12 h^2 . $$ {#eq:sltw-c-two-forms}

Chẳng hạn, trên $V(2)$, @ex:sltw-v2-v4 cho $ef = \operatorname{diag}(2, 2, 0)$, $fe = \operatorname{diag}(0, 2, 2)$ và $\tfrac12 h^2 = \operatorname{diag}(2, 0, 2)$. Tổng là $\operatorname{diag}(4, 4, 4)$, một vô hướng.

::: proposition prop:sltw-c-scalar (Vô hướng của $c$) {lean="none: Mathlib has no Casimir element of sl2, and the scalar needs the module V(m)"}
Trên $V(m)$ toán tử $c$ là vô hướng $m(m + 2)/2$.
:::

::: proof
Gọi $R$ là đại số các toán tử trên $V(m)$ sinh bởi $e$, $h$ và $f$. Một không gian con là một môđun con đối với $\mathfrak{sl}_2$ khi và chỉ khi nó là một môđun con đối với $R$, nên $V(m)$ là một [[simple-module|môđun đơn]] trên $R$. Theo @prop:sltw-c-central, $c$ giao hoán với $R$. Vậy [[schur-lemma|bổ đề Schur]], ở dạng @prop:ssm-schur-closed cho trường đóng đại số $\mathbb{C}$, nói rằng $c$ là một vô hướng.

Để tìm nó, áp dụng $c = 2fe + h + \tfrac12 h^2$ lên vectơ nguyên thủy $v_0$. Vì $ev_0 = 0$ và $hv_0 = mv_0$, $cv_0 = (m + \tfrac12 m^2)v_0 = \tfrac12 m(m + 2)v_0$.
:::

Các giá trị tăng theo $m \ge 0$, vì $\tfrac12(m + 1)(m + 3) - \tfrac12 m(m + 2) = m + \tfrac32 > 0$. Vậy hai môđun bất khả quy hữu hạn chiều có cùng vô hướng thì đẳng cấu (@fig:sltw-c-values).

::: figure fig:sltw-c-values {fig=a9-sltw-c-values width=0.85}
Vô hướng $m(m + 2)/2$ của $c$ trên $V(m)$ với $m = 0, \dots, 7$. Các giá trị $0, \tfrac32, 4, \tfrac{15}{2}, 12, \tfrac{35}{2}, 24, \tfrac{63}{2}$ tăng dần, nên $c$ phân biệt các môđun bất khả quy với nhau.
:::

::: algorithm alg:sltw-c (Ma trận của c trên một môđun)
Đầu vào: các ma trận của $e$, $h$, $f$ trên một môđun. Đầu ra: ma trận của $c$.

1. tính các tích $ef$, $fe$ và $h^2$.
2. trả về $ef + fe + \tfrac12 h^2$.
:::

```go file=examples/A9/sl2/sl2.go region=central
c := Add(Mul(v.E, v.F), Mul(v.F, v.E))
c = Add(c, Scale(big.NewRat(1, 2), Mul(v.H, v.H)))
```

Các phép thử tìm được $\tfrac{15}{2}$ trên $V(3)$ và $\tfrac{63}{2}$ trên $V(7)$. Trên $V(3) \otimes V(2)$ ma trận cỡ $12$ không phải là một vô hướng, và nó thỏa mãn $(c - \tfrac{35}{2})(c - \tfrac{15}{2})(c - \tfrac32) = 0$, đúng như phải có trên $V(5) \oplus V(3) \oplus V(1)$.

::: example ex:sltw-c-tensor (Tách một tích tensor bằng c)
Trên $V(1) \otimes V(1)$ hãy xét không gian trọng của $0$, với cơ sở $x \otimes y$, $y \otimes x$. Ở đây $h = 0$, nên $c = 2fe$ theo @eq:sltw-c-two-forms. Cả hai vectơ đi đến $x \otimes x$ dưới $e$, và $f(x \otimes x) = x \otimes y + y \otimes x$. Vậy $c$ đưa cả hai đến $2(x \otimes y + y \otimes x)$. Trên $x \otimes y + y \otimes x$ nó có trị riêng $4$, vô hướng của $V(2)$, và trên $x \otimes y - y \otimes x$ trị riêng $0$, vô hướng của $V(0)$. Vậy các không gian riêng của $c$ là hai hạng tử.
:::

## Mọi môđun là một tổng trực tiếp của các môđun bất khả quy

::: proposition prop:sltw-complete-reducibility (Các môđun hữu hạn chiều là nửa đơn) {lean="none: Mathlib has no complete reducibility for modules of sl2; the proof uses the Casimir element"}
Mọi môđun hữu hạn chiều trên $\mathfrak{sl}_2(\mathbb{C})$ là một tổng trực tiếp của các môđun bất khả quy. Vậy nó là một [[semisimple-module|môđun nửa đơn]], và mỗi môđun con có một phần bù là môđun con.
:::

::: proof
Cho $V$ là một môđun hữu hạn chiều.

*Bước 1: một trị riêng của $c$.* Theo @thm:jor-decomposition, $V$ là tổng trực tiếp của các [[generalized-eigenspace|không gian riêng suy rộng]] của $c$. Mỗi không gian này là hạt nhân của một lũy thừa của $c - a$ với một $a \in \mathbb{C}$ nào đó. Nó là một môđun con, vì $c$ giao hoán với $e$, $h$ và $f$. Vậy ta có thể giả sử rằng $c - a$ lũy linh trên $V$, và $V \ne 0$. Cho $U$ là một thương khác không của $V$. Như trong chứng minh của @prop:sltw-symmetric, $U$ có một dãy các môđun con với các thương bất khả quy. Trên mỗi thương $V(m)$, $c$ là vô hướng $m(m + 2)/2$, và $c - a$ lũy linh, nên $m(m + 2)/2 = a$. Các vô hướng ứng với các $m$ khác nhau thì khác nhau. Vậy cùng một $m$ xuất hiện cho mọi thương trong mọi dãy như vậy, với mọi $U$.

*Bước 2: trọng cao nhất.* Cho $V$ có một dãy với $r$ thương $V(m)$. Theo @eq:sltw-count-strings các trọng của $V$ là $m, m - 2, \dots, -m$, mỗi trọng có $n_\lambda = r$. Gọi $P$ là không gian riêng suy rộng của $h$ ứng với $m$, nên $\dim P = r$. Vì $(h - \lambda - 2)e = e(h - \lambda)$ và $(h - \lambda + 2)f = f(h - \lambda)$, $e$ và $f$ chuyển các không gian riêng suy rộng của $h$ theo cùng cách như các không gian trọng. Các số $m + 2$ và $-m - 2$ không phải là các trọng của $V$, nên $eP = 0$ và $f^{m+1}P = 0$.

*Bước 3: $h$ là vô hướng $m$ trên $P$.* Trước hết, $f^m$ là đơn ánh trên $P$. Hạt nhân $K$ của $f^m$ trên $P$ ổn định dưới $h$, vì $hf^m = f^m(h - 2m)$. Nếu $K \ne 0$, thì $K$ chứa một vectơ riêng $v$ của $h$. Trị riêng của nó là $m$, và $ev = 0$, nên $v$ nguyên thủy có trọng $m$. Nhưng khi đó $f^mv \ne 0$ theo @thm:sltw-classification, một mâu thuẫn. Bây giờ lấy $v \in P$ bất kỳ. Theo @lem:sltw-commutation,
$$ 0 = e f^{m+1} v = f^{m+1} e v + (m + 1) f^m (h - m) v = (m + 1) f^m(h - m)v . $$
Vì $(h - m)v \in P$ và $f^m$ là đơn ánh trên $P$, $(h - m)v = 0$.

*Bước 4: đủ các dây.* Vậy mọi $v \in P$ khác không là một vectơ nguyên thủy có trọng $m$, và nó sinh ra một môđun con bất khả quy theo @thm:sltw-classification. Gọi $S$ là tổng của các môđun con này. Trong $V/S$ bội của trọng $m$ là $r - r = 0$, vì $P \subseteq S$. Nếu $V/S \ne 0$, thì theo bước 1 nó có một dãy với các thương $V(m)$, và trọng $m$ xuất hiện trong nó, một mâu thuẫn. Vậy $V = S$ là một tổng của các môđun con bất khả quy.

Như trong chứng minh của @prop:sltw-c-scalar, các môđun con đối với $\mathfrak{sl}_2$ là các môđun con đối với đại số sinh bởi $e$, $h$ và $f$. Vậy @thm:ssm-equivalent áp dụng được: một tổng của các môđun đơn là một tổng trực tiếp của các môđun đơn, và mỗi môđun con có một phần bù.
:::

Vậy trên mọi môđun hữu hạn chiều trên $\mathfrak{sl}_2(\mathbb{C})$ toán tử $h$ chéo hóa được, và $n_\lambda = \dim V_\lambda$. Các số $a_m = \dim V_m - \dim V_{m+2}$ mô tả môđun một cách trọn vẹn: hai môđun có cùng các trọng và các bội thì đẳng cấu.

::: pitfall
Mệnh đề không đúng cho mọi đại số Lie. Đường thẳng sinh bởi $e$ là một đại số Lie abel, và $\mathbb{C}^2$ là một môđun trên nó, trong đó $\mathbb{C}\mathbf{e}_1$ là một môđun con không có phần bù.
:::

Chương 5 định nghĩa một toán tử như $c$ cho mọi đại số Lie nửa đơn trên $\mathbb{C}$, đó là phần tử Casimir, và dùng nó để chứng minh cùng kết quả ở đó. @exr:sltw-second-proof thực hiện chứng minh ấy cho $\mathfrak{sl}_2$.

::: check chk:sltw-casimir
1. $c$ là vô hướng nào trên $V(8)$? Có một môđun bất khả quy hữu hạn chiều nào mà trên đó $c$ là $5$ không?
2. Tìm vết của $c$ trên $V(2) \oplus V(1)$.
3. Trong bước 3 của chứng minh cuối cùng, ta dùng việc đặc số bằng $0$ ở đâu?
:::
