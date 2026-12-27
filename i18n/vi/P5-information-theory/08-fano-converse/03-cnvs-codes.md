---
title: "Các mã và sai số của chúng"
source: content/P5-information-theory/08-fano-converse/03-cnvs-codes.md
source_hash: "a7f40aff"
translator: agent
reviewed_by: ""
---

Để chứng minh rằng không mã nào làm được một việc nào đó, ta phải nói rõ mã là gì. Định nghĩa không được bỏ sót bất cứ điều gì mà một kỹ sư khéo léo có thể thử.

::: definition def:cnvs-code (Mã cho kênh) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh từ $\mathcal{X}$ đến $\mathcal{Y}$, và cho $n, M \ge 1$. Một **mã cho kênh** loại $(n, M)$ có hai phần.

1. *Bộ mã hóa* gán cho mỗi thông điệp $m \in \{1, \ldots, M\}$ một từ $x^n(m) \in \mathcal{X}^n$, gọi là *từ mã* của thông điệp đó.
2. *Bộ giải mã* là một hàm $g$ từ $\mathcal{Y}^n$ đến $\{0, 1, \ldots, M\}$. Giá trị 0 có nghĩa là “tôi không quyết định được”.

*Tốc độ* của mã là $R = \frac1n \log M$ bit trên mỗi lần dùng kênh. Gọi $D_m$ là tập các từ đầu ra $y^n$ có $g(y^n) = m$. *Sai số* của thông điệp $m$ là
$$ \lambda_m = 1 - W^n(D_m \mid x^n(m)) = \sum_{y^n \notin D_m} W^n(y^n \mid x^n(m)) . $$ {#eq:cnvs-lambda}
*Sai số trung bình* là $\frac1M \sum_m \lambda_m$, và **sai số lớn nhất của mã** là $\max_m \lambda_m$.
:::

Một thông điệp có 600 bit là một trong $M = 2^{600}$ thông điệp, nên một mã với $n = 1000$ có tốc độ 0.6. Sai số trung bình là xác suất để một khối bị sai nếu mọi thông điệp có xác suất như nhau. Sai số này không vượt quá sai số lớn nhất. Vậy một cận dưới cho sai số trung bình là phát biểu mạnh hơn, và ta chứng minh các cận của mình cho sai số trung bình.

Các tập $D_1, \ldots, D_M$ rời nhau, vì bộ giải mã cho đúng một câu trả lời với mỗi từ. Sự kiện nhỏ này là trọng tâm của @sec:cnvs-strong-converse. Hai thông điệp có thể có cùng một từ mã, nhưng khi đó hai sai số của chúng có tổng ít nhất bằng 1.

::: example ex:cnvs-small-codes (Ba mã nhỏ)
Lấy kênh nhị phân đối xứng với nhiễu 0.1.

1. *Ba bản sao.* Lấy $n = 3$, $M = 2$, với các từ 000 và 111, và quyết định theo đa số. Tốc độ là $\frac13$. Cả hai sai số đều là $3 \cdot 0.1^2 \cdot 0.9 + 0.1^3 = 0.028$.
2. *Năm bản sao.* Tốc độ là $\frac15$, và cả hai sai số đều là 0.00856.
3. *Hai phép kiểm tra.* Lấy $n = 5$ và $M = 8$. Thông điệp là $(a, b, c)$ gồm ba bit, và từ mã là $(a, b, c, a + b, a + c)$ theo modulo 2. Tốc độ là $\frac35$. Bộ giải mã nhìn vào hai phép kiểm tra. Nếu cả hai đều thỏa mãn, bộ giải mã không thay đổi gì. Nếu cả hai đều không thỏa mãn, bộ giải mã đảo bit $a$. Nếu chỉ phép thứ nhất không thỏa mãn, bộ giải mã đảo bit $b$, và nếu chỉ phép thứ hai không thỏa mãn, bộ giải mã đảo bit $c$.

Bộ giải mã thứ ba đúng nếu không có bit nào sai, hoặc nếu có đúng một trong ba bit đầu bị sai và không có bit nào khác bị sai. Trong mọi trường hợp khác, bộ giải mã này cho một thông điệp sai. Vậy mỗi thông điệp có sai số
$$ 1 - \big( 0.9^5 + 3 \cdot 0.1 \cdot 0.9^4 \big) = 1 - 0.787 = 0.213 . $$
Khi không có phép kiểm tra nào, cả ba bit đều đúng với xác suất $0.9^3 = 0.729$. Các phép kiểm tra giúp được một chút, và cái giá là một tốc độ nhỏ hơn.
:::

## Bộ giải mã tốt nhất

Bộ mã hóa được cố định, và mọi thông điệp có xác suất như nhau. Bộ giải mã nào có sai số trung bình nhỏ nhất? Hãy nhìn vào một từ đầu ra. Bộ giải mã nên chọn một thông điệp làm cho từ này có xác suất lớn nhất.

::: proposition prop:cnvs-ml (Bộ giải mã tốt nhất) {lean="none: chưa có trong Mathlib"}
Cố định các từ mã $x^n(1), \ldots, x^n(M)$. Mỗi bộ giải mã có xác suất thành công trung bình không vượt quá
$$ \frac1M \sum_{y^n \in \mathcal{Y}^n} \max_{1 \le m \le M} W^n(y^n \mid x^n(m)) . $$ {#eq:cnvs-ml}
Dấu bằng xảy ra khi và chỉ khi $g(y^n)$ là một thông điệp có $W^n(y^n \mid x^n(m))$ lớn nhất, với mỗi từ $y^n$ mà giá trị lớn nhất này dương. Một bộ giải mã dùng thêm sự ngẫu nhiên cũng có cùng cận trên đó.
:::

::: proof
Giả sử bộ giải mã trả lời $m$ với xác suất $\rho(m \mid y^n)$. Với một bộ giải mã không dùng sự ngẫu nhiên, xác suất này là 1 khi $m = g(y^n)$ và là 0 trong trường hợp ngược lại. Xác suất thành công trung bình là
$$ \frac1M \sum_{m=1}^M \sum_{y^n} W^n(y^n \mid x^n(m)) \, \rho(m \mid y^n) = \frac1M \sum_{y^n} \sum_{m=1}^M \rho(m \mid y^n) \, W^n(y^n \mid x^n(m)) . $$
Với $y^n$ cố định, các trọng số $\rho(m \mid y^n)$ không âm và có tổng không vượt quá 1. Vậy tổng bên trong không vượt quá giá trị lớn nhất của $W^n(y^n \mid x^n(m))$. Nếu giá trị này dương, thì để có dấu bằng, toàn bộ trọng số 1 phải đặt trên các thông điệp đạt giá trị đó. Nếu giá trị này bằng 0, thì câu trả lời không quan trọng.
:::

Một bộ giải mã như vậy được gọi là bộ giải mã *hợp lý cực đại*. Với kênh nhị phân đối xứng có nhiễu $0 < \varepsilon < \frac12$, xác suất $\varepsilon^t (1 - \varepsilon)^{n - t}$ giảm theo số $t$ các bit bị thay đổi. Vậy bộ giải mã tốt nhất chọn một từ mã có [[hamming-distance|khoảng cách Hamming]] nhỏ nhất đến đầu ra. Cả ba bộ giải mã của @ex:cnvs-small-codes đều làm như vậy. Đối với mã có hai phép kiểm tra, mỗi từ trong 32 từ đầu ra là một từ mã hoặc khác một từ mã tại đúng một bit.

Với $n$ lớn, mệnh đề này mô tả một mục tiêu chứ không phải một chương trình. Một mã với $n = 1000$ và tốc độ 0.5 có $2^{500}$ từ mã, và không ai có thể so sánh hết các từ mã đó. Các cận dưới của chương này đúng với bộ giải mã tốt nhất, nên chúng đúng với mỗi bộ giải mã đủ nhanh để có thể chế tạo được.

## Các tốc độ đạt được

Một mã có độ dài cố định trên một kênh có nhiễu thường có một sai số nào đó. Vì vậy ta đòi hỏi một dãy mã có sai số dần tới 0 trong khi tốc độ không giảm xuống.

::: definition def:cnvs-achievable (Tốc độ đạt được) {lean="none: chưa có trong Mathlib"}
Một số $R \ge 0$ là một **tốc độ đạt được** của kênh $W$ nếu với mỗi $n \ge 1$ có một mã $(n, M_n)$ với $M_n \ge 2^{nR}$ sao cho các sai số lớn nhất của các mã này dần tới 0 khi $n \to \infty$.
:::

Định nghĩa đòi hỏi về sai số lớn nhất, nên cuối cùng mọi thông điệp đều an toàn. @exr:cnvs-average-maximal chỉ ra rằng sai số trung bình sẽ cho cùng các tốc độ, sai khác nhiều nhất ở điểm biên. Nếu $R$ đạt được, thì mỗi tốc độ nhỏ hơn cũng đạt được, với cùng các mã đó.

Tốc độ 0 luôn đạt được, với một thông điệp. Phép lặp không cho nhiều hơn: đối với một kênh nhị phân đối xứng, sai số của các mã gồm $n$ bản sao dần tới 0 khi $\varepsilon < \frac12$, nhưng các tốc độ $\frac1n$ của chúng cũng dần tới 0. Một máy chữ in ra chữ cái của phím hoặc chữ cái tiếp theo có tốc độ đạt được $\log 13$, với $n$ chữ cái từ 13 phím an toàn và hoàn toàn không có sai số (@sec:cpty-opening).

Những tốc độ nào đạt được đối với kênh có nhiễu 0.1? Mục tiếp theo chỉ ra rằng không có tốc độ nào lớn hơn 0.531 đạt được. Chương 9 chỉ ra rằng mọi tốc độ nhỏ hơn 0.531 đều đạt được.

::: check chk:cnvs-codes
1. Một mã có tốc độ $\frac12$ và độ dài 20. Mã này có bao nhiêu thông điệp?
2. Với mã có hai phép kiểm tra, từ 11111 đến nơi. Bộ giải mã nói gì?
3. Một mã có sai số trung bình 0.01 và $M = 100$ thông điệp. Sai số lớn nhất có thể lớn đến đâu?
4. Bây giờ bộ giải mã của mã có hai phép kiểm tra được phép trả lời 0 nếu một phép kiểm tra không thỏa mãn. Khi đó xác suất sai của bộ giải mã là bao nhiêu, và xác suất cho một thông điệp sai là bao nhiêu?
:::
