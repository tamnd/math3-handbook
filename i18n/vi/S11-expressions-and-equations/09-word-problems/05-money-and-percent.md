---
title: Tiền và phần trăm
source: content/S11-expressions-and-equations/09-word-problems/05-money-and-percent.md
source_hash: "0766bee1"
translator: agent
reviewed_by: ""
---

Giá cả, giảm giá và tiết kiệm cho ta nhiều bài toán có lời văn. Các số thường có phần thập phân hoặc phần trăm, nên các phương trình của Chương 8 được dùng đến.

## Giá có số thập phân

::: example ex:wor-notebooks (Vở và bút)
Bạn mua 3 quyển vở cùng giá và một chiếc bút giá 1.60 euro. Bạn trả 9.40 euro. Một quyển vở giá bao nhiêu?

Bước 1. Gọi $n$ là giá một quyển vở, tính bằng euro.

Bước 2. Mô hình là $3n + 1.60 = 9.40$.

Bước 3. Trừ 1.60: $3n = 7.80$. Chia cho 3: $n = 2.60$.

Bước 4. Một quyển vở giá 2.60 euro. Thử lại: $3 \cdot 2.60 + 1.60 = 7.80 + 1.60 = 9.40$.
:::

Nếu bạn không thích số thập phân, hãy tính bằng cent. Khi đó mô hình là $3m + 160 = 940$, trong đó $m$ là giá tính bằng cent, và $m = 260$. Đây cũng là ý tưởng của [[clearing-fractions|khử mẫu]]: nhân hai vế với 100.

## Giảm giá

Trong một đợt giảm giá, một chiếc áo khoác rẻ hơn trước 20 phần trăm. Giá sau khi giảm là 48 euro. Giá gốc là bao nhiêu? @fig:wor-discount chia giá gốc thành 5 phần bằng nhau, mỗi phần 20 phần trăm.

::: figure fig:wor-discount {fig=s11-wor-discount width=0.8}
Giá gốc $p$ là 100 phần trăm, chia thành 5 phần, mỗi phần 20 phần trăm. Đợt giảm giá bỏ đi một phần, và 4 phần còn lại là giá sau khi giảm, 48 euro. Vậy một phần là 12 euro.
:::

::: example ex:wor-discount (Giá gốc từ giá sau khi giảm)
Bước 1. Gọi $p$ là giá gốc, tính bằng euro.

Bước 2. Giá sau khi giảm là 80 phần trăm của giá gốc, nên $0.8p = 48$.

Bước 3. Chia cho 0.8: $p = \frac{48}{0.8} = 60$.

Bước 4. Giá gốc là 60 euro. Thử lại: 20 phần trăm của 60 là 12, và $60 - 12 = 48$.
:::

Bạn cũng có thể viết mô hình thành một tỉ lệ thức, $\frac{48}{p} = \frac{80}{100}$. [[cross-multiplication|Nhân chéo]] cho $80p = 4800$, nên lại có $p = 60$. Các thanh cũng cho kết quả đó: 4 phần là 48, nên một phần là 12 và 5 phần là 60.

Phương trình $p - 20 = 48$ không phải là mô hình của đợt giảm giá. Nó bớt đi 20 euro, không phải 20 phần trăm. Nghiệm $p = 68$ của nó không qua được phép thử lại, vì 20 phần trăm của 68 là 13.60 và $68 - 13.60 = 54.40$.

::: pitfall pit:wor-percent-base (Phần trăm của lượng nào?)
Một số người học cộng 20 phần trăm của 48 vào giá sau khi giảm: $48 + 9.60 = 57.60$. Cách này sai, vì mức giảm là 20 phần trăm của giá gốc, không phải của giá sau khi giảm. Thử lại 57.60 với câu chuyện: 20 phần trăm của 57.60 là 11.52, và $57.60 - 11.52 = 46.08$, không phải 48. Hãy luôn hỏi: phần trăm của lượng nào?
:::

Một giá tăng lên cũng được làm theo cách tương tự. Sau khi tăng 10 phần trăm, một chiếc vé có giá 33 euro. Giá mới là 110 phần trăm của giá cũ $p$, nên $1.1p = 33$ và $p = 30$. Giá cũ là 30 euro.

## Tiết kiệm

Ana có 40 euro và mỗi tuần để dành thêm 6 euro. Ben có 70 euro và mỗi tuần tiêu 4 euro. Sau bao nhiêu tuần thì hai bạn có số tiền bằng nhau? @fig:wor-savings là bảng giá trị cho các tuần đầu.

::: figure fig:wor-savings {fig=s11-wor-savings width=0.8}
Số tiền của Ana và số tiền của Ben trong các tuần từ 0 đến 6. Hai hàng chỉ có cùng giá trị ở tuần 3, khi cả hai đều có 58 euro.
:::

::: example ex:wor-savings (Ana và Ben tiết kiệm)
Bước 1. Gọi $w$ là số tuần.

Bước 2. Sau $w$ tuần, Ana có $40 + 6w$ euro và Ben có $70 - 4w$ euro. Mô hình là $40 + 6w = 70 - 4w$.

Bước 3. Cộng $4w$ vào hai vế: $40 + 10w = 70$. Trừ 40: $10w = 30$. Chia cho 10: $w = 3$.

Bước 4. Sau 3 tuần, hai bạn có số tiền bằng nhau. Thử lại: $40 + 18 = 58$ và $70 - 12 = 58$.
:::

[[table-of-values|Bảng]] tìm ra tuần đó bằng cách dò từng cột. Phương trình tìm ra ngay, kể cả khi đáp số nằm xa ngoài bảng hoặc không phải là số tự nhiên.

::: check chk:wor-money
1. Sau khi giảm 25 phần trăm, một trò chơi có giá 30 euro. Giá gốc là bao nhiêu?
2. Một giá tăng 20 phần trăm thành 54 euro. Giá cũ là bao nhiêu?
3. Lea có 25 euro và mỗi tuần để dành thêm 5 euro. Max có 60 euro và mỗi tuần tiêu 2 euro. Sau bao nhiêu tuần thì hai bạn có số tiền bằng nhau?
:::
