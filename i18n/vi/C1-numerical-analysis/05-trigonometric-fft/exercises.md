---
title: "Bài tập"
source: content/C1-numerical-analysis/05-trigonometric-fft/exercises.md
source_hash: "6f87d3b0"
translator: agent
reviewed_by: ""
---

::: exercise exr:tgi-dft-four {level=1}
Cho $N = 4$ và $f = (2, 1, 0, 1)$.

1. Tính bằng tay biến đổi không chuẩn hóa $F_0, \dots, F_3$ của @eq:tgi-coefficients, với $\omega = i$.
2. Viết đa thức nội suy lượng giác $p$ và kiểm tra rằng nó nhận bốn giá trị đã cho.
3. Kiểm tra $\sum_k \lvert F_k \rvert^2 = N \sum_j \lvert f_j \rvert^2$.
:::

::: exercise exr:tgi-three-points {level=1}
Tìm đa thức nội suy lượng giác của các mẫu $(1, 2, 0)$ tại các điểm $0, \frac{2\pi}{3}, \frac{4\pi}{3}$, và viết nó bằng các côsin và sin.
:::

::: exercise exr:tgi-bit-reverse-13 {level=1}
1. Tìm số đảo bit $r(13)$ với $N = 16$ và với $N = 32$.
2. Chứng minh rằng $r(r(j)) = j$ với mọi $j$.
3. Hoán vị đảo bit có bao nhiêu điểm bất động với $N = 16$ và với $N = 32$?
:::

::: exercise exr:tgi-circular-four {level=1}
1. Tính $(1, 2, 3, 4) \circledast (1, 1, 0, 0)$ từ @def:tgi-circular-convolution.
2. Tính các biến đổi của cả hai vectơ, nhân chúng theo từng phần tử rồi biến đổi ngược lại bằng @eq:tgi-inverse. Kiểm tra rằng bạn được cùng vectơ đó.
3. Tính tích chập tuyến tính của hai danh sách $(1, 2, 3, 4)$ và $(1, 1)$, và giải thích sự khác nhau.
:::

::: exercise exr:tgi-alias-trapezoid {level=2}
Cho $f(x) = 1/(2 - \cos x)$, với $c_k = r^{\lvert k \rvert}/\sqrt{3}$ và $r = 2 - \sqrt{3}$.

1. Dùng @eq:tgi-aliasing để chứng minh $\tilde{c}_0 = \frac{1}{\sqrt{3}} \frac{1 + r^{N}}{1 - r^{N}}$.
2. Suy ra sai số của công thức hình thang $T_N$ cho $\int_0^{2\pi} f \, dx = 2\pi/\sqrt{3}$, và đối chiếu nó với các giá trị $3.8 \cdot 10^{-2}$ và $1.9 \cdot 10^{-4}$ với $N = 4$ và $8$ trong @sec:tgi-aliasing.
3. $N$ phải lớn đến đâu để sai số dưới $10^{-12}$?
:::

::: exercise exr:tgi-cos5 {level=2}
Tìm đa thức nội suy lượng giác trên $N = 8$ điểm của mỗi hàm:

1. $\cos 5x$;
2. $\sin 4x$;
3. $\cos 4x$;
4. $\cos 12x + \sin 9x$.
:::

::: exercise exr:tgi-count-1024 {level=2}
Với $N = 1024$:

1. FFT cơ số 2 dùng bao nhiêu phép toán cánh bướm, và bao nhiêu trong số đó có hệ số xoay khác 1?
2. Ước lượng số phép toán dấu phẩy động thực, với 6 cho một phép nhân phức và 2 cho một phép cộng phức.
3. So sánh với tổng trực tiếp, và với tỉ số thời gian đo được trong @sec:tgi-fft.
:::

::: exercise exr:tgi-padding {level=2}
Một tín hiệu độ dài 100 được làm trơn bằng một nhân độ dài 50.

1. $N$ nhỏ nhất để @prop:tgi-zero-padding cho tích chập tuyến tính là bao nhiêu, và hàm Go chọn lũy thừa nào của 2?
2. Giả sử ta dùng $N = 128$. Chứng minh rằng kết quả là $c_j = l_j + l_{j + 128}$, trong đó $l$ là tích chập tuyến tính, và tìm các chỉ số $j$ bị sai.
:::

::: exercise exr:tgi-sin-exact {level=2}
Cho $N = 2n$ chẵn.

1. Chứng minh rằng với $n \ge 2$, đạo hàm phổ của các mẫu của $\sin x$ đúng bằng $\cos x_j$.
2. Với những số nguyên $k \ge 1$ nào thì đạo hàm phổ của các mẫu của $\sin kx$ đúng bằng $k \cos kx_j$?
3. Phương pháp trả về gì với $\sin nx$, và vì sao?
:::

::: exercise exr:tgi-multiply {level=2 compute=true}
Dùng hàm Go `Multiply` của gói `fourier`.

