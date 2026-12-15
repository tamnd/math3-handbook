---
title: Bài tập
source: content/A1-linear-algebra/09-markov-graphs-odes/exercises.md
source_hash: "45075422"
translator: agent
reviewed_by: ""
---

::: exercise exr:mk-steady-two {level=1}
Tìm các trị riêng và các trạng thái dừng của các ma trận ngẫu nhiên sau. Những xích nào hội tụ về trạng thái dừng của nó từ mọi điểm xuất phát?

1. $\begin{bmatrix} 0.8 & 0.3 \\ 0.2 & 0.7 \end{bmatrix}$
2. $\begin{bmatrix} 0.5 & 0.25 \\ 0.5 & 0.75 \end{bmatrix}$
3. $\begin{bmatrix} 1 & 0.4 \\ 0 & 0.6 \end{bmatrix}$
:::

::: exercise exr:mk-weather-days {level=1}
Trong xích thời tiết của @ex:mk-weather, hôm nay trời mưa. Tìm xác suất trời nắng, nhiều mây và mưa vào ngày mai và ngày kia, trước hết bằng $P$ rồi sau đó bằng công thức $P^k\mathbf{x} = \mathbf{q} + 0.4^k(\mathbf{x} - \mathbf{q})$.
:::

::: exercise exr:dyn-solve-two {level=1}
Giải mỗi hệ bằng các vectơ riêng của ma trận của nó, và kiểm tra đáp số tại $t = 0$ và trong phương trình.

1. $\mathbf{x}' = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}\mathbf{x}$, $\mathbf{x}(0) = (2, 0)$
2. $\mathbf{x}' = \begin{bmatrix} -4 & 2 \\ 1 & -3 \end{bmatrix}\mathbf{x}$, $\mathbf{x}(0) = (0, 3)$
:::

::: exercise exr:lap-star {level=1}
Đồ thị hình sao có đỉnh 1 nối với mỗi đỉnh 2, 3 và 4, và không có cạnh nào khác. Định hướng mỗi cạnh đi ra từ đỉnh 1. Viết ma trận liên thuộc $B$ và ma trận Laplace $L$, kiểm tra rằng $L = B^{\mathsf T}B$, và tìm $N(L)$. Chứng minh rằng $(0, 1, -1, 0)$ và $(3, -1, -1, -1)$ là các vectơ riêng của $L$, và tìm cả bốn trị riêng.
:::

::: exercise exr:dyn-exp-compute {level=1}
Tính $e^{tA}$ với mỗi ma trận sau.

1. $\begin{bmatrix} 2 & 0 \\ 0 & -1 \end{bmatrix}$
2. $\begin{bmatrix} 0 & 2 \\ 0 & 0 \end{bmatrix}$
3. $\begin{bmatrix} 0 & -3 \\ 3 & 0 \end{bmatrix}$
4. $\begin{bmatrix} 3 & 1 \\ 0 & 3 \end{bmatrix}$
:::

::: exercise exr:mk-population {level=2}
Ba công ty điện thoại chia nhau một thị trường. Mỗi năm, một công ty giữ được 80% khách hàng của mình nếu đó là công ty 1 hoặc công ty 2, và 50% nếu đó là công ty 3. Công ty 1 mất 10% khách hàng của mình cho mỗi công ty còn lại. Công ty 2 mất 10% cho mỗi công ty còn lại. Công ty 3 mất 10% cho công ty 1 và 40% cho công ty 2. Viết ma trận ngẫu nhiên, tìm thị phần về lâu dài của ba công ty, và giải thích vì sao các thị phần này không phụ thuộc vào thị phần hiện nay.
:::

::: exercise exr:lap-path-cycle {level=2}
1. Viết ma trận Laplace của đồ thị đường $1 - 2 - 3 - 4$. Chứng minh rằng $(1, -1, -1, 1)$ là một vectơ riêng ứng với trị riêng 2. Biết rằng $2 - \sqrt2$ cũng là một trị riêng, hãy tìm cả bốn trị riêng.
2. Viết ma trận Laplace của chu trình $1 - 2 - 3 - 4 - 1$, tìm các trị riêng của nó và một cơ sở gồm các vectơ riêng.
3. Đồ thị nào trong hai đồ thị có độ liên thông đại số lớn hơn? Hãy giải thích câu trả lời bằng lời.
:::

::: exercise exr:dyn-classify {level=2}
Từ vết và định thức, hãy xác định chân dung pha của $\mathbf{x}' = A\mathbf{x}$ thuộc loại nào, và hệ có ổn định không.

