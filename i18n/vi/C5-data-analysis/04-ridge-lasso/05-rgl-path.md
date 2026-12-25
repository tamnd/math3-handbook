---
title: "Đường đi lasso"
source: content/C5-data-analysis/04-ridge-lasso/05-rgl-path.md
source_hash: "e032b941"
translator: agent
reviewed_by: ""
---

Khi $\lambda$ giảm từ một giá trị lớn về 0, lasso đi từ $b = 0$ tới nghiệm bình phương tối thiểu. Mục này chứng minh rằng nó đi theo các đoạn thẳng, và tính chính xác các đoạn đó.

::: definition def:rgl-path (Đường chính quy hóa)
Giả sử @eq:rgl-lasso có một điểm cực tiểu duy nhất $\hat\beta_\lambda$ với mọi $\lambda > 0$. **Đường chính quy hóa** của lasso, hay đường đi lasso, là ánh xạ $\lambda \mapsto \hat\beta_\lambda$ trên $(0, \infty)$.
:::

::: lean def:rgl-path
:::

## Điểm xuất phát và mô hình khớp

::: proposition prop:rgl-lambda-max (Trọng số hữu ích lớn nhất)
Vectơ $0$ cực tiểu hóa @eq:rgl-lasso khi và chỉ khi
$$ \lambda \ge \lambda_{\max} = \frac{1}{n} \lVert X^{\mathsf T} y \rVert_\infty . $$ {#eq:rgl-lambda-max}
:::

::: proof
Tại $\hat b = 0$ phần dư là $y$, và mọi hệ số bằng 0. Vậy @eq:rgl-kkt đòi hỏi $\lvert x_j^{\mathsf T} y \rvert / n \le \lambda$ với mỗi $j$, tức là @eq:rgl-lambda-max. Đây là @prop:prox-lasso-zero sau phép co giãn của @eq:rgl-lasso.
:::

::: lean prop:rgl-lambda-max
:::

Với các cột chuẩn hóa, $x_j^{\mathsf T} y / n$ là hiệp phương sai của phép đo $j$ với chất lượng. Trên dữ liệu rượu vang $\lambda_{\max} = 0.394$, là hiệp phương sai của nồng độ cồn. Độ axit bay hơi theo sau với $-0.318$.

Khi $X$ có nhiều cột hơn hàng, lasso có thể có nhiều điểm cực tiểu. Các mô hình khớp của chúng trùng nhau.

::: proposition prop:rgl-fit-unique (Mô hình khớp là duy nhất)
Cho $\lambda > 0$. Mọi điểm cực tiểu của @eq:rgl-lasso có cùng các giá trị khớp $X \hat b$ và cùng chuẩn 1. Vì vậy vectơ $X^{\mathsf T} (y - X\hat b)/n$ và tập $E = \{ j : \lvert x_j^{\mathsf T} (y - X\hat b) \rvert / n = \lambda \}$ là như nhau với mọi điểm cực tiểu.
:::

::: proof
Cho $\hat b$ và $\tilde b$ là các điểm cực tiểu với giá trị nhỏ nhất $m$, và giả sử $X\hat b \ne X\tilde b$. Hàm $u \mapsto \lVert y - u \rVert^2$ lồi ngặt, và $\lVert \cdot \rVert_1$ lồi. Vậy tại trung điểm $c = (\hat b + \tilde b)/2$,
$$ F(c) < \frac12 F(\hat b) + \frac12 F(\tilde b) = m , $$
điều này không thể xảy ra. Vậy $X\hat b = X\tilde b$, hai phần bậc hai bằng nhau, và đẳng thức $F(\hat b) = F(\tilde b)$ cho $\lVert \hat b \rVert_1 = \lVert \tilde b \rVert_1$. Phần dư như nhau, nên các hiệp phương sai và $E$ cũng như nhau.
:::

::: lean prop:rgl-fit-unique
:::

Theo @eq:rgl-kkt, mọi hệ số khác không của mọi điểm cực tiểu đều có chỉ số nằm trong $E$. Bản thân các hệ số có thể khác nhau: với hai cột bằng nhau, mọi cách chia một hệ số giữa chúng với cùng dấu đều cho cùng một giá trị $F$. R. J. Tibshirani đã chỉ ra rằng điểm cực tiểu là duy nhất khi các cột ở vị trí tổng quát, điều này đúng với xác suất 1 khi các phần tử của $X$ có phân phối liên tục [@tibshirani2013]. Nếu $X$ có hạng $p$, như với dữ liệu rượu vang, tính duy nhất là hiển nhiên từ tính lồi ngặt của $F$.

## Các đoạn thẳng

::: theorem thm:rgl-path-linear (Đường đi là tuyến tính từng khúc) {lean="none: thư viện này chỉ có việc đường nghiệm bằng không khi λ lớn, chưa có việc nó tuyến tính từng khúc"}
Giả sử @eq:rgl-lasso có một điểm cực tiểu duy nhất $\hat\beta_\lambda$ với mọi $\lambda > 0$. Khi đó có hữu hạn điểm gãy $0 < \lambda_K < \dots < \lambda_1 = \lambda_{\max}$ sao cho $\lambda \mapsto \hat\beta_\lambda$ là afin trên mỗi khoảng giữa hai điểm gãy liên tiếp và trên $(0, \lambda_K]$, và $\hat\beta_\lambda = 0$ với $\lambda \ge \lambda_{\max}$. Đường đi là liên tục.
:::

::: proof
Cố định một tập chỉ số $A$ mà các cột $X_A$ độc lập tuyến tính, và các dấu $s \in \{-1, 1\}^A$. Với $\lambda > 0$, cho $b(\lambda)$ bằng 0 ngoài $A$ và
$$ b_A(\lambda) = (X_A^{\mathsf T} X_A)^{-1} \big( X_A^{\mathsf T} y - n\lambda s \big) $$ {#eq:rgl-piece}
trên $A$. Vectơ này afin theo $\lambda$, và phần dư $r(\lambda) = y - X_A b_A(\lambda)$ của nó cũng vậy. Theo cách xây dựng, $X_A^{\mathsf T} r(\lambda)/n = \lambda s$. Vậy theo @eq:rgl-kkt vectơ $b(\lambda)$ là điểm cực tiểu đúng khi $s_j b_j(\lambda) \ge 0$ với $j \in A$ và $\lvert x_k^{\mathsf T} r(\lambda) \rvert / n \le \lambda$ với $k \notin A$. Đây là hữu hạn bất đẳng thức giữa các hàm afin của $\lambda$. Vậy tập $\Lambda(A, s)$ gồm các $\lambda > 0$ thỏa các bất đẳng thức này là một khoảng, đóng trong $(0, \infty)$, và trên đó $\hat\beta_\lambda = b(\lambda)$ là afin.

Mọi $\lambda > 0$ đều nằm trong một $\Lambda(A, s)$ nào đó. Lấy $A$ là giá của $\hat\beta_\lambda$ và $s$ là các dấu của nó. Giả sử $X_A c = 0$ với một $c \ne 0$ nào đó trên $A$. Với $\lvert t \rvert$ nhỏ, vectơ $\hat\beta_\lambda + tc$ có cùng mô hình khớp và cùng các dấu, và chuẩn 1 của nó là $\lVert \hat\beta_\lambda \rVert_1 + t s^{\mathsf T} c$. Tính cực tiểu buộc $s^{\mathsf T} c = 0$, và khi đó mọi vectơ này đều là điểm cực tiểu, trái với tính duy nhất. Vậy $X_A$ có các cột độc lập.

Có nhiều nhất $3^p$ cặp $(A, s)$, và các khoảng của chúng phủ $(0, \infty)$. Lấy các điểm gãy là hữu hạn đầu mút của các khoảng này. Một khoảng giữa hai điểm gãy liên tiếp không chứa đầu mút nào bên trong, nên mọi $\Lambda(A, s)$ cắt nó đều chứa nó, và đường đi afin trên khoảng đó. Tại một điểm gãy $\kappa$, khoảng bên phải nó nằm trong một $\Lambda(A, s)$ đóng nào đó, và khoảng đóng này khi đó chứa $\kappa$, nên đường đi liên tục bên phải. Điều tương tự đúng ở bên trái. Khẳng định cuối cùng là @prop:rgl-lambda-max.
:::

Trên một đoạn với tập hoạt động $A$ và các dấu $s$, @eq:rgl-piece cho thấy các hệ số di chuyển với độ dốc $-n (X_A^{\mathsf T} X_A)^{-1} s$ khi $\lambda$ tăng. Một điểm gãy xuất hiện khi một hệ số chạm 0 hoặc khi một hiệp phương sai ngoài $A$ chạm $\pm\lambda$.

## Hồi quy góc nhỏ nhất

Chứng minh cho biết cách đi theo đường đi. Bắt đầu tại $\lambda_{\max}$ với $b = 0$ và tập hoạt động gồm cột có hiệp phương sai lớn nhất theo giá trị tuyệt đối. Đi dọc theo đoạn hiện tại cho tới sự kiện kế tiếp, cập nhật $A$ và $s$, rồi lặp lại. Đây là **hồi quy góc nhỏ nhất** (LARS) với phần sửa đổi cho lasso của B. Efron, T. Hastie, I. Johnstone và R. Tibshirani [@efron2004]. Dọc theo mỗi đoạn, mọi hiệp phương sai hoạt động đều giữ nguyên giá trị $\pm\lambda$, nên mô hình khớp di chuyển theo các góc bằng nhau với các cột hoạt động.

::: algorithm alg:rgl-lars (Hồi quy góc nhỏ nhất cho lasso)
Đầu vào: $X$ với $n \ge p$ và hạng $p$, biến đáp ứng $y$.
1. $c \leftarrow X^{\mathsf T} y / n$, $\lambda \leftarrow \lVert c \rVert_\infty$, $b \leftarrow 0$, $A \leftarrow \{ j \}$ với một $j$ có $\lvert c_j \rvert = \lambda$, và $s_j \leftarrow \operatorname{sign} c_j$
2. trong khi $\lambda > 0$:
3. | $d_A \leftarrow (X_A^{\mathsf T} X_A / n)^{-1} s$ và $a \leftarrow X^{\mathsf T} X_A d_A / n$
4. | với mỗi $k \notin A$: bước $\gamma_k$ là $\gamma \in (0, \lambda]$ nhỏ nhất với $c_k - \gamma a_k = \pm(\lambda - \gamma)$, nếu có
5. | với mỗi $j \in A$: bước $\gamma_j$ là $-b_j/d_j$ khi giá trị này nằm trong $(0, \lambda]$
6. | $\gamma \leftarrow$ giá trị nhỏ nhất trong các bước này và $\lambda$
7. | $b_A \leftarrow b_A + \gamma d_A$, $c \leftarrow c - \gamma a$ và $\lambda \leftarrow \lambda - \gamma$
8. | nếu một bước $\gamma_k$ của dòng 4 đạt $\gamma$: thêm $k$ vào $A$ với $s_k \leftarrow \operatorname{sign} c_k$
9. | nếu một bước $\gamma_j$ của dòng 5 đạt $\gamma$: bỏ $j$ khỏi $A$
10. trả về các điểm gãy $\lambda$ và các vectơ $b$ tại đó
:::

Dòng 3 cho hướng của đoạn: theo @eq:rgl-piece, $b_A$ dịch đi $d_A$ cho mỗi đơn vị giảm của $\lambda$. Dòng 9 là phần sửa đổi cho lasso. Không có nó, LARS giữ lại mọi biến một khi biến đó đã đi vào, và cho một đường đi khác. Phương thức `Lars` của `examples/C5/shrink/lars.go` giải hệ của dòng 3 bằng một phân tích LU, và mỗi đoạn tốn $O(np)$ phép tính cộng với phép giải hệ.

## Đường đi của dữ liệu rượu vang

@fig:rgl-lasso-path vẽ đường đi của dữ liệu rượu vang. Nồng độ cồn đi vào tại $\lambda_{\max} = 0.394$, độ axit bay hơi tại 0.298 và sulphat tại 0.1492. Sau đó lưu huỳnh đioxit toàn phần đi vào tại 0.0745, clorua tại 0.0717, độ axit cố định tại 0.0624 và pH tại 0.0571. Độ axit cố định rời đi tại 0.0418. Lưu huỳnh đioxit tự do đi vào tại 0.01435, axit citric tại 0.0113 và đường dư tại 0.00859. Độ axit cố định đi vào lại tại 0.00675, và khối lượng riêng đi vào cuối cùng, tại 0.00148. Tại $\lambda = 0$ đường đi kết thúc ở nghiệm bình phương tối thiểu.

::: figure fig:rgl-lasso-path {fig=c5-rgl-lasso-path width=0.9}
Đường đi lasso của các mẫu rượu vang huấn luyện: mười một hệ số theo $\lambda$ từ $\lambda_{\max} = 0.394$ xuống $\lambda_{\max}/1000$, trên thang lôgarit giảm dần về bên phải. Tô màu như trong @fig:rgl-ridge-path. Đường nét đứt đánh dấu $\lambda = 0.0298$.
:::

Việc độ axit cố định rời đi rồi quay lại cho thấy lasso không thêm các biến theo một thứ tự cố định. Độ axit cố định đi vào sau clorua, và pH đi vào ngay sau đó. Độ axit cố định có tương quan âm mạnh với pH. Khi hệ số của pH tăng, pH giải thích một phần những gì độ axit cố định đã giải thích, và hiệp phương sai của độ axit cố định với phần dư rơi xuống dưới $\lambda$. Phương pháp hạ theo tọa độ với khởi động ấm của @sec:rgl-coordinate trùng với LARS tại mọi điểm gãy với sai số không quá $10^{-8}$.

::: check chk:rgl-path
1. Với các cột chuẩn hóa, $\lambda_{\max}$ cho ta biết gì về tương quan của các phép đo với chất lượng?
2. Hãy đưa ra hai điểm cực tiểu khác nhau của lasso khi $X$ có hai cột bằng nhau và $\lambda < \lambda_{\max}$.
3. Tại $\lambda = 0.05$, có bao nhiêu hệ số của dữ liệu rượu vang khác không, và đó là những hệ số nào?
:::
