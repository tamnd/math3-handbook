---
title: "Bài tập"
source: content/C1-numerical-analysis/09-eigenvalue-computation/exercises.md
source_hash: "b957c6d0"
translator: agent
reviewed_by: ""
---

::: exercise exr:evc-power-steps {level=1}
Cho $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, với các giá trị riêng 3 và 1, và $x_0 = (1, 0)^{\mathsf T}$.

1. Thực hiện ba bước của phương pháp lũy thừa, chuẩn hóa mỗi vectơ sao cho phần tử đầu tiên bằng 1, và cho thương Rayleigh của mỗi vectơ.
2. Tính $\tan \angle(x_k, v_1)$ với $k = 0, 1, 2, 3$, trong đó $v_1 = (1, 1)^{\mathsf T}$, và so sánh các tỉ số với @thm:evc-power-rate.
3. So sánh sai số của các thương Rayleigh với @eq:evc-rayleigh-error.
:::

::: exercise exr:evc-rayleigh-vector {level=1}
Cho $A$ là ma trận ba đường chéo $3 \times 3$ có 2 trên đường chéo và 1 ở hai bên, và $x = (1, 1, 1)^{\mathsf T}$. Các giá trị riêng là $2 - \sqrt{2}$, $2$ và $2 + \sqrt{2}$, và $v = (1, \sqrt{2}, 1)^{\mathsf T}$ là một vectơ riêng ứng với $2 + \sqrt{2}$.

1. Tính $R(x)$ và sai số của nó khi dùng làm ước lượng của $2 + \sqrt{2}$.
2. Tính $\sin^{2} \angle(x, v)$ và cận của @thm:evc-rayleigh-symmetric.
3. Ở đây cận xảy ra dấu bằng. Giải thích vì sao.
:::

::: exercise exr:evc-sturm-3x3 {level=1}
Cho $T$ là ma trận của @exr:evc-rayleigh-vector.

1. Tính các phần tử trụ $d_1, d_2, d_3$ và số đếm Sturm tại $x = 0, 1.5, 2.5$ và $4$.
2. Suy ra một khoảng có độ dài nhiều nhất 2 chứa mỗi giá trị riêng, và kiểm tra với các giá trị riêng.
3. Vì sao $x = 1$ là một lựa chọn kém với ma trận này?
:::

::: exercise exr:evc-companion-cubic {level=1}
Cho $p(x) = x^{3} - 2x - 5$, đa thức bậc ba mà Newton đã giải.

1. Viết ma trận đồng hành $C$ của nó.
2. Khai triển $\det(xI - C)$ và kiểm tra rằng nó bằng $p$.
3. Phương pháp Newton cho nghiệm thực $r \approx 2.0946$. Kiểm tra đến bốn chữ số rằng $(1, r, r^{2}) C = r \, (1, r, r^{2})$.
:::

::: exercise exr:evc-condition-triangular {level=2}
Cho $A_\varepsilon = \begin{pmatrix} 1 & 1 \\ \varepsilon & 1 + \delta \end{pmatrix}$ với $\delta = 10^{-3}$.

1. Với $\varepsilon = 0$, tìm các vectơ riêng phải và trái của giá trị riêng 1 và số điều kiện của nó.
2. Tìm các giá trị riêng chính xác của $A_\varepsilon$, và thay đổi bậc một của giá trị riêng 1 theo @prop:evc-condition-first-order.
3. So sánh hai kết quả với $\varepsilon = 10^{-8}$ và $\varepsilon = 10^{-5}$. Khi nào ước lượng bậc một thất bại, và vì sao?
:::

::: exercise exr:evc-inverse-exact {level=2}
Cho $A = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$, với các giá trị riêng 2 và 4, và lấy phép dịch chính xác $\sigma = 2$.

1. Chứng minh rằng phép khử trên $A - \sigma I$ cho $U = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$.
2. Một chương trình thay phần tử trụ bằng không bằng một số nhỏ $\eta$. Giải $(A - \sigma I) y = (1, 0)^{\mathsf T}$ với các nhân tử này, và tìm góc giữa $y$ và vectơ riêng $(1, -1)^{\mathsf T}$.
3. Dùng Mục 3 giải thích vì sao một bước là đủ, dù $\eta$ nhỏ đến đâu.
:::

