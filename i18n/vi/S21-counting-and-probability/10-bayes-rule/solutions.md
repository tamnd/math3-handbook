---
title: "Lời giải"
source: content/S21-counting-and-probability/10-bayes-rule/solutions.md
source_hash: "2142ee95"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bay-test
1. Tỉ lệ dương tính giả là $1 - 0.9 = 0.1$, tức là 10%.
2. Trong 10 000 người, 500 người có bệnh: 400 người có kết quả dương tính và 100 người có kết quả âm tính. 9500 người còn lại khỏe mạnh: 950 người có kết quả dương tính và 8550 người có kết quả âm tính. Tổng cộng, 1350 kết quả dương tính và 8650 kết quả âm tính.
3. $P(I \mid T) = \frac{400}{1350} = \frac{8}{27} \approx 0.30$ và $P(I \mid T^{c}) = \frac{100}{8650} = \frac{2}{173} \approx 0.012$.
:::

::: answer chk:bay-rule
1. $P(B) = 0.7 \cdot 0.2 + 0.1 \cdot 0.8 = 0.22$, và $P(A \mid B) = \frac{0.14}{0.22} = \frac{7}{11}$.
2. $\frac{0.99 \cdot 0.01}{0.99 \cdot 0.01 + 0.01 \cdot 0.99} = \frac{1}{2}$. Ngay cả với xét nghiệm tốt này, một kết quả dương tính chỉ cho khả năng năm ăn năm thua.
3. Số hạng $0.05 \cdot 0.99 = 0.0495$ ở mẫu số, đường đi qua “khỏe mạnh” đến “dương tính”.
:::

::: answer chk:bay-causes
1. $P(\text{không bị lỗi}) = 1 - 0.021 = 0.979$, và đường đi qua nhà máy 3 có xác suất $0.2 \cdot 0.95 = 0.19$. Vậy đáp số là $\frac{0.19}{0.979} = \frac{190}{979} \approx 0.19$.
2. Mỗi hộp có xác suất $\frac{1}{3}$, và $P(\text{vàng} \mid \text{hộp } 1) = 1$, $P(\text{vàng} \mid \text{hộp } 2) = \frac{1}{2}$, $P(\text{vàng} \mid \text{hộp } 3) = 0$. Đồng xu kia là vàng đúng khi hộp là hộp 1, và $P(\text{hộp } 1 \mid \text{vàng}) = \frac{\frac{1}{3}}{\frac{1}{3} + \frac{1}{6}} = \frac{2}{3}$.
3. $P(H \mid C_1) = \frac{1}{3}$, $P(H \mid C_2) = P(H \mid C_3) = \frac{1}{2}$ và $P(H \mid C_4) = 0$. Mẫu số là $\frac{1}{4} \left( \frac{1}{3} + \frac{1}{2} + \frac{1}{2} \right) = \frac{1}{3}$. Vậy $P(C_1 \mid H) = \frac{1}{4}$ và $P(C_2 \mid H) = \frac{3}{8}$.
:::

::: answer chk:bay-update
1. Các tỉ số cược là 1 so với 4 và 9 so với 1. Tỉ số cược 3 so với 7 cho xác suất $\frac{3}{10}$.
2. Với một kết quả dương tính, $\frac{0.8}{0.1} = 8$. Với một kết quả âm tính, $\frac{0.2}{0.9} = \frac{2}{9}$.
3. Tỉ số cược trước là 5 so với 95, tức là $\frac{1}{19}$. Sau hai kết quả dương tính, nó là $\frac{1}{19} \cdot 8 \cdot 8 = \frac{64}{19}$, nên xác suất là $\frac{64}{83} \approx 0.77$.
:::

## Bài tập

::: solution exr:bay-table
Trong 10 000 người, 200 người có bệnh: 190 người dương tính và 10 người âm tính. Trong 9800 người khỏe mạnh, 980 người dương tính và 8820 người âm tính. Vậy $P(I \mid T) = \frac{190}{190 + 980} = \frac{19}{117} \approx 0.16$ và $P(I \mid T^{c}) = \frac{10}{10 + 8820} = \frac{1}{883} \approx 0.0011$.
:::

