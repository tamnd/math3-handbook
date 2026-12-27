---
title: "Những gì đã biết"
source: content/T4-elliptic-curves/11-congruent-numbers/06-cnum-known.md
source_hash: "57c2a07f"
translator: agent
reviewed_by: ""
---

Chương này có hai loại kết quả. Một số kết quả quyết định từng số riêng lẻ, bằng một điểm hoặc bằng một phép đếm. Số khác nói về cả những họ $n$. Mục này tập hợp loại thứ hai, và ghi rõ đâu là định lý, đâu là kết quả phụ thuộc vào một giả thuyết.

## Dự đoán cho 5, 6 và 7

Cho $n \equiv 5, 6$ hoặc $7 \pmod 8$. Nếu $n = mk^2$ với $m$ không có ước chính phương thì $k$ lẻ, vì $n \not\equiv 0, 4 \pmod 8$. Vậy $k^2 \equiv 1 \pmod 8$ và $m \equiv n \pmod 8$. Theo @thm:cnum-parity, số gốc của $E_m$ bằng $-1$. Khi đó phương trình hàm của hàm L buộc $L(E_m, s)$ triệt tiêu tại $s = 1$ với cấp lẻ. Giả thuyết Birch và Swinnerton-Dyer nói rằng hạng bằng cấp này, nên nó dự đoán hạng ít nhất là 1.

::: remark rem:cnum-five-six-seven (Giả thuyết cho 5, 6 và 7)
Giả thuyết: mọi số nguyên $n \geq 1$ với $n \equiv 5, 6$ hoặc $7 \pmod 8$ đều là số đồng dư.
:::

Đây là một hệ quả của giả thuyết Birch và Swinnerton-Dyer, theo lập luận trên. Nó không cần toàn bộ giả thuyết: mệnh đề về tính chẵn lẻ, rằng hạng và cấp triệt tiêu có cùng tính chẵn lẻ, là đủ. Phần 3 của @thm:cnum-parity chứng minh tính chẵn lẻ của hạng khi Ш hữu hạn. Vậy giả thuyết này cũng suy ra từ tính hữu hạn của Ш$(E_n)$ với các $n$ đó. Hai bản thảo của OpenAI, cùng đề ngày 19 tháng 12 năm 2026, đưa ra các tuyên bố về những mệnh đề này. Một bản tuyên bố rằng hạng và hạng giải tích bằng nhau với mọi đường cong eliptic trên $\mathbb{Q}$ [@openai2026dc]. Bản kia tuyên bố rằng Ш hữu hạn với mọi đường cong eliptic trên một trường số [@openai2026dd]. Vào lúc viết sách, cả hai bản đều chưa được bình duyệt, và chương này không dùng đến chúng.

@fig:cnum-table cho thấy dữ liệu đến 100. Mọi số trong các hàng 5, 6 và 7 đều là số đồng dư, tổng cộng 36 số. Trong các hàng 1, 2 và 3 chỉ có 41, 65 và 34. Các hàng 0 và 4 chứa các số $4m$ và $8m$, là số đồng dư đúng khi $m$ hoặc $2m$ là số đồng dư, theo phép rút gọn của @sec:cnum-problem.

::: figure fig:cnum-table {fig=t4-cnum-table width=0.95}
Các số từ 1 đến 100 xếp thành tám hàng theo số dư của chúng theo môđun 8, với 50 số đồng dư được tô màu. Các hàng 5, 6 và 7 đầy đủ, mỗi hàng 12 số. Hàng 1 có 41 và 65, hàng 2 có 34, và hàng 3 không có số nào. Các hàng 0 và 4 có 5 và 6 số.
:::

## Các số nguyên tố của Heegner

Với các $n$ nhỏ nhất trong các lớp này, giả thuyết là một định lý.

::: proposition prop:cnum-heegner (Heegner và Monsky, chỉ phát biểu)
Cho $p$ là một số nguyên tố lẻ.

1. Nếu $p \equiv 5$ hoặc $7 \pmod 8$ thì $p$ là một số đồng dư.
2. Nếu $p \equiv 3 \pmod 4$ thì $2p$ là một số đồng dư.
:::

Đây là các $n$ có một ước nguyên tố lẻ trong các lớp 5, 6 và 7, vì $2p \equiv 6 \pmod 8$ đúng khi $p \equiv 3 \pmod 4$. Heegner chứng minh một số trường hợp này vào năm 1952 [@heegner1952], và Birch cùng Stephens mở rộng chúng. Monsky hoàn tất chứng minh [@tian2014, Remark 1.2].

