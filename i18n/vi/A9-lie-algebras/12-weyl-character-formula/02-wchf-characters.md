---
title: "Đặc trưng hình thức"
source: content/A9-lie-algebras/12-weyl-character-formula/02-wchf-characters.md
source_hash: "b24435f9"
translator: agent
reviewed_by: ""
---

Một môđun hữu hạn chiều là một tổng của các không gian trọng. Ta viết các trọng của nó, cùng các bội, thành một phần tử của một vành, sao cho các tổng và các tích tensor của các môđun trở thành các tổng và các tích.

## Vành nhóm của dàn trọng

::: definition def:wchf-group-ring (Vành nhóm của dàn trọng)
Cho $\mathbb{Z}[\Lambda]$ là nhóm abel tự do với một cơ sở $\{e^\mu : \mu \in \Lambda\}$. Các phần tử của nó là các tổng $\sum_\mu a_\mu e^\mu$ với $a_\mu \in \mathbb{Z}$, hầu hết bằng $0$. Tích là song tuyến tính với
$$ e^\mu e^\nu = e^{\mu + \nu} . $$
Với tích này $\mathbb{Z}[\Lambda]$ là một vành giao hoán với $1 = e^0$, vành nhóm của $\Lambda$.
:::

::: lean def:wchf-group-ring
:::

Ở đây $e^\mu$ là một ký hiệu, không phải là một giá trị của hàm mũ. Cho $x_i = e^{\omega_i}$. Các trọng cơ bản là một cơ sở của $\Lambda$ (@prop:hwm-lattice-basis). Vậy $e^\mu$ với $\mu = \sum p_i\omega_i$ là đơn thức $x_1^{p_1} \cdots x_\ell^{p_\ell}$. Do đó $\mathbb{Z}[\Lambda]$ là vành các đa thức theo $x_1, \dots, x_\ell$ và các nghịch đảo của chúng. Nó nằm trong trường các hàm hữu tỉ, nên nó là một miền nguyên.

Nhóm Weyl tác động lên vành này bởi $w(e^\mu) = e^{w\mu}$. Mỗi $w$ là một tự đẳng cấu của vành, vì $w(\mu + \nu) = w\mu + w\nu$.

## Đặc trưng

::: definition def:wchf-formal-character (Đặc trưng hình thức)
Cho $V$ là một $\mathfrak{g}$-môđun hữu hạn chiều. Khi đó **đặc trưng hình thức** của nó là
$$ \operatorname{ch} V = \sum_{\mu \in \Lambda} (\dim V_\mu)\, e^\mu \in \mathbb{Z}[\Lambda] . $$
Với $\lambda \in \Lambda^+$ và $\mu \in \Lambda$ ta viết $m_\lambda(\mu) = \dim L(\lambda)_\mu$.
:::

::: lean def:wchf-formal-character
:::

Theo @prop:hwm-weights-integral mọi trọng của $V$ đều thuộc $\Lambda$, nên không trọng nào bị mất. Tổng các hệ số của $\operatorname{ch} V$ là $\dim V$.

::: proposition prop:wchf-character-ring (Các quy tắc cho đặc trưng) {lean="none: needs characters of modules of finite dimension, which Mathlib does not have for Lie algebras"}
Cho $V$ và $V'$ là các $\mathfrak{g}$-môđun hữu hạn chiều, và cho $w \in W$.

