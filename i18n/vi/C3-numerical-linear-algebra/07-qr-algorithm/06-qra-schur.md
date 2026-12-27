---
title: Sau khi hội tụ
source: content/C3-numerical-linear-algebra/07-qr-algorithm/06-qra-schur.md
source_hash: "c3f5e71f"
translator: agent
reviewed_by: ""
---

Khi @alg:qra-francis dừng, $H$ đã trở thành một ma trận tam giác trên theo khối $T$ với các khối cấp 1 và cấp 2 trên đường chéo. Mục này chỉ ra rằng dạng như vậy luôn tồn tại, và đọc ra các trị riêng cùng các vectơ riêng.

## Dạng Schur thực

::: definition def:qra-real-schur (Dạng Schur thực)
Một **dạng Schur thực** của một ma trận thực $A$ cỡ $n \times n$ là một phân tích $A = Z T Z^{\mathsf T}$ với $Z$ là ma trận trực giao thực và $T$ là ma trận thực tam giác trên theo khối. Mỗi khối đường chéo của $T$ có cấp 1, hoặc có cấp 2 với một cặp trị riêng phức liên hợp.
:::

::: lean def:qra-real-schur
:::

[[schur-form|Dạng Schur]] phức của A2 (@thm:spec-schur) làm cho $T$ có dạng tam giác, nhưng với các phần tử phức. [[real-schur-form|Dạng Schur thực]] giữ mọi phép tính là thực. Mỗi cặp phức tốn một khối $2 \times 2$.

::: theorem thm:qra-real-schur (Dạng Schur thực) {lean="none: chứng minh cần một không gian con bất biến thực có số chiều 1 hoặc 2 cho mọi ma trận thực và một phép quy nạp theo cấp, và Mathlib không có dạng Schur thực"}
Mọi ma trận vuông thực đều có một dạng Schur thực.
:::

::: proof
Quy nạp theo $n$; các trường hợp $n = 1$ và $n = 2$ đúng với $Z = I$, sau một phép quay nếu một ma trận $2 \times 2$ có trị riêng thực. Cho $n \ge 3$ và cho $\lambda$ là một trị riêng của $A$.

Nếu $\lambda$ là số thực, lấy một vectơ riêng đơn vị thực $q$ và một ma trận trực giao $Q = [q, Q_2]$. Khi đó $Q^{\mathsf T} A Q$ có cột đầu tiên là $\lambda e_1$, và còn lại khối $B = Q_2^{\mathsf T} A Q_2$ cấp $n - 1$.

