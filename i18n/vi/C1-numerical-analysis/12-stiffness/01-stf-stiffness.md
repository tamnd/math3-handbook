---
title: "Tính cứng là gì"
source: content/C1-numerical-analysis/12-stiffness/01-stf-stiffness.md
source_hash: "830d820e"
translator: agent
reviewed_by: ""
---

Chương 10 kết thúc bằng một lời cảnh báo. Trên phương trình @eq:osm-stiff-example, $y' = -50 (y - \cos t)$, phương pháp Euler hiện với bước lớn hơn $2/50$ một chút sinh ra các dao động tăng không giới hạn, còn phương pháp Euler ẩn với bước lớn hơn nhiều vẫn bám theo nghiệm (@fig:osm-implicit). Mục này giải thích lời cảnh báo đó và chỉ ra rằng đó là trường hợp thông thường cho một lớp bài toán rộng.

## Lực kéo về một nghiệm chậm

Cho $y$ và $\tilde{y}$ là hai nghiệm của @eq:osm-stiff-example. Hiệu $e = \tilde{y} - y$ của chúng thỏa $e' = -50 e$, nên $e(t) = e(0) e^{-50 t}$: mọi nghiệm bị kéo về một nghiệm chậm, gần $\cos t$, trong một khoảng thời gian cỡ $0.1$. Các giá trị của phương pháp Euler hiện thỏa cùng một kiểu hệ thức truy hồi. Với $e_n = \tilde{y}_n - y_n$ cho hai lần chạy của phương pháp,
$$ e_{n + 1} = e_n + h \, (-50 e_n) = (1 - 50 h) \, e_n . $$ {#eq:stf-euler-factor}
Thừa số $1 - 50 h$ có độ lớn không quá 1 chỉ khi $h \le 2/50 = 0.04$. Với một bước lớn hơn, mọi sai số, từ giá trị ban đầu, từ làm tròn hay từ sai số địa phương của một bước, đều bị nhân với một số nhỏ hơn $-1$ ở mỗi bước, và nó tăng. Phương pháp Euler ẩn có thừa số $1/(1 + 50 h)$, nằm trong $(0, 1)$ với mọi $h > 0$. Cả hai phương pháp có bậc 1, và với $h < 0.04$, các sai số của chúng có cùng cỡ. Sự khác biệt nằm ở tính ổn định, không nằm ở độ chính xác.

Điều tương tự xảy ra với một hệ $y' = f(t, y)$. Hai nghiệm gần nhau khác nhau một lượng $e$ với
$$ e' = f(t, y + e) - f(t, y) \approx J(t) \, e , \qquad J(t) = \frac{\partial f}{\partial y} (t, y(t)) , $$ {#eq:stf-linearized}
trong đó $J$ là [[jacobian-matrix|ma trận Jacobi]] của $f$. Nếu $J$ có các trị riêng với phần thực âm lớn, các nghiệm gần $y$ tiến đến nó nhanh, và một phương pháp hiện phải theo kịp sự tiến đến nhanh này bằng các bước nhỏ, kể cả rất lâu sau khi nó đã kết thúc.

## Bài toán Robertson

H. H. Robertson đề xuất một mô hình gồm ba chất hóa học $A$, $B$ và $C$ với các phản ứng $A \to B$ có tốc độ $0.04$, $B + B \to C + B$ có tốc độ $3 \cdot 10^{7}$ và $B + C \to A + C$ có tốc độ $10^{4}$ [@robertson1966]. Các nồng độ thỏa
$$ \begin{aligned} y_1' &= -0.04 \, y_1 + 10^{4} y_2 y_3 , \\ y_2' &= 0.04 \, y_1 - 10^{4} y_2 y_3 - 3 \cdot 10^{7} y_2^{2} , \\ y_3' &= 3 \cdot 10^{7} y_2^{2} , \end{aligned} \qquad y(0) = (1, 0, 0) . $$ {#eq:stf-robertson}
Ba vế phải cộng lại bằng 0, nên $y_1 + y_2 + y_3 = 1$ với mọi $t$. Chương trình viết vế phải đúng như trên.

```go file=examples/C1/stiff/stiff.go region=robertson
return []float64{
    -0.04*y[0] + 1e4*y[1]*y[2],
    0.04*y[0] - 1e4*y[1]*y[2] - 3e7*y[1]*y[1],
    3e7 * y[1] * y[1],
}
```

Các hằng số tốc độ trải rộng qua chín bậc độ lớn. Chất $B$ được tạo ra chậm và bị phân hủy nhanh, nên $y_2$ tăng đến một giá trị nhỏ, $3.65 \cdot 10^{-5}$, mà nó đạt được trước $t = 10^{-2}$ và giữ đến $t = 0.1$. Sau đó phản ứng chậm đẩy $A$ thành $C$, và $y_1$ suy giảm trong một khoảng thời gian cỡ $10^{5}$. @fig:stf-robertson (a) cho thấy ba đường cong trên một trục thời gian lôgarit. Tại $t = 40$, các trị riêng của ma trận Jacobi là $-3393$, $-0.0214$ và $0$; trị riêng không đến từ tổng được bảo toàn. Nghiệm thay đổi trên thang thời gian $1/0.0214 \approx 47$, nhưng trị riêng $-3393$ giới hạn một phương pháp hiện ở các bước cỡ $3.3/3393 \approx 10^{-3}$, như @sec:stf-regions chỉ ra. Hình (b) cho thấy hệ quả: trên $[0, 40]$, cặp Dormand-Prince với dung sai $10^{-6}$ cần khoảng $36{,}100$ bước, tất cả đều gần giới hạn này, còn phương pháp Radau IIA của @sec:stf-implicit-rk cần 23 bước.

::: figure fig:stf-robertson {fig=c1-stf-robertson width=0.95}
Bài toán Robertson @eq:stf-robertson. (a) Các nồng độ $y_1$, $10^{4} y_2$ và $y_3$ với $10^{-5} \le t \le 10^{5}$, trục thời gian lôgarit. (b) Các bước được chấp nhận trên $[0, 40]$ với dung sai tương đối $10^{-6}$: 23 bước của Radau IIA (các chấm) và khoảng $36{,}100$ bước của Dormand-Prince, có bước nằm giữa $10^{-3}$ và $2 \cdot 10^{-3}$.
:::

## Bước do tính ổn định quyết định

Trên phần trơn của một bài toán cứng, việc điều khiển cỡ bước của @sec:osm-step-control diễn ra theo một kiểu điển hình. Ước lượng sai số địa phương nhỏ, nên bộ điều khiển tăng $h$. Khi đó $h \lambda$ ra khỏi tập ổn định với trị riêng nhanh nhất $\lambda$, các sai số trong thành phần nhanh bắt đầu tăng, ước lượng trở nên lớn, và bộ điều khiển lại giảm $h$. Bước dao động gần giới hạn ổn định, như trong @fig:stf-robertson (b), và nhiều bước bị loại. Chương trình vẫn cho một câu trả lời đúng, vì bộ điều khiển giữ sai số nhỏ. Chỉ chi phí là sai: trong @fig:stf-opening, nó tăng tuyến tính theo $\lambda$, trong khi độ chính xác mà người dùng yêu cầu chỉ cần một số bước cố định.

## Các định nghĩa làm việc

Không có một định nghĩa chính xác duy nhất cho tính cứng. Tên gọi này đến từ C. F. Curtiss và J. O. Hirschfelder [@curtiss1952], những người thấy rằng các phương pháp ẩn giải một số bài toán động học hóa học rẻ hơn nhiều so với các phương pháp hiện. Các định nghĩa làm việc sau đây đang được dùng.

1. Một bài toán là **cứng** trên một khoảng nếu các phương pháp hiện cần những bước nhỏ hơn nhiều so với mức mà độ chính xác của nghiệm đòi hỏi, vì những bước lớn hơn không ổn định [@hairer1996, Section IV.1].
2. Một hệ tuyến tính $y' = J y + g(t)$ với các trị riêng $\lambda_i$ có phần thực âm là cứng khi tỉ số cứng $\max_i \lvert \operatorname{Re} \lambda_i \rvert / \min_i \lvert \operatorname{Re} \lambda_i \rvert$ lớn.
3. Một bài toán là cứng khi $(t_1 - t_0) \max_i \lvert \operatorname{Re} \lambda_i \rvert$ lớn, với các trị riêng của ma trận Jacobi dọc theo nghiệm.

Định nghĩa thứ nhất là định nghĩa hữu ích, nhưng nó mô tả một triệu chứng. Định nghĩa thứ hai không đúng với một phương trình vô hướng như @eq:stf-opening, vốn có một trị riêng $-\lambda$ và tỉ số 1, nhưng vẫn cứng trên $[0, 10]$ khi $\lambda = 10^{4}$. Định nghĩa thứ ba gần đúng hơn, nhưng tự các trị riêng của $J(t)$ không quyết định tính ổn định khi $J$ thay đổi theo $t$ hoặc khi $J$ xa chuẩn tắc. Tính cứng cũng phụ thuộc vào khoảng và vào độ chính xác mà ta yêu cầu. Trên $[0, 10^{-3}]$, bài toán @eq:stf-opening với $\lambda = 10^{4}$ không cứng, vì ở đó nghiệm thay đổi nhanh nếu $y(0) \ne 1$, và cần các bước nhỏ để có độ chính xác. Trong thực hành, ta gọi một bài toán là cứng khi một phương pháp ẩn giải nó với ít công sức hơn nhiều.

::: check chk:stf-stiffness
1. Với những bước $h$ nào thì phương pháp Euler hiện ổn định trên $y' = -1000 \, (y - \sin t)$? Còn phương pháp Euler ẩn thì sao?
2. Kiểm tra rằng ba vế phải của @eq:stf-robertson cộng lại bằng 0.
3. Ma trận Jacobi của một bài toán có các trị riêng $-1$ và $-10^{6}$ trên $[0, 100]$. Một phương pháp hiện với khoảng ổn định $[-2.8, 0]$ cần bước nào, và như vậy là bao nhiêu bước?
:::
