---
title: Kiểm định một bộ sinh và một bộ lấy mẫu
source: content/P1-probability/13-simulation/08-sim-testing.md
source_hash: "62fb6062"
translator: agent
reviewed_by: ""
---

Mỗi phương pháp của chương này đúng với các số đều lý tưởng, nhưng mỗi chương trình vẫn có thể sai. Bộ sinh có thể yếu, bộ lấy mẫu có thể có lỗi, một hàm bao có thể quá thấp (@pit:sim-wrong-envelope). Các phép kiểm định tìm ra những lỗi như vậy. Chúng so sánh đầu ra của một chương trình với phân phối mà nó phải có. Một phép kiểm định có thể cho thấy một bộ lấy mẫu sai. Nó không bao giờ cho thấy được một bộ lấy mẫu đúng; nó chỉ có thể không tìm ra lỗi. Mục này đưa ra hai phép kiểm định cho một bộ lấy mẫu và một thất bại nổi tiếng của một bộ sinh.

## Thống kê khi bình phương

Cho một bộ lấy mẫu rút $n$ giá trị, mỗi giá trị nằm trong một trong $k$ ô, chẳng hạn các mặt của một con xúc xắc hoặc các giá trị của một phân phối rời rạc. Phân phối nói rằng một giá trị rơi vào ô $i$ với xác suất $p_i$. Cho $O_i$ là số giá trị trong ô $i$, tức là tần số quan sát, và $E_i = n p_i$ là tần số kỳ vọng.

::: definition def:sim-chi-squared (Thống kê khi bình phương)
**Thống kê khi bình phương** của các tần số $O_1, \dots, O_k$ so với các xác suất $p_1, \dots, p_k$ là
$$ X^2 = \sum_{i=1}^{k} \frac{(O_i - E_i)^2}{E_i} , \qquad E_i = n p_i . $$
:::

Một $X^2$ lớn nói rằng có những tần số cách xa giá trị kỳ vọng của chúng, đo theo thang tự nhiên của mỗi ô. Lớn đến đâu thì là lớn? Trung bình của $X^2$ thì dễ tính.

::: proposition prop:sim-chi-squared-mean (Trung bình của thống kê)
Nếu $n$ giá trị độc lập và mỗi giá trị rơi vào ô $i$ với xác suất $p_i > 0$, thì $\mathbb{E}[X^2] = k - 1$.
:::

::: proof
Mỗi $O_i$ là số lần thành công trong $n$ phép thử độc lập với xác suất $p_i$, nên $O_i$ có phân phối nhị thức với trung bình $n p_i$ và phương sai $n p_i (1 - p_i)$ (@thm:binomial-mean-variance). Vậy $\mathbb{E}[(O_i - E_i)^2] = n p_i (1 - p_i)$, và
$$ \mathbb{E}[X^2] = \sum_{i=1}^{k} \frac{n p_i (1 - p_i)}{n p_i} = \sum_{i=1}^{k} (1 - p_i) = k - 1 . $$
:::

Trung bình là $k - 1$ chứ không phải $k$ vì các tần số có tổng bằng $n$: một khi đã biết $k - 1$ tần số, tần số cuối cùng được xác định. Năm 1900, Karl Pearson chứng minh rằng phân phối của $X^2$ tiến đến phân phối khi bình phương với $k - 1$ bậc tự do, $\chi^2(k - 1)$ của @def:cl-chi-squared, khi $n \to \infty$ [@pearson1900]. Ta phát biểu điều này mà không chứng minh. Phép xấp xỉ tốt khi mỗi $E_i$ ít nhất bằng 5. Các điểm 95 phần trăm của các phân phối này, tức là các số $c$ với $\mathbb{P}(\chi^2(k - 1) > c) = 0.05$, là:

| $k - 1$ | 1 | 2 | 3 | 4 | 5 | 9 |
|---|---:|---:|---:|---:|---:|---:|
| $c$ | $3.84$ | $5.99$ | $7.81$ | $9.49$ | $11.07$ | $16.92$ |

