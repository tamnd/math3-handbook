---
title: "Bài tập"
source: content/S20-sequences-and-series/05-geometric-sums/exercises.md
source_hash: "5783de26"
translator: agent
reviewed_by: ""
---

::: exercise exr:gsm-sums {level=1}
Tính (a) $5 + 15 + 45 + \dots + 5 \cdot 3^7$, (b) $1 + \frac13 + \frac19 + \dots + \frac{1}{3^6}$ dưới dạng phân số, (c) $2 - 4 + 8 - 16 + \dots - 1024$.
:::

::: exercise exr:gsm-count-terms {level=1}
Đếm số số hạng, rồi tính tổng: (a) $4 + 12 + 36 + \dots + 2916$, (b) $1000 + 500 + 250 + \dots + 31.25$.
:::

::: exercise exr:gsm-st-ives {level=1}
Một bài đồng dao cổ, được Chace in cạnh Bài toán 79 [@chace1927, p. 112], gặp một người đàn ông có 7 bà vợ. Mỗi bà vợ có 7 cái bao, mỗi cái bao có 7 con mèo, và mỗi con mèo có 7 mèo con. Tổng cộng có bao nhiêu mèo con, mèo, bao và vợ? So sánh câu trả lời của bạn với số 2801 của @ex:gsm-rhind.
:::

::: exercise exr:gsm-annuity-values {level=1}
Lan gửi 150 vào một kế hoạch mỗi tháng trong 15 năm, với lãi suất 0,35 % một tháng. Tìm giá trị của kế hoạch sau 15 năm (a) nếu cô gửi ở cuối mỗi tháng, (b) nếu cô gửi ở đầu mỗi tháng. Trong (a), bao nhiêu là tiền lãi?
:::

::: exercise exr:gsm-present-values {level=1}
Một giải thưởng trả 2000 ở cuối mỗi năm trong 8 năm. Tìm giá trị hiện tại của nó với lãi suất 4 % một năm. Tìm giá trị hiện tại của riêng khoản trả cuối cùng.
:::

::: exercise exr:gsm-loan-payment {level=1}
Một khoản vay 15 000 với lãi suất 0,6 % một tháng được trả lại bằng 48 khoản bằng nhau hằng tháng. Tìm khoản trả và tổng tiền lãi.
:::

::: exercise exr:gsm-table {level=1}
Một khoản vay 6000 với lãi suất 8 % một năm được trả lại bằng 3 khoản bằng nhau hằng năm. Tìm khoản trả và lập bảng trả nợ.
:::

::: exercise exr:gsm-factor-numbers {level=2}
(a) Dùng @prop:gsm-factor để chứng tỏ rằng 3, 7, 15 và 63 đều là ước của $2^{12} - 1$.

(b) Viết $2^{12} - 1$ dưới dạng tích các số nguyên tố.
:::

::: exercise exr:gsm-find-ratio {level=2}
Một tổng của cấp số nhân có ba số hạng, số hạng đầu 3 và tổng 39. Tìm hai công bội có thể có, và viết tổng ứng với mỗi công bội.
:::

::: exercise exr:gsm-from-sums {level=2}
Các tổng của một dãy số là $S_n = 4^n - 1$. Tìm $a_1$, công bội và $a_6$.
:::

::: exercise exr:gsm-divides {level=2}
Chứng tỏ rằng với mọi số tự nhiên $n \ge 1$: (a) 6 là ước của $7^n - 1$, (b) 7 là ước của $11^n - 4^n$, (c) 6 là ước của $5^n + 1$ khi $n$ lẻ.
:::

::: exercise exr:gsm-pension {level=2}
Kenji muốn nhận 1500 ở cuối mỗi tháng trong 20 năm sau khi nghỉ hưu. Tiền được hưởng lãi 0,3 % một tháng.

(a) Khi nghỉ hưu, anh phải có bao nhiêu tiền?

(b) Anh tiết kiệm cho số tiền này ở cuối mỗi tháng trong 35 năm, với lãi suất 0,4 % một tháng. Mỗi tháng anh phải tiết kiệm bao nhiêu?
:::

::: exercise exr:gsm-how-long-loan {level=2}
Một khoản vay 12 000 với lãi suất 0,5 % một tháng được trả lại bằng 400 mỗi tháng. Cần bao nhiêu khoản trả? Cần bao nhiêu khoản nếu trả 250 mỗi tháng? Vì sao một khoản trả lớn gấp 1,6 lần lại không rút ngắn thời gian xuống còn $\frac{1}{1.6}$ thời gian cũ?
:::

::: exercise exr:gsm-phone {level=2}
Một chiếc điện thoại giá 900 nếu trả ngay, hoặc 40 ở cuối mỗi tháng trong 24 tháng. Với lãi suất 1 % một tháng, lời mời nào rẻ hơn? Tổng các khoản trả hằng tháng là bao nhiêu, và vì sao đó là con số sai để so sánh?
:::

::: exercise exr:gsm-perfect {level=3}
Một số tự nhiên là số hoàn hảo khi nó bằng tổng các ước nhỏ hơn nó, như $6 = 1 + 2 + 3$. Trong Quyển IX của bộ *Cơ sở*, Euclid đã chứng minh rằng nếu $p = 2^n - 1$ là số nguyên tố thì $2^{n-1}p$ là số hoàn hảo [@heath1908, vol. 2, p. 421]. Hãy chứng minh điều này bằng @thm:gsm-sum.
:::

::: exercise exr:gsm-weighted-sum {level=3}
Cho $x \ne 1$. Tìm một công thức ngắn gọn cho $T = 1 + 2x + 3x^2 + \dots + nx^{n-1}$. Kiểm tra nó với $x = 2$ và $n = 3$.
:::

::: exercise exr:gsm-bound {level=3}
Chứng tỏ rằng giá trị hiện tại của $n$ khoản $P$ với lãi suất $i > 0$ tăng theo $n$, nhưng luôn nhỏ hơn $\frac{P}{i}$ với mọi $n$. Tìm cận này với 1000 mỗi năm và lãi suất 5 %, và giải thích nó bằng một quỹ chỉ chi trả tiền lãi của nó.
:::

## Cùng trao đổi

1. Người chép sách của Bài toán 79 cộng nhà, mèo, chuột và hạt lại với nhau. Tổng của những thứ khác nhau có ích không? Trong đời sống hằng ngày, người ta cộng số lượng của những thứ khác nhau ở đâu?
2. Ana tiết kiệm trong 10 năm và Tom trong 30 năm, và cuối cùng họ có số tiền gần như nhau (@fig:gsm-early). Điều này nói gì về việc tiết kiệm sớm? Điều gì có thể ngăn người trẻ tiết kiệm sớm?
