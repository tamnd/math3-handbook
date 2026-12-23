---
title: "Hai nguồn có cùng entropy"
source: content/N16-ergodic-theory/09-ornstein-theorem/01-orn-opening.md
source_hash: "4a3276e7"
translator: agent
reviewed_by: ""
---

Cho $p = (\frac14, \frac14, \frac14, \frac14)$ và $q = (\frac12, \frac18, \frac18, \frac18, \frac18)$. Tính bằng bit, các entropy là $4 \cdot \frac14 \cdot 2 = 2$ và $\frac12 \cdot 1 + 4 \cdot \frac18 \cdot 3 = 2$. Vậy entropy không phân biệt được phép dịch của $p$ và phép dịch của $q$. Không có bất biến nào khác của tập này làm được điều đó. Cả hai đều ergodic và trộn, thậm chí trộn mọi bậc, và cả hai có cùng toán tử Koopman, sai khác một ánh xạ unita.

## Ba lần thử

*Một từ điển cho các ký hiệu.* Thay mỗi ký hiệu của văn bản thứ nhất bằng một ký hiệu của văn bản thứ hai. Khi đó mỗi ký hiệu mới có xác suất là một bội của $\frac14$, và không bao giờ là $\frac18$.

*Một từ điển cho các từ.* Cắt văn bản thứ nhất thành các từ có độ dài $n$, và thay mỗi từ bằng một từ có độ dài $n$ thuộc loại thứ hai. Để đi ngược lại, các từ khác nhau phải có ảnh khác nhau. Nhưng mỗi từ của văn bản thứ nhất có xác suất $4^{-n}$. Trong văn bản thứ hai, từ lặp lại ký hiệu thường gặp có xác suất $2^{-n}$. Vậy không có song ánh nào giữa các từ biến phân phối thứ nhất thành phân phối thứ hai. Entropy chỉ nói về các từ *điển hình*: hầu hết các từ của văn bản thứ hai có xác suất gần $4^{-n}$ theo nghĩa của @cor:kse-typical.

*Một từ điển có cửa sổ.* Ký hiệu mới tại vị trí $i$ được phép phụ thuộc vào các ký hiệu tại các vị trí $i - n, \dots, i + n$. Nếu đường về cũng có một cửa sổ, cách này cũng thất bại. Lý do là nó sẽ ghép $4$ văn bản hằng ở một bên với $5$ văn bản hằng ở bên kia (@sec:orn-codes).

## Khả năng còn lại

Từ điển phải nhìn xa tùy ý, nhưng chỉ hiếm khi phải làm vậy. Nó cũng có thể thất bại trên một tập văn bản có độ đo không, chẳng hạn các văn bản hằng. Vậy trước hết @sec:orn-isomorphism nói rõ thế nào là hai hệ giống nhau, sai khác các tập có độ đo không. Sau đó mã của @sec:orn-meshalkin đọc các dấu ngoặc, và một dấu ngoặc tìm được ngoặc bạn của nó sau một thời gian hữu hạn nhưng không bị chặn.

Các cặp phân phối khác có cùng entropy không cho gợi ý nào như các dấu ngoặc. Phân phối $(\frac12, \frac12)$ có entropy là $1$ bit. Phân phối $(s, \frac{1-s}{2}, \frac{1-s}{2})$ cũng vậy với $s = 0.77290780\ldots$, nghiệm của $H(s, 1 - s) = s \log 2$. Theo @thm:orn-ornstein có một từ điển cho hai nguồn này.

::: check chk:orn-opening
1. Từ nào có độ dài $3$ trong mỗi phép dịch có xác suất lớn nhất, và xác suất đó là bao nhiêu?
2. Tìm một phân phối có ba ký hiệu với entropy là $\frac32$ bit.
3. Vì sao phép dịch của $(\frac12, \frac12)$ không đẳng cấu với phép dịch của $(\frac14, \frac14, \frac14, \frac14)$?
:::