1. Nhân hai số nguyên ngẫu nhiên có 10,000 chữ số và so sánh tích với tích được tính bằng gói `math/big`.
2. In ra khoảng cách lớn nhất giữa một phần tử của tích chập dấu phẩy động và số nguyên gần nhất.
3. Đo thời gian chạy `Multiply` với 10,000 và 100,000 chữ số, và so sánh với chi phí $O(n^2)$ của phương pháp ở trường.
:::

::: exercise exr:tgi-strip {level=3}
Cho $f$ tuần hoàn chu kỳ $2\pi$ và giải tích trong dải $\lvert \operatorname{Im} z \rvert < a$, với $\lvert f(z) \rvert \le M$ ở đó. Chứng minh $\lvert c_k \rvert \le M e^{-a \lvert k \rvert}$, đó là phần đầu của @thm:tgi-geometric. Dùng định lý Cauchy trên một hình chữ nhật có các cạnh $[0, 2\pi]$ và $[0, 2\pi] \mp ib$, $0 < b < a$.
:::

::: exercise exr:tgi-radix-3 {level=3}
Cho $N = 3M$.

1. Tách tổng của $F_k$ theo $j \bmod 3$ và chứng minh $F_k = A_k + \omega_N^{-k} B_k + \omega_N^{-2k} C_k$, trong đó $A$, $B$ và $C$ là các biến đổi độ dài $M$.
2. Viết $F_k$, $F_{k + M}$ và $F_{k + 2M}$ với $0 \le k < M$ theo $A_k$, $\omega_N^{-k} B_k$, $\omega_N^{-2k} C_k$ và $\zeta = e^{-2\pi i/3}$.
3. Với $N = 3^{q}$, đếm số phép nhân với các hệ số xoay, và chứng minh rằng tổng chi phí là $O(N \log N)$.
:::

::: exercise exr:tgi-dct-half-length {level=3}
Cho $g$ là một vectơ thực độ dài $2n$, và đặt $z_l = g_{2l} + i g_{2l + 1}$ với $l = 0, \dots, n - 1$. Cho $Z$, $E$ và $O$ là các biến đổi độ dài $n$ của $z$, của các mẫu chẵn và của các mẫu lẻ của $g$.

1. Chứng minh rằng $E_k = \frac{1}{2}(Z_k + \overline{Z_{n - k}})$ và $O_k = \frac{1}{2i}(Z_k - \overline{Z_{n - k}})$, với $Z_n = Z_0$.
2. Suy ra rằng biến đổi $G$ độ dài $2n$ của $g$, và do đó biến đổi côsin của @prop:tgi-chebyshev-dct, tốn một FFT phức độ dài $n$ và thêm $O(n)$ phép toán.
:::

::: exercise exr:tgi-skew {level=3}
Cho $D$ là ma trận đạo hàm phổ của @prop:tgi-spectral-derivative với $N$ chẵn. Không dùng @eq:tgi-spectral-matrix, hãy chứng minh từ @eq:tgi-spectral-transform rằng

1. $D$ là ma trận thực;
2. $D$ phản đối xứng, $D^{\mathsf T} = -D$;
3. các giá trị riêng của $D$ là $ik$ với $\lvert k \rvert < N/2$ và $0$, và $D$ có hạng $N - 2$.
:::

::: exercise exr:tgi-gauss {level=4 source=heideman1984}
Làm theo bài báo của Heideman, Johnson và Burrus. Mô tả cách Gauss, vào năm 1805, tính đa thức nội suy lượng giác của 12 lần quan sát tiểu hành tinh Juno bằng cách chia chúng thành các nhóm, và viết phương pháp của ông thành một phép tách $N = N_1 N_2$ của @eq:tgi-split.
:::

::: exercise exr:tgi-fft-accuracy {level=4 source=higham2002}
Làm theo sách của Higham. Chứng minh cận @eq:tgi-fft-error cho FFT cơ số 2 trong mô hình chuẩn, với các hệ số xoay được tính có sai số không quá $\mu$.
:::

## Cùng trao đổi

- Các điểm cách đều là lựa chọn tệ nhất cho phép nội suy đa thức và tốt nhất cho phép nội suy lượng giác. Hai bài toán khác nhau ở điểm nào?
- FFT làm cho biến đổi Fourier trở nên rẻ vào năm 1965. Những phép tính nào ngày nay sẽ không thể thực hiện được với tổng trực tiếp?
- Không thể đảo ngược hiện tượng chồng phổ sau khi lấy mẫu. Một thiết bị ghi âm nên làm gì trước khi lấy mẫu?
- Dự án nhỏ: viết một chương trình Go đọc nhiệt độ theo giờ của một tuần, tính đa thức nội suy lượng giác, in ra độ lớn của các hệ số, và tìm thời điểm có nhiệt độ cao nhất giữa các mẫu. Thử nó trên dữ liệu tạo từ một hàm đã biết.
