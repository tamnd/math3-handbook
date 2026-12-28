---
title: "Một chứng minh có một lỗi"
source: content/D14-computational-complexity/11-pcp-theorem/01-pcpg-opening.md
source_hash: "2387a0dc"
translator: agent
reviewed_by: ""
---

Một công thức $3$-CNF có một triệu mệnh đề tuyển, và không ai thỏa mãn được công thức này. Một người lạ khẳng định điều ngược lại và viết ra một phép gán. Có thể phép gán này chỉ vi phạm một mệnh đề tuyển. Bạn chọn mười mệnh đề tuyển bằng các lượt chọn độc lập có phân phối đều và đọc các bit ứng với các biến của chúng. Xác suất để bạn thấy mệnh đề tuyển bị vi phạm là
$$ 1 - \bigl( 1 - 10^{-6} \bigr)^{10} = 0.00000999995\ldots , $$ {#eq:pcpg-one-error}
tức là khoảng một phần trăm nghìn. Để có xác suất $\frac12$, bạn cần $693\,147$ lượt chọn. Vậy phải đọc gần như toàn bộ chứng minh này.

Bây giờ giả sử công thức có một tính chất khác: hoặc công thức thỏa được, hoặc *mỗi* phép gán vi phạm ít nhất một phần nghìn số mệnh đề tuyển. Khi đó $693$ lượt chọn tìm ra một lỗi với xác suất lớn hơn $\frac12$. Số lượt chọn này không phụ thuộc vào độ dài của công thức. Phần bên trái và phần bên phải của @fig:pcpg-spread cho thấy hai tình huống này.

Vậy ta muốn biến đổi công thức. Trong thời gian đa thức, một máy phải tính từ $\varphi$ một công thức $\varphi'$ sao cho:

1. nếu $\varphi$ thỏa được, thì $\varphi'$ thỏa được;
2. nếu $\varphi$ không thỏa được, thì mỗi phép gán vi phạm một tỉ lệ cố định các mệnh đề tuyển của $\varphi'$.

Các phép quy dẫn thường dùng giữa các bài toán $\mathrm{NP}$-đầy đủ không làm được việc này. Công thức trong chứng minh của @thm:ckl-cook-levin mô tả một lần chạy của một máy, và một lần chạy có một bước sai là một chứng minh có một lỗi. Lặp lại các mệnh đề tuyển cũng không giúp được gì, vì tỉ lệ các mệnh đề tuyển bị vi phạm vẫn như cũ. Mỗi lỗi phải lan tới nhiều vị trí.

Kế hoạch là nhân đôi tỉ lệ lỗi hết lần này đến lần khác. Để đi từ một phần triệu đến một phần nghìn, ta cần mười lần nhân đôi, vì $2^9 < 1000 < 2^{10} = 1024$.

::: check chk:pcpg-opening
1. Cần bao nhiêu lượt chọn độc lập để thấy một lỗi với xác suất ít nhất là $\frac12$, nếu mỗi phép gán vi phạm ít nhất một phần trăm số mệnh đề tuyển?
2. Mỗi mệnh đề tuyển của $\varphi$ được viết một trăm lần. Số lượng và tỉ lệ các mệnh đề tuyển bị vi phạm thay đổi thế nào?
3. Một công thức có $m$ mệnh đề tuyển không thỏa được. Tỉ lệ các mệnh đề tuyển mà mỗi phép gán vi phạm ít nhất là bao nhiêu?
:::