::: exercise exr:evc-power-opposite {level=2}
Cho $A = \operatorname{diag}(1, -1, \frac{1}{2})$ và $x_0 = (1, 1, 1)^{\mathsf T}$.

1. Tìm $x_k$ của phương pháp lũy thừa, và các giới hạn của các vectơ lặp chẵn và lẻ. Có giới hạn nào là vectơ riêng không?
2. Chứng minh rằng $R(x_k) \to 0$, mà 0 không là giá trị riêng.
3. Thay vào đó, chạy phương pháp lũy thừa trên $A + I$. Nó tìm được gì, và với tốc độ nào?
:::

::: exercise exr:evc-jacobi-rotation {level=2}
Cho $A$ là ma trận của @exr:evc-rayleigh-vector.

1. Thực hiện phép quay Jacobi trong mặt phẳng $(1, 2)$ theo @eq:jacobi-angle, và viết $A' = J^{\mathsf T} A J$.
2. Kiểm tra rằng $\operatorname{off}(A')^{2} = \operatorname{off}(A)^{2} - 2 a_{12}^{2}$.
3. Giải thích vì sao phép quay tiếp theo, trong mặt phẳng $(1, 3)$, làm phần tử $(1, 2)$ khác không trở lại.
:::

::: exercise exr:evc-qr-by-hand {level=2}
Cho $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$.

1. Thực hiện bằng tay một bước QR không dịch, với $Q = \frac{1}{\sqrt{5}} \begin{pmatrix} 2 & -1 \\ 1 & 2 \end{pmatrix}$, và cho $A_1$.
2. Tìm phép dịch Rayleigh và phép dịch Wilkinson của $A$. Một bước QR với mỗi phép dịch cho kết quả gì?
3. Thực hiện một bước với phép dịch $s = 1.1$. Phần tử $(2, 1)$ giảm theo hệ số nào, và hệ số này so với @prop:evc-inverse-rate thế nào?
:::

::: exercise exr:evc-jordan-3 {level=2}
Cho $J = J_3(0)$, với các số một phía trên đường chéo.

1. Đặt $\varepsilon$ vào phần tử $(3, 1)$. Tìm đa thức đặc trưng và các giá trị riêng.
2. Với $\varepsilon = 10^{-9}$, so sánh độ lớn của chúng với cận của @prop:evc-jordan-perturbation.
3. Thay vào đó, đặt $\varepsilon$ vào phần tử $(2, 1)$. Bây giờ các giá trị riêng di chuyển bao xa?
:::

::: exercise exr:evc-rqi-quadratic {level=3}
Cho $A$ là một ma trận thực $n \times n$ có một giá trị riêng thực đơn $\lambda$, vectơ riêng phải đơn vị $v$ và vectơ riêng trái $w$.

1. Chứng minh rằng $R(v + e) - \lambda = O(\lVert e \rVert)$, và cho một ví dụ $2 \times 2$ trong đó sai số không phải là $O(\lVert e \rVert^{2})$.
2. Chứng minh rằng thương hai phía $(w + f)^{\mathsf T} A (v + e) / (w + f)^{\mathsf T} (v + e)$ có sai số $O(\lVert e \rVert \lVert f \rVert)$.
3. Từ phần 1 và chứng minh của @thm:evc-rqi-cubic, suy ra rằng phép lặp thương Rayleigh hội tụ ít nhất bậc hai gần $v$, khi $A$ chéo hóa được.
:::

::: exercise exr:evc-qr-two {level=3}
Cho $A$ là ma trận đối xứng thực $2 \times 2$ với các giá trị riêng $\lambda_1 > \lambda_2 > 0$, và chạy QR không dịch với đường chéo dương trong mỗi $R_k$.

1. Gọi $\theta_k$ là góc giữa cột đầu tiên của $\bar Q_k$ và vectơ riêng đơn vị $v_1$. Chứng minh rằng phần tử $(2, 1)$ của $A_k$ có độ lớn $(\lambda_1 - \lambda_2) \sin \theta_k \cos \theta_k$.
2. Suy ra rằng ở giới hạn, nó giảm theo hệ số $\lambda_2 / \lambda_1$ mỗi bước.
3. Kiểm tra công thức trên @exr:evc-qr-by-hand với $k = 1$ và $2$.
:::

::: exercise exr:evc-sturm-interlacing {level=3}
Cho $T$ là ma trận ba đường chéo đối xứng với mọi $b_i \ne 0$.

1. Chứng minh rằng $q_{i - 1}$ và $q_i$ của @eq:evc-sturm không có không điểm chung.
2. Suy ra rằng các không điểm của $q_{i - 1}$ nằm ngặt giữa các không điểm của $q_i$.
3. Suy ra rằng các giá trị riêng của $T$ phân biệt.
:::

::: exercise exr:evc-gershgorin-sturm {level=3}
Cho $T$ là ma trận của @fig:evc-sturm, với đường chéo $(2, -1, 3, 0, 1, 4)$ và các phần tử ngoài đường chéo bằng 1.

1. Tìm các khoảng Gershgorin và hợp của chúng.
2. Tính $\nu(0)$ và $\nu(2.1)$ bằng các phần tử trụ, và suy ra có bao nhiêu giá trị riêng nằm trong $[0, 2.1]$.
3. Từ hợp đó, cần nhiều nhất bao nhiêu bước chia đôi để có cả sáu giá trị riêng chính xác đến $10^{-12}$? Giải thích các bước đầu có thể được dùng chung giữa các giá trị riêng như thế nào.
:::

::: exercise exr:evc-francis {level=4 source=francis1961}
Làm theo bài báo của Francis về phép biến đổi QR. Mô tả cách ông áp dụng hai phép dịch $s$ và $\bar s$ trong số học thực mà không lập $H - sI$, và phát biểu kết quả làm cho bước ẩn này bằng bước tường minh. Giải thích vì sao ông đưa ma trận về dạng Hessenberg trước, và so sánh phép kiểm tra hội tụ của ông với phép kiểm tra trong `Eig`.
:::

::: exercise exr:evc-mises {level=4 source=misespollaczek1929}
Làm theo bài báo của von Mises và Pollaczek-Geiringer. Những bài toán nào đã dẫn họ đến phương pháp lũy thừa, họ giả thiết gì về ma trận, và họ chứng minh được gì về sự hội tụ của nó? So sánh phát biểu của họ với @thm:evc-power-rate.
:::

::: exercise exr:evc-roots-compute {level=2 compute=true}
Dùng `Roots` từ gói Go của chương này.

1. Tính các nghiệm của $x^{20} - 1$ và khoảng cách của chúng đến đường tròn đơn vị.
2. Tính các nghiệm của đa thức Wilkinson @eq:flp-wilkinson từ các hệ số của nó trong dấu phẩy động, và cho sai số lớn nhất.
3. Giải thích sự khác nhau giữa hai kết quả bằng các số điều kiện của các nghiệm từ Chương 1, và cho biết `Roots` có đáng bị trách không.
:::

## Cùng trao đổi

- Thuật toán QR tìm mọi giá trị riêng với $O(n^{3})$ flop và có trong mọi thư viện. Khi nào bạn vẫn dùng phương pháp lũy thừa hoặc phép lặp nghịch đảo?
- Một đồng nghiệp tính các giá trị riêng của một ma trận không đối xứng $1000 \times 1000$ và thấy một đám mây điểm thay vì đường tròn như mong đợi. Chương trình có sai không? Bạn sẽ kiểm tra điều gì?
- Phương pháp Jacobi thua thuật toán QR trong thập niên 1960 và quay lại trên các máy song song. Những phương pháp số nào khác đã thay đổi thứ hạng theo phần cứng?
- Dự án nhỏ: viết một chương trình Go tìm mọi giá trị riêng của một ma trận ba đường chéo đối xứng bằng phép chia đôi rồi tìm các vectơ riêng bằng phép lặp nghịch đảo. So sánh thời gian và độ chính xác của nó với `Eig` với $n = 100, 200, 400$.
