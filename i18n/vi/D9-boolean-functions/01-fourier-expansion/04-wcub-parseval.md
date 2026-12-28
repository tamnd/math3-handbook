---
title: "Plancherel, Parseval và các trọng lượng"
source: content/D9-boolean-functions/01-fourier-expansion/04-wcub-parseval.md
source_hash: "02452319"
translator: agent
reviewed_by: ""
---

Trong @sec:wcub-opening, bình phương của bốn hệ số của hàm đa số có tổng bằng 1. Bây giờ ta thấy vì sao, và các bình phương đó có nghĩa gì.

::: theorem thm:wcub-parseval (Plancherel và Parseval) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Với mọi $f, g \colon \{-1, 1\}^n \to \mathbb{R}$,

$$ \langle f, g \rangle = \sum_{S \subseteq [n]} \hat{f}(S) \hat{g}(S) , \qquad \lVert f \rVert_2^2 = \sum_{S \subseteq [n]} \hat{f}(S)^2 . $$ {#eq:wcub-plancherel}

Nếu $f$ là hàm Boole, thì $\sum_S \hat{f}(S)^2 = 1$.
:::

::: proof
Đây là đẳng thức cho các tọa độ trong một cơ sở trực chuẩn (@prop:orth-parseval), với cơ sở gồm các đặc trưng từ @thm:wcub-expansion. Ta cũng viết ra phép tính. Thay các khai triển của $f$ và $g$ vào và dùng tính song tuyến tính của tích trong:

$$ \langle f, g \rangle = \sum_{S} \sum_{T} \hat{f}(S) \hat{g}(T) \langle \chi_S, \chi_T \rangle = \sum_S \hat{f}(S) \hat{g}(S) , $$

theo phần 3 của @lem:wcub-characters. Với $g = f$ ta được công thức thứ hai. Một hàm Boole $f$ có $f(x)^2 = 1$ tại mỗi điểm, nên $\lVert f \rVert_2^2 = \mathbb{E}[f^2] = 1$.
:::

Công thức thứ nhất là đẳng thức Plancherel và công thức thứ hai là đẳng thức Parseval. Với hàm đa số của ba bit, đẳng thức Parseval là $4 \cdot \frac{1}{4} = 1$. Vậy đó không phải là sự ngẫu nhiên: đẳng thức này đúng với mọi hàm Boole.

::: proposition prop:wcub-mean-variance (Trung bình, phương sai và hiệp phương sai) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Với mọi $f, g \colon \{-1, 1\}^n \to \mathbb{R}$,

$$ \mathbb{E}[f] = \hat{f}(\emptyset) , \qquad \operatorname{Var}(f) = \sum_{S \ne \emptyset} \hat{f}(S)^2 , \qquad \operatorname{Cov}(f, g) = \sum_{S \ne \emptyset} \hat{f}(S) \hat{g}(S) . $$

Nếu $f$ là hàm Boole, thì $\operatorname{Var}(f) = 1 - \mathbb{E}[f]^2 = 4 \Pr[f = 1] \Pr[f = -1]$.
:::

::: proof
Trước hết, $\hat{f}(\emptyset) = \mathbb{E}[f \chi_\emptyset] = \mathbb{E}[f]$. [[covariance|Hiệp phương sai]] là $\operatorname{Cov}(f, g) = \mathbb{E}[f g] - \mathbb{E}[f] \mathbb{E}[g]$. Theo @thm:wcub-parseval, $\mathbb{E}[f g] = \sum_S \hat{f}(S) \hat{g}(S)$, và số hạng với $S = \emptyset$ là $\mathbb{E}[f] \mathbb{E}[g]$. Bỏ số hạng này đi, ta được công thức của hiệp phương sai. [[variance|Phương sai]] là $\operatorname{Var}(f) = \operatorname{Cov}(f, f)$.

Với $f$ là hàm Boole, đẳng thức Parseval cho $\sum_S \hat{f}(S)^2 = 1$, nên $\operatorname{Var}(f) = 1 - \hat{f}(\emptyset)^2$. Đặt $p = \Pr[f = 1]$. Khi đó $\mathbb{E}[f] = p - (1 - p) = 2p - 1$, và $1 - (2p - 1)^2 = 4p(1 - p)$.
:::

Một hàm Boole là *cân bằng* nếu $\mathbb{E}[f] = 0$, tức là nếu nó nhận mỗi giá trị tại một nửa số điểm. Khi đó $\operatorname{Var}(f) = 1$, và toàn bộ trọng lượng của nó nằm trên các tập khác rỗng.

## Trọng lượng

Bình phương của các hệ số cho biết phần của $f$ ở mỗi bậc lớn đến mức nào.

::: definition def:wcub-weight (Trọng lượng Fourier) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Với $f \colon \{-1, 1\}^n \to \mathbb{R}$ và $0 \le k \le n$, **trọng lượng Fourier** của $f$ ở bậc $k$, hay ở *mức* $k$, là

$$ W^k[f] = \sum_{|S| = k} \hat{f}(S)^2 . $$

Ta viết $W^{\le k}[f] = \sum_{j \le k} W^j[f]$ và $W^{\ge k}[f] = \sum_{j \ge k} W^j[f]$. Phần bậc $k$ của $f$ là $f^{=k} = \sum_{|S| = k} \hat{f}(S) \chi_S$, và $f^{\le k} = \sum_{|S| \le k} \hat{f}(S) \chi_S$.
:::

Theo @thm:wcub-parseval, $W^k[f] = \lVert f^{=k} \rVert_2^2$, và các phần $f^{=0}, \dots, f^{=n}$ trực giao với nhau và có tổng là $f$. Với một hàm Boole $f$, các trọng lượng $W^0[f], \dots, W^n[f]$ không âm và có tổng bằng 1.

Còn hơn thế nữa. Với một hàm Boole $f$, $2^n$ số $\hat{f}(S)^2$ không âm và có tổng bằng 1. Vậy chúng là một phân phối xác suất trên các tập con của $[n]$. Cho $\boldsymbol{S}$ là một tập ngẫu nhiên với $\Pr[\boldsymbol{S} = S] = \hat{f}(S)^2$. Khi đó $W^k[f]$ là xác suất để $\boldsymbol{S}$ có $k$ phần tử, và $\deg f$ là kích thước lớn nhất mà $\boldsymbol{S}$ nhận với xác suất dương.

::: example ex:wcub-majority-five (Hàm đa số của năm bit)
Cho $f = \mathrm{Maj}_5$. Theo lập luận của @ex:wcub-majority-expansion, $\hat{f}(S) = 0$ khi $|S|$ chẵn. Một hoán vị các tọa độ không làm $f$ thay đổi, nên $\hat{f}(S)$ chỉ phụ thuộc vào $|S|$.

Người bỏ phiếu 1 thua khi ít nhất ba trong bốn người kia bỏ phiếu ngược với $x_1$. Điều này có xác suất $\frac{4 + 1}{16} = \frac{5}{16}$, nên @prop:wcub-distance cho $\hat{f}(\{1\}) = 1 - \frac{10}{16} = \frac{3}{8}$. Với $S = [5]$, hãy xếp các điểm theo số $j$ các dấu $-1$. Có $\binom{5}{j}$ điểm như vậy, $\chi_{[5]} = (-1)^j$, và $f = 1$ với $j \le 2$, còn $f = -1$ với $j \ge 3$. Vậy

$$ \hat{f}([5]) = \frac{1}{32} \big( (1 - 5 + 10) - (-10 + 5 - 1) \big) = \frac{12}{32} = \frac{3}{8} . $$

Gọi $c$ là hệ số tại mười tập có kích thước 3. Đẳng thức Parseval cho $5 \cdot \frac{9}{64} + 10 c^2 + \frac{9}{64} = 1$, nên $c^2 = \frac{1}{64}$. @prop:wcub-majority trong @sec:wcub-catalogue cho biết dấu, $c = -\frac{1}{8}$. Các trọng lượng là

$$ W^1[f] = \frac{45}{64} , \qquad W^3[f] = \frac{10}{64} , \qquad W^5[f] = \frac{9}{64} . $$
:::

@fig:wcub-spectrum vẽ các bình phương này phía trên 32 tập con của $[5]$. Với hàm đa số của ba bit, các trọng lượng là $W^1 = 3 \cdot \frac{1}{4} = \frac{3}{4}$ và $W^3 = \frac{1}{4}$.

::: figure fig:wcub-spectrum {fig=d9-wcub-spectrum width=0.95}
Các bình phương $\hat{f}(S)^2$ của $f = \mathrm{Maj}_5$, vẽ phía trên các tập con $S$ của $[5]$, xếp thành hàng theo kích thước. Mỗi tập được viết bằng các phần tử của nó, chẳng hạn $134$ cho $\{1, 3, 4\}$. Diện tích của mỗi hình tròn tỉ lệ với $\hat{f}(S)^2$, và một tập có $\hat{f}(S) = 0$ thì có một chấm nhỏ và không có hình tròn. Các hàng của kích thước 1, 3 và 5 mang $\frac{45}{64}$, $\frac{10}{64}$ và $\frac{9}{64}$ của khối lượng.
:::

::: pitfall pit:wcub-sums-means (Trung bình, không phải tổng)
Đẳng thức Parseval ở dạng này cần độ đo xác suất. Với độ đo đếm, $\sum_x f(x)^2 = 2^n \sum_S \hat{f}(S)^2$. Trộn lẫn hai quy ước thì mất một thừa số $2^n$.
:::

::: check chk:wcub-parseval

1. Một hàm Boole trên 3 bit có $\hat{f}(\emptyset) = \frac{1}{2}$. $\operatorname{Var}(f)$ bằng bao nhiêu, và có bao nhiêu điểm có $f(x) = -1$?
2. Một hàm Boole có thể có đúng ba hệ số khác không, mỗi hệ số có giá trị tuyệt đối bằng $\frac{1}{\sqrt{3}}$, hay không?
3. Tính $\operatorname{Cov}(x_1, \mathrm{Maj}_5)$ và $W^{\le 1}[\mathrm{Maj}_5]$.
:::
