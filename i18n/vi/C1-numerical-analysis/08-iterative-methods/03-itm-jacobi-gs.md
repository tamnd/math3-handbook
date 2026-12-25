---
title: Jacobi và Gauss-Seidel
source: content/C1-numerical-analysis/08-iterative-methods/03-itm-jacobi-gs.md
source_hash: "412f6d79"
translator: agent
reviewed_by: ""
---

Xét một phương trình của bài toán mẫu, tại điểm lưới $(i, j)$:
$$ 4 u_{ij} - u_{i - 1, j} - u_{i + 1, j} - u_{i, j - 1} - u_{i, j + 1} = h^{2} f_{ij} . $$
Phương pháp đơn giản nhất giải mỗi phương trình theo ẩn của chính nó, với các phỏng đoán hiện tại thay cho các điểm lân cận. Phương pháp thứ hai dùng mỗi giá trị mới ngay khi nó được biết.

## Phép lặp Jacobi

Viết $A = D - L - U$, trong đó $D$ là đường chéo của $A$, $-L$ là phần dưới đường chéo và $-U$ là phần trên đường chéo. Với bài toán mẫu, $D = (4/h^{2}) I$, còn $L$ và $U$ chứa các phần tử $1/h^{2}$ nối một điểm với các điểm lân cận đứng trước và đứng sau nó theo thứ tự từng hàng.

