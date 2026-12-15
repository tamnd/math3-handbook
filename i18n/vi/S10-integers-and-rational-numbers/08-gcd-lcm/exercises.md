---
title: "Bài tập"
source: content/S10-integers-and-rational-numbers/08-gcd-lcm/exercises.md
source_hash: "e5d19920"
translator: agent
reviewed_by: ""
---

::: exercise exr:gcl-lists {level=1}
Liệt kê các ước chung, và tìm ước chung lớn nhất.

1. 16 và 24.
2. 20 và 45.
3. 14 và 15.
:::

::: exercise exr:gcl-coprime {level=1}
Những cặp số nào nguyên tố cùng nhau?

1. 9 và 16.
2. 12 và 27.
3. 17 và 51.
4. 25 và 36.
:::

::: exercise exr:gcl-simplify {level=1}
Rút gọn mỗi phân số về dạng tối giản.

1. $\tfrac{18}{24}$.
2. $\tfrac{35}{49}$.
3. $\tfrac{48}{72}$.
:::

::: exercise exr:gcl-multiples {level=1}
Tìm bội chung nhỏ nhất.

1. 3 và 5.
2. 6 và 9.
3. 10 và 15.
4. 8 và 16.
:::

::: exercise exr:gcl-add {level=1}
Dùng mẫu số chung nhỏ nhất.

1. $\tfrac{1}{6} + \tfrac{3}{8}$.
2. $\tfrac{5}{6} - \tfrac{3}{10}$.
:::

::: exercise exr:gcl-primes {level=1}
Cho $a = 2^3 \times 3 \times 5^2$ và $b = 2^2 \times 3^3 \times 5$. Tìm $\gcd(a, b)$ và $\operatorname{lcm}(a, b)$, dưới dạng tích các số nguyên tố và dưới dạng số.
:::

::: exercise exr:gcl-subtract {level=1}
Dùng phép trừ, như trong @prop:gcl-subtract, để tìm $\gcd(56, 21)$.
:::

::: exercise exr:gcl-tiles {level=2}
Một nền nhà có kích thước 360 cm nhân 504 cm. Nó được lát bằng các viên gạch vuông bằng nhau, không phải cắt. Tìm cạnh của viên gạch lớn nhất có thể, và số viên gạch loại này.
:::

::: exercise exr:gcl-bags {level=2}
Ana có 48 bút chì và 60 cục tẩy. Bạn ấy cho tất cả vào các túi, sao cho mọi túi có các đồ vật giống nhau. Bạn ấy có thể làm được nhiều nhất bao nhiêu túi? Mỗi túi có gì?
:::

::: exercise exr:gcl-gears {level=2}
Hai bánh răng ăn khớp với nhau. Một bánh có 12 răng và bánh kia có 18 răng. Mỗi bánh có một dấu trên một răng, và bây giờ hai dấu chạm nhau. Mỗi bánh phải quay bao nhiêu vòng thì hai dấu lại chạm nhau?
:::

::: exercise exr:gcl-lights {level=2}
Ba đèn nháy sáng cứ 6, 8 và 10 giây một lần. Bây giờ chúng cùng nháy sáng. Sau bao nhiêu giây thì chúng lại cùng nháy sáng lần tiếp theo?
:::

::: exercise exr:gcl-product {level=2}
Ước chung lớn nhất của $a$ và $b$ là 6, và bội chung nhỏ nhất của chúng là 180. Một số là 36. Tìm số kia, và kiểm tra câu trả lời của bạn.
:::

::: exercise exr:gcl-euclid {level=2}
Dùng phương pháp của Euclid với số dư.

1. $\gcd(1001, 165)$.
2. $\gcd(299, 247)$.
:::

::: exercise exr:gcl-hard-fraction {level=2}
Rút gọn $\tfrac{323}{391}$ về dạng tối giản. Dùng phương pháp của Euclid để tìm ước chung lớn nhất.
:::

::: exercise exr:gcl-true-false {level=2}
Đúng hay sai? Hãy đưa ra một lý do hoặc một ví dụ.

1. $\gcd(a, b)$ không bao giờ lớn hơn số nhỏ hơn trong $a$ và $b$.
2. $\operatorname{lcm}(a, b)$ luôn bằng $a \times b$.
3. Nếu $a$ và $b$ đều là số chẵn, thì chúng không nguyên tố cùng nhau.
4. Hai số nguyên tố luôn nguyên tố cùng nhau.
:::

::: exercise exr:gcl-consecutive {level=2}
Dùng @prop:gcl-subtract để chứng tỏ rằng hai số tự nhiên liên tiếp, chẳng hạn 20 và 21, luôn nguyên tố cùng nhau. $\operatorname{lcm}(20, 21)$ bằng bao nhiêu?
:::

::: exercise exr:gcl-errors {level=2}
Mỗi dòng có một lỗi. Hãy tìm lỗi đó, và sửa lại cho đúng.

1. $\gcd(12, 18) = 2^2 \times 3^2 = 36$.
2. $\operatorname{lcm}(4, 10) = 40$.
3. Phương pháp của Euclid cho $30 = 2 \times 12 + 6$ và $12 = 2 \times 6 + 0$, nên $\gcd(30, 12) = 0$.
:::

::: exercise exr:gcl-golden {level=3}
1. Dùng phương pháp của Euclid để cắt một hình chữ nhật 13 nhân 8 thành các hình vuông, như trong @fig:gcl-squares. Liệt kê cạnh của các hình vuông.
2. Giải thích vì sao cạnh của hình vuông cuối cùng là $\gcd(13, 8)$.
3. Cắt một hình chữ nhật 21 nhân 13 theo cùng cách đó. Bạn nhận thấy điều gì về cạnh của các hình vuông?
:::

::: exercise exr:gcl-three {level=3}
Với ba số, $\gcd(a, b, c)$ là số lớn nhất chia hết cả ba số, và $\operatorname{lcm}(a, b, c)$ là số nhỏ nhất lớn hơn 0 mà cả ba số đều chia hết. Có phải $\gcd(a, b, c) \times \operatorname{lcm}(a, b, c) = a \times b \times c$ không? Hãy thử với 2, 4 và 6, và giải thích bằng các số mũ.
:::

::: exercise exr:gcl-big-lcm {level=3}
Tìm $\operatorname{lcm}(391, 493)$ mà không liệt kê các bội và không tìm phân tích ra thừa số nguyên tố trước.
:::

## Cùng trao đổi

- Trong mỗi câu chuyện, hãy quyết định bạn cần một ước chung hay một bội chung: gạch lát nền, xe buýt cùng rời bến, các túi có đồ giống nhau, bánh răng. Câu hỏi nào giúp bạn quyết định?
- Bạn thích cách nào nhất để tìm $\gcd(a, b)$: các danh sách, thừa số nguyên tố hay phương pháp của Euclid? Cách nào nhanh nhất với các số lớn?
- Hãy giải thích cho một người bạn vì sao $\gcd(a, b) = \gcd(a - b, b)$, bằng hình chữ nhật của @fig:gcl-squares.
- Dự án nhỏ: tìm hai xe buýt, tàu hỏa hay đèn ở gần bạn đến theo những khoảng thời gian đều đặn. Tìm khi nào chúng đến cùng lúc, và kiểm tra bằng đồng hồ.
