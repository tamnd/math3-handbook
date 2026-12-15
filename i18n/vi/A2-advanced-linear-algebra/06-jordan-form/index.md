---
title: Dạng Jordan
source: content/A2-advanced-linear-algebra/06-jordan-form/index.md
source_hash: "b423bfa1"
translator: agent
reviewed_by: ""
---

Hai ma trận đồng dạng có cùng đa thức đặc trưng và cùng đa thức tối tiểu. Điều ngược lại không đúng. Hãy lấy hai ma trận lũy linh cỡ $4 \times 4$
$$ N_1 = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}, \qquad N_2 = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{bmatrix}. $$
Cả hai đều có $\chi = x^4$ và $m = x^2$. Nhưng $N_1$ có hạng $2$ còn $N_2$ có hạng $1$, mà các ma trận đồng dạng có cùng hạng. Vậy $N_1$ và $N_2$ không đồng dạng. Một ma trận lũy linh cỡ $4 \times 4$ có một trong năm hình dạng, mỗi hình dạng ứng với một cách viết $4$ thành tổng các số nguyên dương (@fig:jor-opening). Hạng của các lũy thừa của một ma trận lũy linh quyết định hình dạng của nó.

::: figure fig:jor-opening {fig=a2-jor-opening width=1.0}
Năm ma trận Jordan lũy linh cỡ $4 \times 4$, mỗi ma trận ứng với một phân hoạch của $4$. Phía trên mỗi ma trận là biểu đồ điểm của nó: mỗi khối có một cột điểm, cao bằng khối đó. Các ma trận $N_1$ và $N_2$ trong bài là ma trận thứ ba và thứ tư.
:::

Chương này chứng minh rằng điều tương tự đúng cho mọi toán tử có đa thức đặc trưng tách thành các nhân tử bậc nhất, nên đúng cho mọi ma trận phức. Trong một cơ sở tốt, ma trận của $T$ là chéo khối, và mỗi khối có một trị riêng $\lambda$ trên đường chéo và các số một ngay phía trên đường chéo. Đó là dạng Jordan. Hai ma trận đồng dạng đúng khi chúng có cùng dạng Jordan, và hạng của các lũy thừa của $A - \lambda I$ cho ta dạng đó mà không cần tìm cơ sở. Chứng minh tách $V$ thành các không gian riêng suy rộng của $T$, nhờ phân tích nguyên sơ của Chương 5. Trên mỗi không gian đó, $T - \lambda I$ lũy linh, và phần việc chính là cấu trúc của một toán tử lũy linh.

Dạng Jordan cũng dùng để tính toán. Lũy thừa hay hàm mũ của một khối Jordan có công thức tường minh, nên dạng Jordan cho mọi nghiệm của $\mathbf{x}' = A\mathbf{x}$ và phép kiểm tra tổng quát về tính ổn định. Nó không tính tốt bằng dấu phẩy động: một thay đổi nhỏ trong ma trận có thể làm thay đổi dạng Jordan của nó. Mục 6.6 cho thấy thay đổi đến mức nào.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm các không gian riêng suy rộng của một toán tử, và tách $V$ thành các không gian đó;
- tìm một cơ sở gồm các xích cho một toán tử lũy linh, và vẽ biểu đồ điểm của nó từ hạng của các lũy thừa của nó;
- chứng minh rằng mọi toán tử có đa thức đặc trưng tách thành các nhân tử bậc nhất đều có dạng Jordan, và dạng đó là duy nhất nếu không kể thứ tự các khối;
- xét xem hai ma trận có đồng dạng hay không từ hạng của các lũy thừa của $A - \lambda I$;
- giải thích vì sao dạng Jordan được tính chính xác chứ không tính bằng dấu phẩy động;
- tính các lũy thừa và hàm mũ của một ma trận từ dạng Jordan của nó, và xét tính ổn định của $\mathbf{x}' = A \mathbf{x}$ với mọi $A$;
- viết dạng Jordan thực của một ma trận thực.

## Kiến thức cần có

Từ A1 ta dùng [[eigenvalue|các trị riêng]], [[eigenspace|các không gian riêng]], [[algebraic-multiplicity|bội đại số]] và [[geometric-multiplicity|bội hình học]], [[rank-of-matrix|hạng]] của một ma trận, [[similar-matrices|các ma trận đồng dạng]], [[matrix-exponential|hàm mũ ma trận]] và các hệ [[stable|ổn định]] $\mathbf{x}' = A\mathbf{x}$. Từ D1 ta dùng các phân hoạch của một số nguyên và phân hoạch liên hợp, nhưng Mục 6.5 sẽ nhắc lại những gì cần đến. Từ Chương 4 ta dùng [[invariant-subspace|các không gian con bất biến]] và tổng trực tiếp. Từ Chương 5 ta dùng [[minimal-polynomial|đa thức tối tiểu]], [[nilpotent-operator|các toán tử lũy linh]], phân tích nguyên sơ và [[jordan-chevalley-decomposition|phân tích Jordan-Chevalley]].
