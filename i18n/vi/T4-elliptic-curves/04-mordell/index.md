---
title: Độ cao và định lý Mordell
source: content/T4-elliptic-curves/04-mordell/index.md
source_hash: "552bf38f"
translator: agent
reviewed_by: ""
---

Trên đường cong $y^2 + y = x^3 - x$ có chuẩn dẫn 37, điểm $P = (0, 0)$ có các bội $2P = (1, 0)$, $3P = (-1, -1)$ và $4P = (2, -3)$. Chúng đến từ @ex:glaw-37a-multiples và @exr:glaw-37a-multiples. Các bội tiếp tục không dứt: $5P = (\tfrac14, -\tfrac58)$, $6P = (6, 14)$, $7P = (-\tfrac59, \tfrac{8}{27})$. Các điểm nhảy qua lại giữa hai mảnh thực của đường cong (@fig:mord-opening).

::: figure fig:mord-opening {fig=t4-mord-opening width=0.95}
Các bội $nP$ của $P = (0, 0)$ trên $y^2 + y = x^3 - x$ với $n \le 12$, được đánh số trên đường cong thực. Bên trái: các điểm gần gốc tọa độ, trên hình bầu dục và trên nhánh vô hạn. Bên phải: một góc nhìn rộng hơn, cho thấy $6P = (6, 14)$ và $10P = (\tfrac{161}{16}, -\tfrac{2065}{64})$.
:::

Các tọa độ tăng nhanh: $x(100P)$ có 222 chữ số trên gạch phân số và 221 chữ số dưới. Kích thước của các số này là *độ cao* của một điểm, công cụ của chương này.

Năm 1901, Henri Poincaré hỏi liệu hữu hạn điểm hữu tỉ của một đường cong bậc ba có cho mọi điểm còn lại bằng dây cung và tiếp tuyến hay không. Năm 1922, Louis Mordell chứng minh rằng có. Theo ngôn ngữ của Chương 2, nhóm $E(\mathbb{Q})$ hữu hạn sinh.

Chứng minh gồm hai nửa: một phép xuống thang dùng độ cao, và tính hữu hạn của $E(\mathbb{Q})/2E(\mathbb{Q})$. Nửa thứ hai được chứng minh ở đây cho các đường cong có một điểm hữu tỉ cấp 2. Với các đường cong khác, một bước được trích dẫn.

Mục cuối biến độ cao ngây thơ thành độ cao chính tắc, một dạng toàn phương trên $E(\mathbb{Q})$. Với $P = (0, 0)$ trên đường cong có chuẩn dẫn 37, nó xấp xỉ $0.0511$.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu định lý Mordell và đọc ra hạng và nhóm con xoắn;
- tính độ cao của một số hữu tỉ và độ cao ngây thơ của một điểm;
- chứng minh định lý xuống thang từ ba tính chất của độ cao và tính hữu hạn của $E(\mathbb{Q})/2E(\mathbb{Q})$;
- dựng đẳng giống bậc 2 của $y^2 = x^3 + ax^2 + bx$ và ánh xạ $\alpha$, và dùng chúng để chặn hạng;
- giải thích cách định lý yếu tổng quát đi qua trường của các điểm xoắn cấp 2;
- tính độ cao chính tắc như giới hạn của $h(2^nP)/4^n$.

## Kiến thức cần có

Từ Chương 2 bạn cần luật nhóm (@thm:glaw-group-law), các công thức cộng (@prop:glaw-formulas), sự kiện rằng ba điểm trên một đường thẳng có tổng bằng $O$ (@exr:glaw-collinear-sum), và các phép đổi biến chấp nhận được (@def:glaw-change). Từ Chương 3 bạn cần định lý Nagell-Lutz (@thm:tors-nagell-lutz) và dạng của các mẫu số (@lem:tors-denominators). Từ A3 bạn cần các nhóm abel hữu hạn sinh (@thm:fab-structure). Từ A5 bạn cần kết thức của hai đa thức (@def:splf-resultant) và các phương trình thuần (@thm:kumm-pure). Từ T1 bạn cần nguyên lý xuống thang (@prop:dio-descent).
