---
title: Kiểm định từ tính đối xứng
source: content/P2-statistics/08-rank-permutation-tests/01-perm-symmetry.md
source_hash: "5b7e5f15"
translator: agent
reviewed_by: ""
---

Các kiểm định của Chương 5 và 6 tính [[p-value|giá trị p]] từ một mô hình: một phân phối chuẩn, một phân phối nhị thức, một mẫu lớn. Chương này xây dựng các kiểm định có [[significance-level|mức]] đúng với mọi phân phối liên tục. Chúng cần một giả thiết, một tính đối xứng của dữ liệu dưới [[null-hypothesis|giả thuyết không]], và mục này phát biểu tính đối xứng đó cùng hệ quả đầu tiên của nó.

## Các biến hoán đổi được

::: definition def:perm-exchangeable (Các biến hoán đổi được)
Các biến ngẫu nhiên $Z_1, \dots, Z_N$ là **hoán đổi được** khi, với mọi hoán vị $\pi$ của $\{1, \dots, N\}$, vectơ $(Z_{\pi(1)}, \dots, Z_{\pi(N)})$ có cùng phân phối đồng thời với $(Z_1, \dots, Z_N)$.
:::

::: lean def:perm-exchangeable
:::

Một [[iid-sample|mẫu i.i.d.]] là hoán đổi được, vì phân phối đồng thời của nó là tích của các thừa số bằng nhau, và một tích không thay đổi khi ta sắp xếp lại các thừa số. Chiều ngược lại không đúng. Rút $N$ quả bóng không hoàn lại từ một bình có $r$ quả đỏ và $N - r$ quả trắng, và cho $Z_i = 1$ khi lần rút thứ $i$ ra quả đỏ. Mọi thứ tự của các màu có cùng xác suất, nên các $Z_i$ hoán đổi được, nhưng $P(Z_2 = 1 \mid Z_1 = 1) = \frac{r - 1}{N - 1}$ khác $P(Z_2 = 1) = \frac{r}{N}$. Số quả đỏ trong $m$ lần rút đầu tiên có [[hypergeometric-distribution|phân phối siêu bội]] (@def:hypergeometric).

Với một vectơ $z = (z_1, \dots, z_N)$ và một hoán vị $\pi$, viết $z \circ \pi = (z_{\pi(1)}, \dots, z_{\pi(N)})$. Khi đó $Z$ hoán đổi được khi $Z \circ \pi$ có phân phối của $Z$ với mọi $\pi$.

## Hạng

::: definition def:perm-rank (Hạng)
Hạng của $z_i$ trong $z_1, \dots, z_N$ là $r_i = \#\{j : z_j \le z_i\}$. Khi các $z_i$ phân biệt, $r = (r_1, \dots, r_N)$ là một hoán vị của $\{1, \dots, N\}$, và $z_i$ là giá trị nhỏ thứ $r_i$. Một **thống kê hạng** là một [[test-statistic|thống kê kiểm định]] chỉ phụ thuộc vào dữ liệu qua các hạng của chúng.
:::

::: lean def:perm-rank
:::

Các hạng của 4.1, 0.5, 2.7 là 3, 1, 2. Khi các giá trị bằng nhau, ta gán cho mỗi giá trị trung bình của các hạng mà chúng chiếm, gọi là hạng trung bình của nó: các hạng của 3, 1, 4, 1, 5 là 3, 1.5, 4, 1.5, 5. Một thống kê hạng không thay đổi khi ta áp dụng một ánh xạ tăng cho mọi giá trị, chẳng hạn một hàm lôgarit hay một phép đổi đơn vị.

::: theorem thm:perm-ranks-uniform (Các hạng có phân phối đều)
Cho $Z_1, \dots, Z_N$ hoán đổi được, với $P(Z_i = Z_j) = 0$ khi $i \ne j$. Khi đó vectơ hạng $R$ có phân phối đều trên $N!$ hoán vị của $\{1, \dots, N\}$: $P(R = r) = \frac{1}{N!}$ với mỗi hoán vị $r$. Điều này đúng với một mẫu i.i.d. từ một phân phối liên tục.
:::