Ta không chứng minh mệnh đề này, nhưng đây là ý tưởng. Đường cong $E_n$ là ảnh của một đường cong modula qua một ánh xạ xác định trên $\mathbb{Q}$. Các điểm đặc biệt của đường cong modula, có phép nhân phức bởi một vành bậc hai ảo, được ánh xạ tới các điểm của $E_n$ trên một trường số lớn hơn. Lấy vết của một điểm như vậy xuống $\mathbb{Q}$ cho một điểm hữu tỉ, gọi là một điểm Heegner. Phần khó là chỉ ra rằng nó không phải một trong các điểm $O$, $(0, 0)$, $(\pm n, 0)$. Khi đó theo @thm:cnum-torsion nó là một điểm có cấp vô hạn, và $n$ là số đồng dư.

Phương pháp này cho một điểm, nhưng không phải một điểm nhỏ. Với $n = 157$, tam giác của @sec:cnum-torsion có cạnh huyền với 48 chữ số ở tử số. Với các số nguyên tố $53 \equiv 5$ và $79 \equiv 7 \pmod 8$, @alg:cnum-search với $H = 200$ không tìm được điểm nào. Cả hai đều là số đồng dư theo @prop:cnum-heegner, và các tam giác tồn tại nhưng lớn hơn. Vậy mệnh đề nói được nhiều hơn những gì một phép tìm kiếm đến một độ cao cố định có thể thấy.

Với các số nguyên tố $p \equiv 1 \pmod 8$, cả hai trường hợp đều xảy ra: 17 không là số đồng dư còn 41 thì có. Ba số đồng dư dưới 100 trong các lớp 1, 2 và 3 có các điểm nhỏ, mà @alg:cnum-search tìm ra ngay:

| $n$ | $n \bmod 8$ | Điểm của $E_n$ | Tam giác |
| --- | --- | --- | --- |
| 34 | 2 | $(-2, 48)$ | $24$, $17/6$, $145/6$ |
| 41 | 1 | $(-9, 120)$ | $40/3$, $123/20$, $881/60$ |
| 65 | 1 | $(-260/9, 8450/27)$ | $65/6$, $12$, $97/6$ |

Với các $n$ này, số gốc bằng $+1$, nên hạng chẵn nếu Ш hữu hạn, và khi đó hạng ít nhất là 2. Khi đó mỗi đường cong có một điểm độc lập thứ hai, mà bảng không cho thấy.

## Định lý của Tian

Năm 2014, Tian chứng minh giả thuyết cho vô số $n$ với số ước nguyên tố tùy ý.

::: proposition prop:cnum-tian (Tian, chỉ phát biểu)
Với mọi số nguyên $k \geq 0$ và mỗi lớp thặng dư 5, 6 và 7 theo môđun 8, có vô số số đồng dư không có ước chính phương trong lớp đó có đúng $k + 1$ ước nguyên tố lẻ.
:::

Đây là [@tian2014, Theorem 1.1]. Trường hợp $k = 0$ là @prop:cnum-heegner, và trường hợp $k = 1$ thuộc về Monsky và Gross. Chứng minh của Tian cũng dùng các điểm Heegner. Nó dựng các điểm này cho các tích các số nguyên tố và chỉ ra bằng quy nạp theo $k$ rằng chúng có cấp vô hạn. Nó không chứng minh giả thuyết cho mọi $n$: định lý cho vô số $n$ trong mỗi lớp, chứ không phải tất cả.

## Các số không là số đồng dư

Với $n \equiv 1, 2, 3 \pmod 8$, số gốc bằng $+1$, và hạng chẵn nếu Ш hữu hạn. Khi đó $n$ là số đồng dư đúng khi hạng ít nhất là 2. Giả thuyết Goldfeld dự đoán rằng $L(E_n, 1) \neq 0$ với một tập có mật độ 1 trong các số $n \equiv 1, 2, 3 \pmod 8$ không có ước chính phương. Khi đó hạng bằng 0 theo định lý của Coates và Wiles, nên các $n$ này không là số đồng dư. Smith chứng minh trực tiếp khẳng định về số đồng dư. Với một tập có mật độ 1, các nhóm Selmer ứng với các lũy thừa của 2 buộc hạng bằng 0 [@smith2026, Theorem 1.2; @burungaletian2026, Theorem 3.3]. Chứng minh của ông được hoàn tất trong một bài báo thứ hai [@smith2026b]. Từ định lý của Smith, năm 2026 Burungale và Tian chứng minh rằng $L(E_n, 1) \neq 0$ với một tập có mật độ 1 [@burungaletian2026, Theorem 1.2]. Một tập có mật độ 1 vẫn có thể bỏ sót vô số $n$, nên các định lý này không quyết định được một $n$ cho trước.

