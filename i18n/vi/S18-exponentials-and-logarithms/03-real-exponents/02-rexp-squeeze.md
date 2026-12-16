---
title: "Kẹp $2^{\\sqrt{2}}$"
source: content/S18-exponentials-and-logarithms/03-real-exponents/02-rexp-squeeze.md
source_hash: "11740335"
translator: agent
reviewed_by: ""
---

Số $\sqrt{2}$ không phải là một phân số (S15, @thm:surd-root2). Vì thế Chương 2 không cho $2^{\sqrt{2}}$ một nghĩa nào. Trong mục này ta bắt số này giữa các lũy thừa với số mũ hữu tỉ, và ta chỉ ra rằng cái bẫy khép lại đúng trên một số.

## Các chữ số thập phân của số mũ

Các chữ số thập phân của $\sqrt{2} = 1.41421356\ldots$ cho các số hữu tỉ nằm dưới và nằm trên nó:
$$1.4 < \sqrt{2} < 1.5, \quad 1.41 < \sqrt{2} < 1.42, \quad 1.414 < \sqrt{2} < 1.415, \quad \ldots$$
Mỗi cận là một phân số, chẳng hạn $1.41 = \frac{141}{100}$, nên 2 mũ cận đó có nghĩa. Nếu $2^{\sqrt{2}}$ phải tuân theo quy tắc thứ tự của @sec:rexp-order, thì nó phải nằm giữa $2^{1.4}$ và $2^{1.5}$, giữa $2^{1.41}$ và $2^{1.42}$, và cứ thế tiếp tục. Bảng sau cho các cận này.

| số mũ | lũy thừa dưới | lũy thừa trên | độ rộng |
|---|---|---|---|
| 1,4 và 1,5 | 2,639016 | 2,828427 | 0,19 |
| 1,41 và 1,42 | 2,657372 | 2,675855 | 0,018 |
| 1,414 và 1,415 | 2,664750 | 2,666597 | 0,0018 |
| 1,4142 và 1,4143 | 2,665119 | 2,665304 | 0,00018 |
| 1,41421 và 1,41422 | 2,665138 | 2,665156 | 0,000018 |

Mỗi hàng xác định thêm một chữ số thập phân của đáp số. Bảng cho biết $2^{\sqrt{2}} = 2.66514\ldots$ @fig:rexp-nested cho thấy ba hàng đầu tiên dưới dạng các khoảng, và @fig:rexp-zoom cho thấy chúng trên đồ thị.

::: figure fig:rexp-nested {fig=s18-rexp-nested width=1}
Phép kẹp. (a) Các khoảng số mũ $[1.4, 1.5]$, $[1.41, 1.42]$ và $[1.414, 1.415]$ quanh $\sqrt{2}$. (b) Các khoảng lũy thừa $\left[2^{1.4}, 2^{1.5}\right]$, $\left[2^{1.41}, 2^{1.42}\right]$ và $\left[2^{1.414}, 2^{1.415}\right]$. Mỗi khoảng nằm bên trong khoảng ở trên nó.
:::

::: figure fig:rexp-zoom {fig=s18-rexp-zoom width=1}
Phép kẹp trên đồ thị. (a) Các điểm của $y = 2^x$ tại $x = 1.4$ và $x = 1.5$ tạo thành một hộp quanh điểm còn thiếu ở trên $\sqrt{2}$. (b) Phóng to hộp đó: các điểm tại $1.41$ và $1.42$ tạo thành một hộp nhỏ hơn nằm bên trong nó.
:::

## Vì sao cái bẫy khép lại

Ba sự kiện làm cho phép kẹp hoạt động. Các lũy thừa dưới tăng từ hàng này sang hàng sau, và các lũy thừa trên giảm, theo quy tắc thứ tự. Mỗi lũy thừa dưới đều nhỏ hơn mỗi lũy thừa trên, cũng theo quy tắc đó. Và độ rộng của các hàng giảm dần về 0. Sự kiện thứ ba cần một chứng minh, và chứng minh đó dựa vào một bất đẳng thức về căn.

::: proposition prop:rexp-root-bound (Một cận cho căn của một cơ số lớn hơn 1)
Cho $b > 1$, và cho $n \ge 1$ là một số tự nhiên. Khi đó $b^{1/n} - 1 \le \frac{b - 1}{n}$.
:::

::: proof
Đặt $c = b^{1/n}$. Khi đó $c > 1$ theo @prop:rexp-above-one, và $c^n = b$. Nhân phá ngoặc để kiểm tra rằng
$$b - 1 = c^n - 1 = (c - 1)\left(c^{n-1} + c^{n-2} + \cdots + c + 1\right).$$
Ngoặc thứ hai có $n$ số hạng, và mỗi số hạng ít nhất bằng 1, vì $c > 1$. Vậy $b - 1 \ge (c - 1) \cdot n$. Chia cho $n$.
:::

Với $b = 2$, cận này nói rằng $2^{1/n} - 1 \le \frac{1}{n}$. @fig:rexp-root-bound cho thấy cả hai vế với $n = 1$ đến $10$.