Phép kiểm định bác bỏ phân phối ở mức $0.05$ khi $X^2 > c$. Một bộ lấy mẫu đúng không vượt qua nó trong 5 phần trăm số lần chạy, do không may. Hàm `ChiSquared` của gói tính $X^2$.

::: example ex:sim-die-test (Một ví dụ mẫu: một con xúc xắc cân đối và một con xúc xắc gian)
Phép thử của gói gieo hai con xúc xắc, mỗi con 6000 lần, với $E_i = 1000$. Con thứ nhất cân đối. Con thứ hai cứ mười lần thì có một lần cho 6 thay cho 1, nên thực ra $p_1 = 0.15$ và $p_6 = 0.1833$. Các tần số là:

| mặt | 1 | 2 | 3 | 4 | 5 | 6 | $X^2$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| cân đối | 1046 | 990 | 958 | 1013 | 1019 | 974 | $5.19$ |
| gian | 908 | 1025 | 986 | 1017 | 981 | 1083 | $16.82$ |

Với con xúc xắc cân đối, $X^2 = (46^2 + 10^2 + 42^2 + 13^2 + 19^2 + 26^2) / 1000 = 5.19$, gần với trung bình 5 của nó. Với con xúc xắc gian, $X^2 = 16.82 > 11.07$, và phép kiểm định bác bỏ phân phối cân đối. Khiếm khuyết này dịch chuyển $\frac{1000}{6} \approx 167$ lần gieo kỳ vọng ở mỗi ô trong hai ô, khoảng 5 độ lệch chuẩn của một tần số 1000.
:::

Một giá trị $X^2$ quá nhỏ cũng đáng ngờ. Với $k - 1 = 5$, xác suất để $X^2 < 0.55$ chỉ là $0.01$. Các tần số khớp quá tốt gợi ý rằng các con số đã được làm cho khớp. Năm 1936, Ronald Fisher phát hiện rằng các tần số trong các thí nghiệm với đậu Hà Lan của Gregor Mendel khớp với các định luật của ông tốt hơn mức mà sự ngẫu nhiên cho phép.

## Hàm phân phối thực nghiệm

Với một phân phối liên tục thì không có ô. Chương 3 so sánh một mẫu $x_1, \dots, x_n$ với $F$ qua hàm phân phối thực nghiệm $F_n(x) = \frac1n \#\{k : x_k \le x\}$ và khoảng cách
$$ D_n = \sup_x |F_n(x) - F(x)| , $$
mà một chương trình tính được từ mẫu đã sắp xếp (@fig:rv-ecdf). Hàm `KS` của `examples/P1/sampling` tính nó. Theo luật mạnh, $F_n(x) \to F(x)$ với mỗi $x$ với xác suất 1 (@sec:lln-strong-law). Năm 1933, Valery Glivenko và Francesco Cantelli chứng minh rằng $D_n \to 0$ với xác suất 1, nên sự hội tụ là đều theo $x$. Phép kiểm định cần biết $D_n$ lớn đến đâu với một bộ lấy mẫu đúng, và phép biến đổi ngược trả lời một phần câu hỏi này.

::: proposition prop:sim-ks-free (Phân phối của khoảng cách không phụ thuộc vào F)
Cho $X_1, \dots, X_n$ độc lập với một hàm phân phối liên tục $F$. Khi đó phân phối của $D_n$ là như nhau với mọi $F$ như vậy: nó là phân phối của $\sup_{0 \le t \le 1} |G_n(t) - t|$, trong đó $G_n$ là hàm phân phối thực nghiệm của $n$ biến đều độc lập trên $(0, 1)$.
:::

