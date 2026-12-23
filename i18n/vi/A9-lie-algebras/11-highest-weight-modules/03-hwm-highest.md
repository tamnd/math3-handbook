---
title: "Vectơ trọng cao nhất"
source: content/A9-lie-algebras/11-highest-weight-modules/03-hwm-highest.md
source_hash: "e991fcc1"
translator: agent
reviewed_by: ""
---

Trong $\mathfrak{sl}_2$ phần tử $e$ nâng các trọng và $f$ hạ chúng. Cơ sở nghiệm $\Delta$ tách mọi đại số nửa đơn theo cùng cách đó.

## Ba phần của đại số

Hai điều về các nghiệm dương là đủ. Theo @def:rsys-base mỗi nghiệm là một tổ hợp của các nghiệm đơn với các hệ số nguyên đều $\geq 0$ hoặc đều $\leq 0$. Vậy mọi nghiệm dương là một tổng của các nghiệm đơn, cho phép lặp lại. Nếu $\alpha, \beta \in \Phi^+$ và $\alpha + \beta$ là một nghiệm, thì các hệ số của nó $\geq 0$, và nó dương.

::: definition def:hwm-borel (Đại số con Borel)
Cho $\Phi^+$ là tập các nghiệm dương đối với $\Delta$. Đặt
$$ \mathfrak{n}^+ = \bigoplus_{\alpha \in \Phi^+} L_\alpha, \qquad \mathfrak{n}^- = \bigoplus_{\alpha \in \Phi^+} L_{-\alpha}, \qquad \mathfrak{b} = H \oplus \mathfrak{n}^+ . $$
Không gian $\mathfrak{b}$ là đại số con Borel của $\mathfrak{g}$ đối với $H$ và $\Delta$.
:::

::: lean def:hwm-borel
:::

