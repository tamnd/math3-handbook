---
title: Các đỉnh nhạy của một hình lập phương
source: content/A17-matrix-analysis/02-weyl-inequalities/08-wmin-cube.md
source_hash: "f4a35564"
translator: agent
reviewed_by: ""
---

Các đỉnh của hình lập phương $n$ chiều $Q_n$ là $2^n$ vectơ trong $\{0, 1\}^n$, và hai đỉnh kề nhau khi chúng khác nhau ở đúng một tọa độ. Ta gọi một đỉnh là đỉnh chẵn khi nó có một số chẵn phần tử $1$. Hai đỉnh kề không bao giờ cùng chẵn, nên $2^{n - 1}$ đỉnh chẵn tạo thành một tập trong đó không đỉnh nào có đỉnh kề trong tập. Chỉ thêm một đỉnh là tình hình thay đổi hẳn.

::: theorem thm:wmin-cube (Định lý Huang về hình lập phương) {lean="none: Mathlib chỉ có định lý này trong thư mục Archive, dưới tên huang_degree_theorem trong Archive/Sensitivity.lean"}
Cho $n \ge 1$, và cho $H$ là một tập gồm $2^{n - 1} + 1$ đỉnh của $Q_n$. Khi đó có một đỉnh của $H$ có ít nhất $\sqrt{n}$ đỉnh kề trong $H$.
:::

Chứng minh dùng một ma trận có các phần tử $0$, $1$ và $-1$. Đặt
$$ A_1 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad A_n = \begin{pmatrix} A_{n - 1} & I \\ I & -A_{n - 1} \end{pmatrix} , $$ {#eq:wmin-signed-cube}
với các khối cỡ $2^{n - 1}$. Đánh số đỉnh $x$ bằng $\sum_k x_k 2^{k - 1}$. Khối hàng đầu của $A_n$ ứng với các đỉnh có $x_n = 0$, và khối hàng thứ hai ứng với các đỉnh có $x_n = 1$. Bằng quy nạp theo $n$, mỗi phần tử của $A_n$ bằng $\pm 1$ tại các cặp đỉnh kề và bằng $0$ ở mọi chỗ khác. Vậy ma trận các giá trị tuyệt đối của các phần tử là [[adjacency-matrix|ma trận kề]] của $Q_n$.

::: lemma lem:wmin-signed-cube (Bình phương của ma trận có dấu) {lean="none: Mathlib chỉ có bổ đề này trong thư mục Archive, tại Archive/Sensitivity.lean"}
$A_n^2 = nI$, và $A_n$ có các trị riêng $\sqrt{n}$ và $-\sqrt{n}$, mỗi trị riêng $2^{n - 1}$ lần.
:::

::: proof
Với $n = 1$ ta có $A_1^2 = I$. Nếu $A_{n - 1}^2 = (n - 1)I$, thì
$$ A_n^2 = \begin{pmatrix} A_{n - 1}^2 + I & A_{n - 1} - A_{n - 1} \\ A_{n - 1} - A_{n - 1} & I + A_{n - 1}^2 \end{pmatrix} = nI . $$
Ma trận $A_n$ là ma trận đối xứng thực, và mỗi trị riêng $t$ thỏa $t^2 = n$. Vết của $A_n$ là $\operatorname{tr} A_{n - 1} - \operatorname{tr} A_{n - 1} = 0$, nên hai dấu xuất hiện số lần bằng nhau.
:::

::: proof (của @thm:wmin-cube)
Cho $B$ là ma trận con chính của $A_n$ gồm các hàng và các cột trong $H$. Nó là ma trận nén $V^*A_nV$ với ma trận $V$ có các cột là các vectơ cơ sở chuẩn $e_h$ với $h \in H$. Với $m = 2^{n - 1} + 1$ hàng, @thm:wmin-interlacing cho
$$ \lambda_1(B) \ge \lambda_{1 + 2^n - m}(A_n) = \lambda_{2^{n - 1}}(A_n) = \sqrt{n} , $$
theo @lem:wmin-signed-cube. Bây giờ cho $Bx = \lambda_1(B)x$ với $x \ne 0$, và chọn $h$ có $|x_h|$ lớn nhất. Khi đó
$$ \lambda_1(B)|x_h| = \Big| \sum_{g \in H} B_{hg}x_g \Big| \le \sum_{g \in H} |B_{hg}| \, |x_g| \le d \, |x_h| , $$
trong đó $d$ là số đỉnh kề của $h$ trong $H$, vì $|B_{hg}|$ bằng $1$ với các $g$ đó và bằng $0$ với các $g$ khác. Vậy $d \ge \lambda_1(B) \ge \sqrt{n}$.
:::

Các đỉnh chẵn cho thấy cỡ $2^{n - 1} + 1$ không thể nhỏ hơn. Cận $\sqrt{n}$ không thể nâng lên khi $n$ là một số chính phương. Năm 1988, F. Chung, Z. Füredi, R. Graham và P. Seymour đưa ra một tập gồm $2^{n - 1} + 1$ đỉnh, trong đó không đỉnh nào có quá $\lceil \sqrt{n} \, \rceil$ đỉnh kề trong tập [@chungetal1988].

::: example
Lấy $n = 4$. Tám đỉnh chẵn là $0000$, $1100$, $1010$, $1001$, $0110$, $0101$, $0011$ và $1111$, và không có hai đỉnh nào trong số đó kề nhau. Thêm đỉnh $1000$. Cả bốn đỉnh kề của nó là $0000$, $1100$, $1010$ và $1001$ đều nằm trong tập, và $4 \ge \sqrt{4}$.
:::

@fig:wmin-cube vẽ $A_3$ trên hình lập phương. Quanh mỗi mặt vuông, tích của bốn dấu bằng $-1$, và vì vậy các phần tử ngoài đường chéo của $A_n^2$ triệt tiêu nhau.

::: figure fig:wmin-cube {fig=a17-wmin-cube width=0.6}
Hình lập phương có dấu $A_3$. Các nhãn là $x_1x_2x_3$. Một cạnh nét liền mang dấu $+1$ và một cạnh nét đứt mang dấu $-1$. Mỗi mặt có một hoặc ba cạnh nét đứt.
:::

@thm:wmin-cube là bước chính trong chứng minh của Huang cho giả thuyết độ nhạy của các hàm Boole, và D9 chứng minh toàn bộ định lý. Bước ở đây chỉ cần tính đan xen và bình phương $nI$.

::: check chk:wmin-cube
1. Hãy viết $A_2$, và kiểm tra rằng $A_2^2 = 2I$.
2. Với $n = 2$, hãy tìm một tập gồm $3$ đỉnh và đỉnh trong tập đó có ít nhất $\sqrt{2}$ đỉnh kề trong tập.
3. Vì sao một đỉnh có $d$ đỉnh kề trong $H$ chỉ cho $d \ge \lambda_1(B)$ tại phần tử lớn nhất của $x$?
:::
