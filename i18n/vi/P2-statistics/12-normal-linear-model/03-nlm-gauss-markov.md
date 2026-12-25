---
title: "Định lý Gauss-Markov"
source: content/P2-statistics/12-normal-linear-model/03-nlm-gauss-markov.md
source_hash: "7c85c509"
translator: agent
reviewed_by: ""
---

@ex:nlm-slopes đã tìm ra ba ước lượng không chệch của hệ số góc, và bình phương tối thiểu có phương sai nhỏ nhất. Mục này chứng minh **định lý Gauss-Markov**: không ước lượng tuyến tính không chệch nào làm tốt hơn, với mọi thiết kế và mọi hàm tuyến tính của các hệ số. Phép chứng minh là một lần áp dụng định lý Pythagore.

## Định lý

Như trong @sec:nlm-linear-unbiased, các sai số thỏa $E\boldsymbol{\varepsilon} = \mathbf{0}$ và $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 I_n$, và chúng không cần có phân phối chuẩn. Ma trận thiết kế $X$ có hạng $p$, và $\hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{Y}$.

::: theorem thm:nlm-gauss-markov (Định lý Gauss-Markov)
Giả sử $\mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon}$, với $\operatorname{rank} X = p$, $E\boldsymbol{\varepsilon} = \mathbf{0}$ và $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 I_n$.

1. Với mọi $\mathbf{a} \in \mathbb{R}^p$, ước lượng $\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}}$ là ước lượng tuyến tính không chệch tốt nhất của $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$. Mọi ước lượng tuyến tính không chệch khác của $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ có phương sai lớn hơn thực sự.
2. Nếu $C$ là một ma trận $p \times n$ với $CX = I_p$, thì $\tilde{\boldsymbol{\beta}} = C\mathbf{Y}$ không chệch đối với $\boldsymbol{\beta}$, và $\operatorname{Cov}\tilde{\boldsymbol{\beta}} - \operatorname{Cov}\hat{\boldsymbol{\beta}}$ nửa xác định dương.
:::

::: proof
1. Đặt $\mathbf{c}_* = X(X^{\mathsf T}X)^{-1}\mathbf{a}$. Khi đó $\mathbf{c}_*^{\mathsf T}\mathbf{Y} = \mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}}$, và $X^{\mathsf T}\mathbf{c}_* = \mathbf{a}$, nên ước lượng này không chệch theo @eq:nlm-unbiased. Gọi $\mathbf{c}^{\mathsf T}\mathbf{Y}$ là một ước lượng tuyến tính không chệch bất kỳ của $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$, và đặt $\mathbf{d} = \mathbf{c} - \mathbf{c}_*$. Khi đó $X^{\mathsf T}\mathbf{d} = \mathbf{a} - \mathbf{a} = \mathbf{0}$, nên $\mathbf{d}$ trực giao với mọi cột của $X$. Vectơ $\mathbf{c}_*$ là một tổ hợp của các cột của $X$, nên $\mathbf{c}_*^{\mathsf T}\mathbf{d} = 0$ và
$$ \operatorname{Var}\mathbf{c}^{\mathsf T}\mathbf{Y} = \sigma^2\lVert \mathbf{c}_* + \mathbf{d} \rVert^2 = \sigma^2\lVert \mathbf{c}_* \rVert^2 + \sigma^2\lVert \mathbf{d} \rVert^2 \ge \operatorname{Var}\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}} . $$
Đẳng thức chỉ xảy ra khi $\mathbf{d} = \mathbf{0}$, tức là $\mathbf{c} = \mathbf{c}_*$.
2. Kỳ vọng là $E\,C\mathbf{Y} = CX\boldsymbol{\beta} = \boldsymbol{\beta}$. Đặt $A = (X^{\mathsf T}X)^{-1}X^{\mathsf T}$ và $D = C - A$. Khi đó $DX = CX - AX = I_p - I_p = 0$. Vậy $AD^{\mathsf T} = (X^{\mathsf T}X)^{-1}(DX)^{\mathsf T} = 0$ và $DA^{\mathsf T} = 0$. Do đó
$$ \operatorname{Cov}\tilde{\boldsymbol{\beta}} = \sigma^2 CC^{\mathsf T} = \sigma^2(A + D)(A + D)^{\mathsf T} = \sigma^2 AA^{\mathsf T} + \sigma^2 DD^{\mathsf T} = \operatorname{Cov}\hat{\boldsymbol{\beta}} + \sigma^2 DD^{\mathsf T} . $$
Ma trận $DD^{\mathsf T}$ nửa xác định dương, vì $\mathbf{u}^{\mathsf T}DD^{\mathsf T}\mathbf{u} = \lVert D^{\mathsf T}\mathbf{u} \rVert^2 \ge 0$.
:::

