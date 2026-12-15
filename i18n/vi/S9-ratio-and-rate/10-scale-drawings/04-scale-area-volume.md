---
title: "Tỉ lệ, diện tích và thể tích"
source: content/S9-ratio-and-rate/10-scale-drawings/04-scale-area-volume.md
source_hash: "67efe88e"
translator: agent
reviewed_by: ""
---

Phòng của Mai có kích thước 4 m và 3 m, và sơ đồ tỉ lệ $1 : 50$ của bạn ấy có kích thước 8 cm và 6 cm. Diện tích căn phòng có gấp 50 lần diện tích sơ đồ không? Diện tích sơ đồ là $8 \times 6 = 48$ cm². Diện tích căn phòng là $400 \times 300 = 120{,}000$ cm². Và $120{,}000 \div 48 = 2500$. Vậy diện tích lớn gấp $2500 = 50 \times 50$ lần, không phải 50 lần.

## Diện tích

@fig:scl-area cho thấy lí do. Một hình vuông cạnh 1 cm được phóng to với hệ số phóng 2 và với hệ số phóng 3.

::: figure fig:scl-area {fig=s9-scl-area width=1}
Một hình vuông cạnh 1 được phóng to với các hệ số phóng 2 và 3. Hình vuông cạnh 2 chứa $2 \times 2 = 4$ bản sao của hình vuông nhỏ. Hình vuông cạnh 3 chứa $3 \times 3 = 9$ bản sao.
:::

::: proposition prop:scl-area (Diện tích theo một tỉ lệ)
Một hình chữ nhật được phóng to hoặc thu nhỏ với hệ số phóng $k$. Khi đó diện tích của bản sao bằng $k \times k$ lần diện tích của hình chữ nhật.
:::

::: proof
Giả sử hình chữ nhật có chiều dài $a$ và chiều rộng $b$, nên diện tích của nó là $a \times b$. Bản sao có chiều dài $k \times a$ và chiều rộng $k \times b$. Diện tích của nó là $(k \times a) \times (k \times b)$. Theo các tính chất của phép nhân, tích này bằng $(k \times k) \times (a \times b)$.
:::

Điều này cũng đúng với mọi hình, vì một hình có thể được lấp đầy bằng các hình vuông nhỏ, và diện tích của mỗi hình vuông nhỏ được nhân với $k \times k$. Một tập sách sau chứng minh điều này một cách cẩn thận.

::: example ex:scl-carpet (Một tấm thảm trên sơ đồ)
Trên một sơ đồ tỉ lệ $1 : 50$, một tấm thảm phủ 12 cm². Diện tích của tấm thảm thật là bao nhiêu?

Hệ số phóng từ sơ đồ đến căn phòng là 50. Vậy diện tích lớn gấp $50 \times 50 = 2500$ lần: $2500 \times 12 = 30{,}000$ cm². 1 m² là $100 \times 100 = 10{,}000$ cm², nên tấm thảm phủ 3 m².
:::

## Thể tích

Một mô hình của một hình hộp cũng là một hình hộp. @fig:scl-volume cho thấy một hình lập phương cạnh 1 và một hình lập phương cạnh 2.

::: figure fig:scl-volume {fig=s9-scl-volume width=1}
Một hình lập phương cạnh 1 và bản phóng to của nó với hệ số phóng 2. Hình lập phương lớn chứa $2 \times 2 \times 2 = 8$ bản sao của hình lập phương nhỏ: 2 lớp, mỗi lớp 4.
:::

::: proposition prop:scl-volume (Thể tích theo một tỉ lệ)
Một hình hộp được phóng to hoặc thu nhỏ với hệ số phóng $k$. Khi đó thể tích của bản sao bằng $k \times k \times k$ lần thể tích của hình hộp.
:::

::: proof
Giả sử hình hộp có chiều dài $a$, chiều rộng $b$ và chiều cao $c$, nên thể tích của nó là $a \times b \times c$. Bản sao có các cạnh $k \times a$, $k \times b$ và $k \times c$. Thể tích của nó là $(k \times a) \times (k \times b) \times (k \times c) = (k \times k \times k) \times (a \times b \times c)$.
:::

::: example ex:scl-model-tank (Mô hình một bể nước)
Một mô hình của một bể nước được làm theo tỉ lệ $1 : 10$. Mô hình chứa 2 L. Bể thật chứa được bao nhiêu?

Hệ số phóng từ mô hình đến bể là 10. Vậy thể tích lớn gấp $10 \times 10 \times 10 = 1000$ lần: $1000 \times 2 = 2000$ L.
:::

Vậy độ dài, diện tích và thể tích thay đổi theo ba hệ số khác nhau: $k$, $k \times k$ và $k \times k \times k$. Một mô hình tàu thủy tỉ lệ $1 : 100$ có các độ dài nhỏ hơn 100 lần, một boong tàu nhỏ hơn $10{,}000$ lần, và một thân tàu chứa ít hơn $1{,}000{,}000$ lần.

::: pitfall pit:scl-area-factor (Diện tích không được nhân với hệ số phóng)
Một tấm ảnh 10 cm và 15 cm được phóng to với hệ số phóng 2. Leo nói rằng tấm ảnh mới cần gấp đôi lượng giấy. Nhưng cả hai cạnh đều gấp đôi, nên nó có kích thước 20 cm và 30 cm, và diện tích của nó là $600$ cm², gấp 4 lần $150$ cm².
:::

::: check chk:scl-area
1. Một hình vuông cạnh 3 cm được phóng to với hệ số phóng 4. Hãy tìm diện tích của bản sao, và nó lớn gấp bao nhiêu lần.
2. Một căn phòng phủ 24 cm² trên một sơ đồ tỉ lệ $1 : 100$. Diện tích thật là bao nhiêu mét vuông?
3. Một hình lập phương cạnh 5 cm được thu nhỏ với hệ số phóng $\tfrac{1}{5}$. Thể tích của bản sao là bao nhiêu, và bao nhiêu bản sao lấp đầy hình lập phương ban đầu?
:::
