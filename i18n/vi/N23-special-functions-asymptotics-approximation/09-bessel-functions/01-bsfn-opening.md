---
title: "Một mặt trống và một ngôi sao"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/01-bsfn-opening.md
source_hash: "bd7e26ba"
translator: agent
reviewed_by: ""
---

## Các âm của một mặt trống

Một mặt trống tròn bán kính 1 rung theo các dạng dao động. N4 đã tìm ra các dạng này bằng phương pháp tách biến (@sec:frob-bessel-zeros). Trong dạng dao động $(n, k)$, hình dạng của màng là
$$ J_n(j_{n,k} \, r) \cos n\theta , \qquad n \ge 0 , \; k \ge 1 , $$
trong đó $j_{n,k}$ là không điểm dương thứ $k$ của [[bessel-function|hàm Bessel]] $J_n$, và tần số là một bội cố định của $j_{n,k}$. @fig:bsfn-drum cho thấy sáu dạng dao động đầu tiên.

Một sợi dây có các tần số bằng $1, 2, 3, \dots$ lần tần số thấp nhất, và ta nghe thấy một âm. Đối với mặt trống, tần số thứ hai chia cho tần số thứ nhất là
$$ \frac{j_{1,1}}{j_{0,1}} = \frac{3.8317059702}{2.4048255577} = 1.5933405057 , $$
và số này không gần một phân số nào có tử và mẫu nhỏ. Mọi họa âm đều có tỉ số như vậy. Vậy âm thanh của một mặt trống là một câu hỏi về các không điểm của $J_n$. Các không điểm ấy nằm ở đâu? Chúng dịch chuyển như thế nào khi $n$ tăng? Số $j_{0,1000}$ lớn bao nhiêu, nếu máy tính không có danh sách các không điểm?

## Ảnh của một ngôi sao

Một ngôi sao ở xa đến mức ánh sáng của nó đến kính thiên văn dưới dạng một sóng phẳng. Tuy vậy, ảnh không phải là một điểm. Ánh sáng đi qua một lỗ tròn bán kính $a$, và mỗi điểm của lỗ phát ra một sóng theo mọi hướng. Theo một hướng tạo với trục một góc $\alpha$, các sóng này đến với các pha khác nhau, và tổng của chúng, sai khác một thừa số, là
$$ A = \int_{y_1^2 + y_2^2 \le a^2} e^{-2\pi i y_1 (\sin \alpha)/\lambda} \, dy_1 \, dy_2 , $$
trong đó $\lambda$ là bước sóng. Mắt nhìn thấy cường độ $|A|^2$.