::: lean thm:nlm-gauss-markov
:::

Hai phần nói cùng một điều. Phần 2 cho $\mathbf{a}^{\mathsf T}(\operatorname{Cov}\tilde{\boldsymbol{\beta}} - \operatorname{Cov}\hat{\boldsymbol{\beta}})\mathbf{a} \ge 0$, chính là phần 1 cho ước lượng $\mathbf{a}^{\mathsf T}C\mathbf{Y}$. Ngược lại, phần 1 với mọi $\mathbf{a}$ cho phần 2, theo @def:positive-semidefinite. Dạng ma trận có nhiều ứng dụng hơn. Nó nói rằng vết của $\operatorname{Cov}\tilde{\boldsymbol{\beta}}$, tức tổng các phương sai của các tọa độ, ít nhất bằng vết của bình phương tối thiểu. Nó cũng nói rằng mọi ellipsoid dạng $\{\mathbf{b} : \mathbf{b}^{\mathsf T}\Sigma^{-1}\mathbf{b} \le k\}$ của $\hat{\boldsymbol{\beta}}$ nằm bên trong ellipsoid tương ứng của $\tilde{\boldsymbol{\beta}}$ (@exr:nlm-ellipsoid-order).

Vectơ $\mathbf{c}_*$ là nghiệm ngắn nhất của $X^{\mathsf T}\mathbf{c} = \mathbf{a}$. Các nghiệm tạo thành một tịnh tiến của [[orthogonal-complement|phần bù trực giao]] của [[column-space|không gian cột]] của $X$, và nghiệm ngắn nhất là nghiệm duy nhất nằm trong không gian cột. Đây là bức tranh của @ex:nlm-weighted-means trong mọi số chiều.

::: example ex:nlm-endpoint (Đường thẳng qua hai điểm đầu mút so với bình phương tối thiểu)
Với lò xo, hãy khớp một đường thẳng qua hai điểm đầu mút: hệ số góc $\tilde\beta_1 = \frac{Y_5 - Y_1}{4}$, và hệ số chặn $\tilde\beta_0 = \bar{Y} - 3\tilde\beta_1$, để đường thẳng đi qua $(3, \bar Y)$. Cả hai đều tuyến tính và không chệch. Một phép tính trực tiếp cho
$$ \operatorname{Cov}\tilde{\boldsymbol{\beta}} = \sigma^2 \begin{pmatrix} 1.325 & -0.375 \\ -0.375 & 0.125 \end{pmatrix} , \qquad \operatorname{Cov}\hat{\boldsymbol{\beta}} = \sigma^2 \begin{pmatrix} 1.1 & -0.3 \\ -0.3 & 0.1 \end{pmatrix} . $$
Hiệu là $0.025\,\sigma^2 \begin{pmatrix} 9 & -3 \\ -3 & 1 \end{pmatrix}$, một ma trận nửa xác định dương hạng 1. Nó triệt tiêu theo hướng $\mathbf{a} = (1, 3)$: cả hai ước lượng đều cho $\bar Y$ đối với đáp ứng trung bình $\beta_0 + 3\beta_1$ tại $x = 3$, nên chúng trùng nhau ở đó.
:::

@fig:nlm-gauss-markov cho thấy dạng ma trận trong một mô phỏng. Hai đám điểm có cùng tâm, vì cả hai ước lượng đều không chệch. Đám điểm của bình phương tối thiểu hẹp hơn theo mọi hướng trừ một hướng.

::: figure fig:nlm-gauss-markov {fig=p2-nlm-gauss-markov width=1}
Các ước lượng $(\tilde\beta_0, \tilde\beta_1)$ của đường thẳng qua hai điểm đầu mút và $(\hat\beta_0, \hat\beta_1)$ của bình phương tối thiểu cho 300 bộ năm số đo lò xo mô phỏng, với $\boldsymbol{\beta} = (1.3, 0.9)$, $\sigma = 0.8$ và sai số có phân phối chuẩn (hạt giống 12). Các đường cong là các elip chứa 95 phần trăm của mỗi phân phối chuẩn. Elip của bình phương tối thiểu nằm bên trong elip kia và tiếp xúc với nó tại hai điểm, nơi hướng $(1, 3)$ của @ex:nlm-endpoint cho các phương sai bằng nhau.
:::

