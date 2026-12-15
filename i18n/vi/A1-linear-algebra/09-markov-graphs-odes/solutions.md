---
title: Lời giải
source: content/A1-linear-algebra/09-markov-graphs-odes/solutions.md
source_hash: "5b3fab36"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mk-chains
1. Ma trận thứ nhất không phải ma trận ngẫu nhiên: cột thứ hai của nó có tổng $0.8$. Ma trận thứ hai là ma trận ngẫu nhiên. Trạng thái dừng của nó là nghiệm của $-0.4q_1 + 0.3q_2 = 0$ với $q_1 + q_2 = 1$, nên $\mathbf{q} = (3/7, 4/7)$.
2. Theo @eq:mk-expansion, sai số giảm như $0.9^k$. Từ $0.9^k \le 10^{-6}$ ta được $k \ge \ln 10^{-6}/\ln 0.9 \approx 131$, nên cần khoảng 131 bước, nhiều hơn hoặc ít hơn một chút tùy điểm xuất phát.
3. Theo @thm:stochastic-eigenvalue, mọi trị riêng đều có $|\lambda| \le 1$.
:::

::: answer chk:mk-pagerank
1. Mỗi cột có phần tử $\tfrac12$ ở hai vị trí ứng với hai trang kia và 0 trên đường chéo: $M = \tfrac12(J - I)$. Theo tính đối xứng, $\mathbf{r} = (\tfrac13, \tfrac13, \tfrac13)$ là một trạng thái dừng của $M$, và vì $J\mathbf{r} = \mathbf{1}$ nên nó cũng là một trạng thái dừng của $G$ với mọi $\alpha$.
2. Với $\alpha = 0$, $G = J/n$, ma trận có mọi phần tử bằng $1/n$. Trạng thái dừng của nó là $\mathbf{1}/n$, và xích đạt tới đó sau một bước từ mọi điểm xuất phát.
3. Với $\alpha = 1$ ta có $G = M$, và $M$ có thể có phần tử bằng không trong mọi lũy thừa của nó, như trong @ex:mk-four-pages. Khi đó không áp dụng được @thm:perron-positive, và trạng thái dừng không nhất thiết duy nhất, xích cũng không nhất thiết hội tụ.
:::

