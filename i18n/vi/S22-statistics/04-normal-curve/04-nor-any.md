---
title: "Đường cong chuẩn với trung bình và độ lệch chuẩn bất kỳ"
source: content/S22-statistics/04-normal-curve/04-nor-any.md
source_hash: "95337742"
translator: agent
reviewed_by: ""
---

Quả chuông của các lần tung đồng xu ở @fig:nor-opening có đỉnh tại 50, và nó rộng hơn và thấp hơn nhiều so với đường cong chuẩn tắc. Trong mục này, ta thu được một quả chuông như vậy từ đường cong chuẩn tắc bằng hai phép biến đổi của S17: một phép co giãn và một phép tịnh tiến.

## Dịch chuyển đường cong chuẩn tắc

::: definition def:nor-normal (Đường cong chuẩn)
Cho $\mu$ là một số và $\sigma > 0$. **Đường cong chuẩn** có trung bình $\mu$ và độ lệch chuẩn $\sigma$ là đồ thị của
$$ f(x) = \frac{1}{\sigma} \, \varphi\left(\frac{x - \mu}{\sigma}\right) = \frac{1}{\sigma\sqrt{2\pi}} \, e^{-(x - \mu)^2/(2\sigma^2)} . $$
Với $\mu = 0$ và $\sigma = 1$, đó là đường cong chuẩn tắc. Một phân phối của dữ liệu, hoặc của một đại lượng ngẫu nhiên, là chuẩn khi đường cong mật độ của nó là một đường cong chuẩn.
:::

Tên gọi “trung bình” và “độ lệch chuẩn” của đường cong đến từ dữ liệu. Khi biểu đồ tần số ghép nhóm của một dãy dài bám theo đường cong này, dãy có trung bình gần $\mu$ và độ lệch chuẩn gần $\sigma$. Với giải tích, người ta định nghĩa trung bình và độ lệch chuẩn của một đường cong mật độ, và chúng đúng bằng $\mu$ và $\sigma$ (@rem:nor-mean).

::: theorem thm:nor-any (Mọi đường cong chuẩn đều thu được từ đường cong chuẩn tắc)
Cho $f$ là đường cong chuẩn có trung bình $\mu$ và độ lệch chuẩn $\sigma$. Khi đó:

1. một điểm $(z, q)$ nằm trên đường cong chuẩn tắc khi và chỉ khi điểm $\left(\mu + \sigma z, \frac{q}{\sigma}\right)$ nằm trên đồ thị của $f$;
2. $f$ đối xứng qua đường thẳng $x = \mu$, cao nhất tại $x = \mu$ với chiều cao $\frac{1}{\sigma\sqrt{2\pi}}$, và giảm về hai phía của $\mu$;
3. với mọi $x$, diện tích dưới đồ thị của $f$ bên trái $x$ là $\Phi\left(\frac{x - \mu}{\sigma}\right)$. Đặc biệt, tổng diện tích bằng 1.
:::

::: proof
1. Áp dụng @thm:tr-combined cho hàm số $\varphi$, với $a = \frac{1}{\sigma}$, $b = \frac{1}{\sigma}$, $h = \mu$ và $k = 0$. Khi đó hàm số $g(x) = a\varphi\big(b(x - h)\big) + k$ chính là $f$. Định lý nói rằng $(z, q)$ nằm trên đồ thị của $\varphi$ khi và chỉ khi $\left(\frac{z}{b} + h, aq + k\right) = \left(\sigma z + \mu, \frac{q}{\sigma}\right)$ nằm trên đồ thị của $f$.

2. Với mọi $t$, $f(\mu + t) = \frac{1}{\sigma}\varphi\left(\frac{t}{\sigma}\right)$ và $f(\mu - t) = \frac{1}{\sigma}\varphi\left(-\frac{t}{\sigma}\right)$. Hai số này bằng nhau theo @thm:nor-shape, phần 2. Điểm cao nhất $(0, \varphi(0))$ của đường cong chuẩn tắc đi đến $\left(\mu, \frac{\varphi(0)}{\sigma}\right)$ theo phần 1. Ánh xạ $z \mapsto \mu + \sigma z$ giữ nguyên thứ tự các số, vì $\sigma > 0$, nên đường cong giảm về hai phía của $\mu$ như $\varphi$ giảm về hai phía của 0.

3. Đặt $z = \frac{x - \mu}{\sigma}$, sao cho $x = \mu + \sigma z$. Theo phần 1, phép biến đổi $(u, y) \mapsto \left(\mu + \sigma u, \frac{y}{\sigma}\right)$ biến vùng dưới đường cong chuẩn tắc bên trái $z$ thành vùng dưới $f$ bên trái $x$. Phép biến đổi này nhân mọi độ rộng với $\sigma$ và mọi chiều cao với $\frac{1}{\sigma}$, rồi tịnh tiến. Vậy nó biến một hình chữ nhật có các cạnh $w$ và $v$, song song với các trục, thành một hình chữ nhật có các cạnh $\sigma w$ và $\frac{v}{\sigma}$, có cùng diện tích $wv$. Vùng dưới một đường cong có thể được lấp đầy bằng các hình chữ nhật mỏng, như các cột của một biểu đồ tần số ghép nhóm, với sai số về diện tích nhỏ tùy ý. Mỗi hình chữ nhật giữ nguyên diện tích, nên vùng cũng giữ nguyên diện tích. Do đó diện tích bên trái $x$ là $\Phi(z)$. Khi $x$ tăng, $z$ tăng, và $\Phi(z)$ tiến gần 1 tùy ý, nên tổng diện tích bằng 1.
:::

