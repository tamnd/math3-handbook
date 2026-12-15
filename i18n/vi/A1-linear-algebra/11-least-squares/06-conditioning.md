---
title: Tính điều kiện
source: content/A1-linear-algebra/11-least-squares/06-conditioning.md
source_hash: "e80666c2"
translator: agent
reviewed_by: ""
---

Dữ liệu đo có sai số, nên vectơ $\mathbf{b}$ mà bạn dùng không phải là vectơ đúng. Nếu $\mathbf{b}$ thay đổi một chút, nghiệm bình phương tối thiểu $\hat{\mathbf{x}}$ có thể thay đổi bao nhiêu? Lấy các cột $(1, 0, 0)$ và $(0, \varepsilon, 0)$ với một số nhỏ $\varepsilon > 0$. Nghiệm bình phương tối thiểu với $\mathbf{b} = (b_1, b_2, b_3)$ là $\hat{\mathbf{x}} = (b_1, b_2/\varepsilon)$. Khi $b_2$ thay đổi $10^{-6}$ thì $\hat x_2$ thay đổi $10^{-6}/\varepsilon$, tức là bằng $1$ khi $\varepsilon = 10^{-6}$. Cột thứ hai ngắn, nên nghiệm phải lớn thì mới dùng cột này đi tới được $\mathbf{b}$. Mục này đo hiệu ứng đó với mọi $A$.

## $A$ kéo giãn đến mức nào

Với ma trận $A$ cỡ $m \times n$ và một vectơ khác không $\mathbf{x}$ của $\mathbb{R}^n$, tỉ số $\lVert A\mathbf{x} \rVert / \lVert \mathbf{x} \rVert$ cho biết $A$ kéo giãn $\mathbf{x}$ bao nhiêu. Ký hiệu $\sigma_{\max}$ và $\sigma_{\min}$ là giá trị lớn nhất và giá trị nhỏ nhất của tỉ số này trên mọi $\mathbf{x}$ khác không. Các giá trị này tồn tại, và Chương 13 tính chúng như giá trị kỳ dị lớn nhất và giá trị kỳ dị nhỏ nhất của $A$. Nếu các cột độc lập tuyến tính thì $A\mathbf{x} \neq \mathbf{0}$ với $\mathbf{x} \neq \mathbf{0}$, và $\sigma_{\min} > 0$. Tỉ số
$$ \kappa(A) = \frac{\sigma_{\max}}{\sigma_{\min}} \ge 1 $$
là [số điều kiện]{.idx} của $A$. Chương 13 định nghĩa nó bằng các giá trị kỳ dị, và hai định nghĩa trùng nhau. Với ví dụ ở trên, $\lVert A\mathbf{x} \rVert^2 = x_1^2 + \varepsilon^2 x_2^2$, nên $\sigma_{\max} = 1$, $\sigma_{\min} = \varepsilon$ và $\kappa(A) = 1/\varepsilon$ khi $\varepsilon < 1$.

