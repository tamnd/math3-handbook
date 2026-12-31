---
title: "Tích bằng không trong một vành ma trận"
source: content/A18-noncommutative-rings/03-prime-semiprime-rings/01-prsr-opening.md
source_hash: "eb8b81d7"
translator: agent
reviewed_by: ""
---

Trong vành $M_2(\mathbb{Z})$, hai ma trận khác không có thể có tích bằng $0$. Hai iđêan khác không thì không thể. Khái niệm iđêan nguyên tố trong chương này xuất phát từ sự kiện thứ hai.

## Hai ma trận

Gọi $E_{ij}$ là ma trận có $1$ ở hàng $i$ và cột $j$, và có $0$ ở các vị trí khác. Các ma trận đơn vị cơ sở nhân với nhau theo quy tắc
$$ E_{ij} E_{kl} = E_{il} \text{ nếu } j = k , \qquad E_{ij} E_{kl} = 0 \text{ nếu } j \neq k . $$ {#eq:prsr-matrix-units}
Vậy $E_{11} E_{22} = 0$, và không thừa số nào bằng $0$. Do đó $M_2(\mathbb{Z})$ không phải là một miền. Với một vành giao hoán, iđêan $0$ là [[prime-ideal|nguyên tố]] khi và chỉ khi vành đó là một miền (@def:rquo-prime-ideal). Theo phép thử đó, iđêan $0$ của $M_2(\mathbb{Z})$ không nguyên tố.

Nhưng hãy đặt một ma trận vào giữa hai thừa số: $E_{11} E_{12} E_{22} = E_{12} \neq 0$. Một tích $a r b$ có thừa số ở giữa $r$ tự do thấy được nhiều hơn tích $a b$. Đây là nửa bên trái của @fig:prsr-opening.

## Hai iđêan

Với hai iđêan hai phía $I$ và $J$ của một vành, tích $IJ$ là tập các tổng hữu hạn $\sum a_i b_i$ với $a_i \in I$ và $b_i \in J$. Nó lại là một iđêan hai phía. Theo A6, @prop:artw-matrix-ideals, mỗi iđêan hai phía của $M_2(\mathbb{Z})$ đều bằng $M_2(n\mathbb{Z})$ với một số nguyên $n \geq 0$ nào đó.

Ta khẳng định rằng với mọi $m, n \geq 0$
$$ M_2(m\mathbb{Z}) \, M_2(n\mathbb{Z}) = M_2(mn\mathbb{Z}) . $$ {#eq:prsr-matrix-ideal-product}
Lấy $A \in M_2(m\mathbb{Z})$ và $B \in M_2(n\mathbb{Z})$. Mỗi phần tử của tích $AB$ là một tổng các tích của một bội của $m$ với một bội của $n$. Vậy nó thuộc $mn\mathbb{Z}$, và các tổng của những tích như vậy cũng thế. Với bao hàm ngược lại, cho $c = mnk$ với $k \in \mathbb{Z}$. Khi đó $c E_{ij} = (mk E_{i1})(n E_{1j})$ theo @eq:prsr-matrix-units. Mỗi ma trận trong $M_2(mn\mathbb{Z})$ là tổng của bốn số hạng như vậy, nên nó thuộc tích.

Bây giờ cho $I = M_2(m\mathbb{Z})$ và $J = M_2(n\mathbb{Z})$ khác không, tức là $m \neq 0$ và $n \neq 0$. Khi đó $mn \neq 0$ và $IJ \neq 0$. Vậy iđêan $0$ của $M_2(\mathbb{Z})$ có tính chất
$$ IJ = 0 \implies I = 0 \text{ hoặc } J = 0 , $$
dù cùng tính chất đó không đúng với các phần tử. Nửa bên phải của @fig:prsr-opening vẽ ví dụ $M_2(2\mathbb{Z}) \, M_2(3\mathbb{Z}) = M_2(6\mathbb{Z})$.

Cùng phép tính đó dùng được với một số nguyên tố $p$. Nếu $M_2(m\mathbb{Z}) M_2(n\mathbb{Z}) \subseteq M_2(p\mathbb{Z})$, thì $p$ chia hết $mn$, nên $p$ chia hết $m$ hoặc $n$. Vậy iđêan $M_2(p\mathbb{Z})$ cư xử như một iđêan nguyên tố khi ta kiểm tra nó bằng các iđêan. @sec:prsr-prime-ideals lấy điều này làm định nghĩa. Sau đó @sec:prsr-prime-radical lấy giao của các iđêan nguyên tố, và phần còn lại của chương nghiên cứu giao đó.

::: check chk:prsr-opening

1. Tính $E_{12} E_{21}$ và $E_{21} E_{12}$ trong $M_2(\mathbb{Z})$.
2. Tìm một ma trận $r$ sao cho $E_{22} \, r \, E_{11} \neq 0$.
3. $M_2(4\mathbb{Z}) \, M_2(6\mathbb{Z})$ là iđêan nào của $M_2(\mathbb{Z})$?
:::