::: answer chk:lap-laplacian
1. $L = \begin{bmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{bmatrix}$. Các vectơ $(1, 1, 1)$, $(1, 0, -1)$ và $(1, -2, 1)$ là các vectơ riêng ứng với 0, 1 và 3, nên các trị riêng là 0, 1 và 3.
2. Số khuyết là $10 - 7 = 3$, nên theo @thm:laplacian-components, đồ thị có 3 thành phần liên thông.
3. Phần tử đường chéo $\ell_{ii}$ là bậc của đỉnh $i$. Mỗi cạnh cộng thêm 1 vào bậc của hai đầu mút của nó, nên tổng các bậc bằng hai lần số cạnh.
:::

::: answer chk:dyn-odes
1. Các phương trình tách rời nhau: $x_1' = 2x_1$ và $x_2' = -x_2$. Vậy $\mathbf{x}(t) = (3e^{2t}, 4e^{-t})$.
2. Cả hai trị riêng đều thực và âm, nên chân dung pha là một nút ổn định. Số hạng chứa $e^{-5t}$ tắt trước, nên các nghiệm đi tới dọc theo đường thẳng riêng của trị riêng chậm $-2$.
3. Với $\mathbf{x} = (y, y')$, ta được $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$, với các trị riêng $\pm i$. Chân dung pha là một tâm: các nghiệm chạy vòng quanh những đường tròn.
:::

::: answer chk:dyn-exp
1. $e^{tA} = \begin{bmatrix} e^{2t} & 0 \\ 0 & e^{-3t} \end{bmatrix}$. Với ma trận thứ hai, $A^2 = 0$, nên $e^{tA} = I + tA = \begin{bmatrix} 1 & 0 \\ t & 1 \end{bmatrix}$.
2. Với ma trận không, chỉ còn lại số hạng đầu tiên của chuỗi, nên $e^0 = I$. Vì $(tI)^k = t^kI$, chuỗi cho $e^{tI} = e^tI$.
3. Theo @thm:exp-diagonal, $e^{tA} = Se^{tD}S^{-1}$, nên $\det e^{tA} = \det e^{tD} = e^{t\lambda_1} \cdots e^{t\lambda_n} = e^{t(\lambda_1 + \dots + \lambda_n)} = e^{t\operatorname{tr} A}$.
:::

::: answer chk:dyn-stability
1. Vết là $-5$ và định thức là $6 - 2 = 4$, nên các trị riêng là $-1$ và $-4$. Hệ ổn định, vì cả hai đều âm. Phép lặp không ổn định, vì $|-4| > 1$.
2. Bước Euler nhân với $1 - 4h$, và $|1 - 4h| < 1$ khi và chỉ khi $0 < h < 0.5$.
3. Định thức âm, nên các trị riêng là thực và trái dấu: chân dung pha là một điểm yên ngựa. Ở đây chúng là 2 và $-3$.
:::

## Bài tập

::: solution exr:mk-steady-two
1. Các trị riêng là 1 và $0.8 + 0.7 - 1 = 0.5$. Trạng thái dừng là nghiệm của $-0.2q_1 + 0.3q_2 = 0$, nên $\mathbf{q} = (0.6, 0.4)$.
2. Các trị riêng là 1 và $0.25$, và $-0.5q_1 + 0.25q_2 = 0$ cho $\mathbf{q} = (\tfrac13, \tfrac23)$.
3. Các trị riêng là 1 và $0.6$, và trạng thái dừng là $(1, 0)$: trạng thái 1 giữ toàn bộ khối lượng của nó, và trạng thái 2 mất 40% cho trạng thái 1 ở mỗi bước.

Cả ba xích đều hội tụ từ mọi điểm xuất phát, vì trong mỗi trường hợp, trị riêng thứ hai có độ lớn nhỏ hơn 1, và @eq:mk-expansion áp dụng được. Hai xích đầu là chính quy. Xích thứ ba không chính quy, vì mọi lũy thừa đều có phần tử 0 ở hàng 2, cột 1, nhưng nó vẫn hội tụ.
:::

::: solution exr:mk-weather-days
Từ $\mathbf{x}_0 = (0, 0, 1)$, ta được $\mathbf{x}_1 = P\mathbf{x}_0 = (0.3, 0.2, 0.5)$, cột thứ ba của $P$, và $\mathbf{x}_2 = P\mathbf{x}_1 = (0.42, 0.28, 0.30)$. Với công thức, $\mathbf{x}_0 - \mathbf{q} = (-\tfrac12, -\tfrac13, \tfrac56)$. Khi đó $\mathbf{q} + 0.4(\mathbf{x}_0 - \mathbf{q}) = (0.3, 0.2, 0.5)$ và $\mathbf{q} + 0.16(\mathbf{x}_0 - \mathbf{q}) = (0.42, 0.28, 0.30)$. Ngày kia trời nắng với xác suất $0.42$.
:::

::: solution exr:dyn-solve-two
1. Các trị riêng là 3 và 1, với các vectơ riêng $(1, 1)$ và $(1, -1)$. Vì $(2, 0) = (1, 1) + (1, -1)$, nghiệm là $\mathbf{x}(t) = e^{3t}(1, 1) + e^t(1, -1) = (e^{3t} + e^t,\ e^{3t} - e^t)$. Kiểm tra: $\mathbf{x}' = (3e^{3t} + e^t,\ 3e^{3t} - e^t)$, và $A\mathbf{x}$ cho cùng kết quả.
2. Vết là $-7$ và định thức là 10, nên các trị riêng là $-2$ và $-5$. Ma trận $A + 2I = \begin{bmatrix} -2 & 2 \\ 1 & -1 \end{bmatrix}$ cho $(1, 1)$, và $A + 5I = \begin{bmatrix} 1 & 2 \\ 1 & 2 \end{bmatrix}$ cho $(2, -1)$. Từ $c_1(1, 1) + c_2(2, -1) = (0, 3)$, ta được $c_1 = 2$ và $c_2 = -1$. Vậy $\mathbf{x}(t) = 2e^{-2t}(1, 1) - e^{-5t}(2, -1) = (2e^{-2t} - 2e^{-5t},\ 2e^{-2t} + e^{-5t})$, bằng $(0, 3)$ tại $t = 0$.
:::

::: solution exr:lap-star
Với các cạnh $1 \to 2$, $1 \to 3$ và $1 \to 4$,
$$ B = \begin{bmatrix} -1 & 1 & 0 & 0 \\ -1 & 0 & 1 & 0 \\ -1 & 0 & 0 & 1 \end{bmatrix}, \qquad L = \begin{bmatrix} 3 & -1 & -1 & -1 \\ -1 & 1 & 0 & 0 \\ -1 & 0 & 1 & 0 \\ -1 & 0 & 0 & 1 \end{bmatrix} . $$
Cột 1 của $B$ có tích vô hướng với chính nó là 3 và với cột 2 là $-1$. Cột 2 có tích vô hướng với chính nó là 1 và với cột 3 là 0. Các cặp còn lại tương tự, nên $B^{\mathsf T}B = L$. Đồ thị liên thông, nên $N(L)$ là đường thẳng chứa $\mathbf{1}$. Tiếp theo, $L(0, 1, -1, 0) = (0, 1, -1, 0)$ và $L(3, -1, -1, -1) = (12, -4, -4, -4)$, nên đây là các vectơ riêng ứng với 1 và 4. Vectơ $(0, 1, 0, -1)$ là một vectơ riêng thứ hai ứng với 1. Các trị riêng là 0, 1, 1 và 4, và tổng của chúng bằng $\operatorname{tr} L = 6$.
:::

::: solution exr:dyn-exp-compute
1. $\begin{bmatrix} e^{2t} & 0 \\ 0 & e^{-t} \end{bmatrix}$, theo @ex:dyn-exp-examples.
2. Bình phương của ma trận bằng 0, nên $e^{tA} = I + tA = \begin{bmatrix} 1 & 2t \\ 0 & 1 \end{bmatrix}$.
3. Ma trận này là $3J$, nên $e^{tA} = e^{(3t)J} = \begin{bmatrix} \cos 3t & -\sin 3t \\ \sin 3t & \cos 3t \end{bmatrix}$, phép quay một góc $3t$.
4. Ma trận này là $3I + N$ với $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, nên theo @ex:dyn-exp-examples, $e^{tA} = e^{3t}\begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$.
:::

::: solution exr:mk-population
Cột $j$ của $P$ cho biết khách hàng của công ty $j$ chuyển đi đâu:
$$ P = \begin{bmatrix} 0.8 & 0.1 & 0.1 \\ 0.1 & 0.8 & 0.4 \\ 0.1 & 0.1 & 0.5 \end{bmatrix} . $$
Hai hàng đầu của $(P - I)\mathbf{q} = \mathbf{0}$ là $-0.2q_1 + 0.1q_2 + 0.1q_3 = 0$ và $0.1q_1 - 0.2q_2 + 0.4q_3 = 0$. Phương trình thứ nhất cho $q_2 + q_3 = 2q_1$. Thế $q_2 = 2q_1 - q_3$ vào phương trình thứ hai: $-3q_1 + 6q_3 = 0$, nên $q_3 = q_1/2$ và $q_2 = 3q_1/2$. Với tổng bằng 1, $\mathbf{q} = (\tfrac13, \tfrac12, \tfrac16)$. Mọi phần tử của $P$ đều dương, nên theo @thm:perron-positive, các thị phần dần tới $\mathbf{q}$ từ bất kỳ thị phần hiện nay nào. Các trị riêng còn lại là $0.7$ và $0.4$, nên sai số giảm khoảng 30% mỗi năm.
:::

::: solution exr:lap-path-cycle
1. $L = \begin{bmatrix} 1 & -1 & 0 & 0 \\ -1 & 2 & -1 & 0 \\ 0 & -1 & 2 & -1 \\ 0 & 0 & -1 & 1 \end{bmatrix}$ và $L(1, -1, -1, 1) = (2, -2, -2, 2)$. Các trị riêng là 0 (ứng với $\mathbf{1}$), 2 và $2 - \sqrt2$, và tổng của chúng bằng $\operatorname{tr} L = 6$, nên trị riêng thứ tư là $2 + \sqrt2$.
2. Ở đây $L = 2I - A$, trong đó $A$ là ma trận kề của chu trình. Các vectơ $(1, 1, 1, 1)$, $(1, 0, -1, 0)$, $(0, 1, 0, -1)$ và $(1, -1, 1, -1)$ là các vectơ riêng của $L$ ứng với 0, 2, 2 và 4. Chúng trực giao với nhau, nên chúng lập thành một cơ sở.
3. Chu trình có $\lambda_2 = 2$ và đồ thị đường có $\lambda_2 = 2 - \sqrt2 \approx 0.59$. Chu trình liên thông tốt hơn: bạn phải bỏ đi hai cạnh mới cắt được nó, còn một cạnh là đủ để cắt đồ thị đường.
:::

::: solution exr:dyn-classify
1. $\operatorname{tr} A = 1$ và $\det A = -6 < 0$: một điểm yên ngựa, với các trị riêng 3 và $-2$. Không ổn định.
2. $\operatorname{tr} A = -2$ và $\det A = 10 > (\operatorname{tr} A)^2/4 = 1$: một tiêu điểm, với các trị riêng $-1 \pm 3i$. Ổn định.
3. $\operatorname{tr} A = 4$ và $\det A = 3 < 4$: một nút, với các trị riêng 3 và 1. Không ổn định: mọi nghiệm trừ $\mathbf{0}$ đều tăng.
4. $\operatorname{tr} A = 0$ và $\det A = 2$: một tâm, với các trị riêng $\pm i\sqrt2$. Không ổn định: các nghiệm chạy vòng quanh những đường cong khép kín và không dần tới $\mathbf{0}$.
5. $\operatorname{tr} A = -4$ và $\det A = 4 = (\operatorname{tr} A)^2/4$, nên $A$ nằm trên parabol và có trị riêng kép $-2$. Ma trận $N = A + 2I = \begin{bmatrix} -1 & 1 \\ -1 & 1 \end{bmatrix}$ có hạng 1, nên $A$ không chéo hóa được. Nhưng $N^2 = 0$, và như trong @ex:dyn-exp-examples, $e^{tA} = e^{-2t}(I + tN)$. Mỗi phần tử bằng $e^{-2t}$ nhân với một đa thức bậc không quá 1 theo $t$, nên nó dần tới 0, và hệ ổn định. Điều này phù hợp với @cor:dyn-trace-det.
:::

::: solution exr:mk-pagerank-three
1. $M = \begin{bmatrix} 0 & \tfrac12 & 1 \\ 1 & 0 & 0 \\ 0 & \tfrac12 & 0 \end{bmatrix}$. Các phương trình $M\mathbf{r} = \mathbf{r}$ cho $r_2 = r_1$ và $r_3 = r_2/2$, nên $\mathbf{r} = (0.4, 0.4, 0.2)$.
2. Các phương trình là $r_1 = \tfrac14 r_2 + \tfrac12 r_3 + \tfrac16$, $r_2 = \tfrac12 r_1 + \tfrac16$ và $r_3 = \tfrac14 r_2 + \tfrac16$. Thế phương trình thứ hai vào phương trình thứ ba, rồi thế cả hai vào phương trình thứ nhất: $r_1 = \tfrac{5}{13}$. Khi đó $r_2 = \tfrac{14}{39}$ và $r_3 = \tfrac{10}{39}$. Kiểm tra: tổng là $\tfrac{15 + 14 + 10}{39} = 1$.
3. Trang 3 được lợi, từ $0.2$ lên khoảng $0.256$. Các cú nhảy kéo mỗi hạng về phía giá trị trung bình $\tfrac13$, nên trang có hạng thấp nhất được lợi nhiều nhất.
:::

::: solution exr:dyn-second-order
Với $\mathbf{x} = (y, y')$, phương trình trở thành $\mathbf{x}' = A\mathbf{x}$ với $A = \begin{bmatrix} 0 & 1 \\ 2 & 1 \end{bmatrix}$. Khi đó $\operatorname{tr} A = 1$ và $\det A = -2$, nên các trị riêng là 2 và $-1$, với các vectơ riêng $(1, 2)$ và $(1, -1)$. Vậy $y = c_1e^{2t} + c_2e^{-t}$. Các điều kiện $c_1 + c_2 = 1$ và $2c_1 - c_2 = 0$ cho $c_1 = \tfrac13$ và $c_2 = \tfrac23$, nên $y = (e^{2t} + 2e^{-t})/3$. Định thức âm, nên chân dung pha là một điểm yên ngựa.
:::

::: solution exr:dyn-euler-step
1. Các trị riêng $-1$ và $-100$ đều âm, nên hệ ổn định.
2. Ma trận Euler $I + hA$ có các trị riêng $1 - h$ và $1 - 100h$. Cả hai có độ lớn nhỏ hơn 1 khi và chỉ khi $0 < h < 0.02$.
3. Với $h = 0.03$, các thừa số là $0.97$ và $-2$, nên $\mathbf{x}_k = (0.97^k, (-2)^k)$. Sau 10 bước, thành phần thứ hai là 1024. Các mẫu chính xác là $(e^{-0.03k}, e^{-3k})$, và sau 10 bước, thành phần thứ hai là $e^{-30} \approx 10^{-13}$. Phần nhanh của nghiệm, vốn không còn tác dụng gì sau một thời gian ngắn, lại buộc bước phải nhỏ. Đây là một hệ cứng.
:::

::: solution exr:mk-stochastic-proof
Thành phần thứ $j$ của $P^{\mathsf T}\mathbf{1}$ là tổng của cột $j$ của $P$, tức là 1. Bây giờ cho $P^{\mathsf T}\mathbf{w} = \lambda\mathbf{w}$ với $\mathbf{w} \ne \mathbf{0}$, và chọn $i$ sao cho $|w_i|$ lớn nhất, khi đó $|w_i| > 0$. Thành phần thứ $i$ cho $\lambda w_i = \sum_j p_{ji}w_j$. Khi đó
$$ |\lambda|\,|w_i| \le \sum_j p_{ji}|w_j| \le |w_i|\sum_j p_{ji} = |w_i| , $$
vì các phần tử $p_{ji}$ không âm và cột $i$ của $P$ có tổng bằng 1. Chia cho $|w_i|$ để được $|\lambda| \le 1$. Lập luận này đúng cả với $\lambda$ và $\mathbf{w}$ phức, trong đó $|\cdot|$ là độ lớn của một số phức. Cuối cùng, $\det(P^{\mathsf T} - \lambda I) = \det((P - \lambda I)^{\mathsf T}) = \det(P - \lambda I)$, nên $P$ và $P^{\mathsf T}$ có cùng đa thức đặc trưng và cùng các trị riêng.
:::

::: solution exr:lap-cycle-fourier
1. Đỉnh $j$ có các đỉnh kề $j - 1$ và $j + 1$, nên $(L\mathbf{c}_k)_j = 2\cos j\theta - \cos(j - 1)\theta - \cos(j + 1)\theta$. Công thức cộng $\cos(a - b) + \cos(a + b) = 2\cos a\cos b$ biến biểu thức này thành $(2 - 2\cos\theta)\cos j\theta$. Với $\mathbf{s}_k$ cũng làm như vậy, dùng $\sin(a - b) + \sin(a + b) = 2\sin a\cos b$. Các chỉ số tính theo modulo $n$ không gây ra rắc rối gì, vì $n\theta = 2\pi k$, nên thành phần $j = n$ bằng thành phần $j = 0$.
2. Các giá trị $k$ và $n - k$ cho cùng một trị riêng và cùng các vectơ, sai khác một dấu. Với $n = 5$, các trị riêng là 0, rồi $2 - 2\cos 72^\circ \approx 1.382$ hai lần và $2 - 2\cos 144^\circ \approx 3.618$ hai lần. Với $n = 6$, chúng là 0, 1 hai lần, 3 hai lần và 4 một lần. Trong cả hai trường hợp, tổng của chúng bằng $\operatorname{tr} L = 2n$, nên danh sách là đầy đủ. Trị riêng 4 với $n = 6$ có vectơ riêng $(1, -1, 1, -1, 1, -1)$, và $\mathbf{s}_3 = \mathbf{0}$.
3. Khi $n$ tăng, $2\pi/n \to 0$ và $\cos(2\pi/n) \to 1$, nên $\lambda_2 \to 0$. Một chu trình dài liên thông yếu: bỏ đi hai cạnh là cắt nó thành hai đường đi dài, và $\lambda_2$ đo mức độ dễ dàng của một nhát cắt như vậy.
:::

::: solution exr:dyn-exp-sum
1. $A^2 = B^2 = 0$, nên $e^A = I + A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ và $e^B = I + B = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$. Tích của chúng là $e^Ae^B = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$.
2. $A + B = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ hoán đổi hai thành phần, nên $(A + B)^2 = I$. Trong chuỗi, các lũy thừa bậc chẵn cho $I(1 + \tfrac1{2!} + \tfrac1{4!} + \dots) = (\cosh 1)I$ và các lũy thừa bậc lẻ cho $(\sinh 1)(A + B)$. Vậy $e^{A+B} = \begin{bmatrix} \cosh 1 & \sinh 1 \\ \sinh 1 & \cosh 1 \end{bmatrix} \approx \begin{bmatrix} 1.543 & 1.175 \\ 1.175 & 1.543 \end{bmatrix}$.
3. Các phần tử $(1, 1)$ là $2$ và $1.543$, nên $e^{A+B} \ne e^Ae^B$. Bây giờ giả sử $AB = BA$. Khi đó $B$ giao hoán với mọi lũy thừa của $A$, với mọi tổng riêng của chuỗi của $e^{tA}$, và do đó với $e^{tA}$. Đặt $X(t) = e^{tA}e^{tB}$. Theo quy tắc đạo hàm của tích và @thm:linear-ode,
$$ X'(t) = Ae^{tA}e^{tB} + e^{tA}Be^{tB} = (A + B)X(t), $$
và $X(0) = I$. Vậy cột $j$ của $X$ là nghiệm của $\mathbf{x}' = (A + B)\mathbf{x}$ với $\mathbf{x}(0) = \mathbf{e}_j$. Cột $j$ của $e^{t(A+B)}$ là nghiệm của cùng bài toán đó, và theo tính duy nhất trong @thm:linear-ode, hai cột bằng nhau.
:::

::: solution exr:mk-mixing
1. Chương trình dừng sau 62 bước với xích thành phố và sau 27 bước với xích thời tiết.
2. Với xích thành phố, $\mathbf{x}_k - \mathbf{x}_{k+1} = 0.7^k(I - P)(\mathbf{x}_0 - \mathbf{q})$, có độ lớn $0.2 \cdot 0.7^k$. Vòng lặp dừng ở bước $k + 1$ khi $0.2 \cdot 0.7^k \le 10^{-10}$, nên $k \ge 60.04$, và nó trả về 62. Với xích thời tiết, độ lớn là $0.4^k$ và $k \ge 25.1$, nên nó trả về 27. Trị $|\lambda_2|$ nhỏ hơn cho xích nhanh hơn.
3. Ở đây $P^2 = \begin{bmatrix} 0.75 & 0.5 \\ 0.25 & 0.5 \end{bmatrix}$ có các phần tử dương, nên xích là chính quy. Các trị riêng là 1 và $-0.5$. Các hiệu có độ lớn $0.5^k$, nên số bước là 35. Các trạng thái nhảy từ phía này sang phía kia của $\mathbf{q} = (\tfrac23, \tfrac13)$, vì $\lambda_2$ âm.
:::

::: hint exr:lap-matrix-tree
1. Tam giác có 3 cây khung, và $\det\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix} = 3$. Chu trình 4 đỉnh có 4 cây khung, mỗi cây ứng với một cạnh bị bỏ đi, và ma trận Laplace rút gọn có định thức 4. Hình vuông có một đường chéo có 8 cây khung: trong 10 tập gồm 3 cạnh, chỉ có hai tam giác là không đạt.
2. Nếu $n - 1$ cạnh của $S$ không tạo thành một cây khung, chúng để lại một thành phần liên thông không chứa đỉnh $i$; các cột của $B_S$ ứng với các đỉnh của thành phần đó có tổng bằng $\mathbf{0}$. Nếu chúng tạo thành một cây, một lá $v \ne i$ có đúng một phần tử $\pm 1$ trong cột của nó; hãy khai triển theo cột đó và bỏ lá đi.
3. Với đồ thị đầy đủ, $L_0 = nI - J$ có cỡ $n - 1$, có trị riêng $n$ (bội $n - 2$) và 1 (bội 1).
:::

::: hint exr:mk-random-surfer
1. Dùng một bộ sinh số ngẫu nhiên như `math/rand/v2`. Sai số của các tỉ lệ giảm như $1/\sqrt{N}$ với $N$ bước, nên $10^6$ bước cho khoảng ba chữ số đúng, kém xa phương pháp lũy thừa.
2. Với $\alpha = 0.99$, người lướt web ở lại rất lâu trong nhóm các trang 5 đến 8 trước khi nhảy. Số lần ghé thăm trong một lần chạy ngắn phụ thuộc vào nơi nó bắt đầu, và bạn cần nhiều bước hơn rất nhiều.
3. Đếm số lần ghé thăm trang $i$ rồi chia cho số bước. Tỉ lệ kỳ vọng sau $N$ bước là trung bình của thành phần thứ $i$ của $\mathbf{x}_0, G\mathbf{x}_0, \dots, G^{N-1}\mathbf{x}_0$, và các trạng thái này dần tới $\mathbf{r}$. Việc tỉ lệ của một cuộc dạo dài duy nhất cũng dần tới $r_i$ là luật số lớn cho xích Markov, một kết quả của lý thuyết xác suất.
:::
