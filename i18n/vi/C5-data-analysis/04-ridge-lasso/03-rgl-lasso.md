---
title: "Lasso"
source: content/C5-data-analysis/04-ridge-lasso/03-rgl-lasso.md
source_hash: "944d519c"
translator: agent
reviewed_by: ""
---

Hồi quy ridge không bao giờ đặt một hệ số bằng 0, vì mọi thừa số co đều dương. Để bỏ bớt các phép đo, [[lasso|lasso]] của C4 thay bình phương độ dài của $b$ bằng chuẩn 1 của nó. Mục này nêu khi nào một vectơ là nghiệm của lasso, và cho thấy vì sao chuẩn 1 tạo ra các số không.

## Bài toán

Cho $\lambda > 0$. Trong chương này lasso cực tiểu hóa
$$ F(b) = \frac{1}{2n} \lVert y - Xb \rVert^2 + \lambda \lVert b \rVert_1 . $$ {#eq:rgl-lasso}
Đây là @eq:prox-lasso với ma trận $X/\sqrt{n}$ và vectơ $y/\sqrt{n}$. Thừa số $1/n$ làm cho thang đo của $\lambda$ không phụ thuộc vào số hàng. Vì vậy trọng số của lasso và trọng số của hồi quy ridge trong @eq:rgl-ridge nằm trên các thang đo khác nhau.

Hàm $F$ lồi và liên tục, và $F(b) \ge \lambda \lVert b \rVert_1$. Vậy tập các điểm có $F(b) \le F(0)$ đóng và bị chặn, và $F$ có một điểm cực tiểu. Nếu $X$ có hạng $p$, phần bậc hai lồi ngặt, và điểm cực tiểu là duy nhất. Ma trận của các mẫu rượu vang có hạng 11. Từ đây trở đi $\hat\beta_\lambda$ ký hiệu một điểm cực tiểu của @eq:rgl-lasso, còn $\hat\beta$ không có $\lambda$ vẫn là nghiệm bình phương tối thiểu.

## Điều kiện tối ưu

::: theorem thm:rgl-lasso-kkt (Điều kiện tối ưu của lasso)
Một vectơ $\hat b$ cực tiểu hóa @eq:rgl-lasso khi và chỉ khi, với phần dư $r = y - X \hat b$, với mỗi $j$
$$ \frac{1}{n} x_j^{\mathsf T} r = \lambda \operatorname{sign}(\hat b_j) \ \text{ if } \hat b_j \ne 0 , \qquad \Big\lvert \frac{1}{n} x_j^{\mathsf T} r \Big\rvert \le \lambda \ \text{ if } \hat b_j = 0 . $$ {#eq:rgl-kkt}
:::

::: proof
Hàm $F$ lồi, nên theo @prop:cvxf-optimality-subgradient điểm $\hat b$ cực tiểu hóa nó khi và chỉ khi $0 \in \partial F(\hat b)$. Phần bậc hai khả vi với gradient $-X^{\mathsf T}(y - Xb)/n$, và dưới vi phân của nó chính là gradient này. Theo các quy tắc 1 và 2 của @prop:cvxf-subdifferential-rules,
$$ \partial F(\hat b) = -\frac{1}{n} X^{\mathsf T} r + \lambda \, \partial \lVert \cdot \rVert_1 (\hat b) . $$
Theo @eq:cvxf-l1-subdifferential, $\partial \lVert \cdot \rVert_1(\hat b)$ là tập các vectơ $g$ với $g_j = \operatorname{sign}(\hat b_j)$ khi $\hat b_j \ne 0$ và $g_j \in [-1, 1]$ khi $\hat b_j = 0$. Vậy $0 \in \partial F(\hat b)$ nghĩa là $X^{\mathsf T} r / n = \lambda g$ với một $g$ như vậy. Viết theo từng phần tử, đây là @eq:rgl-kkt.
:::

::: lean thm:rgl-lasso-kkt
:::

Số $x_j^{\mathsf T} r / n$ là hiệp phương sai của cột $j$ với phần dư. Tại một nghiệm, mọi cột trong mô hình có hiệp phương sai $\pm\lambda$ với phần dư, cùng dấu với hệ số của nó. Không cột nào ngoài mô hình có hiệp phương sai lớn hơn theo giá trị tuyệt đối. Bình phương tối thiểu làm mọi hiệp phương sai này bằng 0. Lasso dừng mỗi hệ số tại điểm mà phần lợi về độ khớp không còn bù được cái giá $\lambda$ cho mỗi đơn vị chuẩn 1.

## Các góc của quả cầu

Cũng như với hồi quy ridge, số hạng phạt có thể được thay bằng một quả cầu. Đặt $t = \lVert \hat\beta_\lambda \rVert_1$. Khi đó $\hat\beta_\lambda$ cực tiểu hóa $\lVert y - Xb \rVert^2$ trên quả cầu $\lVert b \rVert_1 \le t$, theo lập luận của phần 1 của @prop:rgl-ridge-prior. Quả cầu chuẩn 1 có các góc nằm trên các trục, và @fig:rgl-balls cho thấy điều này dẫn tới gì.

::: figure fig:rgl-balls {fig=c5-rgl-balls width=0.9}
Các tập mức của một hàm bậc hai $\lVert y - Xb \rVert^2$ theo hai biến, là các elip quanh điểm bình phương tối thiểu $(1.6, 0.4)$, và elip nhỏ nhất chạm vào một quả cầu bán kính 1. Trái: quả cầu chuẩn 2, được chạm tại khoảng $(0.92, 0.39)$. Phải: quả cầu chuẩn 1, được chạm tại góc $(1, 0)$.
:::

Các elip lớn dần từ điểm bình phương tối thiểu cho đến khi chạm quả cầu. Một quả cầu tròn được chạm tại một điểm mà nói chung không có tọa độ nào bằng 0. Quả cầu chuẩn 1 được chạm tại một góc với cả một miền vị trí của các elip, và tại một góc có một tọa độ bằng 0. Trong $p$ chiều quả cầu chuẩn 1 có các góc, các cạnh và các mặt mà trên đó nhiều tọa độ bằng không, nên nhiều hệ số của lasso bằng 0.

## Các cột trực chuẩn

Ba ước lượng dễ so sánh khi các cột trực giao. Khi đó mỗi hệ số là một hàm của một hệ số bình phương tối thiểu.

::: theorem thm:rgl-orthonormal (Các cột trực chuẩn)
Cho $X^{\mathsf T} X = n I$, và cho $z = X^{\mathsf T} y / n$ là các hệ số bình phương tối thiểu. Với mỗi $j$:

1. lasso @eq:rgl-lasso có nghiệm duy nhất $\hat\beta_{\lambda, j} = S_\lambda(z_j)$, ngưỡng mềm tại $\lambda$ (@def:prox-soft-thresholding);
2. hồi quy ridge @eq:rgl-ridge với trọng số $\lambda$ cho $n z_j / (n + \lambda)$;
3. điểm cực tiểu của $\frac{1}{2n} \lVert y - Xb \rVert^2$ cộng $\frac{\lambda^2}{2}$ nhân số phần tử khác không của $b$ có phần tử $z_j$ nếu $\lvert z_j \rvert > \lambda$ và 0 nếu $\lvert z_j \rvert < \lambda$, tức là ngưỡng cứng.
:::

::: proof
Khai triển bình phương với $X^{\mathsf T} X = n I$ và $X^{\mathsf T} y = n z$:
$$ \frac{1}{2n} \lVert y - Xb \rVert^2 = \frac{1}{2n} \lVert y \rVert^2 - z^{\mathsf T} b + \frac12 \lVert b \rVert^2 = \frac12 \lVert b - z \rVert^2 + \frac{1}{2n} \lVert y \rVert^2 - \frac12 \lVert z \rVert^2 . $$ {#eq:rgl-orthonormal}
Hai số hạng cuối không phụ thuộc vào $b$. Vậy mỗi bài toán trong ba bài toán là một tổng các bài toán một biến.

1. Lasso cực tiểu hóa $\frac12 (b_j - z_j)^2 + \lambda \lvert b_j \rvert$ với mỗi $j$. Điểm cực tiểu duy nhất của nó là $\operatorname{prox}_{\lambda \lvert \cdot \rvert}(z_j) = S_\lambda(z_j)$, theo @prop:prox-soft-thresholding.
2. Nhân @eq:rgl-orthonormal với $2n$: hồi quy ridge cực tiểu hóa $n (b_j - z_j)^2 + \lambda b_j^2$ với mỗi $j$. Đạo hàm $2n(b_j - z_j) + 2\lambda b_j$ bằng không tại $b_j = n z_j / (n + \lambda)$.
3. Với mỗi $j$, lựa chọn $b_j \ne 0$ tốn ít nhất $\frac{\lambda^2}{2}$, với chi phí nhỏ nhất tại $b_j = z_j$. Lựa chọn $b_j = 0$ tốn $\frac12 z_j^2$. Lựa chọn thứ nhất nhỏ hơn đúng khi $\lvert z_j \rvert > \lambda$.
:::

::: lean thm:rgl-orthonormal
:::

@fig:rgl-soft vẽ ba ánh xạ với $\lambda = 1$ cho lasso và ngưỡng cứng, và $\lambda = n$ cho hồi quy ridge. Ngưỡng mềm liên tục, nhưng nó dời mọi hệ số lớn về phía 0 một lượng $\lambda$, một độ chệch không mất đi. Ngưỡng cứng giữ nguyên các hệ số lớn, nhưng nó nhảy tại $\pm\lambda$, nên một thay đổi nhỏ trong dữ liệu có thể thêm hoặc bỏ một biến. Hồi quy ridge không bao giờ cho 0. Số hạng phạt của phần 3 đếm số biến, và với $X$ tổng quát điểm cực tiểu của nó là tập con tốt nhất có kích thước do trọng số chọn, một phép tìm kiếm trên $2^p$ tập con. Lasso là họ hàng lồi của nó.

::: figure fig:rgl-soft {fig=c5-rgl-soft width=0.6}
Hệ số của ba ước lượng theo hệ số bình phương tối thiểu $z$, với các cột trực chuẩn: ngưỡng mềm $S_1(z)$ của lasso (nét liền), ngưỡng cứng tại 1 (nét đứt), và hồi quy ridge $z/2$ với $\lambda = n$ (nét chấm). Đường nhạt là chính $z$.
:::

::: check chk:rgl-lasso
1. Hãy áp dụng ngưỡng mềm tại 1 cho các hệ số bình phương tối thiểu $(3, -0.5, 1)$.
2. Tại một nghiệm của lasso với $\lambda = 0.1$, một cột có $x_j^{\mathsf T} r / n = 0.07$. Hệ số của nó bằng bao nhiêu?
3. Vì sao @eq:rgl-lasso không có thừa số $1/n$ gây ra vấn đề khi ta so sánh các mô hình khớp với số hàng khác nhau tại cùng một $\lambda$?
:::