1. $\begin{bmatrix} 1 & 2 \\ 3 & 0 \end{bmatrix}$
2. $\begin{bmatrix} -1 & 3 \\ -3 & -1 \end{bmatrix}$
3. $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$
4. $\begin{bmatrix} 0 & -2 \\ 1 & 0 \end{bmatrix}$
5. $\begin{bmatrix} -3 & 1 \\ -1 & -1 \end{bmatrix}$
:::

::: exercise exr:mk-pagerank-three {level=2}
Một mạng web có ba trang. Trang 1 liên kết tới trang 2, trang 2 liên kết tới các trang 1 và 3, và trang 3 liên kết tới trang 1.

1. Viết ma trận liên kết $M$ và tìm trạng thái dừng của nó.
2. Với hệ số giảm chấn $\alpha = \tfrac12$, PageRank thỏa $\mathbf{r} = \alpha M\mathbf{r} + \frac{1 - \alpha}{3}\mathbf{1}$. Hãy giải chính xác hệ này.
3. Trang nào được lợi từ giảm chấn, và vì sao?
:::

::: exercise exr:dyn-second-order {level=2}
Viết $y'' - y' - 2y = 0$ dưới dạng một hệ $\mathbf{x}' = A\mathbf{x}$ với $\mathbf{x} = (y, y')$. Tìm các trị riêng của $A$, và nghiệm với $y(0) = 1$ và $y'(0) = 0$. Chân dung pha của hệ thuộc loại nào?
:::

::: exercise exr:dyn-euler-step {level=2}
Hệ $\mathbf{x}' = A\mathbf{x}$ có $A = \begin{bmatrix} -1 & 0 \\ 0 & -100 \end{bmatrix}$.

1. Chứng minh rằng hệ ổn định.
2. Với những bước $h > 0$ nào thì phương pháp Euler ổn định?
3. Điều gì xảy ra với $h = 0.03$ khi xuất phát từ $\mathbf{x}_0 = (1, 1)$? Hãy so sánh với các mẫu chính xác $e^{khA}\mathbf{x}_0$.
:::

::: exercise exr:mk-stochastic-proof {level=3 lean=true}
Hãy đưa ra một chứng minh thứ hai cho @thm:stochastic-eigenvalue thông qua ma trận chuyển vị. Chứng minh rằng $P^{\mathsf T}\mathbf{1} = \mathbf{1}$. Sau đó cho $P^{\mathsf T}\mathbf{w} = \lambda\mathbf{w}$ với $\mathbf{w} \ne \mathbf{0}$, chọn $i$ sao cho $|w_i|$ lớn nhất, và so sánh độ lớn của hai vế ở thành phần thứ $i$. Vì sao $P$ và $P^{\mathsf T}$ có cùng các trị riêng?
:::

::: exercise exr:lap-cycle-fourier {level=3}
Cho $L$ là ma trận Laplace của chu trình có các đỉnh $0, 1, \dots, n - 1$ và các cạnh $\{j, j + 1\}$, tính theo modulo $n$, với $n \ge 3$. Với $k = 0, 1, \dots, n - 1$, đặt $\theta = 2\pi k/n$, và cho $\mathbf{c}_k$ và $\mathbf{s}_k$ có các thành phần $\cos j\theta$ và $\sin j\theta$.

1. Chứng minh rằng $L\mathbf{c}_k = (2 - 2\cos\theta)\mathbf{c}_k$ và $L\mathbf{s}_k = (2 - 2\cos\theta)\mathbf{s}_k$.
2. Liệt kê các trị riêng của $L$ cùng với bội của chúng, với $n = 5$ và $n = 6$.
3. Chứng minh rằng độ liên thông đại số $2 - 2\cos(2\pi/n)$ dần tới 0 khi $n$ tăng. Điều này nói gì về các chu trình dài?

Các vectơ phức có các thành phần $\omega^{jk}$, $\omega = \cos(2\pi/n) + i\sin(2\pi/n)$, là các vectơ Fourier rời rạc, và $\mathbf{c}_k$ và $\mathbf{s}_k$ là phần thực và phần ảo của chúng.
:::

::: exercise exr:dyn-exp-sum {level=3 lean=true}
Cho $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ và $B = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$.

1. Tính $e^A$, $e^B$ và $e^Ae^B$.
2. Chứng minh rằng $(A + B)^2 = I$, và tính $e^{A+B}$ bằng chuỗi của $\cosh 1 = (e + e^{-1})/2$ và $\sinh 1 = (e - e^{-1})/2$.
3. Kết luận rằng $e^{A+B} \ne e^Ae^B$. Sau đó chứng minh rằng $e^{t(A+B)} = e^{tA}e^{tB}$ với mọi $t$ khi $AB = BA$.
:::

::: exercise exr:mk-mixing {level=3 compute=true}
Dùng hàm `Iterate` trong `examples/A1/markov/markov.go` với dung sai $10^{-10}$.

1. Đếm số bước cho xích của @ex:mk-city từ $(1, 0)$ và cho xích thời tiết từ $(0, 0, 1)$.
2. Dự đoán các số bước này từ trị riêng thứ hai: hiệu của hai bước liên tiếp giảm như $|\lambda_2|^k$.
3. Chạy xích $\begin{bmatrix} 0.5 & 1 \\ 0.5 & 0 \end{bmatrix}$, một xích chính quy, từ $(1, 0)$, và giải thích số bước của nó từ các trị riêng.
:::

::: exercise exr:lap-matrix-tree {level=4 source=kirchhoff1847}
Một [cây khung]{.idx} của một đồ thị liên thông là một tập gồm $n - 1$ cạnh của nó nối liền cả $n$ đỉnh. [Định lý ma trận-cây]{.idx} của Kirchhoff nói rằng số cây khung bằng định thức của ma trận $L_0$ mà bạn nhận được từ $L$ khi xóa hàng $i$ và cột $i$, với $i$ bất kỳ.

1. Kiểm tra định lý cho tam giác, chu trình 4 đỉnh, và hình vuông có một đường chéo trong @ex:lap-square, bằng cách liệt kê các cây khung.
2. Hãy chứng minh định lý. Xóa cột $i$ khỏi $B$ để được $B_0$, khi đó $L_0 = B_0^{\mathsf T}B_0$. Dùng công thức Cauchy-Binet $\det(B_0^{\mathsf T}B_0) = \sum_S (\det B_S)^2$, trong đó $S$ chạy qua các tập gồm $n - 1$ hàng của $B_0$, và chứng minh rằng $\det B_S = \pm 1$ khi các cạnh của $S$ tạo thành một cây khung và bằng 0 khi chúng không tạo thành cây khung.
3. Chứng minh rằng đồ thị đầy đủ trên $n$ đỉnh có $n^{n-2}$ cây khung, một công thức của Cayley.
:::

::: exercise exr:mk-random-surfer {level=4 source=brin1998 compute=true}
Hãy mô phỏng người lướt web ngẫu nhiên của @sec:pagerank trên mạng web của @fig:pagerank-web. Ở mỗi bước, với xác suất $\alpha = 0.85$, đi theo một liên kết ngẫu nhiên của trang hiện tại, và nếu không thì nhảy tới một trang ngẫu nhiên.

1. Đếm số lần ghé thăm mỗi trang trong $10^6$ bước, và so sánh các tỉ lệ với PageRank tính bằng @alg:pagerank. Sai số phụ thuộc vào số bước như thế nào?
2. Lặp lại với $\alpha = 0.99$, và giải thích điều bạn thấy bằng @fig:pagerank-convergence.
3. Brin và Page mô tả PageRank là xác suất để một người lướt web ngẫu nhiên ghé thăm một trang [@brin1998, Section 2.1.2]. Hãy giải thích vì sao tỉ lệ số lần ghé thăm trong một cuộc dạo dài tiến tới trạng thái dừng của $G$.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn, không dùng công thức, vì sao thời tiết về lâu dài trong @ex:mk-weather không phụ thuộc vào thời tiết hôm nay. Sau đó hãy tìm một quá trình trong cuộc sống của chính bạn mà một xích Markov có thể mô hình hóa, và cho biết các trạng thái và các bước của nó là gì.
- PageRank xếp hạng một trang theo các trang liên kết tới nó. Hãy thảo luận với bạn học xem một người có thể tìm cách nâng hạng của một trang bằng các trang giả như thế nào, và hệ số giảm chấn hạn chế tác động đó ra sao.
- Trị riêng nhỏ thứ hai của một ma trận Laplace là nhỏ khi đồ thị gần như bị cắt làm đôi. Hãy thảo luận xem những đồ thị nào trong đời sống hằng ngày, chẳng hạn đường sá, quan hệ bạn bè hay đường dây điện, sẽ có $\lambda_2$ nhỏ, và vì sao điều đó quan trọng.
- Một dự án nhỏ: viết mô hình của hai loài cạnh tranh gần một điểm cân bằng dưới dạng $\mathbf{x}' = A\mathbf{x}$. Chọn các số cho $A$, vẽ chân dung pha của nó bằng các chương trình của chương này, và xác định xem điểm cân bằng có ổn định không.
