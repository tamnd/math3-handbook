---
title: Ánh xạ cân bằng
source: content/A6-modules/05-tensor-modules/01-tnsm-balanced.md
source_hash: "90f1a924"
translator: agent
reviewed_by: ""
---

## Từ không gian vectơ đến môđun

A2, Chương 11 đã xây dựng [[tensor-product|tích tensor]] $V \otimes W$ của hai không gian vectơ trên một trường $F$. Mỗi ánh xạ song tuyến tính $\beta : V \times W \to U$ phân tích qua đúng một ánh xạ tuyến tính $\tilde\beta : V \otimes W \to U$, với $\tilde\beta(v \otimes w) = \beta(v, w)$ (@def:tp-tensor-product). Nếu $V$ và $W$ có các cơ sở $e_1, \dots, e_m$ và $f_1, \dots, f_n$, thì $mn$ tensor $e_i \otimes f_j$ là một cơ sở của $V \otimes W$ (@thm:tp-basis).

Một môđun thường không có cơ sở, và tích tensor của nó có thể nhỏ hơn nhiều. Để xét một trường hợp trên $\mathbb{Z}$, cho $\beta : \mathbb{Z}/4 \times \mathbb{Z}/6 \to A$ là một ánh xạ vào một nhóm abel $A$, cộng tính theo từng biến, và đặt $g = \beta(1, 1)$. Tính cộng tính cho $\beta(a, b) = ab\, g$. Ngoài ra $4g = \beta(4, 1) = \beta(0, 1) = 0$ và $6g = \beta(1, 6) = \beta(1, 0) = 0$, nên $2g = 6g - 4g = 0$. Do đó $\beta(a, b)$ chỉ phụ thuộc vào $ab \bmod 2$.

Ánh xạ $\mu(a, b) = ab \bmod 2$ từ $\mathbb{Z}/4 \times \mathbb{Z}/6$ đến $\mathbb{Z}/2$ được xác định tốt. Khi thay đổi $a$ một bội của $4$, hoặc thay đổi $b$ một bội của $6$, thì $ab$ thay đổi một số chẵn. Nó cộng tính theo từng biến. Mỗi $\beta$ đều bằng $h \circ \mu$, trong đó $h : \mathbb{Z}/2 \to A$ là đồng cấu với $h(1) = g$, đồng cấu này tồn tại vì $2g = 0$. Vậy $\mu$ là ánh xạ tổng quát nhất thuộc loại này, và tích tensor của $\mathbb{Z}/4$ và $\mathbb{Z}/6$ sẽ là $\mathbb{Z}/2$, mặc dù $4 \cdot 6 = 24$ (@prop:tnsm-cyclic-groups ở @sec:tnsm-over-z).

Trên một vành $R$, có hai điều thay đổi. Các ánh xạ trên $M \times N$ nhận giá trị trong một nhóm abel. Khi $R$ không giao hoán, $R$ phải tác động lên $M$ từ bên phải và lên $N$ từ bên trái. @fig:tnsm-opening cho thấy tính chất phổ dụng mà @sec:tnsm-construction chứng minh.


## Ánh xạ cân bằng

Một $R$-môđun phải $M$, viết là $M_R$, có một tác động $M \times R \to M$ với $m(rs) = (mr)s$ (@def:lmod-right-module).

::: definition def:tnsm-balanced-map (Ánh xạ cân bằng)
Cho $R$ là một vành, $M$ là một $R$-môđun phải, $N$ là một $R$-môđun trái và $A$ là một nhóm abel. Một ánh xạ $\beta : M \times N \to A$ là một **ánh xạ cân bằng**, hay một ánh xạ $R$-cân bằng, khi với mọi $m, m' \in M$, $n, n' \in N$ và $r \in R$:

1. $\beta(m + m', n) = \beta(m, n) + \beta(m', n)$;
2. $\beta(m, n + n') = \beta(m, n) + \beta(m, n')$;
3. $\beta(mr, n) = \beta(m, rn)$.
:::

::: lean def:tnsm-balanced-map
:::

Quy tắc 1 và 2 nói rằng $\beta$ cộng tính theo từng biến. Chúng cho $\beta(0, n) = \beta(m, 0) = 0$ và $\beta(km, n) = k\, \beta(m, n) = \beta(m, kn)$ với mỗi số nguyên $k$. Quy tắc 3 chuyển một vô hướng qua dấu phẩy.

