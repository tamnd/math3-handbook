---
title: Tính chẻ ra
source: content/A6-modules/02-exact-sequences/04-exsq-split.md
source_hash: "d85e2587"
translator: agent
reviewed_by: ""
---

## Bổ đề chẻ ra trên một vành bất kỳ

Một dãy khớp ngắn $0 \to N \xrightarrow{f} M \xrightarrow{g} P \to 0$ là một [[split-exact-sequence|dãy khớp chẻ ra]] khi $g$ có một nghịch đảo phải $s$, tức là một đồng cấu với $gs = \mathrm{id}_P$. A4 đã chứng minh bổ đề chẻ ra (@thm:modh-split): dãy chẻ ra khi và chỉ khi $f$ có một nghịch đảo trái, và khi và chỉ khi có một đẳng cấu $N \oplus P \to M$ khớp với các ánh xạ. Chứng minh đó chỉ dùng tổng, hạt nhân và tính khớp của hàng, và không bao giờ nhân hai vô hướng với nhau, nên nó đúng nguyên văn cho môđun trái trên một vành bất kỳ. Bổ đề năm ngắn cho ngay điều kiện cuối. Nếu có $s$, thì ánh xạ $h(n, p) = f(n) + s(p)$ là một ánh xạ giữa các dãy khớp ngắn, đi từ $0 \to N \to N \oplus P \to P \to 0$ tới dãy đã cho, với ánh xạ đồng nhất ở cả hai đầu. Vậy $h$ là một đẳng cấu theo @prop:exsq-short-five.

## Những dãy không chẻ ra

Cho $p$ là một số nguyên tố. Dãy
$$ 0 \to \mathbb{Z}/p \xrightarrow{\ f\ } \mathbb{Z}/p^2 \xrightarrow{\ g\ } \mathbb{Z}/p \to 0, \qquad f(x) = px, \quad g(x) = x \bmod p, $$ {#eq:exsq-zp2}
là khớp: $f$ là đơn ánh, $g$ là toàn ánh, và cả $\operatorname{im} f$ lẫn $\ker g$ đều là tập các bội của $p$. Dãy này không chẻ ra. Một phép chẻ $s$ sẽ biến $1$ thành một phần tử $y$ với $py = s(p \cdot 1) = s(0) = 0$. Trong $\mathbb{Z}/p^2$, các phần tử với $py = 0$ là các bội của $p$, và $g$ biến chúng thành $0$ chứ không thành $1$. Còn một cách nhìn khác: một phép chẻ sẽ cho $\mathbb{Z}/p^2 \cong \mathbb{Z}/p \oplus \mathbb{Z}/p$, nhưng $\mathbb{Z}/p^2$ có một phần tử cấp $p^2$ còn $\mathbb{Z}/p \oplus \mathbb{Z}/p$ thì không có phần tử nào như vậy. @fig:exsq-split so sánh hai nhóm cấp $4$.

::: figure fig:exsq-split {fig=a6-exsq-split width=0.9}
Bảng cộng của $\mathbb{Z}/2 \oplus \mathbb{Z}/2$, trong đó $ab$ thay cho $(a, b)$, và bảng cộng của $\mathbb{Z}/4$, theo thứ tự $0, 2, 1, 3$. Các ô tô màu là các tổng rơi vào nhóm con gồm hai phần tử đầu. Các ô có viền chứa $x + x$ với hai phần tử $x$ nằm trên $1$. Ở bên trái các ô đó chứa $(0, 0)$, nên dãy chẻ ra. Ở bên phải chúng chứa $2$, nên không có phần tử nào nằm trên $1$ có cấp $2$, và dãy không chẻ ra.
:::

## Trên một vành chia, mọi dãy đều chẻ ra

Trên một trường, mọi dãy khớp ngắn của các không gian vectơ đều chẻ ra (A2, @prop:quo-split). Chứng minh đó vẫn dùng được trên một vành chia.

::: proposition prop:exsq-division-ring-splits (Các dãy trên một vành chia đều chẻ ra)
Cho $D$ là một vành chia. Mọi dãy khớp ngắn $0 \to N \to M \xrightarrow{g} P \to 0$ của các $D$-môđun trái đều chẻ ra.
:::

::: proof
Chứng minh của A2 rằng mọi không gian vectơ đều có cơ sở (@thm:fld-basis-exists) dùng bổ đề Zorn, các tổng và nghịch đảo của các vô hướng khác không. Nó không hề dùng $ab = ba$, nên nó đúng cho các $D$-môđun trái: $P$ có một cơ sở, nên $P$ là môđun tự do. Một dãy khớp ngắn kết thúc bằng một môđun tự do thì chẻ ra (A4, @prop:modh-free-splits), và chứng minh đó cũng đúng trên mọi vành: chọn $m_i$ với $g(m_i) = e_i$ cho mỗi vectơ cơ sở $e_i$ của $P$, rồi đặt $s(e_i) = m_i$.
:::

::: lean prop:exsq-division-ring-splits
:::

Vậy trên một vành chia, mọi môđun con đều là một hạng tử trực tiếp. Chương 10 chỉ ra rằng các vành mà mọi môđun trên chúng đều có tính chất này chính là các vành nửa đơn, chẳng hạn $M_n(D)$ và các đại số nhóm $\mathbb{C}[G]$ của các nhóm hữu hạn. Trên $\mathbb{Z}$ tính chất này không còn đúng, như @eq:exsq-zp2 cho thấy.

::: check chk:exsq-split
1. Dãy $0 \to \mathbb{Z}/2 \xrightarrow{f} \mathbb{Z}/6 \xrightarrow{g} \mathbb{Z}/3 \to 0$, với $f(x) = 3x$ và $g(x) = x \bmod 3$, có chẻ ra không? Nếu có, hãy cho $s$.
2. Dãy $0 \to 2\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$ có chẻ ra không?
3. Trên $\mathbb{H}$, môđun trái $\mathbb{H}^2$ có môđun con $\mathbb{H} \cdot (1, i)$. Tìm một phần bù của nó.
:::