::: solution exr:bay-formula
$P(B) = 0.6 \cdot 0.3 + 0.2 \cdot 0.7 = 0.32$. $P(A \mid B) = \frac{0.18}{0.32} = \frac{9}{16}$. Ngoài ra $P(B^{c}) = 0.68$ và $P(B^{c} \mid A) \cdot P(A) = 0.4 \cdot 0.3 = 0.12$, nên $P(A \mid B^{c}) = \frac{0.12}{0.68} = \frac{3}{17}$.
:::

::: solution exr:bay-words
Độ nhạy là 85%, độ đặc hiệu là 92% và tỉ lệ nền là 0.3%. Khi đó
$$ P(I \mid T) = \frac{0.85 \cdot 0.003}{0.85 \cdot 0.003 + 0.08 \cdot 0.997} = \frac{0.00255}{0.08231} \approx 0.031. $$
Khoảng 3 trong 100 kết quả dương tính đến từ những người bị ung thư.
:::

::: solution exr:bay-odds-convert
$\frac{1}{2}$ cho 1 so với 1, $\frac{3}{4}$ cho 3 so với 1, và $0.01$ cho 1 so với 99. Tỉ số cược 1 so với 4 cho $\frac{1}{5}$, và 5 so với 2 cho $\frac{5}{7}$.
:::

::: solution exr:bay-bags
$P(\text{đỏ} \mid A) = \frac{3}{5}$ và $P(\text{đỏ} \mid B) = \frac{1}{5}$, mỗi túi có xác suất $\frac{1}{2}$. Vậy $P(A \mid \text{đỏ}) = \frac{\frac{3}{10}}{\frac{3}{10} + \frac{1}{10}} = \frac{3}{4}$.
:::

::: solution exr:bay-forecast
$\frac{0.9 \cdot 0.2}{0.9 \cdot 0.2 + 0.1 \cdot 0.8} = \frac{0.18}{0.26} = \frac{9}{13} \approx 0.69$.
:::

::: solution exr:bay-machines
Các đường đi đến “bị lỗi” là $0.25 \cdot 0.05 = 0.0125$, $0.35 \cdot 0.04 = 0.014$ và $0.40 \cdot 0.02 = 0.008$, với tổng $0.0345$. Vậy các xác suất là $\frac{125}{345} = \frac{25}{69} \approx 0.36$, $\frac{140}{345} = \frac{28}{69} \approx 0.41$ và $\frac{80}{345} = \frac{16}{69} \approx 0.23$.
:::

::: solution exr:bay-clinic
(a) 10 người, theo bảng của @ex:bay-table. (b) Trong 10 000 bệnh nhân, 3000 người có bệnh: 2700 người dương tính và 300 người âm tính. Trong 7000 bệnh nhân khỏe mạnh, 350 người dương tính và 6650 người âm tính. Vậy $P(I \mid T) = \frac{2700}{3050} = \frac{54}{61} \approx 0.89$ và $P(I \mid T^{c}) = \frac{300}{6950} = \frac{6}{139} \approx 0.043$. Ở phòng khám, một kết quả dương tính có ý nghĩa lớn hơn nhiều, và một kết quả âm tính có ý nghĩa nhỏ hơn.
:::

::: solution exr:bay-rare
$$ P(I \mid T) = \frac{0.99 \cdot 0.0001}{0.99 \cdot 0.0001 + 0.01 \cdot 0.9999} = \frac{99}{99 + 9999} = \frac{99}{10\,098} = \frac{1}{102}. $$
Nhân cả tử và mẫu với $10^6$ để được các số tự nhiên.
:::

