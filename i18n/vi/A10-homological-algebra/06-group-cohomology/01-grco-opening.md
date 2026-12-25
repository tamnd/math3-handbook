---
title: "Có bao nhiêu nhóm nằm trên một hạt nhân?"
source: content/A10-homological-algebra/06-group-cohomology/01-grco-opening.md
source_hash: "5599162d"
translator: agent
reviewed_by: ""
---

## Một bình phương quyết định

Cho $E$ là một nhóm có một nhóm con chuẩn tắc abel $A$ và một nhóm thương $G = E/A$ cấp $2$. Ta viết $A$ theo lối cộng, nhưng viết tích của hai phần tử của $E$ là $xy$. Chọn một phần tử $u \in E$ nằm ngoài $A$. Khi đó mọi phần tử của $E$ là $a$ hoặc $au$ với $a \in A$, theo đúng một cách. Hai dữ liệu xác định các tích.

1. *Tác động.* Phép liên hợp $a \mapsto uau^{-1}$ là một tự đẳng cấu $s$ của $A$. Nó không phụ thuộc vào $u$, vì mọi cách chọn khác là $bu$ với $b \in A$, và $A$ là abel. Vì $u^2 \in A$, ta có $s^2 = 1$. Vậy $A$ là một môđun trên $\mathbb{Z}[C_2]$.
2. *Bình phương.* Phần tử $a = u^2$ nằm trong $A$, và $sa = u u^2 u^{-1} = a$. Vậy $a \in A^{C_2}$.

Cho một nhóm thứ hai có cùng $A$, $s$ và $a$, với phần tử được chọn là $v$. Khi đó $xu^i \mapsto xv^i$ với $x \in A$ và $i \in \{0, 1\}$ là một đẳng cấu, vì cả hai nhóm có cùng các quy tắc $ux = s(x)u$ và $u^2 = a$. Nhưng $u$ là một lựa chọn. Với $u' = bu$,
$$ u'^2 = b \cdot ubu^{-1} \cdot u^2 = (b + sb) + a . $$ {#eq:grco-square}
Vậy $E$ xác định một lớp trong nhóm
$$ T^2(A) = \{ a \in A : sa = a \} \,/\, \{ b + sb : b \in A \} , $$
và lớp này, cùng với tác động, xác định $E$. Ta đã biết nhóm này. Nó là đối đồng điều ở bậc $2$ của phức @eq:drvf-c2-complex, và đối đồng điều ở bậc $1$ của phức đó từng là chỗ của các phần tử bị mất.

::: example ex:grco-opening (Bốn nhóm)
Cho $A = \mathbb{Z}/4$. Các tự đẳng cấu của nó là $1$ và $-1$, nên có hai tác động.

*Tác động tầm thường.* Mọi $a$ đều cố định, và $b + sb = 2b$. Vậy $T^2(A) = \mathbb{Z}/2$. Lớp của $a = 0$ có $u^2 = 1$, và $u$ giao hoán với $A$: nhóm là $C_4 \times C_2$. Lớp của $a = 1$ có một phần tử $u$ mà bình phương của nó sinh ra $A$: nhóm là $C_8$.

*Phép nghịch đảo.* Các phần tử cố định là $0$ và $2$, và $b + sb = 0$. Vậy $T^2(A) = \mathbb{Z}/2$ một lần nữa. Lớp của $a = 0$ có $u^2 = 1$ và $uxu^{-1} = x^{-1}$: đây là $D_4$. Lớp của $a = 2$ có $u^2 = x^2$ và $uxu^{-1} = x^{-1}$: đây là $Q_8$.
:::

Vậy danh sách là đầy đủ. Tác động tách các cặp, và một lớp trong một nhóm cấp $2$ tách hai nhóm của một cặp. Có một cách thứ hai để đọc @eq:grco-square. Một phần tử $u$ với $u^2 = 1$ tồn tại đúng khi lớp bằng $0$. Khi đó $\{1, u\}$ là một phần bù của $A$, và $E$ là một tích nửa trực tiếp.

## Mọi nhóm và mọi môđun

Phép tính đã dùng việc $C_2$ có một phần tử sinh với một hệ thức. Với một nhóm $G$ khác, ta phải chọn một đại diện $u_g$ cho mỗi $g \in G$, và phải so sánh $u_gu_h$ với $u_{gh}$. Các phần tử bất biến $A^G$ vẫn tạo thành một hàm tử khớp trái của $A$, nên nó có các hàm tử dẫn xuất. Chương này trả lời bốn câu hỏi về chúng.

1. Tính các nhóm này như thế nào với mọi $G$? @sec:grco-definition có một phức luôn dùng được, và @sec:grco-cyclic có các phức ngắn cho nhóm cyclic và nhóm tự do.
2. Chúng đếm gì? Các phần bù ở bậc $1$ (@sec:grco-h1), và các mở rộng ở bậc $2$ (@sec:grco-h2).
3. Các nhóm này của $G$ và của các nhóm con và nhóm thương của $G$ so với nhau ra sao? @sec:grco-subgroups và @sec:grco-cup.
4. Chúng nói gì khi $G$ là một nhóm Galois? @sec:grco-galois và @sec:grco-brauer.

::: check chk:grco-opening
1. Bằng phương pháp này, tìm mọi nhóm có một nhóm con chuẩn tắc cấp $3$ và một nhóm thương cấp $2$.
2. Cho $A = \mathbb{Z}$. Tìm các nhóm $E$ cho cả hai tác động của $C_2$ lên $\mathbb{Z}$.
3. Trong $Q_8$, mọi phần tử nằm ngoài $A = \langle i \rangle$ có bình phương $-1$. Phần nào của @eq:grco-square giải thích điều này?
:::