1. $\operatorname{ch}(V \oplus V') = \operatorname{ch} V + \operatorname{ch} V'$. Nếu $U$ là một môđun con của $V$, thì $\operatorname{ch} V = \operatorname{ch} U + \operatorname{ch}(V/U)$.
2. $\operatorname{ch}(V \otimes V') = \operatorname{ch} V \cdot \operatorname{ch} V'$.
3. $w(\operatorname{ch} V) = \operatorname{ch} V$.
4. $\operatorname{ch} V^*$ có được từ $\operatorname{ch} V$ khi thay mỗi $e^\mu$ bằng $e^{-\mu}$.
:::

::: proof
1. Theo @lem:hwm-weights, $U$ là tổng trực tiếp của các không gian $U \cap V_\mu$. Vậy $(V/U)_\mu \cong V_\mu/(U \cap V_\mu)$, và các số chiều cộng lại. Trường hợp $U = V'$ trong $V \oplus V'$ là khẳng định đầu tiên.

2. Chọn các cơ sở $(v_i)$ của $V$ và $(v'_j)$ của $V'$ gồm các vectơ trọng, có các trọng $\mu_i$ và $\nu_j$. Với $h \in H$ ta có $h(v_i \otimes v'_j) = hv_i \otimes v'_j + v_i \otimes hv'_j = (\mu_i + \nu_j)(h)\, v_i \otimes v'_j$. Các $v_i \otimes v'_j$ là một cơ sở của $V \otimes V'$, nên
$$ \operatorname{ch}(V \otimes V') = \sum_{i,j} e^{\mu_i + \nu_j} = \Bigl(\sum_i e^{\mu_i}\Bigr)\Bigl(\sum_j e^{\nu_j}\Bigr) . $$

3. Theo @prop:hwm-weights-integral, $\dim V_{w\mu} = \dim V_\mu$.

4. Trong cơ sở của $V^*$ đối ngẫu với $(v_i)$, phần tử $h$ tác động lên vectơ thứ $i$ như $-\mu_i(h)$.
:::

::: proposition prop:wchf-character-determines (Đặc trưng xác định môđun) {lean="none: needs Weyl's theorem and the theorem of the highest weight, which Mathlib does not have"}
Cho $V$ và $V'$ là các $\mathfrak{g}$-môđun hữu hạn chiều. Nếu $\operatorname{ch} V = \operatorname{ch} V'$, thì $V \cong V'$.
:::

::: proof
Dùng quy nạp theo $\dim V = \dim V'$. Nếu nó là $0$, thì không có gì phải chứng minh. Nếu không, cho $\lambda$ là tối đại, đối với thứ tự $\leq$, trong số các $\mu$ có hệ số $\neq 0$ trong $\operatorname{ch} V$. Khi đó $\mathfrak{n}^+V_\lambda = 0$, nên mỗi $v \in V_\lambda$ khác không là một vectơ trọng cao nhất. Theo @cor:hwm-irreducible nó sinh ra một môđun con bất khả quy đẳng cấu với $L(\lambda)$. Theo định lý Weyl $V \cong L(\lambda) \oplus U$ với một môđun $U$. Điều tương tự đúng với $V'$ và một môđun $U'$. Theo @prop:wchf-character-ring, $\operatorname{ch} U = \operatorname{ch} V - \operatorname{ch} L(\lambda) = \operatorname{ch} U'$. Theo quy nạp $U \cong U'$, và $V \cong V'$.
:::

Vậy việc phân tích một môđun là một phép tính trong $\mathbb{Z}[\Lambda]$: trừ $\operatorname{ch} L(\lambda)$ với một trọng tối đại $\lambda$, và lặp lại. Muốn vậy ta cần các đặc trưng $\operatorname{ch} L(\lambda)$.

## Hai ví dụ

::: example ex:wchf-sl2-character (Các đặc trưng của $\mathfrak{sl}_2$)
Ở đây $\Lambda = \mathbb{Z}\omega_1$ và $x = e^{\omega_1}$, nên $\mathbb{Z}[\Lambda] = \mathbb{Z}[x, x^{-1}]$. Môđun $V(m)$ có các trọng $m, m - 2, \dots, -m$, mỗi trọng một lần. Vậy @eq:wchf-sl2-quotient nói rằng
$$ \operatorname{ch} V(m) = \frac{x^{m+1} - x^{-m-1}}{x - x^{-1}} . $$ {#eq:wchf-sl2-character}
Thương có nghĩa là $(x - x^{-1})\operatorname{ch} V(m) = x^{m+1} - x^{-m-1}$. Trong một miền nguyên điều này xác định $\operatorname{ch} V(m)$. @fig:wchf-sl2-character cho thấy tích với $m = 4$.
:::

::: figure fig:wchf-sl2-character {fig=a9-wchf-sl2-character width=0.92}
Bên trái, năm số hạng của $\operatorname{ch} V(4)$, tại các trọng $4, 2, 0, -2, -4$. Bên phải, tích với $x - x^{-1}$. Phép nhân với $x$ chuyển các chấm lên một bước, và phép nhân với $-x^{-1}$ chuyển chúng xuống một bước với dấu $-$. Bốn cặp triệt tiêu nhau, và còn lại $x^5 - x^{-5}$.
:::

::: example ex:wchf-sl3-characters (Các đặc trưng của $\mathfrak{sl}_3$)
Cho $x_i = e^{\varepsilon_i}$ với $i = 1, 2, 3$. Vì $\varepsilon_1 + \varepsilon_2 + \varepsilon_3 = 0$ trên $H$, ta có $x_1x_2x_3 = 1$. Khi đó
$$ \operatorname{ch} \mathbb{C}^3 = x_1 + x_2 + x_3, \qquad \operatorname{ch}(\mathbb{C}^3)^* = x_1^{-1} + x_2^{-1} + x_3^{-1} . $$
Môđun phụ hợp có đặc trưng $2 + \sum_{i \neq j} x_ix_j^{-1}$. Đó là $\operatorname{ch} \mathbb{C}^3 \cdot \operatorname{ch}(\mathbb{C}^3)^* - 1$. Theo @prop:wchf-character-determines, $\mathbb{C}^3 \otimes (\mathbb{C}^3)^* \cong L(1, 1) \oplus L(0, 0)$.
:::

Nhóm $W$ ở đây là $S_3$. Nó hoán vị $x_1, x_2, x_3$, và các đặc trưng đối xứng theo các biến này.

::: check chk:wchf-characters
1. Tính $\operatorname{ch} V(2) \cdot \operatorname{ch} V(2)$ với $\mathfrak{sl}_2$ và viết nó thành một tổng các đặc trưng $\operatorname{ch} V(m)$.
2. Cho $f = e^{\omega_1}$ ở hạng một. Vì sao $f$ không phải là đặc trưng của một môđun?
3. Cho $V$ là một môđun của $\mathfrak{sl}_3$ với $\operatorname{ch} V = \operatorname{ch} V^*$. $V$ có đẳng cấu với $V^*$ không?
:::
