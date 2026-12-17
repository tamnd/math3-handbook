---
title: "Nhìn lại, nhìn về phía trước"
source: content/S24-precalculus/12-ready-for-calculus/05-rfc-review.md
source_hash: "45c039db"
translator: agent
reviewed_by: ""
---

Cuốn sách này có bốn phần. Các chương 1 đến 3 xây dựng một bộ công cụ gồm các hàm số. Các chương 4 đến 7 vẽ các đường cong. Các chương 8 đến 10 đặt ra hai câu hỏi của giải tích. Chương 11 chọn các hàm số để mô tả dữ liệu và các định luật. Mục này đi qua bốn phần đó một lần nữa và kết thúc bằng một bản đồ về những gì đến tiếp theo.

## Hàm số

Chương 1 tập hợp mười hai hàm số cần nhận ra ngay khi nhìn thấy: $x$, $x^2$, $x^3$, $\frac1x$, $\sqrt x$, $e^x$, $\ln x$, $\sin x$, $\cos x$, $|x|$, $\lfloor x \rfloor$ và hàm logistic. Chương 2 dựng các hàm số mới từ chúng, và Chương 3 đưa ra các quy tắc của bất đẳng thức cùng bất đẳng thức giữa các trung bình @thm:ieq-mean, công cụ tìm ra một số giá trị tốt nhất mà không cần đồ thị. Bản phác họa $x^2 e^{-x}$ trong @sec:rfc-sketch dùng cả ba chương: dấu của nó đến từ các thừa số, hai đầu của nó đến từ bậc thang tăng trưởng, và đỉnh của nó đến từ các bất đẳng thức.

## Đường cong

Chương 4 và Chương 5 gặp các đường cônic như các lát cắt của một mặt nón, như các phương trình và như các đường cong có một tiêu điểm và một đường chuẩn. Chương 6 và Chương 7 vẽ các đường cong theo thời gian và trong tọa độ cực. Đường elip của chương này có một tên gọi trong mỗi ngôn ngữ.

::: example ex:rfc-three-languages (Một đường elip, bốn cách mô tả)
Đường elip với $a = 3$ và $b = 2$ có $c = \sqrt{a^2 - b^2} = \sqrt5$, và tâm sai $e = \frac{c}{a} = \frac{\sqrt5}{3} = 0.745$.

- *Một phương trình theo $x$ và $y$*, từ @thm:con-ellipse-equation: $\frac{x^2}{9} + \frac{y^2}{4} = 1$.
- *Một tổng các khoảng cách*: các điểm có tổng khoảng cách tới $(-\sqrt5, 0)$ và $(\sqrt5, 0)$ bằng $2a = 6$.
- *Một đường cong tham số*, như trong @sec:pmc-motion: $x = 3\cos t$, $y = 2\sin t$.
- *Một đường cong trong tọa độ cực* có một tiêu điểm tại cực, từ @thm:plr-conic. Khi dời tiêu điểm bên trái về cực, $ep = \frac{b^2}{a} = \frac43$, và
$$ r = \frac{4/3}{1 - \frac{\sqrt5}{3}\cos\theta} = \frac{4}{3 - \sqrt5\cos\theta}. $$
Tại $\theta = 0$, công thức này cho $r = 3 + \sqrt5$, khoảng cách từ tiêu điểm tới đỉnh ở xa, và tại $\theta = \pi$ nó cho $r = 3 - \sqrt5$, khoảng cách tới đỉnh ở gần.
:::

Phương trình kiểm tra xem một điểm có nằm trên đường cong hay không, dạng tham số cho các điểm mà không cần căn bậc hai, và dạng tọa độ cực mô tả một hành tinh quay quanh Mặt Trời nằm tại một tiêu điểm.

## Giới hạn, hệ số góc và diện tích

Chương 8 làm cho giới hạn của dãy số trở nên chính xác với @def:sql-limit. Chương 9 và Chương 10 hỏi một đường cong dốc đến mức nào và diện tích dưới nó lớn bao nhiêu, và cả hai câu trả lời đều là giới hạn. Diện tích của đường elip cũng cần một giới hạn, và một phép kéo giãn biến nó thành một diện tích đã biết.

::: proposition prop:rfc-ellipse-area (Diện tích của đường elip)
Đường elip $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ bao một diện tích $\pi ab$. Đường elip của chương này có diện tích $6\pi = 18.85$.
:::