::: proof
Phân phối của $D_n$ chỉ phụ thuộc vào phân phối đồng thời của $X_1, \dots, X_n$. Theo @thm:inverse-transform, ta có thể lấy $X_k = F^{-1}(U_k)$ với $U_1, \dots, U_n$ độc lập và đều. Theo quy tắc đổi chỗ, $X_k \le x$ đúng khi $U_k \le F(x)$. Vậy $F_n(x) = G_n(F(x))$ với mọi $x$, và
$$ D_n = \sup_{x} \big| G_n(F(x)) - F(x) \big| = \sup_{t \in F(\mathbb{R})} |G_n(t) - t| . $$
Vì $F$ liên tục với các giới hạn 0 và 1, tập giá trị $F(\mathbb{R})$ của nó chứa khoảng $(0, 1)$ theo định lý giá trị trung gian, và nằm trong $[0, 1]$. Với xác suất 1, không $U_k$ nào bằng 0 hoặc 1, nên $G_n(t) - t$ bằng 0 tại $t = 0$ và $t = 1$ và liên tục từ phía trong tại đó. Vậy cận trên đúng trên $F(\mathbb{R})$ bằng cận trên đúng trên $[0, 1]$.
:::

Vậy một bảng dùng được cho mọi phân phối liên tục. Năm 1933, Andrey Kolmogorov tìm ra giới hạn [@kolmogorov1933b]: với mỗi $x > 0$,
$$ \mathbb{P}\big( \sqrt n \, D_n \le x \big) \to K(x) = 1 - 2 \sum_{j=1}^{\infty} (-1)^{j-1} e^{-2 j^2 x^2} . $$
Ta phát biểu điều này mà không chứng minh. Vì $K(1.36) \approx 0.95$, phép kiểm định Kolmogorov-Smirnov bác bỏ ở mức $0.05$ khi $D_n > 1.36 / \sqrt n$. Với $n = 10^5$, ngưỡng này là $0.00430$. Các bộ lấy mẫu của chương này đều vượt qua:

| bộ lấy mẫu | phân phối | $D_n$ với $n = 10^5$ |
|---|---|---:|
| phép biến đổi ngược | $\operatorname{Exp}(2)$ | $0.00209$ |
| loại bỏ từ phân phối mũ | $\mathcal N(0, 1)$ | $0.00173$ |
| Box-Muller, tọa độ thứ nhất | $\mathcal N(0, 1)$ | $0.00142$ |

Phép kiểm định cần một phân phối cố định. Đôi khi các tham số của $F$, chẳng hạn trung bình và phương sai của một phân phối chuẩn, được ước lượng từ chính mẫu đó. Khi đó $D_n$ nhỏ hơn mức bảng cho biết, và ngưỡng $1.36 / \sqrt n$ quá rộng rãi.

## Biểu đồ phân vị-phân vị

Một con số như $D_n$ cho biết một mẫu cách một phân phối bao xa, nhưng không cho biết theo cách nào. Một hình vẽ cho thấy điều đó. Sắp xếp mẫu, $x_{(1)} \le \dots \le x_{(n)}$, và vẽ các điểm
$$ \Big( F^{-1}\Big( \frac{k - \frac12}{n} \Big), \ x_{(k)} \Big) , \qquad k = 1, \dots, n . $$
Giá trị nhỏ thứ $k$ trong $n$ giá trị phải gần phân vị cấp $\frac{k - 1/2}{n}$, nên với một mẫu từ $F$ các điểm nằm gần đường thẳng $y = x$. Đây là biểu đồ phân vị-phân vị, hay biểu đồ Q-Q (@fig:qq-plot). Hình dạng của một độ lệch cho biết loại của nó. Một đường cong lồi, nằm trên đường thẳng ở cả hai đầu, nghĩa là một đuôi phải dài và một đuôi trái ngắn. Phân phối lệch về bên phải. Một đường cong hình chữ S nghĩa là các đuôi quá nặng hoặc quá nhẹ ở cả hai phía. Một đường thẳng với hệ số góc khác nghĩa là thang đo sai.

::: figure fig:qq-plot {fig=p1-qq-plot width=0.9}
Các biểu đồ phân vị-phân vị so với $\mathcal N(0, 1)$, với đường thẳng $y = x$ (nét đứt). (a) 200 mẫu Box-Muller: các điểm bám theo đường thẳng. (b) 200 mẫu $E - 1$ với $E \sim \operatorname{Exp}(1)$, có trung bình 0 và phương sai 1. Đầu trái nằm trên $-1$, và đầu phải vươn lên cao hơn hẳn đường thẳng, dấu hiệu của một đuôi phải dài.
:::

