---
title: "Hàm Hilbert-Samuel và định lý chiều"
source: content/A7-commutative-algebra/09-hilbert-samuel/index.md
source_hash: "e8db9018"
translator: agent
reviewed_by: ""
---

Mặt nón $xz = y^2$ là một mặt, và số chiều $2$ của nó đã được định nghĩa bằng các xích iđêan nguyên tố. Có một cách khác để nhìn thấy số $2$: đếm. Trong các đa thức theo $x, y, z$ có bậc $n$, có bao nhiêu đa thức còn độc lập trên mặt nón? Câu trả lời là $2n + 1$, một đa thức bậc $1$ theo $n$ (@fig:hsam-opening). Với cả không gian, số đếm là $\binom{n + 2}{2}$, có bậc $2$. Số chiều lớn hơn bậc tăng trưởng một đơn vị.

::: figure fig:hsam-opening {fig=a7-hsam-opening width=0.9}
Bên trái, các điểm thực của mặt nón $xz = y^2$. Bên phải, số $2n + 1$ các dạng bậc $n$ độc lập trên nó, với $n \le 6$. Các chấm nằm trên một đường thẳng, nên sự tăng trưởng có bậc $1$, kém số chiều của mặt một đơn vị.
:::

Chương này biến phép đếm thành một lý thuyết. Định lý Hilbert nói rằng một số đếm như vậy là một đa thức với mọi bậc đủ lớn. Với một vành địa phương Noether $(A, \mathfrak{m}, k)$, số đếm là độ dài của $A/\mathfrak{m}^n$, và nó cũng là một đa thức. Bậc $d(A)$ của đa thức này bằng độ dài của xích dài nhất các iđêan nguyên tố, và bằng số phần tử ít nhất cắt ra điểm đóng. Đó là định lý chiều. Hệ số cao nhất cho một số tinh hơn, gọi là bội, bằng $1$ tại một điểm trơn và bằng $2$ tại một điểm nút, một điểm lùi hay đỉnh của mặt nón.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một iđêan có thuần nhất hay không, và tính vành phân bậc liên kết của vành địa phương của một siêu mặt;
- tính hàm Hilbert, đa thức Hilbert và chuỗi Hilbert của các thương của vành đa thức, bằng tay và bằng một chương trình;
- phát biểu và chứng minh định lý Hilbert cùng dạng địa phương của nó, tức định lý về hàm Hilbert-Samuel;
- chứng minh rằng số chiều tính theo xích, bậc $d(A)$ và số phần tử sinh ít nhất $\delta(A)$ bằng nhau;
- dùng định lý này cho thương theo một phần tử và cho đầy đủ hóa, và quyết định các phần tử cho trước có tạo thành một hệ tham số hay không;
- tính bội của một vành địa phương, và với đường cong phẳng thì đọc nó như cấp của phương trình.

## Kiến thức cần có

Từ A4, bạn cần các môđun Noether và định lý cơ sở Hilbert, cùng các [[monomial-ideal|iđêan đơn thức]] và các đơn thức chuẩn (Chương 11). Từ A6, bạn cần [[module-length|độ dài]] của một môđun và tính cộng tính của nó (Chương 9), bổ đề Nakayama (Chương 12) và chuỗi Hilbert của một vành đa thức (Chương 8). Từ cuốn sách này, bạn cần [[krull-dimension|chiều Krull]] (Chương 1), [[ring-localization|địa phương hóa]] (Chương 2), [[artinian-ring|vành Artin]] (Chương 3) và [[associated-prime|iđêan nguyên tố liên kết]] (Chương 4). Chương 7 cho định lý đảo của định lý độ cao, còn Chương 8 cho bổ đề Artin-Rees và đầy đủ hóa.
