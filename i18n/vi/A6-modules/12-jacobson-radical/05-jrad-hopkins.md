---
title: Định lý Hopkins-Levitzki
source: content/A6-modules/12-jacobson-radical/05-jrad-hopkins.md
source_hash: "d261f58b"
translator: agent
reviewed_by: ""
---

## Các tầng nửa đơn

Chương 9 đã hứa rằng mọi vành Artin trái là vành Noether trái. Chứng minh cắt vành thành các tầng theo các lũy thừa của $J$. Mỗi tầng là nửa đơn, và với các môđun nửa đơn, hai điều kiện dây chuyền trùng nhau.

::: lemma lem:jrad-semisimple-chains (Các dây chuyền trong một môđun nửa đơn)
Cho $M = \bigoplus_{a \in A} S_a$ là một tổng trực tiếp các môđun đơn. Khi đó $M$ là Artin đúng khi $A$ hữu hạn, và cũng là Noether đúng khi $A$ hữu hạn. Với $A$ hữu hạn, $M$ có độ dài $|A|$.
:::

::: proof
Nếu $A$ hữu hạn, các tổng $S_{a_1} \oplus \dots \oplus S_{a_i}$ tạo thành một chuỗi hợp thành có độ dài $|A|$, nên $M$ có độ dài hữu hạn và cả hai điều kiện dây chuyền đều thỏa mãn (@thm:flen-finite-length). Nếu $A$ vô hạn, chọn các phần tử phân biệt $a_1, a_2, \ldots \in A$. Các tổng $\bigoplus_{i \leq n} S_{a_i}$ tăng mãi mãi, và các tổng $\bigoplus_{a \neq a_1, \dots, a_n} S_a$ giảm mãi mãi.
:::

::: lean lem:jrad-semisimple-chains
:::

## Định lý

::: theorem thm:jrad-hopkins-levitzki (Định lý Hopkins-Levitzki)
Cho $R$ là một vành Artin trái, và $M$ là một $R$-môđun trái. Khi đó $M$ là Artin đúng khi $M$ là Noether, và khi đó $M$ có độ dài hữu hạn. Đặc biệt, $R$ là Noether trái.
:::

::: proof
Đặt $J = J(R)$, với $J^k = 0$ (@thm:jrad-artinian-nilpotent), và xét
$$ M \supseteq JM \supseteq J^2 M \supseteq \dots \supseteq J^k M = 0 . $$
Mỗi tầng $V_i = J^i M / J^{i+1} M$ bị triệt tiêu bởi $J$, nên nó là một môđun trên $R/J$, và các $R$-môđun con của nó chính là các $R/J$-môđun con của nó. Vì $R/J$ nửa đơn (@thm:jrad-semisimple-quotient), $V_i$ là một môđun nửa đơn (@thm:ssm-ring-modules).

Giả sử $M$ là Artin. Khi đó mỗi $V_i$ là Artin, vì là thương của một môđun con (@prop:flen-extension). Theo @lem:jrad-semisimple-chains, mỗi $V_i$ có độ dài hữu hạn. Bằng quy nạp lùi theo $i$, xuất phát từ $J^kM = 0$ và dùng @thm:flen-length-additive, mỗi $J^iM$ có độ dài hữu hạn, và do đó $M$ cũng vậy. Vậy $M$ là Noether. Nếu $M$ là Noether, cùng lập luận với Noether thay cho Artin cho độ dài hữu hạn, nên $M$ là Artin. Với $M = R$, điều này cho câu cuối cùng.
:::

::: lean thm:jrad-hopkins-levitzki
:::

Chứng minh cho ta độ dài: $\ell(M) = \sum_i \ell(J^i M / J^{i+1} M)$. Với $R = T_3(k)$, xét môđun trái $R$. Phép nhân trái với $E_{jj}$ giữ lại các phần tử ở hàng $j$ và xóa các phần tử khác. Vậy $R/J \cong S_1 \oplus S_2 \oplus S_3$, trong khi $J/J^2$, sinh bởi ảnh của $E_{12}$ và $E_{23}$, là $S_1 \oplus S_2$, và $J^2 = kE_{13}$ là $S_1$ (@fig:jrad-filtration). Vậy $\ell(R) = 3 + 2 + 1 = 6 = \dim_k R$. Nhân tử $S_1$ xuất hiện ba lần, $S_2$ hai lần và $S_3$ một lần.

::: figure fig:jrad-filtration {fig=a6-jrad-filtration width=0.9}
Dãy lọc $R \supset J \supset J^2 \supset 0$ của $R = T_3(k)$ xem như một môđun trái. Mỗi tầng là nửa đơn: $R/J \cong S_1 \oplus S_2 \oplus S_3$, $J/J^2 \cong S_1 \oplus S_2$ và $J^2 \cong S_1$. Phần tử $E_{jl}$ sinh ra một bản sao của $S_j$, vì $E_{jj}$ là ma trận đơn vị cơ sở trên đường chéo giữ cố định nó.
:::

Với $R = \mathbb{F}_2[C_4] \cong \mathbb{F}_2[u]/(u^4)$, trong đó $u = g - 1$, bốn tầng là các bản sao của $\mathbb{F}_2$, nên $\ell(R) = 4$ (@fig:jrad-loewy). Mỗi $f \neq 0$ trong $R$ có dạng $u^i v$ với $i < 4$ và $v$ khả nghịch. Vậy các iđêan là $0$, $(u^3)$, $(u^2)$, $(u)$ và $R$, và chúng tạo thành một dây chuyền.

::: figure fig:jrad-loewy {fig=a6-jrad-loewy width=0.6}
Các tầng của $R = \mathbb{F}_2[C_4]$, với $u = g - 1$. Mỗi hộp là một bản sao của môđun tầm thường $\mathbb{F}_2$, sinh bởi ảnh của $u^i$ trong $J^i/J^{i+1}$. Phép nhân với $u$ chuyển mỗi hộp xuống hộp ngay dưới nó, và hộp dưới cùng là $J^3 = \mathbb{F}_2 u^3$.
:::

## Phiên bản cho môđun không đúng

Trên một vành không Artin, một môđun Artin không nhất thiết là Noether. Nhóm Prüfer $\mathbb{Z}(p^\infty)$ là một $\mathbb{Z}$-môđun Artin nhưng không Noether (@prop:flen-prufer). Điều này không mâu thuẫn với định lý, vì $\mathbb{Z}$ không Artin. Vành $\mathbb{Z}$ là Noether, nên chiều ngược lại cũng không đúng: một vành Noether có những môđun Noether không Artin, chẳng hạn chính $\mathbb{Z}$.

::: check chk:jrad-hopkins
1. Tìm độ dài của $\mathbb{Z}/72$ từ các tầng $R/J$, $J/J^2$ và $J^2$ của nó.
2. Tìm độ dài của $\mathbb{F}_3[C_6]$ xem như môđun trên chính nó.
3. $\mathbb{Z}(p^\infty)$ có phải là một môđun có độ dài hữu hạn trên $\mathbb{Z}$ không?
:::