::: figure fig:rexp-root-bound {fig=s18-rexp-root-bound width=0.75}
Các số $2^{1/n} - 1$ (chấm) và cận $\frac{1}{n}$ (vòng tròn) với $n = 1$ đến $10$. Các chấm không bao giờ vượt lên trên các vòng tròn, nên $2^{1/n}$ gần 1 bao nhiêu tùy ý.
:::

Bây giờ hãy lấy một hàng của bảng có $k$ chữ số thập phân. Các số mũ của nó là $r$ và $s = r + \frac{1}{10^k}$, và $r < 1.5$. Theo quy tắc của tích, độ rộng của hàng là
$$2^s - 2^r = 2^r\left(2^{1/10^k} - 1\right) \le 2^{1.5} \cdot \frac{1}{10^k} < \frac{3}{10^k},$$
theo @prop:rexp-root-bound với $n = 10^k$. Vậy độ rộng của hàng có $k$ chữ số thập phân nhỏ hơn $3$ đơn vị ở chữ số thập phân thứ $k$. Sau đủ nhiều hàng, độ rộng nhỏ hơn mọi số dương mà bạn nêu ra.

## Một số nằm trong mọi khoảng

Các khoảng lũy thừa lồng vào nhau, khoảng này nằm trong khoảng kia, và độ rộng của chúng giảm dần về 0. Có thể có hai số khác nhau cùng nằm trong mọi khoảng đó không? Không. Nếu hai số $u < v$ cùng nằm trong mọi khoảng, thì mỗi độ rộng ít nhất bằng $v - u$. Nhưng các độ rộng trở nên nhỏ hơn $v - u$. Vậy có nhiều nhất một số nằm trong mọi khoảng.

Việc có ít nhất một số nằm trong mọi khoảng là một tính chất của tập số thực. Trên trục số, nó nói rằng tập số thực không có lỗ hổng.

::: remark rem:rexp-complete (Tính đầy đủ của tập số thực)
Nếu các đoạn lồng vào nhau, đoạn này nằm trong đoạn kia, và độ rộng của chúng giảm dần về 0, thì có đúng một số thực nằm trong tất cả các đoạn đó. Trong cuốn sách này ta thừa nhận tính chất này. N1 Giải tích bắt đầu từ nó và chứng minh đầy đủ các sự kiện của chương này.
:::

Đây là nghĩa mà ta cho $2^{\sqrt{2}}$: số thực duy nhất nằm trong mọi khoảng lũy thừa. Cùng một phép kẹp dùng được cho mọi cơ số lớn hơn 1 và mọi số mũ thực.

::: definition def:rexp-real-power (Số mũ thực)
Cho $b > 1$, và cho $x$ là một số thực. Lũy thừa $b^x$ là số thực duy nhất $c$ sao cho $b^r \le c \le b^s$ với mọi số hữu tỉ $r$ và $s$ thỏa mãn $r \le x \le s$. Một số $x$ ở vị trí của số mũ là một **số mũ thực**.
:::

Với $x$ hữu tỉ, định nghĩa cho lại lũy thừa cũ: $b^x$ cũ nằm giữa $b^r$ và $b^s$ theo quy tắc thứ tự, và chỉ có một số như vậy. Vậy nghĩa mới khớp với Chương 2 ở mọi chỗ mà Chương 2 đã cho một nghĩa.

::: example ex:rexp-three-pi
Kẹp $3^{\pi}$ với hai chữ số thập phân. Từ $3.14 < \pi < 3.15$ ta được $3^{3.14} < 3^{\pi} < 3^{3.15}$, tức là $31.489 < 3^{\pi} < 31.837$. Độ rộng khoảng 0,35. Với cận $3.141 < \pi < 3.142$, máy tính cho $31.52 < 3^{\pi} < 31.56$, nên $3^{\pi} = 31.5\ldots$
:::

Khi mọi số mũ thực đều được phép, các điểm $(x, 2^x)$ lấp đầy một đường cong không có lỗ hổng. @fig:rexp-curve cho thấy đường cong đó.

::: figure fig:rexp-curve {fig=s18-rexp-curve width=0.8}
Đồ thị của $y = 2^x$ với $-3 \le x \le 2$. Nó đi qua mọi điểm $(r, 2^r)$ với $r$ hữu tỉ, và qua điểm $\left(\sqrt{2}, 2^{\sqrt{2}}\right) \approx (1.414, 2.665)$.
:::

::: check chk:rexp-squeeze
1. Dùng $1.7 < \sqrt{3} < 1.8$ để tìm hai lũy thừa của 2 với số mũ hữu tỉ sao cho $2^{\sqrt{3}}$ nằm giữa chúng. Hãy tính chúng bằng máy tính.
2. Kiểm tra @prop:rexp-root-bound với $b = 9$ và $n = 2$.
3. Một hàng của phép kẹp $2^{\sqrt{2}}$ dùng 6 chữ số thập phân. Hãy tìm một cận cho độ rộng của nó.
4. Vì sao hai số khác nhau không thể cùng nằm trong mọi khoảng của phép kẹp?
:::
