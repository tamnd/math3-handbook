---
title: Giữa hai số tự nhiên
source: content/S12-geometry-and-transformations/07-squares-and-roots/03-sqr-between.md
source_hash: "10f00ca2"
translator: agent
reviewed_by: ""
---

Chỉ có ít số có căn là một số tự nhiên. Đó là các số chính phương: $\sqrt{49} = 7$, nhưng $\sqrt{40}$ và $\sqrt{50}$ không phải là số tự nhiên. Với một căn như vậy, trước hết ta tìm hai số tự nhiên mà nó nằm giữa. Để làm điều này, ta cần một quy tắc về thứ tự của các căn.

::: proposition prop:sqr-root-order (Căn giữ nguyên thứ tự)
Cho $0 \le a < b$. Khi đó $\sqrt{a} < \sqrt{b}$.
:::

::: proof
Các căn $\sqrt{a}$ và $\sqrt{b}$ bằng 0 hoặc dương. Giả sử $\sqrt{b} \le \sqrt{a}$. Nếu $\sqrt{b} = \sqrt{a}$ thì bình phương của chúng bằng nhau, nên $b = a$. Nếu $\sqrt{b} < \sqrt{a}$ thì theo @prop:sqr-order, $b < a$. Cả hai kết quả đều sai, vì $a < b$. Vậy $\sqrt{a} < \sqrt{b}$.
:::

## Căn của 40

Các số 36 và 49 là số chính phương, và $36 < 40 < 49$. Theo @prop:sqr-root-order,
$$
\sqrt{36} < \sqrt{40} < \sqrt{49}, \qquad \text{tức là} \qquad 6 < \sqrt{40} < 7.
$$
@fig:sqr-between cho thấy cùng điều đó theo hai cách. Trong (a), hình vuông có diện tích 40 nằm giữa các hình vuông có diện tích 36 và 49, nên cạnh của nó nằm giữa 6 và 7. Trong (b), các mũi tên đi từ mỗi diện tích đến cạnh của nó, và chúng giữ nguyên thứ tự.

::: figure fig:sqr-between {fig=s12-sqr-between width=0.85}
(a) Hình vuông có diện tích 40 lớn hơn hình vuông có diện tích 36 và nhỏ hơn hình vuông có diện tích 49. (b) Các diện tích 36, 40 và 49 đi đến các cạnh 6, $\sqrt{40}$ và 7 theo cùng thứ tự.
:::

Vậy cạnh của khu vườn thứ hai ở đầu chương nằm giữa 6 m và 7 m. Các bước tương tự áp dụng được cho mọi số.

::: algorithm alg:sqr-between (Tìm các số tự nhiên ở hai bên một căn)
Cho $a \ge 0$ là một số.
1. Đi lên dãy các số chính phương $0, 1, 4, 9, 16$ và cứ thế tiếp tục, và dừng lại ở số chính phương $n^2$ cuối cùng không lớn hơn $a$.
2. Khi đó $n^2 \le a < (n + 1)^2$, nên $n \le \sqrt{a} < n + 1$.
3. Nếu $n^2 = a$ thì $\sqrt{a} = n$ là một số tự nhiên.
:::

::: example ex:sqr-between (Căn nằm giữa các số tự nhiên)
Vì $49 < 50 < 64$, căn $\sqrt{50}$ nằm giữa 7 và 8. Vì $121 < 130 < 144$, ta có $11 < \sqrt{130} < 12$. Vì $0 < 0.5 < 1$, căn $\sqrt{0.5}$ nằm giữa 0 và 1.
:::

Ví dụ này còn một bài học nữa. Với $0 < a < 1$, căn lớn hơn $a$: $\sqrt{0.5}$ xấp xỉ $0.71$. Đây là sự kiện $x^2 < x$ với $0 < x < 1$ trong @sec:sqr-squares, đọc theo chiều ngược lại.

## Thêm chữ số bằng cách kẹp

Ta biết rằng $6 < \sqrt{40} < 7$. Để tìm chữ số thập phân thứ nhất, hãy bình phương các số $6.1, 6.2, 6.3$ và cứ thế tiếp tục cho đến khi bình phương lớn hơn 40:
$$
6.3^2 = 39.69 < 40 < 40.96 = 6.4^2, \qquad \text{nên} \qquad 6.3 < \sqrt{40} < 6.4.
$$
Làm lại như vậy với phần trăm, trong khoảng từ 6.3 đến 6.4:
$$
6.32^2 = 39.9424 < 40 < 40.0689 = 6.33^2, \qquad \text{nên} \qquad 6.32 < \sqrt{40} < 6.33.
$$
@fig:sqr-squeeze vẽ hai bước này. Mỗi bước chia khoảng thành 10 phần bằng nhau và giữ lại một phần. Sau $k$ bước, bạn biết $\sqrt{40}$ đến $k$ chữ số thập phân.

::: figure fig:sqr-squeeze {fig=s12-sqr-squeeze width=0.9}
Căn của 40 nằm giữa 6.3 và 6.4 trên trục trên. Trục dưới phóng to phần này lên mười lần, và căn nằm giữa 6.32 và 6.33.
:::

Với $\sqrt{40}$, việc kẹp không bao giờ dừng, và các chữ số thập phân kéo dài mãi mãi. Lý do là $\sqrt{40}$ không phải là một phân số. Chương 8 chỉ ra cách chứng minh một sự kiện như vậy. Ta viết $\sqrt{40} \approx 6.32$, trong đó dấu $\approx$ nghĩa là “xấp xỉ bằng”.

## Máy tính

Máy tính có một nút cho căn bậc hai. Với 40, nó hiện $6.32455532$. Số này không phải chính $\sqrt{40}$, mà là $\sqrt{40}$ làm tròn đến 8 chữ số thập phân. Bạn có thể thử lại kết quả: $6.32455532^2$ nhỏ hơn 40 một chút, chứ không bằng đúng 40. Trước khi dùng máy tính, hãy ước lượng căn bằng các số tự nhiên. Khi đó bạn thấy ngay một lỗi gõ phím.

::: example ex:sqr-field (Cạnh của một cánh đồng hình vuông)
Một cánh đồng hình vuông có diện tích $2000\ \text{m}^2$. Mỗi cạnh dài bao nhiêu? Vì $44^2 = 1936$ và $45^2 = 2025$, cạnh dài giữa 44 m và 45 m. Nó gần 45 m hơn, vì 2000 gần 2025 hơn. Máy tính cho $\sqrt{2000} \approx 44.72$, nên cạnh dài khoảng $44.7$ m.
:::

::: check chk:sqr-between
1. $\sqrt{90}$ nằm giữa hai số tự nhiên nào? Còn $\sqrt{8}$?
2. $\sqrt{196}$ có phải là số tự nhiên không? Hãy dùng bảng bình phương.
3. Kẹp $\sqrt{20}$ giữa hai số có một chữ số thập phân.
4. Sắp xếp theo thứ tự: $\sqrt{30}$, $5.2$, $\sqrt{26}$.
:::