Với một phân phối có vị trí và thang đo chưa biết, biểu đồ so với $\mathcal N(0, 1)$ vẫn là một đường thẳng, có hệ số góc $\sigma$ và tung độ gốc $\mu$ (@thm:normal-affine). Vậy biểu đồ Q-Q cũng kiểm tra được hình dạng của một phân phối khi các tham số của nó chưa biết.

## Một bộ sinh tồi: RANDU

Các phép kiểm định một bộ lấy mẫu giả định một bộ sinh tốt. Các phép kiểm định một bộ sinh kiểm tra rằng các số của nó hành xử như các số đều độc lập: tần suất của các giá trị, của các cặp, của các bộ ba, độ dài của các đoạn đơn điệu, khoảng cách giữa các lần lặp lại, và nhiều thứ khác nữa. Năm 1969, Donald Knuth tập hợp các phép kiểm định như vậy [@knuth1997]. George Marsaglia công bố bộ kiểm định Diehard năm 1995, và Pierre L'Ecuyer cùng Richard Simard công bố thư viện TestU01 năm 2007 [@lecuyer2007]. Bộ kiểm định lớn nhất của thư viện này, BigCrush, chạy 106 phép kiểm định. Các bộ sinh của Go vượt qua nó.

Một thất bại nổi tiếng cho thấy vì sao các phép kiểm định xem xét các bộ ba. Các máy tính IBM System/360 của thập niên 1960 đi kèm một thư viện chứa bộ sinh RANDU:
$$ x_{k+1} = 65539 \, x_k \bmod 2^{31} , \qquad u_k = \frac{x_k}{2^{31}} , $$
từ một hạt giống lẻ. Đó là @eq:sim-lcg với $a = 65539$, $c = 0$ và $m = 2^{31}$.

::: algorithm alg:randu (Bộ sinh RANDU)
Đầu vào: một hạt giống lẻ $x_0 < 2^{31}$. Đầu ra: các số $u_1, u_2, \dots$ trong $(0, 1)$.

1. Với $k = 0, 1, 2, \dots$:
2. | Đặt $x_{k+1} = 65539 \, x_k \bmod 2^{31}$ và trả về $u_{k+1} = x_{k+1} / 2^{31}$.
:::

```go file=examples/P1/randu/randu.go region=randu
g.x = a * g.x % m
return g.x
```

