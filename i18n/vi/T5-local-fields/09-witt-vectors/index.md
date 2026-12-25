---
title: "Vectơ Witt"
source: content/T5-local-fields/09-witt-vectors/index.md
source_hash: "650eafcf"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}_3$, ta cộng $14$ và $5$. Với các chữ số $0, 1, 2$, ta có $14 = 2 + 1 \cdot 3 + 1 \cdot 9$ và $5 = 2 + 1 \cdot 3$. Chương 4 dùng các chữ số khác, là các đại diện Teichmüller. Khi $p = 3$, đó là $[0] = 0$, $[1] = 1$ và $[2] = -1$, và chúng cho
$$ 14 = -1 - 3 - 9 + 27 , \qquad 5 = -1 - 3 + 9 . $$
@fig:lwit-opening cho thấy phép cộng này trong cả hai hệ. Trong cả hai hệ đều có số nhớ, nhưng các số nhớ không giống nhau.

::: figure fig:lwit-opening {fig=t5-lwit-opening width=0.95}
Tổng $14 + 5 = 19$ trong $\mathbb{Z}_3$. Các cột ứng với $1, 3, 9, 27$. Bên trái: các chữ số thông thường, với số nhớ $1$ sang cột thứ hai và sang cột thứ ba. Bên phải: các lớp $a_i$ của các chữ số Teichmüller, trong đó chữ số $2$ có nghĩa là $[2] = -1$. Hai cột đầu tiên cho $-2 = [1] + 3[2]$ và $-3 = [0] + 3[2]$, nên các số nhớ là $2$ và $2$.
:::

Số nhớ thông thường là kết quả của một phép so sánh: tổng của hai chữ số có lớn hơn $p - 1$ không? Câu hỏi này không có nghĩa trong một trường như $\mathbb{F}_9$, vì trường này không có thứ tự. Số nhớ Teichmüller có một quy tắc tốt hơn. Lũy thừa bậc $p$ của nó là một đa thức theo các chữ số với hệ số nguyên, và cùng một đa thức dùng được cho mọi trường thặng dư hoàn chỉnh có đặc số $p$. Witt đã tìm ra các đa thức cho mọi cột cùng một lúc.

Các đa thức này biến các dãy phần tử của một vành $A$ thành một vành mới $W(A)$. Từ một trường hoàn chỉnh $k$ có đặc số $p$, chúng tạo ra vành các số nguyên của một trường đặc số $0$ với trường thặng dư $k$. Như vậy ta thu được $\mathbb{Z}_p$ từ $\mathbb{F}_p$ chỉ bằng đại số, không cần lấy giới hạn của các số. Điều này hoàn tất việc phân loại mà Chương 4 đã bắt đầu với trường hợp đặc số bằng nhau. Cũng vành này cho mọi mở rộng cyclic bậc $p^n$ trong đặc số $p$, dù ở đó không có căn của đơn vị nào có cấp $p$.

## Mục tiêu

Sau chương này bạn có thể:

- tính các đa thức Witt đầu tiên cho tổng và cho tích, và chứng minh rằng mọi đa thức này đều có hệ số nguyên;
- cộng và nhân trong $W_n(A)$, và dùng các thành phần ma mà không mắc sai lầm trong đặc số $p$;
- tính toán với $F$, $V$ và $[a]$, và cho biết khi nào $VF = p$;
- nhận ra $W(A)$ khi $A$ là một vành hoàn chỉnh, và nâng các ánh xạ lên vành các vectơ Witt;
- dùng $W(k)$ và một đa thức Eisenstein để mô tả mỗi vành định giá rời rạc đầy đủ có đặc số hỗn hợp và có trường thặng dư $k$ hoàn chỉnh;
- viết ra các mở rộng cyclic bậc $p^n$ của một trường đặc số $p$.

## Kiến thức cần có

Từ Chương 4, bạn cần các đại diện Teichmüller (@thm:lcdv-teichmuller) và cơ sở trong @prop:lcdv-larger-ring. Từ Chương 6, bạn cần [[unramified-extension|các mở rộng không phân nhánh]] (@cor:lunr-each-degree) và [[eisenstein-polynomial|các đa thức Eisenstein]] (@thm:lunr-eisenstein). @sec:lwit-artin-schreier dùng lý thuyết Galois hữu hạn từ A5. Một bài tập dùng cách đánh số trên của Chương 7, và @sec:lwit-view dùng trường $\mathbb{C}_p$ của Chương 5.

Trong chương này, $p$ là một số nguyên tố, và mọi vành đều là vành giao hoán có $1$. Một vành $A$ có đặc số $p$ nếu $pA = 0$ và $A \neq 0$. Khi đó $a \mapsto a^p$ là một [[ring-homomorphism|đồng cấu vành]] $A \to A$, gọi là [[frobenius-map|ánh xạ Frobenius]]. Các chữ $F$ và $V$ được dành cho hai phép toán trên các vectơ Witt, nên ở đây không trường nào được ký hiệu là $F$.
