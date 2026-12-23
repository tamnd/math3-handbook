---
title: "Dãy Bockstein"
source: content/A10-homological-algebra/02-long-exact-sequences/03-lexh-bockstein.md
source_hash: "e4ab0c4f"
translator: agent
reviewed_by: ""
---

## Đối đồng điều modulo n

Cho $C$ là một phức các nhóm abel không xoắn và $n \geq 1$. Phép nhân với $n$ là một cấu xạ phức $C \to C$, và nó là đơn cấu, vì không $C^i$ nào có một phần tử có cấp chia hết $n$ ngoài $0$. Vậy
$$ 0 \to C \xrightarrow{\ n\ } C \to C/nC \to 0 $$ {#eq:lexh-n}
là một dãy khớp ngắn các phức. Với một nhóm abel $M$, ta viết ${}_nM = \{x \in M : nx = 0\}$ cho *phần $n$-xoắn* của nó.

::: proposition prop:lexh-bockstein (Dãy Bockstein) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $C$ là một phức các nhóm abel không xoắn và $n \geq 1$.

1. Với mỗi $i$ có một dãy khớp ngắn tự nhiên
$$ 0 \to H^i(C)/nH^i(C) \to H^i(C/nC) \xrightarrow{\ \delta\ } {}_nH^{i+1}(C) \to 0 . $$ {#eq:lexh-bockstein}
Nếu $c \in C^i$ thỏa $dc = na$, thì $\delta$ gửi lớp của $c$ đến lớp của $a$.
2. Cho $\beta\colon H^i(C/nC) \to H^{i+1}(C/nC)$ là $\delta$ rồi đến phép rút gọn modulo $n$. Khi đó $\beta^2 = 0$.
3. $\beta$ là cấu xạ nối của dãy khớp ngắn $0 \to C/nC \xrightarrow{n} C/n^2C \to C/nC \to 0$.
:::

::: proof
Với phần 1, lấy dãy khớp dài của @eq:lexh-n. Cấu xạ mà $n$ cảm sinh trên $H^i(C)$ là phép nhân với $n$, vì $H^i$ là cộng tính. Đối hạt nhân của nó là $H^i(C)/nH^i(C)$, và trên $H^{i+1}(C)$ hạt nhân của nó là ${}_nH^{i+1}(C)$. Tính khớp tại ba số hạng ở giữa chúng cho @eq:lexh-bockstein. Công thức là @prop:lexh-delta-formula với phần tử nâng $b = c$. Một cấu xạ $C \to D$ giữa các phức các nhóm không xoắn cho một cấu xạ giữa các dãy @eq:lexh-n, nên @prop:lexh-natural cho tính tự nhiên.

Với phần 2, cho $\rho\colon H^i(C) \to H^i(C/nC)$ là phép rút gọn, ở mọi bậc. Khi đó $\beta^2 = \rho\,(\delta\rho)\,\delta$, và $\delta\rho = 0$ vì dãy dài là khớp.

Với phần 3, phép nhân với $n$ được định nghĩa tốt và là đơn cấu từ $C/nC$ đến $C/n^2C$, vì $C$ không xoắn. Các phép rút gọn $C \to C/nC$ và $C \to C/n^2C$ cùng cấu xạ đồng nhất của $C/nC$ lập thành một cấu xạ từ @eq:lexh-n đến dãy mới. Theo @prop:lexh-natural, cấu xạ nối mới là $\rho\delta = \beta$.
:::

Cấu xạ $\beta$ là **đồng cấu Bockstein**. Theo phần 3, nó chỉ cần phức $C/n^2C$.

## Câu hỏi mở đầu

Với một phức xích, phần xoắn trong @eq:lexh-bockstein là phần xoắn của $H_{i-1}(C)$. Lấy $n = 2$ và đồng điều $\mathbb{Z}, \mathbb{Z}/2, 0$ của @eq:lexh-opening. Các thương $H_i/2H_i$ có số chiều $1, 1, 0$, và các nhóm xoắn ${}_2H_{i-1}$ ở cùng các bậc $i = 0, 1, 2$ có số chiều $0, 0, 1$. Vậy đồng điều của $C/2C$ có số chiều $1, 1, 1$, với mọi phức các nhóm không xoắn có đồng điều này.

Trong trường hợp chung, cho đối đồng điều của $C$ là hữu hạn sinh. Một hạng tử $\mathbb{Z}$ của $H^i(C)$ cho $\mathbb{Z}/n$ trong $H^i(C/nC)$. Một hạng tử $\mathbb{Z}/m$ cho $\mathbb{Z}/\gcd(m, n)$ ở hai bậc: trong $H^i(C/nC)$ dưới dạng một thương, và trong $H^{i-1}(C/nC)$ dưới dạng phần xoắn. Chương 5 chỉ ra rằng @eq:lexh-bockstein chẻ ra khi các $C^i$ là tự do, nhưng không có cách chẻ ra tự nhiên nào.

## Đồng cấu Bockstein nhìn thấy gì

::: example ex:lexh-four (Một lớp cấp bốn)
Cho $C$ là $\mathbb{Z} \xrightarrow{4} \mathbb{Z}$ ở các bậc $0$ và $1$, và cho $n = 2$. Khi đó $H^0(C) = 0$ và $H^1(C) = \mathbb{Z}/4$. Phức $C/2C$ là $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2$, nên $H^0(C/2C) = H^1(C/2C) = \mathbb{Z}/2$, phù hợp với @eq:lexh-bockstein.

Cho $c = 1$ là phần tử sinh của $C^0$. Khi đó $dc = 4 = 2 \cdot 2$, nên $\delta[c]$ là lớp của $2$ trong $\mathbb{Z}/4$. Nó khác $0$. Nhưng rút gọn của nó modulo $2$ là $0$, nên $\beta = 0$.
:::

Với $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$, cùng phép tính đó cho $dc = 2 \cdot 1$, và $\beta$ là một đẳng cấu. @fig:lexh-bockstein so sánh hai trường hợp.

::: figure fig:lexh-bockstein {fig=a10-lexh-bockstein width=0.95}
Hai dấu vết của một nhóm cyclic modulo $2$. Trái: với $H^1(C) = \mathbb{Z}/2$, cấu xạ $\beta$ nối hai dấu vết. Phải: với $H^1(C) = \mathbb{Z}/4$, lớp ở bậc thấp đi đến $2$ trong $\mathbb{Z}/4$, có rút gọn là $0$, và $\beta$ không nhìn thấy cặp này.
:::

Trong trường hợp chung, cho $p$ là một số nguyên tố và cho $H^{i+1}(C)$ là hữu hạn sinh. Hạng của $\beta$ trên $H^i(C/pC)$ là số các hạng tử $\mathbb{Z}/p$ trong phân tích của $H^{i+1}(C)$ thành các nhóm cyclic có cấp là lũy thừa nguyên tố hoặc vô hạn. Mỗi hạng tử $\mathbb{Z}/p^k$ của nó có một phần tử cấp $p$ sai khác một bội, là $p^{k-1}$, và rút gọn của phần tử đó modulo $p$ khác $0$ đúng khi $k = 1$. Các hạng tử với $k = 2$ cần một phép toán thứ hai, trên đối đồng điều của $\beta$ (@exr:lexh-couple). Chương 8 biến điều này thành một dãy phổ.

::: check chk:lexh-bockstein
1. Cho $H^i(C) = \mathbb{Z}/6$ với $i = 3$ và $0$ với các $i$ khác, với một phức $C$ các nhóm không xoắn. Tìm cấp của các nhóm $H^i(C/4C)$.
2. Vì sao @prop:lexh-bockstein cần các $C^i$ không xoắn? Kiểm tra với $C = \mathbb{Z}/2$ ở bậc $0$ và $n = 2$.
3. Trong @ex:lexh-four, $\delta$ và $\beta$ với $n = 4$ là gì?
:::
