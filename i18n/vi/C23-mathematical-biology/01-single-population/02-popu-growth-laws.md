---
title: Các luật tăng trưởng
source: content/C23-mathematical-biology/01-single-population/02-popu-growth-laws.md
source_hash: "1eb6de98"
translator: agent
reviewed_by: ""
---

Malthus viết rằng "Population, when unchecked, increases in a geometrical ratio" (dân số, khi không bị kìm hãm, tăng theo cấp số nhân) [@malthus1798, Chapter 1]. Một đàn 50 con vật tăng 10 phần trăm mỗi năm có $50 \cdot 1.1^{100} \approx 690{,}000$ con sau một thế kỷ. Không hòn đảo nào đủ chỗ cho chừng ấy con. Phải có gì đó làm chậm sự tăng trưởng, và nơi đơn giản nhất để đặt cái phanh là tốc độ tăng trưởng trên mỗi cá thể.

## Tốc độ tăng trưởng bình quân đầu cá thể

::: definition def:popu-growth-rate (Tốc độ tăng trưởng bình quân đầu cá thể) {lean="none: một định nghĩa của mô hình, không có mệnh đề nào để kiểm tra"}
Cho $x(t) > 0$ là cỡ của một quần thể chỉ thay đổi do sinh và chết. **Tốc độ tăng trưởng bình quân đầu cá thể** của nó là $x'/x$, tức tốc độ tăng trưởng tính cho mỗi cá thể. Quần thể tuân theo luật tăng trưởng $g$ nếu
$$ x' = x \, g(x) , $$ {#eq:popu-growth-law}
nghĩa là tốc độ tăng trưởng bình quân đầu cá thể chỉ phụ thuộc vào cỡ quần thể.
:::

Tăng trưởng mũ là luật $g(x) = r$. Phương trình logistic @eq:popu-logistic là luật $g(x) = r(1 - x/K)$, giảm theo một đường thẳng. Verhulst đề xuất nó năm 1838, dưới dạng luật $p' = mp - np^2$, và khớp nó với số liệu của Pháp, Bỉ, hạt Essex và Nga [@verhulst1838]. Một **sức chứa của môi trường**, gọi tắt là sức chứa, của luật $g$ là một cỡ $K > 0$ với $g(K) = 0$. Ngoài ra ta đòi hỏi $g > 0$ trên một khoảng $(K - \varepsilon, K)$ nào đó và $g < 0$ trên một khoảng $(K, K + \varepsilon)$ nào đó. Dưới mức này quần thể tăng, và trên mức này quần thể giảm.

::: theorem thm:popu-carrying-capacity (Tốc độ tăng trưởng giảm dần cho một cỡ ổn định) {lean="none: Mathlib có các công cụ (monotoneOn_of_deriv_nonneg và sự tồn tại nghiệm), nhưng chưa có đường pha của một phương trình ôtônôm"}
Cho $g$ thuộc lớp $C^1$ trên một khoảng mở chứa $[0, \infty)$, giảm ngặt trên $[0, \infty)$, với $g(0) > 0$ và $g(K) = 0$ tại một $K > 0$ nào đó. Khi đó mỗi nghiệm của @eq:popu-growth-law với $x(0) > 0$ tồn tại với mọi $t \ge 0$, nó đơn điệu, và $x(t) \to K$ khi $t \to \infty$.
:::

::: proof
Đặt $f(x) = x g(x)$. Hàm này thuộc lớp $C^1$, và các không điểm của nó trên $[0, \infty)$ là $0$ và $K$, vì $g$ chỉ có không điểm $K$. Ngoài ra $f > 0$ trên $(0, K)$ và $f < 0$ trên $(K, \infty)$. Đặt $x_0 = x(0)$, và áp dụng @thm:foe-phase-line.

Nếu $x_0 = K$, phần 1 cho hằng số $K$. Nếu $0 < x_0 < K$, phần 3 với các điểm cân bằng $0$ và $K$ cho một nghiệm trên toàn $\mathbb{R}$, tăng tới $K$.

Cho $x_0 > K$. Theo phần 2, $f(x(t)) < 0$ với mọi $t$, nên $x(t) > K$, và $x$ giảm. Với $t \ge 0$, điểm $x(t)$ nằm trong khoảng compact $[K, x_0]$, nên nghiệm tồn tại với mọi $t \ge 0$ theo @thm:exu-blowup. Nó giảm và bị chặn dưới bởi $K$, nên nó có một giới hạn $L \ge K$. Nếu $L > K$ thì $x(t) \in [L, x_0]$ với $t \ge 0$, nên $x'(t) \le -\delta$ với $\delta = \min_{[L, x_0]} (-f) > 0$. Khi đó $x(t) \le x_0 - \delta t$, và vế phải âm khi $t$ lớn. Điều này vô lý, nên $L = K$.
:::

Với luật logistic, nghiệm @eq:popu-logistic-solution với $0 < x(0) < K/2$ dốc nhất khi nó đi qua $K/2$. Hệ số góc của nó là $f(x(t))$ với $f(x) = rx(1 - x/K)$, và parabol này có giá trị lớn nhất $rK/4$ tại $x = K/2$. Thời điểm đi qua là $t^* = (\ln c)/r$, vì khi đó $c e^{-rt} = 1$. Với đường cong dân số của @ex:popu-census, $c = 197.27/3.929 - 1 = 49.21$, nên $t^* = 124.3$ năm sau 1790, tức là 1914.3.

## Hiệu ứng Allee

