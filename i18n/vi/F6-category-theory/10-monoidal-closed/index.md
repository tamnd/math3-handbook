---
title: Phạm trù monoidal và phạm trù đóng Descartes
source: content/F6-category-theory/10-monoidal-closed/index.md
source_hash: "a4fc2969"
translator: agent
reviewed_by: ""
---

Tích của các tập hợp hoạt động giống như tích của các số. Các tập $(A \times B) \times C$ và $A \times (B \times C)$ không bằng nhau, nhưng $((a, b), c) \mapsto (a, (b, c))$ là một song ánh giữa chúng, và một tập một điểm là một đơn vị sai khác một song ánh. Một phạm trù monoidal có một tích của các vật có tính kết hợp và có đơn vị sai khác các đẳng cấu cho trước, và các đẳng cấu này thỏa mãn ngũ giác và tam giác. Lũy thừa của các số cũng có một tương ứng: một ánh xạ $f \colon X \times Y \to Z$ cũng chính là một ánh xạ $\hat{f} \colon X \to Z^Y$ có các giá trị là ánh xạ (@fig:mcc-curry).

::: figure fig:mcc-curry {fig=f6-mcc-curry width=0.9}
Một ánh xạ hai biến và dạng curry của nó, dưới dạng hai bảng, với $X = \{0, 1\}$, $Y = \{0, 1\}$ và $Z = \{0, 1, 2\}$. Bên trái: bảng của một ánh xạ $f \colon X \times Y \to Z$, với một hàng cho mỗi cặp trong bốn cặp $(x, y)$. Bên phải: bảng của ánh xạ dạng curry $\hat{f} \colon X \to Z^Y$, với một hàng cho mỗi $x$. Mỗi ô là một ánh xạ $Y \to Z$, viết thành cặp các giá trị của nó tại $0$ và $1$. Chương trình kiểm tra rằng phép currying là một song ánh từ $3^4 = 81$ ánh xạ $X \times Y \to Z$ tới $9^2 = 81$ ánh xạ $X \to Z^Y$, và rằng phép uncurrying là nghịch đảo của nó.
:::

Một phạm trù có các tích hữu hạn trong đó mỗi hàm tử $- \times A$ có một liên hợp phải là đóng Descartes. Các tập hợp, các phạm trù nhỏ và các tiền bó là đóng Descartes, còn các không gian tôpô thì không. Một phạm trù monoidal đóng đòi hỏi điều tương tự cho $- \otimes A$, và các không gian vectơ với tích tensor là ví dụ chính.

Chương này định nghĩa phạm trù monoidal và phát biểu định lý nhất quán của Mac Lane: mọi biểu đồ dựng từ các phép kết hợp và các phép đơn vị đều giao hoán. Phép bện thêm vào một đẳng cấu tự nhiên $A \otimes B \to B \otimes A$. Một vật vị nhóm là một vị nhóm bên trong một phạm trù monoidal, và các đơn tử của Chương 8 là các vật vị nhóm. Chương kết thúc bằng phép tính $\lambda$ có kiểu đơn giản, mà các số hạng của nó là các cấu xạ của các phạm trù đóng Descartes.

Một gói Go `monoidal` tính các tích Kronecker, kiểm tra ngũ giác và các lục giác bằng các ma trận hoán vị có dấu, và curry hóa các ánh xạ giữa các tập hữu hạn.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa phạm trù monoidal, và đưa ra cấu trúc của nó cho các tập hợp, các không gian vectơ, các tự hàm tử và các vị nhóm;
- phát biểu định lý nhất quán, và định nghĩa hàm tử monoidal lỏng và hàm tử monoidal mạnh;
- định nghĩa phạm trù monoidal bện và phạm trù monoidal đối xứng, và đưa ra quy tắc dấu trên các không gian vectơ phân bậc;
- định nghĩa vật vị nhóm, và nhận ra chúng trong năm phạm trù monoidal;
- định nghĩa phạm trù monoidal đóng và phạm trù đóng Descartes, và chứng minh rằng các không gian vectơ, các tập hợp và các tiền bó là đóng;
- chứng minh rằng các không gian tôpô không lập thành một phạm trù đóng Descartes;
- đọc một $\lambda$-số hạng có kiểu như một cấu xạ của một phạm trù đóng Descartes.

## Kiến thức cần có

Chương này dùng [[functor-category|các phạm trù hàm tử]] và phép hợp thành ngang (@def:fnt-functor-category, @def:fnt-horizontal), [[natural-isomorphism|các đẳng cấu tự nhiên]] (@def:fnt-natural-iso), [[categorical-product|các tích]] (@def:lim-product) và [[adjunction|các phép liên hợp]] (@def:adj-adjunction) cùng ví dụ lũy thừa của chúng (@prop:adj-exponential). Chương dùng [[yoneda-lemma|bổ đề Yoneda]] (@thm:yon-lemma) và [[monad|các đơn tử]] (@def:mnd-monad). Các ví dụ đến từ [[tensor-product|tích tensor]] của A2 (@thm:tp-universal) và [[evaluation-map|ánh xạ lấy giá trị]] của G1 (@thm:fsp-exponential-law).