::: definition def:itm-jacobi (Phép lặp Jacobi)
Cho $A$ có đường chéo khác không. **Phép lặp Jacobi** là phép lặp của phép tách $M = D$, $N = L + U$:
$$ x_{k + 1} = D^{-1} \bigl( (L + U) x_k + b \bigr) , \qquad (x_{k + 1})_i = \frac{1}{a_{ii}} \Bigl( b_i - \sum_{j \ne i} a_{ij} (x_k)_j \Bigr) . $$ {#eq:itm-jacobi}
Ma trận lặp của nó là $G_J = D^{-1}(L + U) = I - D^{-1} A$.
:::

::: lean def:itm-jacobi
:::

Mỗi thành phần mới chỉ dùng vectơ cũ, nên mọi thành phần có thể được tính cùng lúc. Với bài toán mẫu, giá trị mới là trung bình của bốn giá trị lân cận cũ cộng với $h^{2} f_{ij}/4$:

```go file=examples/C1/iterative/iterative.go region=jacobi
for i := 0; i < m; i++ {
    for j := 0; j < m; j++ {
        k := i*m + j
        s := h2 * b[k]
        if i > 0 {
            s += old[k-m]
        }
        if i < m-1 {
            s += old[k+m]
        }
        if j > 0 {
            s += old[k-1]
        }
        if j < m-1 {
            s += old[k+1]
        }
        x[k] = s / 4 // all four neighbours from the previous step
    }
}
```

Ví dụ: với
$$ A = \begin{pmatrix} 4 & -1 & 0 \\ -1 & 4 & -1 \\ 0 & -1 & 4 \end{pmatrix} , \qquad b = \begin{pmatrix} 3 \\ 2 \\ 3 \end{pmatrix} , \qquad x_0 = 0 , $$
nghiệm là $(1, 1, 1)$. Phép lặp Jacobi cho $x_1 = (0.75, 0.5, 0.75)$, rồi $x_2 = (0.875, 0.875, 0.875)$, rồi $x_3 = (0.96875, 0.9375, 0.96875)$. Sai số giảm khoảng $\rho(G_J) = \sqrt{2}/4 \approx 0.35$ lần sau mỗi bước.

Phản ví dụ: ma trận $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ khả nghịch, nhưng phép lặp Jacobi không xác định với nó, vì $D = 0$ không khả nghịch. Hãy đổi chỗ hai hàng trước.

Khi nào phép lặp Jacobi hội tụ? Một trường hợp dễ là các ma trận [chéo trội]{.idx} của Chương 7 (@def:dls-diagonally-dominant).

::: theorem thm:itm-jacobi-dominant (Phép lặp Jacobi hội tụ với các ma trận chéo trội)
Nếu $A$ chéo trội ngặt theo hàng thì $\lVert G_J \rVert_\infty < 1$, và phép lặp Jacobi hội tụ với mọi điểm xuất phát, với $\lVert e_k \rVert_\infty \le \lVert G_J \rVert_\infty^{k} \lVert e_0 \rVert_\infty$.
:::

::: proof
Các phần tử của $G_J = I - D^{-1} A$ bằng $0$ trên đường chéo và bằng $-a_{ij}/a_{ii}$ ngoài đường chéo. Chuẩn $\infty$ là tổng hàng lớn nhất của các giá trị tuyệt đối (@prop:man-norm-formulas):
$$ \lVert G_J \rVert_\infty = \max_i \sum_{j \ne i} \frac{\lvert a_{ij} \rvert}{\lvert a_{ii} \rvert} < 1 , $$
theo tính chéo trội ngặt. Khi đó $\lVert e_k \rVert_\infty = \lVert G_J^{k} e_0 \rVert_\infty \le \lVert G_J \rVert_\infty^{k} \lVert e_0 \rVert_\infty$.
:::

::: lean thm:itm-jacobi-dominant
:::

::: pitfall pit:itm-weak-dominance
Bài toán mẫu không chéo trội ngặt. Tại một điểm có bốn điểm lân cận bên trong, $\lvert a_{ii} \rvert = 4/h^{2}$ bằng tổng của các phần tử còn lại, và định lý chỉ cho $\lVert G_J \rVert_\infty = 1$. Phép lặp Jacobi có hội tụ trên bài toán mẫu, nhưng ta cần các trị riêng để thấy điều đó. Nói chung, tính xác định dương cũng không giúp được: phép lặp Jacobi có thể phân kỳ với một ma trận đối xứng xác định dương (@exr:itm-jacobi-spd-diverges).
:::

## Phép lặp Gauss-Seidel

Vòng quét Jacobi bỏ phí thông tin. Khi nó đến ẩn $x_i$, nó đã tính các giá trị mới của $x_1, \dots, x_{i - 1}$, nhưng nó lại dùng các giá trị cũ.

::: definition def:itm-gauss-seidel (Phép lặp Gauss-Seidel)
Cho $A$ có đường chéo khác không. **Phép lặp Gauss-Seidel** là phép lặp của phép tách $M = D - L$, $N = U$:
$$ (x_{k + 1})_i = \frac{1}{a_{ii}} \Bigl( b_i - \sum_{j < i} a_{ij} (x_{k + 1})_j - \sum_{j > i} a_{ij} (x_k)_j \Bigr) , \qquad i = 1, \dots, n . $$ {#eq:itm-gauss-seidel}
Ma trận lặp của nó là $G_{GS} = (D - L)^{-1} U$.
:::

::: lean def:itm-gauss-seidel
:::

Dưới dạng ma trận, $(D - L) x_{k + 1} = U x_k + b$, một hệ tam giác dưới. Trong thực tế, ta ghi đè $x$ tại chỗ và chỉ cần một vectơ. Kết quả phụ thuộc vào thứ tự của các ẩn. Mã Go của mục tiếp theo với $\omega = 1$ là phép lặp Gauss-Seidel theo thứ tự từng hàng.

Ví dụ: trên hệ $3 \times 3$ ở trên, phép lặp Gauss-Seidel cho $x_1 = (0.75, 0.6875, 0.921875)$ và $x_2 = (0.921875, 0.9609375, 0.990234375)$. Sai số sau hai bước khoảng $0.08$, so với $0.125$ của phép lặp Jacobi.

Phản ví dụ: phép lặp Gauss-Seidel không phải là một phương pháp đối xứng. Với $A$ đối xứng, $M = D - L$ của nó không đối xứng, và một vòng quét theo thứ tự ngược lại cho một kết quả khác. Một vòng quét xuôi tiếp theo bởi một vòng quét ngược là phương pháp [Gauss-Seidel đối xứng]{.idx}.

::: proposition prop:itm-gauss-seidel-spd (Phép lặp Gauss-Seidel hội tụ với các ma trận xác định dương) {lean="none: chứng minh cần chuẩn năng lượng của một ma trận xác định dương và bán kính phổ của một ma trận, và nó dài"}
Nếu $A$ là ma trận thực đối xứng xác định dương thì $\rho(G_{GS}) < 1$, và phép lặp Gauss-Seidel hội tụ với mọi điểm xuất phát.
:::

::: proof
Vì $A$ đối xứng, $U = L^{\mathsf T}$. Các phần tử đường chéo $a_{ii} = e_i^{\mathsf T} A e_i$ dương. Cho $\lambda$ là một trị riêng của $G_{GS} = (D - L)^{-1} L^{\mathsf T}$ với một vectơ riêng phức $v \ne 0$. Khi đó $L^{\mathsf T} v = \lambda (D - L) v$. Nhân bên trái với $v^{*}$ và đặt
$$ \delta = v^{*} D v > 0 , \qquad \alpha = v^{*} L v = a + \mathrm{i} c . $$
Vì $L$ thực, $v^{*} L^{\mathsf T} v = \overline{v^{*} L v} = \bar{\alpha}$, và do đó $\bar{\alpha} = \lambda (\delta - \alpha)$. Ngoài ra
$$ v^{*} A v = v^{*} (D - L - L^{\mathsf T}) v = \delta - \alpha - \bar{\alpha} = \delta - 2a > 0 , $$
vì $A$ xác định dương. Nói riêng, $\delta - a > a$, và $\delta - \alpha \ne 0$, vì $\delta - \alpha = 0$ sẽ kéo theo $a = \delta$ và $\delta - 2a = -\delta < 0$. Vậy $\lambda = \bar{\alpha} / (\delta - \alpha)$, và
$$ \lvert \lambda \rvert^{2} = \frac{a^{2} + c^{2}}{(\delta - a)^{2} + c^{2}} . $$
Tử số nhỏ hơn mẫu số khi và chỉ khi $a^{2} < (\delta - a)^{2}$, tức là $\delta(\delta - 2a) > 0$. Cả hai thừa số đều dương, nên $\lvert \lambda \rvert < 1$.
:::

## Tốc độ trên bài toán mẫu

Với bài toán mẫu, ta có thể tìm chính xác cả hai bán kính phổ, từ một tính chất của thứ tự từng hàng. Gán cho điểm $(i, j)$ [mức]{.idx} $s = i + j$. Một điểm lân cận đứng trước $(i, j)$ trong thứ tự, $(i - 1, j)$ hoặc $(i, j - 1)$, có mức $s - 1$, và một điểm lân cận đứng sau nó có mức $s + 1$. Vậy $L$ nối mỗi mức với mức ngay dưới, và $U$ nối nó với mức ngay trên.

::: proposition prop:itm-model-rates (Jacobi và Gauss-Seidel trên bài toán mẫu) {lean="none: chứng minh cần mọi trị riêng của bài toán mẫu, và thư viện này chỉ có một số trị riêng"}
Với bài toán mẫu với $h = 1/(m + 1)$, theo thứ tự từng hàng,
$$ \rho(G_J) = \cos \pi h , \qquad \rho(G_{GS}) = \cos^{2} \pi h . $$
Chính xác hơn, mọi trị riêng khác không của $G_{GS}$ là bình phương của một trị riêng của $G_J$.
:::

::: proof
Jacobi: $G_J = I - \frac{h^{2}}{4} A_2$ có các vectơ riêng $v_{kl}$ của @prop:itm-laplacian-eigen và các trị riêng
$$ 1 - \sin^{2} \frac{k\pi h}{2} - \sin^{2} \frac{l\pi h}{2} = \frac{\cos k\pi h + \cos l\pi h}{2} , $$
theo $2 \sin^{2} t = 1 - \cos 2t$. Giá trị tuyệt đối lớn nhất đạt tại $k = l = 1$ và tại $k = l = m$, nơi nó bằng $\cos \pi h$, vì $\cos m\pi h = -\cos \pi h$.

Gauss-Seidel: đặt $B_L = D^{-1} L$ và $B_U = D^{-1} U$, sao cho $G_J = B_L + B_U$. Với một số $t \ne 0$, cho $S_t$ là ma trận chéo có phần tử $t^{s}$ tại một điểm có mức $s$. Phần tử $(p, q)$ của $S_t^{-1} B_L S_t$ là $t^{-s_p} (B_L)_{pq} t^{s_q}$. Nó khác không chỉ khi $s_q = s_p - 1$, và khi đó nó bằng $t^{-1} (B_L)_{pq}$. Tương tự, $S_t^{-1} B_U S_t = t B_U$, nên
$$ S_t^{-1} (B_L + B_U) S_t = t^{-1} B_L + t B_U . $$
Do đó $t^{-1} B_L + t B_U$ có cùng các trị riêng với $G_J$ với mọi $t \ne 0$.

Bây giờ cho $\lambda \ne 0$ và chọn $t$ với $t^{2} = \lambda$. Vì $\lambda I - G_{GS} = (D - L)^{-1} \bigl( \lambda (D - L) - U \bigr)$, số $\lambda$ là một trị riêng của $G_{GS}$ đúng khi $\lambda I - \lambda B_L - B_U$ suy biến. Công thức ở trên với $t^{-1}$ thay cho $t$ cho thấy
$$ \lambda B_L + B_U = t \, (t B_L + t^{-1} B_U) = t \, S_{1/t}^{-1} G_J S_{1/t} , $$
nên $\lambda I - \lambda B_L - B_U$ đồng dạng với $t (t I - G_J)$. Do đó $\lambda \ne 0$ là một trị riêng của $G_{GS}$ đúng khi $t$ là một trị riêng của $G_J$. Với $t = -1$, công thức cho thấy $-G_J$ đồng dạng với $G_J$, nên các trị riêng của $G_J$ đi thành từng cặp $\pm \mu$, và việc chọn căn bậc hai nào không quan trọng. Vậy các trị riêng khác không của $G_{GS}$ là các số $\mu^{2}$, và số lớn nhất là $\cos^{2} \pi h$.
:::

Các ma trận có tính chất mức được gọi là [được sắp thứ tự nhất quán]{.idx}. Thứ tự đỏ-đen, đánh số tất cả các điểm có $i + j$ chẵn trước, cũng được sắp thứ tự nhất quán, và kết quả cũng đúng với nó.

Với $h$ nhỏ, $\cos \pi h \approx 1 - \frac{\pi^{2} h^{2}}{2}$ và $\cos^{2} \pi h \approx 1 - \pi^{2} h^{2}$. Một bước Gauss-Seidel có giá trị bằng hai bước Jacobi. Theo @eq:itm-steps, tám chữ số cần khoảng $3.7/h^{2}$ bước Jacobi. Với $m = 16$, $h = 1/17$, công thức cho 1,073 bước, và mã Go cần 1,064 bước Jacobi và 533 bước Gauss-Seidel để giảm phần dư $10^{8}$ lần.

Vì sao các phương pháp này chậm? @fig:itm-smoothing cho thấy phép lặp Jacobi trên bài toán một chiều, trong đó $G_J = I - \frac{h^{2}}{2} A_1$ nhân mode $\sin k\pi x$ với $\cos k\pi h$. Các dao động nhanh tắt sau vài bước. Phần trơn của sai số, với $k = 1$, có hệ số $\cos \pi h \approx 1 - \pi^{2} h^{2}/2$, và nó hầu như không thay đổi.

::: figure fig:itm-smoothing {fig=c1-itm-smoothing width=0.95}
Phép lặp Jacobi trên bài toán mẫu một chiều với $m = 63$ và $b = 0$, sao cho $x_k$ là sai số. Điểm xuất phát là $\sin \pi x + 0.5 \sin 10\pi x + 0.4 \sin 25\pi x$; đường cong màu xám là $\sin \pi x$. Sau 5 bước, mode $k = 25$ có hệ số $\cos^{5}(25\pi/64) < 0.01$, và sau 50 bước, mode $k = 10$ cũng biến mất, nhưng mode trơn vẫn giữ $\cos^{50}(\pi/64) > 0.94$ độ lớn của nó.
:::

Một phương pháp loại bỏ nhanh phần gồ ghề của sai số được gọi là một [bộ làm trơn]{.idx}. Các phương pháp [đa lưới]{.idx} hiệu chỉnh phần sai số trơn còn lại trên một lưới thô hơn, nơi nó trông gồ ghề.

::: pitfall pit:itm-jacobi-high-modes
Phép lặp Jacobi không làm tắt dần mọi mode gồ ghề. Trong @fig:itm-smoothing, các mode với $k$ gần $m$ có hệ số $\cos k\pi h \approx -1$, và chúng đổi dấu sau mỗi bước nhưng giữ nguyên độ lớn. Để dùng làm bộ làm trơn, người ta lấy phương pháp [Jacobi có giảm chấn]{.idx} $x_{k + 1} = x_k + \frac{2}{3} D^{-1}(b - A x_k)$, có các hệ số $1 - \frac{2}{3}(1 - \cos k\pi h)$ nằm trong $[-\frac{1}{3}, \frac{1}{3}]$ với mọi $k > m/2$.
:::

::: check chk:itm-jacobi-gs
1. Làm một bước Jacobi và một bước Gauss-Seidel cho $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} x = \begin{pmatrix} 3 \\ 3 \end{pmatrix}$ từ $x_0 = 0$.
2. Vì sao vòng quét Jacobi có thể chạy song song, còn vòng quét Gauss-Seidel theo thứ tự từng hàng thì không?
3. Bài toán mẫu với $h = 1/101$ cần khoảng bao nhiêu bước Gauss-Seidel để có tám chữ số?
:::