::: example ex:tnsm-balanced (Bốn ánh xạ cân bằng)
1. Tác động. Cho $R$ tác động lên chính nó từ bên phải, và cho $N$ là một $R$-môđun trái. Ánh xạ $R \times N \to N$, $(r, n) \mapsto rn$, là cân bằng: quy tắc 1 và 2 là các luật phân phối của $N$, và quy tắc 3 là $(rs)n = r(sn)$.
2. Hàng và cột. Cho $M = R^{1 \times d}$ là các vectơ hàng trên $R$, một môđun phải với $(x_1, \dots, x_d)r = (x_1 r, \dots, x_d r)$, và cho $N = R^{d \times 1}$ là các vectơ cột, một môđun trái. Tích $\beta(x, y) = \sum_i x_i y_i$ là cân bằng, vì $\sum_i (x_i r) y_i = \sum_i x_i (r y_i)$. Điều này đúng trên mọi vành, chẳng hạn vành quaternion $\mathbb{H}$.
3. Trên $\mathbb{Z}$. Quy tắc 3 với $r = k$ suy ra từ quy tắc 1 và 2. Vậy một ánh xạ $\mathbb{Z}$-cân bằng là một ánh xạ cộng tính theo từng biến, chẳng hạn $\mu$ ở trên.
4. Một đích không có tác động. Ánh xạ $\beta : \mathbb{C} \times \mathbb{C} \to \mathbb{R}$, $\beta(z, w) = \operatorname{Re}(zw)$, là $\mathbb{C}$-cân bằng, vì $\operatorname{Re}((zr)w) = \operatorname{Re}(z(rw))$. Nhưng không có thừa số $i$ nào được đưa ra ngoài: $\beta(i, 1) = 0$, trong khi $i\,\beta(1, 1) = i$.
:::

Khi $R$ giao hoán, một [[bilinear-map|ánh xạ song tuyến tính]] $\beta : M \times N \to P$ vào một $R$-môđun $P$ là cân bằng, vì $\beta(mr, n) = r\beta(m, n) = \beta(m, rn)$. Trường hợp 4 cho thấy điều ngược lại không đúng.

## Vì sao các phía lại quan trọng

Trên một vành giao hoán, một môđun trái cũng là một môđun phải, với $mr = rm$. Nếu vành không giao hoán, quy tắc này không đúng: $m(rs) = (rs)m$ và $(mr)s = s(rm) = (sr)m$ khác nhau khi $rs \neq sr$. Một $R$-môđun phải là một môđun trái trên vành đối $R^{\mathrm{op}}$ (@def:lmod-opposite-ring, @prop:lmod-right-is-left).

Vì sao không lấy hai môđun trái và đòi hỏi $\beta(rm, n) = \beta(m, rn)$? Cho $\beta$ cộng tính theo từng biến và thỏa mãn quy tắc này, và chuyển $r$ rồi $s$ qua dấu phẩy:
$$ \beta((rs)m, n) = \beta(r(sm), n) = \beta(sm, rn) = \beta(m, s(rn)) = \beta(m, (sr)n). $$
Áp dụng quy tắc một lần cho $rs$ ta được $\beta((rs)m, n) = \beta(m, (rs)n)$. Trừ hai đẳng thức: $\beta(m, (rs - sr)n) = 0$ với mọi $m$, $n$, $r$ và $s$. Trong vành quaternion, $ij - ji = 2k$ khả nghịch, nên mỗi $n$ có dạng $(ij - ji)n'$ với $n' = (2k)^{-1} n$, và $\beta(m, n) = 0$. Vậy trên $\mathbb{H}$, khi cả hai môđun đều ở bên trái, ánh xạ duy nhất như vậy là $0$.

Với $M$ ở bên phải, cùng phép tính đó không cho điều kiện nào:
$$ \beta(m(rs), n) = \beta((mr)s, n) = \beta(mr, sn) = \beta(m, r(sn)) = \beta(m, (rs)n), $$
và đó chính là quy tắc 3 cho vô hướng $rs$. Viết $\beta(m, n)$ thành một tích $m \cdot n$. Khi đó quy tắc 3 là luật kết hợp $(m r) n = m (r n)$, như với hàng nhân cột trong trường hợp 2. Tích tensor $M \otimes_R N$ là nơi các tích này sống.

Nói chung $m \cdot n$ không có phép nhân vô hướng từ bên ngoài, trừ khi $M$ là một song môđun (@def:lmod-bimodule).

::: check chk:tnsm-balanced
1. Ánh xạ $\mathbb{Z}/4 \times \mathbb{Z}/6 \to \mathbb{Z}/3$, $(a, b) \mapsto ab \bmod 3$, có xác định tốt không?
2. Chứng minh rằng $\beta(m, n) = m + n$ trên $\mathbb{Z} \times \mathbb{Z}$ không cân bằng, còn $\beta(m, n) = 5mn$ thì cân bằng.
3. Cho $R = M_2(\mathbb{R})$, cho $M = \mathbb{R}^{1 \times 2}$ với tác động $x \mapsto xB$ với $B \in R$, và cho $N = \mathbb{R}^{2 \times 1}$ với $y \mapsto By$. Chứng minh rằng $(x, y) \mapsto xy$ là $R$-cân bằng.
4. Chứng minh rằng mỗi ánh xạ $\mathbb{Z}/2 \times \mathbb{Z}/3 \to A$ cộng tính theo từng biến đều bằng $0$.
:::
