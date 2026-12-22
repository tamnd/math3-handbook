---
title: "Khi nào ta có đủ các số nguyên?"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/01-nrmd-opening.md
source_hash: "248a9b06"
translator: agent
reviewed_by: ""
---

Chương 1 chứng minh rằng vành $\mathcal{O}_K$ của một trường số $K$ bậc $n$ có một cơ sở trên $\mathbb{Z}$ gồm $n$ phần tử (@thm:nfld-integral-basis). Chứng minh đó không nói cách tìm một cơ sở như vậy. Trong thực hành, ta bắt đầu với $n$ số nguyên của $K$ mà ta nhìn thấy được, như $1, \theta, \theta^2$ trong $\mathbb{Q}(\theta)$, và hỏi chúng có cho tất cả hay không. Mục này trả lời câu hỏi đó cho hai trường bằng tay, với công cụ duy nhất là các vết.

## Một phép tìm kiếm có 2700 trường hợp

Cho $\theta = \sqrt[3]{10}$ và $K = \mathbb{Q}(\theta)$. Đa thức tối tiểu của $\theta$ là $x^3 - 10$, nên $\operatorname{Tr}(1) = 3$ và $\operatorname{Tr}(\theta) = \operatorname{Tr}(\theta^2) = 0$. Cho $z = r + s\theta + t\theta^2$ là một số nguyên của $K$, với $r, s, t$ trong $\mathbb{Q}$. Các tích $z$, $z\theta$ và $z\theta^2$ là các số nguyên của $K$, nên vết của chúng nằm trong $\mathbb{Z}$ (A7, @lem:intx-trace-integral). Vì $\theta^3 = 10$ và $\theta^4 = 10\theta$, các vết này là
$$ \operatorname{Tr}(z) = 3r , \qquad \operatorname{Tr}(z\theta) = 30t , \qquad \operatorname{Tr}(z\theta^2) = 30s . $$ {#eq:nrmd-three-traces}
Vậy $r$ là một bội của $\tfrac13$, còn $s$ và $t$ là các bội của $\tfrac1{30}$. Ta có thể thay đổi $r$, $s$ và $t$ bằng các số nguyên, vì $1$, $\theta$ và $\theta^2$ là các số nguyên của $K$. Như vậy còn lại $3 \cdot 30 \cdot 30 = 2700$ số $z$ cần kiểm tra.

Số 2700 là độ lớn của một định thức. Ma trận gồm vết của các tích của $1, \theta, \theta^2$ là
$$ \begin{pmatrix} 3 & 0 & 0 \\ 0 & 0 & 30 \\ 0 & 30 & 0 \end{pmatrix} , \qquad \text{với định thức } -2700 = -3 \cdot 30^2 . $$ {#eq:nrmd-opening-matrix}
Một trong 2700 số đó là $b = (1 + \theta + \theta^2)/3$. Chương 1 cho thấy $b$ là một nghiệm của $x^3 - x^2 - 3x - 3$. Vậy $b$ là một số nguyên của $K$, và nó không nằm trong $\mathbb{Z}[\theta]$.

## Trường của căn bậc ba của 2

Với $\theta = \sqrt[3]{2}$, cùng các bước đó cho các điều kiện $3r \in \mathbb{Z}$, $6s \in \mathbb{Z}$ và $6t \in \mathbb{Z}$. Ma trận các vết có định thức $-108$, nên có 108 số cần kiểm tra. Để kiểm tra mỗi số, ta cần đa thức đặc trưng của nó. Một chương trình làm việc này ngay lập tức và chỉ tìm thấy số $0$. Vậy ở đây $\mathcal{O}_K = \mathbb{Z}[\theta]$, và $1, \theta, \theta^2$ là một cơ sở nguyên.

::: example ex:nrmd-two-cubes (Hai trường với cùng một phương pháp)
Bảng cho thấy hai phép tìm kiếm có gì chung, và chúng khác nhau ở đâu.

| $K$ | ứng viên | các số nguyên của $K$ trong đó | $\mathcal{O}_K$ |
| --- | --- | --- | --- |
| $\mathbb{Q}(\sqrt[3]{2})$ | $108 = 2^2 \cdot 3^3$ | $0$ | $\mathbb{Z}[\theta]$ |
| $\mathbb{Q}(\sqrt[3]{10})$ | $2700 = 2^2 \cdot 3^3 \cdot 5^2$ | $0$, $b$ và $2b$, sai khác $\mathbb{Z}[\theta]$ | $\mathbb{Z} + \mathbb{Z}\theta + \mathbb{Z}b$ |

Trong trường thứ hai có ba số nguyên sai khác $\mathbb{Z}[\theta]$, và $2700 = 3^2 \cdot 300$. Ta sẽ thấy rằng 300 là số đếm mà cơ sở $1, \theta, b$ cho.
:::

## Điều mà phép tìm kiếm không cho biết

Vẫn còn ba điểm để ngỏ. Thứ nhất, phép tìm kiếm rất dài: với một trường bậc 6 nó có thể có hàng triệu trường hợp. Thứ hai, nó dùng các vết của một cơ sở được chọn, còn ta muốn một số thuộc về $K$. Thứ ba, một phép tìm kiếm cho biết rằng không còn số nguyên nào khác, nhưng nó không cho thấy một lý do.

Số chính phương $3^2$ trong $2700 = 3^2 \cdot 300$ là con đường đến cả ba điểm. Trong @fig:nrmd-opening hộp của $1, \theta, \theta^2$ có thể tích gấp ba lần thể tích của hộp của $1, \theta, b$. Định thức của các vết là bình phương của thể tích này sai khác một thừa số hằng, nên nó thay đổi theo thừa số $9$. Một danh sách các số nguyên bỏ sót một phần của $\mathcal{O}_K$ có một hộp lớn hơn mức cần thiết theo một thừa số nguyên $m > 1$. Khi đó $m^2$ chia hết định thức của nó. Với $-108$ và $-2700$, các số nguyên tố duy nhất cần xét là $2$, $3$ và $5$, và với một định thức không có nhân tử bình phương thì không có gì để xét.

::: check chk:nrmd-opening
1. Cho $K = \mathbb{Q}(\sqrt 5)$. Có bao nhiêu số $r + s\sqrt 5$, sai khác $\mathbb{Z}[\sqrt 5]$, vượt qua phép thử vết với cơ sở $1, \sqrt 5$? Những số nào trong đó là số nguyên của $K$?
2. Giải thích vì sao $2b$ và $1 + \theta + \theta^2 - b$ là cùng một số, với $\theta = \sqrt[3]{10}$.
3. Một danh sách bốn số nguyên của một trường bậc 4 có định thức của các vết bằng $-283$, là một số nguyên tố sai khác dấu. Đoạn văn cuối cùng gợi ý điều gì?
:::