::: proposition prop:lsq-sensitivity (Độ nhạy đối với dữ liệu)
Cho $A$ là ma trận cỡ $m \times n$ có các cột độc lập tuyến tính, và cho $\mathbf{b}$ có hình chiếu $\mathbf{p}$ lên $C(A)$ khác không. Nếu $\mathbf{b}$ đổi thành $\mathbf{b} + \delta\mathbf{b}$, thì nghiệm bình phương tối thiểu đổi từ $\hat{\mathbf{x}}$ thành $\hat{\mathbf{x}} + \delta\hat{\mathbf{x}}$ với
$$ \frac{\lVert \delta\hat{\mathbf{x}} \rVert}{\lVert \hat{\mathbf{x}} \rVert} \le \kappa(A)\,\frac{\lVert \delta\mathbf{b} \rVert}{\lVert \mathbf{p} \rVert} . $$ {#eq:lsq-sensitivity}
:::

::: proof
Theo @thm:least-squares-unique, nghiệm là $(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b}$, một hàm tuyến tính của $\mathbf{b}$, nên $\delta\hat{\mathbf{x}}$ là nghiệm bình phương tối thiểu ứng với $\delta\mathbf{b}$, và $A\,\delta\hat{\mathbf{x}}$ là hình chiếu của $\delta\mathbf{b}$ lên $C(A)$. Hình chiếu không dài hơn vectơ, vì $\lVert \delta\mathbf{b} \rVert^2$ là tổng bình phương độ dài của hình chiếu và của phần trực giao còn lại. Vậy
$$ \sigma_{\min}\lVert \delta\hat{\mathbf{x}} \rVert \le \lVert A\,\delta\hat{\mathbf{x}} \rVert \le \lVert \delta\mathbf{b} \rVert, \qquad \lVert \mathbf{p} \rVert = \lVert A\hat{\mathbf{x}} \rVert \le \sigma_{\max}\lVert \hat{\mathbf{x}} \rVert . $$
Bất đẳng thức thứ hai cho thấy $\hat{\mathbf{x}} \neq \mathbf{0}$. Chia bất đẳng thức thứ nhất cho $\sigma_{\min}$, chia bất đẳng thức thứ hai cho $\sigma_{\max}$, rồi chia hai kết quả cho nhau.
:::

::: lean prop:lsq-sensitivity
:::

Cận này gồm hai phần. Thừa số $\kappa(A)$ thuộc về ma trận: nó lớn khi các cột gần phụ thuộc tuyến tính, tức là khi một $\mathbf{x}$ dài cho một $A\mathbf{x}$ ngắn. Tỉ số $\lVert \delta\mathbf{b} \rVert / \lVert \mathbf{p} \rVert$ thuộc về dữ liệu. Nếu $\mathbf{b}$ tạo với $C(A)$ một góc $\theta$ thì $\lVert \mathbf{p} \rVert = \lVert \mathbf{b} \rVert \cos\theta$, nên một phép khớp kém với phần dư lớn làm cận xấu đi. Trong ví dụ ở trên, cận đạt được: $\hat{\mathbf{x}} = (1, 0)$ với $\mathbf{b} = (1, 0, 0)$, và $\delta\mathbf{b} = (0, \delta, 0)$ cho $\lVert \delta\hat{\mathbf{x}} \rVert = \delta/\varepsilon = \kappa(A)\,\lVert \delta\mathbf{b} \rVert / \lVert \mathbf{p} \rVert$.

Sai số trong $A$ cũng có ảnh hưởng. Cận cho một thay đổi của $A$ có một số hạng $\kappa(A)$ và một số hạng cỡ $\kappa(A)^2\tan\theta$ [@trefethenbau1997, Lecture 18]. Khi phần dư nhỏ, $\tan\theta$ nhỏ, và số hạng thứ nhất chiếm ưu thế.

## Vì sao hệ phương trình chuẩn mất chữ số

Máy tính làm việc với khoảng 16 chữ số thập phân. Một phương pháp tốt, chẳng hạn QR bằng Householder, tính ra nghiệm đúng của một bài toán có dữ liệu chỉ khác dữ liệu của bạn ở các chữ số cuối [@higham2002, Chapter 20]. Theo @eq:lsq-sensitivity, khi phần dư nhỏ, một thay đổi tương đối cỡ $10^{-16}$ trong dữ liệu có thể làm nghiệm thay đổi $\kappa(A) \cdot 10^{-16}$. Vậy QR mất khoảng $\log_{10}\kappa(A)$ chữ số.

Hệ phương trình chuẩn giải một hệ có ma trận $A^{\mathsf T}A$, và sai số làm tròn khi lập và giải hệ này tác động như một thay đổi của $A^{\mathsf T}A$. Số điều kiện của ma trận này là bình phương:
$$ \kappa(A^{\mathsf T}A) = \kappa(A)^2 . $$
Chương 13 chứng minh điều này bằng phân tích giá trị kỳ dị. Vậy hệ phương trình chuẩn mất khoảng $2\log_{10}\kappa(A)$ chữ số, gấp đôi QR.

::: example ex:lsq-condition-lauchli (Ma trận Läuchli)
Với ma trận $A$ của @sec:least-squares-qr có các cột $(1, \varepsilon, 0)$ và $(1, 0, \varepsilon)$,
$$ \lVert A\mathbf{x} \rVert^2 = (x_1 + x_2)^2 + \varepsilon^2(x_1^2 + x_2^2) . $$
Với một vectơ đơn vị $\mathbf{x}$, số hạng thứ nhất chạy từ $0$ tại $\mathbf{x} = (1, -1)/\sqrt2$ tới $2$ tại $\mathbf{x} = (1, 1)/\sqrt2$, vì $(x_1 + x_2)^2 \le 2(x_1^2 + x_2^2)$. Vậy $\sigma_{\min} = \varepsilon$, $\sigma_{\max} = \sqrt{2 + \varepsilon^2}$ và $\kappa(A) \approx 1.4/\varepsilon$, tức là $1.4 \cdot 10^8$ với $\varepsilon = 10^{-8}$. Ma trận $A^{\mathsf T}A$ đưa $(1, 1)$ tới $(2 + \varepsilon^2)(1, 1)$ và đưa $(1, -1)$ tới $\varepsilon^2(1, -1)$, nên nó kéo giãn hai hướng trực giao này với hệ số $2 + \varepsilon^2$ và $\varepsilon^2$. Số điều kiện của nó vào khoảng $2/\varepsilon^2 = 2 \cdot 10^{16}$, lớn hơn mức $10^{16}$ mà 16 chữ số có thể chứa, và đó là lý do ma trận $A^{\mathsf T}A$ tính được là suy biến.
:::

@fig:normal-vs-qr cho thấy quy tắc này trong thực tế. Hình khớp các đa thức bậc 1 đến 13 với 21 điểm trên $[0, 1]$ với dữ liệu chính xác, nên phần dư bằng 0. Khi bậc tăng, các cột $1, t, \dots, t^d$ càng gần phụ thuộc tuyến tính, và $\kappa(A)$ tăng từ khoảng 4 lên khoảng $10^{10}$. Sai số của QR tăng như $\kappa(A) \cdot 10^{-16}$ và luôn nhỏ hơn $10^{-7}$. Trên thang logarit, sai số của hệ phương trình chuẩn tăng nhanh gấp khoảng hai lần, và gần $\kappa(A) = 10^9$ thì nghiệm tính được không còn chữ số đúng nào.

::: figure fig:normal-vs-qr {fig=a1-normal-vs-qr width=0.75}
Sai số tương đối của nghiệm bình phương tối thiểu theo số điều kiện $\kappa(A)$, khi khớp đa thức bậc 1 đến 13 với 21 điểm có dữ liệu chính xác. QR luôn dưới $10^{-7}$. Hệ phương trình chuẩn mất số chữ số nhiều gấp khoảng hai lần và thất bại ở gần $\kappa(A) = 10^9$.
:::

::: pitfall pit:lsq-small-residual
Phần dư nhỏ không có nghĩa là $\hat{\mathbf{x}}$ chính xác. Khi $\kappa(A)$ lớn, có một vectơ dài $\mathbf{y}$ với $A\mathbf{y}$ ngắn, và $\hat{\mathbf{x}} + \mathbf{y}$ có phần dư gần như bằng phần dư của $\hat{\mathbf{x}}$. Vậy nhiều vectơ cách xa nhau khớp với dữ liệu tốt gần như nhau, và dữ liệu không chọn được giữa chúng. Một phương pháp tốt hơn cũng không giúp được. Hãy thay đổi mô hình, chẳng hạn dùng các cột trực giao như trong @sec:approximation, hoặc thu thập dữ liệu giúp phân biệt các cột.
:::

::: pitfall pit:lsq-units
Số điều kiện phụ thuộc vào đơn vị đo. Nếu một cột của $A$ chứa độ dài tính bằng kilômét và một cột khác tính bằng milimét, thì $\kappa(A)$ có thể lớn chỉ vì thang đo. Chia mỗi cột cho độ dài của nó chỉ làm $\hat{\mathbf{x}}$ thay đổi theo đúng các thừa số đó, và thường làm $\kappa(A)$ giảm đi nhiều.
:::

::: check chk:conditioning
1. Tìm $\kappa(A)$ với $A$ có các cột $(2, 0, 0)$ và $(0, 0.01, 0)$.
2. Với $\mathbf{b}$ nào thì $\mathbf{p} = \mathbf{0}$, và khi đó $\hat{\mathbf{x}}$ bằng gì?
3. Nếu $\kappa(A) = 10^6$, bạn có thể chờ đợi khoảng bao nhiêu chữ số đúng từ QR và từ hệ phương trình chuẩn với độ chính xác kép, khi phần dư nhỏ?
:::