::: solution exr:bay-taxi
Gọi $B$ là “chiếc taxi màu xanh dương” và $S$ là “nhân chứng nói xanh dương”. Khi đó $P(S \mid B) = 0.8$ và $P(S \mid B^{c}) = 0.2$. Vậy $P(B \mid S) = \frac{0.8 \cdot 0.15}{0.8 \cdot 0.15 + 0.2 \cdot 0.85} = \frac{0.12}{0.29} = \frac{12}{29} \approx 0.41$. Chiếc taxi có khả năng màu xanh lá cao hơn, mặc dù nhân chứng đúng trong 80% số lần.
:::

::: solution exr:bay-what-specificity
(a) $P(I \mid T) \ge \frac{1}{2}$ có nghĩa là đường đi qua “có bệnh” ít nhất bằng đường đi qua “khỏe mạnh”: $s \cdot 0.01 \ge 0.05 \cdot 0.99 = 0.0495$. Điều này cần $s \ge 4.95$, nhưng $s \le 1$. (b) Gọi $f$ là tỉ lệ dương tính giả. Ta cần $0.9 \cdot 0.01 \ge f \cdot 0.99$, nên $f \le \frac{0.009}{0.99} = \frac{1}{110}$. Độ đặc hiệu phải ít nhất là $\frac{109}{110} \approx 99.1\%$.
:::

::: solution exr:bay-plus-minus
Tỉ số cược trước là $\frac{1}{19}$. Các tỉ số khả năng là 8 cho một kết quả dương tính và $\frac{2}{9}$ cho một kết quả âm tính. Vậy tỉ số cược sau là $\frac{1}{19} \cdot 8 \cdot \frac{2}{9} = \frac{16}{171}$, và xác suất là $\frac{16}{187} \approx 0.086$.
:::

::: solution exr:bay-four-doors
Bạn thua khi đổi chỉ khi ô tô ở sau cửa 1, điều này có xác suất $\frac{1}{4}$. Trong mỗi trường hợp khác, người dẫn chương trình phải để ô tô ở sau cánh cửa đóng còn lại. Vậy việc đổi thắng với xác suất $\frac{3}{4}$. Với công thức Bayes: giả sử người dẫn chương trình để cửa 4 đóng. Khi đó $P(H \mid C_1) = \frac{1}{3}$, $P(H \mid C_4) = 1$ và $P(H \mid C_2) = P(H \mid C_3) = 0$, nên $P(C_4 \mid H) = \frac{\frac{1}{4}}{\frac{1}{12} + \frac{1}{4}} = \frac{3}{4}$.
:::

::: hint exr:bay-raise
Với (a), các tử số cộng lại bằng mẫu số. Với (b), chia đẳng thức của @thm:cnd-swap cho $P(A_j) \cdot P(B)$.
:::

::: solution exr:bay-raise
(a) $k$ đáp số có cùng mẫu số, và các tử số của chúng cộng lại bằng $P(B \mid A_1) P(A_1) + \dots + P(B \mid A_k) P(A_k)$, chính là mẫu số. Vậy tổng bằng 1. (b) Theo @thm:cnd-swap, $\frac{P(A_j \mid B)}{P(A_j)} = \frac{P(B \mid A_j)}{P(B)}$. Vế trái lớn hơn 1 đúng khi vế phải lớn hơn 1. Vậy bằng chứng $B$ làm một nguyên nhân có khả năng cao hơn đúng khi nguyên nhân đó làm $B$ có khả năng cao hơn mức trung bình của nó.
:::

::: hint exr:bay-order
Dùng @thm:bay-odds hai lần, và để ý rằng $L_1 L_2 = L_2 L_1$. Với cặp kết quả, dùng tính độc lập để viết $P(T_1 \cap T_2 \mid I) = P(T_1 \mid I) \cdot P(T_2 \mid I)$.
:::

