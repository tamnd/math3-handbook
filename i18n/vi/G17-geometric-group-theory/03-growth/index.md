---
title: "Sự tăng trưởng và định lý Gromov về tăng trưởng đa thức"
source: content/G17-geometric-group-theory/03-growth/index.md
source_hash: "eedd0d4e"
translator: agent
reviewed_by: ""
---

Hãy đếm các phần tử của một nhóm mà bạn có thể đến được với không quá $n$ bước. Với $\mathbb{Z}^2$, số này tăng như $n^2$, còn với một nhóm tự do thì như $3^n$. Các số này dường như nói rất ít về nhóm. Nhưng năm 1981 Gromov chứng minh rằng chúng có thể quyết định cấu trúc của nhóm. Nếu số đó không quá $Cn^d$, thì nhóm có một nhóm con lũy linh có chỉ số hữu hạn. Định lý này là cột mốc của cuốn sách này, và các Mục 3.2 đến 3.8 chứng minh nó.

::: figure fig:grow-opening {fig=g17-grow-opening width=1.0}
Kích thước $b(n)$ của hình cầu bán kính $n$ trong năm nhóm, với thang lôgarit trên cả hai trục. Mỗi dấu chấm là một giá trị đã được tính. Trong một hình như vậy, một lũy thừa $n^d$ là một đường thẳng với hệ số góc $d$, và hai đường nét đứt có hệ số góc $2$ và $4$. Mục 3.9 nói về nhóm $\mathfrak{G}$.
:::

Chứng minh này là một con đường đi qua nhiều phần của toán học. Nó dùng giải tích trên nhóm, các ma trận gần $1$, và các ma trận nguyên. Mỗi phần tự nó là một công cụ, và ta dùng lại chúng trong các chương sau.

## Mục tiêu

Sau chương này, bạn có thể:

- tính các giá trị đầu tiên của một hàm tăng trưởng, và tìm kiểu của nó cho nhiều nhóm;
- chứng minh rằng các nhóm lũy linh có tăng trưởng đa thức, còn các nhóm giải được mà không lũy linh ảo thì có tăng trưởng theo hàm mũ;
- dựng một hàm điều hòa trên một nhóm, và tìm một cận cho số chiều của một không gian các hàm điều hòa;
- chứng minh định lý Gromov, và nói mỗi giả thiết được dùng ở đâu;
- tính toán trong nhóm Grigorchuk, một nhóm có sự tăng trưởng nằm giữa các lũy thừa và các hàm mũ.

## Kiến thức cần có

Từ Chương 1 bạn cần mêtric từ (@def:wmet-word-metric), các nhóm con chỉ số hữu hạn (@thm:wmet-finite-index) và nhóm Heisenberg (@def:wmet-heisenberg), và từ Chương 2 là tựa đẳng cự (@prop:qiso-first). Từ A3 bạn cần các nhóm giải được và các nhóm lũy linh (@thm:solv-closure, @def:solv-lower-central) và các nhóm abel hữu hạn sinh (@thm:fab-structure). Mục 3.5 dùng các toán tử tự liên hợp từ N7 (@prop:sptr-kernel-range, @prop:gelf-square-root).

Trong chương này, $G$ là một nhóm với một tập phần tử sinh hữu hạn $S$, và $S$ đối xứng: nếu $s \in S$, thì $s^{-1} \in S$. Hình cầu $B(n)$ có $b(n)$ phần tử. Các cạnh của đồ thị Cayley đi từ $x$ đến $xs$, và $G$ tác động từ bên trái. Một tập phần tử sinh $T$ không đối xứng cho cùng các độ dài như $T \cup T^{-1}$, nên điều này không làm mất tính tổng quát.