## Điều định lý không nói

Định lý chỉ so sánh bình phương tối thiểu với các ước lượng tuyến tính không chệch. Hai loại đối thủ nằm ngoài lớp này.

Các ước lượng chệch có thể có sai số bình phương trung bình nhỏ hơn. Hồi quy ridge (@thm:ols-ridge-mse) co $\hat{\boldsymbol{\beta}}$ về phía $\mathbf{0}$, thêm một độ chệch, và bớt đi lượng phương sai lớn hơn bình phương của độ chệch khi các cột của $X$ gần phụ thuộc. Điều này không mâu thuẫn với định lý, vì [[ridge-regression|hồi quy ridge]] không phải là ước lượng không chệch.

Các ước lượng phi tuyến có thể có phương sai nhỏ hơn khi các sai số không có phân phối chuẩn. Nếu các sai số có đuôi nặng, một trung vị của các $Y_i$ ước lượng tâm của một phân phối đối xứng tốt hơn trung bình, và các phép khớp chống chịu được giá trị ngoại lai thắng bình phương tối thiểu. P7 Thống kê toán học nghiên cứu các phép khớp này và lý thuyết mẫu lớn của chúng.

Khi các sai số có phân phối chuẩn, khoảng trống thứ hai khép lại. Theo @sec:nlm-model, cặp $(\hat{\boldsymbol{\beta}}, \operatorname{RSS})$ là đủ và đầy đủ. Ước lượng $\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}}$ là một hàm không chệch của cặp này, nên theo định lý Lehmann-Scheffé (@thm:pest-lehmann-scheffe) nó có phương sai nhỏ nhất trong mọi ước lượng không chệch của $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$, tuyến tính hay không. Cũng vì lý do đó, $s^2$ là ước lượng không chệch tốt nhất của $\sigma^2$.

::: pitfall pit:nlm-best-in-class (Tuyến tính không chệch tốt nhất không có nghĩa là tốt nhất)
Chữ “tốt nhất” trong BLUE nói về một lớp nhỏ. Với sai số có đuôi nặng, bình phương tối thiểu có thể tệ hơn nhiều so với một phép khớp chống chịu được giá trị ngoại lai, và với các cột gần phụ thuộc, một phép khớp ridge có thể có sai số bình phương trung bình nhỏ hơn nhiều. Định lý là một lý do để dùng bình phương tối thiểu khi các sai số gần chuẩn và thiết kế được điều kiện hóa tốt. Nó không phải là một chứng minh rằng bình phương tối thiểu là lựa chọn đúng cho mọi tập dữ liệu.
:::

## Cái tên

Gauss đưa ra định lý trong công trình của ông về việc kết hợp các quan sát, công bố thành nhiều phần vào năm 1821 và 1823 [@gauss1995]. Đây là lần biện minh thứ hai của ông cho bình phương tối thiểu. Lần thứ nhất, năm 1809, giả định sai số có phân phối chuẩn và tìm các giá trị có xác suất lớn nhất; lần thứ hai không cần phân phối nào cho các sai số, chỉ cần phương sai của chúng. Năm 1934 Jerzy Neyman gọi kết quả này là định lý Markoff, vì ông tin rằng công trình của người Nga đã bị bỏ qua [@neyman1934; @miller2026g]. Robin Plackett chỉ ra vào năm 1949 rằng Markov chưa đi xa hơn Gauss [@plackett1949]. Cái tên dung hòa Gauss-Markov trở thành chuẩn sau các cuốn sách của thập niên 1950 [@miller2026g].

::: check chk:nlm-gauss-markov
1. Trong @ex:nlm-endpoint, hãy tìm phương sai của $\tilde\beta_0 + 3\tilde\beta_1$ và của $\hat\beta_0 + 3\hat\beta_1$.
2. Điều kiện nào của định lý không thỏa đối với ước lượng ridge?
3. Vì sao chứng minh của phần 1 cần $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 I_n$ chứ không chỉ $E\boldsymbol{\varepsilon} = \mathbf{0}$?
:::