Hệ số nhân được chọn vì $65539 = 2^{16} + 3$, nên phép nhân là một phép dịch bit và hai phép cộng, nhanh trên các máy thời đó. Nó có một tính chất chết người. Bình phương của nó là
$$ 65539^2 = 2^{32} + 6 \cdot 2^{16} + 9 \equiv 6 \cdot 2^{16} + 9 = 6 \cdot 65539 - 9 \pmod{2^{31}} , $$
vì $2^{32}$ là một bội của $2^{31}$. Vậy $x_{k+2} = 65539^2 x_k \equiv 6 x_{k+1} - 9 x_k$, và số $9 x_k - 6 x_{k+1} + x_{k+2}$ là một bội của $2^{31}$. Chia cho $2^{31}$:
$$ 9 u_k - 6 u_{k+1} + u_{k+2} \in \mathbb{Z} \quad \text{với mọi } k . $$ {#eq:sim-randu-planes}
Mỗi bộ ba $(u_k, u_{k+1}, u_{k+2})$ nằm trên một mặt phẳng $9x - 6y + z = c$ với một số nguyên $c$. Vế trái của @eq:sim-randu-planes nằm ngặt giữa $-6$ và $10$, nên $c$ là một trong 15 số nguyên từ $-5$ đến 9. @exr:sim-randu-planes chỉ ra rằng cả 15 mặt phẳng đều xuất hiện. Hàm `Plane` của `examples/P1/randu` tính $c$ cho một bộ ba số nguyên và kiểm tra rằng phép chia là chia hết.

```go file=examples/P1/randu/randu.go region=plane
s := 9*int64(x0) - 6*int64(x1) + int64(x2)
return s / m, s%m == 0
```

Phép thử của gói chạy $10^6$ bộ ba từ hạt giống 1. Mọi bộ ba đều thỏa mãn @eq:sim-randu-planes, và các giá trị của $c$ là 15 số nguyên từ $-5$ đến 9. Các mặt phẳng ở giữa chứa nhiều bộ ba hơn các mặt phẳng ở hai đầu: mặt phẳng $c = 2$ chứa 111655 bộ ba, và mặt phẳng $c = -5$ chứa 9356. Chu kỳ từ hạt giống 1 là $2^{29}$, một phần tư của mô-đun. @fig:bad-generator cho thấy các bộ ba. Nhìn từ một hướng tổng quát, khối lập phương trông như được lấp đầy đều. Nhìn từ một hướng nằm trong các mặt phẳng, 15 mặt phẳng hiện ra thành 15 đường thẳng, giữa chúng không có gì. Khoảng cách giữa hai mặt phẳng là $1/\sqrt{9^2 + 6^2 + 1} = 1/\sqrt{118} \approx 0.092$, nên một quả cầu bán kính $0.04$ nằm giữa hai mặt phẳng không chứa bộ ba nào cả.

::: figure fig:bad-generator {fig=p1-bad-generator width=1}
3000 bộ ba $(u_{3k}, u_{3k+1}, u_{3k+2})$ của RANDU từ hạt giống 1. (a) Khối lập phương nhìn từ một hướng tổng quát: các điểm trông như rải đều. (b) Cùng các điểm đó nhìn dọc theo các mặt phẳng $9x - 6y + z = c$: chúng nằm trên 15 mặt phẳng, với khoảng trống giữa chúng.
:::

Một phép kiểm định theo lớp biến khiếm khuyết này thành một con số. Đếm các bộ ba có $9 u_k - 6 u_{k+1} + u_{k+2}$ cách một số nửa nguyên không quá $0.1$. Với các bộ ba đều, phần lẻ của tổng này có phân phối đều, nên khoảng một phần năm số bộ ba phải được đếm. Trong $3 \cdot 10^5$ bộ ba, PCG đặt $60132$ bộ ba vào đó, gần với con số kỳ vọng $60000$. RANDU không đặt bộ ba nào vào đó.

Một mô phỏng trong ba chiều dùng RANDU thấy một mạng thay cho một đám mây. Các nhà vật lý đã dùng RANDU trong nhiều năm, và các kết quả phụ thuộc vào các bộ ba, chẳng hạn các bước ngẫu nhiên trong không gian, đã sai. Knuth gọi nó là thực sự kinh khủng. Mọi bộ sinh đồng dư tuyến tính đều có một mạng loại này, theo một định lý của Marsaglia (1968) [@marsaglia1968], nhưng một hệ số nhân tốt làm cho các mặt phẳng nhiều và nằm sát nhau.

::: pitfall pit:sim-tests-not-proof (Vượt qua các phép kiểm định không phải là một chứng minh)
Một bộ lấy mẫu có thể vượt qua phép kiểm định khi bình phương và phép kiểm định Kolmogorov-Smirnov với $10^5$ mẫu mà vẫn sai. Lỗi có thể nằm ở một đuôi xa, ở sự phụ thuộc giữa các mẫu liên tiếp, hoặc ở một tham số mà các phép kiểm định chưa thử. RANDU vượt qua phép kiểm định khi bình phương cho các giá trị đơn lẻ và cho các cặp, và chỉ thất bại khi phép kiểm định xem xét các bộ ba. Hãy chứng minh bộ lấy mẫu đúng, như chương này làm, rồi kiểm định chương trình, như các ví dụ làm.
:::

::: check chk:sim-testing
1. Một con xúc xắc được gieo 600 lần với các tần số $(90, 110, 100, 95, 105, 100)$. Hãy tính $X^2$. Phép kiểm định có bác bỏ ở mức $0.05$ không?
2. Với $n = 400$, giá trị nào của $D_n$ làm phép kiểm định Kolmogorov-Smirnov bác bỏ ở mức $0.05$?
3. Một biểu đồ Q-Q so với $\mathcal N(0, 1)$ là một đường thẳng có hệ số góc 2 đi qua điểm $(0, 3)$. Điều này nói gì về mẫu?
:::
