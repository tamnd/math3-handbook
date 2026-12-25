---
title: "Các bài toán không lồi lành tính"
source: content/C4-optimization/12-nonconvex/06-ncvx-benign.md
source_hash: "9beb9fdb"
translator: agent
reviewed_by: ""
---

Các định lý của @sec:ncvx-escape tìm ra điểm dừng bậc hai. Với một số bài toán không lồi, như vậy là đủ, vì mọi điểm dừng bậc hai đều là điểm cực tiểu toàn cục. Mục này đặt tên cho tính chất đó và chứng minh nó cho vectơ riêng chính, ví dụ lâu đời nhất.

## Hàm lành tính

::: definition def:ncvx-benign (Hàm lành tính)
Một hàm $f \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^2$ là một **hàm lành tính** nếu mọi điểm cực tiểu địa phương của $f$ đều là điểm cực tiểu toàn cục và mọi điểm tới hạn khác của $f$ đều là điểm yên ngựa ngặt.
:::

::: lean def:ncvx-benign
:::

Trên một hàm lành tính có các điểm tới hạn cô lập, @thm:ncvx-saddle-measure-zero nói rằng phương pháp hạ gradient từ một điểm xuất phát ngẫu nhiên, nếu hội tụ, thì hội tụ tới một điểm cực tiểu toàn cục với xác suất $1$. Hàm @eq:ncvx-saddle là lành tính. Mọi hàm lồi thuộc lớp $C^2$ có điểm cực tiểu cũng vậy, vì mọi điểm tới hạn của nó đều là điểm cực tiểu toàn cục. Hàm $x^4 - x^2$ là lành tính, vì $f''(0) = -2$ làm cho điểm cực đại địa phương $0$ của nó là một điểm yên ngựa ngặt theo nghĩa của @def:ncvx-strict-saddle. Hàm $x^3$ thì không, vì điểm tới hạn $0$ của nó không phải điểm cực tiểu cũng không phải yên ngựa ngặt.

## Vectơ riêng chính

Cho $A$ là một ma trận đối xứng cỡ $n \times n$. [[rayleigh-quotient|Thương Rayleigh]] trên mặt cầu đơn vị $S^{n-1} = \{ x : \lVert x \rVert = 1 \}$ là $R(x) = x^{\mathsf T} A x$. Theo @thm:rayleigh, giá trị lớn nhất của nó là trị riêng lớn nhất, đạt tại một vectơ riêng đơn vị. Mặt cầu không lồi, nhưng bài toán vẫn lành tính.

