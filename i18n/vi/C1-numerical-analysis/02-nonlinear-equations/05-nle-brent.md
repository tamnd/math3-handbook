---
title: An toàn và nhanh
source: content/C1-numerical-analysis/02-nonlinear-equations/05-nle-brent.md
source_hash: "0cea0dc9"
translator: agent
reviewed_by: ""
---

Phương pháp chia đôi luôn hội tụ và thu thêm một chữ số nhị phân mỗi bước. Phương pháp Newton và phương pháp cát tuyến hội tụ nhanh gần một nghiệm đơn. Nhưng chúng có thể thất bại khi xuất phát từ một điểm kém: với $f(x) = x^{1/3}$, bước Newton là $x - 3x = -2x$, bước này nhân đôi khoảng cách đến nghiệm ở mỗi bước. Một chương trình tốt nên nhanh như phương pháp cát tuyến ở gần nghiệm và không bao giờ chậm hơn nhiều so với phương pháp chia đôi. Mục này xây dựng một phương pháp như vậy.

## Nội suy bậc hai ngược

Ba điểm cho nhiều thông tin hơn hai điểm. Khớp một parabol $y = Q(x)$ qua chúng và giải $Q(x) = 0$ cần một căn bậc hai và cho không, một hoặc hai nghiệm, nên đó là một phản ví dụ của một bước lặp tốt. Thay vào đó, hãy khớp $x$ như một hàm của $y$.

Cho $a, b, c$ là ba điểm với các giá trị phân biệt $f_a, f_b, f_c$. **Nội suy bậc hai ngược** lấy đa thức nội suy $x = q(y)$ bậc 2 với $q(f_a) = a$, $q(f_b) = b$, $q(f_c) = c$, và điểm mới $q(0)$. Công thức Lagrange cho
$$ q(0) = \frac{a f_b f_c}{(f_a - f_b)(f_a - f_c)} + \frac{b f_a f_c}{(f_b - f_a)(f_b - f_c)} + \frac{c f_a f_b}{(f_c - f_a)(f_c - f_b)} . $$ {#eq:nle-iqi}
Gần một nghiệm đơn, phương pháp có bậc $1.839$, nghiệm thực của $q^3 = q^2 + q + 1$ [@brent1973]. @fig:nle-brent cho thấy một bước.

::: figure fig:nle-brent {fig=c1-nle-brent width=0.85}
Một bước nội suy bậc hai ngược cho $x^3 - 2x - 5$ qua các điểm tại $x = 1.5$, $2.5$ và $3$. Parabol nằm ngang nét đứt $x = q(y)$ cắt trục tại $2.013$. Cát tuyến qua hai điểm đầu cho $1.951$, xa nghiệm gấp $1.8$ lần.
:::

## Phương pháp Brent

**Phương pháp Brent** giữ ba điểm: $b$, điểm tốt nhất cho đến lúc đó; $a$, điểm $b$ trước đó; và $c$, với $f(b) f(c) < 0$, để có một nghiệm nằm giữa $b$ và $c$. Mỗi bước làm như sau [@brent1973, Chapter 4].

1. Nếu $\lvert f(c) \rvert < \lvert f(b) \rvert$, đổi chỗ $b$ và $c$, để $b$ là điểm tốt nhất.
2. Dừng nếu $\lvert c - b \rvert / 2 \le \tau = 4u \lvert b \rvert + t$, với một dung sai $t$ do người dùng chọn, hoặc nếu $f(b) = 0$.
3. Thử một bước từ $b$: theo @eq:nle-iqi qua $a, b, c$ nếu $a \ne c$, nếu không thì theo cát tuyến qua $a$ và $b$.
4. Nhận điểm thử nếu nó nằm trong $3/4$ quãng đường từ $b$ đến $c$, và nếu bước nhỏ hơn một nửa bước trước bước vừa rồi. Nếu không, lấy trung điểm của $b$ và $c$.
5. Chuyển $b$ thành $a$ và điểm mới thành $b$, dịch đi ít nhất $\tau$; giữ làm $c$ một điểm cũ mà tại đó $f$ có dấu ngược lại.

Bước 4 buộc các bước phải co lại, và bước 5 giữ khoảng chứa nghiệm. Hàm Go `Brent` trong `brent.go` theo thủ tục `zero` của Brent [@brent1971]. Trên $x^3 - 2x - 5$ từ $[2, 3]$ với $t = 0$, nó in ra loại của mỗi bước, điểm mới và sai số của điểm đó, rồi kết quả:

```text
1 secant            2.0588235294117645 -3.57e-02
2 inverse quadratic 2.0956589322913497  1.11e-03
3 secant            2.094528891117347 -2.26e-05
4 secant            2.0945514674640098 -1.41e-08
5 inverse quadratic 2.094551481542327  4.44e-16
6 secant            2.0945514815423261 -4.44e-16
2.094551481542327
```

Sau sáu bước, khoảng chứa nghiệm chứa hai số dấu phẩy động nằm cạnh $p$, và kết quả cách $p$ một đơn vị ở vị trí cuối. Không cần bước chia đôi nào. Brent đã chứng minh rằng phương pháp của ông luôn hội tụ, và rằng nó cần nhiều nhất khoảng $N^2$ giá trị của $f$, trong đó $N$ là số giá trị mà phương pháp chia đôi cần cho cùng dung sai [@brent1973, Chapter 4]. Chứng minh dùng các bước co lại của bước 4; xem @exr:nle-brent-guarantee. Trên các hàm dễ, phương pháp nhanh như phương pháp cát tuyến, và @fig:nle-orders xếp nó cùng các phương pháp siêu tuyến tính.

Trên $(x - 10^{-3})^{1/3}$ trên $[-1, 7]$ với $t = 10^{-12}$, nơi phương pháp Newton thất bại, phương pháp Brent cần 31 bước và phương pháp chia đôi cần 43 bước. Một phép thử Go kiểm tra rằng phương pháp Brent không bao giờ cần nhiều hơn ba lần số bước của phương pháp chia đôi trên hàm này.

::: pitfall pit:nle-no-bracket
Phương pháp Brent cần một lần đổi dấu. Nó không tìm được nghiệm kép của $(x - 1)^2$, và trên $[a, b]$ có một số lẻ nghiệm, nó tìm một trong các nghiệm đó, không phải một nghiệm được chọn trước.
:::

::: check chk:nle-brent
1. Tìm $q(0)$ của @eq:nle-iqi với các điểm $x = 0, 1, 2$ có các giá trị $-1, 1, 5$.
2. Vì sao phương pháp Brent giữ điểm $c$ ngay cả khi $a$ và $b$ gần nghiệm hơn?
3. Khi nào bước 3 lùi từ nội suy bậc hai ngược về bước cát tuyến?
:::
