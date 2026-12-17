---
title: "Dữ liệu gần chuẩn"
source: content/S22-statistics/04-normal-curve/05-nor-data.md
source_hash: "8fcbdab3"
translator: agent
reviewed_by: ""
---

Một đường cong chuẩn là một mô hình. Một số phân phối bám sát nó, và một số khác hoàn toàn không theo nó. Trong mục này, ta so sánh đường cong chuẩn với một phân phối nhị thức, với một dãy giả định gần chuẩn, và với một dãy giả định không chuẩn.

## Số lần thành công

Cho $X$ là số lần ngửa trong 100 lần tung một đồng xu cân đối. Theo S21, $X$ có trung bình $np = 50$ và độ lệch chuẩn $\sqrt{np(1 - p)} = \sqrt{25} = 5$. Trong @fig:nor-opening, cột của mỗi số đếm $k$ đứng trên khoảng từ $k - \frac12$ đến $k + \frac12$, với chiều cao $P(X = k)$.

::: proposition prop:nor-bars (Xác suất là diện tích của các cột)
Cho $X$ nhận các giá trị nguyên, và vẽ trên mỗi $k$ một cột từ $k - \frac12$ đến $k + \frac12$ với chiều cao $P(X = k)$. Khi đó với các số tự nhiên $a \le b$, xác suất $P(a \le X \le b)$ là diện tích của các cột trên khoảng từ $a - \frac12$ đến $b + \frac12$.
:::

::: proof
Mỗi cột có độ rộng 1, nên diện tích của nó là chiều cao $P(X = k)$. Các cột trên khoảng từ $a - \frac12$ đến $b + \frac12$ đúng là các cột của $k = a, a + 1, \dots, b$, và chúng không chồng lên nhau. Các biến cố $X = k$ với các $k$ này loại trừ nhau, nên tổng xác suất của chúng là $P(a \le X \le b)$.
:::

Vậy để so sánh đường cong chuẩn với các cột, ta phải lấy diện tích từ $a - \frac12$ đến $b + \frac12$, chứ không phải từ $a$ đến $b$. Sự thay đổi một nửa đơn vị này là **hiệu chỉnh liên tục**.

::: example ex:nor-coin (Số lần ngửa trong 100 lần tung)
(a) Với $45 \le X \le 55$, ta lấy diện tích từ 44.5 đến 55.5 dưới đường cong chuẩn có trung bình 50 và độ lệch chuẩn 5. Hai đầu có $z = \pm\frac{5.5}{5} = \pm 1.1$, nên diện tích là $2\Phi(1.1) - 1 = 2 \times 0.8643 - 1 = 0.7286$. Giá trị nhị thức chính xác là 0.7287. Nếu không hiệu chỉnh, ta sẽ lấy $z = \pm 1$ và được 0.6827, sai lệch nhiều.

(b) Với $X \ge 60$, ta lấy diện tích bên phải 59.5, với $z = \frac{9.5}{5} = 1.9$. Diện tích này là $1 - \Phi(1.9) = 1 - 0.9713 = 0.0287$. Giá trị chính xác là 0.0284.
:::

::: remark rem:nor-de-moivre
Cơ sở cho những đáp số tốt này là định lý de Moivre và Laplace. Với một xác suất thành công cố định $p$ và một số phép thử $n$ lớn, các cột của phân phối nhị thức bám theo đường cong chuẩn có trung bình $np$ và độ lệch chuẩn $\sqrt{np(1 - p)}$. Đây là một trường hợp đặc biệt của định lý giới hạn trung tâm ở Chương 8, và cuốn sách này dùng nó mà không chứng minh. Một quy tắc kinh nghiệm thông dụng đòi hỏi ít nhất 10 lần thành công kỳ vọng và ít nhất 10 lần thất bại kỳ vọng, tức là $np \ge 10$ và $n(1 - p) \ge 10$ [@diez2019].
:::

::: pitfall pit:nor-small-p (Một thành công hiếm)
Với $n = 20$ và $p = 0.05$, số lần thành công kỳ vọng là $np = 1$, thấp hơn 10 rất nhiều. Phân phối bị lệch: $P(X = 0) = 0.3585$ và $P(X = 1) = 0.3774$, và các cột giảm dần về bên phải. Đường cong chuẩn có trung bình 1 và độ lệch chuẩn $\sqrt{0.95} \approx 0.975$ đặt diện tích $\Phi(-1.54) \approx 0.062$ bên trái $-0.5$, trên các số đếm âm không thể xảy ra. Đừng dùng đường cong chuẩn ở đây.
:::

## Các dãy dữ liệu