@fig:nor-moves cho thấy tác dụng của hai con số. Một thay đổi của $\mu$ dịch đường cong sang trái hoặc sang phải và không làm thay đổi hình dạng của nó. Một $\sigma$ lớn hơn làm đường cong rộng hơn theo hệ số $\sigma$ và thấp hơn theo cùng hệ số đó, để diện tích vẫn bằng 1.

::: figure fig:nor-moves {fig=s22-nor-moves width=0.95}
Ba đường cong chuẩn. Đường cong nét đứt là đường cong chuẩn tắc. Đường cong với $\mu = 3$ và $\sigma = 1$ là chính đường cong đó dịch sang phải 3 đơn vị. Đường cong với $\mu = 0$ và $\sigma = 2$ rộng gấp đôi và cao bằng một nửa.
:::

## Diện tích từ đường cong chuẩn tắc

Phần 3 của @thm:nor-any là công cụ cho mọi câu hỏi về một phân phối chuẩn. Để tìm một tỉ lệ, hãy biến mỗi $x$ thành $z = \frac{x - \mu}{\sigma}$, tức là số độ lệch chuẩn từ $x$ đến trung bình. Sau đó dùng $\Phi$ và các quy tắc của @prop:nor-rules.

::: example ex:nor-rice (Các túi gạo)
Một máy đóng gạo vào túi. Khối lượng của các túi theo một đường cong chuẩn có trung bình 1000 g và độ lệch chuẩn 8 g. Các số này là giả định.

(a) Tỉ lệ các túi có ít hơn 990 g là bao nhiêu? Ở đây $z = \frac{990 - 1000}{8} = -1.25$, và $\Phi(-1.25) = 1 - \Phi(1.25) = 1 - 0.8944 = 0.1056$. Khoảng 10.6% số túi dưới 990 g.

(b) Tỉ lệ nằm giữa 990 g và 1010 g là bao nhiêu? Hai giá trị có $z = -1.25$ và $z = 1.25$, nên tỉ lệ là $2\Phi(1.25) - 1 = 0.7887$, khoảng 79%.

(c) Tỉ lệ có hơn 1016 g là bao nhiêu? Ở đây $z = \frac{16}{8} = 2$, và $1 - \Phi(2) = 0.0228$, khoảng 2.3%.
:::

## Quy tắc 68-95-99,7

::: corollary cor:nor-rule (Trong phạm vi một, hai và ba độ lệch chuẩn)
Với một phân phối chuẩn có trung bình $\mu$ và độ lệch chuẩn $\sigma$, và với $k > 0$, tỉ lệ nằm giữa $\mu - k\sigma$ và $\mu + k\sigma$ là $2\Phi(k) - 1$. Với $k = 1, 2, 3$, tỉ lệ này là $0.6827$, $0.9545$ và $0.9973$.
:::

::: proof
Hai đầu có $z = \frac{(\mu \pm k\sigma) - \mu}{\sigma} = \pm k$. Theo @thm:nor-any, phần 3, và @prop:nor-rules, phần 4, tỉ lệ giữa chúng là $\Phi(k) - \Phi(-k) = 2\Phi(k) - 1$. Ba giá trị thu được từ $\Phi(1)$, $\Phi(2)$ và $\Phi(3)$ với nhiều chữ số hơn, như trong @ex:nor-middle.
:::

Làm tròn, đây là **quy tắc 68-95-99,7**: khoảng 68% của một phân phối chuẩn nằm trong phạm vi một độ lệch chuẩn quanh trung bình, khoảng 95% trong phạm vi hai, và khoảng 99.7% trong phạm vi ba (@fig:nor-rule). Quy tắc đúng với mọi đường cong chuẩn, bất kể trung bình và độ lệch chuẩn của nó.

::: figure fig:nor-rule {fig=s22-nor-rule width=0.95}
Quy tắc 68-95-99,7. Dải đậm nhất, trong phạm vi một độ lệch chuẩn quanh trung bình, chứa 68% diện tích. Trong phạm vi hai độ lệch chuẩn có 95%, và trong phạm vi ba có 99.7%.
:::

::: example ex:nor-rule-rice (Quy tắc cho các túi gạo)
Với các túi của @ex:nor-rice, khoảng 68% có khối lượng từ 992 g đến 1008 g, và khoảng 95% từ 984 g đến 1016 g. 5% còn lại nằm ngoài, mỗi bên một nửa theo tính đối xứng, nên khoảng 2.5% số túi có hơn 1016 g. Phần (c) của @ex:nor-rice cho 2.3%, vì 95% là giá trị làm tròn của 0.9545.
:::

::: pitfall pit:nor-ninety-five (Hai hay 1.96)
Quy tắc nói “khoảng 95% trong phạm vi 2 độ lệch chuẩn”. Tỉ lệ chính xác trong phạm vi 2 là 0.9545. Số độ lệch chuẩn cho đúng 95% là 1.96, vì $2\Phi(1.96) - 1 = 0.95$. Để ước lượng nhanh, hãy dùng 2. Với các khoảng tin cậy của Chương 9, hãy dùng 1.96.
:::

::: check chk:nor-any
1. Chiều cao trong một nhóm lớn theo một đường cong chuẩn có trung bình 170 cm và độ lệch chuẩn 7 cm. Tỉ lệ cao hơn 184 cm là bao nhiêu? Dùng quy tắc 68-95-99,7.
2. Với cùng nhóm đó, hãy tìm tỉ lệ từ 163 cm đến 180.5 cm bằng bảng.
3. Đường cong chuẩn với $\sigma = 0.5$ có đỉnh ở độ cao $\frac{2}{\sqrt{2\pi}} \approx 0.80$. Giải thích vì sao đây không phải là một sai sót, dù nó lớn hơn đỉnh của đường cong chuẩn tắc.
:::
