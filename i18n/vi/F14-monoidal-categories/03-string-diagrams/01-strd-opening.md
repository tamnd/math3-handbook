---
title: Một hình, hai công thức
source: content/F14-monoidal-categories/03-string-diagrams/01-strd-opening.md
source_hash: "05ea1e6d"
translator: agent
reviewed_by: ""
---

Lấy bốn cấu xạ $f_i \colon A_i \to B_i$ với $i = 1, 2, 3, 4$, và vẽ bốn hộp cạnh nhau. Một công thức áp dụng hết hộp này đến hộp khác, theo một thứ tự bất kỳ. Điều này cho $4! = 24$ công thức, và một trong số đó là
$$ (1 \otimes 1 \otimes 1 \otimes f_4) \circ (1 \otimes 1 \otimes f_3 \otimes 1) \circ (1 \otimes f_2 \otimes 1 \otimes 1) \circ (f_1 \otimes 1 \otimes 1 \otimes 1) . $$
Theo luật hoán đổi, cả 24 công thức đều bằng $f_1 \otimes f_2 \otimes f_3 \otimes f_4$. Hình không có thứ tự của các hộp.

Nhưng hình có ứng với đúng một cấu xạ không? Nó để ngỏ bốn điều.

1. *Thứ tự.* Hai hộp cạnh nhau có thể được áp dụng theo hai thứ tự.
2. *Các dấu ngoặc.* Ba sợi $A$, $B$, $C$ có thể có nghĩa là $(A \otimes B) \otimes C$ hoặc $A \otimes (B \otimes C)$.
3. *Các vật đơn vị.* Vật đơn vị $I$ không được vẽ. Một cấu xạ $f \colon A \to I$ là một hộp không có sợi nào ở dưới, và $g \colon I \to B$ là một hộp không có sợi nào ở trên.
4. *Các đường cong.* Trên giấy, một sợi là một đường cong. Một công thức không có đường cong nào.

Điều thứ ba có một bất ngờ. Đặt $f \colon A \to I$ ở phía trên $g \colon I \to B$. Hình là $g \circ f$. Nếu bây giờ ta nâng $g$ lên trên $f$, nó phải đi qua bên trái hoặc bên phải sợi $A$:
$$ g \circ f , \qquad (1_B \otimes f) \circ (g \otimes 1_A) , \qquad (f \otimes 1_B) \circ (1_A \otimes g) . $$ {#eq:strd-three-orders}
Đây là ba công thức cho hai hộp, sai khác các ánh xạ đơn vị. Vậy ta cần một quy tắc nói cả về các hộp không có sợi.

@sec:strd-diagrams và @sec:strd-interchange xét thứ tự, @sec:strd-value thêm các dấu ngoặc và các vật đơn vị, và @sec:strd-isotopy xét các đường cong. Ba mục cuối dùng các hình. Ta đọc chúng như đã quy ước trong @sec:f14-how-to-use: $f$ ở trên $g$ có nghĩa là $g \circ f$, và $f$ ở bên trái $g$ có nghĩa là $f \otimes g$.
