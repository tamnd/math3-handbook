---
title: Tương quan âm
source: content/D4-probabilistic-method/08-correlation-inequalities/07-corr-limits.md
source_hash: "0d402a13"
translator: agent
reviewed_by: ""
---

Các bất đẳng thức của chương này cần một độ đo tích, hoặc một độ đo thỏa mãn giả thiết của @thm:corr-fkg. Nhiều đối tượng ngẫu nhiên của tổ hợp không có phân phối như vậy. Mục này trình bày hai đối tượng như thế và nêu những gì chương chưa đề cập.

## Cây khung ngẫu nhiên đều

Cho $G$ là một đồ thị liên thông với tập cạnh $E$, và cho $T$ là một [[spanning-tree|cây khung]] của $G$, được chọn đều trong số mọi cây khung. Phân phối của $T$ là một độ đo trên các tập con của $E$, và biến cố $e \in T$ là biến cố tăng. Nếu kết luận của @thm:corr-harris đúng với phân phối này thì hai cạnh sẽ tương quan dương. Điều ngược lại mới đúng.

::: proposition prop:corr-spanning-tree (Các cạnh của một cây khung ngẫu nhiên đều) {lean="none: needs uniform spanning trees and electrical networks; the proof is long"}
Cho $G$ là một đồ thị liên thông, cho $T$ là một cây khung ngẫu nhiên đều của $G$, và cho $e \ne f$ là các cạnh của $G$. Khi đó
$$ \mathbb{P}(e \in T, \, f \in T) \le \mathbb{P}(e \in T) \, \mathbb{P}(f \in T) . $$ {#eq:corr-spanning-tree}
:::

Ta không chứng minh mệnh đề này. Nó đến từ cách mô tả cây khung bằng mạng điện, có từ thời G. Kirchhoff [@kirchhoff1847]. Năm 1993, R. Burton và R. Pemantle chứng minh rằng xác suất để $k$ cạnh cho trước cùng nằm trong $T$ bằng định thức của một ma trận đối xứng cỡ $k \times k$ [@burtonpemantle1993]. Đường chéo của ma trận chứa các số $\mathbb{P}(e \in T)$. Với $k = 2$, định thức bằng $\mathbb{P}(e \in T) \, \mathbb{P}(f \in T) - y^2$, trong đó $y$ là phần tử nằm ngoài đường chéo, và từ đó suy ra @eq:corr-spanning-tree.

::: example ex:corr-kite (Một cánh diều)
Cho $G$ là chu trình độ dài $4$ qua $a, b, c, d$ cùng với dây cung $ac$, và cho $e = ab$, $f = cd$. Trong $10$ tập gồm $3$ cạnh, có hai tập chứa một tam giác, nên $G$ có $8$ cây khung (@fig:corr-spanning-tree). Cạnh $e$ nằm trong $5$ cây, $f$ nằm trong $5$ cây, và cả hai nằm trong $3$ cây. Vậy $\mathbb{P}(e \in T, \, f \in T) = 3/8 = 24/64$, nhỏ hơn $\mathbb{P}(e \in T) \, \mathbb{P}(f \in T) = 25/64$. Theo @thm:corr-fkg, phân phối của $T$ trên các tập con của $E$ không log-siêu môđula.
:::

::: figure fig:corr-spanning-tree {fig=d4-corr-spanning-tree width=1}
(a) Chu trình độ dài $4$ qua $a, b, c, d$ cùng với dây cung $ac$; các cạnh $e = ab$ và $f = cd$ được tô màu nhấn. (b) $8$ cây khung của nó: $5$ cây chứa $e$, $5$ cây chứa $f$, và $3$ cây chứa cả hai, nên $3/8 < (5/8)^2$.
:::

## Cặp ghép hoàn hảo ngẫu nhiên

@sec:corr-opening đã chỉ ra rằng hai cạnh của $G(n, m)$ tương quan âm. Một số đối tượng ngẫu nhiên không có tương quan mang dấu cố định.

::: example ex:corr-matchings (Các cặp ghép hoàn hảo của $K_4$)
Đồ thị đầy đủ trên $[4]$ có ba [[perfect-matching|cặp ghép hoàn hảo]] $\{12, 34\}$, $\{13, 24\}$ và $\{14, 23\}$. Cho $M$ là một trong số đó, được chọn đều. Mỗi cạnh nằm trong $M$ với xác suất $1/3$. Các cạnh $12$ và $13$ chung một đỉnh, nên chúng không bao giờ cùng nằm trong $M$, và $0 < 1/9$. Các cạnh $12$ và $34$ cùng nằm trong $M$ với xác suất $1/3 > 1/9$.
:::

Vậy với phân phối của $M$, không có bất đẳng thức nào, theo chiều nào, đúng với mọi cặp biến cố tăng.

## Những gì chương chưa đề cập

Chương 9 dùng @thm:corr-harris trong chứng minh bất đẳng thức Janson. Chương 12 dùng các tập trên và các độ đo $\mu_p$ để định nghĩa ngưỡng. Sự phụ thuộc âm cho nhiều biến cố và các bất đẳng thức tương quan cho phân phối liên tục nằm ngoài phạm vi của sách.

::: check chk:corr-limits
1. Trong @ex:corr-kite, tìm $\mathbb{P}(ab \in T, \, ac \in T)$ và so sánh nó với $\mathbb{P}(ab \in T) \, \mathbb{P}(ac \in T)$.
2. Trong @ex:corr-matchings, những cặp cạnh phân biệt nào tương quan dương?
3. Chứng minh trực tiếp rằng độ đo đều trên $8$ cây khung của @ex:corr-kite không log-siêu môđula. Gợi ý: lấy hai cây phân biệt.
:::
