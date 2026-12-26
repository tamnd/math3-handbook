---
title: Hai nhóm có cùng một đại số
source: content/F14-monoidal-categories/04-hopf-algebras/01-hpfm-opening.md
source_hash: "6547bb13"
translator: agent
reviewed_by: ""
---

Cho $G$ là một nhóm hữu hạn và $K$ là một trường. [[group-algebra|Đại số nhóm]] $K[G]$ có cơ sở là các phần tử của $G$ và có phép nhân của $G$ (@def:lmod-group-algebra). $K[G]$ có biết nhóm $G$ không?

## Một đại số

Lấy $K = \mathbb{C}$ và $G = \mathbb{Z}/4$, viết với một phần tử sinh $g$ và các phần tử $1, g, g^2, g^3$. Một đồng cấu từ $\mathbb{Z}/4$ đến $\mathbb{C}^\times$ đưa $g$ đến một trong bốn số $i^k$, với $k = 0, 1, 2, 3$. Đồng cấu này mở rộng thành một đồng cấu đại số $\mathbb{C}[\mathbb{Z}/4] \to \mathbb{C}$. Cả bốn đồng cấu gộp lại cho
$$ F \colon \mathbb{C}[\mathbb{Z}/4] \to \mathbb{C}^4 , \qquad F(g^j) = (1, \, i^j, \, i^{2j}, \, i^{3j}) . $$
Ma trận của $F$ có các phần tử $i^{jk}$, là một ma trận Vandermonde của bốn số khác nhau. Vậy $F$ là một đẳng cấu đại số.

Nhóm thứ hai $\mathbb{Z}/2 \times \mathbb{Z}/2$ có các phần tử sinh $a$ và $b$, và có các phần tử $1, a, b, ab$. Một đồng cấu đến $\mathbb{C}^\times$ là một cách chọn hai dấu, và lại có bốn đồng cấu. Chúng cho
$$ F' \colon \mathbb{C}[\mathbb{Z}/2 \times \mathbb{Z}/2] \to \mathbb{C}^4 , \qquad F'(a) = (1, -1, 1, -1) , \quad F'(b) = (1, 1, -1, -1) . $$
Các vectơ $F'(1)$, $F'(a)$, $F'(b)$ và $F'(ab) = (1, -1, -1, 1)$ trực giao với nhau, nên $F'$ cũng là một đẳng cấu. Do đó
$$ \mathbb{C}[\mathbb{Z}/4] \cong \mathbb{C}^4 \cong \mathbb{C}[\mathbb{Z}/2 \times \mathbb{Z}/2] $$
khi xét như các đại số. Hai nhóm không đẳng cấu, vì chỉ $\mathbb{Z}/4$ có phần tử cấp 4.

## Một ánh xạ nhìn thấy nhóm

Nhóm vốn là cơ sở, và phép đẳng cấu đã trộn các vectơ cơ sở. Vì vậy ta ghi lại cơ sở bằng một ánh xạ tuyến tính. Đặt
$$ \Delta \colon K[G] \to K[G] \otimes K[G] , \qquad \Delta(g) = g \otimes g \quad \text{với } g \in G . $$ {#eq:hpfm-group-coproduct}
Với một phần tử bất kỳ, ta được $\Delta\bigl( \sum_g c_g g \bigr) = \sum_g c_g \, g \otimes g$. Với hầu hết $x$, kết quả này không phải là $x \otimes x$. Ví dụ sau cho biết dấu bằng xảy ra với những $x$ nào.

::: example ex:hpfm-two-groups (Nhóm ở bên trong đại số)
Cho $x = c_0 1 + c_1 g + c_2 g^2 + c_3 g^3$ trong $\mathbb{C}[\mathbb{Z}/4]$, với $x \neq 0$ và $\Delta(x) = x \otimes x$. Khi đó
$$ \sum_j c_j \, g^j \otimes g^j = \sum_{j, k} c_j c_k \, g^j \otimes g^k . $$
16 vectơ $g^j \otimes g^k$ lập thành một cơ sở. Hãy so sánh các hệ số. Với $j \neq k$ ta được $c_j c_k = 0$, nên có nhiều nhất một $c_j$ khác 0. Với $j = k$ ta được $c_j^2 = c_j$, nên $c_j$ ấy bằng 1. Vậy $x$ là một trong các phần tử $1, g, g^2, g^3$.

Cùng lập luận ấy trong $\mathbb{C}[\mathbb{Z}/2 \times \mathbb{Z}/2]$ cho bốn phần tử $1, a, b, ab$. Trong cả hai trường hợp, các nghiệm của $\Delta(x) = x \otimes x$ với $x \neq 0$ lập thành chính nhóm ấy, cùng với phép nhân của nó.
:::

Vậy cặp gồm đại số và $\Delta$ biết nhóm. Không có đẳng cấu nào giữa hai đại số tương thích với $\Delta$. Nếu có, đẳng cấu ấy sẽ đưa nghiệm đến nghiệm, và hai nhóm sẽ đẳng cấu.

$\Delta$ là loại ánh xạ nào? Có thể thấy ba điều trong @eq:hpfm-group-coproduct. Nếu ta áp dụng $\Delta$ một lần nữa cho nhân tử bên trái hoặc cho nhân tử bên phải, thì cả hai lần ta đều được $g \otimes g \otimes g$. Nếu sau đó ta đưa một nhân tử về 1, ta trở lại $g$. Và $\Delta(gh) = \Delta(g) \Delta(h)$. Hai điều đầu là các luật của vị nhóm nhưng lật ngược lại, và điều thứ ba nói rằng $\Delta$ là một ánh xạ đại số. Ba mục tiếp theo làm rõ những điều này, trước hết cho phép nhân, rồi cho phép đối nhân, rồi cho cả hai. @sec:hpfm-antipode thêm phép nghịch đảo $g \mapsto g^{-1}$.