Với một dãy dữ liệu, ta không có định lý nào. Ta so sánh dãy với đường cong chuẩn có cùng trung bình và độ lệch chuẩn, và xem xét kết quả.

::: example ex:nor-heights (Một dãy gần chuẩn)
Chiều cao của 20 học sinh, tính bằng cm, là 156, 160, 162, 164, 165, 166, 167, 168, 169, 170, 170, 171, 172, 173, 174, 176, 178, 180, 184 và 185. Các số này là giả định. Trung bình là $\bar{x} = 170.5$ cm, trung vị là 170 cm, và độ lệch chuẩn (với số chia $n$) là $\sigma \approx 7.41$ cm.

Trong phạm vi một độ lệch chuẩn quanh trung bình, từ 163.1 đến 177.9 cm, có 13 trong 20 chiều cao, tức là 65%. Trong phạm vi hai độ lệch chuẩn, từ 155.7 đến 185.3 cm, có cả 20. Đường cong chuẩn dự đoán 68% và 95%. Với 20 giá trị, đây là những sự phù hợp tốt: chỉ cần thêm một chiều cao nằm trong dải thứ nhất là được 70%. Trung bình và trung vị gần nhau, như với một đường cong đối xứng. @fig:nor-shapes (a) cho thấy biểu đồ tần số ghép nhóm cùng với đường cong chuẩn.
:::

::: figure fig:nor-shapes {fig=s22-nor-shapes width=0.95}
Hai dãy giả định gồm 20 giá trị theo thang mật độ, mỗi dãy với đường cong chuẩn có trung bình và độ lệch chuẩn của chính nó. (a) Chiều cao: đường cong bám theo các cột. (b) Thời gian chờ: các cột lệch phải, và đường cong tràn xuống dưới 0.
:::

::: example ex:nor-waits (Một dãy xa chuẩn)
Thời gian chờ của 20 bệnh nhân tại một phòng khám, tính bằng phút, là 2, 3, 3, 4, 4, 5, 5, 5, 6, 6, 7, 8, 9, 10, 12, 14, 17, 21, 26 và 33. Các số này là giả định. Trung bình là 10 phút, trung vị là 6.5 phút và độ lệch chuẩn khoảng 8.15 phút.

Trong phạm vi một độ lệch chuẩn, từ 1.85 đến 18.15 phút, có 17 trong 20 thời gian chờ, tức là 85%, chứ không phải 68%. Trung bình nằm xa về bên phải trung vị, đó là dấu hiệu của một đuôi dài về bên phải. Đường cong chuẩn có trung bình 10 và độ lệch chuẩn 8.15 đặt diện tích $\Phi(-1.23) \approx 0.11$ bên trái 0, nên nó dự đoán rằng 11% bệnh nhân chờ một thời gian âm. @fig:nor-shapes (b) cho thấy sự không khớp này. Một mô hình chuẩn là sai với dãy này.
:::

Hai ví dụ gợi ý một phép thử ngắn. Một dãy gần chuẩn khi biểu đồ tần số ghép nhóm của nó gần đối xứng với một đỉnh, và trung bình và trung vị của nó gần nhau. Ngoài ra, khoảng 68% và 95% các giá trị nằm trong phạm vi một và hai độ lệch chuẩn quanh trung bình. Một dãy các giá trị không thể âm, có độ lệch chuẩn lớn ngang trung bình, không thể gần chuẩn: đường cong chuẩn sẽ đặt một diện tích lớn dưới 0. Ở Chương 5, ta sẽ thêm một phép thử dùng các tứ phân vị.

::: pitfall pit:nor-everything-normal (Không phải dữ liệu nào cũng chuẩn)
Từ “chuẩn” gợi ý rằng các phân phối khác là kỳ lạ. Không phải vậy. Một dãy có cận dưới là 0 và không có cận trên, chẳng hạn các thời gian chờ ở trên, thường bị lệch phải. Chỉ dùng đường cong chuẩn sau khi đã xem biểu đồ tần số ghép nhóm.
:::

::: check chk:nor-data
1. Một con xúc xắc cân đối được gieo 600 lần. Số lần ra mặt sáu có trung bình 100 và độ lệch chuẩn khoảng 9.13. Ước lượng xác suất có nhiều nhất 90 lần ra mặt sáu bằng hiệu chỉnh liên tục.
2. Một dãy điểm thi từ 0 đến 100 có trung bình 85 và độ lệch chuẩn 12. Biểu đồ tần số ghép nhóm của nó có thể gần một đường cong chuẩn không? Hãy xem diện tích trên 100.
3. Giải thích trong một câu vì sao hiệu chỉnh liên tục cần thiết cho các số đếm nhưng không cần cho một đường cong mật độ.
:::
