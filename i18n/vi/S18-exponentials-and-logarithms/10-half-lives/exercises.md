---
title: "Bài tập"
source: content/S18-exponentials-and-logarithms/10-half-lives/exercises.md
source_hash: "61637aa2"
translator: agent
reviewed_by: ""
---

::: exercise exr:hlf-compute {level=1}
Tìm thời gian nhân đôi hoặc chu kỳ bán rã của mỗi mô hình, với $t$ tính bằng giờ.

1. $Q(t) = 4 \cdot 1.2^t$
2. $Q(t) = 1.07^t$
3. $Q(t) = 2 \cdot 3^t$
4. $Q(t) = 900 \cdot 0.95^t$
5. $Q(t) = 100 \cdot 0.5^{t/3}$
6. $Q(t) = 20\,e^{-0.1t}$
:::

::: exercise exr:hlf-table {level=1}
Một mẫu 640 g của một chất phóng xạ có chu kỳ bán rã 3 ngày. Lập bảng khối lượng sau 0, 3, 6, 9, 12 và 15 ngày. Sau bao nhiêu ngày thì còn lại ít hơn 1 g?
:::

::: exercise exr:hlf-forms {level=1}
Viết $Q(t) = 5 \cdot 1.26^t$ dưới dạng $a \cdot 2^{t/T}$, và $R(t) = 80 \cdot 0.8^t$ dưới dạng $a \left(\frac12\right)^{t/H}$.
:::

::: exercise exr:hlf-mental {level=1}
Dùng quy tắc 70 để ước lượng thời gian nhân đôi với 1 %; 3,5 %; 7 % và 35 % một năm. Tính các giá trị chính xác, và cho biết quy tắc tốt ở đâu.
:::

::: exercise exr:hlf-carbon-quick {level=1}
Không dùng máy tính, hãy tìm tuổi của các mẫu vật giữ lại $\frac12$, $\frac18$ và $\frac{1}{16}$ lượng cacbon-14 của chúng. Sau 11 460 năm còn lại tỉ lệ bao nhiêu?
:::

::: exercise exr:hlf-caffeine {level=1}
Dùng phần mở đầu của chương, với chu kỳ bán rã 5 giờ của cafein.

1. Khi nào còn lại 1 mg của tách cà phê thứ nhất?
2. Bạn uống tách cà phê thứ hai 100 mg lúc 13:00. Lúc 23:00 trong cơ thể bạn có bao nhiêu cafein?
:::

::: exercise exr:hlf-two-doses {level=2}
Một bệnh nhân có 120 mg thuốc trong máu 1 giờ sau một liều, và 45 mg sau 4 giờ. Giả sử sự suy giảm là theo hàm mũ. Tìm chu kỳ bán rã và lượng thuốc của liều tại thời điểm 0.
:::

::: exercise exr:hlf-factor-k {level=2}
Cho $T$ là thời gian nhân đôi của một mô hình. Chứng minh rằng thời gian để tăng theo hệ số $k > 1$ là $T \log_2 k$. Tìm thời gian để tăng gấp ba với 6 % một năm.
:::

::: exercise exr:hlf-transistors {level=2}
Bộ vi xử lý đầu tiên, năm 1971, có khoảng 2300 tranzito. Một con chip lớn năm 2021 có khoảng 57 000 triệu tranzito. Giả sử sự tăng trưởng là theo hàm mũ. Tìm thời gian nhân đôi.
:::

::: exercise exr:hlf-any-interval {level=2}
Một bệnh nhân uống một liều $D$ của một loại thuốc cứ mỗi $\tau$ giờ. Trong $\tau$ giờ lượng thuốc giảm còn phần $q = \left(\frac12\right)^{\tau/H}$, với $H$ là chu kỳ bán rã. Chứng minh rằng ngay sau liều thứ $n$ lượng thuốc là $D\,(1 + q + \cdots + q^{n-1}) = D \, \frac{1 - q^n}{1 - q}$, và nó luôn nhỏ hơn $\frac{D}{1 - q}$. Tìm mức này khi $D = 100$ mg, $H = 6$ giờ và $\tau = 8$ giờ.
:::