Một số loài vật cần có bầy. Ít cá thể thì khó tìm được bạn tình, và một đàn nhỏ tự vệ không tốt. Khi đó tốc độ tăng trưởng bình quân đầu cá thể lúc đầu tăng theo cỡ quần thể, và nó có thể âm khi quần thể nhỏ.

::: definition def:popu-allee (Hiệu ứng Allee) {lean="none: một định nghĩa của mô hình, không có mệnh đề nào để kiểm tra"}
Một luật tăng trưởng $g$ có **hiệu ứng Allee** nếu $g$ tăng ngặt trên một đoạn $[0, a]$ nào đó với $a > 0$. Nó có hiệu ứng Allee mạnh nếu có một ngưỡng $0 < A < K$ sao cho
$$ g < 0 \text{ trên } [0, A) , \qquad g > 0 \text{ trên } (A, K) , \qquad g < 0 \text{ trên } (K, \infty) . $$ {#eq:popu-allee-signs}
:::

::: proposition prop:popu-allee (Một ngưỡng cho sự sống sót) {lean="none: cũng như với định lý về sức chứa, Mathlib chưa có đường pha của một phương trình ôtônôm"}
Cho $g$ thuộc lớp $C^1$ trên một khoảng mở chứa $[0, \infty)$, và có dấu như trong @eq:popu-allee-signs. Cho $x$ là nghiệm của @eq:popu-growth-law với $x(0) = x_0 > 0$. Khi đó $x$ tồn tại với mọi $t \ge 0$, và

1. nếu $x_0 < A$ thì $x$ giảm tới $0$;
2. nếu $x_0 = A$ thì $x$ là hằng số $A$;
3. nếu $x_0 > A$ thì $x(t) \to K$, và $x$ đơn điệu.
:::

::: proof
Đặt $f(x) = x g(x)$. Các không điểm của nó trên $[0, \infty)$ là $0$, $A$ và $K$, với $f < 0$ trên $(0, A)$, $f > 0$ trên $(A, K)$ và $f < 0$ trên $(K, \infty)$. Với $0 < x_0 < A$, phần 3 của @thm:foe-phase-line với $f < 0$ trên $(0, A)$ cho một nghiệm trên $\mathbb{R}$, giảm tới $0$. Với $x_0 = A$ hoặc $x_0 = K$, phần 1 cho một hằng số. Với $A < x_0 < K$, phần 3 cho một nghiệm tăng tới $K$. Với $x_0 > K$, đoạn cuối trong chứng minh của @thm:popu-carrying-capacity áp dụng được nguyên văn, vì nó chỉ dùng $f < 0$ trên $(K, \infty)$.
:::

::: example ex:popu-allee (Một ngưỡng bằng 100)
Lấy $g(x) = (1 - x/1000)(x/100 - 1)$ mỗi năm, sao cho $A = 100$ và $K = 1000$. Tốc độ bình quân đầu cá thể bằng $-1$ tại $x = 0$, tăng tới giá trị lớn nhất $2.025$ tại $x = 550$, rồi giảm xuống $0$ tại $1000$. Một đàn 80 con còn 61.2 sau một năm, 37.9 sau hai năm và 3.1 sau năm năm. Một đàn 120 con có 165.3 sau một năm, 537.3 sau hai năm, và 1000.0 sau năm năm nếu làm tròn tới một chữ số thập phân. Hơn hay kém hai mươi con quyết định số phận của đàn.
:::

::: pitfall pit:popu-not-decreasing (Ở dưới sức chứa là chưa đủ)
Trong @thm:popu-carrying-capacity không thể bỏ giả thiết rằng $g$ giảm. Luật của @ex:popu-allee có $g(1000) = 0$ và $g < 0$ phía trên $1000$, và $1000$ là một sức chứa. Thế nhưng đàn 80 con bắt đầu dưới mức đó và bị tuyệt chủng. Kết luận của định lý không đúng ở đây vì $g(0) < 0$ và $g$ tăng trên $[0, 550]$.
:::

## Một luật không xác định tại không

::: example ex:popu-gompertz (Luật Gompertz)
Luật Gompertz là $g(x) = r \ln(K/x)$. Nó giảm ngặt với $g(K) = 0$, nhưng nó không xác định tại $0$, và $g(x) \to \infty$ khi $x \to 0$. Vì vậy @thm:popu-carrying-capacity không áp dụng được theo đúng phát biểu, và ta giải phương trình trực tiếp. Đặt $u = \ln(x/K)$. Khi đó
$$ u' = \frac{x'}{x} = r \ln \frac{K}{x} = -r u , \qquad \text{nên} \qquad x(t) = K \exp \big( \ln(x_0/K) \, e^{-rt} \big) . $$
Mọi nghiệm với $x_0 > 0$ tiến tới $K$. Với $K = 100$, $r = 0.5$ và $x_0 = 1$, quần thể Gompertz bằng 18.38 tại $t = 2$, 68.52 tại $t = 5$ và 96.94 tại $t = 10$. Quần thể logistic với cùng $K$, $r$ và $x_0$ bằng 2.67, 10.96 và 59.99. Lúc đầu luật Gompertz tăng nhanh hơn nhiều, vì tốc độ bình quân đầu cá thể của nó không bị chặn gần $0$.
:::

::: check chk:popu-growth-laws
1. Hãy tìm các sức chứa của luật $g(x) = 2 - x$ và của luật $g(x) = (x - 1)(3 - x)$.
2. Với luật của @ex:popu-allee, điều gì xảy ra với một đàn đúng 100 con, và với một đàn 2000 con?
3. Chứng tỏ rằng giả thiết $g(0) > 0$ của @thm:popu-carrying-capacity suy ra từ các giả thiết còn lại.
:::