::: proof
Hình tròn bán kính $a$ gồm các điểm có $|y| \le \sqrt{a^2 - x^2}$, và hình elip gồm các điểm có $|y| \le \frac{b}{a}\sqrt{a^2 - x^2}$. Cắt cả hai miền thành $n$ dải thẳng đứng có độ rộng bằng nhau, và trong mỗi dải lấy hình chữ nhật cao nhất nằm vừa bên trong miền. Mỗi hình chữ nhật của hình elip có cùng độ rộng với hình chữ nhật tương ứng của hình tròn và có chiều cao bằng $\frac{b}{a}$ lần chiều cao của nó. Vậy tổng của hình elip bằng $\frac{b}{a}$ lần tổng của hình tròn, với mọi $n$. Điều tương tự đúng với các hình chữ nhật nhỏ nhất phủ được mỗi dải. Khi $n$ tăng, các tổng dần tới các diện tích, như trong Chương 10, nên diện tích của hình elip bằng $\frac{b}{a}$ lần diện tích $\pi a^2$ của hình tròn, tức là $\pi ab$. N1 chứng minh rằng các tổng này dần tới diện tích.
:::

Chu vi của đường elip khó hơn: nó không có công thức nào theo mười hai hàm số.

## Mô hình

Chương 11 chọn các hàm số để khớp với dữ liệu và các định luật: một đường thẳng, một hàm mũ, một đường cong logistic, một hàm sin (@sec:fit-laws). Các công cụ của chương này phục vụ các mô hình. Một bản phác họa cho biết một mô hình dự đoán gì ở xa phía trước, phép chia đôi tìm khi nào nó đạt tới một mức, và xấp xỉ tuyến tính cho những quy tắc như quy tắc 70.

## Tự kiểm tra

Mỗi nhiệm vụ dưới đây dùng một phần của cuốn sách. Nếu một nhiệm vụ khó, chương ở cột cuối là nơi cần xem lại.

| nhiệm vụ | chương |
|---|---|
| Gọi tên đồ thị của $\ln x$ trong mười hai đồ thị, và cho biết tập xác định của nó. | 1 |
| Tìm tập xác định của $\frac{\ln(4 - x^2)}{x - 1}$. | 2 |
| Chứng tỏ rằng $x + \frac{1}{x} \ge 2$ với $x > 0$. | 3 |
| Tìm các tiêu điểm của $\frac{x^2}{9} + \frac{y^2}{4} = 1$. | 4 |
| Tìm đường chuẩn của parabol $y = \frac{x^2}{8}$. | 5 |
| Khử $t$ từ $x = 3\cos t$, $y = 2\sin t$. | 6 |
| Phác họa đường hoa hồng $r = \cos 2\theta$. | 7 |
| Quyết định xem $\frac{n^{10}}{2^n}$ có dần tới 0 không. | 8 |
| Ước lượng hệ số góc của $y = x^3$ tại $x = 2$. | 9 |
| Ước lượng diện tích dưới $y = x^2$ trên $[0, 2]$. | 10 |
| Khớp một hàm mũ với dữ liệu $120$, $180$, $270$. | 11 |
| Phác họa $x^2 e^{-x}$, giải $x e^x = 1$, ước lượng $\sqrt{101}$. | 12 |

## Những gì đến tiếp theo

@fig:rfc-map cho thấy các phần của cuốn sách này dẫn tới đâu.

::: figure fig:rfc-map {fig=s24-rfc-map width=0.85}
Bốn phần của cuốn sách này và ba cuốn sách tiếp nối nó. Các hàm số, các đường cong và các câu hỏi về hệ số góc và diện tích dẫn tới Cuốn N1 *Giải tích*. Các mô hình dẫn tới Cuốn A1 *Đại số tuyến tính*, cuốn sách khớp các đường thẳng bằng bình phương nhỏ nhất, và tới Cuốn F1 *Chứng minh*.
:::

Cuốn N1 *Giải tích* làm cho các chương 8 đến 10 trở nên chính xác: hệ số góc trở thành đạo hàm, và diện tích trở thành tích phân. Xấp xỉ tuyến tính phát triển thành chuỗi Taylor, và phép chia đôi có thêm phương pháp Newton, phương pháp đi theo tiếp tuyến tới trục. Cuốn A1 *Đại số tuyến tính* đưa vectơ và hệ phương trình tới nhiều ẩn, và tìm đường thẳng tốt nhất qua dữ liệu bằng bình phương nhỏ nhất. Cuốn F1 *Chứng minh* làm cho ngôn ngữ chứng minh trở nên chính xác, chẳng hạn hai lượng từ trong câu “với mọi dung sai có một điểm”.

::: check chk:rfc-review
1. Viết đường tròn $x^2 + y^2 = 4$ dưới dạng một đường cong tham số và dưới dạng một đường cong trong tọa độ cực có tâm tại cực.
2. Tìm diện tích của đường elip $\frac{x^2}{25} + \frac{y^2}{16} = 1$.
3. Nhiệm vụ “giải $\cos x = x$ với ba chữ số thập phân” dùng những chương nào?
:::
