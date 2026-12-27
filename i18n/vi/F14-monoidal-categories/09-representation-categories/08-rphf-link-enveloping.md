---
title: "Đại số bao phổ dụng là đại số Hopf"
source: content/F14-monoidal-categories/09-representation-categories/08-rphf-link-enveloping.md
source_hash: "03c5ed6e"
translator: agent
reviewed_by: ""
---

## Đại số bao phổ dụng là đại số Hopf {#sec:rphf-a9-link link=A9}

Mục này nối chương này với A9, và phần còn lại của cuốn sách không phụ thuộc vào nó.

Cho $L$ là một đại số Lie trên một trường $K$. Nếu $V$ và $W$ là các môđun trên $L$ thì $x \in L$ tác động lên $V \otimes W$ bởi $x (v \otimes w) = xv \otimes w + v \otimes xw$, và tác động lên $V^*$ bởi $(xf)(v) = -f(xv)$ (@prop:lalg-new-modules). Đây là khuôn mẫu của @thm:rphf-bialgebra và @prop:rphf-dual với một phần tử nguyên thủy $x$. Đại số đứng sau khuôn mẫu này là [[universal-enveloping-algebra|đại số bao phổ dụng]] $U(L)$, vì các môđun của nó là các $L$-môđun (@prop:pbw-modules).

::: proposition prop:rphf-enveloping (Đại số Hopf của một đại số Lie)
Cho $L$ là một đại số Lie trên một trường $K$, có số chiều tùy ý.

1. Đại số $U(L)$ có đúng một cấu trúc đại số Hopf sao cho mỗi $x \in L$ là nguyên thủy. Cấu trúc này có $\varepsilon(x) = 0$ và $S(x) = -x$ với $x \in L$, và nó đối giao hoán. Tích tensor và đối ngẫu của các môđun trên $U(L)$ là tích tensor và đối ngẫu của các $L$-môđun.
2. Nếu $K$ có đặc số 0 thì các phần tử nguyên thủy của $U(L)$ là các phần tử của $L$.
:::

::: proof
*Phần 1.* Đặt $\Delta(x) = x \otimes 1 + 1 \otimes x$ với $x \in L$. Các phần tử $x \otimes 1$ và $1 \otimes y$ giao hoán, nên
$$ \Delta(x) \Delta(y) - \Delta(y) \Delta(x) = [x, y] \otimes 1 + 1 \otimes [x, y] = \Delta([x, y]) . $$
Theo @thm:pbw-universal, ánh xạ này mở rộng thành đúng một đồng cấu đại số $\Delta \colon U(L) \to U(L) \otimes U(L)$, và ánh xạ $x \mapsto 0$ mở rộng thành $\varepsilon \colon U(L) \to K$. Các luật của một đối đại số là các đẳng thức giữa các đồng cấu đại số, nên chỉ cần kiểm tra chúng với $x \in L$. Với các phần tử này, cả hai vế của luật đối kết hợp đều là $x \otimes 1 \otimes 1 + 1 \otimes x \otimes 1 + 1 \otimes 1 \otimes x$. Các luật đối đơn vị và luật đối giao hoán đúng vì cùng một lý do. Theo @prop:pbw-products, có một ánh xạ tuyến tính $S$ với $S(1) = 1$, $S(uv) = S(v) S(u)$ và $S(x) = -x$. Với $x \in L$, ta có $S(x) 1 + S(1) x = 0 = \varepsilon(x) 1$, nên theo @lem:hpfm-generators, $S$ là một ánh xạ đối cực. Đối đơn vị và ánh xạ đối cực được xác định bởi $\Delta$. Trên $V \otimes W$ và trên $V^*$, phần tử $x$ tác động lần lượt bởi $\Delta(x)$ và $S(x)$, và đó là các công thức ở trước mệnh đề. Vì $L$ sinh ra $U(L)$, khẳng định cuối cùng được chứng minh.

*Phần 2.* Cho $(x_i)_{i \in I}$ là một cơ sở của $L$ với một thứ tự toàn phần trên $I$. Với một họ $a = (a_i)$ các số tự nhiên, trong đó chỉ có hữu hạn số khác 0, gọi $x^{(a)}$ là tích của các phần tử $x_i^{a_i} / a_i!$ theo thứ tự của $I$. Theo @thm:pbw-theorem, các phần tử này là một cơ sở của $U(L)$. Trong $\Delta(x_i)^n = (x_i \otimes 1 + 1 \otimes x_i)^n$, hai hạng tử giao hoán. Vậy định lý nhị thức cho $\Delta(x_i^n / n!) = \sum_{j + k = n} x_i^j / j! \otimes x_i^k / k!$. Tích trên tất cả các $i$ theo thứ tự là
$$ \Delta(x^{(a)}) = \sum_{b + c = a} x^{(b)} \otimes x^{(c)} . $$ {#eq:rphf-divided}
Cho $u = \sum_a k_a x^{(a)}$ là một phần tử nguyên thủy. Với $b \ne 0$ và $c \neq 0$, hệ số của $x^{(b)} \otimes x^{(c)}$ trong $\Delta(u)$ là $k_{b + c}$, còn trong $u \otimes 1 + 1 \otimes u$ hệ số đó bằng 0. Vậy $k_a = 0$ nếu tổng của các $a_i$ ít nhất là 2. Hệ số của $1 \otimes 1$ cho $k_0 = 2 k_0$, nên $k_0 = 0$. Do đó $u$ là một tổ hợp của các $x_i$.
:::

Vậy trong đặc số 0, đại số Hopf $U(L)$ nhớ được đại số Lie $L$ cùng với móc $xy - yx$ của nó, cũng như đại số nhóm $K[G]$ nhớ được $G$ dưới dạng các phần tử kiểu nhóm của nó. Trong đặc số $p > 0$, phần 2 không còn đúng nếu $L \ne 0$. Với $x \in L$, phần tử $x^p$ cũng là nguyên thủy, vì các hệ số nhị thức nằm giữa hai đầu đều chia hết cho $p$. Nếu $x \neq 0$ thì $x^p$ không thuộc $L$, theo @thm:pbw-theorem cho một cơ sở của $L$ chứa $x$.