::: solution exr:bay-order
Gọi $o$ là tỉ số cược trước. Theo thứ tự xét nghiệm 1 rồi xét nghiệm 2, @thm:bay-odds cho $L_1 o$ sau kết quả thứ nhất và $L_2 L_1 o$ sau kết quả thứ hai. Theo thứ tự kia, nó cho $L_1 L_2 o$. Hai số này bằng nhau, nên các xác suất bằng nhau. Với cặp kết quả, tính độc lập đối với những người có bệnh và đối với những người khỏe mạnh cho
$$ \frac{P(T_1 \cap T_2 \mid I)}{P(T_1 \cap T_2 \mid I^{c})} = \frac{P(T_1 \mid I) \, P(T_2 \mid I)}{P(T_1 \mid I^{c}) \, P(T_2 \mid I^{c})} = L_1 L_2. $$
:::

::: hint exr:bay-random-host
Nếu ô tô ở sau cửa 3 và anh ấy mở cửa 3, thì không có con dê nào sau cửa đó.
:::

::: solution exr:bay-random-host
Nếu ô tô ở sau cửa 1, anh ấy mở cửa 3 với xác suất $\frac{1}{2}$, và luôn có một con dê sau cửa đó: $P(G \mid C_1) = \frac{1}{2}$. Nếu ô tô ở sau cửa 2, anh ấy mở cửa 3 với xác suất $\frac{1}{2}$, và có một con dê sau cửa đó: $P(G \mid C_2) = \frac{1}{2}$. Nếu ô tô ở sau cửa 3, biến cố $G$ không thể xảy ra: $P(G \mid C_3) = 0$. Mẫu số là $\frac{1}{3} \left( \frac{1}{2} + \frac{1}{2} + 0 \right) = \frac{1}{3}$, nên $P(C_1 \mid G) = P(C_2 \mid G) = \frac{\frac{1}{6}}{\frac{1}{3}} = \frac{1}{2}$. Việc đổi không có lợi cũng không có hại.
:::

::: hint exr:bay-blood
Đếm số người có nhóm máu đó trong thành phố.
:::

::: solution exr:bay-blood
Người đã để lại vết máu có nhóm máu đó. Trong 199 999 người còn lại, khoảng $\frac{199\,999}{1000} \approx 200$ người cũng có nhóm máu đó. Người đàn ông được chọn chỉ vì ông có nhóm máu đó, nên ông giống như một người được chọn ngẫu nhiên từ khoảng 201 người có nhóm máu đó. Xác suất ông đã để lại vết máu là khoảng $\frac{1}{201}$, không phải $1 - \frac{1}{1000}$.
:::

::: hint exr:bay-many-tests
Mỗi kết quả dương tính nhân tỉ số cược với 18. Với (b), tỉ số cược $L^n o$ tăng không giới hạn, và xác suất là $\frac{\text{tỉ số cược}}{1 + \text{tỉ số cược}}$.
:::

::: solution exr:bay-many-tests
(a) Tỉ số cược trước là $\frac{1}{99}$, và xác suất ít nhất là 0.999 khi tỉ số cược ít nhất là 999. Sau $n$ kết quả dương tính, tỉ số cược là $\frac{18^n}{99}$. Với $n = 3$, số này là $\frac{5832}{99} \approx 59$, quá nhỏ. Với $n = 4$, nó là $\frac{104\,976}{99} \approx 1060$, đủ lớn. Vậy cần 4 kết quả dương tính, và khi đó xác suất là khoảng 0.9991.

(b) Gọi $o > 0$ là tỉ số cược trước. Sau $n$ kết quả dương tính, tỉ số cược là $L^n o$, và xác suất là $p_n = \frac{L^n o}{1 + L^n o} = 1 - \frac{1}{1 + L^n o}$. Vì $L > 1$, $L^n$ tăng không giới hạn, nên $\frac{1}{1 + L^n o}$ dần tới 0 và $p_n$ dần tới 1.

(c) Gọi $L_{+}$ và $L_{-}$ là các tỉ số khả năng của một kết quả dương tính và một kết quả âm tính, và $o$ là tỉ số cược trước. Theo @thm:bay-odds cho lần lượt từng kết quả, tỉ số cược sau là $o \cdot L_{+}^{k} \cdot L_{-}^{m}$. Thứ tự của các kết quả không quan trọng.
:::