::: proof
Với xác suất 1, các giá trị phân biệt, nên $R$ là một hoán vị. Sắp xếp lại các giá trị thì sắp xếp lại các hạng: vectơ hạng của $Z \circ \sigma$ là $R \circ \sigma$. Cố định các hoán vị $r$ và $\sigma$. Vì $Z \circ \sigma$ có phân phối của $Z$, vectơ hạng của nó có phân phối của $R$, và
$$ P(R = r) = P(R \circ \sigma = r) = P(R = r \circ \sigma^{-1}) . $$
Khi $\sigma$ chạy qua mọi hoán vị, $r \circ \sigma^{-1}$ cũng chạy qua mọi hoán vị. Vậy cả $N!$ giá trị của $R$ có cùng xác suất, bằng $\frac{1}{N!}$.

Với một mẫu i.i.d. từ một phân phối liên tục $F$, mẫu hoán đổi được, và với $i \ne j$, tính độc lập cho $P(Z_i = Z_j) = \int P(Z_j = x) \, dF(x) = 0$, vì $F$ không có nguyên tử.
:::

::: lean thm:perm-ranks-uniform
:::

Vậy mỗi hạng $R_i$ có phân phối đều trên $\{1, \dots, N\}$, với trung bình $\frac{N+1}{2}$ và phương sai $\frac{N^2 - 1}{12}$. Phân phối của một thống kê hạng dưới giả thuyết là như nhau với mọi phân phối liên tục: nó là một phép đếm trên các hoán vị. Vì lý do này, các kiểm định xây dựng trên hạng được gọi là không phụ thuộc phân phối.

## Phân phối hoán vị

Tính hoán đổi được nói nhiều hơn những gì các hạng nói được. Khi biết các giá trị trong dữ liệu, mọi cách sắp xếp chúng đều có khả năng như nhau.

::: definition def:perm-permutation-distribution (Phân phối hoán vị)
Cho $T$ là một thống kê của một vectơ $N$ giá trị, và $z$ là dữ liệu. **Phân phối hoán vị** của $T$ là phân phối của $T(z \circ \Pi)$ với một hoán vị $\Pi$ được rút đều từ $N!$ hoán vị, trong khi $z$ được giữ cố định.
:::

::: lean def:perm-permutation-distribution
:::

Phân phối hoán vị là một phân phối mà ta có thể tính từ dữ liệu, bằng một phép đếm. Khi dữ liệu hoán đổi được dưới một giả thuyết, nó là phân phối của $T$ khi biết các giá trị của dữ liệu (Mục 5 chứng minh điều mà một kiểm định cần từ đây). Fisher đặt ý tưởng này làm nền tảng cho thiết kế thí nghiệm: người làm thí nghiệm phân các cách xử lý một cách ngẫu nhiên, và việc phân ngẫu nhiên tạo ra tính đối xứng.

::: example ex:perm-tea (Người phụ nữ nếm trà)
Một người phụ nữ khẳng định rằng bà có thể phân biệt sữa hay trà được rót vào tách trước. Kiểm định của Fisher đưa cho bà 8 tách, mỗi loại 4 tách, theo một thứ tự ngẫu nhiên, và bà phải chọn ra 4 tách có sữa rót trước [@fisher1935, Chapter II], như trong @ex:hyt-tea. Nếu bà không phân biệt được, lựa chọn của bà là một trong $\binom{8}{4} = 70$ tập 4 tách, và thứ tự ngẫu nhiên làm cho mỗi tập có khả năng như nhau để là tập đúng. Số tách bà đoán đúng có phân phối siêu bội: $P(4) = \frac{1}{70} = 0.014$ và $P(3) = \frac{16}{70}$. Chỉ một điểm số hoàn hảo mới là bằng chứng ở mức 0.05.
:::

S22 đã gặp việc phân ngẫu nhiên trong chương đầu tiên của nó, như lý do khiến một thí nghiệm có thể chỉ ra một nguyên nhân. Ở đây nó cho thấy công dụng thứ hai: việc phân ngẫu nhiên cho kiểm định phân phối của nó, mà không cần mô hình nào của tổng thể. Phần còn lại của chương dùng tính đối xứng theo ba cách. Mục 2 và 3 đổi dấu, Mục 4 và 6 hoán vị các hạng, và Mục 5 hoán vị chính các giá trị.

::: check chk:perm-symmetry
1. Tìm các hạng của 2.5, 7.1, 0.3, 7.1, 4.0.
2. Với một mẫu liên tục i.i.d. cỡ 5, $P(R_1 = 1, R_2 = 2)$ bằng bao nhiêu?
3. $Z_1 = X$ và $Z_2 = 2X$ có hoán đổi được không, với một biến ngẫu nhiên $X$ không là hằng số?
:::