::: exercise exr:hlf-continuous {level=2}
Một quần thể tăng theo $P(t) = P_0 \, e^{0.02t}$, với $t$ tính bằng năm. Tìm chính xác thời gian nhân đôi của nó, và so sánh với quy tắc 70 cho 2 %.
:::

::: exercise exr:hlf-cloth {level=2}
Một mảnh vải giữ lại 92 % lượng cacbon-14 của vải lanh mới. Tìm tuổi của nó. Nếu phép đo có sai số 1 % theo chiều này hay chiều kia, thì tuổi thật nằm giữa những tuổi nào?
:::

::: exercise exr:hlf-fit {level=2}
Một đám vi khuẩn nuôi cấy có 1200, 1900, 3100, 4800, 7900 và 12 500 tế bào tại các giờ từ 0 đến 5. Vẽ các điểm $(t, \log N)$. Vẽ một đường xu hướng, tìm một mô hình $N(t) = a \cdot b^t$ và thời gian nhân đôi.
:::

::: exercise exr:hlf-half-from-slope {level=2}
Trên một đồ thị nửa lôgarit, đường thẳng của một đại lượng giảm đi qua các giá trị 800 tại $t = 2$ và 50 tại $t = 14$. Tìm chu kỳ bán rã mà không dùng công thức, bằng cách đếm số lần giảm một nửa. Rồi tìm mô hình.
:::

::: exercise exr:hlf-seventy-two {level=3}
Chứng minh rằng thời gian nhân đôi $T$ với $p$ % khác $\frac{72}{p}$ chưa đến $\ln 2$ khi $p \ge 4$. Với những $p$ nào thì ước lượng $\frac{69.3}{p} + 0.35$ nằm giữa hai cận của @thm:hlf-seventy-bounds?
:::

::: exercise exr:hlf-uranium {level=3}
Urani tự nhiên ngày nay có 0,72 nguyên tử urani-235 cho mỗi 100 nguyên tử urani-238. Chu kỳ bán rã của chúng là 704 triệu năm và 4470 triệu năm. Khi nào tỉ lệ này là 3 nguyên tử cho mỗi 100? (Vào thời đó, các lò phản ứng hạt nhân tự nhiên đã hoạt động trong đá ở Oklo, Gabon.)
:::

::: exercise exr:hlf-not-converse {level=3}
Các tế bào cùng phân chia vào một thời điểm, mỗi giờ một lần, vào các giờ tròn. Vậy số tế bào là $Q(t) = 2^n$ với $n \le t < n + 1$, $n$ là một số nguyên. Chứng tỏ rằng $Q(t + 1) = 2\,Q(t)$ với mọi số thực $t$, nhưng $Q$ không phải là một mô hình hàm mũ. Phần nào của @thm:hlf-doubling không đúng theo chiều ngược lại?
:::

## Cùng trao đổi

1. Một người bạn nói: “Chu kỳ bán rã là 8 ngày, nên sau 16 ngày mẫu vật là an toàn.” Điều gì sai, và bạn sẽ hỏi gì trước khi đồng ý rằng một mẫu vật là an toàn?
2. Phương pháp định tuổi bằng cacbon cần tỉ lệ cacbon-14 trong không khí của quá khứ. Các vòng gỗ của cây giúp ích như thế nào, và điều gì xảy ra với phương pháp này cho các mẫu vật từ sau năm 1950, khi các vụ thử vũ khí hạt nhân đưa cacbon-14 vào không khí?
3. Dự án: làm lại thí nghiệm xúc xắc của @ex:hlf-dice với đồng xu (bỏ ra các đồng xu ngửa) hoặc với những viên kẹo có in một chữ cái trên một mặt. Vẽ các số đếm của bạn trên giấy nửa lôgarit, tìm một đường thẳng khớp, và so sánh chu kỳ bán rã với lý thuyết.