Ta đặt $x = \frac{2\pi a}{\lambda} \sin \alpha$ và dùng tọa độ cực $y = a r (\cos \theta, \sin \theta)$:
$$ A = a^2 \int_0^1 r \int_0^{2\pi} e^{-i x r \cos \theta} \, d\theta \, dr . $$
Trong chuỗi của hàm mũ, các lũy thừa lẻ của $\cos \theta$ có tích phân bằng 0. Đối với các lũy thừa chẵn, N1 cho $\int_0^{2\pi} \cos^{2m} \theta \, d\theta = 2\pi \, \frac{(2m)!}{4^m (m!)^2}$ (@eq:tech-wallis-integrals). Chuỗi hội tụ đều theo $\theta$, nên
$$ \int_0^{2\pi} e^{-is \cos \theta} \, d\theta = 2\pi \sum_{m=0}^{\infty} \frac{(-1)^m}{(m!)^2} \Big( \frac s2 \Big)^{2m} = 2\pi \, J_0(s) . $$
Từ $(s J_1(s))' = s J_0(s)$ (@eq:frob-bessel-derivative) ta được $\int_0^1 r J_0(xr) \, dr = J_1(x)/x$. Kết quả là
$$ A = 2\pi a^2 \, \frac{J_1(x)}{x} , \qquad \frac{|A|^2}{|A(0)|^2} = \Big( \frac{2 J_1(x)}{x} \Big)^2 , $$ {#eq:bsfn-star}
vì $J_1(x)/x \to \frac12$ khi $x \to 0$. Ngôi sao là một đĩa sáng có các vòng mờ bao quanh, và @fig:bsfn-star cho thấy cường độ. Giữa các vòng sáng, ánh sáng bằng 0 tại các không điểm của $J_1$.

::: figure fig:bsfn-star {fig=n23-bsfn-star width=0.9}
Cường độ $(2J_1(x)/x)^2$ trong ảnh của một ngôi sao, theo thang lôgarit, với $0 \le x \le 20$. Cường độ bằng 0 tại các không điểm $3.8317$, $7.0156$, $10.1735$, $\dots$ của $J_1$, và đó là các vòng tối (nét đứt). Hai vòng sáng đầu tiên có độ cao $0.0175$ và $0.0042$.
:::

::: example ex:bsfn-star (Vòng tối đầu tiên)
Vòng tối đầu tiên ở tại $x = j_{1,1} = 3.8317059702 = 1.2196698913 \, \pi$. Nếu $D = 2a$ là đường kính của lỗ thì $x = \frac{\pi D}{\lambda} \sin \alpha$, và vòng này có góc
$$ \sin \alpha = 1.2196698913 \, \frac{\lambda}{D} . $$
Với một gương có $D = 10$ cm và ánh sáng có $\lambda = 550$ nm, góc là $6.708 \cdot 10^{-6}$, tức là $1.38$ giây cung. Hai ngôi sao gần nhau hơn nhiều so với góc này trông như một ngôi sao.

Bao nhiêu phần ánh sáng nằm bên trong vòng tối đầu tiên? Với $J_0' = -J_1$ và $J_1' = J_0 - J_1/x$ (@eq:frob-bessel-derivative),
$$ \frac{d}{dx} \big( J_0(x)^2 + J_1(x)^2 \big) = -\frac2x \, J_1(x)^2 . $$ {#eq:bsfn-energy-derivative}
Lượng ánh sáng bên trong đường tròn ứng với tham số $x$ tỉ lệ với $\int_0^x \big( \frac{2 J_1(t)}{t} \big)^2 t \, dt = 4 \int_0^x \frac{J_1(t)^2}{t} \, dt = 2 \big( 1 - J_0(x)^2 - J_1(x)^2 \big)$. Theo @sec:bsfn-hankel, cả hai hàm tiến tới 0 khi $x \to \infty$. Vậy phần ánh sáng ở bên trong là
$$ 1 - J_0(x)^2 - J_1(x)^2 , $$ {#eq:bsfn-energy}
và tại $x = j_{1,1}$, số này là $1 - J_0(j_{1,1})^2 = 0.837785$. Đĩa sáng có $83.7785$ phần trăm ánh sáng.
:::

## Chuỗi không giúp được gì khi x lớn

Chuỗi của $J_0$ hội tụ với mọi $x$. Các số hạng của chuỗi có môđun $(x/2)^{2m}/(m!)^2$, và khi $x = 50$, số hạng lớn nhất (ứng với $m = 25$, và cả với $m = 24$) là $3.3 \cdot 10^{19}$. Tổng là $J_0(50) = 0.0558123277$. Một máy tính làm việc với 16 chữ số cộng các số cỡ $10^{19}$ và gây ra sai số cỡ $10^3$. Trong phép thử của ta, máy trả về $655.29$, và không chữ số nào đúng.

| $x$ | số hạng lớn nhất | $J_0(x)$ | tổng với 16 chữ số |
| --- | --- | --- | --- |
| 10 | $6.8 \cdot 10^2$ | $-0.2459357644513$ | $-0.2459357644514$ |
| 20 | $7.6 \cdot 10^6$ | $0.16702466434$ | $0.16702466426$ |
| 30 | $1.1 \cdot 10^{11}$ | $-0.086368$ | $-0.086380$ |
| 50 | $3.3 \cdot 10^{19}$ | $0.055812$ | $655.29$ |

Chuỗi này được lập cho điểm 0. Khi $x$ lớn, ta cần một công thức được lập cho điểm $\infty$, và công thức ấy phải cho thấy các sóng: $J_0$ dao động và giảm chậm. N4 đã phát biểu một công thức như vậy mà không chứng minh (@eq:frob-bessel-asymptotic).

Chương này đưa ra các chứng minh. Trước hết ta cần một nghiệm thứ hai của [[bessel-equation|phương trình Bessel]] và các hàm $J_\nu$ với $\nu$ và $z$ phức. Sau đó các tích phân cho $J_\nu$ dẫn tới một cặp nghiệm có dáng điệu như $e^{iz}/\sqrt z$ và $e^{-iz}/\sqrt z$. Từ hai nghiệm này, ta được dáng điệu khi $z$ lớn, các không điểm, và khai triển của một hàm trên một đĩa theo các dạng dao động của mặt trống. Cuối cùng, ta nói cách tính tất cả những thứ này.

::: check chk:bsfn-opening
1. Cường độ trong ảnh của một ngôi sao có một cực đại trên vòng sáng đầu tiên. Chỉ ra rằng các cực đại với $x > 0$ ở tại các không điểm của $J_2$.
2. Một kính thiên văn có gương đường kính $2.4$ m quan sát ánh sáng có $\lambda = 500$ nm. Góc của vòng tối đầu tiên là bao nhiêu giây cung? Một radian có $206265$ giây.
3. Dùng @eq:bsfn-energy để tìm phần ánh sáng bên trong vòng tối thứ hai, từ $J_0(j_{1,2}) = 0.300116$.
:::