Một bản thảo của OpenAI, đề ngày 7 tháng 10 năm 2026, tuyên bố rằng với mọi đường cong eliptic trên $\mathbb{Q}$, trong các dạng xoắn bậc hai của nó, hạng giải tích 0 và 1 đều có mật độ $\frac12$ [@openai2026p]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó.

Một kết quả cũ hơn và yếu hơn có chứng minh ngắn từ một giá trị trung bình. Heath-Brown nghiên cứu hạng Selmer $s$ của Chương 5 theo trung bình trên các $n$ không có ước chính phương [@heathbrown1993; @heathbrown1994]. Ông chứng minh rằng trung bình của $2^s$ trên các $n \leq X$ không có ước chính phương với $n \equiv 1 \pmod 8$ dần tới 3 khi $X$ tăng, và điều tương tự với $n \equiv 3 \pmod 8$. Ta trích dẫn kết quả này.

::: proposition prop:cnum-third (Một phần ba không là số đồng dư)
Cho $\varepsilon > 0$. Với mọi $X$ đủ lớn, ít nhất một tỉ lệ $1/3 - \varepsilon$ các số lẻ $n \leq X$ không có ước chính phương với $n \equiv 1 \pmod 8$ không là số đồng dư. Điều tương tự đúng với $n \equiv 3 \pmod 8$.
:::

::: proof
Cố định lớp, 1 hoặc 3, và gọi $f$ là tỉ lệ các $n \leq X$ trong lớp đó có $s = 0$. Theo phần 2 của @thm:cnum-parity, $s$ chẵn. Vậy $2^s = 1$ khi $s = 0$, và $2^s \geq 4$ trong các trường hợp khác. Khi đó trung bình của $2^s$ ít nhất là $f + 4(1 - f) = 4 - 3f$. Theo định lý của Heath-Brown, nó không vượt quá $3 + 3\varepsilon$ với $X$ lớn, nên $f \geq 1/3 - \varepsilon$. Với $s = 0$, hạng bằng 0 theo cận $r \leq s$ của @sec:tdsc-selmer, nên $n$ không là số đồng dư theo @thm:cnum-congruent-rank.
:::

Dữ liệu dưới 1000 còn đi xa hơn. Trong 199 số lẻ $n < 1000$ không có ước chính phương với $n \equiv 1$ hoặc $3 \pmod 8$, chỉ 34 số qua được phép thử của Tunnell, và 165 số còn lại không là số đồng dư theo @thm:cnum-tunnell. Bảng sau tóm tắt tình trạng của một $n$ không có ước chính phương theo lớp của nó.

| $n \bmod 8$ | Số gốc | Đã chứng minh | Dự đoán |
| --- | --- | --- | --- |
| 1, 2, 3 | $+1$ | không là số đồng dư với một tập các $n$ có mật độ 1; không là số đồng dư khi tiêu chuẩn Tunnell không thỏa (@thm:cnum-tunnell); là số đồng dư khi tìm được một điểm | là số đồng dư đúng khi tiêu chuẩn thỏa |
| 5, 6, 7 | $-1$ | là số đồng dư với $p$ và $2p$ (@prop:cnum-heegner) và với các họ của Tian (@prop:cnum-tian); là số đồng dư khi tìm được một điểm | luôn là số đồng dư |

@fig:cnum-history sắp xếp các kết quả của chương này theo thứ tự thời gian.

::: figure fig:cnum-history {fig=t4-cnum-history width=0.95}
Một trục thời gian của bài toán số đồng dư, với các sự kiện cách đều nhau. Nó đi từ cấp số các số chính phương của Fibonacci cho 5 (1225) và chứng minh của Fermat cho 1 (in năm 1670) tới các số nguyên tố của Heegner (1952). Tiếp theo là tiêu chuẩn của Tunnell (1983), việc Monsky hoàn tất các trường hợp số nguyên tố (1990), các trung bình của Heath-Brown (1993 và 1994), và định lý của Tian (2014).
:::

::: check chk:cnum-known
1. 101 có là số đồng dư không? Còn 38 thì sao?
2. Phần nào của lập luận cho @rem:cnum-five-six-seven chưa được chứng minh?
3. Số 41 là số đồng dư và $41 \equiv 1 \pmod 8$. Điều đó nói gì về hạng của $E_{41}$, nếu Ш$(E_{41})$ hữu hạn?
:::