Mọi nghiệm đều dương hoặc âm, nên phân tích không gian nghiệm @eq:rtsp-decomposition trở thành
$$ \mathfrak{g} = \mathfrak{n}^- \oplus H \oplus \mathfrak{n}^+ = \mathfrak{n}^- \oplus \mathfrak{b} . $$ {#eq:hwm-triangular}

::: lemma lem:hwm-triangular (Các phần là các đại số con) {lean="none: needs the triangular decomposition of a semisimple Lie algebra, which Mathlib does not have"}
Các không gian $\mathfrak{n}^+$, $\mathfrak{n}^-$ và $\mathfrak{b}$ là các đại số con của $\mathfrak{g}$, và $[\mathfrak{b}, \mathfrak{b}] \subseteq \mathfrak{n}^+$.
:::

::: proof
Cho $\alpha, \beta \in \Phi^+$. Khi đó $\alpha + \beta \neq 0$, vì các hệ số của nó $\geq 0$ và không phải tất cả là $0$. Theo @prop:rtsp-decomposition, $[L_\alpha, L_\beta]$ bằng $0$ hoặc nằm trong $L_{\alpha + \beta}$ với $\alpha + \beta$ là một nghiệm. Nghiệm này dương, nên $[\mathfrak{n}^+, \mathfrak{n}^+] \subseteq \mathfrak{n}^+$. Khi đổi dấu, cùng lập luận đó đúng cho $\mathfrak{n}^-$. Ngoài ra $[H, H] = 0$ và $[H, L_\alpha] \subseteq L_\alpha$. Vậy $[\mathfrak{b}, \mathfrak{b}] \subseteq \mathfrak{n}^+ \subseteq \mathfrak{b}$.
:::

Trong $\mathfrak{sl}_n$ đại số $\mathfrak{n}^+$ gồm các ma trận tam giác trên ngặt, $\mathfrak{n}^-$ gồm các ma trận tam giác dưới ngặt, và $\mathfrak{b}$ gồm các ma trận tam giác trên có vết $0$.

## Trọng trong các môđun có số chiều bất kỳ

Trong một môđun vô hạn chiều $H$ không nhất thiết có một vectơ riêng.

::: lemma lem:hwm-weights (Không gian trọng và môđun con) {lean="none: needs weight spaces of modules of infinite dimension in the book form; Mathlib does not state it"}
Cho $V$ là một $\mathfrak{g}$-môđun có số chiều bất kỳ.

1. $L_\alpha V_\mu \subseteq V_{\mu + \alpha}$ với $\alpha \in \Phi$ và $\mu \in H^*$.
2. Tổng của các không gian trọng của $V$ là trực tiếp.
3. Nếu $V$ là tổng của các không gian trọng của nó, thì mọi môđun con $W$ là tổng trực tiếp của các không gian $W \cap V_\mu$.
:::

::: proof
1. Với $x \in L_\alpha$, $v \in V_\mu$ và $h \in H$ ta có $hxv = [h, x]v + xhv = (\alpha(h) + \mu(h))xv$.

2 và 3. Cho $W$ là một môđun con, và cho $w = v_1 + \dots + v_r \in W$, trong đó $v_i \in V_{\mu_i}$ và $\mu_1, \dots, \mu_r$ khác nhau. Ta chứng tỏ rằng mỗi $v_i$ thuộc $W$. Điều này cho khẳng định 3. Với $W = 0$ nó nói rằng $v_1 + \dots + v_r = 0$ kéo theo $v_i = 0$ với mọi $i$, tức là khẳng định 2.

Mỗi hiệu $\mu_i - \mu_j$ với $i \neq j$ bằng $0$ trên một không gian con của $H$ nhỏ hơn $H$. Một không gian vectơ phức không phải là hợp hữu hạn của các không gian con như vậy. Vậy có $h \in H$ sao cho các số $c_i = \mu_i(h)$ khác nhau. Lấy đa thức
$$ P_i(t) = \prod_{j \neq i} \frac{t - c_j}{c_i - c_j} . $$
Nó bằng $1$ tại $c_i$ và bằng $0$ tại các $c_j$ khác. Toán tử $P_i(h)$ nhân $v_j$ với $P_i(c_j)$. Vậy $P_i(h)w = v_i$. Vectơ này thuộc $W$, vì $W$ là một môđun con.
:::

## Các vectơ mà các không gian nghiệm dương triệt tiêu

::: definition def:hwm-maximal-vector (Vectơ trọng cao nhất)
Cho $V$ là một $\mathfrak{g}$-môđun và $\lambda \in H^*$. Một **vectơ trọng cao nhất** có trọng $\lambda$ trong $V$ là một vectơ khác không $v \in V_\lambda$ sao cho $xv = 0$ với mọi $x \in \mathfrak{n}^+$. Nó còn được gọi là vectơ tối đại.
:::

::: lean def:hwm-maximal-vector
:::

Với $\mathfrak{sl}_2$ có $\Delta = \{\alpha\}$ và $\mathfrak{n}^+ = \mathbb{C}e$ đây là các vectơ nguyên thủy của @def:sltw-primitive.

::: definition def:hwm-highest-weight-module (Môđun trọng cao nhất)
Một $\mathfrak{g}$-môđun $V$ là một **môđun trọng cao nhất** với trọng cao nhất $\lambda$ nếu nó chứa một vectơ trọng cao nhất $v$ có trọng $\lambda$ với $V = U(\mathfrak{g})v$.
:::

::: lean def:hwm-highest-weight-module
:::

Theo @exr:pbw-modules, $U(\mathfrak{g})v$ là môđun con nhỏ nhất chứa $v$. Vậy $v$ sinh ra $V$.

::: pitfall pit:hwm-generates (Một vectơ như vậy không nhất thiết sinh ra môđun)
Một vectơ trọng cao nhất sinh ra một môđun con, có thể nhỏ hơn môđun. Trong $\mathbb{C}^3 \otimes \mathbb{C}^3$ các vectơ $e_1 \otimes e_1$ và $e_1 \otimes e_2 - e_2 \otimes e_1$ đều là vectơ trọng cao nhất, với các trọng $2\varepsilon_1$ và $\varepsilon_1 + \varepsilon_2$. Vectơ thứ nhất sinh ra một môđun con gồm các tensor đối xứng, còn vectơ thứ hai sinh ra một môđun con gồm các tensor phản đối xứng.
:::

## Cấu trúc của một môđun trọng cao nhất

Cho $Q^+$ là tập các tổng $\gamma = k_1\alpha_1 + \dots + k_\ell\alpha_\ell$ với các số nguyên $k_i \geq 0$. Với $\lambda, \mu \in H^*$ ta viết
$$ \mu \leq \lambda \quad \text{nếu} \quad \lambda - \mu \in Q^+ . $$ {#eq:hwm-order}
Các nghiệm đơn độc lập tuyến tính. Vậy nếu $\gamma$ và $-\gamma$ đều thuộc $Q^+$, thì $\gamma = 0$, và @eq:hwm-order là một thứ tự bộ phận trên $H^*$. Tính độc lập trên $\mathbb{C}$ đúng vì $\Delta$ có $\ell = \dim H$ phần tử và sinh ra $H^*$ (@thm:rtsp-euclidean, @thm:rsys-from-lie).

Đánh số các nghiệm dương là $\beta_1, \dots, \beta_N$. Chọn các vectơ khác không $x_j \in L_{\beta_j}$ và $y_j \in L_{-\beta_j}$. Các không gian nghiệm là các đường thẳng (@thm:rtsp-dim-one), nên các $y_j$ là một cơ sở của $\mathfrak{n}^-$, và các $x_j$ là một cơ sở của $\mathfrak{n}^+$.

::: theorem thm:hwm-structure (Môđun trọng cao nhất) {lean="none: needs the enveloping algebra and the PBW theorem, which Mathlib does not have"}
Cho $V$ là một môđun trọng cao nhất với trọng cao nhất $\lambda$, sinh bởi vectơ trọng cao nhất $v$.

1. Các vectơ $y_1^{a_1} \cdots y_N^{a_N}v$ với các số nguyên $a_j \geq 0$ sinh ra không gian $V$. Vậy $V = U(\mathfrak{n}^-)v$.
2. $V$ là tổng trực tiếp của các không gian trọng của nó. Chúng có số chiều hữu hạn, và mọi trọng $\mu$ của $V$ thỏa mãn $\mu \leq \lambda$.
3. $V_\lambda = \mathbb{C}v$.
4. $V$ có đúng một môđun con tối đại $V'$, và $V'$ chứa mọi môđun con của $V$ khác $V$. Vậy $V/V'$ là thương bất khả quy duy nhất của $V$.
:::

::: proof
Kế hoạch là xếp thứ tự cơ sở PBW với $\mathfrak{n}^-$ đứng trước, và đếm các đơn thức của mỗi trọng. Sau đó các môđun con tách thành các không gian trọng.

1. Cho $h_1, \dots, h_\ell$ là một cơ sở của $H$. Theo @eq:hwm-triangular và @thm:pbw-theorem các tích
$$ y_1^{a_1} \cdots y_N^{a_N}\, h_1^{b_1} \cdots h_\ell^{b_\ell}\, x_1^{c_1} \cdots x_N^{c_N} $$ {#eq:hwm-pbw-order}
là một cơ sở của $U(\mathfrak{g})$. Áp dụng một tích trong số đó lên $v$. Nếu một $c_j > 0$ nào đó, kết quả là $0$. Nếu mọi $c_j$ là $0$, các thừa số $h_i$ nhân $v$ với các số. Vậy $U(\mathfrak{g})v$ sinh bởi các vectơ $y_1^{a_1} \cdots y_N^{a_N}v$.

2. Theo @lem:hwm-weights vectơ $y_1^{a_1} \cdots y_N^{a_N}v$ nằm trong $V_{\lambda - \gamma}$ với
$$ \gamma = a_1\beta_1 + \dots + a_N\beta_N \in Q^+ . $$ {#eq:hwm-gamma}
Vậy $V$ là tổng của các không gian $V_{\lambda - \gamma}$ với $\gamma \in Q^+$. Tổng của mọi không gian trọng là trực tiếp, nên $V$ không có trọng nào khác, và $V_{\lambda - \gamma}$ sinh bởi các đơn thức thỏa mãn @eq:hwm-gamma. Tổng các hệ số của $\gamma$ ít nhất là $a_1 + \dots + a_N$. Vậy có hữu hạn đơn thức như vậy, và $\dim V_{\lambda - \gamma}$ hữu hạn.

3. Với $\gamma = 0$ mọi $a_j$ là $0$, và đơn thức duy nhất là chính $v$.

4. Cho $W \neq V$ là một môđun con. Theo @lem:hwm-weights nó là tổng trực tiếp của các không gian $W \cap V_\mu$. Nếu $W \cap V_\lambda \neq 0$, thì $v \in W$ theo khẳng định 3, và $W = V$. Vậy
$$ W \subseteq \bigoplus_{\mu \neq \lambda} V_\mu . $$
Cho $V'$ là tổng của mọi môđun con $W \neq V$. Nó nằm trong cùng tổng trực tiếp đó, nên $v \notin V'$ và $V' \neq V$. Vậy $V'$ là môđun con tối đại duy nhất, và $V/V'$ là thương bất khả quy duy nhất.
:::

Theo các khẳng định 2 và 3 trọng cao nhất của $V$ là trọng lớn nhất đối với thứ tự @eq:hwm-order. Vậy $V$ xác định $\lambda$, và nó xác định $v$ sai khác một thừa số.

Trong số chiều hữu hạn, định lý Weyl cho nhiều hơn.

::: corollary cor:hwm-irreducible (Số chiều hữu hạn) {lean="none: needs the structure theorem for highest weight modules, which Mathlib does not have"}
Một môđun trọng cao nhất hữu hạn chiều là bất khả quy.
:::

::: proof
Cho $V'$ là môđun con tối đại của $V$. Theo @thm:ssla-weyl có một môđun con $W$ với $V = V' \oplus W$. Vì $V' \neq V$, ta có $W \neq 0$, và do đó $W$ không nằm trong $V'$. Theo @thm:hwm-structure, $W = V$. Vậy $V' = 0$.
:::

::: example ex:hwm-sym2 (Lũy thừa đối xứng bậc hai)
Trong $S^2\mathbb{C}^3$ vectơ $e_1^2$ là một vectơ trọng cao nhất có trọng $2\varepsilon_1$. Nó sinh ra môđun:
$$ E_{21}e_1^2 = 2e_1e_2, \quad E_{31}e_1^2 = 2e_1e_3, \quad E_{21}^2e_1^2 = 2e_2^2, \quad E_{21}E_{31}e_1^2 = 2e_2e_3, \quad E_{31}^2e_1^2 = 2e_3^2 . $$
Theo @cor:hwm-irreducible, $S^2\mathbb{C}^3$ là bất khả quy. Với $\lambda = 2\varepsilon_1$ sáu trọng là $\lambda - a\alpha_1 - b\alpha_2$ với $(a, b) = (0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2)$.
:::

::: check chk:hwm-highest
1. Cho $V$ là môđun phụ hợp của $\mathfrak{sl}_n$ với $n \geq 2$. Tìm một vectơ trọng cao nhất, và viết trọng của nó theo các nghiệm đơn.
2. Cho $V$ và $V'$ là các môđun trọng cao nhất với các trọng cao nhất khác nhau. $V \oplus V'$ có thể là một môđun trọng cao nhất hay không?
:::