Một điểm $x$ của mặt cầu là một điểm tới hạn của $R$ trên mặt cầu nếu đạo hàm của $R$ dọc theo mọi đường cong trên mặt cầu đi qua $x$ bằng $0$ tại $x$. Các vectơ tiếp xúc tại $x$ là các $d$ với $\langle d, x \rangle = 0$, và đạo hàm theo $d$ là $\langle 2Ax, d \rangle$. Vậy $x$ là điểm tới hạn khi và chỉ khi $2Ax$ là một bội của $x$, tức là khi $x$ là một [[eigenvector|vectơ riêng]]. Phần của $2Ax$ tiếp xúc với mặt cầu,
$$ \nabla_S R(x) = 2 \big( Ax - R(x) x \big) , $$ {#eq:ncvx-sphere-gradient}
là gradient của $R$ trên mặt cầu. Ta kiểm tra bậc hai dọc theo các đường tròn lớn: một điểm tới hạn $x$ là một yên ngựa ngặt của bài toán cực đại hóa nếu có một đường tròn lớn nào đó đi qua $x$ mà trên đó $R$ có đạo hàm bậc hai dương tại $x$.

::: theorem thm:ncvx-rayleigh-landscape (Thương Rayleigh là lành tính) {lean="none: các điểm tới hạn trên mặt cầu cần nhân tử Lagrange và định lý phổ ở một dạng dài để dùng"}
Cho $A$ đối xứng với các trị riêng phân biệt $\lambda_1 > \lambda_2 > \dots > \lambda_n$ và các vectơ riêng đơn vị $v_1, \dots, v_n$. Trên mặt cầu đơn vị:

1. các điểm tới hạn của $R(x) = x^{\mathsf T} A x$ là $2n$ điểm $\pm v_i$;
2. các điểm $\pm v_1$ là các điểm cực đại toàn cục, và $\pm v_n$ là các điểm cực tiểu toàn cục;
3. với $i > 1$, dọc theo đường tròn lớn $\cos \theta \, v_i + \sin \theta \, v_1$ đạo hàm bậc hai của $R$ tại $\theta = 0$ là $2(\lambda_1 - \lambda_i) > 0$, nên $\pm v_i$ là một yên ngựa ngặt của bài toán cực đại hóa và không phải điểm cực đại địa phương.

Vậy mỗi điểm cực đại địa phương của $R$ trên mặt cầu đều là toàn cục.
:::

Dưới đây là hướng chứng minh, và @exr:ncvx-rayleigh-landscape-proof yêu cầu các chi tiết.

1. Các điểm tới hạn là các vectơ riêng đơn vị, theo @eq:ncvx-sphere-gradient. Các trị riêng phân biệt, nên mỗi không gian riêng là một đường thẳng, cắt mặt cầu tại hai điểm.
2. Phần 2 là @thm:rayleigh.
3. Cho $u$ là một vectơ đơn vị với $u \perp v_i$, và đặt $\gamma(\theta) = \cos \theta \, v_i + \sin \theta \, u$. Vì $v_i^{\mathsf T} A u = \lambda_i v_i^{\mathsf T} u = 0$,
$$ R(\gamma(\theta)) = \lambda_i \cos^2 \theta + (u^{\mathsf T} A u) \sin^2 \theta = \lambda_i + (u^{\mathsf T} A u - \lambda_i) \sin^2 \theta . $$
Đạo hàm bậc hai tại $0$ là $2(u^{\mathsf T} A u - \lambda_i)$. Với $u = v_1$ nó bằng $2(\lambda_1 - \lambda_i)$.

Cùng phép tính đó với $u = v_n$ cho thấy $\pm v_i$ với $i < n$ không phải điểm cực tiểu địa phương. Với bài toán cực tiểu hóa $R$, vai trò của $v_1$ và $v_n$ đổi chỗ cho nhau, và bài toán đó cũng lành tính. @fig:ncvx-rayleigh minh họa trường hợp $n = 3$.

::: figure fig:ncvx-rayleigh {fig=c4-ncvx-rayleigh width=1}
Thương Rayleigh của ma trận $A$ với các hàng $(2, 1, 0)$, $(1, 3, 1)$ và $(0, 1, 4)$ trên mặt cầu đơn vị, nhìn từ hai phía đối diện. Các trị riêng là $3 + \sqrt3$, $3$ và $3 - \sqrt3$. Các đường mức là những đường cong khép kín bao quanh các điểm cực đại $\pm v_1$ và các điểm cực tiểu $\pm v_3$. Mức $R = 3$ gồm hai đường tròn lớn cắt nhau tại các điểm yên ngựa $\pm v_2$.
:::

## Phương pháp lũy thừa như phương pháp tăng gradient

Phương pháp tăng gradient có chiếu trên mặt cầu đi một bước $t$ theo @eq:ncvx-sphere-gradient rồi quay về mặt cầu: $x \leftarrow y/\lVert y \rVert$ với $y = x + 2t(Ax - R(x)x)$. Cho $R(x) > 0$, và lấy bước $t = 1/(2R(x))$. Khi đó $y = Ax/R(x)$, và bước lặp là $x \leftarrow Ax/\lVert Ax \rVert$, tức phương pháp lũy thừa.

::: algorithm alg:ncvx-power (Phương pháp lũy thừa) {lean="none: thủ tục làm việc với các số dấu phẩy động và một dung sai, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: một ma trận đối xứng $A$, một điểm xuất phát $x_0 \ne 0$ và một dung sai $\varepsilon > 0$.
1. đặt $x = x_0/\lVert x_0 \rVert$
2. lặp lại:
3. | đặt $y = Ax$ và $R = x^{\mathsf T} y$
4. | nếu $\lVert y - R x \rVert \le \varepsilon$, trả về $R$ và $x$
5. | đặt $x = y/\lVert y \rVert$
:::

Phép kiểm tra ở dòng 4 là một nửa chuẩn của gradient @eq:ncvx-sphere-gradient. Hàm `Power` thực hiện các dòng 3 đến 5:

```go file=examples/C4/nonconvex/nonconvex.go region=power
y := mul(A, x)
r := proximal.Dot(x, y)
res := 0.0
for i := range y {
    res += (y[i] - r*x[i]) * (y[i] - r*x[i])
}
if math.Sqrt(res) <= tol {
    return r, x, k
}
x = unit(y)
```

Với ma trận của @fig:ncvx-rayleigh, vectơ riêng chính có hướng của $(1, 1 + \sqrt3, 2 + \sqrt3)$. Từ $x_0 = (1, 0, 0)$ với $\varepsilon = 10^{-12}$, phương pháp lũy thừa dừng sau $65$ bước với $R = 4.732050807569$, và phương pháp tăng gradient với bước cố định $t = 0.1$ dừng sau $71$ bước (`TestPower`). Cả hai khớp với vectơ riêng tới $10^{-10}$. Phương pháp lũy thừa thu nhỏ phần theo $v_i$ đi một hệ số $\lambda_i/\lambda_1$ ở mỗi bước, ở đây tệ nhất là $3/(3 + \sqrt3) \approx 0.634$.

Các điểm yên ngựa có đa tạp ổn định. Một điểm xuất phát với $\langle x_0, v_1 \rangle = 0$ giữ nguyên $\langle x, v_1 \rangle = 0$, và nếu thêm $\langle x_0, v_2 \rangle \ne 0$, phương pháp lũy thừa hội tụ tới $\pm v_2$. Tập này có độ đo không trên mặt cầu, nên một điểm xuất phát ngẫu nhiên tránh được nó.

## Phân tích thành phần chính

Cho $y_1, \dots, y_m \in \mathbb{R}^n$ là dữ liệu với trung bình $\bar y$, và cho $S$ là [[sample-covariance|ma trận hiệp phương sai mẫu]] của chúng. [[principal-direction|Hướng chính]] thứ nhất là một vectơ đơn vị $u$ cực đại hóa phương sai $u^{\mathsf T} S u$ của dữ liệu đã chiếu. Đây là bài toán của @thm:ncvx-rayleigh-landscape với $A = S$. Vậy phân tích thành phần chính là một bài toán không lồi, lành tính khi các trị riêng của $S$ phân biệt, và phương pháp lũy thừa giải được nó từ hầu hết mọi điểm xuất phát.

## Phân tích nhân tử hạng thấp

Cho $M$ là một ma trận cỡ $m \times n$ và $r \ge 1$. Viết một ma trận có hạng không quá $r$ dưới dạng $UV^{\mathsf T}$, với $U$ cỡ $m \times r$ và $V$ cỡ $n \times r$, rồi cực tiểu hóa
$$ f(U, V) = \lVert U V^{\mathsf T} - M \rVert_F^2 . $$ {#eq:ncvx-factorization}
Định lý Eckart-Young-Mirsky cho giá trị cực tiểu: phân tích giá trị kỳ dị bị cắt cụt $M_r = \sum_{i \le r} \sigma_i u_i v_i^{\mathsf T}$. Hàm $f$ không lồi, và các điểm cực tiểu của nó không cô lập: $(UG, VG^{-\mathsf T})$ có cùng giá trị với mọi ma trận khả nghịch $G$ cỡ $r \times r$.

::: proposition prop:ncvx-baldi-hornik (Baldi và Hornik) {lean="none: Mathlib không có kết quả về cảnh quan của phân tích ma trận thành tích, và chứng minh cần phân tích giá trị kỳ dị"}
Cho các giá trị kỳ dị khác không của $M$ phân biệt, và cho $r$ không vượt quá hạng của $M$. Mọi điểm cực tiểu địa phương $(U, V)$ của @eq:ncvx-factorization đều là điểm cực tiểu toàn cục, với $UV^{\mathsf T} = M_r$. Tại mọi điểm tới hạn khác, $UV^{\mathsf T} = \sum_{i \in I} \sigma_i u_i v_i^{\mathsf T}$ với một tập $I$ gồm không quá $r$ chỉ số khác $\{1, \dots, r\}$, và điểm đó là một điểm yên ngựa.
:::

P. Baldi và K. Hornik chứng minh điều này năm 1989, dưới các điều kiện không suy biến, cho một mạng nơ-ron với một lớp ẩn gồm $r$ đơn vị tuyến tính, được huấn luyện bằng bình phương tối thiểu [@baldi1989]. Mạng này ánh xạ một đầu vào $z$ thành $UV^{\mathsf T} z$. Với các đầu vào có hiệp phương sai mẫu là ma trận đơn vị, sai số của mạng là @eq:ncvx-factorization sai khác một hằng số, với $M$ là hiệp phương sai chéo của các đầu ra và các đầu vào. Trường hợp $m = n = r = 1$ cho thấy cấu trúc này. Hàm $f(u, v) = (uv - 1)^2$ có gradient $2(uv - 1)(v, u)$, nên các điểm tới hạn của nó là hypebol $uv = 1$, tất cả đều là điểm cực tiểu toàn cục, và gốc tọa độ. Ma trận Hesse tại gốc có các hàng $(0, -2)$ và $(-2, 0)$, với các trị riêng $2$ và $-2$, nên gốc tọa độ là một yên ngựa ngặt. Trên đường thẳng $u = -v$ gradient hướng dọc theo đường thẳng, về phía gốc với các bước nhỏ: đường thẳng này là đa tạp ổn định. @fig:ncvx-factorization vẽ các đường đi.

::: figure fig:ncvx-factorization {fig=c4-ncvx-factorization width=0.8}
Hàm $f(u, v) = (uv - 1)^2$ trong hình vuông $[-2.2, 2.2]^2$. Hypebol nét đậm $uv = 1$ là tập các điểm cực tiểu toàn cục. Các đường mảnh là các đường mức $uv = k$ với $k = -2$, $-0.75$, $0.25$, $2$ và $3.5$, và các trục tọa độ là một phần của mức $f = 1$ đi qua điểm yên ngựa ngặt tại gốc. Các quỹ đạo của phương pháp hạ gradient với bước $0.05$ từ mười hai điểm xuất phát ngẫu nhiên trong $[-2, 2]^2$, với hạt giống $7$, đều kết thúc trên hypebol. Chỉ các điểm xuất phát trên đường thẳng $u = -v$ mới đi tới điểm yên ngựa.
:::

## Các bài toán lành tính khác

Một số bài toán trong xử lý tín hiệu và thống kê là lành tính với xác suất cao khi dữ liệu ngẫu nhiên và dồi dào. Trong khôi phục pha, cần khôi phục một vectơ $x \in \mathbb{C}^n$ từ bình phương môđun $\lvert a_j^* x \rvert^2$ của $m$ phép đo. J. Sun, Q. Qu và J. Wright chứng minh năm 2018 rằng với $a_j$ Gauss phức và $m$ cỡ $n \log^3 n$, hàm bình phương tối thiểu là lành tính với xác suất cao, với các điểm cực tiểu toàn cục $x e^{i\phi}$ [@sun2018]. R. Ge, J. D. Lee và T. Ma chứng minh năm 2016 rằng bài toán điền khuyết ma trận ở dạng nhân tử không có điểm cực tiểu địa phương xấu, dưới các điều kiện về ma trận và mẫu [@ge2016]. Hàm tổn thất của một mạng nơ-ron với các đơn vị phi tuyến nói chung có các điểm cực tiểu địa phương xấu, và vì sao các phương pháp gradient huấn luyện tốt các mạng lớn vẫn là một câu hỏi mở.

::: check chk:ncvx-benign
Cho $A = \operatorname{diag}(3, 2, 1)$. Tìm các điểm tới hạn của $R$ trên mặt cầu đơn vị và các đạo hàm bậc hai của $R$ tại $v_2 = (0, 1, 0)$ dọc theo các đường tròn lớn hướng về $v_1$ và hướng về $v_3$. Chạy một bước của phương pháp lũy thừa từ $x_0 = (1, 1, 1)/\sqrt3$. Phần theo $v_2$, so với phần theo $v_1$, bị thu nhỏ đi một hệ số bằng bao nhiêu?
:::
