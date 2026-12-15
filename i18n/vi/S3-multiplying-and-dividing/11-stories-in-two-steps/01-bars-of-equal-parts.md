---
title: Đoạn thẳng gồm các phần bằng nhau
source: content/S3-multiplying-and-dividing/11-stories-in-two-steps/01-bars-of-equal-parts.md
source_hash: "27f66e7d"
translator: agent
reviewed_by: ""
---

Kim mua 4 gói hình dán. Mỗi gói có 6 hình dán. Kim mua bao nhiêu hình dán? Vẽ một đoạn cho tất cả các hình dán. Chia nó thành 4 phần dài bằng nhau, mỗi gói một phần, và viết 6 vào mỗi phần. Tổng thể chưa biết, nên hãy viết một dấu chấm hỏi ở trên đoạn, như trong @fig:tws-equal (a). Đoạn cho thấy 4 nhóm, mỗi nhóm 6, nên tổng thể là $4 \times 6 = 24$ hình dán.

::: figure fig:tws-equal {fig=s3-tws-equal width=1}
Hai đoạn gồm các phần bằng nhau. (a) 4 gói, mỗi gói 6 hình dán: tổng thể chưa biết. (b) Một dải ruy băng dài 30 cm cắt thành 5 mảnh bằng nhau: độ dài một mảnh chưa biết.
:::

Một đoạn gồm các phần bằng nhau cũng dùng được theo chiều ngược lại. Ben có một dải ruy băng dài 30 cm. Bạn ấy cắt nó thành 5 mảnh dài bằng nhau. Bây giờ tổng thể đã biết, nhưng độ lớn của một phần thì chưa, như trong @fig:tws-equal (b). 5 phần chia đều 30 cm, nên mỗi mảnh dài $30 \div 5 = 6$ cm.

::: proposition prop:tws-equal-parts (Một đoạn gồm các phần bằng nhau)
Khi một đoạn được chia thành các phần bằng nhau, tổng thể bằng số phần nhân với độ lớn của một phần. Khi bạn biết tổng thể và số phần, độ lớn của một phần bằng tổng thể chia cho số phần.
:::

::: proof (Vì sao lại như vậy)
Các phần bằng nhau của đoạn là các nhóm bằng nhau, mỗi phần là một nhóm. Vậy tổng thể bằng số nhóm nhân với số lượng trong mỗi nhóm (@prop:eqg-times-meaning). Phép chia làm ngược lại phép nhân (@prop:shr-tables), nên tổng thể chia cho số phần cho ta độ lớn của một phần.
:::

::: example ex:tws-bottles (Bao nhiêu phần?)
Một cái bình đựng 12 lít nước quả. Lan rót nó vào các chai, mỗi chai 2 lít. Lan rót đầy bao nhiêu chai? Ở đây tổng thể là 12 và độ lớn của một phần là 2, nhưng số phần thì chưa biết. Hãy hỏi: bao nhiêu nhóm 2 làm thành 12? $12 \div 2 = 6$ chai. Kiểm tra bằng đoạn: 6 phần, mỗi phần 2, làm thành $6 \times 2 = 12$.
:::

::: pitfall pit:tws-cuts (Đếm các phần, không đếm các vạch cắt)
Ben muốn có một đoạn gồm 4 phần bằng nhau. Bạn ấy kẻ 4 vạch cắt ngang đoạn, và được 5 phần. Để chia một đoạn thành 4 phần, hãy kẻ 3 vạch bên trong nó. Hai đầu của đoạn đã có sẵn rồi. Sau khi kẻ các vạch, hãy đếm các phần.
:::

::: check chk:tws-equal
1. Một cửa hàng có 5 hộp bút, mỗi hộp 7 cái. Hãy vẽ một đoạn, và tìm số cái bút.
2. Một bác nông dân cho 24 kg gạo vào 3 bao nặng bằng nhau. Hãy vẽ một đoạn, và tìm khối lượng của một bao.
3. Bạn kẻ bao nhiêu vạch bên trong một đoạn để chia nó thành 6 phần bằng nhau?
:::
