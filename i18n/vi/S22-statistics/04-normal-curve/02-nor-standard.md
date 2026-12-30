---
title: "Đường cong chuẩn tắc"
source: content/S22-statistics/04-normal-curve/02-nor-standard.md
source_hash: "da7fd453"
translator: agent
reviewed_by: ""
---

Quả chuông của @fig:nor-opening nằm trên điểm 50, và độ rộng của nó phụ thuộc vào độ lệch chuẩn 5. Trong mục này, ta lấy quả chuông đơn giản nhất, nằm trên điểm 0 và có độ rộng 1. Mọi quả chuông khác đều thu được từ nó ở @sec:nor-any.

## Công thức

::: definition def:nor-standard (Đường cong chuẩn tắc)
**Đường cong chuẩn tắc** là đồ thị của hàm số
$$ \varphi(z) = \frac{1}{\sqrt{2\pi}} \, e^{-z^2/2} $$ {#eq:nor-phi}
với mọi số thực $z$. Chữ $\varphi$ là chữ phi của Hy Lạp.
:::

Biến là $z$, không phải $x$, vì ở Chương 5 biến của đường cong này là một điểm z. Để tính $\varphi(z)$, hãy bình phương $z$, chia đôi, lấy [[natural-exponential|hàm mũ tự nhiên]] của số đối của số này, rồi chia cho $\sqrt{2\pi} \approx 2.5066$. Chẳng hạn,
$$ \varphi(1) = \frac{e^{-1/2}}{\sqrt{2\pi}} \approx \frac{0.6065}{2.5066} \approx 0.2420 . $$

::: remark rem:nor-area-one
Có hai sự kiện về đường cong này cần đến giải tích và xác suất của P1, và cuốn sách này dùng chúng mà không chứng minh. Thứ nhất, tổng diện tích dưới đường cong đúng bằng 1, nên nó là một đường cong mật độ. Thứ hai, đó là đường cong mà các cột của @fig:nor-opening và của nhiều phân phối nhị thức khác bám theo. Số $\sqrt{2\pi}$ trong công thức có mặt để làm cho diện tích bằng 1. Bạn có thể kiểm tra sự kiện thứ nhất bằng các hình chữ nhật: 80 hình chữ nhật có độ rộng 0.1 trên $[-4, 4]$, mỗi hình có chiều cao bằng chiều cao của đường cong tại trung điểm của nó, có tổng diện tích 0.99994.
:::

## Hình dạng

| $z$ | 0 | 0.5 | 1 | 1.5 | 2 | 2.5 | 3 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\varphi(z)$ | 0.3989 | 0.3521 | 0.2420 | 0.1295 | 0.0540 | 0.0175 | 0.0044 | 0.0001 |

Bảng cho thấy đường cong giảm nhanh. Tại $z = 3$, chiều cao của nó chỉ khoảng 1% chiều cao tại 0. @fig:nor-standard cho thấy đường cong từ $-4$ đến 4. Bây giờ ta chứng minh hình dạng mà hình vẽ cho thấy.

::: figure fig:nor-standard {fig=s22-nor-standard width=0.95}
Đường cong chuẩn tắc. Đỉnh của nó ở $z = 0$, tại độ cao 0.399. Nó giảm về hai phía theo cùng một cách, và ra ngoài $z = \pm 3$ thì nó gần như nằm trên trục. Các chấm đánh dấu chiều cao tại $z = \pm 1$ và $z = \pm 2$.
:::

::: theorem thm:nor-shape (Hình dạng của đường cong chuẩn tắc)
1. $\varphi(z) > 0$ với mọi $z$.
2. $\varphi(-z) = \varphi(z)$ với mọi $z$: đường cong đối xứng qua trục $y$.
3. $\varphi$ giảm với $z \ge 0$: nếu $0 \le a < b$, thì $\varphi(a) > \varphi(b)$. Nó tăng với $z \le 0$.
4. Giá trị lớn nhất của $\varphi$ là $\varphi(0) = \frac{1}{\sqrt{2\pi}} \approx 0.3989$, và $\varphi(z) < \varphi(0)$ với mọi $z \ne 0$.
:::

::: proof
Số $e$ lớn hơn 1, vì $2 < e < 3$. Vậy @thm:expf-shape áp dụng được cho cơ số $b = e$: hàm số $x \mapsto e^x$ chỉ nhận giá trị dương, và nó đồng biến.

1. $e^{-z^2/2} > 0$ và $\sqrt{2\pi} > 0$, nên thương của chúng dương.

2. $(-z)^2 = z^2$, nên các số mũ $-\frac{(-z)^2}{2}$ và $-\frac{z^2}{2}$ bằng nhau, và do đó các giá trị cũng bằng nhau.

3. Cho $0 \le a < b$. Nhân $a < b$ với $a \ge 0$ và với $b > 0$: $a^2 \le ab < b^2$. Vậy $-\frac{a^2}{2} > -\frac{b^2}{2}$. Vì $e^x$ đồng biến, $e^{-a^2/2} > e^{-b^2/2}$, và phép chia cho $\sqrt{2\pi} > 0$ giữ nguyên thứ tự. Bây giờ cho $a < b \le 0$. Khi đó $0 \le -b < -a$, nên $\varphi(-b) > \varphi(-a)$ theo điều vừa chứng minh. Theo phần 2, điều này nói rằng $\varphi(b) > \varphi(a)$, nên $\varphi$ tăng với $z \le 0$.

4. Cho $z \ne 0$. Nếu $z > 0$, phần 3 với $a = 0$ và $b = z$ cho $\varphi(0) > \varphi(z)$. Nếu $z < 0$, thì $\varphi(z) = \varphi(-z) < \varphi(0)$ theo phần 2 và trường hợp $-z > 0$. Cuối cùng $e^0 = 1$, nên $\varphi(0) = \frac{1}{\sqrt{2\pi}}$.
:::

Theo @prop:nor-symmetric-median và phần 2, trung vị của đường cong chuẩn tắc là 0. Trung bình của nó cũng bằng 0, như với mọi đường cong đối xứng có trung bình (@rem:nor-mean).

Theo phần 1, đường cong không bao giờ chạm trục. Nhưng ở xa 0, nó gần trục đến mức diện tích ở ngoài đó rất nhỏ. Ở @sec:nor-areas, ta sẽ thấy rằng chưa đến 0.3% diện tích nằm ngoài $[-3, 3]$.

::: example ex:nor-compare (So sánh chiều cao của đường cong)
Không dùng máy tính, hãy sắp thứ tự $\varphi(-1.5)$, $\varphi(0.4)$ và $\varphi(1.2)$. Theo phần 2, $\varphi(-1.5) = \varphi(1.5)$. Theo phần 3, $\varphi$ giảm trên $z \ge 0$, và $0.4 < 1.2 < 1.5$. Vậy $\varphi(0.4) > \varphi(1.2) > \varphi(-1.5)$. Bảng và máy tính đều xác nhận: $0.3683 > 0.1942 > 0.1295$.
:::

::: pitfall pit:nor-not-every-bell (Không phải quả chuông nào cũng là chuẩn)
Nhiều đường cong có hình quả chuông. Đường cong $y = \frac{1}{\pi(1 + z^2)}$ đối xứng, cao nhất tại 0 và giảm về hai phía. Nhưng nó giảm chậm hơn nhiều: tại $z = 4$ nó có chiều cao 0.0187, khoảng 140 lần chiều cao của đường cong chuẩn tại đó. Vậy “hình chuông” là chưa đủ. Một đường cong chuẩn là đường cong của công thức @eq:nor-phi, được dịch chuyển và co giãn.
:::

::: check chk:nor-standard
1. Tính $\varphi(2)$ bằng máy tính, với bốn chữ số thập phân.
2. Không dùng máy tính, số nào lớn hơn, $\varphi(-0.7)$ hay $\varphi(0.9)$? Nêu lý do.
3. Có số $z$ nào với $\varphi(z) = 0.5$ không? Dùng phần 4 của @thm:nor-shape.
:::
