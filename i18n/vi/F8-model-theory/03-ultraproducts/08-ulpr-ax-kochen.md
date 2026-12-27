---
title: "Hai loại trường địa phương"
source: content/F8-model-theory/03-ultraproducts/08-ulpr-ax-kochen.md
source_hash: "8d0b85a5"
translator: agent
reviewed_by: ""
---

Có hai họ trường trông giống nhau nhưng có đặc số khác nhau. Mục này phát biểu một định lý của James Ax và Simon Kochen, nói rằng với các số nguyên tố lớn, một câu không phân biệt được hai họ ấy. Ta không chứng minh định lý, và ta mô tả ứng dụng nổi tiếng nhất của định lý.

## Tính với các chữ số, có nhớ và không nhớ

Trường $\mathbb{Q}_p$ của *các số $p$-adic* chứa $\mathbb{Q}$. Mỗi phần tử của trường này có một khai triển
$$ \sum_{k \geq m} c_k p^k , \qquad m \in \mathbb{Z}, \quad c_k \in \{0, 1, \dots, p - 1\} . $$
Khai triển này là duy nhất, không kể các chữ số 0 ở đầu, và có thể kéo dài vô tận. Ta cộng và nhân có nhớ. Chẳng hạn, $-1 = (p - 1) + (p - 1) p + (p - 1) p^2 + \cdots$, vì tổng của khai triển này và $1$ chỉ có các chữ số 0. Trường này có đặc số 0. T2 xây dựng trường này.

Trường $\mathbb{F}_p((t))$ gồm các *chuỗi Laurent hình thức*
$$ \sum_{k \geq m} c_k t^k , \qquad m \in \mathbb{Z}, \quad c_k \in \mathbb{F}_p . $$
Ta cộng và nhân các chuỗi này như các đa thức, không nhớ. Trường này có đặc số $p$. Trong cả hai trường, các khai triển có $m \geq 0$ tạo thành một vành, gọi là *vành định giá*. Vành này là $\mathbb{Z}_p$ trong trường thứ nhất và là $\mathbb{F}_p[[t]]$ trong trường thứ hai.

Gọi $\mathcal{L}$ là ngôn ngữ các vành có thêm một ký hiệu quan hệ một ngôi, ký hiệu này có nghĩa là vành định giá.

::: theorem thm:ulpr-ax-kochen (Ax và Kochen) {lean="none: định lý được phát biểu mà không chứng minh, và Mathlib không có định lý này"}
Cho $U$ là một siêu lọc không chính trên tập các số nguyên tố. Khi đó, xem như các $\mathcal{L}$-cấu trúc,
$$ \prod_p \mathbb{Q}_p / U \equiv \prod_p \mathbb{F}_p((t)) / U . $$
:::

Định lý này lấy từ [@axkochen1965]. Tài liệu [@kruckman2013, Mục 5.2] chứng minh định lý với giả thuyết continuum, dùng hai bổ đề được trích dẫn, và phác họa trong Phụ lục B cách tránh giả thuyết này. Không dùng siêu lọc, định lý nói rằng: mỗi $\mathcal{L}$-câu có cùng chân trị trong $\mathbb{Q}_p$ và trong $\mathbb{F}_p((t))$ với mọi $p$ trừ hữu hạn $p$. Thật vậy, nếu một câu $\sigma$ có chân trị khác nhau với vô hạn $p$, thì $\sigma$ hoặc $\neg \sigma$ đúng trong $\mathbb{Q}_p$ và sai trong $\mathbb{F}_p((t))$ với mọi $p$ trong một tập vô hạn $S$. Như trong @prop:ulpr-minus-one, có một siêu lọc không chính $U$ với $S \in U$, và hai siêu tích không tương đương sơ cấp. Chiều còn lại là định lý Łoś.

Số các ngoại lệ phụ thuộc vào câu. Với một số nguyên tố $q$, câu $\chi_q$ của @ex:ulpr-characteristic đúng trong $\mathbb{F}_q((t))$ và sai trong $\mathbb{Q}_q$, nên $q$ là một ngoại lệ đối với câu này.

## Các dạng nhiều biến

Một *dạng* bậc $d$ là một đa thức mà mỗi đơn thức có bậc toàn phần $d$. Dạng này có không điểm $(0, \dots, 0)$, và mỗi không điểm khác được gọi là *không tầm thường*. Emil Artin phỏng đoán rằng một dạng bậc $d$ có nhiều hơn $d^2$ biến trên $\mathbb{Q}_p$ luôn có một không điểm không tầm thường.

::: corollary cor:ulpr-artin (Giả thuyết Artin với các số nguyên tố lớn) {lean="none: hệ quả này suy ra từ định lý Ax-Kochen, được phát biểu mà không chứng minh"}
Với mỗi $d \geq 1$, có một tập hữu hạn $P(d)$ các số nguyên tố sao cho với mỗi số nguyên tố $p \notin P(d)$, mỗi dạng bậc $d$ có nhiều hơn $d^2$ biến trên $\mathbb{Q}_p$ đều có một không điểm không tầm thường trong $\mathbb{Q}_p$.
:::

Hệ quả này suy ra từ hai định lý mà ta không chứng minh. Serge Lang chỉ ra rằng một dạng bậc $d$ có nhiều hơn $d^2$ biến trên $\mathbb{F}_p((t))$ đều có một không điểm không tầm thường, với mỗi $p$ [@lang1952]. Bây giờ cố định $d$. Chỉ cần xét các dạng có đúng $d^2 + 1$ biến, vì ta có thể cho các biến còn lại nhận giá trị $0$. Số hệ số của một dạng như vậy là hữu hạn và cố định. Vậy có một câu $\sigma_d$ nói rằng mỗi dạng này có một không điểm không tầm thường. Theo Lang, câu $\sigma_d$ đúng trong mỗi $\mathbb{F}_p((t))$, và theo định lý Ax-Kochen, câu này đúng trong $\mathbb{Q}_p$ với mọi $p$ trừ hữu hạn $p$.

Không câu nào nói về mọi bậc cùng một lúc, nên tập hữu hạn $P(d)$ phụ thuộc vào $d$. Ta không thể bỏ tập này đi. Guy Terjanian tìm ra một dạng bậc 4 có 18 biến trên $\mathbb{Q}_2$ chỉ có không điểm tầm thường [@terjanian1966]. Vì $18 > 16$, số nguyên tố 2 nằm trong $P(4)$, và giả thuyết theo phát biểu của Artin là sai. Xem phần mở đầu của [@heathbrown2010].

::: check chk:ulpr-ax-kochen
1. Khai triển của $1 + (p - 1)$ trong $\mathbb{Q}_p$ là gì, và tổng $1 + (p - 1)$ trong $\mathbb{F}_p((t))$ bằng bao nhiêu?
2. Vì sao định lý không nói rằng $\mathbb{Q}_p \equiv \mathbb{F}_p((t))$ với $p$ lớn?
3. Giả sử $\sigma_d$ đúng trong $\mathbb{Q}_p$. Khi đó phần nào của giả thuyết Artin đúng với $p$ này?
:::
