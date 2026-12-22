---
title: "Phần tử bị mất đi đâu"
source: content/A10-homological-algebra/04-derived-functors/01-drvf-opening.md
source_hash: "14fa92ed"
translator: agent
reviewed_by: ""
---

## Cản trở của một lớp bất động

Cho $C_2 = \{1, s\}$. Một môđun trên vành nhóm $\mathbb{Z}[C_2]$ là một nhóm abel $A$ với một tự đẳng cấu $s$ sao cho $s^2 = 1$. Các *phần tử bất biến* của nó là các phần tử mà $s$ giữ bất động, và ta viết $A^{C_2}$ cho nhóm các phần tử này. Một đồng cấu môđun gửi các phần tử bất biến đến các phần tử bất biến, nên $A \mapsto A^{C_2}$ là một hàm tử. Nó khớp trái, vì $A^{C_2}$ là hạt nhân của $s - 1$ trên $A$.

Cho $0 \to A \to B \to C \to 0$ là một dãy khớp các môđun như vậy, với $A \subseteq B$, và cho $c \in C$ là bất biến. Khi nào $c$ đến từ một phần tử bất biến của $B$? Lấy một phần tử nâng bất kỳ $b \in B$. Khi đó
$$ a = sb - b $$ {#eq:drvf-lift}
đi đến $sc - c = 0$ trong $C$, nên $a \in A$. Phần tử nâng $b$ là bất biến đúng khi $a = 0$. Mọi phần tử nâng khác là $b + a'$ với $a' \in A$, và nó đổi $a$ thành $a + (sa' - a')$. Vậy một phần tử nâng bất biến tồn tại đúng khi $a$ có dạng $sa' - a'$ với $a' \in A$.

Phần tử $a$ có thêm một tính chất. Vì $s^2 = 1$, $sa + a = (b - sb) + (sb - b) = 0$. Vậy $a$ xác định một lớp trong nhóm
$$ T^1(A) = \{ a \in A : sa = -a \} \,/\, \{ sa' - a' : a' \in A \} , $$ {#eq:drvf-t1}
lớp này không phụ thuộc vào phần tử nâng, và nó là $0$ đúng khi $c$ đến từ $B^{C_2}$. Nhóm $T^1(A)$ không biết gì về $B$ và $C$. Nó là nơi các phần tử bị mất đi đến, với mọi dãy bắt đầu bằng $A$.

::: example ex:drvf-opening (Tác động dấu)
Cho $\mathbb{Z}^-$ là $\mathbb{Z}$ với $s = -1$. Khi đó mọi $a$ thỏa $sa = -a$, và $sa' - a' = -2a'$. Vậy $T^1(\mathbb{Z}^-) = \mathbb{Z}/2$. Trong dãy $0 \to \mathbb{Z}^- \xrightarrow{2} \mathbb{Z}^- \to \mathbb{Z}/2 \to 0$, lớp $c = 1$ có phần tử nâng $b = 1$, và $sb - b = -2$ là ảnh của $-1$. Vậy lớp bị mất đi đến phần tử sinh của $\mathbb{Z}/2$, và năm nhóm lập thành dãy khớp
$$ 0 \to 0 \to 0 \to \mathbb{Z}/2 \xrightarrow{\ \sim\ } T^1(\mathbb{Z}^-) . $$
Với tác động tầm thường, $s = 1$ trên $\mathbb{Z}$, nhóm $T^1(\mathbb{Z})$ là $\{a : 2a = 0\} = 0$, và không gì có thể bị mất.
:::

## Một phức đứng sau nhóm này

Nhóm $T^1(A)$ là một nhóm đối chu trình modulo một nhóm đối bờ. Phức của nó là
$$ A \xrightarrow{\ s - 1\ } A \xrightarrow{\ s + 1\ } A \xrightarrow{\ s - 1\ } A \xrightarrow{\ s + 1\ } \cdots $$ {#eq:drvf-c2-complex}
với số hạng đầu ở bậc $0$. Các hợp thành là $s^2 - 1 = 0$. Đối đồng điều ở bậc $0$ là $A^{C_2}$, và ở bậc $1$ nó là $T^1(A)$. Vậy các phần tử bị mất đến từ dãy khớp dài đối đồng điều của một dãy khớp ngắn các phức. Phức còn kéo dài, và ta có thể chờ đợi cả các nhóm $T^2, T^3, \dots$.

Với riêng hàm tử này, ta đã gặp may: có một công thức với $s$. Các câu hỏi của chương nói về mọi hàm tử khớp trái $F$.

1. Có phải luôn có một nhóm, chỉ phụ thuộc vào $A$ và $F$, nhận các phần tử bị mất không? @sec:drvf-derived dựng một dãy các nhóm như vậy.
2. Có phải chỉ có chúng không? $T^1$ có là một trong số đó không? @sec:drvf-universal trả lời cả hai câu hỏi.
3. Làm sao tính chúng mà không cần các vật nội xạ, vốn rất lớn? @sec:drvf-acyclic có công cụ.

::: check chk:drvf-opening
1. Cho $s$ đổi chỗ hai tọa độ của $A = \mathbb{Z}^2$. Tính $T^1(A)$.
2. Cho $A$ là một môđun trên $\mathbb{Z}[C_2]$ mà trên đó phép nhân với $2$ là song ánh. Vì sao $T^1(A) = 0$?
:::