Nếu $\lambda = \alpha + i \beta$ với $\beta \ne 0$, lấy một vectơ riêng $y + i z$ với $y$ và $z$ thực. Phần thực và phần ảo của $A (y + i z) = \lambda (y + i z)$ cho
$$ A y = \alpha y - \beta z , \qquad A z = \beta y + \alpha z . $$ {#eq:qra-real-pair}
Nếu $y$ và $z$ phụ thuộc tuyến tính thì vectơ riêng sẽ là một bội phức của một vectơ thực, và $\lambda$ sẽ là số thực. Vậy chúng sinh ra một mặt phẳng thực mà $A$ biến vào chính nó. Gọi $W$ là ma trận có các cột trực chuẩn sinh ra mặt phẳng đó. Khi đó $A W = W S$ với một ma trận thực $S$ cỡ $2 \times 2$, có các trị riêng là $\lambda$ và $\bar\lambda$ theo @eq:qra-real-pair. Với một ma trận trực giao $Q = [W, Q_2]$,
$$ Q^{\mathsf T} A Q = \begin{pmatrix} S & W^{\mathsf T} A Q_2 \\ 0 & Q_2^{\mathsf T} A Q_2 \end{pmatrix} . $$
Trong cả hai trường hợp, áp dụng giả thiết quy nạp cho khối ở góc dưới và ghép các ma trận trực giao lại.
:::

Một khối $2 \times 2$ có các hàng $(a, b)$ và $(c, d)$ có các trị riêng
$$ \frac{a + d}{2} \pm \sqrt{\Bigl( \frac{a - d}{2} \Bigr)^{2} + b c} . $$ {#eq:qra-block-eig}
Khi căn là số thực, `Francis` tách khối bằng một phép quay biến một vectơ riêng thành $e_1$. Vậy trong đầu ra, một khối cấp 2 luôn chứa một cặp phức, như trong @fig:qra-schur.

::: figure fig:qra-schur {fig=c3-qra-schur width=0.8}
Dạng Schur thực của một ma trận ngẫu nhiên $8 \times 8$. Các khối $2 \times 2$ màu nhấn ở hàng 1 và 2, 4 và 5, và 6 và 7 chứa các cặp $0.0084 \pm 0.805 i$, $0.445 \pm 0.290 i$ và $-0.350 \pm 0.273 i$. Các ô đường chéo sẫm 3 và 8 là các trị riêng thực 0.714 và $-0.098$.
:::

## Vectơ riêng

Các vectơ riêng của $T$ có được bằng phép thế ngược, và các vectơ riêng của $A$ suy ra dưới dạng $Z x$. Với một trị riêng thực $\lambda = t_{kk}$, đặt $x_k = 1$ và $x_j = 0$ với $j > k$, rồi giải các hàng $k - 1, \dots, 1$ của $(T - \lambda I) x = 0$ từ dưới lên. Một khối $2 \times 2$ nằm trên hàng $k$ cho một hệ $2 \times 2$.

Với một cặp phức trong khối gồm các hàng $k$ và $k + 1$, có các hàng $(a, b)$ và $(c, d)$, lấy trị riêng $\lambda$ có phần ảo dương. Vectơ $(b, \lambda - a)$ là một vectơ riêng của khối, vì $(a - \lambda) b + b (\lambda - a) = 0$. Sau đó phép thế ngược chạy bằng số học phức.

::: algorithm alg:qra-schur-vectors (Vectơ riêng từ dạng Schur thực)
1. với mỗi khối đường chéo của $T$, từ khối cuối đến khối đầu:
2. $\quad$ nếu đó là $t_{kk}$ thì $\lambda \leftarrow t_{kk}$, $x_k \leftarrow 1$
3. $\quad$ nếu đó là khối gồm các hàng $k, k + 1$ thì $\lambda \leftarrow$ trị riêng của @eq:qra-block-eig có phần ảo dương, $(x_k, x_{k + 1}) \leftarrow (t_{k, k + 1}, \lambda - t_{kk})$
4. $\quad$ đặt các phần tử của $x$ nằm dưới khối bằng 0
5. $\quad$ với mỗi khối ở phía trên, từ dưới lên, giải $(T_{jj} - \lambda I) x_j = - \sum_{i > j} T_{ji} x_i$, thay một số chia có độ lớn dưới $2^{-52} \max(\max_{ij} \lvert t_{ij} \rvert, 1)$ bằng chính số đó
6. $\quad$ trả về $Z x / \lVert Z x \rVert$, và liên hợp của nó cho $\bar\lambda$
:::

Việc thay số chia xử lý các trị riêng gần nhau: khi đó vectơ trở nên lớn, nhưng hướng của nó vẫn là một vectơ riêng tốt của một ma trận lân cận. `Vectors` trong `examples/C3/hqr/` làm theo thuật toán này, với chi phí cỡ $n^{3}$ flop cho mọi vectơ riêng.

## Cân bằng hóa

Sai số ngược của @alg:qra-francis là một bội của $u \lVert A \rVert$. Một ma trận có các hàng và cột với độ lớn rất khác nhau có chuẩn lớn so với các trị riêng của nó. Phép cân bằng hóa thay $A$ bằng $D^{-1} A D$ với $D$ là ma trận đường chéo, được chọn sao cho mỗi hàng và cột tương ứng có chuẩn xấp xỉ bằng nhau. Phương pháp của Parlett và Reinsch dùng các lũy thừa của 2 cho các phần tử của $D$, nên phép co giãn là chính xác [@golubvanloan2013, Section 7.5]. `Balance` trong `examples/C3/hqr/` đi vòng qua các hàng cho đến khi không thừa số 2 nào còn giúp ích.

## Nghiệm của đa thức

Ma trận đồng hành $C$ của $p(x) = x^{n} + c_{n - 1} x^{n - 1} + \dots + c_0$ có các số một nằm dưới đường chéo và $-c_0, \dots, -c_{n - 1}$ ở cột cuối. Đa thức đặc trưng của nó là $p$ (@prop:evc-companion). Vậy các nghiệm của $p$ là các trị riêng của $C$, và `Roots` tính chúng bằng phép cân bằng hóa và @alg:qra-francis. [[companion-matrix|Ma trận đồng hành]] vốn đã có dạng Hessenberg, nên không cần phép rút gọn nào. Đây là cách `roots` của MATLAB hoạt động.

Edelman và Murakami đã chỉ ra rằng các nghiệm tính được là các nghiệm chính xác của một đa thức có các hệ số lân cận [@edelmanmurakami1995]. Khi đó các nghiệm dịch đi bao xa là vấn đề về số điều kiện của chúng. Đặt $\kappa_k = \sum_j \lvert c_j \rvert k^{j} / (k \lvert p'(k) \rvert)$ là số điều kiện tương đối của nghiệm $k$ dưới các thay đổi tương đối nhỏ của các hệ số.

@fig:qra-roots áp dụng `Roots` cho đa thức Wilkinson bậc 20. Nghiệm 1 đúng với sai số dưới $10^{-11}$, và các nghiệm 1 đến 4 đúng đến $10^{-6}$. Sai số lớn nhất ở gần nghiệm 15, nằm giữa 0.2 và khoảng 1, rồi giảm xuống dưới 0.02 tại nghiệm 20. Phần còn lại phụ thuộc vào cách làm tròn của máy. Trên một máy, mọi nghiệm tính được đều là số thực; trên một máy khác, một số nghiệm kề nhau, chẳng hạn 15 và 16, trở thành một cặp số phức liên hợp. Số điều kiện $\kappa_{15}$ vào khoảng $5.0 \cdot 10^{13}$, và mọi sai số đều nhiều nhất bằng 50 lần ước lượng $\kappa_k u k$. Thuật toán chính xác gần đến mức bài toán cho phép.

::: figure fig:qra-roots {fig=c3-qra-roots width=0.9}
Các nghiệm của đa thức Wilkinson $(x - 1)(x - 2) \cdots (x - 20)$ tính từ các hệ số đã làm tròn, dưới dạng các trị riêng của ma trận đồng hành đã cân bằng hóa. Chấm: khoảng cách từ $k$ đến nghiệm tính được thứ $k$, theo thứ tự của phần thực. Nét đứt: ước lượng $\kappa_k u k$.
:::

::: check chk:qra-schur
1. Hãy tìm các trị riêng của khối có các hàng $(1, -2)$ và $(1, 1)$ bằng @eq:qra-block-eig.
2. Vì sao mặt phẳng trong chứng minh của @thm:qra-real-schur phải bất biến dưới $A$?
3. Hãy viết ma trận đồng hành của $x^{3} - 6 x^{2} + 11 x - 6$ và kiểm tra rằng các trị riêng của nó là 1, 2 và 3.
:::
