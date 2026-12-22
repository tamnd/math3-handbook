---
title: "Ứng dụng"
source: content/N8-fourier-analysis/09-finite-abelian-groups/05-fagr-uses.md
source_hash: "8f28a1d0"
translator: agent
reviewed_by: ""
---

## Ma trận tuần hoàn

Các phép tịnh tiến của một nhóm giao hoán với nhau, và các đặc trưng là các vectơ riêng của tất cả chúng cùng một lúc: $\chi(x - a) = \overline{\chi(a)} \chi(x)$. Vậy một ánh xạ tuyến tính giao hoán với mỗi phép tịnh tiến hẳn phải có dạng chéo theo các đặc trưng.

::: proposition prop:fagr-circulant (Các ánh xạ giao hoán với phép tịnh tiến) {lean="none: Mathlib has no circulant operators diagonalized by characters"}
Cho $T$ là một ánh xạ tuyến tính của không gian các hàm trên $G$. Ánh xạ $T$ giao hoán với mọi phép tịnh tiến $(\tau_a f)(x) = f(x - a)$ khi và chỉ khi có một hàm $c$ trên $G$ với
$$ (Tf)(x) = \sum_{y \in G} c(x - y) f(y) . $$ {#eq:fagr-circulant}
Khi đó mỗi đặc trưng $\chi$ là một vectơ riêng của $T$, với trị riêng
$$ \lambda_\chi = \sum_{y \in G} c(y) \, \overline{\chi(y)} = |G| \, \hat c(\chi) . $$ {#eq:fagr-eigenvalue}
:::

::: proof
Cho $T$ giao hoán với các phép tịnh tiến, và cho $c = T\delta_0$. Vì $\delta_y = \tau_y \delta_0$, ta được $(T\delta_y)(x) = c(x - y)$, và $f = \sum_y f(y) \delta_y$ cho @eq:fagr-circulant. Ngược lại, với $T$ như trong @eq:fagr-circulant, đặt $y = z - a$ trong tổng của $(T\tau_a f)(x) = \sum_z c(x - z) f(z - a)$. Nó trở thành $\sum_y c(x - a - y) f(y) = (Tf)(x - a)$.

Với $f = \chi$, đặt $y = x - z$: $(T\chi)(x) = \sum_z c(z) \chi(x - z) = \chi(x) \sum_z c(z) \overline{\chi(z)}$.
:::

Với $G = \mathbb{Z}/N\mathbb{Z}$, ma trận của $T$ có phần tử $c(x - y)$ ở hàng $x$ và cột $y$. Mỗi hàng là hàng phía trên dịch sang phải một vị trí, với phần tử cuối quay lại ở đầu: ma trận là tuần hoàn. Cột đầu của nó là $c$. Trong @exr:spec-circulant của A2, các số $c_0, \dots, c_{N-1}$ là hàng đầu, nên ở đó $c(-j) = c_j$, và trị riêng tại $\chi_k$ là $\sum_j c_j e^{2\pi i jk/N}$, với dấu cộng.

## Chỉ có dấu

Trên $G = (\mathbb{Z}/2\mathbb{Z})^n$, các phần tử là các danh sách $x = (x_1, \dots, x_n)$ gồm các bit. Theo @prop:fagr-product, các đặc trưng là
$$ \chi_a(x) = (-1)^{a \cdot x} , \qquad a \cdot x = a_1 x_1 + \dots + a_n x_n , \qquad a \in (\mathbb{Z}/2\mathbb{Z})^n . $$ {#eq:fagr-walsh-character}
Ma trận cỡ $2^n \times 2^n$, ký hiệu $W_n$, có các phần tử $(-1)^{a \cdot x}$, tức là chỉ gồm các số $1$ và $-1$. Ánh xạ $f \mapsto W_n f$ là phép **biến đổi Walsh-Hadamard**:
$$ (W_n f)(a) = \sum_{x} (-1)^{a \cdot x} f(x) = 2^n \hat f(\chi_a) . $$ {#eq:fagr-walsh}
@fig:fagr-walsh cho thấy ma trận này với $n = 3$.

::: figure fig:fagr-walsh {fig=n8-fagr-walsh width=0.8}
Ma trận $W_3$, với các hàng và các cột được đánh số bằng ba bit. Các ô có $-1$ được tô bóng. Các đường đậm cắt nó thành các khối $W_2$, $W_2$, $W_2$ và $-W_2$.
:::

::: proposition prop:fagr-walsh (Biến đổi Walsh-Hadamard) {lean="none: Mathlib has no Walsh-Hadamard transform"}
1. $W_n$ đối xứng, và $W_n^2 = 2^n I$. Vậy $f = 2^{-n} W_n (W_n f)$.
2. Sắp thứ tự các danh sách như các số nhị phân, với $x_1$ là chữ số đầu tiên. Khi đó $W_0 = (1)$ và
$$ W_n = \begin{pmatrix} W_{n-1} & W_{n-1} \\ W_{n-1} & -W_{n-1} \end{pmatrix} . $$ {#eq:fagr-walsh-blocks}
3. $W_n f$ có thể được tính bằng $n 2^n$ phép cộng và phép trừ, không cần phép nhân nào.
:::

::: proof
1. Ma trận đối xứng vì $a \cdot x = x \cdot a$. Phần tử của $W_n^2$ tại $(a, b)$ là $\sum_x \chi_a(x) \chi_b(x) = 2^n \langle \chi_a, \chi_b \rangle$, bằng $2^n$ khi $a = b$ và $0$ nếu không.
2. Tách chữ số đầu tiên ra: $(-1)^{a \cdot x} = (-1)^{a_1 x_1} (-1)^{a_2 x_2 + \dots + a_n x_n}$. Thừa số $(-1)^{a_1 x_1}$ bằng $-1$ chỉ trong khối có $a_1 = x_1 = 1$.
3. Cho $u$ và $v$ là nửa đầu và nửa sau của $f$. Theo @eq:fagr-walsh-blocks, hai nửa của $W_n f$ là $W_{n-1} u + W_{n-1} v$ và $W_{n-1} u - W_{n-1} v$. Vậy số phép toán thỏa mãn $c_n = 2c_{n-1} + 2^n$ với $c_0 = 0$, và $c_n = n 2^n$ suy ra bằng quy nạp: $2(n - 1)2^{n-1} + 2^n = n 2^n$.
:::

::: algorithm alg:fagr-walsh (Biến đổi Walsh-Hadamard nhanh)
1. đầu vào: một danh sách $f$ gồm $N = 2^n$ số.
2. với $m = 1, 2, 4, \dots, \frac N2$: cắt $f$ thành các khối có độ dài $2m$. Trong mỗi khối, thay các phần tử $u, v$ ở các vị trí $k$ và $k + m$ bằng $u + v$ và $u - v$, với $k = 0, \dots, m - 1$.
3. đầu ra: $f$, bây giờ chứa $W_n f$.
:::

```go file=examples/N8/fft/fft.go region=walsh
for m := 1; m < N; m *= 2 {
    for s := 0; s < N; s += 2 * m {
        for k := s; k < s+m; k++ {
            f[k], f[k+m] = f[k]+f[k+m], f[k]-f[k+m]
            count += 2
        }
    }
}
return count
```

Với $f = (1, 0, 1, 0, 0, 1, 1, 0)$, ba lượt cho $(1, 1, 1, 1, 1, -1, 1, 1)$, rồi $(2, 2, 0, 0, 2, 0, 0, -2)$, rồi $W_3 f = (4, 2, 0, -2, 0, 2, 0, 2)$.

## Một bước đi ngẫu nhiên

Một người đi bộ trên $\mathbb{Z}/N\mathbb{Z}$ xuất phát tại $0$. Ở mỗi bước, người đó đứng yên với xác suất $\frac12$, và di chuyển thêm $1$ hoặc $-1$ với xác suất $\frac14$ cho mỗi khả năng. Cho $p_n(x)$ là xác suất người đó ở $x$ sau $n$ bước. Phải mất bao lâu thì mọi vị trí có khả năng gần như nhau?

Một bước là $p_{n+1}(x) = \sum_y \mu(x - y) p_n(y)$ với $\mu(0) = \frac12$ và $\mu(1) = \mu(-1) = \frac14$ khi $N \ge 3$. Theo @prop:fagr-circulant, bước này nhân hệ số của $\chi_k$ với
$$ \lambda_k = \frac12 + \frac14 \Big( e^{2\pi i k/N} + e^{-2\pi i k/N} \Big) = \frac{1 + \cos(2\pi k/N)}{2} = \cos^2 \frac{\pi k}{N} . $$ {#eq:fagr-walk-eigenvalue}
Vì $\hat p_0(k) = \frac1N$, công thức nghịch đảo cho
$$ p_n(x) = \frac1N \sum_{k=0}^{N-1} \Big( \cos \frac{\pi k}{N} \Big)^{2n} e^{2\pi i kx/N} . $$ {#eq:fagr-walk}
Số hạng với $k = 0$ là $\frac1N$, và mọi số hạng khác dần tới $0$. Khoảng cách tới phân phối đều được đo bằng $d_n = \frac12 \sum_x \big| p_n(x) - \frac1N \big|$, tức giá trị lớn nhất của $\big| p_n(S) - \frac{|S|}{N} \big|$ trên mọi tập $S$ các vị trí. Ở đây $p_n(S)$ là xác suất người đi bộ ở trong $S$ sau $n$ bước. @fig:fagr-random-walk cho thấy ba phân phối như vậy.

::: figure fig:fagr-random-walk {fig=n8-fagr-random-walk width=1.0}
Bước đi trên $\mathbb{Z}/12\mathbb{Z}$ đứng yên với xác suất $\frac12$: phân phối $p_n$ sau $1$, $5$ và $25$ bước. Đường nét đứt có độ cao $\frac{1}{12}$. Các khoảng cách $d_n$ là $0.7500$, $0.4740$ và $0.1100$.
:::

Theo bất đẳng thức Cauchy-Schwarz và đẳng thức Plancherel
$$ d_n^2 \le \frac N4 \sum_x \Big| p_n(x) - \frac1N \Big|^2 = \frac14 \sum_{k=1}^{N-1} \Big( \cos \frac{\pi k}{N} \Big)^{4n} . $$ {#eq:fagr-walk-upper}
Với $0 \le u < \frac{\pi}{2}$ ta có $\cos u \le e^{-u^2/2}$: hàm $\frac{u^2}{2} + \log \cos u$ bằng không tại $0$, và đạo hàm $u - \tan u$ của nó không dương. Các số hạng của $k$ và $N - k$ bằng nhau, nên $d_n^2 \le \frac12 \sum_{k \ge 1} e^{-2\pi^2 k^2 n/N^2}$. Tổng này nhỏ ngay khi $n$ là một bội lớn của $N^2$. Theo chiều kia, $\sum_x p_n(x) \overline{\chi_1(x)} = \lambda_1^n$ và $\sum_x \overline{\chi_1(x)} = 0$ cho
$$ \Big( \cos \frac{\pi}{N} \Big)^{2n} = \Big| \sum_x \Big( p_n(x) - \frac1N \Big) \overline{\chi_1(x)} \Big| \le 2 d_n , $$ {#eq:fagr-walk-lower}
nên $d_n$ không nhỏ trước khi $n$ so sánh được với $N^2$. Thời gian trộn, tức $n$ đầu tiên có $d_n \le \frac14$, là $14$ với $N = 12$, $55$ với $N = 24$ và $219$ với $N = 48$. Khi $N$ tăng gấp đôi, thời gian tăng khoảng bốn lần. [@levin2017] nghiên cứu các thời gian như vậy cho nhiều xích.

Quy tắc cho phép người đi bộ đứng yên là cần thiết khi $N$ chẵn. Bước đi luôn di chuyển thêm $1$ hoặc $-1$ có các trị riêng $\cos \frac{2\pi k}{N}$, và tại $k = \frac N2$ trị riêng này là $-1$. Số hạng của nó trong tổng không dần tới $0$: sau một số lẻ bước, người đi bộ luôn ở một vị trí lẻ.

## Các côsin của định dạng JPEG

A1 đã nhắc trong Mục 13.7 rằng định dạng JPEG viết một khối $8 \times 8$ điểm ảnh theo một cơ sở gồm các côsin. Cơ sở này đến từ các đặc trưng của một nhóm có số điểm gấp đôi. Cho $x_0, \dots, x_{n-1}$ là các giá trị trong một hàng. Biến đổi trên $\mathbb{Z}/n\mathbb{Z}$ xem hàng này là tuần hoàn, và bước nhảy từ $x_{n-1}$ về $x_0$ cần nhiều sóng. Vì thế trước hết hãy phản xạ hàng đó: cho $y_j = x_j$ và $y_{2n-1-j} = x_j$ với $0 \le j < n$. Tổng không có thừa số trên $\mathbb{Z}/2n\mathbb{Z}$ ghép các số hạng $j$ và $2n - 1 - j$, và $e^{-2\pi i(2n - 1 - j)k/2n} = e^{\pi i(j + 1)k/n}$. Vậy
$$ Y_k = \sum_{j=0}^{n-1} x_j \Big( e^{-\pi i jk/n} + e^{\pi i(j + 1)k/n} \Big) = 2 e^{\pi i k/2n} \sum_{j=0}^{n-1} x_j \cos \frac{\pi k (j + \frac12)}{n} . $$ {#eq:fagr-cosine}
Tổng cuối cùng, với $k = 0, \dots, n - 1$, là biến đổi côsin rời rạc của hàng. JPEG áp dụng nó với $n = 8$ cho các hàng rồi cho các cột của một khối, sai khác các thừa số hằng. Hàng đã phản xạ không có bước nhảy ở hai đầu. Khi đó, với các ảnh trơn, phần lớn các hệ số có $k$ lớn là nhỏ, và định dạng này lưu chúng bằng ít chữ số.

::: check chk:fagr-uses
1. Ma trận tuần hoàn có cột đầu $(0, 1, 0)$ tác động lên các hàm trên $\mathbb{Z}/3\mathbb{Z}$. Các trị riêng của nó là gì?
2. $W_n f$ là gì nếu $f$ bằng $1$ ở mọi nơi?
3. Những $k \ne 0$ nào giảm chậm nhất trong @eq:fagr-walk?
:::
